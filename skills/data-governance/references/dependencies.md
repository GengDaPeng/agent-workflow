# 跨域判断与停止条件

既有代码、样本、工单、制度或有权人确认能回答同一事实即可。缺口可能改判再跨域，依目标、原件与适用规范记录取舍。

## 一 指标差异

- 1.1 将用途、对象、纳排与截点对齐；全部差异成员可解释即停。
- 1.2 取最小残差样本，刷新延迟查 [08-integration-exchange.md](../playbooks/08-integration-exchange.md)，误用当前态按 [03-definition-meta.md](../playbooks/03-definition-meta.md) 跨期复算。
- 1.3 出现重号、角色重计或漏关联才查 [04-master-data.md](../playbooks/04-master-data.md)。

## 二 结构与保护

- 2.1 敏感列用 [ddl-review-and-script-spec.md](../templates/ddl-review-and-script-spec.md) RULE-01 查适用性及读写/密钥/落盘证据，待核项注明受限用途。
- 2.2 隔离依 [ddl-review-and-script-spec.md](../templates/ddl-review-and-script-spec.md) RULE-04；分库/Schema 核连接，共享表查归属、复合 FK/RLS/守卫及正反读写。
- 2.3 按 [05-quality.md](../playbooks/05-quality.md) 查合法暂缺，先登记再于实名/结算/报送校验；无证不得受理才设硬约束。

## 三 多源写与发号

- 3.1 分项、用途、有效期核入口。独立事实或同一受控命令族登记即止；同用途无单一源依 [master-reference.md §一.2](../domains/master-reference.md) 核各源属性，按 [04-master-data.md](../playbooks/04-master-data.md) 定融合、裁决、纠错回传及源 ID。旁路写收归权威接口。
- 3.2 核 Global ID 唯一授权及下游取用；多头发号统一并补 X-Ref。

## 四 外发、公开、出境与训练

- 4.1 核来源、§13 基础及合同；PIPL §21 受托超范围即停，可复原去标识化仍属个信。资产权属未明列权项及确认人。
- 4.2 核行业禁公开/前置审批、年龄 [cn-minor.md](../overlays/law/cn-minor.md)、人脸设备存储及出境四步 [cn-pipl-35273.md](../overlays/law/cn-pipl-35273.md)。删编号不解除禁公开。
- 4.3 依规模危害定数据集级别；字段个信、内部标签独立。儿童信息不自动提为重要数据。

## 五 变更与事故

- 5.1 查实证/推断/未知血缘。Legal Hold 停涉事销毁；有下游则平滑迁移并签收，无依赖且无留存要求按版本化脚本执行。
- 5.2 [07-change-incident.md](../playbooks/07-change-incident.md) B 线同时止血、保全、研判报告，未知指派补核。原事故复测防线，已作决定另追重办。

## 六 定级与入表

- 6.1 组织级按部门覆盖、33 项运行证据与适用九域衔接方法判定；缺证待评估。采购要求证书须核主体、等级、有效性与官网。
- 6.2 企业备权属、用途、成本；行政事业单位含公办学校备目录、登记及适用资产卡。移交财务/资产有权人，估值不直接入账。
