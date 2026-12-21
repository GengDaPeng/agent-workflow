---
name: project-role
disable-model-invocation: true
description: 按指定项目协作角色开展工作：担任项目主控（全局调度、立卡、裁决与合入防线抽检）或任务负责人（不写具体代码、委派实施与审查、过程纠偏、审查过滤与验收交付）。
---

# 项目角色

本 Skill 按角色分流。启用时先确认本次对话被指定的角色，**只读取对应角色的 reference**，不把另一角色的流程加载进当前上下文：

| 角色 | 适用场景 | 唯一入口（只读这一份） |
|---|---|---|
| **项目主控（Controller）** | 用户明确委托管理整个项目的进度、方向、拆单派发、技术裁决与合入收尾 | [`references/controller.md`](references/controller.md)（建/改/收任务卡时另读 [`references/task-card.md`](references/task-card.md)） |
| **任务负责人（Task Owner）** | 承接单张任务卡或独立开发任务，负责目标质量把控、委派实施与审查、过程纠偏、审查过滤与最终验收 | [`references/task-owner.md`](references/task-owner.md)（交付验收调用 Skill 工具：`task-closure` 的 `completion` reference） |

## 角色启用边界

- **角色必须显式指定**：由用户在当前对话委托或派发指令明确写明角色；未写明时先向调用方/用户确认，不自行猜测。
- **不可继承或越权**：引用、fork、子代理或继承上下文不构成项目主控委托；两角色职责正交，任务负责人不越权行使主控全局裁决，主控不代做单任务常规实现与正式技术审查。
- **项目参数入口**：两角色共用的项目参数位于 [`docs/agents/control.md`](../../../docs/agents/control.md)（缺失项按对应角色文档的默认值执行）。
