# -*- coding: utf-8 -*-
"""第 3 章重读（1.3.16）证据行级判读裁定。

重读补建 58 卡、151 条证据行；引文逐字性已由 verify_quotes.py 全量核对（151/151）。
本轮判语义对位：字段值是否被该行逐字支撑。证面不足者判 partial / pending，
不抬成 confirmed；同指合并的两张卡（trireme / phoenician-alphabet）证据并入原卡。
"""

FILES = ["_ch03_re_w1.py", "_ch03_re_w2.py", "_ch03_re_w3.py"]

SPECIAL = {
    "evd-justinian-lintel-001": (
        "partial", "pending",
        "图注行取证。L69 是图 3.04 的图注（「查士丁尼大帝门楣上雕刻的铭文，大理石，"
        "公元前 538 年」），正文未述该件。按 ch06—ch09 边界，图注照录但不抬为正文证面；"
        "title_original 只证到图注所称，判 partial、留 pending。"),
    "evd-justinian-lintel-002": (
        "partial", "pending",
        "同上，材质「大理石」只见于图注，正文未给材质；medium 在本卡证面不足。"),
    "evd-justinian-lintel-003": (
        "partial", "pending",
        "同上，年份「公元前 538 年」只见于图注，且与本章正文的纪年体系无法互校；"
        "year 判 partial。"),
    "evd-phidias-002": (
        "partial", "pending",
        "群体评价，非专指。L20 的「因为他们认为艺术家不能仅通过艺术作品给人带来"
        "愉悦感就该获得尊重」是普鲁塔克对艺术家整体处境的转述，句中无菲狄亚斯；"
        "contribution_scope 要求的个人贡献未在本行证成，判 partial。"),
    "evd-plutarch-002": (
        "partial", "pending",
        "引语非贡献。L20 的「一个有天分的年轻人不会渴望成为一个伟大的艺术家」是"
        "普鲁塔克所记的社会评价，不是他本人的贡献陈述；contribution_scope 在本行"
        "只证到「他这样写过」，判 partial。"),
    "evd-amphora-003": (
        "partial", "pending",
        "对象错配。L98 的「双耳壶中盛满了美酒」描述的是酒馆标识画面中的壶，"
        "不是本卡器物本身的形制或用途；what_it_encodes 所要求的「器物承载什么」"
        "在本行只证到标识语境，判 partial。"),
    "evd-roman-square-capitals-001": (
        "partial", "pending",
        "残句无谓语。L118 的「除了古罗马方块大写字母」是承前省略的半句，本行内"
        "没有对该字体的陈述；term_zh 只证到名称出现，判 partial、留 pending。"),
    "evd-roman-iron-age-002": (
        "partial", "pending",
        "解释性措辞。「这反映了罗马帝国对日耳曼部族的影响」中的「这」指代前句"
        "的地理范围，本章未给考古学证据；context 只证到本章的解释，判 partial。"),
    "evd-danish-rowboat-002": (
        "partial", "pending",
        "同句复述。本行与上一行同出一句列举，format 无独立形制信息；"
        "只证到「后期」与「丹麦」两个限定，判 partial。"),
    "evd-wooden-wagon-001": (
        "partial", "pending",
        "单句列举。L128 只把「木质货车」与划艇并列，未给形制、轮制或用途；"
        "title_original 之外无第二处证面，判 partial、留 pending。"),
}

SPECIAL_KIND = {
    "evd-justinian-lintel-001": "图注行取证",
    "evd-justinian-lintel-002": "图注行取证",
    "evd-justinian-lintel-003": "图注行取证",
    "evd-phidias-002": "群体评价非专指",
    "evd-plutarch-002": "引语非贡献",
    "evd-amphora-003": "对象错配（标识画面）",
    "evd-roman-square-capitals-001": "残句无谓语",
    "evd-roman-iron-age-002": "解释性措辞",
    "evd-danish-rowboat-002": "同句复述",
    "evd-wooden-wagon-001": "单句列举",
}

HINTS = []

GAPS = [
    ("platon-republic", "edition", "本章只引一句，未给版本、译者、卷次", "S1 L6"),
    ("polykleitos", "birth_death", "本章未给生卒年", "S1 L4/L20"),
    ("doryphoros", "collection", "本章未给馆藏与尺寸", "S1 L4"),
    ("parthenon", "commissioner", "本章未给建造年代与建筑师", "S1 L4/L38"),
    ("phidias", "representative_works", "本章未给任何具体作品", "S1 L20"),
    ("plutarch", "representative_works", "本章未给著作名", "S1 L20"),
    ("romulus-augustus", "birth_death", "本章未给在位年限", "S1 L24"),
    ("exekias", "birth_death", "本章未给生卒年与作坊", "S1 L36"),
    ("euphronios", "representative_works", "本章仅一句带过，未给作品", "S1 L36"),
    ("amphora", "medium", "本章未给容量与产地", "S1 L36"),
    ("oinochoe", "medium", "本章未给容量与年代", "S1 L36"),
    ("kylix", "year", "本章未给尺寸与年代", "S1 L36"),
    ("infant-high-chair", "visual_features", "本章仅列举，未给形制细节", "S1 L46"),
    ("catapult", "format", "本章未给射程与机架结构", "S1 L58"),
    ("siege-tortoise", "medium", "本章未给覆材与尺寸", "S1 L58"),
    ("battering-ram", "format", "本章未给槌头包铁与操作人数", "S1 L58"),
    ("armory-factory", "parent_institution", "本章未给隶属与规模", "S1 L76"),
    ("crosby-garret-helmet", "collection", "本章未给出土与馆藏", "S1 L76"),
    ("ballista", "format", "本章未给扭力来源与射程", "S1 L78"),
    ("carroballista", "format", "本章未给车制与挽马数", "S1 L78"),
    ("scorpio", "format", "本章未给尺寸与弹药", "S1 L78"),
    ("glass-blowing", "constraints", "本章未给炉温、吹管与工时", "S1 L84"),
    ("sella-curulis", "medium", "本章未给材质与官阶对应", "S1 L82"),
    ("roman-couch", "collection", "本章未给尺寸与存世实例", "S1 L82"),
    ("herculaneum", "coordinates", "本章未给城址范围与发掘年代", "S1 L96/L98"),
    ("pompeii", "coordinates", "本章未给城址面积与人口", "S1 L98/L102"),
    ("libelli", "support", "本章未给便笺尺寸与书写工具", "S1 L102"),
    ("cumaean-alphabet", "scope_note", "本章未给传入路线细节", "S1 L104"),
    ("roman-square-capitals", "term_original", "本章未给字高与比例模块", "S1 L118"),
    ("capitalis-quadrata", "scope_note", "本章未给字形样本与书写工具", "S1 L118"),
    ("capitalis-rustica", "scope_note", "正文未给字形比例，仅引图 3.07", "S1 L118"),
    ("gundestrup-cauldron", "collection", "本章只给出土地点，未给馆藏", "S1 L124"),
    ("roman-iron-age", "period", "本章未给分期起止年", "S1 L126"),
    ("migration-period", "period", "本章两套分期并存，未给统一纪年", "S1 L128"),
    ("danish-rowboat", "medium", "本章未给船长与板材", "S1 L128"),
    ("wooden-wagon", "visual_features", "本章未给形制与轮制", "S1 L128"),
    ("byzantium-city", "coordinates", "本章未给城墙与人口", "S1 L134"),
    ("byzas", "birth_death", "本章未给年代与事迹", "S1 L134"),
    ("constantine", "birth_death", "本章未给生卒年与在位起止", "S1 L134"),
    ("star-crescent-emblem", "term_original", "本章未给启用年代与文书依据", "S1 L136"),
    ("pneumatics", "publication_year", "本章未给卷次与版本", "S1 L48/L140"),
    ("philon-automaton", "format", "本章未给驱动介质与尺寸", "S1 L140"),
    ("byzantine-engineering", "constitutive_terms", "本章未给具体工程实例", "S1 L138"),
    ("fall-of-constantinople-1453", "cause", "本章一句带过，未给攻城过程与兵力", "S1 L134"),
]

REPORT = {
    "gap_intro": (
        "本章重读补建 58 卡、151 条证据行，逐字比对原文 151/151 匹配。语义判读以\n"
        "字段—引文对位为准：图注取证、群体评价、引语、对象错配、残句与单句列举\n"
        "一律判 partial / pending 并登记缺口，不抬成 confirmed；宽义归类（设计者、\n"
        "命名者）保留 confirmed，但在 note 里写明证面边界。\n"
        "同指合并：trireme 与 phoenician-alphabet 与第 2 章既有卡同指，本轮不另建卡，\n"
        "第 3 章证据分别并入原卡（evd-trireme-008、evd-phoenician-alphabet-009）。"
    )
}
