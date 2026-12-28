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
| 运行清单 | `<主工作区内已排除版本控制的本机路径>` | 首次建立时参考[空白模板](running-list.md)，已有清单原位维护 |
| 技术裁决格式 | `[CONTROLLER-RULING]` 附业内对照 | — |
| 用户裁决门 | `<哪些事必须用户定>` | 需求范围、功能增减、核心业务模型、长期维护责任 |
| 设计理念、标杆与自决边界 | `<系统设计目标与理念、主流成熟产品标杆；自决清单仅限裁决门之外的细节>` | 按 `project-role` 的任务内分工核实改进提议，替换已定做法前交有权方决定。仅阻塞依赖未决事项或已证错误的动作 |
| 合入前抽核与队列归属 | `<主控一手抽核要点与队列失败归属>` | 直接核对一手 diff，发现越界或未解释膨胀打回原负责人；合入/队列失败时环境抖动主控重试，代码或夹具缺陷定界打回原负责人 |
| 子代理与执行会话模型 | [model-routing.md](model-routing.md) | — |
| 审查方式与停止边界 | 分级与复核按 `pr-review`；修复停止线按 `task-closure`，轮次上限见 [git.md](git.md) | 同左 |
