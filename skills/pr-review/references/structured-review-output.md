# PR 评论协议

本地与发布共用草稿，首行用项目身份前缀加真实模型 ID。

## 发现项

有候选发现或范围争议时，每轮集中调用一次 Skill 工具：`task-closure`，读 `finding-disposition`。缺测试只在有独立、可达、未覆盖风险时建 RR。严重程度与证据等级分别标注：

- 规范已定：摘正式规范原文，注明文档章节。
- 代码自相矛盾：列冲突两处 `path:line`。
- 实测证实：列原始结果和复现条件。
- 推论待裁决：列检索范围、未知点和待裁决表述。指控违反规范却无原文，或未经检索声称无规定，均降为此级，不进 MUST。

## REVIEW

```md
评论者：<项目>-<模型ID>
[REVIEW][MUST|PASS]
结论：通过 / 仍需修改

## 必须闭环
无。或 RR-xxx：问题、依据、可达场景、影响、最小动作与初步处置

## 复核元数据
- 任务分级：B级 / A级 / S级
- 审查版本：<当前 PR head 的 40 位 SHA>
- Context 版本：<仅 discussion 来源保留>
```

`MUST` 有本次须闭环 RR，`PASS` 无活动发现。建议只进正文。专项材料置元数据后的 `<details>`，禁止重复以评论者、结论、审查版本、复核版本、任务分级开头的字段行。证据不足只回“审查未完成”、覆盖面、缺口和恢复条件。已成立但需裁决的问题以 MUST + RR 交裁决包，停止依赖工作。MUST 发布后交接并结束取证。

## FIX-REPLY

```md
评论者：<项目>-<模型ID>
[FIX-REPLY]
来源：<REVIEW URL 或评论 id> [RR-001][RR-002]
修复版本：<40 位 SHA>
处理：每个 RR 的落地结论
证据：直接命中结论的证据
```

开发每轮按修复 head 汇总一次，可含多个来源和 RR。说明裁决如何落地，再由审查方关闭 RR。修复未推送、head 漂移或来源失效时只回草稿。

## RECHECK

```md
评论者：<项目>-<模型ID>
[RECHECK][PASS|MUST][RR-001][RR-002]
来源：<原 REVIEW URL 或评论 id>
复核版本：<当前 PR head 的 40 位 SHA>
任务分级：B级 / A级 / S级
Context 版本：<仅需要时保留>
结论：通过 / 仍需修改
证据：复核依据
```

查原 REVIEW 到 current head 完整增量，增量新问题在 `[RECHECK][MUST]` 分配新 RR，仍引用原 REVIEW。所列 RR 全部闭环且增量无其他活动发现才用 `PASS`，同时关闭所列 RR、确认该 head。

## 发布与回读

先按参数命令校验本地草稿的身份、分级、版本与结论字段，再重读 live head，匹配版本才用同一文件经 `--body-file` 发布，并存单条评论 API JSON 做回读校验。原位修改用原评论 REST `id`，勿传 GraphQL `databaseId`。返回 PR、版本、评论 URL 和结论。字段校验只证明格式一致。

## 等待对方评论

开工启用 `agent-message` 时直接交接。否则同一 PR 同角色只留一个监听进程：

```bash
node <skill-dir>/scripts/wait-pr-comment.js --pr <编号> --role <reviewer|developer> --after-comment <起点评论 ID> [--once]
```

审查方发布后用 `reviewer` 等 FIX-REPLY；开发开 PR 或发 FIX-REPLY 后用 `developer` 等 REVIEW/RECHECK。宿主可持续读取输出时用持续模式（Codex `exec_command` + `write_stdin`、Claude Code Monitor）。否则后台 `--once`，回合结束报告 PR 链接和等待方，完成通知后处理该批，从最大评论 ID 重启。输出 `{id,type,url}`，按 id 读原文继续。PASS 后继续监听，PR 合并或关闭以 0 退出。
