# 02 建模与 Schema 评审

取用例（历史查询、并发）、模型或系统清单、数据库/隔离方案。按 [architecture-modeling.md](../domains/architecture-modeling.md)，跨系统交现状/目标 EDM、流向分布、差距与过渡批次；S0 概念/逻辑模型由业务确认实体、基数与下列约束即可。

1. 样例覆盖历史重算、泛化、多角色、合法暂缺。行业实体/数据元 ID/代码集映射须无损；交换小数格式与库内精度分别校验。涉未成年人加 [cn-minor.md](../overlays/law/cn-minor.md)。
2. 有 DDL/ORM 时逐项用 [ddl-review-and-script-spec.md](../templates/ddl-review-and-script-spec.md) RULE-01–10，记事实、证据状态、要求、受限用途与后果。敏感列、隔离、暂缺查 [dependencies.md §二](../references/dependencies.md)；加密/盲索引/退役查 [security-lifecycle.md](../domains/security-lifecycle.md)。仅比较方案或有批准门槛时用 [ddl-review-and-script-spec.md](../templates/ddl-review-and-script-spec.md) 评分；已证 P0 未闭环阻断相关用途。
3. 扫最终结构或以 [scan_schema.py](../scripts/scan_schema.py) 盘点；核匹配表/文件和未覆盖迁移。用 `--policy` 引出处行号。依 [ddl-review-and-script-spec.md](../templates/ddl-review-and-script-spec.md) 判覆盖与退出码，仅完整可复验规则入门禁。终稿用 [anti-patterns.md](../lenses/anti-patterns.md) 自查，高危放行走 [verification-gate.md](../lenses/verification-gate.md)。

交开发/DBA 标待核人和实际启用环境。测试/预发实跑 Migration 升降级、核落盘密文与跨租户读写允许/拒绝，记录覆盖和结果。
