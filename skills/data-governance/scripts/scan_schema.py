#!/usr/bin/env python3
"""
Static Schema / DDL / ORM Pre-Check Scanner (Zero-Dependency, Read-Only).

Implements RULE-01 to RULE-09 four-state output and exit codes defined in
templates/ddl-review-and-script-spec.md:
  - exit 0: no confirmed P0 defects and no coverage/parse gaps
  - exit 1: one or more confirmed P0 defects (backed by explicit project policy)
  - exit 2: input, mapping or material coverage is unresolved
  - exit 3: (--strict) no confirmed P0 defects, but open P0-candidate manual checks remain

Strictly read-only: never modifies target repositories or databases.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import signal
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import List, Optional, Sequence, Set, Tuple

if hasattr(signal, "SIGPIPE"):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)

SKIP_DIRS = {
    ".git",
    "node_modules",
    "dist",
    "build",
    "__pycache__",
    ".venv",
    "venv",
    ".next",
    "coverage",
    "target",
}

SENSITIVE_PATTERNS = [
    r"(^|_)(id_?card|id_?no|id_?num(ber)?|sfzh|citizen_?id|national_?id|passport)(_|$)",
    r"(^|_)(phone|mobile|cellphone|telephone|tel_?no|contact_?phone)(_|$)",
    r"(^|_)(bank_?card|bank_?acct|bank_?account|card_?no|iban)(_|$)",
    r"(^|_)(password|passwd|pwd|secret|private_?key)(_|$)",
    r"(^|_)(face|biometric|fingerprint|iris|voiceprint)(_|$)",
    r"(^|_)(health|medical|diagnosis|religion|ethnicity)(_|$)",
    r"(^|_)(home_?addr|detail_?addr|address|salary|wage|income)(_|$)",
    r"_enc$",
    r"_cipher$",
]

DIRECT_HIGH_SENSITIVE_PK_PATTERNS = [
    r"(^|_)(id_?card|id_?no|id_?num(ber)?|sfzh|citizen_?id|national_?id|passport|biometric|face_?feature)(_|$)",
]

BUSINESS_NATURAL_PK_PATTERNS = [
    r"(^|_)(phone|mobile|email|mail|staff_?no|student_?no|employee_?no|emp_?no|work_?no|full_?name|user_?name|name)(_|$)",
]

MONEY_PRECISE_PATTERNS = [
    r"(^|_)(amount|amt|price|balance|fee|cost|salary|wage|money|tax|tuition|payment|credit|score|rate|exchange_?rate)(_|$)",
]

FLOAT_TYPES = {
    "FLOAT",
    "DOUBLE",
    "REAL",
    "DOUBLE PRECISION",
    "BINARY_FLOAT",
    "BINARY_DOUBLE",
    "FLOAT4",
    "FLOAT8",
}
DECIMAL_TYPES = {"DECIMAL", "NUMERIC", "MONEY", "SMALLMONEY"}
BIG_TEXT_JSON_TYPES = {"JSON", "JSONB", "TEXT", "MEDIUMTEXT", "LONGTEXT", "CLOB"}
RESERVED_WORDS = {
    "order",
    "group",
    "select",
    "table",
    "index",
    "key",
    "values",
    "where",
    "from",
    "user",
    "check",
    "default",
}
PRISMA_SCALARS = {"String", "Boolean", "Int", "BigInt", "Float", "Decimal", "DateTime", "Json", "Bytes"}

STATIC_FOOTER = (
    "本报告仅代表静态结构扫描结果；运行成功不等于业务口径正确、加密已真实落盘或跨租户读写已有效隔离。"
)


@dataclass
class ColumnDef:
    name: str
    raw_type: str
    line: int
    is_pk: bool = False
    is_unique: bool = False
    is_fk: bool = False
    has_comment: bool = False
    has_index: bool = False


@dataclass
class TableDef:
    name: str
    file: str
    line: int
    dialect: str
    columns: List[ColumnDef] = field(default_factory=list)
    pk_cols: List[str] = field(default_factory=list)
    unique_groups: List[List[str]] = field(default_factory=list)
    fk_groups: List[List[str]] = field(default_factory=list)
    indexed_cols: Set[str] = field(default_factory=set)
    has_table_comment: bool = False
    columns_complete: bool = False
    aliases: Set[str] = field(default_factory=set)

    def lookup_keys(self) -> List[str]:
        keys = {self.name.casefold()} | {a.casefold() for a in self.aliases}
        if "." in self.name:
            schema, bare = self.name.rsplit(".", 1)
            if schema.casefold() in {"public", "dbo"} and bare:
                keys.add(bare.casefold())
        return sorted(keys)


@dataclass
class Finding:
    status: str  # passed | defect | manual
    severity: str  # P0 | P1 | P2 | INFO
    rule_id: str
    location: str
    reason: str
    suggestion: str
    p0_candidate: bool = False


def split_top_level(text: str, sep: str = ",") -> List[str]:
    parts: List[str] = []
    buf: List[str] = []
    depth = 0
    in_quote: Optional[str] = None
    prev = ""
    for ch in text:
        if in_quote:
            buf.append(ch)
            if ch == in_quote and prev != "\\":
                in_quote = None
        else:
            if ch in ("'", '"', "`"):
                in_quote = ch
                buf.append(ch)
            elif ch == "(":
                depth += 1
                buf.append(ch)
            elif ch == ")":
                depth = max(0, depth - 1)
                buf.append(ch)
            elif ch == sep and depth == 0:
                parts.append("".join(buf))
                buf = []
            else:
                buf.append(ch)
        prev = ch
    if buf:
        parts.append("".join(buf))
    return parts


def strip_ident(raw: str) -> str:
    return raw.strip().strip('`"[]')


# Mask data literals and comments before looking for SQL statements. Preserve positions.
SQL_NOISE = re.compile(
    r"--[^\n]*|/\*.*?\*/|'(?:''|\\.|[^'])*'|(?P<tag>\$(?:[A-Za-z_][A-Za-z_0-9]*)?\$).*?(?P=tag)", re.DOTALL
)


def sql_structure(text):
    def mask(match):
        word = match[0]
        padding = re.sub(r"[^\n]", " ", word)
        return "'" + padding[1:-1] + "'" if word.startswith("'") and len(word) >= 2 else padding

    return SQL_NOISE.sub(mask, text)


def load_policy(path):
    """Read only explicit local agreements. Source locations are resolved relative to the policy."""
    policy = {"fields": {}, "tables": {}}
    if path is None:
        return policy

    def unique_entries(pairs):
        entries = {}
        for name, value in pairs:
            if name in entries:
                raise ValueError(f"约定中出现重复字段或对象：{name}")
            entries[name] = value
        return entries

    obj = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_entries)
    if not isinstance(obj, dict) or obj.keys() - policy.keys():
        raise ValueError("约定的顶层字段只接受 fields 与 tables。")
    for section in policy:
        rules = obj.get(section, {})
        if not isinstance(rules, dict):
            raise ValueError(f"{section} 应为对象。")
        for target, rule in rules.items():
            if not target.strip() or not isinstance(rule, dict):
                raise ValueError(f"无效的规则对象 {target!r}")
            key = target.strip().casefold()
            if key in policy[section]:
                raise ValueError(f"重复的规则对象 {target}")
            source = rule.get("source")
            if not isinstance(source, str) or not source.strip():
                raise ValueError(f"{target} 缺少规则出处 source")
            location = re.fullmatch(r"(.+?):([1-9]\d*)", source)
            origin = path.parent / (location[1] if location else source)
            if not origin.is_file():
                raise ValueError(f"{target} 的规则出处不存在：{source}")
            if location:
                with origin.open(encoding="utf-8-sig") as stream:
                    if not any(i == int(location[2]) for i, _ in enumerate(stream, 1)):
                        raise ValueError(f"{target} 的规则出处行号越界：{source}")
            if section == "fields":
                valid = (
                    "." in key
                    and rule.keys() <= {"numeric", "source"}
                    and rule.get("numeric") in ("exact", "approximate")
                )
            else:
                scope = rule.get("scope")
                valid = (
                    rule.keys() <= {"scope", "tenant_column", "source"}
                    and scope in ("global", "tenant")
                    and (
                        isinstance(rule.get("tenant_column"), str) and bool(rule["tenant_column"].strip())
                        if scope == "tenant"
                        else "tenant_column" not in rule
                    )
                )
            if not valid:
                raise ValueError(
                    f"约定无效：{target}。数值规则接受 exact/approximate；表规则接受 global 或带 tenant_column 的 tenant。"
                )
            policy[section][key] = rule
    return policy


def parse_sql_file(path: Path, rel: str) -> List[TableDef]:
    content = path.read_text(encoding="utf-8", errors="replace")
    cleaned = sql_structure(content)

    tables: List[TableDef] = []
    create_re = re.compile(
        r"\bCREATE\s+(?:(?:TEMP(?:ORARY)?|UNLOGGED)\s+)?TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?"
        r"([`\"\[\]\w.]+)\s*\(",
        re.IGNORECASE,
    )

    commented_tables: Set[str] = set()
    commented_cols: Set[Tuple[str, str]] = set()
    for m in re.finditer(
        r"\bCOMMENT\s+ON\s+TABLE\s+([`\"\[\]\w.]+)\s+IS\s+'", cleaned, re.IGNORECASE
    ):
        commented_tables.add(strip_ident(m.group(1).split(".")[-1]).lower())
    for m in re.finditer(
        r"\bCOMMENT\s+ON\s+COLUMN\s+([`\"\[\]\w.]+)\s+IS\s+'", cleaned, re.IGNORECASE
    ):
        parts = [strip_ident(p).lower() for p in m.group(1).split(".")]
        if len(parts) >= 2:
            commented_cols.add((parts[-2], parts[-1]))

    for m in create_re.finditer(cleaned):
        tname = ".".join(strip_ident(part) for part in m.group(1).split("."))
        start_line = cleaned[: m.start()].count("\n") + 1
        idx = m.end()
        depth = 1
        in_quote: Optional[str] = None
        while idx < len(cleaned) and depth > 0:
            ch = cleaned[idx]
            if in_quote:
                if ch == in_quote and cleaned[idx - 1] != "\\":
                    in_quote = None
            else:
                if ch in ("'", '"', "`"):
                    in_quote = ch
                elif ch == "(":
                    depth += 1
                elif ch == ")":
                    depth -= 1
            idx += 1
        if depth != 0:
            raise ValueError(f"Unbalanced parentheses in CREATE TABLE {tname}")
        body = cleaned[m.end() : idx - 1]
        tail_end = cleaned.find(";", idx)
        tail = cleaned[idx : tail_end if tail_end != -1 else idx + 200]

        tdef = TableDef(
            name=tname,
            file=rel,
            line=start_line,
            dialect="sql",
            columns_complete=True,
            has_table_comment=bool(re.search(r"\bCOMMENT\s*=", tail, re.IGNORECASE))
            or (tname.lower() in commented_tables),
        )

        body_offset = m.end()
        cursor = 0
        for item in split_top_level(body, ","):
            stripped = item.strip()
            item_pos = body.find(item, cursor)
            cursor = item_pos + len(item) if item_pos != -1 else cursor
            item_line = cleaned[: body_offset + max(0, item_pos)].count("\n") + 1
            if not stripped:
                continue

            upper = stripped.upper()
            if re.match(r"^(LIKE|INHERITS|PERIOD)\b", upper):
                tdef.columns_complete = False
                continue
            if re.match(r"^(CONSTRAINT\s+\S+\s+)?PRIMARY\s+KEY\b", upper):
                cols_m = re.search(r"\(([^)]+)\)", stripped)
                if cols_m:
                    tdef.pk_cols.extend(strip_ident(c) for c in cols_m.group(1).split(",") if c.strip())
                continue
            if re.match(r"^(CONSTRAINT\s+\S+\s+)?UNIQUE\b", upper):
                cols_m = re.search(r"\(([^)]+)\)", stripped)
                if cols_m:
                    grp = [strip_ident(c) for c in cols_m.group(1).split(",") if c.strip()]
                    tdef.unique_groups.append(grp)
                    tdef.indexed_cols.update(grp)
                continue
            if re.match(r"^(CONSTRAINT\s+\S+\s+)?FOREIGN\s+KEY\b", upper):
                cols_m = re.search(r"FOREIGN\s+KEY\s*\(([^)]+)\)", stripped, re.IGNORECASE)
                if cols_m:
                    tdef.fk_groups.append([strip_ident(c) for c in cols_m.group(1).split(",") if c.strip()])
                continue
            if re.match(r"^(KEY|INDEX|FULLTEXT|SPATIAL|CHECK|EXCLUDE)\b", upper):
                cols_m = re.search(r"\(([^)]+)\)", stripped)
                if cols_m and re.match(r"^(KEY|INDEX)\b", upper):
                    tdef.indexed_cols.update(
                        strip_ident(c.split()[0]) for c in cols_m.group(1).split(",") if c.strip()
                    )
                continue

            cm = re.match(
                r'^([`"\[]?[A-Za-z_][A-Za-z0-9_]*[`"\]]?)\s+([A-Za-z][A-Za-z0-9_]*(?:\s+PRECISION)?)',
                stripped,
            )
            if not cm:
                tdef.columns_complete = False
                continue
            cname = strip_ident(cm.group(1))
            ctype = cm.group(2).upper()
            is_pk = bool(re.search(r"\bPRIMARY\s+KEY\b", upper))
            is_uniq = bool(re.search(r"\bUNIQUE\b", upper))
            is_fk = bool(re.search(r"\bREFERENCES\b", upper))
            has_cmt = bool(re.search(r"\bCOMMENT\s+'", stripped, re.IGNORECASE)) or (
                (tname.lower(), cname.lower()) in commented_cols
            )
            if is_pk:
                tdef.pk_cols.append(cname)
            if is_uniq:
                tdef.unique_groups.append([cname])
                tdef.indexed_cols.add(cname)
            if is_fk:
                tdef.fk_groups.append([cname])
            tdef.columns.append(
                ColumnDef(
                    name=cname,
                    raw_type=ctype,
                    line=item_line,
                    is_pk=is_pk,
                    is_unique=is_uniq,
                    is_fk=is_fk,
                    has_comment=has_cmt,
                    has_index=is_pk or is_uniq,
                )
            )

        pk_set = {c.lower() for c in tdef.pk_cols}
        fk_set = {c.lower() for grp in tdef.fk_groups for c in grp}
        idx_set = {c.lower() for c in tdef.indexed_cols}
        for col in tdef.columns:
            if col.name.lower() in pk_set:
                col.is_pk = True
                col.has_index = True
            if col.name.lower() in fk_set:
                col.is_fk = True
            if col.name.lower() in idx_set:
                col.has_index = True
        if tdef.columns:
            tables.append(tdef)

    for m in re.finditer(
        r"\bCREATE\s+(?:UNIQUE\s+)?INDEX\s+(?:IF\s+NOT\s+EXISTS\s+)?\S+\s+ON\s+([`\"\[\]A-Za-z0-9_.]+)\s*\(([^)]+)\)",
        cleaned,
        re.IGNORECASE,
    ):
        tname = strip_ident(m.group(1).split(".")[-1]).lower()
        cols = [strip_ident(c.split()[0]).lower() for c in m.group(2).split(",") if c.strip()]
        for t in tables:
            if t.name.lower() == tname:
                t.indexed_cols.update(cols)
                for c in t.columns:
                    if c.name.lower() in cols:
                        c.has_index = True
    return tables


def parse_prisma_file(path: Path, rel: str) -> List[TableDef]:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    enum_names: Set[str] = set()
    for line in lines:
        em = re.match(r"^\s*enum\s+([A-Za-z_][A-Za-z0-9_]*)\s*\{", line)
        if em:
            enum_names.add(em.group(1))

    tables: List[TableDef] = []
    i = 0
    while i < len(lines):
        mm = re.match(r"^\s*model\s+([A-Za-z_][A-Za-z0-9_]*)\s*\{", lines[i])
        if not mm:
            i += 1
            continue
        model_name = mm.group(1)
        start_line = i + 1
        has_tcmt = i > 0 and lines[i - 1].lstrip().startswith("///")
        tdef = TableDef(
            name=model_name,
            file=rel,
            line=start_line,
            dialect="prisma",
            has_table_comment=has_tcmt,
            aliases={model_name},
        )

        i += 1
        prev_doc = False
        while i < len(lines) and not re.match(r"^\s*\}", lines[i]):
            raw = lines[i]
            stripped = raw.strip()
            lineno = i + 1
            i += 1
            if not stripped:
                prev_doc = False
                continue
            if stripped.startswith("///"):
                prev_doc = True
                continue
            if stripped.startswith("//"):
                continue

            if stripped.startswith("@@id("):
                m_cols = re.search(r"\[([^\]]+)\]", stripped)
                if m_cols:
                    tdef.pk_cols.extend(c.strip() for c in m_cols.group(1).split(",") if c.strip())
                prev_doc = False
                continue
            if stripped.startswith("@@unique("):
                m_cols = re.search(r"\[([^\]]+)\]", stripped)
                if m_cols:
                    grp = [c.strip() for c in m_cols.group(1).split(",") if c.strip()]
                    tdef.unique_groups.append(grp)
                    tdef.indexed_cols.update(grp)
                prev_doc = False
                continue
            if stripped.startswith("@@index("):
                m_cols = re.search(r"\[([^\]]+)\]", stripped)
                if m_cols:
                    tdef.indexed_cols.update(
                        c.strip().split("(")[0] for c in m_cols.group(1).split(",") if c.strip()
                    )
                prev_doc = False
                continue
            if stripped.startswith("@@map("):
                m_map = re.search(r'@@map\("([^"]+)"\)', stripped)
                if m_map:
                    mapped = m_map.group(1)
                    tdef.aliases.add(mapped)
                    tdef.name = f"{model_name}({mapped})"
                prev_doc = False
                continue
            if stripped.startswith("@@"):
                prev_doc = False
                continue

            rel_m = re.search(r"@relation\([^)]*fields:\s*\[([^\]]+)\]", stripped)
            if rel_m:
                tdef.fk_groups.append([c.strip() for c in rel_m.group(1).split(",") if c.strip()])
                prev_doc = False
                continue

            fm = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s+([A-Za-z_][A-Za-z0-9_?]*(?:\[\])?)", stripped)
            if not fm:
                prev_doc = False
                continue
            fname = fm.group(1)
            ftype_raw = fm.group(2)
            base_type = ftype_raw.rstrip("?[]")
            if ftype_raw.endswith("[]") or (base_type not in PRISMA_SCALARS and base_type not in enum_names):
                prev_doc = False
                continue

            db_m = re.search(r"@db\.([A-Za-z0-9_]+)", stripped)
            mapped_type = base_type.upper()
            if db_m:
                db_t = db_m.group(1).upper()
                if "DECIMAL" in db_t or "NUMERIC" in db_t:
                    mapped_type = "DECIMAL"
                elif "FLOAT" in db_t or "DOUBLE" in db_t or "REAL" in db_t:
                    mapped_type = "FLOAT"
                elif "TEXT" in db_t:
                    mapped_type = "TEXT"
                elif "JSON" in db_t:
                    mapped_type = "JSON"
            elif base_type == "Float":
                mapped_type = "FLOAT"
            elif base_type == "Decimal":
                mapped_type = "DECIMAL"
            elif base_type == "Json":
                mapped_type = "JSON"

            inline_cmt = "//" in stripped
            is_pk = "@id" in stripped
            is_uniq = "@unique" in stripped
            if is_pk:
                tdef.pk_cols.append(fname)
            if is_uniq:
                tdef.unique_groups.append([fname])
                tdef.indexed_cols.add(fname)

            tdef.columns.append(
                ColumnDef(
                    name=fname,
                    raw_type=mapped_type,
                    line=lineno,
                    is_pk=is_pk,
                    is_unique=is_uniq,
                    has_comment=prev_doc or inline_cmt,
                    has_index=is_pk or is_uniq,
                )
            )
            prev_doc = False

        pk_set = {c.lower() for c in tdef.pk_cols}
        fk_set = {c.lower() for grp in tdef.fk_groups for c in grp}
        idx_set = {c.lower() for c in tdef.indexed_cols}
        for col in tdef.columns:
            if col.name.lower() in pk_set:
                col.is_pk = True
                col.has_index = True
            if col.name.lower() in fk_set:
                col.is_fk = True
            if col.name.lower() in idx_set:
                col.has_index = True
        if tdef.columns:
            tables.append(tdef)
        i += 1
    return tables


def parse_sqlalchemy_file(path: Path, rel: str) -> List[TableDef]:
    content = path.read_text(encoding="utf-8", errors="replace")
    if "Column(" not in content and "mapped_column(" not in content:
        return []
    lines = content.splitlines()
    tables: List[TableDef] = []
    cur: Optional[TableDef] = None
    for idx, line in enumerate(lines, 1):
        cm = re.match(r"^class\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(", line)
        if cm:
            if cur and cur.columns:
                tables.append(cur)
            cur = TableDef(name=cm.group(1), file=rel, line=idx, dialect="sqlalchemy", aliases={cm.group(1)})
            continue
        if cur is None:
            continue
        tm = re.search(r'__tablename__\s*=\s*[\'"]([^\'"]+)[\'"]', line)
        if tm:
            cur.name = tm.group(1)
            cur.aliases.add(tm.group(1))
            continue
        fm = re.match(r"^\s+([A-Za-z_][A-Za-z0-9_]*)\s*(?::[^=]+)?=\s*(?:mapped_column|Column)\((.+)", line)
        if fm:
            cname = fm.group(1)
            rest = fm.group(2)
            ctype = "UNKNOWN"
            for cand in (
                "Numeric",
                "DECIMAL",
                "Float",
                "JSONB",
                "JSON",
                "Text",
                "String",
                "Integer",
                "BigInteger",
                "DateTime",
                "Boolean",
            ):
                if re.search(rf"\b{cand}\b", rest, re.IGNORECASE):
                    ctype = cand.upper()
                    break
            is_pk = "primary_key=True" in rest
            is_uniq = "unique=True" in rest
            is_fk = "ForeignKey(" in rest
            has_idx = is_pk or is_uniq or ("index=True" in rest)
            has_cmt = "comment=" in rest
            if is_pk:
                cur.pk_cols.append(cname)
            if is_fk:
                cur.fk_groups.append([cname])
            if has_idx:
                cur.indexed_cols.add(cname)
            cur.columns.append(
                ColumnDef(
                    name=cname,
                    raw_type=ctype,
                    line=idx,
                    is_pk=is_pk,
                    is_unique=is_uniq,
                    is_fk=is_fk,
                    has_comment=has_cmt,
                    has_index=has_idx,
                )
            )
    if cur and cur.columns:
        tables.append(cur)
    return tables


def matches_any(name: str, patterns: Sequence[str]) -> bool:
    lname = name.lower()
    return any(re.search(p, lname) for p in patterns)


def find_table_policy(t: TableDef, policy: dict):
    hits = [(key, policy["tables"][key]) for key in t.lookup_keys() if key in policy["tables"]]
    if not hits:
        return None, []
    signatures = {
        (rule["scope"], (rule.get("tenant_column") or "").strip().casefold()) for _, rule in hits
    }
    if len(signatures) == 1:
        sources = sorted({rule["source"] for _, rule in hits})
        merged = dict(hits[0][1])
        merged["source"] = "；".join(sources)
        return merged, []
    return None, hits


def find_field_policy(t: TableDef, col_name: str, policy: dict):
    col_key = col_name.casefold()
    hits = [
        (f"{tkey}.{col_key}", policy["fields"][f"{tkey}.{col_key}"])
        for tkey in t.lookup_keys()
        if f"{tkey}.{col_key}" in policy["fields"]
    ]
    if not hits:
        return None, []
    signatures = {rule["numeric"] for _, rule in hits}
    if len(signatures) == 1:
        sources = sorted({rule["source"] for _, rule in hits})
        merged = dict(hits[0][1])
        merged["source"] = "；".join(sources)
        return merged, []
    return None, hits


def evaluate_tables(
    tables: Sequence[TableDef],
    tenant_isolation: str,
    extra_sensitive: Sequence[str],
    skip_comments: bool,
    policy: dict,
) -> List[Finding]:
    findings: List[Finding] = []
    sens_patterns = list(SENSITIVE_PATTERNS) + [re.escape(k.lower()) for k in extra_sensitive if k.strip()]

    for t in tables:
        table_rule, table_conflicts = find_table_policy(t, policy)
        col_names_lower = {c.name.casefold() for c in t.columns}

        if table_conflicts:
            detail = "；".join(
                f"{k} -> {r['scope']}"
                + (f"({r['tenant_column']})" if r.get("tenant_column") else "")
                + f"（依据 {r['source']}）"
                for k, r in table_conflicts
            )
            findings.append(
                Finding(
                    "manual",
                    "P0",
                    "RULE-04",
                    f"{t.file}:{t.name} (L{t.line})",
                    f"同一表不同别名绑定了冲突的表归属约定：{detail}",
                    "将冲突双方依据提交有权确认业务口径的负责人裁定。",
                    True,
                )
            )
        elif table_rule and table_rule["scope"] == "global":
            findings.append(
                Finding(
                    "passed",
                    "INFO",
                    "RULE-04",
                    f"{t.file}:{t.name} (L{t.line})",
                    f"项目已将本表列为全局共享，机构列检查不适用。依据 {table_rule['source']}",
                    "",
                )
            )
        elif table_rule and table_rule["scope"] == "tenant":
            loc = f"{t.file}:{t.name} (L{t.line})"
            tenant_col = table_rule["tenant_column"]
            source = table_rule["source"]
            if tenant_isolation in ("separate_db", "separate_schema"):
                findings.append(
                    Finding(
                        "manual",
                        "P0",
                        "RULE-04",
                        loc,
                        f"表级共享列约定与本次隔离模式不一致。依据 {source}",
                        "先核对本次环境的隔离方式。",
                        True,
                    )
                )
            elif tenant_col.casefold() not in col_names_lower:
                findings.append(
                    Finding(
                        "defect",
                        "P0",
                        "RULE-04",
                        loc,
                        f"本表应逐行按 {tenant_col} 隔离，定义缺此列。依据 {source}",
                        "核对目标版本并落实该表已确认的隔离约定。",
                    )
                )
            else:
                findings.append(
                    Finding(
                        "passed",
                        "INFO",
                        "RULE-04",
                        loc,
                        f"定义包含已约定的列 {tenant_col}。依据 {source}",
                        "跨机构访问的实际效果由运行证据确认。",
                    )
                )
                for group in t.unique_groups:
                    if not any(c.casefold() == tenant_col.casefold() for c in group):
                        findings.append(
                            Finding(
                                "manual",
                                "INFO",
                                "RULE-04",
                                loc,
                                f"唯一键 {group} 未含隔离列。",
                                "核实该键应该全局唯一还是机构内唯一。",
                            )
                        )
                if t.fk_groups:
                    findings.append(
                        Finding(
                            "manual",
                            "P0",
                            "RULE-04",
                            loc,
                            "本表存在关联；仅凭字段不能证明跨机构访问的效果。",
                            "查关联约束和实际允许、拒绝场景。",
                            True,
                        )
                    )
        elif tenant_isolation == "shared_table":
            findings.append(
                Finding(
                    "manual",
                    "INFO",
                    "RULE-04",
                    f"{t.file}:{t.name} (L{t.line})",
                    "本次采用共享表模式，该表的适用范围未指定。",
                    "由项目约定确认是全局表还是机构私有表，并指明实际隔离列。",
                )
            )

        # RULE-05: Audit columns
        if not table_rule or table_rule["scope"] != "global":
            missing_audit = [
                c
                for c in ("created_at", "updated_at")
                if c not in col_names_lower
                and c.replace("_", "") not in {x.replace("_", "") for x in col_names_lower}
            ]
            if missing_audit:
                findings.append(
                    Finding(
                        status="defect",
                        severity="P1",
                        rule_id="RULE-05",
                        location=f"{t.file}:{t.name} (L{t.line})",
                        reason=f"缺少基础审计时间列 {missing_audit}（可按 profile.md 协商）",
                        suggestion="按项目约定补充审计时间戳与操作人列，或登记豁免",
                    )
                )

        # RULE-06: Table comment
        if not skip_comments and not t.has_table_comment:
            findings.append(
                Finding(
                    status="defect",
                    severity="P1",
                    rule_id="RULE-06",
                    location=f"{t.file}:{t.name} (L{t.line})",
                    reason="表定义缺少业务注释",
                    suggestion="补充表业务语义注释或在项目字典中登记映射",
                )
            )

        for col in t.columns:
            loc = f"{t.file}:{t.name}.{col.name} (L{col.line})"
            cname_l = col.name.lower()
            ctype_u = col.raw_type.upper()

            # RULE-01: Sensitive column -> ALWAYS manual verification (never auto-pass or auto-P0)
            if matches_any(col.name, sens_patterns):
                findings.append(
                    Finding(
                        status="manual",
                        severity="P0",
                        rule_id="RULE-01",
                        location=loc,
                        reason="列名命中疑似敏感字段词典，静态表结构无法证明保护要求适用性或落库保护状态",
                        suggestion="核实保护要求适用性、应用读写加密/脱敏路径、密钥管理或落盘密文样本后再定论",
                        p0_candidate=True,
                    )
                )

            # A type is observable. Whether it must be exact is a project decision.
            numeric_rule, numeric_conflicts = find_field_policy(t, col.name, policy)
            if numeric_conflicts:
                detail = "；".join(
                    f"{k} -> {r['numeric']}（依据 {r['source']}）" for k, r in numeric_conflicts
                )
                findings.append(
                    Finding(
                        "manual",
                        "P0",
                        "RULE-02",
                        loc,
                        f"同一字段不同别名绑定了冲突的精度约定：{detail}",
                        "将冲突双方依据提交有权确认业务口径的负责人裁定。",
                        True,
                    )
                )
            elif numeric_rule:
                source = numeric_rule["source"]
                if numeric_rule["numeric"] == "approximate":
                    findings.append(
                        Finding(
                            "passed",
                            "INFO",
                            "RULE-02",
                            loc,
                            f"项目允许近似值，声明类型 {ctype_u}。依据 {source}",
                            "",
                        )
                    )
                elif ctype_u in FLOAT_TYPES:
                    findings.append(
                        Finding(
                            "defect",
                            "P0",
                            "RULE-02",
                            loc,
                            f"已约定精确计量，声明的浮点类型为 {ctype_u}。依据 {source}",
                            "按已确认的计量单位和精度选用合适类型。",
                        )
                    )
                elif ctype_u in DECIMAL_TYPES or ctype_u in {"INTEGER", "INT", "BIGINT", "SMALLINT"}:
                    findings.append(
                        Finding(
                            "passed",
                            "INFO",
                            "RULE-02",
                            loc,
                            f"已确认字段的类型为 {ctype_u}；单位与数值范围另核。依据 {source}",
                            "",
                        )
                    )
                else:
                    findings.append(
                        Finding(
                            "manual",
                            "P1",
                            "RULE-02",
                            loc,
                            f"项目要求精确计量；尚不能判断类型 {ctype_u}。依据 {source}",
                            "查该方言类型和最终物理模型。",
                        )
                    )
            elif matches_any(col.name, MONEY_PRECISE_PATTERNS) and ctype_u in FLOAT_TYPES:
                findings.append(
                    Finding(
                        "manual",
                        "INFO",
                        "RULE-02",
                        loc,
                        f"物理类型为 {ctype_u}，当前材料未指定该项精度。",
                        "核对字段字典，若明确用于精确结算再执行精度规则。",
                    )
                )

            # RULE-03: Physical primary key (3-tier separation per ddl-review-and-script-spec.md)
            if col.is_pk:
                if matches_any(col.name, DIRECT_HIGH_SENSITIVE_PK_PATTERNS):
                    findings.append(
                        Finding(
                            status="manual",
                            severity="P0",
                            rule_id="RULE-03",
                            location=loc,
                            reason="非参考表物理主键命中直接高敏身份/生物凭证字段，存在跨表外键扩散与阻断合法暂缺风险",
                            suggestion="核实承载真实个人数据且无法定强制要求后登记 P0 缺陷，改用代理主键 + 业务唯一约束",
                            p0_candidate=True,
                        )
                    )
                elif matches_any(col.name, BUSINESS_NATURAL_PK_PATTERNS):
                    findings.append(
                        Finding(
                            status="manual",
                            severity="P1",
                            rule_id="RULE-03",
                            location=loc,
                            reason="物理主键命中业务编号或个人联络标识（不单凭列名判 P0）",
                            suggestion="分开核查数据保护要求（含儿童/敏感人群）与主键工程风险：项目禁用政策、回查关联范围、多表/对外扩散、合法暂缺与键稳定性后再定级",
                        )
                    )
                else:
                    findings.append(
                        Finding(
                            status="passed",
                            severity="INFO",
                            rule_id="RULE-03",
                            location=loc,
                            reason="已定位物理主键声明；字段身份属性和适用性须按实际用途确认",
                            suggestion="",
                        )
                    )

            # RULE-06: Code/status/type column comments
            if not skip_comments and re.search(r"(_code|_status|_type)$", cname_l) and not col.has_comment:
                findings.append(
                    Finding(
                        status="defect",
                        severity="P1",
                        rule_id="RULE-06",
                        location=loc,
                        reason="编码/状态/类型列缺少值域或标准号注释",
                        suggestion="补充枚举值域或引用标准号注释",
                    )
                )

            # RULE-07: Naming conventions
            if re.match(r"^(is_not_|not_is_)", cname_l) or cname_l in RESERVED_WORDS:
                findings.append(
                    Finding(
                        status="defect",
                        severity="P1",
                        rule_id="RULE-07",
                        location=loc,
                        reason="列名使用双重否定布尔或 SQL 保留字",
                        suggestion="改用正向语义命名并避开 SQL 保留字",
                    )
                )

            # RULE-08: JSON/TEXT large field manual check
            if ctype_u in BIG_TEXT_JSON_TYPES:
                findings.append(
                    Finding(
                        status="manual",
                        severity="P1",
                        rule_id="RULE-08",
                        location=loc,
                        reason=f"大字段类型 {ctype_u} 需核实存储范围说明",
                        suggestion="确认不混入核心统计、关联约束或分级隔离属性，并在字典中写明结构范围",
                    )
                )

            # RULE-09: *_id column index check
            if cname_l.endswith("_id") and not col.is_pk and not col.has_index:
                findings.append(
                    Finding(
                        status="manual",
                        severity="P2",
                        rule_id="RULE-09",
                        location=loc,
                        reason="关联列未在当前定义中发现显式索引声明",
                        suggestion="核对数据库索引与目标主键类型是否一致",
                    )
                )

    return findings


JS_EXTENSIONS = {".ts", ".tsx", ".js", ".jsx", ".mts", ".cts", ".mjs", ".cjs"}
DRIZZLE_MODEL = re.compile(
    r"""(?:from\s+['"]drizzle-orm\b|require\s*\(\s*['"]drizzle-orm\b|\b(?:pgTable(?:Creator)?|mysqlTable(?:Creator)?|sqliteTable(?:Creator)?|singlestoreTable)\s*\()"""
)
NON_STRUCTURAL_ALTER = re.compile(
    r"^\s*(?:OWNER\s+TO\s+\S+|CLUSTER\s+ON\s+\S+|SET\s+WITHOUT\s+CLUSTER|SET\s+TABLESPACE\s+\S+)\s*$",
    re.I,
)


def discover_files(target):
    if target.is_file():
        return [target]
    files = []
    for parent, directories, names in os.walk(target):
        directories[:] = sorted(d for d in directories if d not in SKIP_DIRS)
        for name in sorted(names):
            path = Path(parent) / name
            if path.suffix.lower() in {".sql", ".prisma", ".py"} | JS_EXTENSIONS:
                files.append(path)
    return files


def sql_gaps(text, tables):
    structure = sql_structure(text)
    gaps = []
    identifier = r"([^\s(,;]+)"

    def norm(value):
        return ".".join(strip_ident(part) for part in value.split(".")).casefold()

    for m in re.finditer(
        r"\b(ALTER|DROP|RENAME)\s+TABLE\s+(?:IF\s+EXISTS\s+)?(?:ONLY\s+)?" + identifier, structure, re.I
    ):
        verb = m[1].upper()
        if verb == "ALTER":
            semi = structure.find(";", m.end())
            tail = structure[m.end() : semi if semi != -1 else len(structure)]
            if NON_STRUCTURAL_ALTER.match(tail):
                continue
        gaps.append((norm(m[2]), "存在改变既有表的语句；请提供最终模型或数据库结构导出。", False))
    names = {t.name.casefold() for t in tables}
    for m in re.finditer(
        r"\bCREATE\s+(?:(?:TEMP(?:ORARY)?|UNLOGGED)\s+)?TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?" + identifier,
        structure,
        re.I,
    ):
        if norm(m[1]) not in names:
            gaps.append((norm(m[1]), "存在未完整解析的建表定义。", False))
    if re.search(r"\b(?:INHERITS\s*\(|PARTITION\s+OF|EXECUTE\s|DO\s+(?:[$']|;)|CALL\s+\w)", structure, re.I):
        gaps.append((None, "材料含继承、分区或动态语句，当前定义需要最终结构验证。", True))
    for t in tables:
        if not t.columns_complete:
            gaps.append((t.name.casefold(), "部分列定义无法可靠读取。", False))
    return gaps


def read_industry_keywords(path):
    if not path:
        return []
    text = Path(path).read_text(encoding="utf-8-sig")
    if text.lstrip().startswith(("[", "{")):
        value = json.loads(text)
        if not isinstance(value, list) or any(not isinstance(v, str) or not v.strip() for v in value):
            raise ValueError("行业词典类型无效，应为非空词条的数组或逐行词表。")
        return value
    return [line.strip() for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#")]


def scan_materials(target, policy, expected_files):
    base = target.parent if target.is_file() else target
    tables, gaps, skipped, failures, matched = [], [], [], [], []
    expected = {(base / name).resolve() for name in expected_files}
    if any(not p.is_relative_to(base) for p in expected):
        raise ValueError("--expect-file 应位于本次扫描范围内。")
    for path in sorted(set(discover_files(target)) | expected):
        rel = path.relative_to(base).as_posix()
        try:
            text = path.read_text(encoding="utf-8-sig")
            ext = path.suffix.lower()
            if (
                ext in JS_EXTENSIONS
                and path not in expected
                and not target.is_file()
                and not DRIZZLE_MODEL.search(text)
            ):
                continue
            if (
                ext == ".py"
                and path not in expected
                and not target.is_file()
                and not re.search(r"\b(?:sqlalchemy|mapped_column|Column|Table)\b", text)
            ):
                continue
            matched.append(rel)
            if ext == ".sql":
                parsed = parse_sql_file(path, rel)
                for table, reason, affects_all in sql_gaps(text, parsed):
                    entry = {"file": rel, "table": table, "reason": reason}
                    if affects_all:
                        entry["affects_all"] = True
                    gaps.append(entry)
                if not parsed and not any(g["file"] == rel for g in gaps) and (
                    path in expected
                    or re.search(r"\bCREATE\s+(?:(?:TEMP(?:ORARY)?|UNLOGGED)\s+)?TABLE\b", sql_structure(text), re.I)
                ):
                    gaps.append({"file": rel, "table": None, "reason": "显式纳入或含建表语句的文件未能解析出表定义。"})
            elif ext in {".prisma", ".py"}:
                parsed = (
                    parse_prisma_file(path, rel) if ext == ".prisma" else parse_sqlalchemy_file(path, rel)
                )
                if not parsed and (
                    re.search(r"\b(?:model|mapped_column|Column|Table)\b", text)
                    or target.is_file()
                    or path in expected
                ):
                    gaps.append({"file": rel, "table": None, "reason": "模型定义未能解析。"})
            else:
                parsed = []
                gaps.append(
                    {"file": rel, "table": None, "reason": "此模型格式只识别到材料，尚不支持结构解析。"}
                )
            tables.extend(parsed)
            if not parsed and not any(g["file"] == rel for g in gaps):
                skipped.append(rel)
        except (OSError, UnicodeError, ValueError) as exc:
            if rel not in matched:
                matched.append(rel)
            failures.append({"file": rel, "error": str(exc)})

    table_counts = Counter(t.name.casefold() for t in tables)
    all_known_table_keys: Set[str] = set()
    for t in tables:
        keys = t.lookup_keys()
        all_known_table_keys.update(keys)
        name = t.name.casefold()
        if table_counts[name] > 1 and not any(g["table"] == name for g in gaps):
            gaps.append({"file": t.file, "table": name, "reason": "同名表有多份定义，最终版本尚未确认。"})
        governed = bool(set(keys) & set(policy["tables"])) or any(
            s.rsplit(".", 1)[0] in keys for s in policy["fields"]
        )
        _, table_conflicts = find_table_policy(t, policy)
        if table_conflicts:
            detail = "；".join(f"{k}（{r['source']}）" for k, r in table_conflicts)
            gaps.append(
                {
                    "file": t.file,
                    "table": name,
                    "reason": f"同一表不同别名绑定了冲突约定：{detail}，待有权人裁定。",
                }
            )
        for col in t.columns:
            _, field_conflicts = find_field_policy(t, col.name, policy)
            if field_conflicts:
                detail = "；".join(f"{k}（{r['source']}）" for k, r in field_conflicts)
                gaps.append(
                    {
                        "file": t.file,
                        "table": name,
                        "reason": f"同一字段 {col.name} 不同别名绑定了冲突约定：{detail}，待有权人裁定。",
                    }
                )
        if t.dialect != "sql" and governed:
            gaps.append(
                {
                    "file": t.file,
                    "table": name,
                    "reason": "模型层的局部读取仅供定位；确认项目约定请提供最终建表定义。",
                }
            )
        known = {c.name.casefold() for c in t.columns}
        for field_name in policy["fields"]:
            owner, column = field_name.rsplit(".", 1)
            if owner in keys and column not in known:
                gaps.append(
                    {
                        "file": t.file,
                        "table": name,
                        "reason": f"已确认规则的字段 {field_name} 在本次定义中未解析到。",
                    }
                )
    unmatched = sorted(
        ({s.rsplit(".", 1)[0] for s in policy["fields"]} | set(policy["tables"])) - all_known_table_keys
    )
    coverage = {
        "target": str(target),
        "matched_files": len(matched),
        "matched": matched,
        "parsed_tables": len(tables),
        "skipped_no_table_files": skipped,
        "uncovered": gaps,
        "failed_files": failures,
        "policy_tables_outside_scan": unmatched,
    }
    return tables, coverage


def table_names_may_overlap(left: str, right: str) -> bool:
    left_parts = [p for p in left.casefold().split(".") if p]
    right_parts = [p for p in right.casefold().split(".") if p]
    if not left_parts or not right_parts:
        return False
    shared = min(len(left_parts), len(right_parts))
    return left_parts[-shared:] == right_parts[-shared:]


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="只读核对表结构及有明确依据的项目约定。",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "约定示例\n"
            '{"fields":{"invoice.amount":{"numeric":"exact","source":"dictionary.md:12"}},\n'
            ' "tables":{"sales":{"scope":"tenant","tenant_column":"org_id","source":"scope.md:8"}}}\n'
            "允许近似值用 approximate，全局共享表用 global。source 是相对于约定文件的原件路径，行号可选。\n"
            "项目已有的数据库结构导出优先；对象模型可供取证，相关迁移或新格式未覆盖时返回 2。"
        ),
    )
    parser.add_argument("target", help="SQL 建表定义或模型目录；Drizzle 定义和改表迁移只标记覆盖缺口。")
    parser.add_argument(
        "--expect-file",
        action="append",
        default=[],
        help="应覆盖的相对文件路径，可重复；缺失或格式未知列入未覆盖。",
    )
    parser.add_argument("--policy", type=Path, help="项目已确认的数值和机构归属约定 JSON。缺省时只观察。")
    parser.add_argument(
        "--tenant-isolation",
        choices=("none", "separate_db", "separate_schema", "shared_table"),
        default="none",
        help="Multi-tenant isolation mode (enables RULE-04 checks when set to shared_table)",
    )
    parser.add_argument(
        "--industry-dict",
        help="Optional newline-separated or JSON-array file of extra sensitive column keywords",
    )
    parser.add_argument(
        "--skip-comments",
        action="store_true",
        help="Skip RULE-06 comment checks when comments are maintained in external dictionaries",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit with code 3 when open P0-candidate manual checks remain",
    )
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args(argv)

    target = Path(args.target).resolve()
    try:
        if not target.exists():
            raise ValueError(f"目标不存在：{target}")
        extra_sensitive = read_industry_keywords(args.industry_dict)
        policy = load_policy(args.policy)
        tables, coverage = scan_materials(target, policy, args.expect_file)
    except (OSError, UnicodeError, ValueError) as exc:
        payload = {"exit_code": 2, "status": "未解析或未覆盖", "error": str(exc)}
        print(json.dumps(payload, ensure_ascii=False) if args.as_json else str(exc))
        return 2
    failed_files = coverage["failed_files"]
    skipped_files = coverage["skipped_no_table_files"]
    gaps = coverage["uncovered"]
    findings = []
    for table in tables:
        t_names = [table.name, *sorted(table.aliases)]
        relevant_gap = bool(failed_files) or any(
            g.get("affects_all")
            or (g["table"] is not None and any(table_names_may_overlap(g["table"], tn) for tn in t_names))
            or (g["table"] is None and g["file"] == table.file)
            for g in gaps
        )
        for item in evaluate_tables(
            [table], args.tenant_isolation, extra_sensitive, args.skip_comments, policy
        ):
            if item.status == "defect" and item.rule_id in {"RULE-05", "RULE-06", "RULE-07"}:
                # The check has observed a structure. These conventions are negotiable.
                item.status = "manual"
            if item.status in ("defect", "passed") and (relevant_gap or not table.columns_complete):
                item.status = "manual"
                item.reason += "。本次只有局部定义，最终结构待核。"
                item.p0_candidate = item.severity == "P0"
            findings.append(item)
    passed = [f for f in findings if f.status == "passed"]
    defects = [f for f in findings if f.status == "defect"]
    manual = [f for f in findings if f.status == "manual"]

    p0_defects = [f for f in defects if f.severity == "P0"]
    p0_manual = [f for f in manual if f.p0_candidate]

    if failed_files or gaps or len(tables) == 0:
        exit_code = 2
    elif p0_defects:
        exit_code = 1
    elif args.strict and p0_manual:
        exit_code = 3
    else:
        exit_code = 0

    if args.as_json:
        payload = {
            "coverage": coverage,
            "policy": str(args.policy) if args.policy else None,
            "passed": [asdict(x) for x in passed],
            "defects": [asdict(x) for x in defects],
            "manual_verification": [asdict(x) for x in manual],
            "exit_code": exit_code,
            "scope_statement": STATIC_FOOTER,
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return exit_code

    print("## 1. 扫描覆盖范围")
    print(f"- 目标路径：`{target}`")
    print(
        f"- 匹配文件数：{coverage['matched_files']} ｜ 成功解析表数：{len(tables)} ｜ 解析失败数：{len(failed_files)} ｜ 未含表定义跳过数：{len(skipped_files)}"
    )
    if failed_files:
        for item in failed_files:
            print(f"  - 解析失败：`{item['file']}` -> {item['error']}")
    for gap in gaps:
        print(f"  - 未覆盖 {gap['file']}，{gap['table'] or '影响范围待核'}：{gap['reason']}")
    if skipped_files:
        preview = ", ".join(skipped_files[:10])
        suffix = f" ...（共 {len(skipped_files)} 个）" if len(skipped_files) > 10 else ""
        print(f"  - 跳过（未含可识别表定义）：{preview}{suffix}")

    print("\n## 2. 已验证通过（仅静态结构即可确证项）")
    if not passed:
        print("- 无")
    else:
        print(f"- 共 {len(passed)} 项静态结构规则通过（节选前 20 项）：")
        for item in passed[:20]:
            print(f"  - [{item.rule_id}] {item.location} -> {item.reason}")

    print("\n## 3. 发现缺陷")
    if not defects:
        print("- 无")
    else:
        for item in defects:
            print(
                f"- [{item.severity}][{item.rule_id}] {item.location} -> {item.reason} -> {item.suggestion}"
            )

    print("\n## 4. 需人工核实（启发式命中，须查读写/运行或政策证据）")
    if not manual:
        print("- 无")
    else:
        for item in manual:
            tag = f"{item.severity}-候选" if item.p0_candidate else item.severity
            print(f"- [{tag}][{item.rule_id}] {item.location} -> {item.reason} -> {item.suggestion}")

    print("\n## 5. 退出码与范围声明")
    print(
        f"- 退出码：`{exit_code}`（P0 确认缺陷：{len(p0_defects)}，P0 候选待核实：{len(p0_manual)}，解析失败：{len(failed_files)}）"
    )
    print(f"- 声明：{STATIC_FOOTER}")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
