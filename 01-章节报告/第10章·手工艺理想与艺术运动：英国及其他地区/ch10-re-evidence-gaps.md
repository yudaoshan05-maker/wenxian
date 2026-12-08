# 第 10 章证据判读：裁定与边界发现

> 2026-12-07 · 1.3.18 · 逐小节精读第 10 章后的行级语义判读。
> 判读对象：`ch10-re-review-sheet.txt`（175 卡 / 506 证据行）。
> 引文真实性由 `verify_quotes.py` 在落盘时逐字比对原文（ch10 七批共 506 条引文逐字比对，506 匹配 / 0 不匹配）；
> 本轮判的是**语义对位**：引文是否真的支撑该字段那句陈述。

## 一、裁定分布

- 共 506 行；`supports / confirmed` **413** 行，`partial / pending` **93** 行。
- 有证面边界提示（引文复用、转述、译名、残句、归纳、缺口）的行：**9** 行。
- 落盘文件：`03-knowledge/evidence/_review.yml`（原有 3509 条保留不动）。
- **不做的三件事**：不伪造证据行、不改卡片字段、不把 partial 抬成 confirmed 去凑绿。

## 二、93 条 partial / pending（真实错配，不是数量不足）

| 证据 ID | 问题类型 | 说明 |
|---|---|---|
| `evd-arts-and-crafts-term-001` | 单句证面 | 单句证面。本章明言该术语晚于实作：设计师自 1860 年代已如此工作，名称 1887 年才定；不据此把运动起点提前。 本卡 2 条证据行同出 L33，按最低门槛收，判 partial、留 pending。… |
| `evd-arts-and-crafts-term-002` | 单句证面 | 单句证面。本章明言该术语晚于实作：设计师自 1860 年代已如此工作，名称 1887 年才定；不据此把运动起点提前。 本卡 2 条证据行同出 L33，按最低门槛收，判 partial、留 pending。… |
| `evd-cobden-sanderson-001` | 单句证面 | 单句证面。本章未给生卒年与所属机构；只此一处，未言其装订作品。 本卡 2 条证据行同出 L33，按最低门槛收，判 partial、留 pending。… |
| `evd-cobden-sanderson-002` | 单句证面 | 单句证面。本章未给生卒年与所属机构；只此一处，未言其装订作品。 本卡 2 条证据行同出 L33，按最低门槛收，判 partial、留 pending。… |
| `evd-georgiana-burne-jones-001` | 单句证面 | 单句证面。本章只给亲属关系与工种，未给其独立作品；「少数女性」见 L55 同句，未给人数。 本卡 2 条证据行同出 L55，按最低门槛收，判 partial、留 pending。… |
| `evd-georgiana-burne-jones-002` | 单句证面 | 单句证面。本章只给亲属关系与工种，未给其独立作品；「少数女性」见 L55 同句，未给人数。 本卡 2 条证据行同出 L55，按最低门槛收，判 partial、留 pending。… |
| `evd-warrington-taylor-001` | 单句证面 | 单句证面。本章明记生卒年不详，不补；其任期年限未给。 本卡 2 条证据行同出 L59，按最低门槛收，判 partial、留 pending。… |
| `evd-warrington-taylor-002` | 单句证面 | 单句证面。本章明记生卒年不详，不补；其任期年限未给。 本卡 2 条证据行同出 L59，按最低门槛收，判 partial、留 pending。… |
| `evd-morris-co-001` | 单句证面 | 单句证面。公司名在 L74 被断行为「（Morris &」与 L76 行首「Co.）」，不拼接；本卡取 L74 片段，名称按通行拼法记入 title。 本卡 1 条证据行同出 L74，按最低门槛收，判 partial、留 pending。… |
| `evd-morris-acanthus-001` | 单句证面 | 单句证面。本章未给尺寸、套色数与现藏；只给构图特征。 本卡 2 条证据行同出 L76，按最低门槛收，判 partial、留 pending。… |
| `evd-morris-acanthus-002` | 单句证面 | 单句证面。本章未给尺寸、套色数与现藏；只给构图特征。 本卡 2 条证据行同出 L76，按最低门槛收，判 partial、留 pending。… |
| `evd-morris-evenlode-001` | 单句证面 | 单句证面。本章未给套色与织物规格；只给构图。 本卡 2 条证据行同出 L82，按最低门槛收，判 partial、留 pending。… |
| `evd-morris-evenlode-002` | 单句证面 | 单句证面。本章未给套色与织物规格；只给构图。 本卡 2 条证据行同出 L82，按最低门槛收，判 partial、留 pending。… |
| `evd-william-darcy-001` | 单句证面 | 单句证面。本章未给其身份、企业与住宅名；只作委托关系的一端。 本卡 2 条证据行同出 L84，按最低门槛收，判 partial、留 pending。… |
| `evd-william-darcy-002` | 单句证面 | 单句证面。本章未给其身份、企业与住宅名；只作委托关系的一端。 本卡 2 条证据行同出 L84，按最低门槛收，判 partial、留 pending。… |
| `evd-john-henry-dearle-001` | 单句证面 | 单句证面。本章只此一处，未言其在公司的职位与后任；不据他章外推。 本卡 2 条证据行同出 L84，按最低门槛收，判 partial、留 pending。… |
| `evd-john-henry-dearle-002` | 单句证面 | 单句证面。本章只此一处，未言其在公司的职位与后任；不据他章外推。 本卡 2 条证据行同出 L84，按最低门槛收，判 partial、留 pending。… |
| `evd-george-jack-001` | 单句证面 | 单句证面。本章未给其入公司年份与独立作品；只给设计分工。 本卡 2 条证据行同出 L88，按最低门槛收，判 partial、留 pending。… |
| `evd-george-jack-002` | 单句证面 | 单句证面。本章未给其入公司年份与独立作品；只给设计分工。 本卡 2 条证据行同出 L88，按最低门槛收，判 partial、留 pending。… |
| `evd-news-from-nowhere-001` | 单句证面 | 单句证面。本章未给初刊刊物（连载）与版次；只称「乌托邦小说」。 本卡 2 条证据行同出 L108，按最低门槛收，判 partial、留 pending。… |
| `evd-news-from-nowhere-002` | 单句证面 | 单句证面。本章未给初刊刊物（连载）与版次；只称「乌托邦小说」。 本卡 2 条证据行同出 L108，按最低门槛收，判 partial、留 pending。… |
| `evd-commonweal-001` | 单句证面 | 单句证面。本章未给该刊创办年、主编与发行量；只作发表园地。 本卡 2 条证据行同出 L108，按最低门槛收，判 partial、留 pending。… |
| `evd-commonweal-002` | 单句证面 | 单句证面。本章未给该刊创办年、主编与发行量；只作发表园地。 本卡 2 条证据行同出 L108，按最低门槛收，判 partial、留 pending。… |
| `evd-mackmurdo-people-charter-001` | 单句证面 | 单句证面。本章明言该书未影响其建会行为，本卡不据书名反推其早期主张；1933 年为本章所记年份。 本卡 2 条证据行同出 L118，按最低门槛收，判 partial、留 pending。… |
| `evd-mackmurdo-people-charter-002` | 单句证面 | 单句证面。本章明言该书未影响其建会行为，本卡不据书名反推其早期主张；1933 年为本章所记年份。 本卡 2 条证据行同出 L118，按最低门槛收，判 partial、留 pending。… |
| `evd-century-guild-outsourcing-001` | 单句证面 | 单句证面。本章未给合约形式与分成；「已成立」指非行会自设工场。 本卡 2 条证据行同出 L120，按最低门槛收，判 partial、留 pending。… |
| `evd-century-guild-outsourcing-002` | 单句证面 | 单句证面。本章未给合约形式与分成；「已成立」指非行会自设工场。 本卡 2 条证据行同出 L120，按最低门槛收，判 partial、留 pending。… |
| `evd-wren-city-churches-001` | 单句证面 | 单句证面。本章未给出版者与页数；扉页图 10.05 为书影，不作取证。 本卡 2 条证据行同出 L122，按最低门槛收，判 partial、留 pending。… |
| `evd-wren-city-churches-002` | 单句证面 | 单句证面。本章未给出版者与页数；扉页图 10.05 为书影，不作取证。 本卡 2 条证据行同出 L122，按最低门槛收，判 partial、留 pending。… |
| `evd-rutherford-alcock-001` | 单句证面 | 单句证面。本章未给其任期与著作；「首任」为本章所记，不代考。 本卡 2 条证据行同出 L136，按最低门槛收，判 partial、留 pending。… |
| `evd-rutherford-alcock-002` | 单句证面 | 单句证面。本章未给其任期与著作；「首任」为本章所记，不代考。 本卡 2 条证据行同出 L136，按最低门槛收，判 partial、留 pending。… |
| `evd-william-watt-001` | 单句证面 | 单句证面。本章未给生卒年与厂址；与蒸汽机改良者詹姆斯·瓦特同名不同人，本卡不涉后者。 本卡 2 条证据行同出 L142，按最低门槛收，判 partial、留 pending。… |
| `evd-william-watt-002` | 单句证面 | 单句证面。本章未给生卒年与厂址；与蒸汽机改良者詹姆斯·瓦特同名不同人，本卡不涉后者。 本卡 2 条证据行同出 L142，按最低门槛收，判 partial、留 pending。… |
| `evd-white-house-001` | 单句证面 | 单句证面。本章只给年份与名称，未给地点、材料与现状；不据名称推想其外观。 本卡 2 条证据行同出 L148，按最低门槛收，判 partial、留 pending。… |
| `evd-white-house-002` | 单句证面 | 单句证面。本章只给年份与名称，未给地点、材料与现状；不据名称推想其外观。 本卡 2 条证据行同出 L148，按最低门槛收，判 partial、留 pending。… |
| `evd-frederick-leyland-001` | 单句证面 | 单句证面。本章未给其企业与生卒年；「不满」的具体内容本章未展开。 本卡 2 条证据行同出 L150，按最低门槛收，判 partial、留 pending。… |
| `evd-frederick-leyland-002` | 单句证面 | 单句证面。本章未给其企业与生卒年；「不满」的具体内容本章未展开。 本卡 2 条证据行同出 L150，按最低门槛收，判 partial、留 pending。… |
| `evd-thomas-jekyll-001` | 单句证面 | 单句证面。本章拼作 Tomas（通行 Thomas），照录；未给其生卒年与事务所。同段另有「黎波提/利伯提」混写。 本卡 2 条证据行同出 L150，按最低门槛收，判 partial、留 pending。… |
| `evd-thomas-jekyll-002` | 单句证面 | 单句证面。本章拼作 Tomas（通行 Thomas），照录；未给其生卒年与事务所。同段另有「黎波提/利伯提」混写。 本卡 2 条证据行同出 L150，按最低门槛收，判 partial、留 pending。… |
| `evd-day-pattern-manuals-001` | 单句证面 | 单句证面。本章把三部并称，本卡合记；未给各书出版社与版次。 本卡 2 条证据行同出 L154，按最低门槛收，判 partial、留 pending。… |
| `evd-day-pattern-manuals-002` | 单句证面 | 单句证面。本章把三部并称，本卡合记；未给各书出版社与版次。 本卡 2 条证据行同出 L154，按最低门槛收，判 partial、留 pending。… |
| `evd-william-james-linton-001` | 单句证面 | 单句证面。本章未给其生卒年与作坊地点；只作克兰师承的一端。 本卡 2 条证据行同出 L162，按最低门槛收，判 partial、留 pending。… |
| `evd-william-james-linton-002` | 单句证面 | 单句证面。本章未给其生卒年与作坊地点；只作克兰师承的一端。 本卡 2 条证据行同出 L162，按最低门槛收，判 partial、留 pending。… |
| `evd-kuniyoshi-yoshiwara-sparrows-001` | 单句证面 | 单句证面。本章未给该图刊行年与版元；只作风格比对的例子。 本卡 2 条证据行同出 L162，按最低门槛收，判 partial、留 pending。… |
| `evd-kuniyoshi-yoshiwara-sparrows-002` | 单句证面 | 单句证面。本章未给该图刊行年与版元；只作风格比对的例子。 本卡 2 条证据行同出 L162，按最低门槛收，判 partial、留 pending。… |
| `evd-greenaway-birthday-book-001` | 单句证面 | 单句证面。本章未给出版年与出版者；彩图 34 为书影，不作取证。 本卡 2 条证据行同出 L164，按最低门槛收，判 partial、留 pending。… |
| `evd-greenaway-birthday-book-002` | 单句证面 | 单句证面。本章未给出版年与出版者；彩图 34 为书影，不作取证。 本卡 2 条证据行同出 L164，按最低门槛收，判 partial、留 pending。… |
| `evd-randolph-caldecott-001` | 单句证面 | 单句证面。本章只此一名，未给作品；不据外事补述。 本卡 2 条证据行同出 L164，按最低门槛收，判 partial、留 pending。… |
| `evd-randolph-caldecott-002` | 单句证面 | 单句证面。本章只此一名，未给作品；不据外事补述。 本卡 2 条证据行同出 L164，按最低门槛收，判 partial、留 pending。… |
| `evd-purple-decade-001` | 单句证面 | 单句证面。本章以「有时被称作」引出，未给该命名的出处；与比亚兹莱生年（1872）并置，不据此把他算作该十年的产物。 本卡 2 条证据行同出 L166，按最低门槛收，判 partial、留 pending。… |
| `evd-purple-decade-002` | 单句证面 | 单句证面。本章以「有时被称作」引出，未给该命名的出处；与比亚兹莱生年（1872）并置，不据此把他算作该十年的产物。 本卡 2 条证据行同出 L166，按最低门槛收，判 partial、留 pending。… |
| `evd-beardsley-rape-of-the-lock-001` | 单句证面 | 单句证面。本章未给出版者；只给年代与知识面。 本卡 2 条证据行同出 L172，按最低门槛收，判 partial、留 pending。… |
| `evd-beardsley-rape-of-the-lock-002` | 单句证面 | 单句证面。本章未给出版者；只给年代与知识面。 本卡 2 条证据行同出 L172，按最低门槛收，判 partial、留 pending。… |
| `evd-under-the-hill-001` | 单句证面 | 单句证面。本章只给「未完成」与性质，未给篇制与刊行情况；「色情小说」为本章用语。 本卡 2 条证据行同出 L172，按最低门槛收，判 partial、留 pending。… |
| `evd-under-the-hill-002` | 单句证面 | 单句证面。本章只给「未完成」与性质，未给篇制与刊行情况；「色情小说」为本章用语。 本卡 2 条证据行同出 L172，按最低门槛收，判 partial、留 pending。… |
| `evd-savoy-magazine-001` | 单句证面 | 单句证面。L177 处于图注之后，与 L172 的句子分属两段，本卡只取 L177 行内片段，不跨段拼合。 本卡 2 条证据行同出 L177，按最低门槛收，判 partial、留 pending。… |
| `evd-savoy-magazine-002` | 单句证面 | 单句证面。L177 处于图注之后，与 L172 的句子分属两段，本卡只取 L177 行内片段，不跨段拼合。 本卡 2 条证据行同出 L177，按最低门槛收，判 partial、留 pending。… |
| `evd-the-fifteen-001` | 单句证面 | 单句证面。本章未给成员名单、存续年与「第十五」得名之由；不据数字推想人数。 本卡 2 条证据行同出 L181，按最低门槛收，判 partial、留 pending。… |
| `evd-the-fifteen-002` | 单句证面 | 单句证面。本章未给成员名单、存续年与「第十五」得名之由；不据数字推想人数。 本卡 2 条证据行同出 L181，按最低门槛收，判 partial、留 pending。… |
| `evd-perrycroft-house-001` | 单句证面 | 单句证面。本章只给名称与其风格影响，未给年份、地点与图纸；不补。 本卡 2 条证据行同出 L191，按最低门槛收，判 partial、留 pending。… |
| `evd-perrycroft-house-002` | 单句证面 | 单句证面。本章只给名称与其风格影响，未给年份、地点与图纸；不补。 本卡 2 条证据行同出 L191，按最低门槛收，判 partial、留 pending。… |
| `evd-charles-rennie-mackintosh-001` | 单句证面 | 单句证面。本章未给生卒年与代表作；只作影响的受方。 本卡 2 条证据行同出 L191，按最低门槛收，判 partial、留 pending。… |
| `evd-charles-rennie-mackintosh-002` | 单句证面 | 单句证面。本章未给生卒年与代表作；只作影响的受方。 本卡 2 条证据行同出 L191，按最低门槛收，判 partial、留 pending。… |
| `evd-ashbee-guild-ornament-001` | 单句证面 | 单句证面。本章未给具体器物与工艺步骤；图 10.08 为书影，不作取证。 本卡 2 条证据行同出 L197，按最低门槛收，判 partial、留 pending。… |
| `evd-ashbee-guild-ornament-002` | 单句证面 | 单句证面。本章未给具体器物与工艺步骤；图 10.08 为书影，不作取证。 本卡 2 条证据行同出 L197，按最低门槛收，判 partial、留 pending。… |
| `evd-ashbee-revived-lead-glaze-001` | 单句证面 | 单句证面。本章未给铅釉的配方与工序；「恢复」指技艺重新施行，本章未言规模。 本卡 2 条证据行同出 L201，按最低门槛收，判 partial、留 pending。… |
| `evd-ashbee-revived-lead-glaze-002` | 单句证面 | 单句证面。本章未给铅釉的配方与工序；「恢复」指技艺重新施行，本章未言规模。 本卡 2 条证据行同出 L201，按最低门槛收，判 partial、留 pending。… |
| `evd-arthur-silver-001` | 单句证面 | 单句证面。本章未给其设计与学徒背景；只作供货关系一端。 本卡 2 条证据行同出 L236，按最低门槛收，判 partial、留 pending。… |
| `evd-arthur-silver-002` | 单句证面 | 单句证面。本章未给其设计与学徒背景；只作供货关系一端。 本卡 2 条证据行同出 L236，按最低门槛收，判 partial、留 pending。… |
| `evd-jessie-marion-king-001` | 单句证面 | 单句证面。本章作「苏格兰艺术学院」，未给校名原文；不代改。 本卡 2 条证据行同出 L242，按最低门槛收，判 partial、留 pending。… |
| `evd-jessie-marion-king-002` | 单句证面 | 单句证面。本章作「苏格兰艺术学院」，未给校名原文；不代改。 本卡 2 条证据行同出 L242，按最低门槛收，判 partial、留 pending。… |
| `evd-eleanor-fortescue-brickdale-001` | 单句证面 | 单句证面。本章姓名用全角破折号「—」，通行作连字符；照录；未给其作品目录。 本卡 2 条证据行同出 L242，按最低门槛收，判 partial、留 pending。… |
| `evd-eleanor-fortescue-brickdale-002` | 单句证面 | 单句证面。本章姓名用全角破折号「—」，通行作连字符；照录；未给其作品目录。 本卡 2 条证据行同出 L242，按最低门槛收，判 partial、留 pending。… |
| `evd-mary-byfield-001` | 单句证面 | 单句证面。本章拼作 Byfeld（通行 Byfield），照录；未给其为哪家厂刻字。 本卡 2 条证据行同出 L258，按最低门槛收，判 partial、留 pending。… |
| `evd-mary-byfield-002` | 单句证面 | 单句证面。本章拼作 Byfeld（通行 Byfield），照录；未给其为哪家厂刻字。 本卡 2 条证据行同出 L258，按最低门槛收，判 partial、留 pending。… |
| `evd-story-of-glittering-plain-001` | 单句证面 | 单句证面。L282—L312 为该书的书影 OCR（英文正文），不作取证；图 10.13 为书影。 本卡 2 条证据行同出 L272，按最低门槛收，判 partial、留 pending。… |
| `evd-story-of-glittering-plain-002` | 单句证面 | 单句证面。L282—L312 为该书的书影 OCR（英文正文），不作取证；图 10.13 为书影。 本卡 2 条证据行同出 L272，按最低门槛收，判 partial、留 pending。… |
| `evd-eragny-press-001` | 单句证面 | 单句证面。本章未给书目与停办年；「厄哈格尼」为法国地名式厂名，本章未释。 本卡 2 条证据行同出 L313，按最低门槛收，判 partial、留 pending。… |
| `evd-eragny-press-002` | 单句证面 | 单句证面。本章未给书目与停办年；「厄哈格尼」为法国地名式厂名，本章未释。 本卡 2 条证据行同出 L313，按最低门槛收，判 partial、留 pending。… |
| `evd-anna-simons-001` | 单句证面 | 单句证面。本章未给其在德任教机构；只给传播方向。 本卡 2 条证据行同出 L319，按最低门槛收，判 partial、留 pending。… |
| `evd-anna-simons-002` | 单句证面 | 单句证面。本章未给其在德任教机构；只给传播方向。 本卡 2 条证据行同出 L319，按最低门槛收，判 partial、留 pending。… |
| `evd-crane-claims-of-decorative-art-001` | 单句证面 | 单句证面。本章未给出版者与版次；只作著作年表一项。 本卡 2 条证据行同出 L321，按最低门槛收，判 partial、留 pending。… |
| `evd-crane-claims-of-decorative-art-002` | 单句证面 | 单句证面。本章未给出版者与版次；只作著作年表一项。 本卡 2 条证据行同出 L321，按最低门槛收，判 partial、留 pending。… |
| `evd-crane-bases-of-design-001` | 单句证面 | 单句证面。本章未给演讲场合与出版者；「演讲集」为本章所记体裁。 本卡 2 条证据行同出 L321，按最低门槛收，判 partial、留 pending。… |
| `evd-crane-bases-of-design-002` | 单句证面 | 单句证面。本章未给演讲场合与出版者；「演讲集」为本章所记体裁。 本卡 2 条证据行同出 L321，按最低门槛收，判 partial、留 pending。… |
| `evd-crane-line-and-form-001` | 单句证面 | 单句证面。本章未给出版者与图版数；「详细版」指其课程讲义。 本卡 2 条证据行同出 L321，按最低门槛收，判 partial、留 pending。… |
| `evd-crane-line-and-form-002` | 单句证面 | 单句证面。本章未给出版者与图版数；「详细版」指其课程讲义。 本卡 2 条证据行同出 L321，按最低门槛收，判 partial、留 pending。… |
| `evd-charles-holme-001` | 单句证面 | 单句证面。本章只给推动一事，未给其商号与收藏；两字段为本卡全部可取。 本卡 2 条证据行同出 L329，按最低门槛收，判 partial、留 pending。… |
| `evd-charles-holme-002` | 单句证面 | 单句证面。本章只给推动一事，未给其商号与收藏；两字段为本卡全部可取。 本卡 2 条证据行同出 L329，按最低门槛收，判 partial、留 pending。… |
| `evd-brussels-exhibition-1891-001` | 单句证面 | 单句证面。本章未给展期、场馆与展品数；「自由美学」原文仅作中文引号内短语，未给法文原名。 本卡 2 条证据行同出 L331，按最低门槛收，判 partial、留 pending。… |
| `evd-brussels-exhibition-1891-002` | 单句证面 | 单句证面。本章未给展期、场馆与展品数；「自由美学」原文仅作中文引号内短语，未给法文原名。 本卡 2 条证据行同出 L331，按最低门槛收，判 partial、留 pending。… |
| `evd-association-pour-lart-001` | 单句证面 | 单句证面。本章只给激发的因果，未给成立年、地点与成员；两字段为本卡全部可取。 本卡 2 条证据行同出 L331，按最低门槛收，判 partial、留 pending。… |
| `evd-association-pour-lart-002` | 单句证面 | 单句证面。本章只给激发的因果，未给成立年、地点与成员；两字段为本卡全部可取。 本卡 2 条证据行同出 L331，按最低门槛收，判 partial、留 pending。… |

这 93 张卡因「整卡取最低」仍判 `unverified`，是正确的拦截，不是脚本故障。

## 三、字段—证据缺口（只报不改）


### 3A 整字段无证据行（0 处，机械检出 + 逐卡自查）



| 章节 | 卡片 | 无证据行的字段 |
|---|---|---|

### 3B 全集：字段内未覆盖的论断（11 条）

下列对象在本章有可指称的原文，但因旧卡已占用同一句、或只有并列提名、或谓词表无相应边，本轮未建卡或未立边，只登记不改。

| 卡片 | 字段 | 缺证据行覆盖的论断 | 原文位置 |
|---|---|---|---|
| `henry-cole` | `person` | L5 的科尔推动与 L59 的博物馆委托，对象已被旧卡占用，本章只作语境引用，不重立、不重复取证 | S1 L5 |
| `south-kensington-museum` | `institution` | L5/L59 的馆藏扩充与绿色餐厅委托，对象已在旧卡 institutions/south-kensington-museum，本章不另立 | S1 L5 |
| `christopher-dresser` | `person` | L120、L152、L242 三次提名，均作比较项或供货名单；旧卡已立于 persons/christopher-dresser，本章不另立 | S1 L120 |
| `malory-morte-darthur` | `publication` | L168 的《亚瑟王之死》文本卡已由第 6 章立于 publications/malory-morte-darthur；本章改以 1893 年登特版插图本 work 卡收，不重复立文本卡 | S1 L168 |
| `jane-morris` | `person` | L45「莫里斯和他的新婚妻子珍妮」只此一现，无独立陈述，未立卡 | S1 L45 |
| `edward-carpenter` | `person` | L201 只作受邀讲演者提名，无关于其人的陈述，未立卡 | S1 L201 |
| `charles-henry-st-john-hornsby` | `person` | L280 给姓名与生卒，但全章只此一句；按单句门槛未单独立卡，其名留在 ashendene-press 卡内 | S1 L280 |
| `morris-co-rename` | `institution` | L74「商会被更名为『莫里斯公司』」为同一实体改名，predicates.yml 无 institution→institution 改名谓词，未立边 | S1 L74 |
| `century-guild-suppliers` | `institution` | L120 明列杰弗里、辛普森－古德里、柯林斯－洛克三家制造商，谓词表无「供货/代工」边，只作卡内字段 | S1 L120 |
| `muthesius-werkbund` | `institution` | L333 句子在「1907年的建立中」处被图 10.16 截断，穆特修斯与联盟的具体关系未续出，不补立边 | S1 L333 |
| `hobby-horse-editors` | `publication` | L249 编者为马克穆多与霍恩，谓词表无「编者」边，只作卡内字段 | S1 L249 |

## 四、判读后的状态口径

- `status.py` 只消费 `_review.yml`；`_claim_reviews.jsonl` 当前为空、不参与派生。
- 派生规则：一张卡**所有**证据行都 `reviewed + confirmed + supports` 才升 `source_backed`；
  任一行 pending 即整卡 `unverified`（`low`）。
- 全库 Margolin 中译本属同一 `independence_group`，上限为 `source_backed`，不外推独立多源。
- 
