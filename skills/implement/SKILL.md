---
name: implement
description: 按任务卡、规格或 Issue 实现或修复生产行为，涉及生产代码、运行配置、数据迁移或自动化脚本；核验并处理 PR 或开发中的审查发现，准备 FIX-REPLY。
---

开始前读取项目参数文件 [`docs/agents/git.md`](../../../docs/agents/git.md)。参数文件应提供设计检查点使用的 Skill（没有时跳过设计检查点）和专项审查方法路由（与 `pr-review` 共用；未配置时自审默认回退 `two-axis-code-review`）。测试政策由 `tdd` 自己读取。

收到 Issue 引用时，先从 tracker 取回并报出标题；引用不明就问。输入是审查评论或结论时，直接读 [review-fix](references/review-fix.md)。

各步点名的 Skill 到该步再加载。

- **委派模式边界**：由任务负责人（`project-role` → 任务负责人）委派的独立实施方（如编码代理、子代理或蜂群）只消费负责人已定稿的设计与工作地图，在本地工作树完成编码、测试与验证，并交回改动说明、证据草稿及发现的口径/设计缺口；**不得越权改设计口径、`git push`、开/改 PR 或直接发 GitHub 评论**（对外 Git/PR 交付与 `[FIX-REPLY]` 归任务负责人唯一持有；仅单会话无委派直做时由本上下文自办）。

- 改动会改变业务对象、语义、负责方、权限、状态、事实源、跨模块契约或架构时，首次相关写入前调用 Skill 工具：参数文件指定的设计 Skill。实施中设计不再成立，回到这一步（委派模式下发现既有设计假设不成立时，停写回报负责人回到设计检查点，不私自重设计或补规则）。
- 新增或调整测试、验证脚本、fixture 或执行范围前，调用 Skill 工具：`tdd`，读其 `test-design` reference；在约定的 seam 处测试先行。
- 定期跑类型检查和单个测试文件；形成稳定候选后，跑任务要求的完整验证。原因不明、性能回归或同一假设反复失败时，调用 Skill 工具：`diagnosing-bugs`。
- 区分预期 RED、环境缺失和任务外的既有失败，不借机扩大改动。类型、import 或业务逻辑错误按实际类别报告，不归为 lint。
- 注释只写代码表达不了的原因：外部限制、不明显的约束、临时绕行及何时撤掉；规范编号和过程记录不进注释，改到的旧注释里有就顺手删掉。
- 任务命题装不下所需工作时，停止受影响部分，调用 Skill 工具：`task-closure` 报告边界，不在实现上下文设计子任务。
- 做完后自审。A级、S级改动按项目参数文件的专项审查方法路由，调用 Skill 工具按命中方法审本任务的完整改动（未配置或未命中时默认回退 `two-axis-code-review`）；B级对照任务、实际 diff 和验证自查。成立的问题修完后，单会话直做时提交并调用 Skill 工具：`pr-delivery`（PR 开出后按 [structured-review-output 的“等待对方评论”](../pr-review/references/structured-review-output.md#等待对方评论) 等审查结论；收到 MUST 就读 [review-fix](references/review-fix.md)）；委派模式下交回任务负责人预检并由其统一提交推送与交付。
