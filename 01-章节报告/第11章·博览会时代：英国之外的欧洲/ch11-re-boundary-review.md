# 第 11 章类型边界审查（1.3.18）

本章的类型边界问题集中在五组：**以人名命名的企业**、**「一批馆」是模式还是实体**、**期刊与插图本**、**术语与风格**、**事故性撞名**。以下逐组给判据与结果。

## 一、person / institution：人名即厂名的十一处

| 人物 | 企业 | 分列理由 |
|---|---|---|
| 阿尔弗雷德·克虏伯 | 克虏伯公司 | 人有生卒与「无缝轮箍」的决断；企业有研发部门、造船与军备三条线 |
| 维纳·西门子 | 西门子-哈尔斯克公司 | 人有电话与发电机陈述；企业有电话产量、电车、柏林路灯三项产出 |
| 艾米·凡·斯柯达 | 斯柯达厂 | 人有工程师身份与改良陈述；厂有「总统座车」这一产品 |
| （倍特力） | 倍特力公司 | 本章只给企业行为（橡胶与电缆），人物未立卡 |
| 拉斯·马格纳斯·爱立信 | 爱立信公司 | 人有 1878 年转产通讯设备的陈述；企业有设计取向判断 |
| 迈克尔·索耐特 | 格布鲁德·索耐特公司 | 人有专利与作坊；公司有出口网络与专利期满后的竞争 |
| 约瑟夫·罗伯麦 / 路德维格·罗伯麦 | J. & L. 罗伯麦公司 | 两人分别有教育背景与设计取向；企业有「与维也纳风格的关系」 |
| 卡洛里·齐博洛夫斯基 | 岗茨公司 | 人有电气化方案；公司有五项电气产品线 |
| 汉斯·路德维卡 | 苏斯塔拉公司 / 尼斯多夫马车制造厂 | 人有设计；两处厂名各有一端产线 |
| 艾德蒙·路普乐 | （未立厂卡） | 只作工程师，不因曾任职而写厂 |
| （恩斯托·布雷达） | 恩斯托·布雷达公司 | 本章只给厂，人物未立卡 |

判据：**凡原文用「公司/厂/兄弟公司」并给出产线或雇佣关系的，一律 institution.firm；凡给出生卒、学历、专利或一项具体技术决断的，一律 person。** 一个名字不因「企业以他命名」而合并成一张卡。本章 11 组里，有 2 组只立了企业端（倍特力、恩斯托·布雷达），因为原文没给人物任何陈述——不为对齐格式而硬造人卡。

## 二、concept / institution：「一批馆」与「一批展」

这是本章最尖锐的边界。原文 L109 写「循南肯辛顿先例，自统一前 1860 年代起，博物馆开始在所有主要城市中建立起来」。

- 若立为 institution，则须有统一章程、母体机构、成员名录——本章一概未给；
- 若立为 concept，则须有一个可陈述的命题——有：「以收藏历代文物作范例、由馆长主导全国讨论」这一模式。

**判：立 `applied-art-museum-network`（concept.theory），四座具体的馆各自立 institution.museum。** 同一段文字因此拆成「模式」与「实体」两层，取证片段互不重叠。

同型处理见于三组：

| 模式卡（concept） | 实体卡（institution） |
|---|---|
| `applied-art-museum-network` | `osterreichisches-museum-fuer-kunst-und-industrie`、`budapest-museum-of-applied-art`、`royal-industrial-museum-turin`、`naples-industrial-museum` |
| `german-applied-arts-school-campaign` | `kunstgewerbeschule-vienna`、`hungarian-national-school-of-arts-and-crafts`、`athens-school-of-arts` |
| `kunstgewerbe-journals` | `muveszi-ipar`、`magyar-iparmuveszet` 等 13 张 publication.periodical |

反面判据：`deutsche-kunstgewerbeverein`、`hungarian-applied-arts-society`、`milan-society-for-arts-and-crafts`、`philiki-etaireia` 有成立年、有宗旨、有会员活动，故记 institution.foundation，不记 concept。

## 三、publication / work：期刊、插图本、单张海报

| 对象 | 判给 | 关键区分 |
|---|---|---|
| 《画报》《插图报》《环球巡游》《意大利插图》《论坛画报》《晚邮报星期日刊》 | publication.periodical | 连续出版物，有刊期、有编者、有发行范围 |
| 《星历报》《学者赫尔墨斯》《希腊号角》《希腊信使》《曙光》 | publication.periodical | 同上；希腊文刊名走 `title_original` |
| 1836 年《堂吉诃德》插图本 | work（无子类） | 一次具体的插图与版式事件，有插图者与印刷者 |
| 《吉尔·布拉斯》插图本 | work（无子类） | 同上；原文把原著者写作「拉泽里·德·托马斯」，照录不改 |
| 1889 年红磨坊海报、斯坦林牛奶海报、《菲克斯啤酒》 | work（无子类） | 单张印刷品，`sub_type` 留空（type-rules 的 work 子类无 poster） |

边界判据：**有刊期的连续出版物 → publication；单次印刷/设计事件 → work。** 海报不因「是印刷品」而挤进 manuscript_object，与第 10 章的插图本处理保持一致。

## 四、term / concept：五个风格术语与四个政治术语

| 术语 | 判给 | 依据 |
|---|---|---|
| 维也纳风格（Viennese style） | term.style_term | L176 以「风格」立名，有器物特征 |
| 「不莱梅的巴洛克」（Bremen Baroque） | term.style_term | L127 以风格名给出；同段原文「Jugend stil」疑误，照录 |
| 维京复兴／龙风格 | term.style_term | L251 以复兴风格立名 |
| 卡雷利亚风格 | term.style_term | L257 同上，且与维京复兴并列 |
| 「可人儿」（chérettes） | term.style_term | L92 是专名化的风格称号，不是某一张海报 |
| 「实用艺术」（Kunstgewerbe） | term.technique_term | L103 的德语技术用语，本章给其德文原形 |
| 「创建期」（Gründerzeit） | term.classification | 原判 periodization，type-rules 无此子类，改分类（见下） |
| 「复兴运动」（Risorgimento） | term（无子类） | 意大利复兴运动，原文作为专名使用 |
| 「高见」（Megali Idéa） | term（无子类） | 希腊「伟大理想」，专名；汉译照本书作「高见」 |

**风格术语与风格概念的分界**：`german-neo-renaissance-furniture`、`vienna-ringstrasse` 记 **concept.style_concept**，因为它们带的是「这一风格好不好、该不该学」的判断；`vienna-style` 等只作可指名的风格标签，记 term。判据是**有没有一句可归给某人的主张**：有 → concept；只有名与特征 → term。

## 五、event / institution / place / polity 的四条细界

- **博览会 vs 协会**：有届次、有场地、有评奖 → event.founding（11 张）；有章程、持续运营 → institution.foundation（6 张）。
- **战争与破产**：`austro-prussian-war-1866`、`greek-war-of-independence` 记 event.war；`greek-bankruptcy-1893` 记 event.disaster。三者都不写成 concept，因为都是「发生在某年的事」，不是主张。
- **聚落 vs 企业**：`le-creusot`（乐魁索）记 place.settlement（施耐德厂所在的镇），`schneider-et-cie`（施耐德公司）记 institution.firm。厂镇同名不等于同物：原文既写「勒克鲁索的工厂」，也写「勒克鲁索这个市镇」。
- **帝国**：`austro-hungarian-empire` 是本章唯一 polity.empire，因为原文给了它的二元结构与 1867 年调整；其余国别（法、德、意、希腊）在本章以「国家政策」形式出现，散在 concept 卡里，不另立 polity。

## 六、事故与待裁定

### 1. 撞名覆盖（已复原）

`aldus-manutius`、`claude-garamond` 第 6 章已存在。本章新建同 slug 时**覆盖了旧卡与旧证据表**。处置顺序：从本章新证据行反推旧字段 → 回 ch06 原文复核旧引文（L362/L371、L515/L517）→ 复原来源行、证据行（aldus 2 行 / garamond 3 行）、关系行与 `birth_death`/`representative_works` 字段 → `_review.yml` 旧判读块先删后补。两卡的 ch06 行末标 `[S2]`（sources 第 2 条），全库仅此二卡用此标。

教训已写入规程：**新建卡前必须做全库同 slug 检查**，不能只看既定目录命中与否——`aldine-device` 在 `terms/` 而非 `works/`，目录判断会漏。

### 2. 同指两卡（待裁定）

`sustala-and-company` 与 `nesseldorfer-wagenbau` 在原文中分两处命名，实指同一家摩拉维亚车辆厂。现分列两卡并加 `same_as` 边，各卡 limits 注明「本章另处以…命名」。

不合并的理由：两处的叙述内容不同（一处讲专利与设计，一处讲产线与 Ledwinka），合并会丢一端。合并的理由：实体唯一，分列会污染 `same_as` 之外的统计。

**留待用户裁定。**

### 3. 合并旧卡而非新建

`jules-cheret` 第 9 章已立。本章并入第 9 章旧证 2 行，来源追加本章，证据表以本章行为先、旧行移表末，并补写 `_review.yml` 中移位的两条判读（否则 `apply_reviews.py` 报「与已有判读冲突」）。

## 七、本章未做的类型动作

- 未给 work 增设 `poster` 子类（`type-rules.yml` 未列，不擅自扩展受控组）。
- 未把 `applied-art-museum-network` 写成 institution（理由见第二节）。
- 未立「欧洲设计现代化」总卡（原文无统摄句）。
- 未把 `galerie-des-machines-1878` 与 1889 年「机械馆」合并（同名不同届，分名带年份）。
