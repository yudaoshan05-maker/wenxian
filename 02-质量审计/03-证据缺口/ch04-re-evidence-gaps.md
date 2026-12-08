# 第 4 章（重读）证据判读：裁定与边界发现

> 2026-12-07 · 1.3.16 · 逐小节精读第 4 章（重读）后的行级语义判读。
> 判读对象：`ch04-re-review-sheet.txt`（75 卡 / 258 证据行）。
> 引文真实性由 `verify_quotes.py` 在落盘时逐字比对原文（ch04 重读四批 258 条引文逐字比对，258 匹配 / 0 不匹配）；
> 本轮判的是**语义对位**：引文是否真的支撑该字段那句陈述。

## 一、裁定分布

- 共 258 行；`supports / confirmed` **255** 行，`partial / pending` **3** 行。
- 有证面边界提示（引文复用、转述、译名、残句、归纳、缺口）的行：**14** 行。
- 落盘文件：`03-knowledge/evidence/_review.yml`（原有 1967 条保留不动）。
- **不做的三件事**：不伪造证据行、不改卡片字段、不把 partial 抬成 confirmed 去凑绿。

## 二、3 条 partial / pending（真实错配，不是数量不足）

| 证据 ID | 问题类型 | 说明 |
|---|---|---|
| `evd-banu-musa-001` | 跨行截断（第三位姓名不全） | 跨行截断。L180 行末断在「…al-Hasan ibn Musa ibn」，第三兄弟姓名「Shakir, 810—873年）」接在 L182 行首，中间隔 L181 空行。按 ch06—ch09边界规则不拼接复原，本行 members 只证到前两位兄弟的完整姓名与生卒，第三位只见名字前半。判 pa… |
| `evd-ibn-al-bawwab-004` | 反向证据（主语错向） | 反向证据。L153「这是一位曾跟随伊本·巴瓦卜学习的杰出女性书法家」主语是本特·艾巴瑞，不是伊本·巴瓦卜；本条被置于 education 字段时只能读作「他被人从学」这一反向事实，不能读作他本人的受教育经历。education 字段在本卡未获正向证面，判 partial、留 pending。… |
| `evd-muhammad-003` | 宽义归类（启示非著作） | 宽义归类。L141「穆罕默德启示录以阿拉伯语记载」记的是启示的语言载体，《古兰经》在伊斯兰教义中为昭示之经而非本人著作；representative_works在此只作「与其相关的文本」宽义承载，不等于作者身份。判 partial、留 pending。… |

这 3 张卡因「整卡取最低」仍判 `unverified`，是正确的拦截，不是脚本故障。

## 三、字段—证据缺口（只报不改）


### 3A 整字段无证据行（0 处，机械检出 + 逐卡自查）



| 章节 | 卡片 | 无证据行的字段 |
|---|---|---|

### 3B 全集：字段内未覆盖的论断（14 条）

本章 258 条证据行逐字比对原文全部匹配。语义判读以字段—引文对位为准：
不确定表述（「可能」「据说」「首次有记载」）、开放清单（「17 种…等」）
与图注指向一律 confirmed 并在 note 写明证面边界；跨行截断残句、
反向证据与「启示非著作」式宽义归类不抬为 confirmed，判 partial / pending
并登记缺口。

| 卡片 | 字段 | 缺证据行覆盖的论断 | 原文位置 |
|---|---|---|---|
| `women-in-book-production` | `concept` | L116 仅一句「中世纪晚期，女性以作者、抄写员、艺术家或赞助人的身份参与到图书的编撰过程中」，无第二处支撑，未建卡 | S1 L116 |
| `underwater-grabbing-device` | `work` | L188 末「可在水」与 L196「下抓取物体的设备」被阿拉伯文 OCR 区（L190）切断，跨页断句不拼接，未建卡 | S1 L188/L196 |
| `notre-dame-de-paris` | `building` | L90 仅一处列名，无独立形制、年代与营造记录，按 ch07 名录口径未单独立卡 | S1 L90 |
| `chartres-cathedral` | `building` | L90 仅一处列名，无独立形制与年代陈述，未单独立卡 | S1 L90 |
| `rouen-cathedral` | `building` | L90 仅一处列名，无独立形制与年代陈述，未单独立卡 | S1 L90 |
| `book-of-durrow` | `publication` | L114 与《林迪斯法恩福音书》同处一句列名，无独立陈述，并入凯尔特福音书饰稿传统卡取证 | S1 L114 |
| `lindisfarne-gospels` | `publication` | L114 同处一句列名，无独立陈述，并入凯尔特福音书饰稿传统卡取证 | S1 L114 |
| `konrad-keyser` | `person` | L31 仅以《战争防御工事》作者身份出现一句，未达 ≥2 句 + ≥3 字段门槛，证据并入该书卡待补 | S1 L31 |
| `donald-hill` | `person` | L184 仅一处引述，未达门槛，未立卡 | S1 L184 |
| `mark-rosheim` | `person` | L202 仅一处引述，未达门槛，未立卡 | S1 L202 |
| `qalam` | `work` | L153 蘸水笔仅一处提及，且与同句的笔尖改良重合，未立卡 | S1 L153 |
| `abd-al-malik` | `person` | L143 仅一句含两项举措，且均属制度性描述，未达人物卡门槛，未立卡 | S1 L143 |
| `bruce-rogers` | `person` | L123 与古德休同处一句列名，无独立陈述，并入泥金写本对后世书籍设计启示卡 | S1 L123 |
| `goodhue-bertram` | `person` | L123 同处一句列名，无独立陈述，并入泥金写本对后世书籍设计启示卡 | S1 L123 |

## 四、判读后的状态口径

- `status.py` 只消费 `_review.yml`；`_claim_reviews.jsonl` 当前为空、不参与派生。
- 派生规则：一张卡**所有**证据行都 `reviewed + confirmed + supports` 才升 `source_backed`；
  任一行 pending 即整卡 `unverified`（`low`）。
- 全库 Margolin 中译本属同一 `independence_group`，上限为 `source_backed`，不外推独立多源。
- 
