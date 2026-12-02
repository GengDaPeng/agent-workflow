---
name: git-workflow
description: 协调多代理 Git 工作区、提交、PR 与 CI 取证、审查交接、合并和分支回收。
---

# Git 协作约定

读 [Git 参数](../../../docs/agents/git.md) 的主线、写入包装器、工具检出、分级授权、交付 Skill、各阶段门禁、CI 请求与证据、合并方式和冲突裁决方。缺项用下列默认值。只引用某节时只执行该节。

## 工作区与写入

一任务一 worktree 一分支，主工作区停主线，Handoff 临时检出按项目规则。建分支：

`git fetch <remote> && git worktree add --no-track -b <type>/<任务编号>-<topic> <路径> <主线ref>`

前缀 `feature`、`fix`、`refactor`、`docs`、`chore`、`research`。子任务从父任务精确 SHA 建新工作位。linked worktree 的 fetch、worktree add、commit、push -u、设置 upstream 经包装器写公共 Git 目录；沙箱拦截按权限处理。

同一工作区只一名写入者。开发交审停写，审查结束取证后交回。已授权修改可在任务分支暂存、提交、推送、建/更新 PR、过门禁转 Ready。用户指定本地、只读、暂不发布或停止时从其要求。归属不明的修改原样保留并报告。

## 提交

暂存和提交点名任务路径。标题 `<type>(<scope>): <具体结果>`，提交用 `feat`，分支用 `feature`。多文件或非机械改动正文各用一两句写 `变更：`、`原因：`。截图、日志、trace 和报告放任务临时目录，无占用后清理，版本化验证结论入 PR。

## PR

建 PR、改正文、修交付证据、转 Ready 走项目交付 Skill。默认 Draft 交独立审查，分级例外可直接 Ready。正文按模板，同一文件预检并 `--body-file` 发布。新提交不改回 Draft。PR 记结果和版本证据，动态状态看平台。

## 证据与 CI

先复用，按真实输入变化补缺。按参数请求 CI。`gh` 失败保留命令原文，区分网络、凭据读取、token 和仓库权限。按权限规则重试 `gh auth status` 和原命令，仍失败报告“当前代理环境无法读取凭据或连接 GitHub”、原文和阻断动作。

## 审查闭环

独立上下文调用 Skill 工具：`pr-review`，绑定完整 SHA。开发调用 Skill 工具：`implement` 处理发现、发 FIX-REPLY，审查方复核完整增量。REVIEW、FIX-REPLY、RECHECK 格式见 `pr-review` 的 `structured-review-output`。结论留原 PR 评论，来源写永久链接。开工启用 `agent-message` 时，开发/审查及跨任务交接按其模板通知。

## Ready 与合并

Ready 只核证据和状态，转换后回读非 Draft 且 head 未变。合并时：

1. 固定核验 head，跑合并前门禁。
2. 告知用户分支、PR 状态、审查状态、CI、合并方式、是否删远端分支。
3. `gh pr merge <PR> <合并方式> --match-head-commit <已核验SHA>`。默认普通 merge 保留历史，仅用户明确选择才 squash。head 变化重新取证。

## 同步与冲突

主工作区主线只 fast-forward，失败停报。任务分支仅按真实冲突或输入影响同步，共享或已推送分支用普通 merge。核双方意图，只解本范围可定冲突，其余暂停受影响部分交责任方。

## 回收与破坏性操作

刷新远端，确认合并提交和原 PR head 从主线可达、远端分支无新增提交，再删远端并回读。勿连删本地分支。清理本地须无开发/审查/验收占用、clean、无未合并独有提交且已授权。保留可复用环境、他人修改和验收证据。

破坏性操作默认先报状态、风险、选项、建议和具体命令，等用户确认；项目授权例外从其规定。包括 `git reset --hard`、`git checkout -- <path>` / `git restore` 丢弃修改、`git clean`、删未跟踪/未提交文件、强推、rebase 已推送分支、删其他分支、`git worktree remove / prune / move`。合并后走修复或 revert PR。
