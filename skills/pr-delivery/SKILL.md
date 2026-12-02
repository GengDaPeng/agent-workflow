---
name: pr-delivery
description: 创建或更新 PR 及正文，等待 CI、修复交付门禁、转 Ready 或复验 Ready。
---

# PR 交付

读 [Git 参数](../../../docs/agents/git.md) 的主线、模板、Context、预检、仅交付信息校验、Ready 检查和 CI 请求方式。缺项用本文默认值，Git 操作按 `git-workflow`。

- 建或更新 PR 按 [create-or-update](references/create-or-update.md)，正文按 [pr-body](references/pr-body.md)。
- A级 / S级转 Ready 或已 Ready 复验按 [draft-to-ready](references/draft-to-ready.md)。
- 等 CI 或门禁失败按 [ci-delivery-fix](references/ci-delivery-fix.md)。

Issue 派发的 Context 写置顶任务卡链接和卡上分级，有误交卡 owner。持续讨论形成且用户授权交付的改动写可还原的背景和实际分级，无须补 Issue。

只修门禁指向的输入。规则疑错给规则、输入、实际损失，用户要求修订才改检查器。缺实现或验证调用 Skill 工具：`implement`，由其负责 `[FIX-REPLY]`。需复核交独立上下文调用 Skill 工具：`pr-review`，由其负责 `[REVIEW]` / `[RECHECK]`。

报告 PR、current head、分支/base、Draft/Ready、门禁、CI、审查、未跑项和风险。pending、失败或缺适用复核时只报告实际状态。
