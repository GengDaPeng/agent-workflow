# 处理审查发现

正式 REVIEW / RR 用 `pr-review` 交接包（PR、来源 REVIEW、审查版本、current head、Context 版本、活动 RR、thread、缺口）。每轮调用一次 Skill 工具：`task-closure`，读 `finding-disposition`。逐项判成立、不成立或证据不足，仅现有证据不足或事实变化时补最小证据，判完即停取证。

成立项核正式入口可达性、最小根因修法和能否消除发生条件。检查并修复同一机制直接控制的全部落点，不扩到相似但不同根因。触及 owner、架构、正式合同先请求裁决。补测试须有不同、可达、未覆盖的风险；第二层证明先调用 Skill 工具：`tdd`，读 `verification-stop`。只跑直接相关验证，A级/S级交独立复核，B级不强制。

## PR 来源

每个活动 RR 给修复与验证、Issue URL、反证或用户裁决落地。修复 head 推送后按 `pr-review` 的 `structured-review-output` 发一条 `[FIX-REPLY]`，同 head 默认合并来源。处理审查发现即授权发布。影响结论却无来源 RR 的 thread 退回审查者结构化；其余可回复，resolve 须明确授权。开 PR 或发 FIX-REPLY 后按协议“等待对方评论”接续。

## 其他来源

逐项回原审查上下文复核，附结论与证据，不发 GitHub 评论、不建 RR。
