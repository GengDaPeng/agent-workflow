#!/usr/bin/env python3
"""盘点 Markdown / CSV 表格，按指定字段核对行数、独立对象及状态。只读。"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Table:
    index: int
    heading: str
    line: int
    headers: list[str]
    rows: list[tuple[int, list[str]]]
    boundary_lines: list[int] | None = None

    def description(self):
        return {
            "index": self.index,
            "heading": self.heading,
            "header_line": self.line,
            "lines": f"{self.line}-{self.rows[-1][0] if self.rows else self.line}",
            "headers": self.headers,
            "row_count": len(self.rows),
        }


BLOCK_INTERRUPT = re.compile(
    r"^\s*(?:`{3,}|~{3,}|#{1,6}\s|>|[-*+]\s|\d+[.)]\s|(?:[-*_]\s*){3,}$|<!--)"
)


def markdown_cells(line):
    # A slash-escaped pipe belongs to the cell. Double backslashes escape one another.
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    cells, current = [], []
    i = 0
    while i < len(text):
        char = text[i]
        if char == "\\" and i + 1 < len(text) and text[i + 1] in ("|", "\\"):
            i += 1
            current.append(text[i])
        elif char == "|":
            cells.append("".join(current))
            current = []
        else:
            current.append(char)
        i += 1
    if current or not text.endswith("|"):
        cells.append("".join(current))
    values = [re.sub(r"`([^`]*)`", r"\1", c.strip()) for c in cells]
    return [re.sub(r"\*\*([^*]+)\*\*", r"\1", v).strip() for v in values]


def read_tables(path):
    suffix = path.suffix.lower()
    if suffix == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream, strict=True)
            headers = [c.strip() for c in next(reader, [])]
            rows = []
            while True:
                line = reader.line_num + 1
                values = next(reader, None)
                if values is None:
                    break
                if values:  # a physically empty line is not a CSV record
                    rows.append((line, [v.strip() for v in values]))
        return [Table(0, path.name, 1, headers, rows)] if headers else []
    if suffix not in (".md", ".markdown"):
        raise ValueError("可读取 Markdown 表格或 UTF-8 CSV。其他材料请用已有工具导出，并保留原件对应关系。")

    lines = path.read_text(encoding="utf-8-sig").splitlines()
    tables, heading, fence = [], "", ""
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        mark = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence:
            if re.fullmatch(r"\s*" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}\s*", line):
                fence = ""
            continue
        if mark:
            fence = mark[1]
            continue
        title = re.match(r"^#{1,6}\s+(.+)", line)
        if title:
            heading = title[1].strip()
        if "|" not in line or i >= len(lines) or "|" not in lines[i]:
            continue
        headers, separator = markdown_cells(line), markdown_cells(lines[i])
        if (
            not headers
            or len(headers) != len(separator)
            or not all(re.fullmatch(r":?-{2,}:?", c) for c in separator)
        ):
            continue
        table = Table(len(tables), heading, i, headers, [], [])
        i += 1
        while i < len(lines):
            row_line = lines[i]
            if not row_line.strip() or BLOCK_INTERRUPT.match(row_line):
                break
            if "|" in row_line:
                table.rows.append((i + 1, markdown_cells(row_line)))
                i += 1
                continue
            table.boundary_lines.append(i + 1)
            i += 1
        tables.append(table)
    return tables


def column(headers, name):
    normalized = [h.casefold() for h in headers]
    key = name.strip().casefold()
    exact = [i for i, h in enumerate(normalized) if h == key]
    if len(exact) == 1:
        return exact[0]
    if len(exact) > 1:
        raise ValueError(f"列名 {name!r} 重复出现 {len(exact)} 次，存在歧义，可用表头为 {headers}")
    if name.isdecimal():
        idx = int(name)
        if idx < len(headers):
            return idx
        raise ValueError(f"列 {name!r} 超出索引范围，可用表头为 {headers}")
    candidates = [i for i, h in enumerate(normalized) if key and key in h]
    if len(candidates) != 1:
        raise ValueError(f"列 {name!r} 匹配 {len(candidates)} 项，可用表头为 {headers}")
    return candidates[0]


def extraction(pattern, value):
    if not value or pattern is None:
        return value
    match = pattern.search(value)
    if not match:
        return ""
    # With alternatives, use the first participating capture, never extend it.
    return (
        next((v.strip() for v in match.groups() if v is not None), "") if pattern.groups else match[0].strip()
    )


def ratio(n, d):
    return f"{n}/{d} ({100 * n / d:.2f}%)" if d else None


def evaluate(args):
    tables = read_tables(args.file)
    inventory = [t.description() for t in tables]
    summary = {
        "file": str(args.file),
        "mode": "inventory" if args.list_tables else "count",
        "tables": inventory,
        "tables_scanned": 0,
        "total_rows": None,
        "distinct_ids": None,
        "by_status": [],
        "issues": [],
        "status": "未覆盖",
        "exit_code": 2,
    }
    if args.list_tables:
        if tables:
            summary.update(status="已列出材料", exit_code=0)
        return summary
    if not tables:
        summary["issues"].append("没有可识别的表。")
        return summary
    if args.min_line < 1 or args.max_line is not None and args.max_line < args.min_line:
        raise ValueError("行号范围无效。")
    requested = set(args.table_index)
    if requested - {t.index for t in tables}:
        raise ValueError(f"指定的表不存在，现有表索引为 {[t.index for t in tables]}")
    chosen = [
        t
        for t in tables
        if (not requested or t.index in requested)
        and (not args.section or args.section.casefold() in t.heading.casefold())
        and (not t.rows or t.rows[-1][0] >= args.min_line)
        and (args.max_line is None or t.line <= args.max_line)
    ]
    if not chosen:
        summary["issues"].append("指定范围没有匹配表。")
        return summary
    if not args.id_col or (
        len(chosen) > 1 and not any([requested, args.section, args.min_line > 1, args.max_line is not None])
    ):
        summary.update(status="需确认统计口径")
        summary["issues"].append("请从表清单选择本次范围，并以 --id-col 指定对象字段。多个字段可重复指定。")
        return summary

    id_pattern = re.compile(args.id_regex) if args.id_regex else None
    status_pattern = re.compile(args.inline_status_regex) if args.inline_status_regex else None
    overrides = {}
    for setting in args.status_col_at:
        table, sep, name = setting.partition("=")
        if not sep or not table.isdecimal() or not name or int(table) in overrides:
            raise ValueError("--status-col-at 格式为 表索引=列名或列索引，同一表只指定一次。")
        overrides[int(table)] = name
    if overrides.keys() - {t.index for t in chosen}:
        raise ValueError("状态列覆盖项引用了本次范围之外的表。")
    with_status = args.status_col is not None or bool(overrides)
    if status_pattern and not with_status:
        raise ValueError("提取状态时请明确 --status-col 或 --status-col-at；表达式只作用于所选列。")

    selected, mapping_errors = [], []
    for table in chosen:
        try:
            keys = [column(table.headers, spec) for spec in args.id_col]
            if len(set(keys)) != len(keys):
                raise ValueError("组合编号重复选择了同一列。")
            st_spec = overrides.get(table.index, args.status_col)
            if with_status and st_spec is None:
                raise ValueError("本表尚未指定状态来源。")
            status_col = column(table.headers, st_spec) if st_spec is not None else None
        except ValueError as exc:
            mapping_errors.append(f"表 {table.index}，原件第 {table.line} 行：{exc}")
            continue
        selected.append((table, keys, status_col))
    if mapping_errors:
        summary.update(status="需确认统计口径", issues=mapping_errors)
        return summary

    key_rows, status_keys, status_lines = defaultdict(list), defaultdict(set), defaultdict(list)
    problems, mappings = defaultdict(list), []
    scoped_rows = 0
    for table, keys, status_col in selected:
        scope = [
            (line, cells)
            for line, cells in table.rows
            if line >= args.min_line and (args.max_line is None or line <= args.max_line)
        ]
        mappings.append(
            {
                **table.description(),
                "scoped_rows": len(scope),
                "id_columns": [{"index": i, "header": table.headers[i]} for i in keys],
                "status_column": None
                if status_col is None
                else {"index": status_col, "header": table.headers[status_col]},
            }
        )
        for bline in table.boundary_lines or []:
            if bline >= args.min_line and (args.max_line is None or bline <= args.max_line):
                problems["ambiguous_table_boundary"].append(bline)
        for line, cells in scope:
            scoped_rows += 1
            if len(cells) != len(table.headers):
                problems["width_mismatch"].append(line)
                continue
            key = [cells[i].strip() for i in keys]
            key[0] = extraction(id_pattern, key[0])
            identified = all(key)
            if identified:
                key_rows[tuple(key)].append(line)
            else:
                problems["id_missing_or_unmatched"].append(line)
            if status_col is not None:
                st = extraction(status_pattern, cells[status_col])
                if not st:
                    problems["status_missing_or_unmatched"].append(line)
                else:
                    status_lines[st].append(line)
                    if identified:
                        status_keys[st].add(tuple(key))
    missing_identifiers = bool(
        problems.get("id_missing_or_unmatched")
        or problems.get("width_mismatch")
        or problems.get("ambiguous_table_boundary")
    )
    have_unknowns = any(problems.values())
    distinct = len(key_rows)
    summary.update(
        tables_scanned=len(selected),
        total_rows=scoped_rows,
        known_distinct_ids=distinct,
        distinct_ids=None if missing_identifiers or not scoped_rows else distinct,
        identified_rows=sum(map(len, key_rows.values())),
        coverage={
            "file_rows": sum(len(t.rows) for t in tables),
            "selected_rows": scoped_rows,
            "out_of_scope_rows": sum(len(t.rows) for t in tables) - scoped_rows,
            "problems_by_source_line": dict(problems),
        },
        selection={
            "tables": mappings,
            "min_line": args.min_line,
            "max_line": args.max_line,
            "id_regex": args.id_regex,
            "status_regex": args.inline_status_regex,
        },
        duplicate_groups=[
            {"id": list(key), "lines": lines} for key, lines in key_rows.items() if len(lines) > 1
        ],
    )
    if len(args.id_col) == 1:
        status_at_line = {line: st for st, lines in status_lines.items() for line in lines}
        summary["multi_version_duplicate_ids"] = {
            key[0]: [{"line": line, "status": status_at_line.get(line)} for line in lines]
            for key, lines in key_rows.items()
            if len(lines) > 1
        }
    for st, lines in sorted(status_lines.items()):
        summary["by_status"].append(
            {
                "status": st,
                "lines": lines,
                "row_count": len(lines),
                "row_ratio_same_unit": ratio(len(lines), scoped_rows),
                "known_distinct_ids": len(status_keys[st]),
                "distinct_id_count": None if have_unknowns else len(status_keys[st]),
                "distinct_id_ratio_same_unit": None
                if have_unknowns
                else ratio(len(status_keys[st]), distinct),
            }
        )
    if with_status:
        summary["status_interpretation"] = (
            "对象占比按所选记录中至少出现一次该状态计算，同一对象可出现在多个状态。"
            "认定当前状态或生产采用情况，还需相应有效时点与运行证据。"
        )
    if not scoped_rows:
        summary["issues"].append("原件在所选范围有 0 条数据记录，更大范围的对象总数待核。")
    elif have_unknowns:
        summary.update(status="部分覆盖", exit_code=2)
        if problems.get("ambiguous_table_boundary"):
            summary["issues"].append(
                "紧接表尾存在不含竖线的非空行，疑似省略尾列或表块边界不清，请空行分隔或导出明确范围的 CSV。"
            )
        summary["issues"].append("已保留缺项所在行。状态行数占比仅说明该状态在所选全部行中已观察到多少。")
    else:
        summary.update(status="已完成所选范围的计数", exit_code=0)
    return summary


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", type=Path)
    cli.add_argument("--list-tables", action="store_true", help="列出表头、所在章节、行数和索引")
    cli.add_argument("--table-index", type=int, action="append", default=[], help="选择一张表，可重复")
    cli.add_argument("--section", help="按最近的标题筛选表")
    cli.add_argument("--min-line", type=int, default=1)
    cli.add_argument("--max-line", type=int)
    cli.add_argument(
        "--id-col", action="append", help="对象列，按表头或从 0 起的索引选择；重复指定即组合编号"
    )
    cli.add_argument("--id-regex", help="从第一个编号列中提取编号，未匹配的行仍计入总行数")
    cli.add_argument("--status-col", help="本次使用的状态来源列；省略时只计对象和行")
    cli.add_argument(
        "--status-col-at", action="append", default=[], help="表索引=列，适用于同一材料内的异构表头"
    )
    cli.add_argument("--inline-status-regex", help="只在指定的状态列提取状态")
    cli.add_argument("--json", action="store_true")
    args = cli.parse_args()
    try:
        result = evaluate(args)
    except (OSError, UnicodeError, csv.Error, re.error, ValueError) as exc:
        result = {"file": str(args.file), "status": "未解析或未覆盖", "issues": [str(exc)], "exit_code": 2}
    if args.json:
        output = result["tables"] if args.list_tables and result["exit_code"] == 0 else result
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        print(f"{result['status']} · {args.file}")
        for msg in result.get("issues", []):
            print(msg)
        if "selection" in result:
            print(
                f"所选行 {result['total_rows']}，已识别对象 {result['known_distinct_ids']}，对象总数 {result['distinct_ids'] if result['distinct_ids'] is not None else '待核'}"
            )
            for m in result["selection"]["tables"]:
                print(
                    f"表 {m['index']} L{m['header_line']}，编号 {m['id_columns']}，状态 {m['status_column']}"
                )
            print("覆盖明细", json.dumps(result["coverage"], ensure_ascii=False))
            if result.get("status_interpretation"):
                print(result["status_interpretation"])
            for st in result["by_status"]:
                print(
                    st["status"],
                    st["row_ratio_same_unit"],
                    "对象占比",
                    st["distinct_id_ratio_same_unit"] or "待核",
                )
        else:
            for table in result.get("tables", []):
                print(
                    f"表 {table['index']} L{table['header_line']} {table['heading']}，{table['row_count']} 行，列 {table['headers']}"
                )
    return result["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
