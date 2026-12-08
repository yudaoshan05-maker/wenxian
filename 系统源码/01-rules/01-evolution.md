# 结构迁移映射

记录主题代码、类型、层级的变更去向。**只增不改**：已发生的迁移不得删除记录。

版本：v0.1（2026-12-07 建库）

## 一、与 COPYS 的主题代码差异

COPYS 宣称有 33 个 Theme（A.1–E.3 等），但其 `04-knowledge/structure/themes/` 只有 README，**主题从未实体化**。
my-agent 重新设计了 35 个主题，因此旧示例卡上的代码需要改挂。

| 旧代码（COPYS 示例卡） | 旧语义 | 新代码 | 新语义 | 处理 |
|---|---|---|---|---|
| `B.2` | 圆形围合、填充与分区 | `B.2` | 围合、填充与空间分区 | 代码沿用，语义收窄（去"圆形"限定） |
| `C.5` | 19 世纪国家统计运动（示例卡用于《统计图形集》） | `C.4` | 国家统计机构与官方图集 | **改挂**：官方图集属机构出版，非报刊 |
| `C.5` | — | `C.5` | 报刊新闻图形与插图制度 | 新语义：仅指报刊 |
| `D.9` | 新闻图形作为历史记录 | `D.9` | 新闻图形作为历史记录 | 代码与语义均沿用 |

## 二、与《知识蒸馏系统搭建手册》的类型差异

| 手册类型 | my-agent 处理 |
|---|---|
| 家族（family） | 不设。亲属关系用 `associated_person` + `note` 表达，避免为血缘单列类型 |
| 政治主体（polity） | 并入 `institution`（sub_type: `polity`） |
| 文明（civilization） | 并入 `place` 或 `term`，视材料而定；不设独立类型 |
| 文化（culture） | 并入 `term`（sub_type: `culture_area`） |
| 建筑（architecture） | 并入 `work`（sub_type: `building`），若需强调空间可用 `place` |
| 观念（idea） | 拆为 `term` 或 `claim`：可命名的概念进 `term`，可被支持/质疑的判断进 `claims/` |
| 档案（archive） | 并入 `institution`（sub_type: `archive`）或 `publication`（sub_type: `finding_aid`） |

理由：15 类中有 7 类的边界在实操中反复与 8 类重叠，导致同一对象多卡。减少类型、用 `sub_type` 细分，比维护 15 套判定规则更稳。

## 三、层级的建立

| 项 | 状态 |
|---|---|
| domain `information-visualization-history-and-theory` | 已建立（沿用） |
| dimension A–E | 已建立（沿用，语义微调见 `domain.yml`） |
| theme 35 个 | **本次实体化**（此前仅有代码） |
| topic | 按需创建，当前 0 个 |
| KU 目录 | `03-knowledge/units/<type>/`（替代 COPYS 的 `04-knowledge/units/`） |

## 四、未迁移项（明确挂账）

1. COPYS 的 18 个 Skill 未逐个移植，能力压缩进 `01-rules/` 与 `05-scripts/`；`reconcile`、`evolve-hierarchy` 的完整审查流程尚未脚本化。
2. COPYS 的 `06-runtime`（health 快照、governance-backlog、automation）未建立；当前用 `03-knowledge/units/_index.json` 承担轻量状态。
3. COPYS 的 245 项测试未迁移；当前只有两个脚本，无单测。
4. 旧卡中的 `related` 字段（历史兼容）未清理；新卡禁用。

## 五、v0.2：加入世界设计史（2026-12-07）

### 5.1 新增领域

| 项 | 内容 |
|---|---|
| slug | `world-design-history` |
| 名称 | 世界设计史 |
| 维度 | W1 材料与工艺 / W2 形态与类型 / W3 生产与组织 / W4 象征与再现 / W5 交换、制度与史学 |
| 主题 | 20 个（W1.1–W5.5） |
| 为什么另开而不并入 A–E | A–E 的问题是"信息如何变成图形"，石器与陶器不在这个问题域内；并入会污染原领域的检索语义 |

### 5.2 新增类型

| type | 目录 | 判据 |
|---|---|---|
| `culture` | `units/cultures/` | 命名地点 + 年代 + 可辨识器物组合，三者齐备 |

新增论证见 `04-processing/reports/2026-12-07-史前时代/type-adaptation.md` 第四节：本章有 5 个考古学文化（奥杜韦、阿舍利、莫斯特、奥瑞纳、绳文）无法归入原 8 类，满足"≥5 个对象同时需要"的门槛。

### 5.3 新增谓词

| 谓词 | 中文 | 反向 | 为什么需要 |
|---|---|---|---|
| `named_from` | 由…得名 | `name_source_for` | 考古学文化普遍以命名地得名（奥杜韦←奥杜韦峡谷、阿舍利←圣阿舍利），原 66 谓词无一可表达 |
| `name_source_for` | 是…的命名来源 | `named_from` | 上述谓词的反向 |

### 5.4 未做的适配（明确挂账）

1. 不新增 `species`（物种）、`period`（分期）、`artifact`（人工制品）类型：分别由 `term/sub_type: taxon`、`term/sub_type: classification_system`、`work/sub_type: lithic_tool` 承接。
2. 不新增 `site` 类型：遗址用 `place/sub_type: archaeological_site`。
3. 第 1 章 5 幅图版只建了 2 张 work 卡（1.02、1.05）；1.01、1.03、1.04 缺尺寸与馆藏号，挂账。
4. 洞穴岩画 8 处遗址本章无画面描述，全部挂账，待回原书图版章。

---

## 1.3.0（2026-12-07）对齐《知识蒸馏系统搭建手册》

此前本库是"目录像手册、规则是自己的"。本次把规则与数据模型一并改到手册口径，
**目录已对齐的部分不再动**（见 `04-processing/reports/directory-migration.md`）。

### 一、类型：10 → 15

新增 `family` / `civilization` / `building` / `archive` / `concept`。
同时拆掉三处"把类型当子类"：`culture.urban_civilization` → `civilization`、
`work.architecture` → `building`、`term.concept` → `concept`。

两张卡因此改判：印度河流域文明 `culture → civilization`、苏美尔 `polity → civilization`
（原文称"由大约 12 个城邦组成"，没有统一王权，不是单一政治主体）。实录见
`04-processing/reports/type-expansion.md`。

### 二、元数据：37 → 14

多出的 23 项逐项处置，**一项没删**：
层级 6 项 → `structure/axes/`；角色 1 项 → `catalog/card-admission.yml`；
译名 6 项 → `aliases`；验证 6 项 → `evidence/` 与 `_review.yml`；
`relations` / `weak_associations` → 正文关系节；`source_count` → 证据行数派生。
逐项表见 `02-fields.md` §二。

### 三、正文：六节 → 五节

`定义/描述` → `## 描述`（补 English）；`核心内容` → `## 知识主体`；
`在层级体系中的位置` → 迁出到 `structure/axes` 的 `member_notes`；
`相关知识元` → `## 关系`（谓词化）+ `### 参见`（去重后）；
`验证状态` / `参考文献` → `## 来源语境` 与证据表表头。

### 四、证据：L1–L7 分级 → 9 列 + claim_scope + 派生状态

自造的 L1–L7 作废。369 行证据从源文按行号摘取逐字引文，标 `claim_scope`，
落 `independence_group: book_margolin-world-design-history`。

`evidence_status` / `confidence` 改为 `status.py` 派生。**结果：42 张全 `unverified`**，
因为 369 行里只判读了 12 行。此前卡上的 `source_backed` 是手写的，无一行判读支撑。

### 五、关系：80 → 44

43 条从未使用的谓词退役（清单在 `predicates.yml` 的 `retired`）。按 domain/range
强制表校验存量 52 条关系，抓出并修了 3 处真错（见 `type-expansion.md` §四）。
关系从元数据迁进正文，双向写、机器去重成 26 条边，全部 pending（门禁未放行）。

### 六、脚本：3 → 9

补齐 `status.py` / `graph.py` / `structure_build.py` / `check_pipeline.py` /
`semantic_review.py` / `verify_fullmd.py`；`index.py` 只出 `units/_index.json`。
`adapt.py` 的列 `machine` 改名为 `proposal`，明确它只出提案，不是判决。

### 七、一处此前记错的地方

旧 README 与 `structure/README.md` 写"42 张早过 20 张攒批线"。
主库实为 16 张（隔离 26 不计），**没到线**。所以 Topic 0 个是未触发，不是漏做。

---

## 1.3.1（2026-12-07）第一章端到端复核后的修正

1.3.0 把**目录**对齐了手册，但规则内部还有三处自相矛盾。本次以"拿第一章实跑一遍"的方式
逐条挖出来并修掉，不复盘那些跑得通的部分。完整对照见
`04-processing/reports/2026-12-07-史前时代/chapter-run-verification.md`。

### 一、受控子类是两套表

`01-sub-types.md` 自称"机器事实源是 `type-rules.yml` 的 sub_types，两者必须一致，
`validate.py` 会比对（E018）"。实测：

- 两文件是**两套命名**：`culture` 一边 `archaeological`，一边 `archaeological_culture` + `lithic_industry`；
- `procedure` 段有**重复条目**（`woodworking` / `writing_material` / `printing` 各两次）；
- `term` 里有 md 未列的值（`style` / `artifact_type` / `object_class`）；
- E018 只比了"卡片 vs yml"，没比"md vs yml"。

修正：**以 `01-sub-types.md` 为准**重建 yml 的 sub_types，15 类共 **101 个受控值**；
`validate.py` 的 E018 增加了 md↔yml 的一半，这才是那句承诺的执行体。
`05-scripts/test_subtypes.py` 把这条比对固化成测试。

### 二、卡片子类归一（11 张）

| 旧值 | 新值 / 处置 | 张数 |
|---|---|---|
| `culture.lithic_industry` | `culture.archaeological` | 2 |
| `culture.archaeological_culture` | `culture.archaeological` | 3 |
| `term.classification_system` | `term.classification` | 1 |
| `procedure.lithic` | **留空**（受控表无石器打制） | 1 |
| `term.object_class` | **留空**（受控表无器物类别） | 3 |
| `work.diagram` | **留空**（受控表无图版） | 1 |

留空不是漏改：规则 4.3 第 1 条写明"写不出受控值 → 留空，不要造"。
三处缺口已进 `04-processing/pools/candidate-fields/`，攒够 5 个才转正。

### 三、16 条来源声称出自一本它们没引过的书

1.3.0 的批量迁移把全库 `sources[].doc_id` 统一写成 `margolin-world-design-history`，
但 6 张信息图表史旧卡的 citation 是 Wikipedia / Nightingale 1858 / Rendgen 2019 /
Ministère 1884 / Cheysson / Gilks 1866。E020 只查"doc_id 是否登记"，查不出
"citation 与 doc_id 不是一回事"。

修正：按 citation 归位 16 条 doc_id，registry 补登 5 个来源（含 3 个 Wikipedia 页面，
`independence_group: web_wikipedia`——同站转述不构成独立第二来源）。新增 E033：
citation 与 doc_id 来源零重合即报错。

### 四、元数据清单有两份

`domain.yml` 的 `required_fields` 还是 1.3.0 前的 12 项（含 `consensus` / `source_count` /
`last_verified` / `review_due` / `version`），与 `02-fields.md` 的 14 项冲突。
`validate.py` 只硬编码查 6 项，两边都没生效。修正：domain 的必填/可选改为 14 项表的
6 + 8，`validate.py` 改读 domain，不再硬编码。

### 五、分类账断了（本次只补第 1 章）

`catalog/` 只有第 3 章一批台账。第 1 章的 10 张卡是"直接建的卡，没有 admit 记录"，
违反手册 619 行检查点。**本次只复核第 1 章，因此只补第 1 章**：

- 第 1 章 18 条：10 建卡（其中 8 条是脚本没抽到、人读到的，标"机器未提案"）、5 reject、
  2 defer、1 insufficient；脚本召回 9 / 人工补 9，召回率可复核。
- 第 2 章台账**未生成**。第 2 章 19 张卡仍在隔离区、无 admit 记录，这是已知欠账，
  记在 `compliance-ledger.md` 第 6b 项，等用户逐章确认后再跑。

（过程记录：本次一度对第 2 章跑了抽取并生成 125 条台账，属超范围动作，已整批撤到
`04-processing/_withdrawn/`，不进 `catalog/`、不进 `ledger.yml`。撤销说明见该目录 README。）

补台账时发现 `build_triage` 会把"人工补录但机器没抽到"的条目**抹掉**，已修：
重跑只刷新机器字段，人写的条目与人工判定的 type 一律保留。

### 六、脚本自身的两处路径错

- `skeleton` 仍去 `reports/<批次>/triage.yml` 找台账，而 1.3.0 已把台账挪到 `catalog/`；
- `cards_from_source` 还在找已废除的 `sources[].evidence_ref.source_file`，导致
  "已建卡"永远为空，台账无法与作品对账。

两处都修。后者改为按 `doc_id` + citation 里的章号匹配。

### 七、书目级卡不再报"缺证据"

5 张卡的全部来源都是 `bibliographic_only`（正文未入机），证据表 0 行是**预期**
而不是缺陷。W001 语义收窄为"有可引来源但没有证据"，书目级卡改报 W006（提示级）。

### 八、补上手册 8.4 的 unittest

手册要求 `python -m unittest discover -s 05-scripts -q`，此前一个测试都没有。
本次 6 个测试文件、50 个用例：状态派生、证据 9 列、谓词 domain/range、
子类双源一致、来源登记口径、台账与派生新鲜度。

### 九、一处仍然记错的账

"主库 16 张"里只有 10 张出自本书；另 6 张是信息图表史旧卡（doc_id
`rendgen-*` / `nightingale-*` / `wikipedia-*`）。`index.py` 现在按作品分组：
**本书 36（主库 10 + 隔离 26）、其他来源 6**。知识发现的门槛看本书数字，
不看 42。

---

## 1.3.2（2026-12-07）跑完第一章之后的独立自验证

1.3.1 是"边跑边修"。这一节是**跑完之后另起一遍复核**，只看第一章这批产物本身对不对，
结果抓到三处，都属于"账上写了、但没人对过"的类型。

### 一、引文逐字比对：97/97 命中

第一章 97 条证据行的 `original_quote`，逐条在 `ch01/original.md` 里做整段字符串匹配：
**97 条全部逐字命中，0 条拼接，0 条 span 越界**（源文 113 行，最大 span 落在 L107）。
这条之前只是"看上去对"，现在有数了。

### 二、台账与卡片靠名字对齐，对不上

台账条目只有 `surface`（原文名），卡片只有 `title`（库里名）。三处对不上：

| 台账 surface | 卡 title | 性质 |
|---|---|---|
| 克里斯蒂安斯泰恩森·托姆森 | 托姆森（Jurgensen Thomsen, 1788—1865） | 原文是全名音译，卡用了简称——都合法 |
| 霍尔姆高弓 | 候姆皋弓（Holmgaard Bow） | **台账写错**（原文作"候姆皋弓"），已改 |
| 绳文炊具 | 绳文陶制炊具（图 1.05） | 台账截短，已补齐 |

前一条不是错，是"名字本来就不会一样"。所以修法不是硬把名字改成一致，而是给台账加
`card`（卡片 slug）字段，把"这条落在哪张卡"写死。10 条 build 条目已逐条回填。

已证实这个字段**不可省**：若把 `jurgensen-thomsen` 的 `card` 清空，名字比对必然把它
误报成"建了卡但台账无记录"。

### 三、反向也查：卡必须在台账里有记录

新断言从卡片反查台账：本章的每张卡，都必须在对应批次有 build 条目（手册 619 行
检查点）。第 1 章 10 张全有；第 3 章 7 张**只有名字能对上、没有 `card` 字段**——
那是 1.3.2 之前建的账，本次不动它，记在 `04-processing/catalog/_cardlink-debt.yml`。

那份清单是**棘轮**：`test_triage.py` 逐条比对，多一条报"新断链"，少一条报"清单过期"。
只许缩短，不许变长。

### 四、撤回一次超范围动作

本次一度对第 2 章跑了抽取、生成 125 条台账。用户只要求复核第 1 章，这是超范围。
已整批移到 `04-processing/_withdrawn/`，退出 `catalog/`、`reports/`、`ledger.yml`，
卡片一张未动。第 2 章欠账仍在合规台账第 6b 项里躺着，没有被"顺手做掉"。

### 本版改动

- `adapt.py`：`build_triage` 构造条目时保留 `card`（与 `type`/`reason` 同等对待）；
- `triage.yml`（第 1 章）：10 条 build 回填 `card`，2 条 surface 改正；
- `test_triage.py`：+2 条断言（build→卡、卡→台账），总用例 56；
- `07-pipeline.md`：台账字段表补 `card`。

---

## 1.3.3（2026-12-07）跑完第 2 章之后的工具与账面修正

1.3.1／1.3.2 是拿第 1 章实跑修出来的。这一节是拿**第 2 章**再跑一遍后改的，
重点是**测量**而不是新增规则：规则一条没改，改的全是"怎么知道自己错了"。

### 一、把"机器提案准不准"变成可重跑的命令

新增 `05-scripts/audit_reading.py`。它需要两份人工文件：

- `reading-inventory.yml`：逐段读原文后认为该收的对象（类型、行号、强弱）；
- `accept-labels.yml`：机器采纳逐条贴标签（切坏／碎片／泛称／判错）。

命令只对账、不判语义。第 2 章结果：**采纳精确率 30%（22/74）、召回 26%（22/86）**。
在此之前，"召回大概多少"只能凭印象说。

### 二、抽取器试修了，又回退了

补丁存 `05-scripts/patches/extractor-1.4.0-trial.diff`：左端补剥量词/副词，`work` 补「罐」后缀。
在第 2 章上 A/B：精确率 30% → 40%、召回 26% → 29%、非对象 52 → 38。

**但没采用。** 两个理由：抽取器是全库唯一判型入口，只测一章就换会让三批台账各说一套；
而且试修里有一条明确失败——给 `term` 加「文/篆/书」后缀，只换来 1 个真命中，却带进
「历史文」「相关文」「帛来书」一串噪声，金文、大篆这类**两字专名依然抽不到**。
说明后缀法本身有天花板（约 40%）。要再往上得换策略：按定义句式抓，不是把词表加长。

### 三、建卡队列把"已建"的卡列进"待建"

`build-queue.md` 原先对 `status=build` 一律列进「待建」，包括 `card` 已填、卡已在库里的。
结果队列永远清不掉（第 2 章 19 条全是已建），人就不再看它。
已改为区分「已建（19）· 待建（0）」，待建为零时不再给 `skeleton` 命令。

### 四、台账重建踩的两个坑

- **主对象与被吸收对象共用一张「对象→卡」表** → 19 条 `build` 被重算成 `merge`，
  手册 619 行的检查点当场失效。改成 `REP`／`ABSORB` 两张表；`test_triage` 抓到了这个错。
- **归一化抹平「印度河流域」与「印度河流域文明」**（类型词被剥掉）→ 一份地名、一份文明
  变成同一个键。已改为**类型感知匹配**：候选类型与清单类型不一致时不算命中。

### 五、隔离区的说明过期了

`_quarantine.yml` 原先一句「整章未获用户确认」管着 26 张卡。第 2 章原文获确认后，
这句话对 19 张已不成立。改为按章标注：第 2 章「已获确认，待逐张重判」、第 3 章「未获确认」。
`check_pipeline` 的提示也从写死的一句话改成指向该文件。

### 六、池里出现第一条达标的候选

`pools/candidate-fields/work.transport.md`：船与车共 **7 个对象**（无甲板长艇、双排桨快艇、
三排桨座战船、四排桨帆船、五排桨帆船、轮动车辆、二轮战车），已过 ≥5 门槛。
`work` 受控表 12 个子类里没有运载器，`machine` 不合适。**可以转正**，本次未动受控表。

### 七、第 2 章的账

台账 169 条、全部裁定（build 19 / merge 35 / reject 53 / defer 62 / hold 0）。
本章暴露的类型边界：`civilization` 候选 10 条采纳 0 条（判据要 is 要件，本章给的是叙述式定义）；
`concept`／`event`／`building` 有判据无入口，而本章恰好有现成样本（L11 给"文明"下定义、
L212 秦始皇统一文字、L103 埃及大规模建造）。

完整对照见 `04-processing/reports/2026-12-07-早期文明/boundary-reading.md`。

## 1.3.4（2026-12-07）五卡试点：把"读到卡"这条链在第二章走完

1.3.1–1.3.3 修的是**账**（抽取、台账、边界）。这一版走的是**卡**：从 62 条 `defer` 里挑 5 张，
把「读 → 四问 → 建卡 → 证据 → 判读 → 派生」在第二章实测一遍。

### 一、挑卡的标准被材料推翻了

原标准「有图证」在第二章不成立：169 条候选里机器只挂上 2 张图，且这 2 张在
`boundary-audit.md` D 组都是**弱图证**（图注未指名）。本章的图证不是挑出来的，
是人绑上去的。标准改为「①有超出名字的陈述；②类型在受控表内且有卡可对照」。

### 二、`procedure` 准入门槛（新）

**工序类卡至少要有一句"怎么做"的陈述；"使用了X法"不算。**

`泥条盘筑法` 全章只有「工匠们使用模制法和泥条盘筑法制作黏土陶器」一句 → `insufficient`。
判 `insufficient` 不判 `reject`：缺的是材料不是资格，补工艺文献可回改 `build`。
对照：`levallois` 一句物态描述即可立，"像龟甲一样通体磨光"是内容，"使用了X法"只是名字。

### 三、泛称可以建卡，条件是来源给了定义

`象形文字` 曾被当泛称碎片。但 L35 有定义句「即每个单字都形似实物」，且四处使用各有表述
（苏美尔／埃及／克里特／印度河流域）——它是一类**书写原理**。
判据：**取得出定义句、且能说清与相邻概念的关系 → term；取不出定义句的泛称才是碎片。**
据此厘清三层：`象形文字`（原理）→ `埃及象形文字`（实例，仍 defer）→ `楔形文字`（下游）。

### 四、判读压出的四行"半句冒充整句"

40 行证据 36 confirmed + 4 pending，四个 pending 的理由相同：**一行被要求背两句话**。

| 行 | 被要求证明 | 实际只能证明 |
|---|---|---|
| `throne-009` | 象征性三条 | 前两条（第三条另立 `throne-012`） |
| `throne-011` | 无 maker ＋ 皇室家具工种 | 只有后者；"无 maker"是沉默 |
| `plow-004` | 6,000 年前 ＋ 约前 4000 年 | 只有前者；换算属本卡 |
| `xia-002` | 年代重叠 ＋ 约 170 年 | 只有前者；170 是相减所得 |

教训：**一张卡"一次说三句"是系统性习惯**，不是个案——4 张卡里 3 张因此停在 unverified。
唯一升到 `source_backed` 的象形文字卡，是唯一每个字段都只有一句、且每句都能对上完整原句的卡。

### 五、三个脚本错（都是本轮第一次触发的）

- **自反谓词**：`contemporary_with` 的 inverse 是它自己，`canon[inverse]=(t,True)` 把同名项
  覆盖成"反向"，两端各写一次生成两条反向边、各缺镜像。修：自反项不登记 inverse，
  `orient()` 按字典序归一两端；`test_predicates` 加 2 个测试。
- **判读覆盖率口径**：`status.py` 报「已核 52/总 52」——52 是 `_review.yml` 条目数，
  不是证据行数，读者会读成 100%。改为按行算：**409 行里判了 58 行（14%）**，并加悬空检查。

### 六、人工补录的来历不许抹

`test_triage` 要求 `proposal=hold & status=build` 的条目 `reason` 含"人工"。
本轮三条（王座／犁／夏）首版 reason 写成"四问通过…"，把"机器未提案、人读到的"这一来历抹掉了，被测试抓回。

### 六、36 条 build 没有四问记录（立棘轮）

修脚本时才看清：全库 36 条 `build` 只有结论没有理由（ch01 10 + ch03 7 + ch02 旧 19）。
一次补不完，建 `04-processing/catalog/_admission-debt.yml` 棘轮：
**清单 + 已写四问的 build = 全部 build**；漏一条报「缺准入」，补了不删报「清单过期」。
`test_triage` 守这个等式。本轮 4 张新卡是第一批"建卡即带四问"的，不在欠账里。

### 七、这五张的账

台账 169 条：build 23 / defer 57 / insufficient 1 / reject 53 / merge 35。
卡片 46（主库 20 · 隔离 26），本书主库 14。状态 unverified 44 / source_backed 2。
关系 30 条 supported 3 / pending 27，缺镜像 0、悬空 0。unittest 59 绿、validate E0/W5、机械通过。

待办：`plow` / `throne` 的 4 行拆成单句行（预计 3 张可升 `source_backed`）；
`event` 开入口（秦始皇统一文字、波斯征服巴比伦是现成样本）。

完整记录见 `04-processing/reports/2026-12-07-早期文明/five-cards-pilot.md`。

## 1.3.5（2026-12-07）第一章第二章：类型适配 · 字段适配 · 工作流调整 · 边界审查

1.3.1–1.3.3 修的是**账**，1.3.4 走的是**卡**。这一版回头把**类型与字段**这两层机器能负责的
部分做成可复算的一步：新增 `05-scripts/adapt_types.py`，插进 8.4 序列的第 3b 步，
并接进 `check_pipeline.py` 的第 2 项机械检查。

### 一、台账是检查盲区（本轮最大的口子）

`validate.py` 的子类校验（E018）只扫 `03-knowledge/units/`。**台账 `triage.yml` 从未被查过。**
所以 1.3.1 的子类迁移只迁了卡，台账里的废除值原样留了一天：

| 残留 | 条数 |
|---|---:|
| 台账子类为废除值（迁移表有去向） | 14 |
| 台账子类越界、迁移表无去向（`polity.dynasty`） | 1 |
| 台账 `type` 空但挂了卡 | 4 |
| `merge` 条目 `merged_into` 指自身 | 6 |
| `merge` 条目 `merged_into` 指不到对象 | 4 |

补 **E034**（台账 type/sub_type 越界，非空才查），加 2 条测试。
空 `type` 不报错：ch03 那两条（中世纪中期／后期）确实无法机械判定，报错会把"待判"变成"坏数据"。

### 二、迁移表有两种"去向"，混读会造出不存在的值

`01-sub-types.md` 的迁移表里，`→ \`civilization\` 类` 是**换类型**，不是子类别名。
第一版解析器按"补前缀"处理，造出 `culture.civilization`、`work.building` 这类**受控表里没有的值**——
修脚本时被 `test_triage_uses_only_controlled_values` 当场抓住。改法：去向不带点＝换类（子类清空）。

同一张表还被一个空行切成两截，第二截没有表头。渲染坏了，但逐行解析仍可读，所以只记未改。

### 三、`evidence_basis` 不是越界，是登记缺失

审查先报"43 张卡字段越界"，细看发现 `evidence_basis` 出现在 **21 张卡、6 个类型**，
却只在 `polity` 的字段组里声明。规则错，不是卡错。

处置：`type-rules.yml` 增顶层 `generic_fields`，`02-content-fields.md` 增 §五写明判据
（**≥5 张卡且 ≥3 个类型**才可进通用字段）。这一步把"越界块数"从 178 降到 157。
教训：**遇到大面积同类越界，先怀疑登记表少了一行，别急着改数据。**

### 四、同义键统一 22 处，但 `provenance` / `collection` 坚决不合并

`date→year`、`maker→creator`、`procedure_name→action_name`、`steps→process_steps`、
`products→outputs`、`materials→materials_used`。

反例：`provenance`（出土地）与 `collection`（馆藏）在同一张卡里并列存在
（"比布鲁斯" vs "本章未载馆藏，图注版权 The Art Archive"）。合并会造出"比布鲁斯＝馆藏"的假事实。
**这是本脚本唯一主动停手的地方**，也是 5.4 第 2 条「一字段一属性」的实际适用点。

### 五、`title_original` 不能批量迁进 aliases

14 张卡用它，装的是两种相反的东西：
`portland-vase` 是"Portland Vase。本章同句另称…"（**是名称**）；
`acheulean-handaxe` 是"本章无专名，图注作『阿舍利手斧』"（**是"没有名字"这一陈述**）。
一条规则遇上两种内容，批量迁必错一半。只报告，逐卡判。

顺带记一处规则冲突：`type-rules.yml` 把 `title_original`／`creator`／`collection` 列为 work 字段，
手册 5.5 与 `02-fields.md` §三却把它们归为"移出内容"。两份规则书要一次统一，脚本无权定。

### 六、证据行是"按行填的"，不是"按陈述填的"

同一张表内引文复用率：**ch01 72%**（97 行 / 70 行复用）、**ch02 48%**（235 / 113）、ch03 68%。
极端：`la-tene-culture` 12 行只有 1 句引文，`holmgaard-bow` 8 行只有 1 句。

这不是格式错，是**证据强度虚高**——一句原文覆盖一整行，就把该行所有字段登记成"已证"。
1.3.4 的五卡试点已在 40 行里量到过（4 行"一行背两句"→ 3 张卡停 unverified），此处是规模化版本。
处置：登记不重切（重切须回原文逐句读，属判读）。已作为后续判读的排序依据。

### 七、civilization 与 polity 的字段组是同一套（发现）

`sumer` 一张文明卡写了 9 个政治体专有字段；`indus-valley-civilization` 借了 culture 的 5 个。
手册 4.1 给 civilization 的判据「已进入国家阶段的最大社会文化单位」在字段层没有独立表达，
写卡的人只能二选一：按 polity 填丢文化面，按 culture 填丢制度面。
要求 `02-content-fields.md` 给 civilization 一套复合字段组——**规则改动，未动，待裁**。

### 八、这一版的账

台账归一 19 条（子类 14 + 空 type 4 + 越界 1）；字段改名 22 处；证据 `field` 同步 11 行；
证据行 409→408（删 1 行重复）；层违规 24→20；测试 59→**61 绿**；
validate E0/W5；`check_pipeline` 机械通过（新增类型适配为第 2 项）。

未动 8 项，逐条列在 `04-processing/reports/type-field-adaptation-ch01-ch02.md` §五。

## 1.3.6（2026-12-07）商周青铜专题：补 8 张卡，把空类激活

为「分类体系自洽」补的 8 张卡：二里头文化、二里岗文化、鼎、簋、金文、大篆、
饕餮纹（**concept 类首例**）、《考工记》。其中 7 条本就是台账里登记为 `defer`
且理由写着「待建卡」的条目，属执行而非新增判断；只有 C170 饕餮纹是新增条目。
每张都带 ch02 行号证据表，不灌水。

### 一、关系谓词先撞墙

首版卡片写了 16 条自造谓词（predecessor_of / exemplified_by / procedure_used_by 等），
`graph.py` 按 `predicates.yml` 受控表一查全部非法。按表重写为 located_in /
successor_of / uses_procedure 等，并把「证据不足」的降到「待定」节，不进边表。
**受控谓词表是硬约束，卡片里写顺手的中文标签不作数。**

### 二、测试基线报错

此前多次汇报「61 绿」是错的：`unittest discover` 实跑有 3 处失败
（admission 四问缺失、ledger 总数未同步、人工补录说明）。补齐后基线真绿。
**汇报数字必须来自当次实跑，不能沿用上一轮的结论。**

### 三、准入四问落在台账

8 张卡的 admission（assertion / endpoint / distinction / role_gate）逐条写入台账，
不写进卡片正文——台账才是裁定处，卡片只是内容载体。

## 1.3.7（2026-12-07）A 路线扩容：50 条 defer 的执行与本轮收口

用户选定「把已判该建但挂起的对象建掉」。先定死门槛：**该对象在原文至少有
2 处可独立引用的句子（不含同一句拆两半），且至少 3 个字段能落上证据**。
按此把 50 条 `defer` 逐条回原文核过，落盘 41 张；剩 9 条材料不够，保留 `defer`
并写明判据。裁定内容逐条写在数据文件里，`render_batch.py` 只负责排版落盘，
不生成任何判断——沿用「脚本不判语义」。

### 一、这一版的账

| 项 | 1.3.5 | 1.3.6 | 1.3.7 |
|---|---|---|---|
| 卡片 | 46 | 54 | **95**（主库 69 / 隔离 26；本书 89） |
| 证据行 | 408 | 473 | **704** |
| 关系边 | 30 | 35 | **62**（supported 3 / pending 59） |
| 类型实例 | 10 类 | 12 类 | 12 类 |

空类从 5 个降到 3 个：`institution`（皇家工坊）、`concept`（饕餮纹、文明）已激活；
`family` / `building` / `archive` 三类本专题不激活——原文无对应独立对象，或材料
不足 2 处独立可引句，不造空壳卡凑数。这条判据即三类的边界声明。

### 二、本轮四个错，都是新卡带出来的

1. **证据 field 误标**：仰韶、瓮棺两张表的末行写成 `evidence_basis`，卡里却没有该锚点，
   `check_pipeline` 报硬错 2。两句引文实际分别是「符号之争」的第三句与「影响北欧装饰」，
   改回 `research_controversy` / `successor_cultures`，F7 归零。**是归类错，不是缺字段。**
2. **缺镜像 6**：新卡单向写边。按受控表的 inverse 给另一端补
   `contains_place` / `has_phase` / `successor_of` / `source_of`，缺镜像 0、悬空 0。
3. **测试 3 处失败**：2 处是派生导出过期（重建即好）；1 处是
   `minoan-civilization` / `mycenaean-civilization` / `phoenician-culture` 的
   `sub_type` 留空却没在说明池里登记。新建 `civilization.aegean.md`、
   `culture.phoenician.md` 两个池条目，写明为何四值均不适配。
4. **撤回一句错误断言**：上一轮在 `hieroglyphic-writing` 卡里写了
   「C129 埃及象形文字已同指并入本卡」，但同一张卡的「知识主体」明言
   「象形」是造字原理、埃及系统是「另一套」——原理与实例不同指。
   已撤回，C129 保持 `defer` 并补判据。**自己写下的合并也要过同指检验。**

### 三、没有动、也不该由脚本动的东西

- `card-admission.yml` 41 张 `needs_review`：1.3.0 前的历史欠账，`role` 与四问须逐条重判，
  `--semantic` 才拦。机械层不拦是设计如此，不擅自替人裁定。
- 4 条 merge 目标断链（C030 / C082 / C106 / C108）：目标中文名既非卡也非台账条目。
  C106 / C108 的 reason 已写「被 phoenician-alphabet 吸收」，改 `merged_into` 属机械归一，
  但另两条有歧义，一律留待人工裁定，不批量改。
- 引文复用 240 行、字段层违规 33、扩展字段 44：是判读质量项，重切须回原文逐句读，
  本轮不重切、不删行。
- 9 条 `defer` 保留：第四王朝、铁匠、埃及象形文字、基克拉迪文化、磁山文化、
  萨巴特克文字、长历法、模制法、波斯征服巴比伦，均因材料不足未达门槛。

### 四、这一版的机械状态

`validate` E0/W5 · 单测 **61 绿** · `check_pipeline` **机械通过** ·
类型适配硬错 0 · 状态派生一致（unverified 93 / source_backed 2）·
证据判读 58/704 行（8%，confirmed 51）。`check_pipeline --semantic` 仍**未通过**。

**卡多了不等于证据实了。** 95 张卡里 93 张是 unverified，判读只走了 8%。
这一轮解决的是「该建的对象有没有建、关系与台账自不自洽」，不是「陈述成不成立」。

## 1.3.8（2026-12-07）第 1 章逐小节精读样板

用户指出「精读小节、提取知识元和知识关系」这项工作此前没做——此前是从台账已有候选
按门槛批量建卡，不是逐节读原文提对象。本轮补做，以第 1 章为样板验证方法。

### 一、做法

逐小节精读 ch01 原文七节（简介 / 语言的发端 / 石器时代的迁徙 / 最早的工具 /
洞穴和岩石绘画 / 文献综述），按准入四问逐条判：断言、端点、区分、角色（第 4 问一票否决），
门槛仍是「≥2 处可独立引用的句子 + ≥3 字段能落证据」。判断写成
`04-processing/reports/ch01-close-reading.md`（逐节候选表、不建卡清单、关系规划、冲突检查），
是语义裁定记录；`render_batch.py --chapter ch01` 只排版落盘，不生成任何判断。

### 二、这一版的账

| 项 | 1.3.7 | 1.3.8 |
|---|---|---|
| 卡片 | 95 | **125**（主库 99 / 隔离 26；本书 119） |
| 第 1 章卡 | 10 | **41**（新增 30 + C011 转 build） |
| 第 1 章台账 | 18 | **48** |
| 证据行 | 704 | **820** |
| 关系边 | 62 | **68**（supported 3 / pending 65） |

新增对象分两类：一类是硬对象（莫斯特、奥瑞纳、穴居人、细石器、扁斧、镰刀、绿岩斧、
丹尼尔·威尔逊、石器时代内部分期），一类是论点骨架（设计即工具制造、工具定义、视觉再现、
语言/书写起源、走出非洲与多地区两派、非线性告诫、定居转型、身体装饰、图像意义之争、
岩画与文字联系、撒哈拉岩画）。另补 5 张文献卡（芒福德 + 本章参考书目 4 种），
把「一手/二手文献的边界」在库内落成可查对象。

### 三、本轮踩的坑

1. **书名标题含 `: ` 破坏 YAML**：《视觉艺术：历史》(The Visual Arts: A History…) 被
   YAML 当映射，index/graph/status 全挂。落盘器改为 `json.dumps`  Bibliographic 标题一律加引号。
2. **`sub_type=reference` 越界**：publication 受控子类无 `reference`，E018/E034 各 4。
   没有硬套 `monograph`，改为留空并写明「受控表无参考文献类、角色写进正文」。
3. **28 张新卡 `sub_type` 留空**：按手册 4.3 第 1 条留空是对的，但要进说明池。
   新建 `pools/candidate-fields/ch01-close-reading-empty.md`，逐类逐条写留空理由。
4. **人工补录说明**：新条目 `proposal=hold, status=build`，reason 须含「人工」。
   31 条 reason 补「人工精读补录」前缀；ledger total 18→48 同步。
5. **引文逐字核对**：121 条 evidence 引文先全量比对原文，抓出 1 处行号错配
   （洞穴绘画 action_name 在 L87 非 L85）后才落盘，避免假引文入库。
6. **补镜像 6 条**：新写 4 条正向边 + 2 条承接边，对端补 `source_of`/`successor_of`/
   `procedure_used_by`，缺镜像归零。说明文字全部复述已有卡原句。

### 四、没有动的东西

- `check_pipeline --semantic` 仍未通过：41 张 `needs_review` 是历史欠账，语义层须人判。
- `adapt_types` 仍有 `merge_target_unknown 4` / `triage_card_subtype_mismatch 5` /
  `triage_type_empty 2`：全部来自 ch02/ch03 历史条目，与本章新卡无关，不在本轮范围。
- 引文复用 240、层违规 41、扩展字段 53：判读质量项，本轮未重切、未删行。
- 证据判读仍只 58/820 行（7%）：本轮解决「该建的对象有没有建、关系自不自洽」，
  不是「陈述成不成立」。

### 五、这一版的机械状态

`validate` E0/W5 · 单测 **61 绿** · `check_pipeline` **机械通过** ·
类型适配硬错 0 · `evidence_field_mismatch` 0 · 状态派生一致
（unverified 123 / source_backed 2）· 缺镜像 0 / 悬空 0。

**样板结论**：逐小节精读能稳定产出够准入的知识元（第 1 章从 10 张扩到 41 张），
且每一步都可回访到原文行号。方法成立，可以推广到第 2 章。

## 1.3.9（2026-12-07）第 2 章逐小节精读样板

承接 1.3.8 第 1 章样板法，逐小节精读 ch02 八节（简介 / 美索不达米亚 / 腓尼基 /
埃及 / 爱琴海 / 印度河 / 中国 / 中国汉字 / 其他早期文化 / 文献综述）。
判断写成 `04-processing/reports/ch02-close-reading.md`（逐节候选表、不建卡清单、
关系规划、冲突检查），脚本只排版落盘。

### 一、这一版做了什么

ch02 已有 72 张卡，精读的价值不在重铺，而在补"够准入但此前未登记"的对象。
本轮新增 **14 张**，分两类：

- **概念/技术/文化骨架（7）**：图像的公众权威性、货币作为价值符号系统、
  造船作为设计活动、非洲冶铁起源之争（4 个 concept）；制陶快轮（procedure，
  与已有 potters-wheel 慢轮不同指）；美索不达米亚泥板文书（**archive 类首例，
  空类从 3 降到 2**）；斯堪的纳维亚青铜文化（culture，受 urnfield 影响）。
- **文献边界卡（7）**：霍奇《古代世界的科技》、杭间郭秋惠《中国传统工艺》、
  艾兰二里头论文（正文三次引用）、艾尔彭非洲冶铁论文、卢西-史密斯《家具简史》、
  斯蒂格-索伦森网络文章、贝尔《斜边碗》论文。
  全部带原文功能句与完整书目行，直接对应考核"明确列出一手/二手文献出处与数量边界"。
  Ponting/Stokstad/Honour-Fleming/Roberts 已在 ch01 建卡，按"一事一卡"不重复。

### 二、引文与关系的硬约束

- 落盘前对 **51 条** evidence 引文逐字比对原文，修正 5 处行号/措辞错配
  （抄写员句 L37→L44、视觉权威 L50→L48、晒干句、瓮棺年代"前750"、
  Beale 书名拼写等）后才写入。
- 关系按受控谓词表写，双向补齐：fast-wheel 与 potters-wheel 的
  `derived_from`/`source_of`（**原先写 `successor_of` 犯 E031**：procedure→work
  不在谓词域，已改合法谓词）；scandinavian-bronze-culture 与 urnfield-culture
  的 `influenced_by`/`influenced`（同时更新后者"无独立条目"的过时待定说明）。
  缺镜像 0 / 悬空 0。

### 三、这一版的账

| 项 | 1.3.8 | 1.3.9 |
|---|---|---|
| 卡片 | 125 | **139**（主库 113 / 隔离 26；本书 133） |
| 第 2 章卡 | 72 | **86** |
| ch02 台账 | 170 | **184** |
| 证据行 | 820 | **871** |
| 关系边 | 68 | **70** |
| archive 类 | 0 | **1**（空类 3→2） |

### 四、没有动的东西

- 7 张文献卡正文的 `title_original` 仍留在知识主体，被 `adapt_types` 计为
  `field_layer_violation`（本轮 +7，总 48）。全库 22 张老卡同样写法，
  1.3.5 已判定 `title_original` 装两种相反语义、不能批量迁 aliases——
  单独迁这 7 张会与老卡不一致，故保持一致，记为已知判读质量项。
- `merge_target_unknown 4` / `triage_card_subtype_mismatch 5` /
  `triage_type_empty 2`：ch02/ch03 历史欠账，非本轮引入。
- 引文复用 240、扩展字段 53：判读质量项，本轮不重切、不删行。
- 证据判读仍只 58/871 行（7%）。

### 五、这一版的机械状态

`validate` E0/W5 · 单测 **61 绿** · `check_pipeline` **机械通过** ·
类型适配硬错 0 · `evidence_field_mismatch` 0 · 缺镜像 0 / 悬空 0 ·
状态派生一致（unverified 137 / source_backed 2）。`--semantic` 仍未通过。

## 1.3.10（2026-12-07）第 3 章逐小节精读样板

承接 1.3.8 / 1.3.9，逐小节精读 ch03 七节（简介 / 希腊手工艺品及发明 / 希腊文字 /
罗马工艺品及工程建造 / 罗马标识海报及字体 / 欧洲铁器时代及大迁徙 / 拜占庭 / 文献综述）。
判断写成 `04-processing/reports/ch03-close-reading.md`，脚本只排版落盘。

### 一、这一版做了什么

ch03 此前只有 7 张卡、52 条 hold（理由多为空）。精读的价值在两处：

1. **补概念骨架（11 张）**：手艺人阶层（banausoi）、发明作为设计活动、
   图像的公共交流功能、希腊设计美学的萌芽、罗马工程与法律体系、罗马视觉标识系统、
   欧洲铁器时代分期、拜占庭帝国、希腊音标字母、罗马字体与造字师、罗马批量生产工艺。
   这些是本章最有价值的设计思想史内容，此前全部未建卡。
2. **补文献边界（4 张）**：Hopper、Burford、Sampson《广告通史》、Wilson 论文。
   Hodges/Stokstad 已在前两章建卡，不重复。

落盘前 69 条 evidence 引文逐字比对原文，修正 5 处行号/措辞错配
（陶艺画家句因 L28 有「原文此处缺失」改取短句且行号 L26→L28、罗马字体句补前缀、
Beale 类拼写等）后才写入。

### 二、9 条抽取误判的判据

52 条 hold 里有 9 条是抽取阶段的误判，本轮逐条写明不建卡判据（保留 hold，不删条目）：
- `字母雕刻`/`门楣上雕刻`/`青铜雕刻`：type=person 系误标，实为技法 → 已由 roman-scripts 覆盖
- `投射工具床`：ballista 的断句错误，非器物名
- `工厂铸造`/`锻造`/`陶器烧制`/`青铜器铸造`/`玻璃上雕刻`：通用工艺或已有卡覆盖

### 三、这一版的账

| 项 | 1.3.9 | 1.3.10 |
|---|---|---|
| 卡片 | 139 | **154**（主库 128 / 隔离 26；本书 148） |
| 第 3 章卡 | 7 | **22** |
| ch03 台账 | 81 | **96** |
| 证据行 | 871 | **962** |
| 关系边 | 70 | **70** |

### 四、机械状态与未动项

`validate` E0/W5 · 单测 **61 绿** · `check_pipeline` 机械通过 ·
类型硬错 0 · 证据 field 锚点 0 · 缺镜像 0 / 悬空 0 · 派生一致（unverified 152 / source_backed 2）。
未动：层违规 52（本轮 +4 为新文献卡 title_original，与已知老卡同类）、
扩展字段 53、引文复用 240、判读 58/962 行（6%）。`--semantic` 仍未通过。

---

## 1.3.11（2026-12-07）第 4、5 章逐小节精读 + 证据判读补账

按四步工作流继续读第 4 章〈中世纪欧洲和伊斯兰世界〉、第 5 章〈亚洲、非洲和美洲〉，
并**同轮把新增证据行的语义判读一起补上**（此前判读覆盖率只有 6%）。

### 一、来源与落盘

- ch04 / ch05 原文登记进 `02-sources/registry.yml` 与主 `_meta.yml`；
  `verify_fullmd.py` 通过：ch04 250 行 / 20841 字、ch05 269 行 / 18918 字，收尾正常、缺字占位 0。
- 新建两个台账批次（`2026-12-07-中世纪欧洲和伊斯兰世界`、`2026-12-07-亚洲非洲和美洲`），
  `render_batch.py` 扩展 `--chapter ch04/ch05`；脚本只排版落盘，裁定全在判断清单。
- 落盘 71 张卡（C197–C228 / C229–C267）：ch04 32、ch05 39。
  9 批引文共 **344 条**（ch04 157 / ch05 187）经 `verify_quotes.py` 逐字比对，**344 匹配 / 0 不匹配**。
- 10 张 `sub_type` 留空的卡按手册进候选池，未硬套受控子类（`work.transport` 补 2 个、
  新建 `procedure.agriculture` / `procedure.lacquer` / `work.assemblage` /
  `polity.nonstandard` / `civilization.mesoamerican`）。

### 二、证据判读（本轮重点）

逐行审完 `04-processing/reports/_ch04-ch05-review-sheet.txt`（822 行 / 71 卡 / 344 证据行），
裁定写入 `03-knowledge/evidence/_review.yml`；裁定数据在 `_ch04_ch05_reviews.py`、
排版脚本 `apply_reviews.py`，**脚本只排版，不判语义**。

- 344 行：**337 `supports/confirmed` + 7 `partial/pending`**；37 行带证面边界提示
  （引文复用、转述、译名、残句、归纳、缺口）。
- 7 条 partial 是真实错配，不是数量不足：引文只截一句 / 对象对事实不对 /
  `thule-culture` 的 period 实为多塞特文化时段。逐条理由见
  `04-processing/reports/ch04-ch05-evidence-gaps.md`。
- 派生结果：`status.py --fix` 回写 **64 张**，`source_backed` 2 → **66**；
  ch04 26/6、ch05 38/1，7 张 unverified 正是 7 条 partial 所在卡——「整卡取最低」在拦。
- 独立复核：同卡内引文重复 **0**、与历史证据表同引文 **0**、跨卡复用 **3**
  （皮雷纳 / 卢卡斯 / 鲁宾，均证面不同且已在 note 注明）。

### 三、边界审查与发现（第四步）

- **字段适配**：本轮新卡用到 42 个字段键，其中 **23 个旧卡从未用过**，
  按手册 8.5 分档（≥5 次 10 个应登记 / 2–4 次 9 个观察 / 1 次 4 个进池）。
  根因是这两章大量出现 `publication / person / procedure / polity / civilization`，
  落盘时按内容拟了描述性键，与 `type-rules.yml` 受控组不同名。
  **本轮只报不改**：证据表 field 列、402 条判读 note、卡片正文三处锚点绑在一起，
  且 `title` / `title_original` 非严格同义（1.3.10 已裁定不可批量迁 aliases）。
  对照与待裁定项见 `04-processing/reports/ch04-ch05-field-adaptation.md`、
  `pools/candidate-fields/fields.pending.md`。
- **证据缺口**：`status.py` 机械检出 + 逐卡自查，本轮新卡 **9 处整字段无证据行**、
  字段内论断未覆盖合计 **48 条**。不伪造证据行、不改字段，只登记。
- **适配报告无本轮新卡硬错**：`evidence_field_mismatch 0`；41 张 `role=needs_review`
  全为历史卡，本轮新卡 0 张——`--semantic` 仍红与本轮无关。

### 四、这一版的账

| 项 | 1.3.10 | 1.3.11 |
|---|---|---|
| 卡片 | 154（主库 128 / 隔离 26） | **225**（主库 199 / 隔离 26；本书 219 / 其他 6） |
| 本章卡 | ch03 22 | **ch04 32 / ch05 39** |
| 证据行 | 962 | **1276** |
| 判读 | 58 行（6%；confirmed 51） | **402 行（32%；confirmed 388）** |
| 派生状态 | unverified 152 / source_backed 2 | **unverified 159 / source_backed 66** |
| 关系边 | 70 | **70**（supported 3 / pending 67） |
| 字段适配 | 扩展字段 53 | 扩展字段 **110**（本轮新卡 +57，已出对照报告） |

### 五、机械状态与未动项

`unittest` 61 绿 · `validate` E0/W5 · `check_pipeline` 机械通过 ·
`status.py --check` 派生一致（0 张待回写）· 缺镜像 0 / 悬空 0 ·
`adapt_types.py --check` 退出 0、证据 field 锚点 0 错配 · 9 批引文 344/344 匹配。

未动 / 仍红：层违规 52、引文复用 240、历史欠账 11 条、正文字段无证据 179 处（其中本轮新卡 9 处已登记）、
历史章节 **874 行证据未判读**、一手文献仍 0、`--semantic` 未通过（准入未裁定 41 + 支持未核准）。
`check_pipeline --semantic` 的红属于既有欠账，本轮不代判、不删陈述变绿。

---

## 1.3.12 第 6 章精读：零新增扩展字段键 + 判读排版器参数化

按用户重申的四步工作流（类型/字段适配 → 具体知识元 → 工作流调整 → 边界审查与发现）
读第 6 章〈欧洲文艺复兴与奥斯曼帝国〉，并把新增证据行的语义判读一起补上。

### 一、来源与精读落盘（第一、二步）

- 原文 `09_第06章_欧洲文艺复兴与奥斯曼帝国.md` 原样复制到
  `02-sources/margolin-world-design-history/ch06/original.md`，**未经 `optimize_md.py`**，
  按「照录」保留原始 OCR；登记 `registry.yml` 与 `_meta.yml`。`verify_fullmd.py`：
  760 行 / 60841 字，收尾正常，缺字占位 0 处。
- **ch06 专属边界**：约 250 行是图版页的拉丁文/法文/英文书影 OCR
  （L212-294、L318-358、L364-411、L429-509、L519-552、L567-571、L698-704），
  不是本章正文，**一律排除取证**；跨图注断句不拼接复原；OCR 残句照录但不视为已证成字段。
  字数偏大即由此而来。
- 落盘 **52 张卡（C268–C319）** / **241 条证据行**，7 批数据文件 `_ch06_w1.py`–`_ch06_w7.py`。
  `verify_quotes.py` 逐批逐字比对：**36+28+35+33+37+42+30 = 241 匹配 / 0 不匹配**。
- 门槛收紧：本轮新卡**只用 `type-rules.yml` 受控字段组 + `generic_fields`**，
  每字段至少一条逐字证据行，实现「零新增扩展字段键」。
  `sillon-frailero-chair`、`fust-schoeffer-partnership` 因证据不足降为 hold，只留痕不造空壳卡；
  文献综述只建 6 张 `role=reference` 文献卡，全库一手文献仍为 0。

### 二、工作流调整（第三步）

- `render_batch.py` 加 ch06 配置；`verify_quotes.py` 的 `CHAPTER` 映射加 `_ch06`。
- 新增关系 3 条并补镜像：`derived_from/source_of`（carrack ↔ caravel）、
  `published_by/publisher_of`（《纽伦堡纪事》↔ 克伯格公司）、
  `publisher_of/published_by`（阿尔丁出版社 ↔《寻爱绮梦》）。
  船只关系起初误用 `predecessor_of/successor_of`，因谓词表 domain/range 不含 `work`
  触发 E031，改 `derived_from/source_of` 属**选词纠正**，不是为过门禁硬换。
- **`apply_reviews.py` 参数化**：新增 `BATCHES` 配置与 `--batch` 开关，
  默认 `ch04-ch05` 保持原有行为；`--batch ch06` 加载 `_ch06_reviews.py`。
  裁定数据（SPECIAL / HINTS / GAPS，可选 SPECIAL_KIND / REPORT）与排版逻辑分离，
  脚本仍只排版、不判语义。回归验证：`ch04-ch05 --report-only` 重生成的
  `ch04-ch05-evidence-gaps.md` 与原报告**逐字一致**，判读条目 402 条未动。

### 三、证据判读（本轮重点）

逐行审完 `04-processing/reports/ch06-review-sheet.txt`（638 行 / 52 卡 / 241 证据行），
裁定写入 `03-knowledge/evidence/_review.yml`（402 → **643 条**）。

- 241 行：**236 `supports/confirmed` + 5 `partial/pending`**；**45 行**带证面边界提示
  （引文复用、转述、异拼异译、承前残句、宽义用法、图版断句）。
- 5 条 partial 是真实错配，不是数量不足：
  `verrocchio-candlestick-002`（creator 只证「工坊最全能」，未明言制作者）、
  `jenson-roman-type-001`（term_original 是图版断句残句、缺主语、不含字模名）、
  `tory-champ-fleury-003`（publication_year 无出版年，1530 是任命年份）、
  `aldine-press-004`（承前转折残句，collections 无具体书目）、
  `yardeni-hebrew-script-001`（书目断行残句，题名止于冒号）。
  逐条理由见 `04-processing/reports/ch06-evidence-gaps.md`。
- 沿用 1.3.11 已确立判据：**字段值逐字成立 → confirmed；字段归类偏宽 → HINT 标注；
  只有「字段里另有论断未被任何行覆盖」或「对象/事实错配」才判 partial**。
  本轮不因字段名宽义批量降格。
- `status.py --fix` 回写 **47 张**，52 = 47 `source_backed` + 5 `unverified`，
  5 张 unverified 正是 5 条 partial 所在卡——「整卡取最低」在拦。`--check` 复跑 0 张待回写。

### 四、边界审查与发现（第四步）

- `adapt_types.py --check`：`evidence_field_mismatch 0`，`field_extended 110`、
  `field_layer_violation 74`、`evidence_quote_duplicate 240` **全为历史欠账**。
  独立核算：52 张新卡在 `_type-field-audit.md` 中出现 **0 次**，
  零新增扩展键、零整字段无证据行、零新卡 needs_review。
- 旧基线「层违规 52」据实测更正为 **74**（见 `08-quality.md` 第五节）。
- 4 个 core 字段首次启用（`building_type / built_when / material / scale`，均为 `building` 类
  受控字段），**不是**扩展键。
- 候选池：`work.transport` 更正为「13 张已落盘卡 + 1 个仅登记未落卡的候选对象」，已过 ≥5 门槛
  仍待裁定；新建 `work.lighting` / `procedure.shipbuilding` / `person.official` 三池，未达标留空。
- 发现两处文档瑕疵，只登记不改卡：`jenson-roman-type` 的 limits 声称「已在字段值补出
  『简森为尤西比乌斯』的所指」但字段实际仍是残句；`cassone-chest` 的 limits 含一句
  与 4 个字段均无关的「经典样式…」残留文字。
- 门禁口径更正：`--semantic` 当前只由「准入未裁定 41 张」返回 1；
  `status.py --strict` 的 `pending_flag` 取自 `_review.yml` 顶层显式 `pending:` 键而非未判读行数，
  **874 行未判读由 `semantic_review.py` 单独报告**，两者不可混说。

### 五、这一版的账

| 项 | 1.3.11 | 1.3.12 |
|---|---|---|
| 卡片 | 225（主库 199 / 隔离 26） | **277**（主库 251 / 隔离 26；本书 271 / 其他 6） |
| 本章卡 | ch04 32 / ch05 39 | **ch06 52**（C268–C319） |
| 证据行 | 1276 | **1517**（+241） |
| 判读 | 402 行（32%；confirmed 388） | **643 行（42%；confirmed 624）** |
| 派生状态 | unverified 159 / source_backed 66 | **unverified 164 / source_backed 113** |
| 关系边 | 70（supported 3 / pending 67） | **73**（supported 3 / pending 70；缺镜像 0 / 悬空 0） |
| 字段适配 | 扩展字段 110（本轮 +57） | 扩展字段 **110（本轮零新增）**；层违规口径 52 → **74** |
| 引文核对 | 344/344 | **ch06 241/241**，全库六章 verify_fullmd 全绿 |

### 六、机械状态与未动项

`unittest` 7 文件 / 61 用例绿 · `validate` E0/W5 · `check_pipeline` 机械通过 ·
`status.py --check` 派生一致（0 张待回写）· 缺镜像 0 / 悬空 0 ·
`adapt_types.py --check` 证据 field 锚点 0 错配 · `index/graph/structure_build` 已重建 ·
`verify_quotes` 七批 241/241 · `verify_fullmd` ch01–ch06 全绿。

仍红 / 未动：层违规 74、引文复用 240、历史欠账 11 条、正文字段无证据 179 处（全为历史卡）、
历史章节 **874 行证据未判读**、一手文献仍 0、`--semantic` 未通过（准入未裁定 41，全为历史卡）。
`check_pipeline --semantic` 的红属既有欠账，本轮不代判、不删陈述变绿。

**待用户裁定（三项，本轮一律未动）**：
1. `work.transport` 是否转正为受控子类，并是否回溯 13 张已落盘卡；
2. 1.3.11 发现的 10 个 ≥5 次扩展字段是否并入 `type-rules.yml`；
3. `publication / person / procedure` 三类同义键是否做一次性归并
   （归并需同步改证据表 field 列与 643 条判读 note）。
另：是否继续读第 7 章，须用户确认；任务一报告按指示继续暂缓。


