# 证据记录 9 列

手册 6.1。证据表的唯一格式。**多一列少一列都算格式错误**（`validate.py` E021）。

## 表头

```markdown
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
```

## 逐列要求

| 列 | 取值 | 校验 |
|---|---|---|
| `evidence_id` | `evd-<slug>-<NNN>`，全局唯一，NNN 三位 | E022 唯一性；E023 格式 |
| `ku_id` | `units/<类型目录>/<slug>`，不带 `.md` | E024 必须存在对应卡 |
| `field` | 卡里的字段名或小节名（如 `生卒`、`知识主体.occupation`） | 与卡内容比对（W010 警告级） |
| `source_id` | **精确等于**卡 `sources[].doc_id`（本书不带章号，章号在 `source_span` 里） | E020 逐字一致 |
| `source_span` | `L48`、`L48–L52`、`p.122`、`网页§3（2026-12-07 访问）` | E025 格式 |
| `original_quote` | **原书来源必填逐字**；外部网页按需摘引 | E026 空值告警；E027 与原文行不符（严格模式） |
| `claim_scope` | 五级之一（`05-claim-scope.md`） | E028 枚举 |
| `independence_group` | 分组之一（`05-independence.md`） | E029 与 registry 一致 |
| `accessed_date` | 外部来源必填；本地书 — | — |

## `original_quote` 的三条硬规矩

1. **逐字**。不改字、不缩句、不补标点。OCR 缺字照录，用 `□` 占位。
2. **可以截断，但必须标**。截断处写 `……`，且截断后的两段都要是原文连续片段。
3. **不许把转述加引号**。手册第十三节："把摘要加引号当原文"是误用。
   转述就写转述，`claim_scope` 降为 `source_claim`。

## 本库实例

`03-knowledge/evidence/persons/philon-of-byzantium.md`：

```markdown
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-philon-of-byzantium-001 | units/persons/philon-of-byzantium | 生卒 | margolin-world-design-history | L48 | 其中最为著名的发明家菲隆（约公元前 280—公元前 220） | basic_fact | book_margolin-world-design-history | — |
```

**注意最后一行 `field: 生卒`**。若卡片正文写的是 `**birth_death**`，`field` 也应写
`birth_death`——证据表的 `field` 追卡片，不追手册的字段名表。
字段名改了，证据行要一起改（`check_pipeline.py` 报 `证据字段失配`）。

## 一份证据表可以有几行

**一个陈述至少一行，一个字段可以多行。** 例如"生卒"在两处出现且写法不同，
就录两行，各自 `source_span`，由 `conflicts` 记录不一致。这是本库处理
"折椅（正文中王朝 vs 图注图坦卡蒙墓）"这类矛盾的方式：**两行都留，不选一行。**

## 与 `_review.yml` 的分工

| 文件 | 回答 |
|---|---|
| 证据表 9 列 | **原文说了什么** |
| `_review.yml` | **这条证据支持哪句陈述、支持到什么程度** |

两者缺一：只有证据表，等于把原文抄了一遍却没说它证明什么；只有判读，等于没有原文可核。
