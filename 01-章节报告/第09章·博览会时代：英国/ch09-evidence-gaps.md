# 第 9 章证据判读：裁定与边界发现

> 2026-12-07 · 1.3.15 · 逐小节精读第 9 章后的行级语义判读。
> 判读对象：`ch09-review-sheet.txt`（逐小节精读字段—引文对照表）。
> 引文真实性由 `verify_quotes.py` 在落盘时逐字比对原文（ch09 各批引文逐字比对原文）；
> 本轮判的是**语义对位**：引文是否真的支撑该字段那句陈述。

## 一、裁定分布

- 共 302 行；`supports / confirmed` **287** 行，`partial / pending` **15** 行。
- 有证面边界提示（引文复用、转述、译名、残句、归纳、缺口）的行：**33** 行。
- 落盘文件：`03-knowledge/evidence/_review.yml`（原有 1518 条保留不动）。
- **不做的三件事**：不伪造证据行、不改卡片字段、不把 partial 抬成 confirmed 去凑绿。

## 二、15 条 partial / pending（真实错配，不是数量不足）

| 证据 ID | 问题类型 | 说明 |
|---|---|---|
| `evd-frederick-walker-002` | 断行残句缺字（跨书影） | 跨书影断句残句。L228 末「…传统学院派画家弗雷」与 L239「德里克·沃克…」被书影切断，按边界不拼接复原。本行只取 L228 行内「传统学院派画家弗雷」，姓名不完整，occupation 字段所要求的「画家身份归于沃克」在本行未完整证成。L239 行内「克·沃克（Frederick Walke… |
| `evd-woman-in-white-poster-002` | 断行残句缺主语（跨书影） | 跨书影断句残句，缺姓氏首字。L239 行首为「克·沃克（Frederick Walker, 1840—1875年）是一个例外」，「弗雷德里」三字在 L228 行末被书影切开。按边界不拼接，本行只取 L239 行内片段；creator 字段要求的设计者全名在本行不完整。判 partial、留 pend… |
| `evd-strawberry-hill-002` | 断行残句缺主语 | 断行残句。L51 行内「式风格不仅仅是一种简单的图形样式」承 L45 行末「对于普金来说，哥特」而来，跨书影断句不拼接复原。本片段缺主语，structure 所要求的「草莓山庄的哥特仿制特征」只由同一行另一条「就充斥着对哥特样式的仿制」证成，本行不重复举证。判 partial、留 pending。… |
| `evd-society-of-arts-exhibition-003` | 指代依赖上下文 | 对象错配风险。L71「随后艺术协会主席采纳了这一建议」证的是协会主席的决策，publishing_roles 在此宽义记展览组织角色。该行未出现「艺术协会」全称，只有「随后艺术协会主席」，指代依赖上下文；本卡官方名由 L35 另证，本行只作组织角色的部分证据，判 partial、留 pending。… |
| `evd-armstrong-gun-001` | 图注行取证 | 图注行取证。L156「阿姆斯特朗火炮，1862 年」是图 9.06 的图注，按 ch06—ch08 边界图注照录但排除取证；作品正式题名由 L161 正文「后膛装填野战加农炮」承载。本行 title_original 仅记图注所见题名，不据此确定作品年代（year 字段取 L161 的 1859）。… |
| `evd-college-of-applied-art-003` | 否定性证面（计划未实施） | 否定性证面。L83「然而新建学校的计划尚未实施」明言计划未落地，active_period 字段记的是计划状态而非实际存续期。本卡不据此记为已成立机构，判 partial、留 pending，缺口登记进 GAPS。… |
| `evd-illustrated-london-news-004` | 字段对象不足（未给编辑） | 字段对象不足。L175 记的是木刻雕版组装线这一生产机制，未给出《伦敦新闻画报》的主编或编辑姓名；editor 字段在本行只证到「图片需求推动生产流程」，不足以证成具体编辑人选。判 partial、留 pending。… |
| `evd-garrard-003` | 宽义归类（产出非馆藏） | 字段归类偏宽。L75「为俄国沙皇制作的敞口水壶…」记的是一件产品，collections 字段宽义记厂商产出，非馆藏记录；本行不证「加拉德公司收藏了什么」。判 partial、留 pending，避免把产出误当馆藏。… |
| `evd-hukin-heath-004` | 宽义归类（产出非馆藏） | 字段归类偏宽。L123「设计了敞口葡萄酒壶，酒壶将…完美结合为一体」记的是德雷瑟为该公司的设计成果，collections 在此宽义记产品类型，非公司自有藏品清单。判 partial、留 pending。… |
| `evd-james-dixon-sons-004` | 宽义归类（产出非馆藏） | 字段归类偏宽。L123「1880年，他们生产出一套电镀茶具」记产出，collections 宽义记产品，非馆藏。判 partial、留 pending。… |
| `evd-wg-armstrong-004` | 宽义归类（产出非馆藏） | 字段归类偏宽。L161「成功生产出一门后膛装填野战加农炮」记产品，collections 宽义记产出，非馆藏。判 partial、留 pending。… |
| `evd-wg-armstrong-005` | 宽义归类（供货非出版） | 字段归类偏宽。L161「为美国内战时期的南北双方都提供了军火」记供货行为，publishing_roles 在此宽义记商业角色，非出版活动。判 partial、留 pending。… |
| `evd-thames-ironworks-shipbuilding-005` | 宽义归类（订单非出版） | 字段归类偏宽。L154「为日本海军建造了多艘战船」记订单与建造，publishing_roles 宽义记商业角色，非出版。判 partial、留 pending。… |
| `evd-summerly-art-manufactures-004` | 宽义归类（产出非馆藏） | 字段归类偏宽。L39「生产出了花瓶、陶土罐…等用具」记产品线，collections 宽义记产出，非馆藏。判 partial、留 pending。… |
| `evd-summerly-art-manufactures-005` | 宽义归类（参展非出版） | 字段归类偏宽。L41「一直在艺术协会的展览上展出作品」记参展，publishing_roles 宽义记公开展示角色，非出版活动。判 partial、留 pending。… |

这 15 张卡因「整卡取最低」仍判 `unverified`，是正确的拦截，不是脚本故障。

## 三、字段—证据缺口（只报不改）


### 3A 整字段无证据行（0 处，机械检出 + 逐卡自查）



| 章节 | 卡片 | 无证据行的字段 |
|---|---|---|

### 3B 全集：字段内未覆盖的论断（69 条）

本章 302 条证据行逐字比对原文全部匹配。语义判读以字段—引文对位为准：
显式宽义归类（产出记 collections、参展记 publishing_roles、评价性措辞）
保留 confirmed 并在 note 里写明证面边界；跨书影断句、图注取证与否定性证面
不抬为 confirmed，判 partial / pending 并登记缺口。

| 卡片 | 字段 | 缺证据行覆盖的论断 | 原文位置 |
|---|---|---|---|
| `great-exhibition-1851` | `cause` | 英国出口动机写在 result/source_basis，未单列 cause 行 | S1 L7/L11 |
| `crystal-palace` | `scale` | 本章未给尺寸与建筑面积 | S1 L7/L71 |
| `joseph-paxton` | `birthplace` | 本章未给出生地 | S1 L11/L71 |
| `henry-cole` | `birthplace` | 本章未给出生地 | S1 L27 |
| `prince-albert` | `birth_death` | 本章未给生卒年与出生地 | S1 L11 |
| `select-committee-arts-manufactures` | `active_period` | 只给 1835 成立，未给解散年 | S1 L15 |
| `british-design-schools` | `collections` | 未给各校课程清单，只给绘画与几何装饰图案 | S1 L19/L87 |
| `grammar-of-ornament-term` | `broader_terms` | 与琼斯《装饰法则》未建上位关系，见边界审查 | S1 L19 |
| `william-dyce` | `birthplace` | 本章未给出生地 | S1 L19 |
| `fanny-mclan` | `birthplace` | 本章未给出生地 | S1 L21 |
| `christmas-card-horsley` | `year` | 本章未给贺卡制作年代 | S1 L29 |
| `john-callcott-horsley` | `birthplace` | 本章未给出生地 | S1 L29 |
| `society-of-arts` | `active_period` | 本章未给成立年代 | S1 L35/L41 |
| `cole-tea-service` | `collection` | 本章未给博物馆馆藏 | S1 L35 |
| `minton` | `location` | 本章未给厂址 | S1 L35 |
| `summerly-art-manufactures` | `location` | 本章未给公司地址 | S1 L37 |
| `richard-redgrave` | `birthplace` | 本章未给出生地 | S1 L37 |
| `a-w-n-pugin` | `birthplace` | 本章未给出生地 | S1 L45 |
| `gothic-revival-pugin` | `evolution` | 只记普金主张，未记该概念的后续演变 | S1 L45/L53 |
| `contrasts-pugin` | `publisher` | 本章未给出版社 | S1 L53 |
| `true-principles-pointed-architecture` | `publisher` | 本章未给出版社 | S1 L53 |
| `horace-walpole` | `birth_death` | 本章未给生卒年 | S1 L51 |
| `strawberry-hill` | `built_when` | 本章未给建造年代与设计者 | S1 L51 |
| `houses-of-parliament` | `plan` | 本章未给平面图与整体形制 | S1 L57 |
| `journal-of-design-manufactures` | `publisher` | 本章未给出版社 | S1 L61 |
| `hyde-park` | `coordinates` | 本章未给坐标 | S1 L71 |
| `gas-chandelier-cornelius` | `year` | 本章未给年代与材质 | S1 L75 |
| `daydreamer-chair` | `year` | 本章未给设计年代 | S1 L75 |
| `garrard` | `active_period` | 本章未给成立年代 | S1 L75 |
| `south-kensington-museum` | `location` | 南肯辛顿地块地址本章未细化 | S1 L83 |
| `college-of-applied-art` | `active_period` | 计划未实施，已判 partial | S1 L83 |
| `gottfried-semper` | `birthplace` | 本章未给出生地 | S1 L91 |
| `wissenschaft-industrie-kunst` | `publisher` | 本章未给出版社 | S1 L91 |
| `zurich-polytechnic` | `built_when` | 本章未给成立年代 | S1 L95 |
| `owen-jones` | `birthplace` | 本章未给出生地 | S1 L99 |
| `grammar-of-ornament-book` | `publisher` | 本章未给出版社 | S1 L101 |
| `alhambra-plans-book` | `publisher` | 本章未给合著者姓名与出版社 | S1 L99 |
| `jones-37-principles` | `scope_note` | 37 项原则未逐条列出，只记总纲 | S1 L103 |
| `christopher-dresser` | `birthplace` | 本章未给出生地 | S1 L111 |
| `art-botanist` | `broader_terms` | 未与 plant-drawing 术语建上位关系 | S1 L113 |
| `art-of-decoration` | `publisher` | 本章未给出版社 | S1 L117 |
| `hukin-heath` | `active_period` | 本章未给成立年代 | S1 L123 |
| `james-dixon-sons` | `active_period` | 本章未给成立年代 | S1 L123 |
| `modern-ornamentation` | `publisher` | 本章未给出版社 | S1 L125 |
| `john-kemp-starley` | `birthplace` | 本章未给出生地 | S1 L131 |
| `rover-safety-bicycle` | `collection` | 本章未给馆藏 | S1 L131 |
| `penny-farthing` | `creator` | 本章未把发明权归于一人 | S1 L131 |
| `pneumatic-tyre` | `medium` | 本章未给轮胎结构与材料 | S1 L131 |
| `thames-ironworks-shipbuilding` | `location` | 本章未给船厂地址 | S1 L152 |
| `hms-warrior` | `collection` | 本章未给馆藏与尺寸 | S1 L154 |
| `hms-minotaur` | `creator` | 本章未给建造厂名 | S1 L154 |
| `sans-pareil` | `collection` | 本章未给馆藏 | S1 L154 |
| `shikishima` | `collection` | 本章未给馆藏 | S1 L154 |
| `wg-armstrong` | `location` | 本章未给厂址 | S1 L156 |
| `armstrong-gun` | `collection` | 本章未给馆藏；图注年与正文年分列 | S1 L156/L161 |
| `illustrated-london-news` | `editor` | 具体主编姓名本章未给，已判 partial | S1 L175 |
| `penny-magazine` | `editor` | 本章未给编辑 | S1 L173 |
| `wood-engraving-assembly-line` | `quality_checks` | 本章未给质检步骤 | S1 L175 |
| `art-director` | `definition` | 职位演变「仍不清楚」，未给完整职责边界 | S1 L177 |
| `matthew-digby-wyatt` | `birth_death` | 本章未给生卒年 | S1 L179 |
| `industrial-art-of-nineteenth-century` | `publisher` | 本章未给出版社 | S1 L179 |
| `frederick-walker` | `occupation` | 跨书影断句缺字，已判 partial | S1 L228/L239 |
| `woman-in-white-poster` | `year` | 年份来自图注非正文，creator 断句已判 partial | S1 L236/L239 |
| `pears-soap-bubbles` | `year` | 本章未给海报年代 | S1 L241 |
| `sunlight-soap-ad` | `year` | 本章未给广告年代 | S1 L243 |
| `beggarstaff-brothers` | `location` | 本章未给工作室地址 | S1 L245 |
| `rowntree-cocoa-poster` | `collection` | 本章未给馆藏 | S1 L245 |
| `dudley-hardy` | `birthplace` | 本章未给出生地 | S1 L245 |
| `jules-cheret` | `birth_death` | 本章未给生卒年与作品清单 | S1 L245 |

## 四、判读后的状态口径

- `status.py` 只消费 `_review.yml`；`_claim_reviews.jsonl` 当前为空、不参与派生。
- 派生规则：一张卡**所有**证据行都 `reviewed + confirmed + supports` 才升 `source_backed`；
  任一行 pending 即整卡 `unverified`（`low`）。
- 全库 Margolin 中译本属同一 `independence_group`，上限为 `source_backed`，不外推独立多源。
- 
