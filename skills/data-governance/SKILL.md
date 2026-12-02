---
name: data-governance
description: Assess data-governance maturity (DCMM) and data fitness/risk for schemas, metrics, master data, quality, privacy, exchanges, migrations, lifecycle changes, or incidents.
---

# 数据治理与架构

先定供给者、输入、消费者、拟作决定及错误后果。按通道、手册、三轴选择材料；再按手册指针取 domains/ 判据、模板或透镜，单次尽量控制在约 500 行。

## 通道

- **A 只读咨询、评审、现状摸底**。直接答结论、成立前提、原件、缺证和补核人；必要时只问 1–2 个关键事实。评估或业务采信走 [09-assessment.md](./playbooks/09-assessment.md)，派发复核前读 [verification-gate.md](./lenses/verification-gate.md)。导出用已指定可写路径，路径不明先确认。
- **B 持续建设**。在有权人维护的既有记录交付；跨记录难以查找才用 [ledger.md](./templates/ledger.md)，有项目语境须集中维护才加 [profile.md](./templates/profile.md)，可推断项预填。质量闭环用 [05-quality.md](./playbooks/05-quality.md)。法定报告单独留存，有权人确认的协议/纪要可作成果。
- **C 事故**。已发生或可能发生数据泄露、个人信息篡改或丢失，生产误删误改、错报外发、严重停摆或依据不足的数据仍影响已作决定，直接走 [07-change-incident.md](./playbooks/07-change-incident.md) B 线。止血、保全与法定报告研判并行，生产写须本次明确授权。

B 无既定位置先告知默认 docs/data-governance/。少量平铺；材料渐多（如 >5）按需分 standards/ 现行规范、reviews/ 按次评审、compliance/ 合规底稿、operations/ 运行回执。按次材料带日期，需要导航才加 README.md。多附件导出用 YYYY-MM-DD-主题/，主报告在根，另按需用 attachments/、evidence/。

## 按决定选手册

|决定|手册|
|---|---|
|现状、成熟度或既有数据能否用于某决定|[09-assessment.md](./playbooks/09-assessment.md)|
|组织运营、DCMM 2.0、资产登记/入表|[00-governance-ops.md](./playbooks/00-governance-ops.md)|
|范围、暂缓与权责|[01-scope-ownership.md](./playbooks/01-scope-ownership.md)|
|建模、DDL/ORM、数据元或体检脚本|[02-modeling-schema.md](./playbooks/02-modeling-schema.md)|
|术语、指标差异、字典与血缘|[03-definition-meta.md](./playbooks/03-definition-meta.md)|
|多源写入、实体匹配/发号、参考代码版本|[04-master-data.md](./playbooks/04-master-data.md)|
|质量剖析、根因、规则与复测|[05-quality.md](./playbooks/05-quality.md)|
|分类、隐私、PIA 与审计|[06-security-compliance.md](./playbooks/06-security-compliance.md)|
|变更/退役 A 线，事故 B 线|[07-change-incident.md](./playbooks/07-change-incident.md)|
|交换契约、DW/BI、AI/RAG|[08-integration-exchange.md](./playbooks/08-integration-exchange.md)|

跨域缺口可能改判时查 [dependencies.md](./references/dependencies.md)。未命中路由按 [dependencies.md](./references/dependencies.md) 与 [deliverables-checklist.md](./references/deliverables-checklist.md) 推导；据业务目标、有效规范及原件裁决，够回答即停。

## 三轴独立判定

- **法域**。中国大陆分级 [cn-class-43697.md](./overlays/law/cn-class-43697.md)，个信/境内存储及出境 [cn-pipl-35273.md](./overlays/law/cn-pipl-35273.md)，审计 [cn-audit-46903.md](./overlays/law/cn-audit-46903.md)，等保 [cn-djbh.md](./overlays/law/cn-djbh.md)。境内处理 <10 万人核法定简化。
- **行业**。教育 [education.md](./overlays/industry/education.md)；金融、医疗、政务差异及其他行业扩展 [_template.md](./overlays/industry/_template.md)。
- **人群/高敏场景**。实际处理 <18 岁者读 [cn-minor.md](./overlays/law/cn-minor.md)，年审并于每年 1 月底前报送，<14 岁叠加儿童专规；人脸、自动决策、委托、提供/公开、出境读 [cn-pipl-35273.md](./overlays/law/cn-pipl-35273.md)。

阶段按 DAMA-DMBOK2 裁剪：S0 计划 P，S1 补 P 加开发 D，S2 运营 O 与控制 C，S3 按委托全相位闭环。[deliverables-checklist.md](./references/deliverables-checklist.md) 作阶段查漏；[deliverables-checklist.md](./references/deliverables-checklist.md) 列 86 项可裁剪能力。按 [economics.md](./lenses/economics.md) 定投入轻重，小团队多源冲突仍走 [04-master-data.md](./playbooks/04-master-data.md)。

## 验收

1. 区分法定义务（核适用性与法定例外）、推荐/行业标准（报送、招标、贯标按要求无损映射）、治理与工程建议（可协商）。按已授权范围核有效承诺，也查依规执行能否满足用途。改规则写依据、最小有效改动、责任人与验收；调整范围/承诺交有权人。
2. 按项、用途、有效时间定权威写入与维护人，副本标源与刷新。现状、业务采信及高风险终稿依 [verification-gate.md](./lenses/verification-gate.md) 复核一轮；受限时按 [verification-gate.md](./lenses/verification-gate.md) 反向自检。
3. 只读 Python：scripts/scan_schema.py 按 [ddl-review-and-script-spec.md](./templates/ddl-review-and-script-spec.md) 分通过、缺陷、人工核实、未解析/未覆盖；scripts/count_register.py 复算台账；scripts/lint_deliverable.py 预检移交与终稿。静态检查只证明其覆盖项。
4. 设计完成记方案；已实施写合入/测试/生产环境及范围；经运行验证写实际行为、范围、样本复算/权限正反测/恢复演练/下周期复测及下游确认。按 [ledger.md](./templates/ledger.md) 计口径争议、分级事故、资产综合与分项覆盖、自选业务效果；无实测填「待测」。面向业务的采用建议与前提同句。
