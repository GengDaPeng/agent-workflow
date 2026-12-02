# 07 数据变更与事故

## A 受控变更、历史回填或退役

1. 确定对象、版本和原因。结构按 [architecture-modeling.md](../domains/architecture-modeling.md)，血缘按 [metadata-assets.md](../domains/metadata-assets.md) 逐跳标实证/推断/未知。新增可空列、非破坏索引或常规码由既定维护人确认、脚本校验，发布后通知。删列、改类型/码义、影响报送/分级/历史或退役须事前批准、补查未知依赖、下游签收、明确发布窗口及通知人。
2. Expand-and-Contract：新增兼容结构并双写，回填对账、切读、观察旧路径流量归零再下线。高危刷数先备份快照，dry-run 列批次、主键、前后值、数量与不变量；核并发增量、幂等重跑、暂停阈值与恢复点。低阶环境实跑升级和回滚；批准范围及本次生产写授权就绪才执行，逐批审计/对账，失败按阈值停。禁止静默覆盖历史。
3. 退役按 [security-lifecycle.md](../domains/security-lifecycle.md) 查每份副本用途、留存和 Legal Hold；冻结范围停止销毁。按 [dependencies.md §五](../references/dependencies.md) 切断依赖、通知，分别移交法定档案、不可逆销毁/匿名化或仅存储及必要保护。学校撤并核接收方，儿童网络产品停运通知监护人。
4. PR/Migration/部署日志或 [change-and-postmortem.md](../templates/change-and-postmortem.md) 留 5W、审批、演练、实际环境及下游回执。高危终稿按 [verification-gate.md](../lenses/verification-gate.md) 复核；生产观察期下游无异常方可记运行验证。

## B 事故应急

1. 即时止血并只读保全。向有权人给操作草案，生产库、凭证或配置写操作须本次明确授权。错写停任务、保存现场快照/Binlog 后评估恢复；泄露吊销涉事 Token/账号、封堵接口或撤外链，保全认证/访问/导出日志。错误数据仍影响正式决定，暂停该用途，留当时数据、决定与接收人。未知项记补核人、截止时限。保护见 [security-lifecycle.md](../domains/security-lifecycle.md)。
2. **与止血同时研判并首报**。按 [cn-pipl-35273.md](../overlays/law/cn-pipl-35273.md) 分别列触发事实、法源、接收方、最迟首报时间、有权人、回执。可能泄露/篡改/丢失含内部事件，PIPL §57 分部门与个人两线；涉未成年人立即启动预案，及时报告并告知本人及监护人。较大以上网络安全事件含严重停摆：从发现/获知计，涉关基 ≤1 小时报保护工作部门和公安；中央/国家机关各部门及直属单位 ≤2 小时报本部门网信机构；其余 ≤4 小时报属地省级网信。主体不清保留更短路径并立即核；先报已知、后补，完结 30 日内循原渠道总结。核行业/属地要求，普通算错按事实定性。审计材料 [cn-audit-46903.md](../overlays/law/cn-audit-46903.md)，应急先后见 [dependencies.md §五](../references/dependencies.md)。
3. 止血保全、事实补核与无责根因复盘、整改复测关闭分阶段记录到 [change-and-postmortem.md](../templates/change-and-postmortem.md)。以原事故场景复现验证约束、规则、权限或脚本防线。分开验收全量数据更正对账、技术防线及既有资格/录取/结算/处分等决定；通知经办方逐项确认重办。无接收方回执记「待重办核实」及责任人。
