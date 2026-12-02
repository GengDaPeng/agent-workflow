# 架构、模型与存储

评审 [02-modeling-schema.md](../playbooks/02-modeling-schema.md)，变更/退役 [07-change-incident.md](../playbooks/07-change-incident.md)。跨系统重构对照现状/目标 EDM、端到端流向与转换、权威采存/副本读写分布、差距与分期依赖，确认发起人支持及协作资源。

- CDM 确认实体、业务基数；LDM 定属性、业务键、关联实体与规范化；PDM 落类型长度、约束索引、分区、审计和安全。OLTP 优先 3NF；反范式须有性能证据或历史快照用途，定不变语义/同步机制。JSON 放原始报文或可变属性，核心统计、关联、校验与分级字段结构化。
- 分析先定事实粒度及跨集市一致性维度/事实。SCD1 覆盖纠错或按现归属重算；SCD2 新行、旧行失效和有效期还原当时归属；SCD3 新列只保有限历史。
- ISO 11179 逻辑名表业务义，物理名稳定，可用 snake_case 及 _id/_code/_no/_name/_date/_at/_amount/_count/is_。行业 ID、交换格式记字典。按 PRISM 核性能、复用、完整、安全、维护成本；Hoberman 评分与业务后果分别判。
- 按需代理 PK＋业务唯一键、created_at/by、updated_at/by、version；软删兼容擦除/匿名化。分库、Schema 或共享表分别选型。共享表两侧 tenant_id 与各自唯一索引仍容许跨租户 FK，须复合 FK（如 tenant_id＋customer_id）、RLS 或应用守卫，并实测同租户允许/跨租户读写拒绝。
- DDL 用版本化 Migration、低阶演练并留 5W。按 RTO/RPO 实测恢复耗时及可恢复点。
