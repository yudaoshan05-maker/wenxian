# 第 5 章（重读）证据判读：裁定与边界发现

> 2026-12-07 · 1.3.16 · 逐小节精读第 5 章（重读）后的行级语义判读。
> 判读对象：`ch05-re-review-sheet.txt`（56 卡 / 148 证据行）。
> 引文真实性由 `verify_quotes.py` 在落盘时逐字比对原文（ch05 重读四批 148 条引文逐字比对，148 匹配 / 0 不匹配）；
> 本轮判的是**语义对位**：引文是否真的支撑该字段那句陈述。

## 一、裁定分布

- 共 148 行；`supports / confirmed` **144** 行，`partial / pending` **4** 行。
- 有证面边界提示（引文复用、转述、译名、残句、归纳、缺口）的行：**14** 行。
- 落盘文件：`03-knowledge/evidence/_review.yml`（原有 2225 条保留不动）。
- **不做的三件事**：不伪造证据行、不改卡片字段、不把 partial 抬成 confirmed 去凑绿。

## 二、4 条 partial / pending（真实错配，不是数量不足）

| 证据 ID | 问题类型 | 说明 |
|---|---|---|
| `evd-chola-dynasty-002` | 宽义归类：寺庙雕刻声誉≠工艺组织形态 | 宽义归类。L128「朱罗王朝正是以精心雕刻人像的寺庙而闻名」证的是宗教建筑的雕刻声誉，不是行会、工匠分工等 craft_organization 所指的组织形态。该字段在本卡无正向证面，判 partial、留 pending。… |
| `evd-miniature-sutra-scrolls-002` | 宽义归类：传播路径≠内容编码 | 宽义归类。L102「早在8世纪，雕版印刷的书籍就从中国的寺庙传入日本」记的是印刷品的传播路径，不是该卷轴的文本内容或图像所指；what_it_encodes 在此只作宽义承载。判 partial、留 pending。… |
| `evd-berber-002` | 宽义归类：宗教化史≠术语适用范围 | 宽义归类。L165「经过几个世纪的努力，大量柏柏尔人还是皈依了伊斯兰教」是该群体宗教化的历史陈述，不是术语适用范围（scope_note）的界定。判 partial、留 pending。… |
| `evd-miller-art-of-mesoamerica-002` | 歧义指派：「都是」兼指两书 | 歧义指派。L217「都是拉丁美洲手工艺领域的有用文献来源」中的「都是」同时指本句并列的两本书，无法单独落到《中美洲艺术》一书上；作为单书 contents 属过度指派。判 partial、留 pending。… |

这 4 张卡因「整卡取最低」仍判 `unverified`，是正确的拦截，不是脚本故障。

## 三、字段—证据缺口（只报不改）


### 3A 整字段无证据行（0 处，机械检出 + 逐卡自查）



| 章节 | 卡片 | 无证据行的字段 |
|---|---|---|

### 3B 全集：字段内未覆盖的论断（27 条）



| 卡片 | 字段 | 缺证据行覆盖的论断 | 原文位置 |
|---|---|---|---|
| `qin-mausoleum` | `place` | L19「西安帝陵的发现就证明了这个事实」仅一句，且与兵马俑模块化卡同句，未单独立卡 | S1 L19 |
| `qin-imperial-kiln` | `institution` | L19「负责生产这些陶俑的是具有高度严密组织的官窑」仅一句，机构类字段不足三个，未立卡 | S1 L19 |
| `white-porcelain` | `work` | L29 白瓷一句已由陶瓷技术序列卡取证，本批不重复立卡 | S1 L29 |
| `warrington-smyth` | `person` | L31 三句中两句已被中国帆船卡取证，剩余仅「历史学家……认为」一处，未达门槛 | S1 L31 |
| `breast-strap-harness` | `term` | L33「防止马匹窒息的胸带马具」与 ch04 马匹颈圈卡（胸部颈圈马具）同指，不另建卡 | S1 L33 |
| `vertical-waterwheel-china` | `work` | L33 垂直水轮机与既有垂直水磨卡同指，证据并入原卡，不另建 | S1 L33 |
| `longquan-kiln` | `institution` | L53「龙泉窑专门生产青瓷」为半句，已被陶瓷技术序列卡取证，未单独立卡 | S1 L53 |
| `jun-kiln` | `institution` | L57 钧窑仅在列举句中出现，无形制、年代与产品陈述，未立卡 | S1 L57 |
| `stepped-saggar` | `procedure` | L55 阶梯式筒形窑具一句已由既有定窑卡取证，本批不重复立卡 | S1 L55 |
| `quyuan-plough` | `work` | L59 仅「如改良了唐朝的曲辕犁」一处带过，无独立形制与工序陈述，未立卡 | S1 L59 |
| `song-firearm-workshop` | `institution` | L65「有生产使用火药的『火器』大型制造厂」一句已被宋代火药武器卡取证 | S1 L65 |
| `southern-port-cities` | `place` | L67 一句并列泉州、广州、厦门三城，各城无独立陈述，未拆分立卡 | S1 L67 |
| `joseph-needham` | `person` | L67 两处引述，其中明轮船一句已被既有卡取证，剩余一处未达门槛 | S1 L67 |
| `diamond-sutra` | `work` | L73《金刚经》全句已被既有雕版印刷卡取证，本批不重复立卡 | S1 L73 |
| `shen-kuo` | `person` | L83 沈括与《梦溪笔谈》同处一句，人物仅「宋代的科学家和官员」一处限定，未立卡 | S1 L83 |
| `nara` | `place` | L100「710年到784年的奈良时代」是时代名而非地点陈述，未立卡 | S1 L100 |
| `otokode` | `term` | L116 男手（otokode）与女手（onnade）同句，男手只有半句，未立卡 | S1 L116 |
| `murasaki-shikibu` | `person` | L118 藤原紫式部与《源氏物语》同句，该句已被既有卡取证 | S1 L118 |
| `wang-xizhi` | `person` | L120 仅「4世纪中国行书大家王羲之（年代不详）」一处，无第二处支撑 | S1 L120 |
| `kharosthi` | `term` | L140 佉卢文全句已被婆罗米文卡取证，本批不重复立卡 | S1 L140 |
| `meroe-script` | `term` | L157 麦罗埃文与吉兹语、柏柏尔语同处一句，已被提非纳文卡取证 | S1 L157 |
| `kairouan-great-mosque` | `building` | L163 凯鲁万大清真寺整句已被既有倭马亚北非卡取用；为避免同句双卡重复取证，本批不另立卡 | S1 L163 |
| `soninke` | `term` | L169「加纳由索宁克人的先民建立」为半句，已被加纳帝国贸易卡取证 | S1 L169 |
| `mali-empire` | `polity` | L171 末句「新马里（Mali）帝国所取代」已被既有卡取证，未单独立卡 | S1 L171 |
| `maya-hieroglyphic` | `term` | L191 玛雅文字系统与日历系统同处一句，已被玛雅文明卡取证 | S1 L191 |
| `quetzal-feather` | `term` | L187 绿咬鹃羽毛一句已被特奥蒂瓦坎文明卡取证 | S1 L187 |
| `dorset-culture` | `culture` | L205 多塞特文化整句已被既有图勒文化卡取用；为避免同句双卡重复取证，本批不另立卡 | S1 L205 |

## 四、判读后的状态口径

- `status.py` 只消费 `_review.yml`；`_claim_reviews.jsonl` 当前为空、不参与派生。
- 派生规则：一张卡**所有**证据行都 `reviewed + confirmed + supports` 才升 `source_backed`；
  任一行 pending 即整卡 `unverified`（`low`）。
- 全库 Margolin 中译本属同一 `independence_group`，上限为 `source_backed`，不外推独立多源。
- 
