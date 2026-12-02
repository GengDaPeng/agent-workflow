---
name: implement
description: 按任务卡、规格或 Issue 实现生产代码、配置、迁移与脚本，核验审查发现并准备 FIX-REPLY。
---

读 [Git 参数](../../../docs/agents/git.md) 的设计 Skill，未指定则跳过设计检查点。Issue 引用先取回并报标题，引用不清问用户。输入为审查结论直接读 [review-fix](references/review-fix.md)。各步按需加载：

1. 业务对象、语义、owner、权限、状态、事实源、跨模块契约或架构变化，首次相关写入前调用 Skill 工具执行指定设计 Skill；设计失效回此步。
2. 改测试、验证脚本、fixture 或执行范围前，调用 Skill 工具：`tdd`，读 `test-design`，在约定 seam 测试先行。
3. 定期跑类型和单测试文件，稳定候选跑任务完整验证。原因不明、性能回归或假设反复失败，调用 Skill 工具：`diagnosing-bugs`。区分预期 RED、缺环境和无关既有失败，按实际类型报告 import、类型、逻辑错误，不扩大修复。
4. 注释限外部约束、非显然原因、绕行及撤除条件。改到旧注释时清掉规范编号与过程记录。所需工作超出命题时停依赖部分，调用 Skill 工具：`task-closure` 报边界，由对应 owner 拆任务。
5. A级/S级自审调用 Skill 工具：`two-axis-code-review` 审完整改动，B级核任务、diff 和验证。修完成立问题，提交任务分支，调用 Skill 工具：`pr-delivery`。开 PR 后按 [等待对方评论](../pr-review/references/structured-review-output.md#等待对方评论) 接续，收到 MUST 读 [review-fix](references/review-fix.md)。
