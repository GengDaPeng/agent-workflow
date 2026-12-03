# 项目数据治理档案（Profile）

> 通道 B（持续治理建设）仅缺跨记录索引时先补 `ledger.md`，另有项目语境须集中维护时再于 `docs/data-governance/profile.md` 建档（只读咨询与紧急应急通道不创建本文件）。
> 项目已有受控文档、词典、工单、迁移脚本或审计日志能直接回答范围、责任与验证结果时可在原处交付，或在 `existing_artifacts` 中登记路径指针。

```yaml
project_name: "<项目/组织名称>"
updated_at: "YYYY-MM-DD"
sponsor_or_owner: "<最高决策人/发起人>"

# 1. 项目阶段与形态（用于按 DAMA P/C/D/O 相位裁剪活动）
form: "single_system | multi_system_platform | enterprise_governance"
project_phase: "S0_planning | S1_development | S2_operation | S3_mature"
# 说明：S0 侧重 P(计划)；S1 侧重 P+D(开发)；S2 侧重 O+C(运营控制)；S3 全量闭环

# 2. 实施方式轻重与成熟度（团队规模仅影响实施方式轻重，不限制进入所需 Playbook）
team_size: "<人数>"
execution_weight: "lightweight | standard | enterprise"
dcmm_scope: "single_system_only | department | whole_organization"
current_dcmm_level: "unassessed" # 取值：unassessed(待评估) | L1 | L2 | L3 | L4 | L5
target_dcmm_level: "unassessed"  # 基于证据设定目标

# 3. 技术栈与多租户隔离方式（用于按需现场生成检查脚本）
tech_stack:
  databases: ["PostgreSQL / MySQL / SQLite / ..."]
  backend_and_orm: ["Python+SQLAlchemy / TS+Prisma / Java+MyBatis / ..."]
  schema_paths: ["<DDL/Migration/ORM 模型路径>"]
  tenant_isolation: "none | separate_db | separate_schema | shared_table_rls_or_composite_fk | app_guard"
  bi_or_ai: ["无 / 轻量视图 / 数仓BI / RAG / AI训练集"]

# 4. 外挂三轴独立勾选（行业与人群场景互不绑定）
overlays:
  law:
    - "cn-class-43697"
    - "cn-pipl-35273"
    - "cn-audit-46903"
    # - "cn-djbh"          # 需等保测评时启用，并注明系统定级（如 level_2 / level_3）
  industry: []
    # - "education"        # 命中特定行业时启用对应 overlays/industry/<name>.md；其他行业保持空列表 [] 或按 _template.md 新增
  audience_and_scenarios:
    data_subject_scale: "under_100k | 100k_to_1m | 1m_to_10m | over_10m | unknown" # 核查小型个人信息处理者(<10万)依据
    has_children_under_14: false       # 含不满 14 周岁儿童 -> 独立挂载 cn-minor.md 儿童专规
    has_minors_14_to_17: false         # 含 14-17 周岁未成年人 -> 独立核查条例 §37 年度审计与 1 月底报送
    has_face_recognition: false        # 核查人脸识别管理办法 §8 设备内存储原则
    has_cross_border_transfer: false   # 核查 2024 跨境规定四步
    has_entrusted_client_data: false   # 软件商托管客户/委托方数据 -> 核查受托权属边界

# 5. 项目既有证据与文档原件指针
existing_artifacts:
  dictionary_or_schema: ""
  change_or_migration_log: ""
  issue_tracker: ""
  audit_or_ops_log: ""
```

## 6. 核心痛点与可协商操作约定（`[治理方法与工程建议]`）
- **当前最优先的 1–3 个业务问题**：`<用业务语言描述>`
- **本项目自选的业务效果指标**：`<如：每月跨部门人工对表耗时 / 关键报表返工次数>`
- **命名与底座约定**：`<如：英文 snake_case、底座审计字段清单、PR 评审方式>`
