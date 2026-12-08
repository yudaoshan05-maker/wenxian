# 池（进池，不删除）

手册 P8：进池，不删除、可复活。三只池，攒够门槛才转正。

| 池 | 装什么 | 转正门槛 |
|---|---|---|
| `other/` | 判不出类型的对象 | 攒够同类，涌现新类型（不得为单个案例新增） |
| `candidate-relations/` | 词表里没有的谓词 | 攒够 ≥5 条或跨 3 来源 |
| `candidate-fields/` | 类型专有字段的缺口 | 攒够 ≥5 个对象 |

## 现状

`candidate-fields/` 四条：

| 条目 | 对象数 | 门槛 | 状态 |
|---|---|---|---|
| `work.transport`（船/车） | **7** | ≥5 | **已达标，可转正** |
| `term.object_class`（器物类别） | 3 | ≥5 | 候选 |
| `work.diagram`（图版） | 1 | ≥5 | 候选 |
| `procedure.lithic`（石器打制） | 1 | ≥5 | 候选 |

`candidate-relations/` 与 `other/` 仍为空。

**"空"不等于"没有候选"**：台账里大量 `defer` 卡在"缺一个谓词"或"缺一个字段"上
（例如 `institution_persist` 这个要件在古代文本里永远不命中）。它们只躺在
`catalog/<批次>/triage.yml` 的 `reason` 字段里，没进池，所以既不会被计数，也不会被攒批触发。

把 `reason` 里的字段缺口与谓词缺口抽进这两只池，仍是欠账。
