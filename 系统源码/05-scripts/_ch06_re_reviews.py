# -*- coding: utf-8 -*-
"""第 6 章重读证据行级判读裁定（2026-12-07 · 1.3.16）。

逐行审阅 ch06 重读十一批（205 卡 / 393 证据行）后的人工语义裁定。
引文逐字性由 verify_quotes.py 全量核对（393 匹配 / 0 不匹配）；
本文件判第二件事：**字段与证面的对位**。

口径
----
- 多证据卡：字段值逐字取自本章原句，引文即其出处 → supports / confirmed；
  note 由 apply_reviews.py 按「行号 + 引文 + 字段」生成。
- 单证据卡：本章对该对象只有 1 句可引，按最低门槛收，判 partial / pending；
  待他章或他源补证再升格，不把 1 句当充分证面（53 张卡，见 SPECIAL）。
- 旧卡已占用的句子不重复取证；被占对象与半句材料登记进 GAPS，只报不改。
- 原始 OCR 的书影页（L212—294、L318—358、L364—411、L429—509、L519—552、
  L567—571、L698—704）不是正文，一律排除取证；不跨图注断句拼接复原。
- 原文疑误（如 L617「穆罕默德二世（1453—1481年）」、L583「康望」、L564
  「Le Mort d'Arthur」）照录不改，逐条记进 HINTS，不代为订正。
"""

SPECIAL = {
    "evd-francis-bacon-001": (
        "partial", "pending",
        '单句证面。本章只给姓名、国别、身份与生卒年；其「重视观察自然」一语的引文已被既有 bacon-mechanical-arts 卡占用，本卡不重复取证，故仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 生卒年取自同句括注；其「重视观察自然」一语的取证归既有 bacon-mechanical-arts 卡，本卡只记人物条目。'),
    "evd-consumer-class-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给阶级构成、收入与消费品种类；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-giorgio-vasari-001": (
        "partial", "pending",
        '单句证面。本章只此一处提名，未及其《名人传》等著作；其论素描的具体表述已被既有 disegno-concept 卡占用，故仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-ottoman-armour-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给编缀方式、重量与存世实例；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 原文作「刀柄由骨骼或象牙制造」，此处「骨骼」当指骨料；照录不改。'),
    "evd-great-turkish-bombard-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给口径、铸法与现藏；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 英制与公制换算均照原文转录（27 英尺／约 8.23 米、1,000 磅／约 454 公斤），未复核换算精度。'),
    "evd-naval-engineers-school-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给校址、学制与课程；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-husam-rumi-001": (
        "partial", "pending",
        '单句证面。本章只此一句；生卒年原文即「不详」，未给籍贯与任职。仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-ottoman-calligraphy-lineage-001": (
        "partial", "pending",
        '单句证面。雅谷特本人已于第 4 章立卡（persons/yaqut-al-mustasimi），本章此句为同一脉络的转述，故按观念卡收而不重复立人物卡；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 雅谷特本人已于第 4 章立卡，本行只作书法谱系的观念陈述，不重复立人物卡。'),
    "evd-tughra-evolution-001": (
        "partial", "pending",
        '单句证面。图格拉的定义、语义与用途见旧卡 tughra，本卡不重复；「宁愿装饰而非简化」的评语亦在该卡，本卡不取。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 图格拉的定义与用途归旧卡 tughra；本行只证形制演化。'),
    "evd-jihan-numah-001": (
        "partial", "pending",
        "单句证面。本章只此一句；作者 Haji Khalifa 仅见于书名括注，未另立人物卡。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 作者仅以书名括注「Haji Khalifa's」出现，未另立人物卡。"),
    "evd-tarih-i-hind-i-garbi-001": (
        "partial", "pending",
        '单句证面。本章未给撰者、原版年与插图数；正文「伊斯兰的第一本插画图书」一句已被旧卡 muteferrika-press 占用，本卡不重复，仅以图注取证。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 正文「伊斯兰的第一本插画图书」一句已被旧卡 muteferrika-press 占用，本行只以图注取证，证面限于书名、作者与 1732 年印本。'),
    "evd-lebanon-press-001": (
        "partial", "pending",
        '单句证面。本章只此一句；未给主教姓名、社址与设备来源。仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 「叙利亚的希腊东正教主教」未具名；本章未给社名与设备来源。'),
    "evd-hall-early-modern-technology-001": (
        "partial", "pending",
        '单句证面。本章只此一条书目行，未给页码与该文观点；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 书目行止于「Oxford University」，出版地未写完；照录不补。'),
    "evd-murano-glass-style-001": (
        "partial", "pending",
        '单句证面。产业规模与阿拉伯影响见旧卡 murano-glass-industry 所引同段两句，本卡不重复；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 产业规模与阿拉伯影响两句已被旧卡 murano-glass-industry 占用，本行只证成型与装饰三特征。'),
    "evd-christopher-columbus-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给生卒年、船队与航行次数；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-french-naval-schools-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给校名、校址与课程；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-nicolas-fouquet-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未及其失势与审判；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-daybed-sofa-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给形制尺寸与年代细分；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-escritoire-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给机巧结构、材质与名称原文；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-printing-press-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给机架材质、压印力与操作人数；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 「这种印刷机」承接上句浓墨叙述，属跨句指代；本行只证螺杆压板与挤压装置来源两项。'),
    "evd-printing-demand-001": (
        "partial", "pending",
        '单句证面。本章只此一句列出三项动力，未给各项的量化证据；仅 1 条证据，判读按 partial 处理。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-niello-001": (
        "partial", "pending",
        '单句证面。材料配比与雕版术的关系见旧卡 intaglio-printmaking 所引同段，本卡不重复；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-erasmus-001": (
        "partial", "pending",
        '单句证面。本章只此一句；未给生卒年、著作名与国籍。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-dance-of-death-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给版数、刻工与出版年；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-torquemada-001": (
        "partial", "pending",
        '单句证面。本章只此一句；未给其生卒年、教职全称与所属修会。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-subiaco-monastery-001": (
        "partial", "pending",
        '单句证面。本章只此一句；未给建院年代、建筑形制与现状。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 本行只证修会与地点；意大利印刷之兴的因果表述见苏比亚克印坊卡。'),
    "evd-cicero-001": (
        "partial", "pending",
        '单句证面。本章只此一句涉其人；未给生卒年与著作年代。《论雄辩家》一句已用于苏比亚克印本卡，不重复。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 本行只证《论责任》为「经典名著第一次被印刷成书」；《论雄辩家》一句归苏比亚克印本卡，不重复。'),
    "evd-ratdolt-title-page-001": (
        "partial", "pending",
        '单句证面。本章用「据说」；未给该页版式与存世份数。仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-euclid-elementa-001": (
        "partial", "pending",
        '单句证面。本章用「据说」且书名作 Elementa Geometria；未给印者、开本与图解内容。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-antonio-sinibaldi-001": (
        "partial", "pending",
        '单句证面。本章只此一句；未给其抄本作品与任职。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-tory-letter-grid-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给网格单位与逐字作图步骤；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 原文含 TeX 残留「$10 \times 10$」，按 10×10 网格读，照录不改。'),
    "evd-grec-du-roi-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给字模数、字号与委托文书；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-imprimerie-royale-001": (
        "partial", "pending",
        '单句证面。本章只此一句；未给局址、首任主管与出版物。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-caxton-recueil-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给印数、开本与存世份数；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-colard-mansion-001": (
        "partial", "pending",
        '单句证面。本章只此一句；未给其布鲁日印坊与作品。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-chaucer-001": (
        "partial", "pending",
        '单句证面。本章只此一句；未给生卒年与作品年代。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-malory-morte-darthur-001": (
        "partial", "pending",
        "单句证面。本章只此一句，书名原文作 Le Mort d'Arthur（通作 Le Morte d'Arthur），照录不校；未给印年与卷数。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 原文作「Le Mort d'Arthur」（通作 Le Morte d'Arthur），照录不改。"),
    "evd-english-black-letter-conservatism-001": (
        "partial", "pending",
        '单句证面。卡斯隆本人已于第 8 章立卡（persons/william-caslon），本章此句只论英国字体保守，故按观念卡收，不另立人物卡；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 卡斯隆本人已于第 8 章立卡，本行只证英国沿用黑体这一用字惯性。'),
    "evd-caxton-enterprise-model-001": (
        "partial", "pending",
        '单句证面。本章只此一句提出该模式，未给账目、分工与销售网络；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-jan-moretus-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给其印本与经营数据；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-nicolas-kis-001": (
        "partial", "pending",
        '单句证面。本章只此一句；「阴差阳错」的归属经过未详，不据以改写字体史。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-juan-cromberger-001": (
        "partial", "pending",
        '单句证面。本章只此一句；「康望」为本章译名（通译胡安·克罗姆博格），照录不改。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 「康望」为本章译名（通译胡安·克罗姆博格），照录不改；生卒年原文即「不详」。'),
    "evd-giovanni-paoli-001": (
        "partial", "pending",
        '单句证面。本章只此一句；未给其抵达年与所印书目。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-soncino-family-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给家族成员名与设厂年；「130 余本」照录。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-bomberg-talmud-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给印年、开本与评注构成；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-vaybertayts-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给字体谱系与使用年代；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-yiddish-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给其方言分区、文字系统与文献史；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-fell-types-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给字号、字数与字模存世情况；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-selim-i-001": (
        "partial", "pending",
        '单句证面。本章只此一句；其对伊兹尼克工匠的派遣见旧卡 iznik-tiles 所引同段，本卡不重复。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-ottoman-court-etiquette-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给仪节、等级与场合；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-sah-kulu-001": (
        "partial", "pending",
        '单句证面。「saz」风格的定义与图样分析见旧卡 saz-style，本卡不重复；生卒年原文即「不详」。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 生卒年原文即「不详」；「saz」风格的定义与图样归旧卡 saz-style，本行只证其任职年序。'),
    "evd-kara-memi-001": (
        "partial", "pending",
        '单句证面。本章未给其具体作品与画室职衔；仅此一句。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    "evd-sultan-ahmed-mosque-001": (
        "partial", "pending",
        '单句证面。本章只此一句，未给建筑师、平面与瓷砖数量；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
}

HINTS = {
    'evd-mehmed-ii-002': '原文作「穆罕默德二世（1453—1481年）」，1453 是攻陷君士坦丁堡之年而非生年；照录不校，不代改生年。',
    'evd-caxton-chesse-001': '图注作「1474 年」，正文作「1474年左右」，两处并存不校。',
    'evd-charles-le-brun-001': '原文「他于1660年成为『首席国王画师』」中的「他」指勒·布朗，指代跨句；本行仍只证其任命。',
}

GAPS = [
    ('henry-navigator', 'person', 'L95「这是葡萄牙王子以及航海家亨利（Henry）用来探索非洲海岸的原创发明」已被旧卡 caravel 的 creator 字段占用，剩余无独立陈述，未立卡', 'S1 L95'),
    ('mudejar', 'term', 'L101「它体现出了穆迪哈尔人（Mudejar……）的设计风格」已被旧卡 vargueno-cabinet 的 what_it_encodes 占用，未立术语卡', 'S1 L101'),
    ('henry-viii', 'person', 'L154「因亨利八世1541年建成的『无双宫』得名」已被旧卡 nonesuch-chest 的 title_original 占用，未立人物卡', 'S1 L154'),
    ('nonesuch-palace', 'building', '同上句，建筑名仅作储物箱得名之源出现，无形制、年代与规模陈述，未立建筑卡', 'S1 L154'),
    ('osman-i', 'person', 'L609「『奥斯曼』（Ottoman）一词来自奥斯曼（Osmen，土耳其君主，他在13世纪末建立了这个帝国）」已被旧卡 ottoman-empire 的 polity_name 占用，未立人物卡', 'S1 L609'),
    ('ottoman-guilds', 'institution', 'L619 行会两句分别被旧卡 ottoman-empire 的 craft_organization 与 historiographic_note 占用，未立机构卡', 'S1 L619'),
    ('philippe-grandjean', 'person', 'L554 生卒年与刻模两句均被旧卡 romain-du-roi 占用，剩余无独立陈述，未立人物卡', 'S1 L554'),
    ('nicolas-jaugeon', 'person', 'L554「由尼古拉斯·加宗……领导」一句被旧卡 romain-du-roi 的 broader_terms 占用，未立人物卡', 'S1 L554'),
    ('francesco-colonna', 'person', 'L371「文艺复兴时期作家弗兰西斯科·克罗纳（Francesco Colonna）」已被旧卡 hypnerotomachia-poliphili 的 author 字段占用，未立人物卡', 'S1 L371'),
    ('ahmed-iii', 'person', 'L683「之后，艾哈迈德三世允许了他的印刷活动」被旧卡 muteferrika-press 的 institution_type 占用，未立人物卡', 'S1 L683'),
    ('giovan-battista-raimondi', 'person', 'L693 仅以「出版社主管……的书法设计」出现，该句已用于罗伯特·格兰荣卡，未另立卡', 'S1 L693'),
    ('jacob-sabon', 'person', 'L579 与乐贝、格兰荣并列提名，无独立陈述，未立卡', 'S1 L579'),
    ('guillaume-le-be', 'person', '同上句并列提名；「和他的儿子」更无姓名，未立卡', 'S1 L579'),
    ('gregorio-de-gregori', 'person', "L691 与《Kitab salat al-sawa'i》同句，该句已作出版物卡取证，人物仅「威尼斯印刷匠」一限定，未立卡", 'S1 L691'),
    ('mustafa-iii', 'person', 'L663 与皇家海军工程学校同句，该句已作机构卡取证，未立人物卡', 'S1 L663'),
    ('raoul-le-fevre', 'person', 'L558 仅作《特洛伊历史回溯》原著者提名，无其他陈述，未立卡', 'S1 L558'),
    ('anton-janson', 'person', 'L581 与尼古拉斯·凯斯同句，该句已作凯斯卡取证；简森仅「收到字模者」，未立卡', 'S1 L581'),
    ('luther-new-testament-woodcuts', 'work', 'L210「克拉纳赫的工坊还制作了路德1522年9月译本的《新约全书》的木刻插图」仅一句，未立卡', 'S1 L210'),
    ('istanbul', 'place', 'L611/L615/L655 等多处提及，均附于政权、建筑与船卡，无独立地点陈述，未立地点卡', 'S1 L611'),
    ('murano', 'place', 'L76/L78 两句均被旧卡 murano-glass-industry 占用，未立地点卡', 'S1 L76'),
    ('william-caslon-person', 'person', '卡斯隆本人已于第 8 章立卡（persons/william-caslon），本章证据按「一章一卡」不重复立卡，改以 english-black-letter-conservatism 观念卡收', 'S1 L573'),
    ('yaqut-al-mustasimi-person', 'person', '雅谷特已于第 4 章立卡（persons/yaqut-al-mustasimi），本章该句改作 ottoman-calligraphy-lineage 观念卡取证', 'S1 L667'),
    ('stokstad-art-history-dup', 'publication', '斯托克斯塔德《艺术史》已于第 1 章立卡（publications/stokstad-art-history），本章书目行不重复立卡', 'S1 L714'),
    ('ocr-page-fragments', 'archive', 'L45「期的艺术家们如何成功完成了诸多作品。」为图版页残句，L212—294 等书影 OCR 行同属图版，均排除取证', 'S1 L45'),
]

SPECIAL_KIND = {
    'evd-francis-bacon-001': '单句证面：person类实体',
    'evd-consumer-class-001': '单句证面：concept类实体',
    'evd-giorgio-vasari-001': '单句证面：person类实体',
    'evd-ottoman-armour-001': '单句证面：work类实体',
    'evd-great-turkish-bombard-001': '单句证面：work类实体',
    'evd-naval-engineers-school-001': '单句证面：institution类实体',
    'evd-husam-rumi-001': '单句证面：person类实体',
    'evd-ottoman-calligraphy-lineage-001': '单句证面：concept类实体',
    'evd-tughra-evolution-001': '单句证面：concept类实体',
    'evd-jihan-numah-001': '单句证面：publication类实体',
    'evd-tarih-i-hind-i-garbi-001': '单句证面：publication类实体',
    'evd-lebanon-press-001': '单句证面：institution类实体',
    'evd-hall-early-modern-technology-001': '单句证面：publication类实体',
    'evd-murano-glass-style-001': '单句证面：concept类实体',
    'evd-christopher-columbus-001': '单句证面：person类实体',
    'evd-french-naval-schools-001': '单句证面：institution类实体',
    'evd-nicolas-fouquet-001': '单句证面：person类实体',
    'evd-daybed-sofa-001': '单句证面：work类实体',
    'evd-escritoire-001': '单句证面：work类实体',
    'evd-printing-press-001': '单句证面：work类实体',
    'evd-printing-demand-001': '单句证面：concept类实体',
    'evd-niello-001': '单句证面：term类实体',
    'evd-erasmus-001': '单句证面：person类实体',
    'evd-dance-of-death-001': '单句证面：work类实体',
    'evd-torquemada-001': '单句证面：person类实体',
    'evd-subiaco-monastery-001': '单句证面：building类实体',
    'evd-cicero-001': '单句证面：person类实体',
    'evd-ratdolt-title-page-001': '单句证面：work类实体',
    'evd-euclid-elementa-001': '单句证面：publication类实体',
    'evd-antonio-sinibaldi-001': '单句证面：person类实体',
    'evd-tory-letter-grid-001': '单句证面：concept类实体',
    'evd-grec-du-roi-001': '单句证面：term类实体',
    'evd-imprimerie-royale-001': '单句证面：institution类实体',
    'evd-caxton-recueil-001': '单句证面：publication类实体',
    'evd-colard-mansion-001': '单句证面：person类实体',
    'evd-chaucer-001': '单句证面：person类实体',
    'evd-malory-morte-darthur-001': '单句证面：publication类实体',
    'evd-english-black-letter-conservatism-001': '单句证面：concept类实体',
    'evd-caxton-enterprise-model-001': '单句证面：concept类实体',
    'evd-jan-moretus-001': '单句证面：person类实体',
    'evd-nicolas-kis-001': '单句证面：person类实体',
    'evd-juan-cromberger-001': '单句证面：person类实体',
    'evd-giovanni-paoli-001': '单句证面：person类实体',
    'evd-soncino-family-001': '单句证面：institution类实体',
    'evd-bomberg-talmud-001': '单句证面：publication类实体',
    'evd-vaybertayts-001': '单句证面：term类实体',
    'evd-yiddish-001': '单句证面：term类实体',
    'evd-fell-types-001': '单句证面：term类实体',
    'evd-selim-i-001': '单句证面：person类实体',
    'evd-ottoman-court-etiquette-001': '单句证面：term类实体',
    'evd-sah-kulu-001': '单句证面：person类实体',
    'evd-kara-memi-001': '单句证面：person类实体',
    'evd-sultan-ahmed-mosque-001': '单句证面：building类实体',
}

REPORT = {
    'gap_intro': '下列对象在本章有可指称的原文，但或因旧卡已占用同一句、或因只有半句并列提名、或因属图版 OCR 残句，本轮未建卡，只登记不改。',
}
