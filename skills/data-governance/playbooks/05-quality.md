# 05 质量规则与复测

1. 从消费者决定选 1–3 张核心表或关键元素。无缺陷清单按 [09-assessment.md](./09-assessment.md) 从流程、代码、触发器、状态码提候选规则，交业务确认。用 [quality.md](../domains/quality.md) 选维度/阈值及失败后果，按 [dependencies.md §二 2.3](../references/dependencies.md) 定合法暂缺与补核节点。
2. 只读剖析空值率、重复数、越界分布、逻辑矛盾、孤儿引用，记表、样本量、窗口，无样本待测。用原件或 [quality-rule-card.md](../templates/quality-rule-card.md) 留基线，依初步根因与影响排序。
3. [quality-rule-card.md](../templates/quality-rule-card.md) 记字段、可执行判据、正反例、合法暂缺、严重级/SLA、检测点、频率与异常接收人。批量导入先预校验、回传错误、标暂缺，再原子入库或隔离。口头诊断可止于发现与候选规则。
4. 按 [quality.md §四.3](../domains/quality.md) 取直接证据区分假设；按成本选修源头/流程、下游隔离、监测或有权人书面接受低风险。存量清洗前须同时有备份快照和有权批准，幂等重跑，留受影响主键。
5. 处置/巡检/分派启用并有首次结果记已实施。按期同范围复测缺陷率、工单或稳定达标，下游确认。新增数据、需求/规则变更或低于 SLA 则重评。查业务漏检、撤警、返工/延误；比较事故数须对齐报告入口、覆盖及规则。交付前用 [anti-patterns.md](../lenses/anti-patterns.md) 复查。
