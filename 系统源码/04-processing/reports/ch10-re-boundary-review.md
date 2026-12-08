# 第 10 章类型边界审查（1.3.18）

本章的类型边界问题集中在「一个人 vs 一家公司」「一种主张 vs 一场运动」「一本书 vs 一个印本」三组。以下逐组说明判据与结果。

## 一、person / institution：莫里斯的两张卡

| 对象 | 判给 | 理由 |
|---|---|---|
| 威廉·莫里斯（1834—1896） | person.craftsman | 自然人有生卒、有受教育经历、有作品归属 |
| 莫里斯－马歇尔－福克纳公司 | institution.firm | L45 以「公司」立，有招股书、成员、经理 |
| 莫里斯公司（Morris & Co.） | institution.firm | L74「商会被更名为」，仍是同一组织体的延续 |
| 凯尔姆斯哥特印刷厂 | institution.publisher | 有雇工（L272 的印刷名匠、木刻家、插图师团队）、有书目 |

边界判据：**凡 L45/L74 用「公司」「商会」指称的，一律 institution；凡以生卒年与个人创作行为出现的，一律 person。** 莫里斯本人不因「商行以他命名」而被写成机构卡。

## 二、concept / institution：运动有没有本体

本章最尖锐的边界问题：**「艺术与手工艺运动」应不应该有一张总卡？**

原文在 L33 同时给出两个相反信号：
- 支持立卡：「它随后就被用于描述一群由威廉·莫里斯所领导的英国设计师的特征」「学者们在谈及这些举动时经常将其看作是一场运动，这在一定程度上有些道理」
- 反对立卡：「但实际上，当时的设计师们既没有一种共同的美学，也没有对技艺而不是机器持有共同的偏好」

**判：不立总卡。** 理由有三：
1. 若立为 institution，则须有成员名册、章程、存续期——本章一概未给；
2. 若立为 concept，则须有一个可陈述的命题——本章恰恰否认其统一命题；
3. 立总卡会把 47 张单句卡的内容抽干成一句「他们是一场运动」，与原文的判断相反。

替代方案：以 `arts-and-crafts-term`（术语确立，concept.periodization）+ `arts-and-crafts-no-common-aesthetic`（共同信念，concept.theory）+ 两个实体组织（展览协会、艺术工作者协会）承载，让「运动」作为**命名事件**与**否定性判断**分别存在。

## 三、publication / work：书、印本、插图本

| 对象 | 判给 | 关键区分 |
|---|---|---|
| 《亚瑟王之死》（马洛里文本） | publication（第 6 章旧卡 `malory-morte-darthur`） | 文本本身 |
| 1893 年登特版插图本 | work.manuscript_object（`morte-darthur-beardsley-edition`） | 一次具体的书籍设计事件，有插图者、有风格判断、有莫里斯的反应 |
| 《杰弗雷·乔叟作品集》 | work.manuscript_object（`chaucer-works-kelmscott`） | 凯尔姆斯哥特印本，重点在页数、插图套数、框边数与双色印 |
| 《闪亮平原的故事》 | work.manuscript_object | 同上，且是莫里斯自著，作者与印者分离 |
| 三种字体（金色/特洛伊/乔叟） | term.style_term | 字体是可复用系统，不是单件产物 |

边界判据：**文本（谁写的）→ publication；一次印刷/设计事件（谁做的、什么版式）→ work。** 同一书可有两卡，但不得互相取证同一句。

## 四、event / institution：行会迁移与行会本身

`chipping-campden-move`（event.migration）与 `guild-and-school-of-handicraft`（institution.guild）分列：前者是 1902 年前后的一次搬迁行为（有地点、有人数、有结果），后者是持续六年的组织。二者共享 L201 与 L206，但取证片段不重叠。

## 五、procedure / concept：技艺与主张

- `morris-stained-glass-division`（procedure.glassmaking）：韦伯规划—莫里斯选色—核准成品，是可复述的工序链。
- `ashbee-revived-lead-glaze`（procedure.ceramic）：恢复铅釉，是技艺的重新施行。
- `ruskin-three-rules`（concept.doctrine）：三条规则是规范性主张，不是工序。
- `morris-machine-stance`（concept.theory）：对机器的立场，不是操作。

边界判据：**能写成「先…再…最后…」的入 procedure；只能写成「应当/不应当」的入 concept。**

## 六、term / concept：「玩具书」与「紫色的十年」

- `toy-books`（term.classification）：一种书型的称谓，可指称一类物。
- `purple-decade`（concept.periodization）：对一段时期命名，指时间不指物。
- `yeoman-style`（concept.style_concept）：本章括注「references」与「适宜性」字面不合，仍按风格观念收，不按 term 收，因为本章未把它当可操作术语定义。

## 七、审查结论

- 类型误判：0 处（`validate.py` 类型/字段检查无硬错）
- 子类型越界：1 处（C1300 `person.designer` → `craftsman`，已修）
- 应立未立：5 类对象登记在 GAPS（霍恩斯比、珍妮·莫里斯、卡朋特、莫里斯公司改名边、行会供货关系边）
- 不应立而立：0 处（「艺术与手工艺运动」总卡经三次权衡后未立，理由见第二节）
