# 第 4、5 章字段适配：边界审查与发现（1.3.11）

> 2026-12-07 · 工作流第一步「知识元类型 / 内容字段适配」与第四步「边界审查与发现」的产出。
> 对象：本轮 71 张新卡（ch04 32 / ch05 39）、344 条证据行。
> **只报不改**：不批量迁移字段名、不改证据表 field 列、不改已落盘的判读 note。

## 一、发现了什么

本轮新卡正文共用到 **42 个字段键**，其中 **23 个是旧卡从未用过的**。
原因是第 4、5 章的对象类型变了：前 3 章以 `concept / work / culture` 为主，
这两章大量出现 `publication / person / procedure / polity / civilization`，
落盘时按章节内容拟了一套描述性键，与 `type-rules.yml` 的受控字段组**大面积不同名**。

`validate.py` 不拦（核心字段组是下限不是上限），`adapt_types.py --check` 也无硬错，
所以这是**语义层的字段适配问题**，不是格式错误。它解释了
`field_extended` 从旧基线 53 张卡涨到 110 张卡——新增的 57 张基本就是本轮新卡。

## 二、按手册 8.5 分档（23 键）

| 档 | 判据 | 键（本轮出现次数） | 应有动作 |
|---|---|---|---|
| **扩展** | ≥5 次 | `title`(12)、`products`(11)、`significance`(8)、`usage`(7)、`artifact_assemblage`(6)、`steps`(6)、`identity`(5)、`major_work`(5)、`contribution`(5)、`parameters`(5) —— **10 个** | 应登记；本轮**先入待裁定清单**，未改 `type-rules.yml` |
| **观察** | 2–4 次 | `technology`(4)、`materials`(4)、`historical_usage`(4)、`career`(3)、`distinction`(3)、`type`(2)、`settlement`(2)、`nature`(2)、`membership`(2) —— **9 个** | 继续观察，累计到 5 次再定 |
| **候选池** | 1 次 | `religion`(1)、`governance`(1)、`role_division`(1)、`publication`(1) —— **4 个** | 已登记进 `pools/candidate-fields/fields.pending.md` |

## 三、按类型的「本轮用键 ↔ 受控 core」对照

| 类型 | 本轮实际用键 | 受控 core（`type-rules.yml`） | 判断 |
|---|---|---|---|
| `publication` | `title` / `content` / `significance` / `usage` / `publication` | `title_original` / `author` / `publisher` / `publication_year` / `contents` / `bibliographic_boundary` | **命名不一致最严重**。`title`≈`title_original`、`content`≈`contents`；`significance`/`usage` 是新增语义（本书怎样使用该文献），旧卡无对应键 |
| `person` | `identity` / `major_work` / `contribution` / `career` / `critique` | `birth_death` / `occupation` / `contribution_scope` / `representative_works` | `identity` 是生卒+身份的合并句，`contribution`≈`contribution_scope`，`major_work`≈`representative_works`；可归并但句子粒度不同 |
| `procedure` | `steps` / `tools` / `materials` / `parameters` / `products` / `role_division` | `action_name` / `inputs` / `materials_used` / `process_steps` / `outputs` / `constraints` / `quality_checks` | `steps`≈`process_steps`、`materials`≈`materials_used`、`products`≈`outputs`；`tools`/`parameters`/`role_division` 是新增 |
| `culture` | `period` / `artifact_assemblage` / `technology` / `religion` / `writing` | `culture_name` / `dating` / `diagnostic_assemblage` / `technology_modes` / `production_technique` | `period`≈`dating`、`artifact_assemblage`≈`diagnostic_assemblage`、`technology`≈`technology_modes` |
| `civilization` | `period` / `settlement_system` / `technology` / `products` / `critique` | `period` / `geography` / `state_form` / `writing` / `settlement_system` / `technology_set` / `end` | `period`/`settlement_system` 已对齐；`technology`≈`technology_set` |
| `polity` | `polity_form` / `period` / `territory` / `governance` / `critique` / `evolution` | `polity_form` / `period` / `territory` / `ruling_structure` / `economic_basis` / `craft_organization`… | 前三者已对齐；`governance`≈`ruling_structure` |
| `work` | `medium` / `structure` / `function` / `design_significance` / `typological_role` / `context` / `critique` | `title_original` / `creator` / `year` / `medium` / `format` / `collection` / `visual_features` / `what_it_encodes` | 仅 `medium` 对齐；`structure`/`function`/`design_significance` 是器物描述键，旧卡没有 |
| `concept` | `thesis` / `constitutive_terms` / `context` / `evolution` / `influence` / `critique` | 同左 | **完全对齐**，无需处理 |

## 四、为什么本轮不批量迁移

1. **三处锚点绑在一起**：证据表 344 行的 `field` 列、`_review.yml` 的 402 条判读 note、
   卡片正文，全部按当前键写入。批量改名要同步三处，属于高风险重写，且会让刚做完的
   行级判读全部失效重来。
2. **`title_original` 的前车之鉴**：旧卡里这个键有两种语义（真正的外文原名 / 写成
   「本章无专名」的说明）。本轮 `title` 是「本章给出的书名」，与它并非严格同义，
   1.3.10 已裁定**不可批量迁 aliases**，这里同理。
3. **手册 8.5 只要求登记 / 进池 / 观察**，不要求把已有卡改写；「不删只标」是既定原则。
4. 字段归并属于**裁定**，不是脚本可复算的归一。按「脚本只出提案、台账才是裁定」，
   留给下一轮由台账逐类裁定，不代用户决定。

## 五、本轮已经做完的适配动作

- 10 张 `sub_type` 留空的卡已按手册进池，未硬套受控子类：
  - `work.transport.md` 补 `chinese-junk`、`song-paddle-warships`（现 10 个，已过 ≥5 门槛）
  - 新建 `procedure.agriculture.md`（重轮犁 / 马具）、`procedure.lacquer.md`（汉代漆器）、
    `work.assemblage.md`（兵马俑）、`polity.nonstandard.md`（幕府 / 苏丹国）、
    `civilization.mesoamerican.md`（特奥蒂瓦坎 / 玛雅）
- `title` 等 10 个 ≥5 键、9 个观察键、4 个 1 次键已按 8.5 分档登记（见第二节与池文件）
- 留空子类卡全部通过 `test_subtypes` 的池检查（61 单测绿）

## 六、待裁定（下一轮）

- [ ] 10 个 ≥5 键是否逐一并入 `type-rules.yml` 对应类型的 `fields`（或另立 `extended_fields` 段）
- [ ] `publication` 类是否统一回 `title_original / contents`，`significance / usage` 是否保留为扩展字段
- [ ] `person` / `procedure` / `culture` 三类的同义键是否做一次性归并（需同步改证据表与判读 note）
- [ ] 归并后 `field_extended` 应回落，作为验证口径

> 本报告不修改任何已落盘卡片与证据表。裁定前维持现状，可复查、可回退。
