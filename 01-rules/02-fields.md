# 元数据 14 项

手册 5.2。**硬规则：任何类型不得新增元数据字段；类型专有信息写内容。**

## 一、14 项

| # | 字段 | 必填 | 说明 | 本库现状 |
|---|---|---|---|---|
| 1 | `title` | 是 | `中文名（English name）` | ✅ 42/42 |
| 2 | `name_en` | 是 | 英文名 | ✅ 42/42 |
| 3 | `type` | 是 | 15 类之一 | ✅ 42/42 |
| 4 | `sources` | 是 | 每条 `citation` + `location` + `doc_id` | ⚠️ 需改形（见 §三） |
| 5 | `created` | 是 | 建卡日期 | ✅ 42/42 |
| 6 | `updated` | 是 | **每次实质更新一行**：`{date, note}` 列表 | ⚠️ 现为单一日期的字符串 |
| 7 | `aliases` | 否 | 显示名之外的一切名称形式 | ✅ 42/42（与 `name_original` 合并） |
| 8 | `sub_type` | 否 | 受控子类（`01-sub-types.md`） | ⚠️ 37/42（5 张留空，已进 `pools/candidate-fields/`） |
| 9 | `status` | 否 | `active` / `superseded` | ✅ 42/42 |
| 10 | `conflicts` | 否 | 异文与各自依据 | ⚠️ 现为 `consensus` 枚举 |
| 11 | `evidence_status` | **派生** | 不手填 | ⚠️ 现为手填 |
| 12 | `confidence` | **派生** | 不手填 | ⚠️ 现为手填 |
| 13 | `links` | 否 | Wikidata／Wikipedia／权威库 | ❌ 缺，可空 |
| 14 | `location` | 否 | 粗粒度所在地 | ❌ 缺（人物卡生地在内容里，可移入此项） |

`updated` 的形状：

```yaml
updated:
  - {date: 2026-12-07, note: 建卡；录入生卒、身份与两部著作}
  - {date: 2026-12-07, note: 元数据收到 14 项；层级迁出}
```

## 二、37 项 → 14 项：多出来的 23 项去哪

本库实际出现 37 种键。逐项处置，**没有一项是"删掉了"**：

| 原字段 | 数量 | 处置 | 落到哪 |
|---|---|---|---|
| `primary_domain` `primary_dimension` `primary_theme` | 3 | 迁出卡片 | `03-knowledge/structure/themes/<code>.md` 的 `members` |
| `secondary_domains` `secondary_dimensions` `secondary_themes` | 3 | 迁出卡片 | 同上（`members_secondary`） |
| `topic_memberships` | 1 | 迁出卡片 | `03-knowledge/structure/topics/<slug>.md` 的 `members` |
| `role_in_theme` | 1 | 迁出卡片 | `04-processing/catalog/<批次>/triage.yml` 的 `role`（须重判，见 `roles.md` §三） |
| `hierarchy_scope_note` | 1 | 迁出卡片 | `structure/themes/<code>.md` 的 `member_notes` |
| `name_original` `language_original` `name_zh` | 3 | 合并 | `aliases`（原语写 `原语: Philon ho Byzantios`） |
| `translation_status` `translation_note` | 2 | 合并 | `aliases` 的注记 + `conflicts`（若涉及异文） |
| `title_original` | 1 | 合并 | `aliases` |
| `tags` | 1 | **删除**（无对应项） | 检索靠 `links` 与结构节点，不靠自由标签 |
| `relations` | 1 | 迁出 | 正文 `## 关系` 节 + `graph.py` 生成 `relations.json` |
| `weak_associations` | 1 | 迁出 | 正文 `## 关系` 节的 pending 边 |
| `version` | 1 | 合并 | `updated` 的历史长度即是版本 |
| `consensus` | 1 | 改名 | `conflicts` |
| `source_count` | 1 | 派生 | 证据表行数（`status.py` 算） |
| `last_verified` `review_due` | 2 | 迁出 | `03-knowledge/evidence/<类型>/<slug>.md` 表头 |
| `verification_methods` `verification_level` | 2 | 迁出 | `_review.yml` 的 `review_method` |
| `chapter_confirmation` `chapter_confirmation_note` | 2 | 迁出 | `04-processing/catalog/_quarantine.yml` |
| `evidence_status` `confidence` | 2 | **保留**，改派生 | 由 `status.py` 写 |

**合计：3+3+1+1+1+3+2+1+1+1+1+1+1+1+2+2+2+2 = 29 项处置，14 项保留或派生。**

### 为什么层级不能挂在卡上

手册 5.1：「一条信息只在一个层」。层级（Domain/Dimension/Theme/Topic）属于结构层，
卡片属于知识元层。挂在卡上有两个后果：

1. **多对多表达不出来**。手册第九节明确结构是"多对多网状"，不是树状排他。
   卡片只有一个 `primary_theme`，等于强行单选。
2. **结构失去独立性**。改一个主题的归属要改 42 张卡；结构节点则是改一行 `members`。

本库此前把层级压在卡上，`index.py` 的主题树是"数卡片字段"得来的，
所以它永远只能是树，做不出网状。1.3.0 起改为读结构节点。

## 三、`sources` 的形状

```yaml
sources:
  - citation: "马格林（Victor Margolin）.《世界设计史》（中译本，第 I 卷）第 3 章〈古典时期和早期拜占庭〉."
    location: "L48、L138、L140"
    doc_id: margolin-world-design-history-ch03
```

三条要求：

1. `doc_id` 必须**精确等于** `02-sources/registry.yml` 里的 `source_id`，
   且与证据表 `source_id` 列逐字一致（`validate.py` E020）。
2. `location` 是可回访粒度：行段、印刷页或网页小节＋访问日期。
3. `citation` 是书目串，不是路径。路径不进卡片——卡片不该知道文件在哪。

本库原先在 `sources[]` 里嵌了 `evidence_ref: {source_file, chapter_id, line_start, line_end}`。
这四项里 `source_file` 是路径（禁止）、`line_start/line_end` 与 `location` 重复。
迁移后：`doc_id` 升为顶层键，行号只留 `location` 一个来源。

## 四、未知怎么写

三选一：`未核` / `未载` / `不适用`。**不写「不详」**，也不留空让读者猜。

| 写 | 含义 |
|---|---|
| `未核` | 来源可能有，我们没查 |
| `未载` | 来源明确没有 |
| `不适用` | 这类对象没有这个属性 |

本库 42 张卡的正文里已经这样写（"本章未给"），迁移时保持，不要改成空。
