# 代码质量基线

Standards 轴同时读仓库规范。仓库明文认可或工具已拦截的做法不报。每项判断引用 hunk，写清哪位使用者或维护者在何种可达场景会出错。以下是判断线索，只有后果成立才给改法。

## 坏味道

| Fowler 坏味道 | 查什么、怎样收口 |
|---|---|
| Mysterious Name | 名字掩盖实际职责，改名或澄清设计。 |
| Duplicated Code / Repeated Switches | 同一规则或分支多处判断，收回共同 owner。 |
| Feature Envy / Data Clumps | 把行为移到数据 owner，总是同现的字段可合成类型。 |
| Primitive Obsession | 类型能否阻止值混用或绕过校验，输入处收窄。 |
| Shotgun Surgery / Divergent Change | 同改一条规则的代码收拢；因无关原因改动的职责拆开。 |
| Speculative Generality | 移除尚无真实需求的扩展点。 |
| Message Chains / Middle Man | 封装泄露内部结构的调用链，删除纯转发层。 |
| Refused Bequest | 实现违背继承合同，考虑组合。 |
| Comments | 清理复述、规范编号、过程记录，保留约束原因及绕行撤除条件。 |

## 坏味道看不出的风险

- 类型与信任：`any`、断言、重复 DTO 掩盖数据形状；只在前端授权；日志、缓存、导出或错误泄漏敏感数据；外部 HTML、URL、文件名净化不当。
- 状态与失败：过期回调、退出/卸载/切换身份未清理、重复、乱序或部分成功；吞错或将旧数据当作空、加载、失败、无权限时的成功结果。
- 界面：可访问名称、键盘路径、仅用颜色传意、硬编码颜色绕过主题 token。可用 [颜色检查脚本](../scripts/no-hardcoded-color.mjs) 查变更文件，非零只提示人工判断。

测试设计归 `tdd` 的 `test-design`。
