# 创建或更新 PR

1. 核 Context、worktree、分支、HEAD、dirty 和验证。`<主线>...HEAD` 只含本任务，否则或归属/授权不清时停止。B级直建 Ready 前调用 Skill 工具：`task-closure`，读 `completion`，current head 为 `DONE` 才继续。
2. `gh pr list --head <分支> --state all --json number,state,isDraft,url`。更新 open PR；只有 closed/merged 时另用任务分支。读取失败先排查。
3. 按项目模板和 [pr-body](pr-body.md) 写一份完整临时正文，校验、发布共用。
4. 仅标题、正文、版本、验证说明变化且代码/测试输入未变，只做交付信息校验。输入变化先核已有验证版本后的增量，只补缺口。预检失败停推送和 PR 写入，修后重跑。
5. 推送后 `gh pr create --base <主线分支> --head <分支> --title <标题> --body-file <文件>`。A级 / S级加 `--draft`，建成后停写，报 current head、待复核项和接手方。更新用 `gh pr edit <n> --title <标题> --body-file <文件>`，保留现有状态。

回读确认写入、正文匹配 current head、状态符合分级，列 CI、审查、Ready 未完成项。
