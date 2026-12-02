# 09 现状、成熟度与业务采信

## 1 定范围与标尺

开头写委托决定、项目/组织范围、优先核查域及理由、截止日、可用材料/缺口。无已知缺陷也可评。先定可实测收益；核线下入口的服务对象、替代能力、在用表单和真实办件耗时，再决定保留/适配/退役。

|委托|标尺与产出|
|---|---|
|能否采信/先改什么|活动、工具、标准、人员四维初评；按用途给可用边界，按后果排改进|
|明确对标 DCMM|用 [dcmm2-assets.md](../domains/dcmm2-assets.md) 与 [dcmm-ladder.md](../lenses/dcmm-ladder.md) 定范围，[dcmm-assessment-and-audit.md](../templates/dcmm-assessment-and-audit.md) 盘点 9 域/33 项，正式评级另核评估及受理规则|
|治理反弹|斯坦福模型分查组织基础（意识、形式化、元数据）与执行（管理、质量、主数据），按制度/职责/运行证据归因|
|比较框架|按 [dcmm-ladder.md](../lenses/dcmm-ladder.md) 比适配与可复评性，DCMM 候选范围查 [dcmm2-assets.md](../domains/dcmm2-assets.md)；裁剪留映射|

## 2 按线索取证

模型/历史/隔离 [architecture-modeling.md](../domains/architecture-modeling.md)，质量 [quality.md](../domains/quality.md)，保护/留存 [security-lifecycle.md](../domains/security-lifecycle.md) 及命中外挂，多源 [master-reference.md](../domains/master-reference.md)，指标/血缘 [metadata-assets.md](../domains/metadata-assets.md)，交换/AI [integration-dwbi.md](../domains/integration-dwbi.md)。台账用 [count_register.py](../scripts/count_register.py) 的 `--list-tables` 选表与范围，复合对象重复 `--id-col`，异构状态用 `--status-col-at`。选一行区分资产与版本，报纳入行数、缺项、独立对象数。

- **项目**。按当前裁决比规范与行为，也核遵守规范能否满足用途；区分文档过期、执行偏差、规则需改。必要时从 DDL/ORM 还原物理→逻辑→概念模型，核历史、关系与隔离。流程、触发器、状态码可提候选规则，业务确认影响；无生产记录记实际分布/规模待测。跨域风险或异常路径查 [dependencies.md](../references/dependencies.md)。
- **组织**。覆盖业务、数据管理与 IT，交叉核制度/配置、元数据、工单、恢复/质量/审计及培训记录。原始运行可证明已执行；认同度/内部自评需各职能同尺评议、消解分歧、留共同确认原件。组织缺证记待评估；采购证书核主体、等级、有效性及官网。能力项逐条填 [dcmm-assessment-and-audit.md](../templates/dcmm-assessment-and-audit.md)。
- **证明上限**。依 [verification-gate.md](../lenses/verification-gate.md) 给关键断言原件、依据类型、范围或缺证，抽最可能改判的例外。规则需改写影响、全局代价与决定人，原意未知标待核。

## 3 按受众解释

用 [anti-patterns.md](../lenses/anti-patterns.md) 核优势、已证差距与后果、合理差异、待确认。满足用途即可肯定现状。使用者按内部排查/正式报送等后果读采信条件与证据；负责人看优先改动、可复用能力、验收与待拍板项。

## 4 行动与终稿

依 [economics.md](../lenses/economics.md) 按法定义务、高损风险、业务目标与依赖排序。列环节、责任方、预期效果、实测指标、复核日；有实质取舍才比较局部与重构。组织建设转 [00-governance-ops.md](./00-governance-ops.md)，专题转对应手册，新项目复用已证实践。完整初稿按 [verification-gate.md](../lenses/verification-gate.md) 中立移交；受限按 [verification-gate.md](../lenses/verification-gate.md) 反向自检，注明模式及待独立签认项。

## 5 留存与复评

只读在正文留基线；持续建设在原件更新，跨记录才用 [ledger.md](../templates/ledger.md)。约定法规/架构变化、试点后季度或年度复评与可比指标。按 [verification-gate.md](../lenses/verification-gate.md) 回查复核新断言，[verification-gate.md](../lenses/verification-gate.md) 的高风险裁定完成才交付。认领排期为「已采纳，待实施」；实际启用记录环境和范围，按基线复评见改善后记运行验证。
