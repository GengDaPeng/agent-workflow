---
name: project-role
disable-model-invocation: true
description: 按指定角色担任项目主控或任务负责人：主控负责调度、裁决与合入把关，负责人负责单卡委派实施、全局把控纠偏与交付验收。
---

# 项目角色

本 Skill 按角色分流。启用时先确认本次对话被指定的角色，只读取对应角色的 reference：

| 角色 | 适用场景 | 唯一入口（只读这一份） |
|---|---|---|
| **项目主控（Controller）** | 用户明确委托管理整个项目的进度、方向、拆单派发、技术裁决与合入收尾 | [`references/controller.md`](references/controller.md)（建/改/收任务卡时另读 [`references/task-card.md`](references/task-card.md)） |
| **任务负责人（Task Owner）** | 承接单张任务卡或独立开发任务，负责目标定界、委派实施与审查、全局观察与异常介入及最终验收 | [`references/task-owner.md`](references/task-owner.md)（交付验收调用 Skill 工具：`task-closure` 的 `completion` reference） |

## 角色启用边界

- **显式指定角色**：角色由用户在当前对话委托或派发指令明确写明；未写明时先向调用方/用户确认。
- **正交与不可继承**：项目主控委托仅在当前独立对话有效（引用、fork、子代理或继承上下文不构成委托）；两角色职责正交，各自守住对应 reference 的边界。
- **项目参数入口**：共用项目参数位于 [`docs/agents/control.md`](../../../docs/agents/control.md)（缺失项按对应角色文档的默认值执行）。
