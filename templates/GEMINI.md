# GEMINI.md

本项目 AI 协作主入口在 `AGENTS.md`，请优先阅读；本文仅定义多代理客户端协作拓扑与接入增量。

## 角色分流与委派拓扑（Antigravity 主控 + 本机 Codex / `pi` 协同）

- **角色分流**：项目级调度与单任务交付按 `project-role` 分流（**项目主控** / **任务负责人**，项目参数见 [`docs/agents/control.md`](docs/agents/control.md)）。主控负责全局排期、技术分歧裁决、合入前一手 diff 抽核与合并队列失败定界；各条线任务负责人在各自独立干净的工作树中承接单卡并负最终验收第一责任。
- **实施与独立审查委派**：任务负责人按 `project-role` 委派成块实施（`implement`）与独立主审（`pr-review`）时，优先按 [`docs/agents/model-routing.md`](docs/agents/model-routing.md#派发方式) 调本机 Codex（无 Codex 或需分片并行时派独立子代理/蜂群；独立主审需调 GitHub API 或写 `/tmp` 时不加 `-s read-only`，在指令中强制约束工作区零改动并完毕核对 `git status` 干净）。
- **第三方只读快审（`pi`，可选）**：仅供任务负责人内部多视角参谋，不往 GitHub PR 发阻断门禁；正式复核门禁只认独立主审。
- **PR 审查、交付与自动推进边界**：方案定稿获准实施后，从本地验证、负责人核一手 diff 开 Draft PR、实施方与独立主审直连审查闭环，到按 [`docs/agents/git.md`](docs/agents/git.md) 与 `pr-delivery` 完成 CI、Ready 预检与转 Ready 连续静默推进，并由负责人按 `task-closure` 终验落盘客观数据后报 `交付就绪`。仅在命中需求/方案裁决门、设计遗漏或未达系统核心理念、审查尺度分歧、3+1 轮次修复停止线（见 [git.md](docs/agents/git.md)）、破坏性操作及未获持续授权的最终合并时暂停上报。
