# 第 11 章类型与字段适配（1.3.18）

- 对象：208 张知识元（新建 207，其中 2 张同名复原；合并旧卡 1）
- 规则源：`01-rules/type-rules.yml`（generic_fields + types[].fields）
- 结果：**字段越界 0**；子类型越界 0（台账 C1354 `term.periodization` 已改 `classification`）；`validate.py` 错误 0 · 警告 5（W006 历史遗留书目级卡，与本章无关）

## 一、类型分布

| 类型 | 卡数 | 主要承担的内容 |
|---|---|---|
| concept | 57 | 工业落差、追赶策略、艺术—工业关系主张、风格判断、意识形态 |
| person | 51 | 工程师、建筑师、印刷商/字体师、商人、改革者、统治者 |
| institution | 38 | 企业（24）、基金会/协会（6）、博物馆（4）、学校（3）、出版社（1） |
| work | 16 | 机器（5）、家具（2）、兵器/船/玻璃器皿、海报与插图本（无子类） |
| event | 16 | 博览会/建馆/市政首例（11）、改革立法（2）、战争（2）、破产（1） |
| publication | 14 | 期刊（13）、专著（1） |
| term | 9 | 风格术语（5）、分类（1）、技术术语（1）、无子类（2） |
| building | 3 | 钢构展馆与电站（infrastructure） |
| procedure | 2 | 曲木工艺（woodworking）、海报字体后加（无子类） |
| place | 1 | 勒克鲁索（settlement） |
| polity | 1 | 奥匈帝国（empire） |

子类型明细：person 中 engineer 11 / artist 9 / architect 8 / craftsman 8 / scholar 8 / merchant 2 / reformer 2 / ruler 2 / inventor 1；institution 中 firm 24 / foundation 6 / museum 4 / school 3 / publisher 1。

## 二、字段使用（前 24）

`thesis` 57 · `context` 55 · `contribution_scope` 44 · `occupation` 41 · `birth_death` 38 · `official_name` 38 · `influence` 37 · `institution_type` 35 · `critique` 33 · `evolution` 33 · `active_period` 32 · `title_original` 29 · `representative_works` 25 · `date` 16 · `result` 16 · `publication_year` 12 · `visual_features` 12 · `what_it_encodes` 12 · `contents` 11 · `collections` 11 · `creator` 10 · `term_original` 9 · `definition` 9 · `bibliographic_boundary` 9（共 58 种字段，全部落在受控组内）

`thesis` 与 `context` 占前两位，是本章类型结构的直接反映：concept 57 张，每张至少一条 thesis；六国的「落差」叙事则由 context 承载。

## 三、本章的六处适配难点

### 1. 博览会：event.founding 还是 institution？

`paris-exposition-1855/1867/1878`、`vienna-weltausstellung-1873`、`deutsche-kunst-und-kunstindustrie-ausstellung-1876`、`nordic-exhibition-1888`、`hungarian-electrical-exhibition-1894`、`brera-palace-exhibition`、`olympia-national-exhibition`、`greek-pavilion-1851` 一律记 **event.founding**：原文给的是「某年办了一届展」，有日期、有组织者、有场地，没有章程与常设机构。（第 11 张同类卡 `berlin-electric-street-lighting` 记的是「某年首次装设」这一市政首例，取同一子类的「首次发生」义，limits 已注明。）反面判据是 `deutsche-kunstgewerbeverein`、`hungarian-applied-arts-society`、`milan-society-for-arts-and-crafts`——这些是**持续存在**的协会，故记 institution.foundation。会展有届次、协会无届次，是本章最常用的分界。

### 2. 「应用艺术博物馆网络」：institution 还是 concept？

`applied-art-museum-network` 记 **concept.theory**，而不是 institution。理由：L109 讲的是「一批城市先后设立应用艺术博物馆」这一**模式**，本章未给统一的章程、母体或成员名录；具体的馆（`osterreichisches-museum-fuer-kunst-und-industrie`、`budapest-museum-of-applied-art`、`royal-industrial-museum-turin`、`naples-industrial-museum`）各自单独立 institution.museum。同一段文字因此拆成「一个模式 + 若干实体」，不重复取证同一句。

### 3. 托内特：一人、一工艺、一企业、一产品、三主张

| 对象 | 判给 | 依据 |
|---|---|---|
| 米夏埃尔·托内特 | person.craftsman | 有生卒、有作坊、有专利人身份 |
| 曲木工艺 | procedure.woodworking | 有输入（木材）、工序（蒸煮—弯曲—定型）、输出（成件） |
| Gebrüder Thonet | institution.firm | 「兄弟公司」有出口网络、有专利到期后的应对 |
| 14 号椅 | work.furniture | 单件产品，有构件数与装配方式 |
| 批量生产 / 出口策略 / 专利到期 | concept.theory | 各为一条可陈述判断，非实体 |

本章只有 2 张 procedure 卡，另一张是 `poster-lettering-added-later`（海报文字后加，L76/L86：艺术家留出空间由他人补字）。之所以敢立 procedure，是因为 L145 给了「蒸煮—弯曲—定型」的工序次序；凡只给「用某法做」而不给步骤的，一律不立 procedure。三张 concept（L151/L160 的批量生产组织、L147/L149 的出口策略、L164 的专利期满与同业竞争）则由同一条企业史拆出，各有一条独立可陈述的判断。

### 4. 期刊：publication.periodical 与「期刊群」概念卡

`l-illustration`、`magasin-pittoresque`、`tour-du-monde`、`muveszi-ipar`、`magyar-iparmuveszet`、`l-illustrazione-italiana`、`la-tribuna-illustrata`、`la-domenica-del-corriere`、`ephemeris`、`hermes-the-scholar`、`salpinx-hellenike`、`hellenikos-tachydromos`、`auge` 记 publication.periodical；「意大利画报周刊」`italian-illustrated-weeklies`、「应用艺术期刊」`kunstgewerbe-journals`、「插图画家群」`italian-magazine-illustrators` 记 concept.theory。刊是物，潮流是判断，两者不混。

### 5. 海报：work 但**不填 sub_type**

`moulin-rouge-poster-1891`、`steinlen-milk-poster`、`fix-beer`、`auge` 的海报均记 **work**，`sub_type` 留空——`type-rules.yml` 的 work 子类里没有 poster，本章按既有先例不造子类、不硬塞进 manuscript_object。海报作为「艺术形式」的主张另立 `poster-as-art-form`（concept.theory），由谢雷（Chéret）作品得名的「可人儿」（chérettes）立 `cherettes`（term.style_term）。

### 6. 人物身份：发明家 / 工程师 / 工匠

`malling-hansen` 记 **person.inventor**（书写球），`kálmán-kándó`、`emil-skoda`、`edmund-rumpler`、`lars-magnus-ericsson`、`karoly-zipernowsky`、`ignazio-porro`、`angelo-salmoiraghi` 记 **person.engineer**，`michael-thonet`、`agathangelos`、`eugenio-cassina`、`josef-lobmeyr`、`ludwig-lobmeyr` 记 **person.craftsman**。判据：有专利与图纸且有工程计算 → engineer；以手工技艺与作坊产出为主 → craftsman；以「发明某装置」为原文唯一陈述 → inventor。`malling-hansen` 卡原拟写 `occupation: 牧师`，因该字段与 `birth_death` 引文同行重叠，**删去 occupation 行**，身份写入描述。

## 四、易误用处的处理

| 易误用 | 本章是否犯 | 处理 |
|---|---|---|
| 用 `visual_features` 写建筑跨度与结构 | 未犯 | `galerie-des-machines-1878`、`eiffel-tower` 用 `structure`/`scale`/`material` |
| 用 `critique` 写人物贡献 | 未犯 | 人物贡献一律 `contribution_scope`；`critique` 只用于原文的评价性句子（33 条） |
| 用 `influence` 写「被谁影响」 | 未犯 | 正向 `influence` 37 条、反向写关系行 `influenced_by`，字段与边分开 |
| 把 `collections` 用于非馆藏 | 已犯并保留 | `aldine-press` 的 `collections` 承接出版范围，limits 已注明属受控字段宽义用法 |
| 给 `term` 填 `periodization` | 已犯并改 | `grunderzeit` 改 `classification`（见下节） |
| 给 procedure 填未列子类 | 未犯 | `poster-lettering-added-later` 的 sub_type 留空 |

## 五、已改与待裁定

- **已改**：`grunderzeit` 的 `term.periodization` → `term.classification`（台账 C1354 与卡同步；`_ch11_re_w3.py` 数据文件同步），`validate.py` 的 E018/E034 消除。
- **已改**：`kálmán-kándó` → `kalman-kando`（E023 非 ASCII evidence_id）。单位文件、证据表、`_review.yml`、triage、数据文件 `_ch11_re_w6.py` 与 `_ch11_re_reviews.py` 全部同步。
- **待用户裁定**：`sustala-and-company` 与 `nesseldorfer-wagenbau` 是否并为一张（现分列 + `same_as` 边）。
- **待用户裁定**：`crystal-palace-as-model`、`south-kensington-museum-exemplar` 两张概念卡与既有机构卡 `south-kensington-museum` 的分工是否维持（现为「馆本体」与「作范例」两层）。
