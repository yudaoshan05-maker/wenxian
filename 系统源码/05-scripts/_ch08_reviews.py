# -*- coding: utf-8 -*-
"""第 8 章证据行级判读裁定（2026-12-07 · 1.3.14）。

逐行审阅 04-processing/reports/ch08-review-sheet.txt（1282 行 / 108 卡 / 479 证据行）。
口径沿用 1.3.11–1.3.13：引文逐字性已由 verify_quotes.py 全量核对；本轮判的是
语义对位。字段值逐字成立 → supports/confirmed；断行残句缺主语/宾语、或对象错配
→ partial/pending。不伪造证据行、不改卡片字段、不把 partial 抬成 confirmed。
"""

# --- 真实错配：断行残句或证面不足 -------------------------------------------
SPECIAL = {
    "evd-warren-shoe-polish-ad-002": (
        "partial", "pending",
        "断行残句，缺宾语。L376 末「沃伦邀请以画讽刺漫画和为查」与 L383 续文被"
        "跨书影断句切开。按 ch06/ch07 边界不拼接复原，本行只取 L376 行内"
        "「沃伦邀请以画讽刺漫画和为查」，句中没有受邀者姓名与完整动作，creator"
        " 在本卡未证成。判 partial、留 pending；缺口另登记进 GAPS。"),
    "evd-robert-thorne-002": (
        "partial", "pending",
        "断行残句，缺字。L391 行末为「在1803年发」，后文「明」字被书影隔开，"
        "按原文照录不补字。contribution_scope 所要求的「发明粗黑体」这一动作在本行"
        "并不完整，判 partial、留 pending；L406 只给索罗古德购买版权，不能替本行补证。"),
    "evd-vincent-figgins-004": (
        "partial", "pending",
        "断行残句，缺主语。L408 的「1815年的样本书中首次出现」承前文而来，"
        "本行内没有费金斯姓名，representative_works 要求的作品归属在本行不完整。"
        "与同一行的 term 类「埃及体」卡不同，本卡是 person，不借他卡证据充数。"
        "判 partial、留 pending。"),
    "evd-pompadour-003": (
        "partial", "pending",
        "断行残句。L507 引文止于「一些法国举足轻重的艺术家」，真正谓语"
        "「都曾受邀加入这家企业」在行内后段但被艺术家名单隔开；按不跨断行拼接的"
        "边界只取此片段。contribution_scope 所要求的「引荐艺术家加入企业」在本行"
        "只证到前半，判 partial、留 pending；塞佛尔卡 L507 的长行不替本卡补证。"),
    "evd-russian-samovar-005": (
        "partial", "pending",
        "断行残句，第二位作者姓名不全。L597 引文止于「纳扎尔·费奥多罗维奇」，"
        "其西文名与生卒年在下一段括号中，本行没有；且「是俄罗斯记载最早的俄式茶壶"
        "制造商」在本行后部而非本片段。creator 字段要求的两位制作者身份未被本行"
        "完整证成，判 partial、留 pending；本章明言二人「并不是这一器物的发明者」，"
        "不另造发明权关系。"),
    "evd-quantitative-graphics-statistics-005": (
        "partial", "pending",
        "断行残句，缺谓语。L706 引文「对于威廉·普莱费尔统计制图法的精辟见解」"
        "只是名词短语，未说明该见解载于本文还是仅由本文作者提出；"
        "「呈现在…一文中」位于行内后段，按不跨片段拼接的边界不合并。"
        "contents 字段在本行未完整证成，判 partial、留 pending。"),
}

# --- 有证面边界但仍 confirmed：字段归类偏宽、转述、残句但信息完整 -------------
HINTS = {
    "evd-boulton-watt-partnership-004": "publishing_roles 在此宽义记商业化角色，原文只说改良和销售，未出现出版。",
    "evd-etruria-factory-004": "active_period 在此宽义记名称所含新古典主义典故，非建厂年代；建厂年本章未给。",
    "evd-etruria-factory-005": "publishing_roles 在此宽义记营销野心；订单装配寄送由 wedgwood-showroom-catalogue 卡取证，本卡不重复引文。",
    "evd-wedgwood-showroom-catalogue-003": "outputs 记该流程所避免的库存形态，非产出物。",
    "evd-wedgwood-showroom-catalogue-004": "quality_checks 记竞争策略（公关/质量/生产/分销），非质量检验记录。",
    "evd-boulton-fothergill-firm-005": "publishing_roles 记产品线扩张与品位定位，非出版活动。",
    "evd-john-houghton-003": "associated_institutions 记其面向的商人与出版商群体，非任职机构。",
    "evd-lithography-005": "quality_checks 记与凹版的对照，非本工艺质检步骤。",
    "evd-mccormick-reaper-005": "collection 记使用效果（扩大种植面积），非馆藏。",
    "evd-baldwin-locomotive-works-002": "location 记行业位置（美国机车制造业翘楚），非地理坐标。",
    "evd-clermont-005": "format 记后续大型客船内饰趋势，不是克莱蒙特号本船的描述。",
    "evd-sevres-porcelain-factory-004": "「很可能模仿」是本章推测，confirmed 只表示引文与字段对位，不外推工厂史因果。",
    "evd-industrial-revolution-005": "critique 记低工资/机器/质量做法的后果，非对工业革命整体否定。",
    "evd-great-britain-ship-001": "「两项变革」与「首次」按本章措辞照录，不作技术史核定。",
    "evd-american-system-of-manufacture-002": "definition 引文为「被称为」句的一部分，术语命名时间按原文照录。",
    "evd-dancing-hours-004": "medium 引文只重复作品题名，不提供材质；该字段在本卡证面不足。",
}

# --- 字段—证据缺口：字段内论断未被任何行覆盖，或字段名与证面不相称 -------------
GAPS = [
    ("industrial-revolution", "evolution", "「最终传向了世界各地」只写在 desc，未落证据行", "S1 L5"),
    ("thomas-newcomen", "associated_institutions", "抽水机安装地点或所属机构本章未给", "S1 L13"),
    ("jenny-spinning-machine", "collection", "本章未给馆藏，字段按每字段一行原则未设", "S1 L15"),
    ("richard-trevithick", "education", "「几乎不识字」是教育状态，未给学校经历", "S1 L23"),
    ("george-stephenson", "nationality", "本章未给国籍字段，未造", "S1 L31"),
    ("isambard-brunel", "nationality", "本章未给国籍字段，未造", "S1 L39/L41"),
    ("clifton-suspension-bridge", "built_when", "本章未给建造年代，字段留空", "S1 L45"),
    ("neo-classicism", "narrower_terms", "亚当/肯特变体只在正文叙述，未作下位术语建卡", "S1 L55/L57"),
    ("robert-adam", "birthplace", "本章未给出生地，字段留空", "S1 L55/L57"),
    ("chinoiserie", "broader_terms", "与哥特式风格的类比已记 related_terms，未另建上位卡", "S1 L63"),
    ("thomas-chippendale", "associated_institutions", "工坊名本章未给，人物卡不造机构", "S1 L69"),
    ("ormolu-gilding", "constraints", "汞毒性、工时等约束本章未给", "S1 L75"),
    ("josiah-wedgwood", "nationality", "本章未给国籍字段，未造", "S1 L85-L101"),
    ("queens-ware", "year", "米色陶器得名年代本章未给", "S1 L89"),
    ("john-flaxman", "birthplace", "本章未给出生地，字段留空", "S1 L95"),
    ("william-caslon", "birth_death", "本章只给 1720/1722/1734 活动年，未给生卒年", "S1 L107/L109"),
    ("caslon-type", "broader_terms", "「古体字」上位术语已记 definition，未另建卡", "S1 L107"),
    ("john-baskerville", "birth_death", "本章未给生卒年", "S1 L107/L111"),
    ("baskerville-virgil-1757", "publisher", "出版社本章未给", "S1 L111"),
    ("thomas-bewick", "nationality", "本章只给「来自纽卡斯尔」，未给国籍字段", "S1 L115"),
    ("white-line-wood-engraving", "constraints", "刀法限制与木板尺寸本章未给", "S1 L344"),
    ("history-british-birds", "publisher", "出版社本章未给", "S1 L364"),
    ("john-houghton", "birth_death", "本章明言生卒年不详，照录不补", "S1 L368"),
    ("daily-courant", "publisher", "创办人本章未给", "S1 L368"),
    ("london-times", "editor", "发行人本章未给", "S1 L368/L489"),
    ("warren-shoe-polish-ad", "creator", "断行残句缺主语，已判 partial", "S1 L376/L383"),
    ("george-cruikshank", "nationality", "本章未给国籍字段，未造", "S1 L383"),
    ("william-hogarth", "birthplace", "本章未给出生地", "S1 L387"),
    ("rakes-progress", "collection", "本章未给馆藏", "S1 L387"),
    ("thomas-cotterell", "birthplace", "本章未给出生地", "S1 L389"),
    ("fat-face", "creator", "「一般观点认为」是归属判断，本卡只证字体特征与公开使用", "S1 L391/L406"),
    ("robert-thorne", "contribution_scope", "「在1803年发」缺字，已判 partial", "S1 L391"),
    ("egyptian-type", "creator", "命名由1815年样本书首现，未给具体设计者", "S1 L408"),
    ("vincent-figgins", "representative_works", "断行残句缺主语，已判 partial", "S1 L408"),
    ("sans-serif", "creator", "多源并行，本章未把发明权归于一人", "S1 L464"),
    ("grotesques", "scope_note", "命名延续到20世纪是本章说法，未给文献链", "S1 L464"),
    ("tuscan", "visual_features", "未给图版细节，图注排除取证", "S1 L466"),
    ("poster-layout", "materials_used", "纸张/油墨本章未给", "S1 L468/L470"),
    ("joseph-priestley", "representative_works", "时间线图实物本章未给图版", "S1 L474"),
    ("priestley-timeline", "collection", "本章未给馆藏", "S1 L474"),
    ("william-playfair", "nationality", "本章未给国籍字段，未造", "S1 L476/L481"),
    ("commercial-and-political-atlas", "publisher", "出版社本章未给", "S1 L476/L481"),
    ("bar-chart", "creator", "已由普莱费尔人物卡承接，术语卡不重复立人", "S1 L476"),
    ("statistical-breviary", "publisher", "出版社本章未给", "S1 L481"),
    ("stanhope-press", "material", "除铸铁零件外材料未给", "S1 L487"),
    ("koenig-press", "collection", "本章未给馆藏", "S1 L489"),
    ("papier-mache-stereotyping", "materials_used", "纸胶配比本章未给", "S1 L491"),
    ("four-cylinder-steam-press", "medium", "机器材质本章未给", "S1 L491"),
    ("lithography", "materials_used", "石板种类与油墨配方本章未给", "S1 L493/L495"),
    ("alois-senefelder", "birthplace", "本章未给出生地", "S1 L493"),
    ("chromolithography", "creator", "本章只说「其他人」，未点名", "S1 L493"),
    ("sevres-porcelain-factory", "parent_institution", "「皇家制造工厂」已记 active_period，未另建王室机构卡", "S1 L505"),
    ("pompadour", "contribution_scope", "断行残句，已判 partial", "S1 L507"),
    ("louis-xv-roccoco-furniture", "evolution", "转向原因并列两项，未作单因定论", "S1 L511"),
    ("cugnot-steam-tricycle", "collection", "本章未给馆藏", "S1 L521"),
    ("marc-seguin", "nationality", "本章未给国籍字段，未造", "S1 L523"),
    ("louis-luce", "representative_works", "书名跨断行只取行内片段", "S1 L533"),
    ("fournier-le-jeune", "nationality", "本章未给国籍字段，未造", "S1 L539"),
    ("fournier-manuel-typographique", "publisher", "出版社本章未给", "S1 L539"),
    ("didot-family", "marriage_alliances", "本章未给婚姻联盟，字段留空", "S1 L545/L547"),
    ("point-system", "inventor", "改良者已由迪多人物/家族卡承接，术语卡不重复", "S1 L545"),
    ("braille", "inventor", "发明人已由 L555 叙述但本章未单建 person 卡（<3 字段门槛）", "S1 L555"),
    ("biedermeier", "geographic_range", "德国北部/南部产地只作泛称，未建 place 卡", "S1 L563"),
    ("danhauser-factory", "duration", "停业年代本章未给", "S1 L565"),
    ("walbaum-type", "collection", "字样实物本章未给", "S1 L569"),
    ("giambattista-bodoni", "birthplace", "本章未给出生地", "S1 L575"),
    ("bodoni-type", "collection", "铅字实物本章未给", "S1 L577"),
    ("bodoni-manual-typographique", "publisher", "出版社本章未给", "S1 L577"),
    ("peter-the-great", "birthplace", "本章未给出生地", "S1 L584/L605"),
    ("russian-porcelain-factory", "founding_year", "1708 失败与 1749 成功两说照录，不合并", "S1 L588"),
    ("guriev-service", "collection", "本章未给馆藏", "S1 L590"),
    ("russian-samovar", "creator", "断行残句，已判 partial", "S1 L597"),
    ("vedomosti", "editor", "编辑即彼得大帝，已记 editor 字段", "S1 L603"),
    ("civil-alphabet", "date", "1700 年已写 scope_note 的相邻行，本卡未重复取证", "S1 L601"),
    ("eli-whitney", "associated_institutions", "耶鲁大学已记 education，未另建机构卡", "S1 L623"),
    ("cotton-gin", "collection", "本章未给馆藏", "S1 L625"),
    ("american-system-of-manufacture", "inventor", "克莱命名已记 scope_note，未立人物卡", "S1 L635"),
    ("cyrus-mccormick", "birthplace", "本章未给出生地", "S1 L643"),
    ("mccormick-reaper", "collection", "字段宽义记使用效果，非馆藏", "S1 L645"),
    ("john-bull-locomotive", "collection", "本章未给馆藏", "S1 L653"),
    ("baldwin-locomotive-works", "active_period", "成立年份本章未给", "S1 L653"),
    ("robert-fulton", "nationality", "本章未给国籍字段，未造", "S1 L657"),
    ("clermont", "format", "字段宽义记后续客船趋势，非本船描述", "S1 L657/L663"),
    ("wood-type", "inventor", "本章明言木刻活字本身不是创新，不立发明人卡", "S1 L682/L692"),
    ("history-industrial-design-vol1", "publisher", "本章未给出版社", "S1 L702"),
    ("social-history-engineering", "publisher", "本章未给出版社", "S1 L702"),
    ("birth-consumer-society", "publisher", "本章未给出版社", "S1 L704"),
    ("history-graphic-design", "publisher", "本章未给出版社", "S1 L704"),
    ("quantitative-graphics-statistics", "contents", "断行残句，已判 partial", "S1 L706/L790"),
]

SPECIAL_KIND = {
    "evd-warren-shoe-polish-ad-002": "断行残句：creator 缺主语",
    "evd-robert-thorne-002": "断行残句：贡献动作缺字",
    "evd-vincent-figgins-004": "断行残句：representative_works 缺主语",
    "evd-pompadour-003": "断行残句：引荐动作不完整",
    "evd-russian-samovar-005": "断行残句：第二位作者姓名不全",
    "evd-quantitative-graphics-statistics-005": "断行残句：contents 缺谓语",
}

REPORT = {
    "sheet": "ch08-review-sheet.txt（1282 行 / 108 卡 / 479 证据行）",
    "quote_note": "ch08 十一批共 479 条引文逐字比对，479 匹配 / 0 不匹配",
    "section_intro":
        "字段里写有明确论断、但本卡没有证据行覆盖，或字段名与证面明显不相称的位置。"
        "这些**不是**可以靠再填一条判读补上的，而是本轮取证时就没有落行；\n"
        "按手册「不删只标」登记，供下一轮回到原文补证或收窄字段措辞。",
    "gap_intro":
        "包含 6 条已判 partial/pending 的断行残句位置，以及字段名与证面不相称"
        "（或字段要求的信息根本未落行）但仍判 confirmed 的位置；\n"
        "后者按 1.3.11 已确立的口径只标注、不降格，判读 note 里已逐条写明证面边界。",
    "field_empty_note":
        "本轮 108 张卡落盘时按「每字段至少一条逐字证据行」收紧，机械检出"
        "**整字段无证据行 0 处**；下表为空表不是漏检。第三节 3B 的条目"
        "是逐行语义审读发现的证面缺口与字段归类错配，与 3A 不同类，不混算。",
    "gap_section_title": "3B 全集：证面缺口与字段错配",
    "gap_column_head": "缺证据行覆盖 / 证面不成立之处",
    "status_note":
        "历史章节未判读行仍属既有欠账，本轮未代判；`--semantic` 当前由"
        "「准入未裁定 41 张历史卡」驱动，口径见 08-quality.md。",
    "extra": [
        "## 五、本轮专属边界（ch08）",
        "",
        "- 原始 OCR 照录：图 8.01–8.25 的图片链接、图注与版权行，以及卡斯隆字体样张"
        "（L117–L340）、维吉尔扉页（L346–L360）、伦敦剧院传单（L410–L458）、"
        "「Ho for Kansas」传单（L675–L677）、木刻活字样本说明（L686）等书影 OCR，"
        "一律排除取证；不据其辨认书名、年代或作者。",
        "- 书影造成的跨行断句不拼接复原：L105→L342、L376→L383、L391→L406、"
        "L533→L535、L612→L619、L684→L692、L673→L682；L704→L706 的字段名"
        "跨行亦只取各自行内片段。",
        "- 书目区（L698–L796）不是书影，可建 `publication` 文献卡；但只建 5 张"
        "≥3 字段者，其余书目行按 hold 留痕。正文与目录的著者拼写不一致"
        "（Beringer/Beniger、McCormicj 等）按各自原文照录，不统一改写。",
        "- 本章只建 1 张 `concept` 卡（工业革命）与 1 张 `family` 卡（迪多家族）；"
        "泛称「中产阶级」「工匠」「土著人」不作可指称端点。",
        "- 108 张新卡只用 `type-rules.yml` 受控字段组，**零新增扩展字段键**；"
        "1.3.11 遗留的 10 个扩展键归并方向仍待裁定，本轮未动。",
        "- 待用户裁定项（本轮一律未动）：`work.transport` 是否转正、10 个扩展键"
        "归并方向、三类同义键是否一次性归并、`LAYER_VIOLATIONS` 旧表与受控字段表"
        "是否统一口径。",
    ],
}
