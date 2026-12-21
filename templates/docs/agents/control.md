# 角色与通信参数

`project-role` 与 `agent-message` 的项目参数。不用主控与任务负责人分工的项目可以不建本文件。

| 参数 | 本项目取值 | 缺省 |
|---|---|---|
| 进度真相源 | `<GitHub Project 链接 / Milestone>` | — |
| 路线校验 | `<路线图文档>` | 无 |
| 任务入口 | Open Issue 的唯一置顶 `[TASK-CARD]` 评论链接 `task_url` | 同左 |
| 任务编号 | 与 `.agents/project.json` 的 `taskIdPattern` 一致 | 至少三段，形如 `WEB-AUTH-12`；两段编号要改 `taskIdPattern` |
| 任务卡校验 | `node .agents/skills/project-role/scripts/task-card-check.js --task-url "<task_url>"` | 同左 |
| 派发命令 | `<生成开工指令的命令>` | — |
| 立卡状态同步 | `<立卡后改哪些标签、Project 字段>` | — |
| 合并授权 | `<持续授权 / 逐个 PR 请示用户>` | 逐个 PR 请示用户 |
| 运行清单 | `<主控记录在跑会话的位置>` | — |
| 技术裁决格式 | `[CONTROLLER-RULING]` 附业内对照 | — |
| 用户裁决门 | `<哪些事必须用户定>` | 需求范围、功能增减、核心业务模型、长期维护责任 |
| 设计理念、标杆与自决边界 | `<系统设计目标与理念、主流成熟产品标杆；自决清单仅限裁决门之外的细节>` | 既定设计不擅自翻案；未写死细节与补漏设计须符合系统核心设计目标与理念、一线常识及主流做法，未达理念、发现遗漏或有更优更简办法时即停写主动上报 |
| 合入前防线抽检 | `<主控抽检要点与打回标准>` | 对负责人 `task-closure` 验收摘要做 1–2 分钟抽检，发现越界自决或未解释膨胀直接打回 |
| 子代理与执行会话模型 | [model-routing.md](model-routing.md) | — |
| 审查方式与停止边界 | 分级与复核按 `pr-review`；修复停止线按 `task-closure`，轮次上限见 [git.md](git.md) | 同左 |
