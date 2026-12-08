# 第 7 章证据判读：裁定与边界发现

> 2026-12-07 · 1.3.13 · 逐小节精读第 7 章后的行级语义判读。
> 判读对象：`ch07-review-sheet.txt`（996 行 / 68 卡 / 396 证据行）。
> 引文真实性由 `verify_quotes.py` 在落盘时逐字比对原文（ch07 十批共 396 条引文逐字比对，396 匹配 / 0 不匹配）；
> 本轮判的是**语义对位**：引文是否真的支撑该字段那句陈述。

## 一、裁定分布

- 共 396 行；`supports / confirmed` **393** 行，`partial / pending` **3** 行。
- 有证面边界提示（引文复用、转述、译名、残句、归纳、缺口）的行：**121** 行。
- 落盘文件：`03-knowledge/evidence/_review.yml`（原有 643 条保留不动）。
- **不做的三件事**：不伪造证据行、不改卡片字段、不把 partial 抬成 confirmed 去凑绿。

## 二、3 条 partial / pending（真实错配，不是数量不足）

| 证据 ID | 问题类型 | 说明 |
|---|---|---|
| `evd-guaman-poma-nueva-coronica-002` | 断行残句：著者名跨图版页断裂 | 断行残句，著者名不完整。L73 只有「菲利佩·古阿曼·波马·德·阿亚拉（Felipe」，L137 以「Guamán Poma de Ayala，约1535—约1616年）是土生土长的秘鲁人」接上；中间隔着 L75-L135《新西班牙风物通志》纳瓦特尔文/拉丁文书影 OCR，人名被图版页切断。auth… |
| `evd-pennsylvania-gazette-002` | 断行残句：publisher 无出版者名 | 断行残句 + 证面不足。publisher 要证该报的出版者，L335 引文却止于「他收购了一家费城报纸，将其改名为」——「改名为」缺宾语，句中没有出现任何出版者姓名或机构名，「他」承前指富兰克林而本卡 6 行无一处点名。改名后的报名《宾夕法尼亚公报》在 001 行且归 title_original… |
| `evd-hamzanama-004` | 断行残句：edition 无版次信息 | 断行残句 + 证面不足。edition 要证该手抄本的版本/版次，L352 引文「在这间工坊里，最雄心勃勃的作品可能就是」止于系词，缺宾语（书名在 001 行的title_original），整句还带「可能就是」的推测语气；引文中不含任何卷数、刊年、版本或抄写信息。本卡 4 行中没有一行落在 edi… |

这 3 张卡因「整卡取最低」仍判 `unverified`，是正确的拦截，不是脚本故障。

## 三、字段—证据缺口（只报不改）

字段里写有明确论断、但本卡没有证据行覆盖，或字段名与证面明显不相称的位置。这些**不是**可以靠再填一条判读补上的，而是本轮取证时就没有落行；
按手册「不删只标」登记，供下一轮回到原文补证或收窄字段措辞。
### 3A 整字段无证据行（0 处，机械检出 + 逐卡自查）

本轮 68 张卡落盘时按「每字段至少一条逐字证据行」收紧，机械检出**整字段无证据行 0 处**；下表为空表不是漏检。第三节 3B 的 22 条是逐行语义审读发现的证面缺口与字段归类错配，与 3A 不同类，不混算。

| 章节 | 卡片 | 无证据行的字段 |
|---|---|---|

### 3B 全集：证面缺口与字段错配（22 条）

包含 3 条已判 partial / pending 的断行残句位置，以及字段名与证面不相称（或字段要求的信息根本未落行）但仍判 confirmed 的位置；
后者按 1.3.11 已确立的口径只标注、不降格，判读 note 里已逐条写明证面边界。

| 卡片 | 字段 | 缺证据行覆盖 / 证面不成立之处 | 原文位置 |
|---|---|---|---|
| `guaman-poma-nueva-coronica` | `author` | L73「…（Felipe」与 L137「Guamán Poma de Ayala…）」被 L75-L135 图版书影切断；author 行只余西文姓与孤立右括号，中文名与教名不补、不拼接 | S1 L73 / L137 |
| `pennsylvania-gazette` | `publisher` | 引文止于「将其改名为」，缺宾语、无出版者姓名；本卡 6 行无一给出出版者，完整句在 C353 的 006 行但属另一张卡 | S1 L335 |
| `hamzanama` | `edition` | 引文止于「最雄心勃勃的作品可能就是」，缺宾语且带推测语气；本卡 4 行无一落在版本/版次上 | S1 L352 |
| `mughal-court-workshops` | `location` | 引文「除了为艺术家设置宫廷工坊之外」是句首让步状语，不含地点；本章未给工坊地点 | S1 L354 |
| `queen-anne-style` | `evidence_basis` | 只取句首引导语「殖民地另一种典雅的家具风格是」，无谓语宾语 | S1 L202 |
| `taj-mahal` | `building_type` | 下放的是「世界上最伟大的建筑和工艺的结合体之一」评价句，不含类型词；「陵墓」一词在 002 行（built_when），不跨字段回填 | S1 L360 / L354 |
| `li-yu-warm-chair` | `creator` | 只取「李渔也提倡实用性」短片段，无制作者身份或制作行为；制作者线索在 001 行 | S1 L406 |
| `ming-blue-and-white` | `definition` | 「最流行的装饰需要结合釉」是行内短片段，不构成「青花」的术语释义 | S1 L382 |
| `ukiyo-e` | `definition` | 「雕版彩色印刷术是此时期一大重要发展」是技术史评价，不是「浮世绘」的定义 | S1 L470 |
| `japanese-za-guild` | `location` | 下放的是 Ginza 词源释义，本章未给「座」行会的具体所在地；且 L414 有 4 处 $^{2}$ 缺字占位 | S1 L414 |
| `colonial-spanish-craft-guild` | `parent_institution` | 引文对象是殖民公司购买并训练非洲奴隶，不是本卡行会的上级机构；两类组织不混 | S1 L61 |
| `maya-codices` | `author` | 本章未给任何抄写员姓名，author 行只记「抄写员将插图和象形文字绘在上面」这一行为 | S1 L65 |
| `enslaved-artisan-labor` | `evolution` | 只列第一、二种类型，第三、四种类型未落证据行、只写入 desc | S1 L186 |
| `sahagun-florentine-codex` | `edition` | 下放的是「分为 12 个章节…为西班牙入侵辩护的倾向」，不是版次；本章未给出版地、出版年、出版社或现存版本 | S1 L71 |
| `xianqing-ouji` | `edition / bibliographic_boundary` | 两字段记的都是李渔的具体主张，本章未给《闲情偶寄》卷数、刊年、版本或出版社；L406 只称「有关室内装饰的一部研究著作」，不据以为本书补书名证据 | S1 L404 / L406 |
| `kornicki-book-in-japan` | `bibliographic_boundary` | L559 止于「The Book in Japan:」、L561 才是副题与出版项，书目断行不拼接复原 | S1 L559 / L561 |
| `sieber-african-furniture` | `contents` | L490 文献综述残句只给本章对该书的评价，本机无该书全文，不视为该书内容证据 | S1 L490 |
| `pulos-american-design-ethic` | `contents` | L490 残句只给一句用途定位，本章 C341/C342 的论述未标明引自本书 | S1 L490 |
| `habib-technology-medieval-india` | `contents` | L490 残句只给一句用途定位；哈比布/哈比卜两种译名不统一改写 | S1 L490 / L372 |
| `korean-metal-type` | `quality_checks` | 下放的是「早于德国…源于东亚」这一史学结论，L482 未给论证文献；与 ch06 古腾堡活字体系不合并、不立跨章 supported 边（单源封顶） | S1 L482 |
| `asante-brass-weights` | `what_it_encodes` | 下放的是「谁拥有/挑选砝码」，本章未给砝码谚语造型所编码的具体含义；且未给重量单位或计量制度 | S1 L29 |
| `benin-craft-guilds` | `collections` | 下放的是奥巴占有与按社会等级分配工艺品，非藏品目录；本章未给行会章程或人数 | S1 L19 |

## 四、判读后的状态口径

- `status.py` 只消费 `_review.yml`；`_claim_reviews.jsonl` 当前为空、不参与派生。
- 派生规则：一张卡**所有**证据行都 `reviewed + confirmed + supports` 才升 `source_backed`；
  任一行 pending 即整卡 `unverified`（`low`）。
- 全库 Margolin 中译本属同一 `independence_group`，上限为 `source_backed`，不外推独立多源。
- 历史章节（ch01—ch03 及更早批次）**874 行**证据仍未判读，属既有欠账，本轮未代判；该数字由 `semantic_review.py` 报告。`--semantic` 当前实际由「准入未裁定 41 张」驱动（口径更正见 08-quality.md 第三节），不把两个数字说成同一门禁的两条失败项。

## 五、本轮专属边界（ch07）

- 原始 MinerU OCR 的非正文共 168 行（图片链接 / 图注 / 版权行 / 书影 OCR），主要书影段为：萨哈贡《新西班牙风物通志》纳瓦特尔文与拉丁文 L75-L135、弗吉尼亚独木舟拉丁文书影 L161-L171、《海湾圣诗》标题页 L216-L237、《独立宣言》全文 L253-L327、《伊势物语》日文假名 L458-L469；一律排除取证。
- 五个伪标题（如 `## 11070`、`# Lintrium conficiendorum ratio.`、`# IN CONGRESS, JULY 4, 1776...`）不作章节标题；五处跨图注/跨页断句（L31→L37、L73→L137、L339→L346、L362→L368、L450→L452）不拼接复原；L178 段首残句、L414 缺字占位 `$^{2}$`、L426 页码串入正文「165」、L470 日文假名与中文正文粘连，均照录不补。
- 书目断行不擅自补副题、不统一改写异拼：Nahautl / Rebbeca Stone Miller / Domestik / 哈比布—哈比卜 / 左贺区—嵯峨 / 科尼克基两种称谓，均按各自原文照录。
- 68 张新卡只用 `type-rules.yml` 受控字段组，**零新增扩展字段键**；1.3.11 遗留的 10 个扩展键归并方向仍待裁定，本轮未动。
- `publication` 文献卡一律 `role=reference`，全库一手文献仍为 0；靠继续读章节无法补，须另找一手全文。
- 候选池：`work.transport` 15 张已落盘卡 + 1 个仅登记候选对象（已过 ≥5，转正待裁定）；`work.diagram` 2 个对象；新建 `work.weight` / `work.shelter` / `term.emblem` 各 1 个，均未达标，`sub_type` 留空。
- `adapt_types.py` 的 `field_layer_violation` 107 = 历史 74 + ch07 新卡 33（`title_original` ×32、`historiographic_note` ×1）；这些键在 `type-rules.yml` 中已是受控 core 字段，属旧表 `LAYER_VIOLATIONS` 口径冲突。本轮只报告，不改脚本、不改卡片，留待裁定。
- 待用户裁定项（本轮一律未动）：`work.transport` 是否转正、10 个扩展键归并方向、三类同义键是否一次性归并、`LAYER_VIOLATIONS` 旧表与受控字段表是否统一口径、是否继续读第 8 章。
