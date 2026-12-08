# 受控子类（sub_type）

手册 4.3：每类有受控子类，**未列出的值一律非法**；子类决定字段模板。

本文件是子类的**人读表**。机器事实源是 `type-rules.yml` 的 `sub_types`，
两者必须一致，`validate.py` 会比对（E018）。

## 规则

1. 子类不是自由文本。写不出受控值 → 留空，不要造。
2. 新增子类不是改一行表：先进 `04-processing/pools/candidate-fields/`，
   攒够 ≥5 个对象再转正（手册 8.5）。
3. 子类决定字段模板：`02-content-fields.md` 里每类的字段组按子类取。
4. 一条对象只有一个子类。两个都像 → 选**更具体**的那个；都同样具体 → 留空。

## 15 类受控子类

| 类型 | 子类（id） | 判据 |
|---|---|---|
| person | inventor 发明家／engineer 工程师／architect 建筑师／artist 艺术家／ruler 统治者／scholar 学者／craftsman 匠人／merchant 商人／reformer 改革者 | 来源给的职业称谓，不是现代职业分类 |
| family | dynasty 王朝家族／clan 氏族／house 家族商号 | 成员资格由血缘／婚姻／收养 |
| institution | workshop 工坊／guild 行会／monastery 修道院／school 学校／academy 学院／museum 博物馆／library 图书馆／publisher 出版机构／firm 商号／foundation 基金会 | 章程／职务／加入程序 |
| polity | empire 帝国／kingdom 王国／dynasty_state 王朝国家／city_state 城邦／republic 共和国／chiefdom 酋邦 | 可立法／征税／司法／外交 |
| civilization | river_valley 河流域文明／classical 古典文明／medieval 中世纪文明 | 已进入国家阶段的最大单位 |
| culture | archaeological 考古学文化／artistic 艺术风格／technological 技术传统／religious 宗教文化 | 弥散共享、无固定组织边界 |
| place | site 遗址／settlement 聚落／city 城市／region 地区／waterway 水道／route 路线 | 可说「在……之内」 |
| building | temple 神庙／palace 宫殿／tomb 陵墓／fortification 城防／bath 浴场／church 教堂／mosque 清真寺／house 住宅／workshop_building 工场建筑／infrastructure 基础设施 | 被建造、不可移动、可进入 |
| work | vessel 容器／furniture 家具／sculpture 雕塑／armor 甲胄／weapon 武器／tool 工具／machine 机械／coin 钱币／seal 印章／textile 织物／manuscript_object 写本实物／model 模型 | 被制作、可移动、可观看／触摸 |
| publication | monograph 专著／edited_volume 文集／periodical 期刊／manuscript 抄本／atlas 图集／translation 译本 | 经刊行、具书目身份 |
| archive | contract 契约／ledger 账簿／letter 信件／inscription 铭文／charter 特许状／register 登记册 | 未刊、文献形态 |
| term | writing_system 文字系统／script 字体／classification 分类体系／style_term 风格术语／technique_term 工艺术语／measure 计量单位 | 可下定义，指向一个具体词 |
| concept | periodization 分期观念／style_concept 风格观念／theory 理论／ideology 意识形态／doctrine 教义 | 需一个以上术语才能说清 |
| event | war 战争／conquest 征服／migration 迁徙／reform 改革／disaster 灾害／founding 建立／council 会议 | 一次性、有起止与参与者 |
| procedure | metalworking 金属工艺／glassmaking 玻璃工艺／ceramic 陶瓷工艺／woodworking 木工／textile_production 纺织／writing_material 书写材料／printing 印刷／construction 建造 | 可重复、有角色与步骤 |

## 已废除的子类（迁移记录）

| 废除值 | 原属 | 去向 | 原因 |
|---|---|---|---|
| `culture.urban_civilization` | culture | → `civilization` 类 | 文明不是文化的子类（01-boundary §二.1） |
| `work.architecture` | work | → `building` 类 | 建筑不是作品（01-boundary §二.2） |
| `term.concept` | term | → `concept` 类 | 观念不是术语（01-boundary §二.4） |
| `term.style` | term | → `term.style_term` 或 `concept.style_concept` | 风格术语与风格观念要分开 |
| `procedure.glassblowing` 等 6 个 | procedure | → 见上表 procedure 行 | 命名统一为 `<材料>making` |

| `term.classification_system` | term | → `term.classification` | 同义，去掉冗余后缀 |
| `culture.archaeological_culture` | culture | → `culture.archaeological` | 同义，子类 id 已在 `culture` 下 |
| `culture.lithic_industry` | culture | → `culture.archaeological` | 石器工业是有命名遗址的考古学文化 |
| `term.object_class` | term | → **留空** | 受控表无器物类别；进 `pools/candidate-fields/term.object_class.md` |
| `work.diagram` | work | → **留空** | 受控表无图版；进 `pools/candidate-fields/work.diagram.md` |
| `procedure.lithic` | procedure | → **留空** | 受控表 8 个子类均为材料工艺；进 `pools/candidate-fields/procedure.lithic.md` |
| `procedure.metal_casting` / `glassblowing` / `ceramic_forming` | procedure | → `metalworking` / `glassmaking` / `ceramic` | 统一为 `<材料>making` |

## 存量卡片的子类核对

`validate.py` 的 E018 现在比两件事：**卡片 vs `type-rules.yml`**，以及
**本文件的表 vs `type-rules.yml`**。后者是 1.3.1 补的——在此之前，本文件
"两者必须一致，E018 会比对"这句话是没有执行体的。

1.3.1 归一结果（详见 `01-evolution.md` §1.3.1 与
`04-processing/reports/2026-12-07-史前时代/chapter-run-verification.md`）：

- 15 类共 **101 个受控值**，两文件逐类一致；
- 11 张卡归一，其中 **5 张留空**（勒瓦卢瓦技术、复合工具、折叠家具、统计图集、
  军队死亡原因图）——受控表里确实没有对应值，按规则 1 留空并进池，不造新值；
- `test_subtypes.py` 把"两表一致 + 卡不越界 + 留空必须进池"三条固化成测试。

`type-rules.yml` 的 `sub_types` 里每条带 `pattern`，那是给 `adapt.py` 出**子类提案**
用的，不是判据。提案与裁定仍是两件事（`triage.yml` 的 `status` 才是裁定）。
