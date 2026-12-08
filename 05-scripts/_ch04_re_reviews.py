# -*- coding: utf-8 -*-
"""第 4 章重读证据行级判读裁定（2026-12-07 · 1.3.16）。

逐行审阅 ch04-re-review-sheet.txt（75 卡 / 258 证据行）。
引文逐字性由 verify_quotes.py 全量核对；本轮判语义对位：
字段值逐字成立 → confirmed；跨行截断残句、反向证据、宽义归类 → partial/pending；
不确定表述与开放清单 → confirmed + HINTS，写明证面边界。不伪造、不抬 partial。
"""

SPECIAL = {
    "evd-banu-musa-001": (
        "partial", "pending",
        "跨行截断。L180 行末断在「…al-Hasan ibn Musa ibn」，第三兄弟姓名"
        "「Shakir, 810—873年）」接在 L182 行首，中间隔 L181 空行。按 ch06—ch09"
        "边界规则不拼接复原，本行 members 只证到前两位兄弟的完整姓名与生卒，"
        "第三位只见名字前半。判 partial、留 pending，缺口登记进 GAPS。"),
    "evd-ibn-al-bawwab-004": (
        "partial", "pending",
        "反向证据。L153「这是一位曾跟随伊本·巴瓦卜学习的杰出女性书法家」"
        "主语是本特·艾巴瑞，不是伊本·巴瓦卜；本条被置于 education 字段时"
        "只能读作「他被人从学」这一反向事实，不能读作他本人的受教育经历。"
        "education 字段在本卡未获正向证面，判 partial、留 pending。"),
    "evd-muhammad-003": (
        "partial", "pending",
        "宽义归类。L141「穆罕默德启示录以阿拉伯语记载」记的是启示的语言载体，"
        "《古兰经》在伊斯兰教义中为昭示之经而非本人著作；representative_works"
        "在此只作「与其相关的文本」宽义承载，不等于作者身份。判 partial、留 pending。"),
}

HINTS = {
    "evd-kells-book-002": "编撰年代原文冠以「可能」，属不确定表述，照录不作定年。",
    "evd-watermill-industrial-milling-003": "「17 种」为本章引卢卡斯的计数，列举以「等」收尾，不补足余项。",
    "evd-charlemagne-004": "「750 到 900 年」为本章所述其统一中欧的时段，非生卒年；birth_death 仅作时段证据。",
    "evd-abu-bakr-sadiq-001": "原文「生卒年不详」，照录不补。",
    "evd-shazi-001": "原文「生卒年不详」，照录不补。",
    "evd-stirrup-001": "传入路径原文用「可能」，为不确定表述，不抬为定论。",
    "evd-villard-de-honnecourt-001": "生卒年为原文所给「约」值，照录。",
    "evd-tres-riches-heures-002": "正文记创作期 1412—1416，图 4.05 图注记 1485—1489 年；两说并存照录，本行取正文。",
    "evd-tres-riches-heures-004": "该行含「（图 4.05）」图注指向；图注行本身排除取证，本行以正文句为据。",
    "evd-castle-clock-005": "该行含「（图 4.08）」图注指向；图注行本身排除取证。",
    "evd-heraclitus-000": "",
    "evd-jazari-device-classes-003": "「唯一一本」为本章引学界评价，照录不抬为绝对判断。",
    "evd-conical-valve-001": "「首次有记载」为本章判断，照录。",
    "evd-automatic-fountain-002": "「首个风力驱动的喷泉」为本章判断，照录。",
    "evd-bint-al-ibari-004": "抄本「数千卷」原文冠以「据说」，为传闻性数量，不作精确计数。",
    "evd-collections-abbasid": "",
}
HINTS.pop("evd-heraclitus-000", None)
HINTS.pop("evd-collections-abbasid", None)

GAPS = [
    ("women-in-book-production", "concept", "L116 仅一句「中世纪晚期，女性以作者、抄写员、艺术家或赞助人的身份参与到图书的编撰过程中」，无第二处支撑，未建卡", "S1 L116"),
    ("underwater-grabbing-device", "work", "L188 末「可在水」与 L196「下抓取物体的设备」被阿拉伯文 OCR 区（L190）切断，跨页断句不拼接，未建卡", "S1 L188/L196"),
    ("notre-dame-de-paris", "building", "L90 仅一处列名，无独立形制、年代与营造记录，按 ch07 名录口径未单独立卡", "S1 L90"),
    ("chartres-cathedral", "building", "L90 仅一处列名，无独立形制与年代陈述，未单独立卡", "S1 L90"),
    ("rouen-cathedral", "building", "L90 仅一处列名，无独立形制与年代陈述，未单独立卡", "S1 L90"),
    ("book-of-durrow", "publication", "L114 与《林迪斯法恩福音书》同处一句列名，无独立陈述，并入凯尔特福音书饰稿传统卡取证", "S1 L114"),
    ("lindisfarne-gospels", "publication", "L114 同处一句列名，无独立陈述，并入凯尔特福音书饰稿传统卡取证", "S1 L114"),
    ("konrad-keyser", "person", "L31 仅以《战争防御工事》作者身份出现一句，未达 ≥2 句 + ≥3 字段门槛，证据并入该书卡待补", "S1 L31"),
    ("donald-hill", "person", "L184 仅一处引述，未达门槛，未立卡", "S1 L184"),
    ("mark-rosheim", "person", "L202 仅一处引述，未达门槛，未立卡", "S1 L202"),
    ("qalam", "work", "L153 蘸水笔仅一处提及，且与同句的笔尖改良重合，未立卡", "S1 L153"),
    ("abd-al-malik", "person", "L143 仅一句含两项举措，且均属制度性描述，未达人物卡门槛，未立卡", "S1 L143"),
    ("bruce-rogers", "person", "L123 与古德休同处一句列名，无独立陈述，并入泥金写本对后世书籍设计启示卡", "S1 L123"),
    ("goodhue-bertram", "person", "L123 同处一句列名，无独立陈述，并入泥金写本对后世书籍设计启示卡", "S1 L123"),
]

SPECIAL_KIND = {
    "evd-banu-musa-001": "跨行截断（第三位姓名不全）",
    "evd-ibn-al-bawwab-004": "反向证据（主语错向）",
    "evd-muhammad-003": "宽义归类（启示非著作）",
}

REPORT = {
    "gap_intro": (
        "本章 258 条证据行逐字比对原文全部匹配。语义判读以字段—引文对位为准：\n"
        "不确定表述（「可能」「据说」「首次有记载」）、开放清单（「17 种…等」）\n"
        "与图注指向一律 confirmed 并在 note 写明证面边界；跨行截断残句、\n"
        "反向证据与「启示非著作」式宽义归类不抬为 confirmed，判 partial / pending\n"
        "并登记缺口。"
    )
}
