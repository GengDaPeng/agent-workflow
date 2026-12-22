# Git 与 PR 参数

`git-workflow`、`pr-review`、`pr-delivery`、`implement`、`task-closure`、`wayfinder` 的项目参数。不需要的行删掉，Skill 按“缺省”执行。

| 参数 | 本项目取值 | 缺省 |
|---|---|---|
| 主线 ref | `origin/main` | `origin/main` |
| Git 写入包装器 | `git` | `git` |
| 分级与初始 PR | B级可直接 Ready；A级、S级先开 Draft 交独立审查 | 同左 |
| 高风险边界表（哪些改动按 S级） | `<认证、权限、数据迁移、删除、计费……>` | — |
| PR 模板 | `.github/pull_request_template.md` | Summary、Context、Verification、Merge Danger 四段 |
| 交付 Skill | `pr-delivery` | `pr-delivery` |
| 评论身份行 | `评论者：<项目>-<模型ID>` | `评论者：<模型ID>` |
| A/S 级审查分工 | 负责人或用户直接对接的极小改动可亲自自检，免派两轴。其余首稿默认 `two-axis-code-review`，实施方无法派发时由负责人代派。均另派独立主审，已有 PR 从 `pr-review` 进入 | 同左 |
| 专项审查方法 | 系统行为、结构、数据读写、运行配置、设计稿与页面用 `zong-heng-audit`，强度见 [review.md](review.md)。代理指令用 `writing-for-agents`，数据治理规范用 `data-governance`，测试读 `tdd` 的 `test-design`，说明性注释读 `two-axis-code-review` 的 `code-quality`（各项只留已装的 Skill） | 按改动实质选主审方法，纯专项直接审，混合按影响组合，普通文档直接核对。自审按需取用依据，引用参考不触发整轮审查 |
| 设计检查点 Skill | `zong-heng-design`，或项目自己的设计 Skill | 无，跳过设计检查点 |
| 子代理模型 | [model-routing.md](model-routing.md) | — |
| 修复轮次上限 | 常规逐项修复 3 轮；满 3 轮仍未收口时暂停逐条打补丁，由当前任务主代理跳出既有审查视角全局梳理并按需提交至多 1 次整顿版，再交第 4 轮全面复查（实施代理仅在明确整顿交接下承接该次修订）；第 4 轮仍未收口则立即硬停上报（即使项目允许主控单点特批，代理自主特批全周期至多 1 次且不可连批，耗尽须直报用户；向用户呈报时按实情给出结构性重置或“用户授权原 PR 原地收尾”选项，严禁为重置轮次计数器关闭原 PR 搬运代码重开新 PR） | 3 轮常规修复 + 第 4 轮整顿复查后代理硬停（详见 `task-closure`） |
| 合并方式 | `--merge` | `--merge` |
| 破坏性操作例外 | 无 | 无，一律先问用户 |
| Wayfinder 研究分支（`wayfinder`） | `research/<issue>-<topic>` | 同左 |
| 责任方 | 产品与保留事项交用户，任务内授权选择由负责人把关，项目级技术裁决交`<主控或用户>` | 按当前委托与正式规范。超出授权且无指定决定人时交用户 |

## 命令

| 阶段 | 命令 |
|---|---|
| 提交前 | `node .agents/skills/git-workflow/scripts/skills-lock-check.js --staged`，再加项目自己的 lint 或测试 |
| 创建 PR、更新正文 | `node .agents/skills/pr-delivery/scripts/pr-body-check.js --body <正文文件> [--draft]` |
| CI 触发 / 补跑 | `<push 或转 Ready 自动触发 / 手动触发命令，详见“CI 与证据”>` |
| 转 Ready 前 | `node .agents/skills/pr-review/scripts/ready-check.js --pr <编号> --allow-draft` |
| Ready 复验、合并前 | `node .agents/skills/pr-review/scripts/ready-check.js --pr <编号>` |
| 审查取证 | `node .agents/skills/pr-review/scripts/collect-pr-context.js --pr <编号> --mode <diagnose\|review\|handoff\|publish>` |
| 等待对方评论 | `node .agents/skills/pr-review/scripts/wait-pr-comment.js --pr <编号> --role <reviewer\|developer> --after-comment <ID>` |
| 评论文件校验 | `node .agents/skills/pr-review/scripts/pr-comments-check.js --body <评论文件> --manifest <审查 manifest>` |

## CI 与证据

- `<CI 什么时候跑；Ready 与合并前要哪些检查为绿>`
