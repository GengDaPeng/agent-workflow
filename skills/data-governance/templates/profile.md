# 项目语境

持续建设且需集中维护语境时填。按实际证据替换值，未知保留待核；三轴各自判定。选阶段 阶段与范围据实填。

```yaml
project_name: ""
updated_at: ""
sponsor_or_owner: ""
form: "" # single_system / multi_system_platform / enterprise_governance
project_phase: "" # S0_planning / S1_development / S2_operation / S3_mature
team_size: null
execution_weight: "" # lightweight / standard / enterprise
dcmm_scope: "" # single_system_only / department / whole_organization
current_dcmm_level: unassessed
target_dcmm_level: unassessed
tech_stack:
  databases: []
  backend_and_orm: []
  schema_paths: []
  tenant_isolation: "" # none / separate_db / separate_schema / shared_table_rls_or_composite_fk / app_guard
  bi_or_ai: []
overlays:
  law: [] # 标准号/外挂；等保另记系统定级
  industry: []
  audience_and_scenarios:
    data_subject_scale: unknown # under_100k / 100k_to_1m / 1m_to_10m / over_10m
    has_children_under_14: null
    has_minors_14_to_17: null
    has_face_recognition: null
    has_cross_border_transfer: null
    has_entrusted_client_data: null
existing_artifacts:
  dictionary_or_schema: ""
  change_or_migration_log: ""
  issue_tracker: ""
  audit_or_ops_log: ""
```

规模按自然人记 <10万、[10万,100万)、[100万,1000万)、≥1000万。补本期 1–3 项问题、自选业务效果指标、项目命名/审计列/PR 约定。
