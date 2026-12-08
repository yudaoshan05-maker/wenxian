---
title: "统计图集（Statistical Atlas）"
name_en: Statistical Atlas
type: term
sub_type: category
name_original: statistical atlas
language_original: en
name_zh: 统计图集
aliases:
  - statistical atlas
  - 統計圖集
translation_status: provisional
translation_note: 中文"统计图集"为项目内工作译名；与"地图集（atlas）"共享词根，但统计图集以统计数据为主、地理为可选框架。
tags:
  - 19世纪
  - 统计图形
  - 出版类型
  - 国家统计

sources:
  - citation: Wikipedia contributors. "Statistical atlas." Wikipedia.
    url: https://en.wikipedia.org/wiki/Statistical_atlas
    location: 定义段与 19 世纪实例列举；本轮未重新访问，依既有示范卡所记范围
  - citation: 'Rendgen, Sandra, ed. History of Information Graphics. Cologne: TASCHEN, 2019.'
    location: ch05 统计图形章；本轮未持有该书正文，仅登记书目

primary_domain: information-visualization-history-and-theory
secondary_domains: []
primary_dimension: C
secondary_dimensions:
  - B
primary_theme: C.4
secondary_themes:
  - B.3
role_in_theme: definition
topic_memberships: []
hierarchy_scope_note: 作为出版类型概念挂 C.4（国家统计机构与官方图集）；其在编码层面的表现（分级统计图、统计地图）归 B.3，不在本卡展开。

relations:
  - relation_type: exemplified_by
    target: ../../units/publications/albums-statistique-graphique.md
    target_type: publication
    note: 《统计图形集》被用作统计图集这一类的典型实例；这是分类例证，不表示它是该类型的首创。
    evidence: 既有示范卡将 Albums de statistique graphique 归为统计图集出版系列。
    confidence: medium
    relation_source: inferred
    review_status: needs_review

weak_associations:
  - target: ../../units/procedures/wood-engraving.md
    reason: 图版复制工艺影响图集的物质形态
    confidence: low
    evidence_gap: 现有材料未说明统计图集主要采用哪种制版工艺，不足以建立正式关系。

created: 2026-12-07
updated: 2026-12-07
version: 1
confidence: medium
consensus: tentative
source_count: 2
last_verified: 2026-12-07
review_due: 2027-12-07
evidence_status: source_backed
verification_methods:
  - adapted_from_existing_card
verification_level: L1
---

## 定义

统计图集是把一组统计数据以图形、地图或图表形式成册出版的出版物类型。它区别于普通地图集之处在于：地理底图是可选的呈现框架，核心内容是统计量本身（人口、贸易、交通、卫生、农业等）及其比较。[S1]

## 核心内容

**term_original**: statistical atlas（英语）；法语对应 albums statistiques / atlas statistique，德语 statistischer Atlas。

**term_zh**: 统计图集。不宜与"地图集"混用——地图集以地理为核心对象，统计图集以统计为核心对象。

**definition**: 以成册形式汇集统计图形与统计地图、用于呈现一国或一地区系统性统计数据的出版物类型；通常由政府统计机构、学会或商业出版者编制，具有连续出版或定期修订的特征。[S1]

**scope_note**: 三种边界须分开：
- 单幅统计图 → 不是图集，是 `work`。
- 期刊中的一组统计图 → 视其是否独立成册；成册则近图集，否则为期刊内容。
- 地图为主、统计为辅的普通地图集 → 不算统计图集。

**historical_emergence**: 19 世纪中后期随国家统计制度建立而规模化出现，与国家人口普查、关税与铁路统计的常态化直接相关（研究归纳）。[S1]

**broader_terms**: 图集（atlas）、统计出版（statistical publishing）、信息图表（information graphics）。

**narrower_terms**: 国家统计图集（national statistical atlas）、专题统计图集（ thematic statistical atlas）、城市统计图集。

**related_terms**: 分级统计图（choropleth）、统计地图（statistical map）、统计图形（statistical graphics）。

**academic_translation_status**: 中文"统计图集"在图书馆学与出版史中使用较稳定；"统计地图集"偏地理学用法，范围更窄。

**institutional_carriers**: 国家统计局、普查局、地理学会、商业地图出版商（研究归纳：三类编制主体常见，但未逐一核对）。[S1]

## 类型判断：什么算、什么不算

| 对象 | 是否统计图集 | 理由 |
|---|---|---|
| 连续多年出版的官方统计图版集 | 是 | 成册 + 统计为核心 + 系列连续 |
| 单卷普查报告附图 | 否 | 图是报告插图，主体是文字与表格 |
| 地图集（以地理为主，附少量统计） | 否 | 地理为核心对象，统计为修饰 |
| 期刊每期一张统计图 | 否 | 不独立成册，属期刊内容 |
| 现代交互式数据门户 | 部分 | 若以"集"的形式组织且有固定图版，可作当代延伸；需单独立卡讨论 |

## 比较与研究问题

**与"图表集""图录"的区别**：图录（catalogue）以物件清单为目的，统计图集以量的比较为目的；二者的编排逻辑不同。

**可追问的问题**：
1. 统计图集的读者是谁？官员、议员、商人还是公众？读者预设如何影响图版密度与注释方式？
2. 国家统计图集与商业地图集在权威性建构上有何差异？
3. 从纸本图集到在线数据门户，"集"的边界是否还成立？

## 在层级体系中的位置

挂在 C.4「国家统计机构与官方图集」的 `definition` 角色：它先把"统计图集"这一类出版物的边界说清，后续具体图集（如《统计图形集》）才能被正确归类，而不是被当成单件作品或普通书籍。

## 相关知识元

- [《统计图形集》出版系列](../../units/publications/albums-statistique-graphique.md)：该类型的典型实例（分类例证，非首创）。

## 验证状态

- evidence_status: source_backed
- verification_level: L1
- last_verified: 2026-12-07
- 已核范围: 术语定义、类型边界、与邻近概念的区别。
- 范围限制: 本轮未重新访问外部条目，内容承接既有 INFO-KU 示范卡的转述；未核对任何具体图集的出版项；"19 世纪中后期规模化出现"属研究归纳，未做统计性论证。

## 参考文献

### S1 — Wikipedia contributors. "Statistical atlas." Wikipedia.

- 定位: 定义段与 19 世纪实例列举；本轮未重新访问。
- 链接: https://en.wikipedia.org/wiki/Statistical_atlas

### S2 — Rendgen, Sandra, ed. History of Information Graphics. Cologne: TASCHEN, 2019.

- 定位: ch05 统计图形章；本轮未持有该书正文，仅登记书目。
