# A级 / S级 Ready

1. 调用 Skill 工具：`task-closure`，读 `completion`，current head 为 `DONE` 才继续。
2. 读全部 issue comments 和未解决 review thread，包括其他审查者的 MUST。确认每项已修复、驳回、裁决或转出，有活动项或无法确认即停。
3. 按 `pr-review`“分级与复核”核已通过版本对 current head 可继承。否则交独立上下文调用 Skill 工具：`pr-review` 复核受影响面。
4. 已 Ready 则跑不允许 Draft 的 Ready 检查即止。仍 Draft 则记本地 HEAD，跑允许 Draft 的 Ready 预检；失败保持 Draft，按 [ci-delivery-fix](ci-delivery-fix.md) 处理。
5. `gh pr ready <n>` 后用 `gh pr view <n> --json isDraft,headRefOid` 回读。非 Draft 且 head 与预检相同才报成功，无须紧接着重跑全套。
6. 转换或回读失败保留原文，重读状态。仍 Draft 修原因后从第 4 步恢复；已 Ready 且 head 未变按实交接；head 变从第 1 步重来，不自动改回 Draft。

门禁只核分级、head、复核凭据身份/结论/祖先和 Git/PR/CI 状态。评论闭环由第 2 步判断。Ready 不启动测试；缺证据走 [ci-delivery-fix](ci-delivery-fix.md)。
