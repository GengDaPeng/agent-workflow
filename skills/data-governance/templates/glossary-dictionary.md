# 口径、代码集、字典与血缘

在既有词典/ORM 原处维护或抽取。按委托填写对应记录。

|类型|必填字段|
|---|---|
|纯术语|ID、标准名、业务定义、易混概念分界、边界样例、待决规则及业务拍板人|
|指标|ID/版本、中英文名、用途/部门、易混指标、粒度及去重键、分子分母/公式、纳排状态、权威源、有效时间/时区截点、迟到更正政策、批准人、样本复算与重算批次差异|
|参考代码集|ID/名称、标准及版本、内码↔标准码、层级、生效/失效、停用旧码、消费者、通知人及签收|
|表|中英文名、数据集级别/内部标签、权威源或按项融合规则、投影上游/刷新、待收敛旁路|
|字段|物理列/业务名、类型、可空/暂缺原因及补核节点、标准数据元 ID/交换格式/值域、来源及裁决人、个信属性、控制/实测|
|血缘每一跳|ID、源系统.表.列、转换/接口/作业、下游、字段或表粒度、实现已核实/设计推断/未知环节、原件、谁据此作何决定|

只核已签发版本用归档；固定周期按流水/快照。需同时还原业务有效日与当时知悉值时，以去重对象核成员和总数。日末用下一日零时的开边界，防漏末秒小数。双时态示例（码值取已登记版本）：

```sql
SELECT DISTINCT party_id FROM status_history
WHERE status_code IN ('ACTIVE', 'GRACE_PERIOD', 'SUSPENDED_BILLING')
  AND effective_from < :next_day_start
  AND (effective_to >= :next_day_start OR effective_to IS NULL)
  AND recorded_at <= :as_of
  AND (superseded_at > :as_of OR superseded_at IS NULL)
  AND approval_status = 'APPROVED' AND approved_at <= :as_of;
```

批准状态留版本；用后续解约、获批补录样本分别复算初报与重报。证件合法暂缺记条件，实名/报送前核验；代理键能映射回个人时仍须限权。
