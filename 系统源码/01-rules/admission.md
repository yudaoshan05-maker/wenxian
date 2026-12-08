# 准入四问（建卡前必过）

手册 4.5。四问不是形式，是**建卡前唯一的质量闸门**。本库把四问落在
`04-processing/catalog/<批次>/triage.yml` 的 `reason` 列，逐条留证。

## 四问

| # | 问 | 通过的样子 | 不通过的样子 |
|---|---|---|---|
| 1 | **断言问**：来源是否作出了超出「名字」的陈述？ | 能引出一句关于它的实质陈述 | 全文只有「X 也见于此处」 |
| 2 | **端点问**：是否是某条正式关系不可替代的端点？ | 有一条关系如果删掉它就断了 | 只是顺便提及，关系可绕过它 |
| 3 | **区分问**：与既有 KU 是否可明确区分？ | 能说出一处实质差异 | 与既有卡只差一个称谓 |
| 4 | **角色问**：角色是否属于可建卡角色？ | `subject/actor/context/source_document` | `mention_only/subject_matter/apparatus` |

**第 4 问一票否决**。前三问都过、第 4 问不过 → reject（见 `roles.md` §二）。

## 三种结果与台账状态

| 结果 | 含义 | 台账 `status` | 后续 |
|---|---|---|---|
| `admit` | 四问全过 | `build` | 建卡 |
| `pending` | 有断言或端点，但身份／范围未定 | `defer` 或 `hold` | 不建卡，待决 |
| `reject` | 角色不可建卡，或断言与端点皆无 | `reject` | 记 mention 表，不建卡 |
| —（同指） | 与既有卡指同一对象 | `merge` | 合并，`merged_into` 指向保留卡 |

`defer` 与 `hold` 的区别是本库加的，手册没有：`defer` = 材料够、这批不做；
`hold` = 机器有提案、人未表态。两者都不算 pending 的替代，都**不建卡**。

## 常见误用（手册第十三节，逐条对照本库）

| 误用 | 本库是否犯过 | 纠正 |
|---|---|---|
| 频率高就建卡 | 犯过：第 3 章采纳 66 条里 5 条是片段 | 看断言，不看出现次数 |
| pending 当 admit | 未犯：`hold` 一律不建 | pending 是"当前证据不足" |
| 为连关系造端点 | 未犯 | 关系证据不足就 pending |
| 名人就建卡 | 犯过一次：4 位人物因裸名被误挂起（反向：该建未建） | 人名形态不是断言 |

## 一次准入的记录格式

```yaml
- id: C048
  surface: 菲隆
  proposal: {type: person, sub_type: inventor, score: 8}
  status: build
  role: subject
  admission:
    assertion: "L138 称其编撰《力学纲要》，L140 给出四类装置"
    endpoint: "creator_of → 《力学纲要》，无替代端点"
    distinction: "与希罗区分：本章把《气体力学》分属二人，且本章未合并"
    role_gate: "subject，可建卡"
  reason: 四问通过
```

**没写 `admission` 四行的，不算过准入。** 只写 `status: build` 的条目，`check_pipeline.py`
会报 `准入记录缺失`。这是本库对"台账只记结论、不记理由"的修补。
