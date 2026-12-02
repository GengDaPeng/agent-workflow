# CI 等待与交付门禁失败

## 等 CI

候选稳定后按参数显式请求 CI，确认已请求再等。保留退出码，刷新写日志，结束读一次，失败按需取片段。

```bash
gh pr checks <n> --watch --interval 30 --fail-fast > <日志文件> 2>&1
```

## 门禁失败

固定 PR、current head、失败命令和原文，用同一输入重跑。按输入归属处理：

- 标题、正文、Verification：本 Skill 修正。
- base、分支、HEAD、dirty、推送或 `gh` 权限/认证/网络：`git-workflow` 对应阶段，后者见“证据与 CI”。
- 实现、测试、产物：调用 Skill 工具：`implement`，完成后重新交付。
- 缺适用复核或需语义复查：保持 PR 状态，交 `pr-review`。
- 任务卡或分级：停止并交卡 owner。

原门禁对 current head 通过才解除阻断。
