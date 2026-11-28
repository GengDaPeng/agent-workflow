#!/usr/bin/env python3
"""
Pre-Delivery Deliverable & Critic-Handoff Mechanical Linter (Zero-Dependency, Read-Only).

Modes:
  --mode report   : Verify cited file:line references against workspace, flag decision vs
                    evidence-gap tension, audit percentages/ratios with exact Fraction math,
                    and warn on wording/classification risks.
  --mode handoff  : Verify Main-Agent -> Critic-Subagent handoff neutrality against
                    lenses/verification-gate.md (4 required non-empty fields, isolated
                    user request & draft blocks, warning on extra leading cues).

Exit codes:
  0: clean (or warnings only without --strict)
  1: hard violations detected (or warnings under --strict)
  2: input file / workspace error
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple


@dataclass
class Issue:
    level: str  # ERROR | WARN
    code: str
    line: int
    message: str
    snippet: str = ""


FILE_LINE_RE = re.compile(
    r"(?:`|(?<=[\s（(【|、，；：]))([A-Za-z0-9_\u4e00-\u9fff./-]+\.(?:ts|tsx|js|jsx|py|sql|prisma|md|json|yaml|yml|java|go|kt|rs)):(\d+)(?:[-–](\d+))?(?:`|(?=[\s）)】，。,;；、|]))"
)

STRONG_CLAIM_RE = re.compile(
    r"(会上直接引用|直接引用|直接放行|予以放行|结论[：:]\s*放行|已实测|性能不随|经运行验证（生产）|生产运行已验证|生产激活|整体合规)"
)
PREREQ_INLINE_RE = re.compile(r"(前提|须先|需先|先确认|条件|完成后|核对后|满足以下|仅当)")
EVIDENCE_GAP_RE = re.compile(
    r"(未实测|无运行回执|缺少.*运行|缺生产|尚未实施|未经运行验证|仅.*测试源码|仅有.*源码|待核实|待实测|待测|未见.*执行回执|全线\s*PENDING)"
)
PERCENT_RE = re.compile(r"(?:[≈约]\s*)?(?<![\d.])\d+(?:\.\d+)?[%％]")
RATIO_CONTEXT_RE = re.compile(r"(\d+\s*[/÷]\s*\d+|分子|分母|待测|阈值|目标|≥|<=|>=|≤)")

FRACTION = r"(?<![\d./÷])(?P<num>\d+)\s*[/÷]\s*(?P<den>\d+)(?![\d./÷])"
EQUATION = re.compile(FRACTION + r"\s*(?:=|＝|等于|[（(])\s*$")
LABEL_RATIO = re.compile(
    r"(?P<verb>完成|复核|覆盖|通过|合格|达标|生效|激活)\s*"
    + FRACTION
    + r"\s*[,，]\s*(?:(?P=verb)率|占比|比例)\s*(?:为|是|=|＝)?\s*$"
)
FIELD_LINE = re.compile(
    r"^\s*(?:[-*]\s+)?(?:\*\*)?(原始请求|待复核初稿|初稿|核查材料|验收标准)(?:\*\*)?\s*[：:]\s*(?:\*\*)?(.*)$"
)
QUOTATION = re.compile(r"“[^”]*”|「[^」]*」|‘[^’]*’|`[^`]*`")


def quote_mask(line):
    """Keep positions so each percentage can be attributed to prose or a quotation."""
    return QUOTATION.sub(lambda match: " " * len(match[0]), line)


def fence_step(line, fence):
    mark = re.match(r"^\s*(`{3,}|~{3,})", line)
    if not mark:
        return fence, False
    if not fence:
        return mark[1], True
    if mark[1][0] == fence[0] and len(mark[1]) >= len(fence) and not line[mark.end() :].strip():
        return "", True
    return fence, True


def percentage_check(line, percent):
    """Verify exact paired ratios; for approximate figures report factual value and delta without guessing rounding rules."""
    prefix = re.sub(r"[\*_~]+\s*$", "", line[: percent.start()])
    match = EQUATION.search(prefix) or LABEL_RATIO.search(prefix)
    if not match:
        return "待核对", None
    denominator = int(match["den"])
    if denominator == 0:
        return "分母为零", "比例的分母为零，需写明不适用或待测。"
    raw_pct = percent[0].lstrip()
    is_approx = raw_pct.startswith(("约", "≈"))
    display = raw_pct.lstrip("约≈").strip().rstrip("%％")
    places = len(display.partition(".")[2])
    calculated = Fraction(int(match["num"]) * 100, denominator)
    if is_approx:
        exact_val = float(calculated)
        shown_val = float(Fraction(display))
        delta = shown_val - exact_val
        return (
            "待核对",
            f"近似比例待核：{match['num']}/{denominator} 实值为 {exact_val:.2f}%，报告写 {raw_pct}（相差 {delta:+.2f} 个百分点），请按适用取整规则复核。",
        )
    # Exact display: allow normal rounding at the precision actually printed.
    matches = abs(Fraction(display) - calculated) <= Fraction(1, 2 * 10**places)
    if matches:
        return "算术相符", None
    return "算术不符", f"{match['num']}/{denominator} 与所写 {display}% 不符。"


HANDOFF_LEADING_PATTERNS = [
    (r"重点可查|重点反查|请重点核查|请重点检查", "包含引导性重点审查范围限定"),
    (r"待核结论|以下\s*\d+\s*项结论|验证以下|请确认以下", "主代理预先圈定了待核结论清单"),
    (r"按以下格式输出|请按如下模板返回|输出格式要求", "主代理自定义了替代门禁的验收输出格式"),
]


def resolve_cited_file(rel_str: str, workspace: Path) -> Optional[Path]:
    direct = (workspace / rel_str).resolve()
    try:
        direct.relative_to(workspace)
        if direct.is_file():
            return direct
    except ValueError:
        return None
    return None


def lint_report(path: Path, workspace: Optional[Path]) -> Tuple[List[Issue], Dict[str, object]]:
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not any(line.strip() for line in lines):
        raise ValueError("终稿为空，没有可审查的内容。")
    issues: List[Issue] = []

    strong_lines: List[Tuple[int, str]] = []
    gap_lines: List[Tuple[int, str]] = []
    percent_audit: List[Dict[str, object]] = []
    cited_checked = 0
    cited_missing = 0
    cited_oob = 0
    fence = ""

    for lineno, line in enumerate(lines, 1):
        stripped = line.strip()
        fence, delimiter = fence_step(line, fence)
        literal = bool(fence or delimiter or stripped.startswith(">"))
        prose = " " * len(line) if literal else quote_mask(line)

        # L1: Verify cited file:line paths when workspace is supplied
        if workspace is not None:
            for m in FILE_LINE_RE.finditer(line):
                rel_p, start_s, end_s = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
                cited_checked += 1
                resolved = resolve_cited_file(rel_p, workspace)
                if resolved is None:
                    cited_missing += 1
                    issues.append(
                        Issue(
                            level="ERROR",
                            code="L1-PATH-MISSING",
                            line=lineno,
                            message=f"引用的文件在工作区中不存在：{rel_p}",
                            snippet=stripped[:100],
                        )
                    )
                else:
                    total_ln = len(resolved.read_text(encoding="utf-8-sig").splitlines())
                    if start_s < 1 or end_s > total_ln or start_s > end_s:
                        cited_oob += 1
                        issues.append(
                            Issue(
                                level="ERROR",
                                code="L1-LINE-OOB",
                                line=lineno,
                                message=f"引用行号越界：{rel_p}:{start_s}-{end_s}（文件实际共 {total_ln} 行）",
                                snippet=stripped[:100],
                            )
                        )

        # L2: Collect strong claims and evidence gaps
        if STRONG_CLAIM_RE.search(line):
            # Ignore negated forms like "不能直接引用" / "不直接放行" / "不能称整体合规"
            if not re.search(
                r"(不能|不得|尚未|不可|无法|不应|不要|不单独|不构成).{0,8}" + STRONG_CLAIM_RE.pattern, line
            ):
                strong_lines.append((lineno, stripped[:100]))
                if re.search(
                    r"(直接引用|直接放行|予以放行|结论[：:]\s*放行)", line
                ) and not PREREQ_INLINE_RE.search(line):
                    issues.append(
                        Issue(
                            level="WARN",
                            code="L2-PREREQ-DETACHED",
                            line=lineno,
                            message="出现放行或直接采用表述但同句未写明成立前提，请核对 V3（有前提须写进同一句）",
                            snippet=stripped[:100],
                        )
                    )
        if EVIDENCE_GAP_RE.search(line):
            gap_lines.append((lineno, stripped[:100]))

        # L3: Percentage / ratio audit
        for pm in PERCENT_RE.finditer(line):
            pct = pm.group(0)
            quoted = not prose[pm.start() : pm.end()].strip()
            state, message = ("引文，未复算", None) if quoted else percentage_check(prose, pm)
            has_ctx = bool(RATIO_CONTEXT_RE.search(line))
            percent_audit.append(
                {
                    "line": lineno,
                    "value": pct,
                    "has_context": has_ctx,
                    "arithmetic": state,
                    "snippet": stripped[:100],
                }
            )
            if message:
                code = (
                    "L3-RATIO-MISMATCH"
                    if state == "算术不符"
                    else ("L3-ZERO-DENOM" if state == "分母为零" else "L3-APPROX-VERIFY")
                )
                issues.append(
                    Issue(
                        "ERROR" if state == "算术不符" else "WARN",
                        code,
                        lineno,
                        message,
                        stripped[:100],
                    )
                )
            elif state == "待核对" and (not has_ctx or re.search(FRACTION, prose)):
                issues.append(
                    Issue(
                        "WARN",
                        "L3-RATIO-NO-DENOM" if not has_ctx else "L3-RATIO-UNPAIRED",
                        lineno,
                        "原句没有可确定配对的分数；从原件核对单位和分母。"
                        if not has_ctx
                        else "原句含分数与百分比但无法自动确定配对关系，请人工核对算术与单位。",
                        stripped[:100],
                    )
                )

        wording = prose
        # L4: Three-column classification mixing
        if re.search(r"内部-[1-5]\b", wording):
            issues.append(
                Issue(
                    level="WARN",
                    code="L4-NUMERIC-INTERNAL-TAG",
                    line=lineno,
                    message="机构内部保护标签使用了裸数字（如 内部-1），易与行业 L1–L5 混用，请改用非数字命名",
                    snippet=stripped[:100],
                )
            )
        if re.search(r"附录\s*H.{0,12}(等同|等于|换算|对应).{0,12}L[1-5]", wording):
            if not re.search(r"(不|勿|非|禁止).{0,6}(等同|等于|换算)", line):
                issues.append(
                    Issue(
                        level="WARN",
                        code="L4-LEVEL-MIXING",
                        line=lineno,
                        message="疑似将 GB/T 43697 附录 H 一般数据细分与行业 L1–L5 等级混同或直接换算",
                        snippet=stripped[:100],
                    )
                )

        # L5: Production fix logical AND bug
        if "未备份且未经批准" in wording:
            issues.append(
                Issue(
                    level="WARN",
                    code="L5-LOGIC-AND-BUG",
                    line=lineno,
                    message="生产修改拒绝条件写成“未备份且未经批准”（逻辑与漏洞），应改为“缺少备份或缺少有权人批准”",
                    snippet=stripped[:100],
                )
            )

    if strong_lines and gap_lines:
        issues.append(
            Issue(
                level="WARN",
                code="L2-CLAIM-GAP-TENSION",
                line=strong_lines[0][0],
                message=(
                    f"同稿件同时存在强放行/实测断言（L{', L'.join(str(x[0]) for x in strong_lines[:5])}）"
                    f"与证据缺口声明（L{', L'.join(str(x[0]) for x in gap_lines[:5])}），请逐句核对对象、环境与前提是否一致"
                ),
                snippet=strong_lines[0][1],
            )
        )

    stats = {
        "file": str(path),
        "lines": len(lines),
        "cited_file_lines_checked": cited_checked,
        "cited_missing": cited_missing,
        "cited_oob": cited_oob,
        "percentages_found": percent_audit,
        "scope": "仅对可明确配对的原句验证算术；原件选取、统计单位和审批结论须独立复核。",
    }
    return issues, stats


def lint_handoff(path: Path) -> Tuple[List[Issue], Dict[str, object]]:
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    fields, added, issues = {}, [], []
    bulleted_headers, bulleted_fields = set(), set()
    scan_fence = ""
    for line in lines:
        scan_fence, delim = fence_step(line, scan_fence)
        if scan_fence or delim or line.lstrip().startswith(">"):
            continue
        if re.match(r"^\s*[-*]\s+", line):
            fm = FIELD_LINE.match(line)
            if fm:
                bulleted_headers.add("待复核初稿" if fm[1] == "初稿" else fm[1])

    current, fence = None, ""
    for lineno, line in enumerate(lines, 1):
        fence, delimiter = fence_step(line, fence)
        if fence or delimiter or line.lstrip().startswith(">"):
            if current in fields and not delimiter:
                fields[current][1].append(line)
            continue
        has_bullet = bool(re.match(r"^\s*[-*]\s+", line))
        field = FIELD_LINE.match(line)
        if field:
            fname = "待复核初稿" if field[1] == "初稿" else field[1]
            if (
                current in ("原始请求", "待复核初稿")
                and current in bulleted_fields
                and not has_bullet
                and fname in bulleted_headers
            ):
                fields[current][1].append(line)
                continue
            current = fname
            if has_bullet:
                bulleted_fields.add(current)
            if current in fields:
                issues.append(Issue("ERROR", "H1-DUPLICATE-FIELD", lineno, f"移交字段重复：{current}"))
            fields[current] = [lineno, [field[2]]]
            if current in ("核查材料", "验收标准"):
                added.append((lineno, field[2]))
            continue
        if current in ("原始请求", "待复核初稿"):
            # Both blocks may contain arbitrary verbatim prose. Their wording belongs to the author.
            fields[current][1].append(line)
        else:
            if current in fields:
                fields[current][1].append(line)
            added.append((lineno, line))

    def meaningful(value):
        return bool(
            value.strip() and not re.fullmatch(r"(?:<[^<>]+>|待填(?:写)?|\.{2,}|—|–|-)", value.strip())
        )

    for field in ("原始请求", "待复核初稿", "核查材料", "验收标准"):
        field_line, values = fields.get(field, (1, []))
        if not any(meaningful(v) for v in values):
            issues.append(Issue("ERROR", "H1-MISSING-FIELD", field_line, f"移交字段缺失或没有内容：{field}"))
    if "验收标准" in fields and "verification-gate.md" not in "\n".join(fields["验收标准"][1]):
        issues.append(
            Issue("WARN", "H1-VERIFY-STANDARD", fields["验收标准"][0], "请核对实际采用的验收标准。")
        )
    for lineno, line in added:
        for pattern, message in HANDOFF_LEADING_PATTERNS:
            if re.search(pattern, QUOTATION.sub("", line)):
                issues.append(Issue("WARN", "H2-LEADING-BIAS", lineno, message, line.strip()[:100]))
    return issues, {
        "file": str(path),
        "lines": len(lines),
        "mode": "handoff",
        "fields": sorted(fields),
        "scope": "仅核对字段有内容及可识别的附加措辞；原文真实性、附件内容和实际独立性由复核人核实。",
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Read-only mechanical linter for data-governance deliverables and Critic handoffs."
    )
    parser.add_argument("file", help="Path to Markdown deliverable or handoff prompt text")
    parser.add_argument(
        "--mode",
        choices=("report", "handoff"),
        default="report",
        help="Lint mode: 'report' for drafts/deliverables, 'handoff' for Critic subagent prompts",
    )
    parser.add_argument(
        "--workspace",
        help="Optional workspace root directory to verify cited file:line paths (report mode)",
    )
    parser.add_argument("--strict", action="store_true", help="Treat warnings as exit code 1")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args(argv)

    path = Path(args.file).resolve()
    try:
        if not path.is_file():
            raise ValueError(f"文件不存在：{path}")
        workspace = Path(args.workspace).resolve() if args.workspace else None
        if workspace is not None and not workspace.is_dir():
            raise ValueError(f"指定的工作目录不可用：{workspace}")
        if args.mode == "handoff":
            issues, stats = lint_handoff(path)
        else:
            issues, stats = lint_report(path, workspace)
    except (OSError, UnicodeError, ValueError) as exc:
        output = {"exit_code": 2, "status": "未解析或未覆盖", "error": str(exc)}
        print(json.dumps(output, ensure_ascii=False) if args.as_json else str(exc))
        return 2

    errors = [x for x in issues if x.level == "ERROR"]
    warns = [x for x in issues if x.level == "WARN"]
    exit_code = 1 if (errors or (args.strict and warns)) else 0

    if args.as_json:
        print(
            json.dumps(
                {
                    "stats": stats,
                    "error_count": len(errors),
                    "warning_count": len(warns),
                    "issues": [asdict(x) for x in issues],
                    "exit_code": exit_code,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return exit_code

    print(f"# 机械预检报告（模式：`{args.mode}`）— `{path.name}`")
    if args.mode == "report":
        print(
            f"- 文件行数：{stats['lines']} ｜ 核验 `文件:行号` 引用：{stats['cited_file_lines_checked']} "
            f"（缺失 {stats['cited_missing']}，越界 {stats['cited_oob']}）｜ 检出百分比：{len(stats['percentages_found'])}"
        )
    print(
        f"- 硬错误（ERROR）：**{len(errors)}** ｜ 风险提醒（WARN）：**{len(warns)}** ｜ 退出码：`{exit_code}`"
    )

    if errors:
        print("\n## 硬错误（须先修正）")
        for x in errors:
            snip = f" ｜ 原文：`{x.snippet}`" if x.snippet else ""
            print(f"- [{x.code}] L{x.line}: {x.message}{snip}")

    if warns:
        print("\n## 风险提醒（供主代理与独立复核逐句核对）")
        for x in warns:
            snip = f" ｜ 原文：`{x.snippet}`" if x.snippet else ""
            print(f"- [{x.code}] L{x.line}: {x.message}{snip}")

    if args.mode == "report" and stats["percentages_found"]:
        print("\n## 全文百分比与比例核对清单")
        for p in stats["percentages_found"]:
            flag = p["arithmetic"]
            print(f"- L{p['line']} `{p['value']}`（{flag}）：{p['snippet']}")

    print(stats["scope"])
    if not errors and not warns:
        print("\n- 未发现机械违例或张力告警。")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
