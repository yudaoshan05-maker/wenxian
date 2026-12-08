> **已被 `compliance-ledger.md` 取代（2026-12-07, rules 1.3.0）。**
> 本文件保留作为历史：它记录了改造前的差距清单，是 1.3.0 的工作依据。
> 现状请看 `compliance-ledger.md`，不要看这里。

# 与《知识蒸馏系统搭建手册》的差距（如实记账）

日期：2026-12-07 · 对应手册 3.1 目录改造之后

目录已经按手册 3.1 重建。**但目录对上不等于规则对上。** 本文件把剩下的差距逐项列出，
每项给出「差在哪、为什么、改起来要动什么」，不做美化。

---

## 一、已经对齐的

| 项 | 状态 |
|---|---|
| 六个工作区（01-rules / 02-sources / 03-knowledge / 04-processing / 05-scripts / 06-ui-preview） | ✅ 已建齐 |
| `02-sources/registry.yml` 来源登记（含 work_id 与独立性组） | ✅ 已建，3 章 + 3 条仅有书目的来源 |
| `03-knowledge/{units,evidence,structure,external}` + 派生物 `relations.json`/`graph.json`/`graph.html` | ✅ 已建，索引器按此输出 |
| `03-knowledge/units/_index.json` 派生索引 | ✅ 由 `05-scripts/index.py` 生成 |
| `04-processing/{catalog,pools,reports}` 分层 | ✅ 分类账与报告已分开存放 |
| `05-scripts/` 脚本独立 | ✅ validate / index / adapt / import-review |
| 八条总原则 | ✅ `01-rules/00-principles.md` |

## 二、差在类型：10 类 vs 15 类

手册 4.1 是 15 类。本库 10 类。

| 手册类型 | 本库对应 | 状态 |
|---|---|---|
| 人物 person | `persons` | ✅ |
| 机构 institution | `institutions` | ✅ |
| 政治主体 political-entities | `polity` | ✅（目录名不同） |
| 文化 cultures | `cultures` | ✅ |
| 地点 places | `places` | ✅ |
| 作品 works | `works` | ✅ |
| 出版物 publications | `publications` | ✅ |
| 术语 terms | `terms` | ✅ |
| 工序 procedures | `procedures` | ✅ |
| 事件 events | `events` | ✅（零实例） |
| **家族 families** | 无 | ❌ 缺 |
| **文明 civilizations** | 无 | ❌ 缺 |
| **建筑 buildings** | 无 | ❌ 缺 |
| **档案 archives** | 无 | ❌ 缺 |
| **观念 concepts** | 无 | ❌ 缺 |

**缺的 5 类不是"暂时没用上"，是判不出来。** 本库的判型规则（`type-rules.yml`）里没有这 5 类的名字形态与要件，
`adapt.py` 的抽取入口也没有它们 —— 材料里出现家族（如美第奇家族）、建筑（如圣索菲亚大教堂）、
观念（如"哥特式"作为风格观念）时，会被强行塞进最接近的类或进 `hold`。

**改的代价**：`domain.yml` 枚举 + 5 个目录 + `type-rules.yml` 5 组判据 + `adapt.py` 5 个抽取入口 +
`validate.py` 4 条要件检查（families 需成员资格、buildings 需不可移动性、archives 需未刊、concepts 需构成术语）。
已有 42 张卡**不受影响**（不涉及重判），属低风险增量。

## 三、差在元数据：14 项 vs 37 种

手册 5.2 规定 14 项，且"任何类型不得新增元数据字段"。本库实际出现 **37 种** frontmatter 键。

多出来的 23 种分三类：

1. **层级字段**（`primary_domain` `primary_dimension` `primary_theme` `secondary_*` `role_in_theme` `topic_memberships`）
   —— 手册把结构放在 `03-knowledge/structure/` 独立一层，卡片不挂主题。本库把主题挂在卡上，
   等于把结构层压进元数据层，违反手册 5.1「一条信息只在一个层」。
2. **验证字段**（`verification_level` `verification_methods` `last_verified` `review_due` `consensus` `source_count`）
   —— 手册的 14 项里只有 `evidence_status` 与 `confidence`，且两者都是**派生**的。
3. **译名与名称字段**（`name_original` `language_original` `name_zh` `translation_status` `translation_note` `title_original`）
   —— 手册把这些归入 `aliases` 与 `title`。

**改的代价**：42 张卡全部要重写 frontmatter，且**层级信息要迁出卡片**到 `structure/` 节点。
这不是改字段名，是改数据模型：没有 `primary_theme` 之后，`index.py` 的主题树、`validate.py` 的 E011/E015 全部失效，
要先有 Topic 节点才能重建。**属高风险，必须整库迁移一次。**

## 四、差在证据模型：L1–L7 vs 9 列 + claim_scope

| 手册 | 本库 |
|---|---|
| 证据表 9 列（`evidence_id` `ku_id` `field` `source_id` `source_span` `original_quote` `claim_scope` `independence_group` `accessed_date`） | 卡片句末标 `[S1 L122]` + `sources[].evidence_ref` |
| `claim_scope` 五级（`entity_identity_only` … `interpretive_claim`） | 无 |
| `evidence_status` 四级，由脚本派生 | 五值（多 `model_supported`），人工填 |
| 独立性按 `wikimedia`/`book_<doc_id>`/`authority_record` 等分组 | 有独立性判定原则，无分组字段 |

**实际影响（这一条最重要）**：
本库没有 `original_quote` 逐字字段。所有"原文说了什么"都是转述 + 行号，**没有逐字引文可核**。
手册 6.1 写的是"原书来源必填逐字"。这是当前最硬的一处不合规，且它不会因为改目录而消失。

## 五、差在谓词：44 vs 80

手册 7.1 是 44 个正向谓词，且"未列入的谓词不得使用"。本库 `predicates.yml` 有 **80** 个。

本库沿用的是 COPYS 的 66 谓词分组版，后又加了 `conquered_by`/`conqueror_of` 等，
一路到 80。手册的 44 是把"反向谓词"折叠后的数量口径，两种数法不完全可比；
但无论怎么数，**80 条对一个 42 张卡的库是过量的**：52 条关系里实际用到的谓词不到 15 个，
其余 65 个是空词表。手册的 44 条是"够用且受控"，本库的 80 条是"齐备但无人用"。

## 六、违反铁律：脚本在判类型

手册第一章的铁律、`08.1` 的"阅读提炼"都明确：**脚本不判类型，类型是 Agent 的语义任务。**

本库的 `adapt.py` 做了三件手册禁止的事：
1. `classify()` 按名字形态权重 + 要件检测**判类型**；
2. `buildable_ok()` 判"像不像专名"（等价于越权做准入第 1 问）；
3. `audit` 判"类型可达性"。

它的存在是有理由的（第 3 章 81 个候选，纯人工判要逐条读），但**理由不能改变它违反铁律这个事实**。
手册的对策是：Agent 读、Agent 判、脚本只校验结构与派生状态。本库是脚本先判、人再复核。

**改的代价**：删掉 `classify`/`buildable_ok` 意味着回到"每章逐条人工判型"。
前几轮做的 42/42 回归、边界审查、台账自动建议全部作废。这是本库最贵的一处资产，也是最不合规的一处。

## 七、违反 P5：状态不是派生的

`evidence_status` 与 `confidence` 现在是人填的，`validate.py` 只查一致性（W001/W002）。
手册 P5 与 6.4 要求"逐陈述 claim → 证据 → 字段状态 → 整卡取最低"，由 `status.py` 算。

没有 `claim` 表就没有派生：本库的 `03-knowledge/evidence/` 只有 4 条 claim（CLM-0001..0004），
其余 38 张卡的"状态"没有任何逐陈述依据支撑，是写上去的。

## 八、差在结构层：一个 Topic 都没有

手册第九节：KU → Topic → Theme → Dimension → Domain，门槛是 ≥2 个 KU 且能说清一个问题。
本库 `03-knowledge/structure/topics/` 是空的，42 张卡全部停在 KU 层。

`domain.yml` 里的 W1.1–W5.x / A–E 是**预设分类轴**，不是涌现出来的节点。两者名字像，性质不同。

## 九、按代价排序的改法

| 序 | 改什么 | 风险 | 动到什么 |
|---|---|---|---|
| 1 | 补 5 类（families/civilizations/buildings/archives/concepts） | 低 | 枚举 + 5 目录 + 判据 + 抽取入口 + 4 条校验 |
| 2 | 启用三只池，把台账 `reason` 里的字段/谓词缺口抽进池 | 低 | 只动 `04-processing/pools/`，不动卡 |
| 3 | 谓词从 80 收到 44（按实际使用 + 手册口径） | 中 | 要改 `predicates.yml` 与存量 52 条关系 |
| 4 | 建第一个 Topic（20 张卡攒批早过了） | 中 | 只加节点，不动卡 |
| 5 | 补 `original_quote` 逐字引文 | 中 | 42 张卡的每条引注都要回原文摘句 |
| 6 | 元数据收成 14 项 + 层级迁出卡 | **高** | 42 张卡重写 + 脚本重写 + 先建结构节点 |
| 7 | 状态改派生（要有 claim 表） | **高** | 先补 38 张卡的逐陈述 claim |
| 8 | 废掉 `adapt.py` 判型，回到 Agent 逐条判 | **高（自废资产）** | 台账、回归、审查全部重来 |

**建议顺序不是 1→8 顺做**。1、2、4 是低风险增量，可以先做；5 是唯一"不做就不合规"的硬缺口；
6、7、8 三个必须一起决策 —— 它们都指向同一件事：**这套库当初是按"卡上带着结构和状态"建的，
手册是按"卡纯粹、结构在外、状态靠算"建的。两种模型不能混。** 混着用，就会出现现在这种
"目录是手册的、内容是自己的"状态。
