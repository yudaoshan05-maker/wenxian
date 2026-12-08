# 证据模型（总纲）

手册第六节。本文件是索引与总则，四份细则各自成文：

| 细则 | 内容 |
|---|---|
| `05-evidence-record.md` | 证据记录 9 列，逐列取值要求 |
| `05-claim-scope.md` | `claim_scope` 五级与封顶规则 |
| `05-independence.md` | 独立性分组 |
| `05-status-derivation.md` | 状态派生链与 confidence |

## 一、证据是独立的一层，不在卡里

卡片正文的 `[S1 L122]` 是**引注**，不是证据。引注只说明"这句话有出处"，
证据要能回答四个问题：哪一列、哪一句原文、能证明到什么程度、与别的来源是否独立。

所以 9 列表格单独存在 `03-knowledge/evidence/<类型>/<slug>.md`，
一张卡对应一份证据表。**卡改一句，证据表要跟着改**；改不动，就是这句没有证据。

## 二、四个必须

| # | 必须 | 不做的后果 |
|---|---|---|
| 1 | `original_quote` 逐字 | 无法核对"原文到底怎么说的"，只能信转述 |
| 2 | `source_span` 可回访 | 引注写了页码但翻不到 → 等于没有出处 |
| 3 | `claim_scope` 明标 | 一句"可能"被当成"已证" |
| 4 | `independence_group` 明标 | 同一本书的两章被当成两个独立来源 |

## 三、本库的证据来源与代号

| 代号 | 来源 | `doc_id` | 独立性组 |
|---|---|---|---|
| S1 | 马格林《世界设计史》中译本（三章已导入） | `margolin-world-design-history-ch01/ch02/ch03` | `book_margolin-world-design-history` |
| — | 同书未导入章节 | 同上规则 | 同组（**同书不同章不算独立**） |

正文引注写法：`[S1 L48]`、`[S1 L48, L138, L140]`、`[S1 L48–L52]`。
**引注里的行号必须能在证据表里找到对应行**，否则 `check_pipeline.py` 报
`引注无证据行`。

## 四、本库的 `verification_level` 作废

本库此前自造了一套 L1–L7 证据分级，卡片上写 `verification_level: L3`（"读了本机正文并标到行号"）。
手册没有这套分级，它的等价物是 `claim_scope` × `evidence_status` 两个正交维度：

| 旧写法 | 手册等价 |
|---|---|
| `verification_level: L3` | 有可回访来源（`source_backed`）+ `claim_scope: source_claim` |
| `verification_level: L0`（无来源） | `unverified` |

1.3.0 起 `verification_level` 从卡片移除（见 `02-fields.md` §二）。
它记录的信息由证据表承担，且比它更强：`L3` 只说"读过"，证据表给出**读的是哪一句**。

## 五、证据不足时的正确做法

三个选项，按优先级：

1. **降级 `claim_scope`**：把 `basic_fact` 降成 `source_claim`（"来源这样说"）。
2. **标 `conflicts`**：两处原文不一致，两处都录，不调和（本库已有 6 处）。
3. **写 `unverified`**：宁可让状态难看，不要让它假。

**禁止**：删掉不支持的那句陈述让状态变好。手册第十三节把它列为误用之一
（"删除冲突制造通过"）。
