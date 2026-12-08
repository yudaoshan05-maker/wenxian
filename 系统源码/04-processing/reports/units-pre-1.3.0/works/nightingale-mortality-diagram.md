---
title: "军队死亡原因图（Diagram of the Causes of Mortality in the Army in the East）"
name_en: Diagram of the Causes of Mortality in the Army in the East
type: work
sub_type: chart
name_original: Diagram of the Causes of Mortality in the Army in the East
language_original: en
name_zh: 军队死亡原因图
aliases:
  - 南丁格尔玫瑰图
  - Nightingale's coxcomb
  - 极区图
translation_status: provisional
translation_note: 玫瑰图、鸡冠花图是后世俗称；原图题名直译为"东方军队死亡原因图"。
tags:
  - 19世纪
  - 英国
  - 极区图
  - 死亡率
  - 军队卫生
  - 统计图形

sources:
  - citation: 'Nightingale, Florence. Notes on Matters Affecting the Health, Efficiency, and Hospital Administration of the British Army. London: Harrison and Sons, 1858.'
    location: 图示所在原书；本轮未核原书
  - citation: Wikipedia contributors. "Florence Nightingale." Wikipedia.
    url: https://en.wikipedia.org/wiki/Florence_Nightingale
    location: 图示描述与用途；本轮未重新访问
  - citation: 'Rendgen, Sandra, ed. History of Information Graphics. Cologne: TASCHEN, 2019.'
    location: 19 世纪统计图形章的极区图讨论；本轮未持有正文

primary_domain: information-visualization-history-and-theory
secondary_domains: []
primary_dimension: E
secondary_dimensions:
  - B
  - D
primary_theme: E.3
secondary_themes:
  - B.1
  - D.5
role_in_theme: primary_material
topic_memberships: []
hierarchy_scope_note: 挂 E.3 作为一手材料：图形直接编码军队月度死亡原因，服务于卫生干预；其编码形式（极区面积）在 B.1 另有意义，其人道主义修辞在 D.5。

relations:
  - relation_type: created_by
    target: ../../units/persons/florence-nightingale.md
    target_type: person
    note: 图示设计与其报告的统计论证归南丁格尔；铜版/石印制版与印刷由出版方完成，不并入作者。
    evidence: 既有示范材料将"军队死亡原因图"列为南丁格尔的代表性图形工作。
    confidence: medium
    relation_source: inferred
    review_status: needs_review
  - relation_type: visualizes
    target: ../../units/events/crimean-war-sanitary-reform.md
    target_type: event
    note: 图形再现的是克里米亚战争期间英军月度死亡原因构成，而非战役过程本身。
    evidence: 原图题为"东方军队死亡原因"，横跨 1854–1856 年两个年度周期。
    confidence: medium
    relation_source: explicit
    review_status: needs_review

weak_associations:
  - target: ../../units/procedures/wood-engraving.md
    reason: 同属 19 世纪印刷图像生产条件
    confidence: low
    evidence_gap: 该图采用彩色石印，与木口木刻的凸版机制不同；不建立正式关系。

created: 2026-12-07
updated: 2026-12-07
version: 1
confidence: medium
consensus: tentative
source_count: 3
last_verified: 2026-12-07
review_due: 2027-12-07
evidence_status: source_backed
verification_methods:
  - adapted_from_existing_card
verification_level: L1
---

## 描述

《军队死亡原因图》是南丁格尔 1858 年军队卫生报告中附的两幅极区图（polar area diagram），按月呈现克里米亚战争中英军的死亡人数与死因构成。它把"死于疾病而非战伤"这一结论直接画成面积对比，是 19 世纪统计图形用于政策论证的经典案例。[S1–S2]

## 核心内容

**title_original**: Diagram of the Causes of Mortality in the Army in the East.

**creator**: Florence Nightingale（设计与统计论证）；制版印刷由出版方承担。[S1]

**year**: 1858 年随报告印行；所绘数据覆盖 1854 年 4 月至 1856 年 3 月。[S1]

**medium**: 印刷图版（彩色石印，两幅并置）。[S1；材质待原件核对]

**format**: 极区图。12 个等角扇区对应月份，半径长度表示该月死亡人数，因此**面积**而非角度承载数量。[S1]

**collection**: 原书藏于多家研究图书馆；本卡未指定单一馆藏号（待补）。

**visual_features**:
- 三个色块类别：可预防疾病（蓝/青）、战伤（红）、其他原因（黑）。[S1]
- 每个扇区由内向外表示死亡人数累积，颜色分区表示死因占比。
- 两幅图并列，用于比较改革前后两个年度周期。

**what_it_encodes**:
- 自变量：月份（角度位置）与年度周期（两幅图）。
- 因变量：死亡人数（半径/面积）。
- 分类变量：死因（颜色/扇区内的分段）。

**design_claim**: 通过面积对比让读者看到"蓝色（可预防疾病）远大于红色（战伤）"，从而支持卫生改革主张。[S1；此句为对图形意图的研究归纳]

**common_misreading**: 常被后世称为"饼图"或"玫瑰图"。它是极区面积图，**角度相等、半径可变**；若按饼图读角度，会完全误读。[S1]

**circulation**: 该图在后世被大量复制、简化与再设计，成为数据可视化教学的常规案例（研究归纳）。[S2]

## 比较与研究问题

**与饼图比较**：饼图用角度分配整体，极区图用**面积**分配整体；后者允许每扇区独立缩放，因此更适合展示多个时间单位的绝对量对比，也更易被误读为饼图。

**与条形图比较**：同一批月度数据若排成 12 组堆叠条形，比较精度更高，但失去"周期循环 + 面积累积"的视觉冲击。她的选择是修辞优先于精度（研究归纳）。

可追问：读者实际能从图中准确读出多少数值？19 世纪议会议员是否具备这种读图能力？该图的说服力来自数据还是来自形状？

## 在层级体系中的位置

挂 E.3 的 `primary_material`：它是"疾病与死亡如何被计数、被图示、进而被干预"这条链上最直接的一手图形材料。同一张图在 B.1 是极区编码的样本，在 D.5 是苦难量化的修辞样本，但主挂 E.3，避免一图多卡。

## 相关知识元

- [弗洛伦斯·南丁格尔](../../units/persons/florence-nightingale.md)：设计者与统计论证者。
- [克里米亚战争军队卫生改革](../../units/events/crimean-war-sanitary-reform.md)：图形所再现的历史过程。

## 验证状态

- evidence_status: source_backed
- verification_level: L1
- last_verified: 2026-12-07
- 已核范围: 图题、年份、覆盖时段、编码方式（等角变半径）、三类死因、两幅并置结构。
- 范围限制: 未核原书图版，未核色值与原版印刷工艺；"彩色石印"为依据同类出版物推断（待证）；具体死亡数字未录入，避免二手数字污染；"设计意图"属研究归纳。

## 参考文献

### S1 — Nightingale, Florence. *Notes on Matters Affecting the Health, Efficiency, and Hospital Administration of the British Army*. London: Harrison and Sons, 1858.

- 定位: 图示所在原书；本轮未核原书。

### S2 — Wikipedia contributors. "Florence Nightingale." Wikipedia.

- 定位: 图示描述与用途；本轮未重新访问。
- 链接: https://en.wikipedia.org/wiki/Florence_Nightingale

### S3 — Rendgen, Sandra, ed. *History of Information Graphics*. Cologne: TASCHEN, 2019.

- 定位: 19 世纪统计图形章的极区图讨论；本轮未持有正文。
