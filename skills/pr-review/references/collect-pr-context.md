# PR 取证

以 GitHub `baseRefOid`、`headRefOid`、`changedFiles` 为准，本地 `HEAD` 或 worktree 不能替代 live 证据。Context 仅接受 `pr-delivery` 的两种来源。多阶段取证后重读 metadata，body、head、base 或文件数变化使本轮失效。

用参数命令，默认 `node <skill-dir>/scripts/collect-pr-context.js --pr <n> --mode <模式>`，可加 `--repo owner/repo`、`--out-dir <空目录>`。stdout 单行 JSON 含 `head`、`context`、`grade`、`gaps`、`manifest`，详细证据见 manifest 及同目录产物。退出 `0` 仅表机械证据完整；`2` 先报 gaps，停依赖步骤；`1` 查参数或环境。

| 模式 | 取证与完成条件 |
|---|---|
| `diagnose` | 先取 metadata，再按直接失败重跑加一个 `--focus ci\|comments\|context\|scope\|ready`。存失败原文，定位 PR 内容、门禁、CI、评论、GitHub 状态、本地环境或列缺口。 |
| `review` | 脚本核 clean worktree 与 PR head 一致。gaps 空、开发停写、范围受 Context 或用户约束，每条改动路径归入审查方法或明确不审。 |
| `handoff` | 不读 diff。以来源 REVIEW + RR 归一审查版本、current head、Context 版本、类型、FIX-REPLY、RECHECK、活动状态、闭环证据及影响结论的未解 thread。inline finding 须回链结构化 RR。 |
| `publish` | 加 `--previous <review manifest>`。head 变则停发，按“分级与复核”重定范围；判断 `context`、`state` 漂移对结论的实际影响。 |

仅 GitHub diff 或文件分页不可得且用户明确允许时加 `--local-fallback true`，只补 diff 和文件清单。`gh` 失败按 `git-workflow` 的“证据与 CI”处理。
