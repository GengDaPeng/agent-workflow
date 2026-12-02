# 08 交换、BI 与 AI

1. 定目的、源/目标与 SLA；剖析类型、编码、脏值、增量标识、时区。外部数据核合法来源、版权、授权及质量基线。受托外发/训练先查 [dependencies.md §四](../references/dependencies.md)，超范围即停。依 [cn-pipl-35273.md](../overlays/law/cn-pipl-35273.md)、[cn-class-43697.md](../overlays/law/cn-class-43697.md) 及行业外挂核禁令、审批、同意、PIA；实际涉未成年人加 [cn-minor.md](../overlays/law/cn-minor.md)，涉敏共享填 [classification-register.md](../templates/classification-register.md)。
2. 开发接口/电子供数前由有该用途授权的业务主管或管家批准用途、访问限制、SLA。按 [integration-dwbi.md](../domains/integration-dwbi.md) 独立选转换、捕获、节奏、接口，刷新差异查 [dependencies.md §一 1.2](../references/dependencies.md)。按 [glossary-dictionary.md](../templates/glossary-dictionary.md) 定过滤、拆合、去重、空值及标准映射。约定鉴权、刷新/延迟上限、破坏性变更通知期、幂等重试、隔离/死信与告警人。
3. 全量/追加按预期转换及度量对账，增量按动作及终态核，服务核响应/送达。限时齐套且漏整批有业务后果时，用发送方独立清单/签发总量实测漏批能否发现；无应交依据只确认已收范围。查手工表行数、大小、编码及截断。
4. BI 依 [integration-dwbi.md](../domains/integration-dwbi.md) 选逻辑层、校验发布并在消费端提示质量。训练/微调/RAG 按 [dcmm2-assets.md](../domains/dcmm2-assets.md) 记数据卡、版权授权、已知偏见、去重过滤及哈希；实测文档鉴权、过期刷新、漂移与高后果个案暂停/复核。
5. 契约草案交审批；实施列批准原件及启用环境。放行前按 [06-security-compliance.md](./06-security-compliance.md) 核事前 PIA/简化条件。真实或近真实样本端到端验转换、对账或响应，监测延迟、失败率与突变，适用时实测越权/熔断，由消费方签收。
