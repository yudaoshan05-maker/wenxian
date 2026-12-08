# -*- coding: utf-8 -*-
"""第 5 章重读证据行级判读裁定（2026-12-07 · 1.3.16）。

逐行审阅 ch05-re-review-sheet.txt（56 卡 / 148 证据行）。
引文逐字性由 verify_quotes.py 全量核对；本轮判语义对位：
字段值逐字成立 → confirmed；宽义归类、跨句指代、歧义指派 → partial/pending；
不确定表述与书目型评价语 → confirmed + HINTS，写明证面边界。不伪造、不抬 partial。
"""

SPECIAL = {
    "evd-chola-dynasty-002": (
        "partial", "pending",
        "宽义归类。L128「朱罗王朝正是以精心雕刻人像的寺庙而闻名」证的是宗教建筑的雕刻"
        "声誉，不是行会、工匠分工等 craft_organization 所指的组织形态。该字段在本卡"
        "无正向证面，判 partial、留 pending。"),
    "evd-miniature-sutra-scrolls-002": (
        "partial", "pending",
        "宽义归类。L102「早在8世纪，雕版印刷的书籍就从中国的寺庙传入日本」记的是印刷品"
        "的传播路径，不是该卷轴的文本内容或图像所指；what_it_encodes 在此只作宽义承载。"
        "判 partial、留 pending。"),
    "evd-berber-002": (
        "partial", "pending",
        "宽义归类。L165「经过几个世纪的努力，大量柏柏尔人还是皈依了伊斯兰教」是该群体"
        "宗教化的历史陈述，不是术语适用范围（scope_note）的界定。判 partial、留 pending。"),
    "evd-miller-art-of-mesoamerica-002": (
        "partial", "pending",
        "歧义指派。L217「都是拉丁美洲手工艺领域的有用文献来源」中的「都是」同时指本句"
        "并列的两本书，无法单独落到《中美洲艺术》一书上；作为单书 contents 属过度指派。"
        "判 partial、留 pending。"),
}

SPECIAL_KIND = {
    "evd-chola-dynasty-002": "宽义归类：寺庙雕刻声誉≠工艺组织形态",
    "evd-miniature-sutra-scrolls-002": "宽义归类：传播路径≠内容编码",
    "evd-berber-002": "宽义归类：宗教化史≠术语适用范围",
    "evd-miller-art-of-mesoamerica-002": "歧义指派：「都是」兼指两书",
}

HINTS = {    "evd-blue-and-white-porcelain-001": "引文以「这就是」承接上句，指代前文的青花叙述，本身不是独立定义句。",
    "evd-kanem-kingdom-003": "原文作「公元前6世纪左右亚述帝国瓦解之后建立」，与同段「穆斯林商人在11世纪引入了伊斯兰教」并置，年代明显抵牾；照录不改，不代为订正为公元。",
    "evd-dog-sled-001": "本章仅此一句，证据单薄，按最低门槛收；判读核准的是该句字面成立，不是证据充分。",
    "evd-assembly-line-production-002": "同一术语的第二处用法落在特奥蒂瓦坎，不属中国段落；两处并置是本章的跨地区用法，不合并为同一技术传统。",
    "evd-assembly-line-production-001": "L9 原文用「尝试」限定，属未完成态表述，照录不抬为「已实现」。",
    "evd-kublai-khan-001": "「蒙古可汗忽必烈」为称谓片段；本章未给生卒与即位年。",
    "evd-chinese-arts-and-crafts-003": "书目型评价语（「宝贵文献来源」），按 05-status-derivation 不参与核验与状态派生。",
    "evd-blier-royal-arts-africa-002": "书目型评价语（「精彩的叙述」），不参与核验。",
    "evd-habib-medieval-india-technology-002": "书目型评价语（「有用的文献来源」），不参与核验。",
    "evd-islam-literacy-africa-003": "反事实句（「否则……就会极其稀少」），只作语境证据，不读作实测量化。",
    "evd-takrur-002": "「其首都」指加纳帝国首都，指代跨句；本行只证 1230 年占领与加纳灭亡两事。",
    "evd-chola-dynasty-001": "族源陈述（「源自……土著泰米尔族」），属本章的族属说明，不作语言学分类依据。",
    "evd-five-dynasties-ten-kingdoms-002": "L35 行末有「〔原文此处缺失〕」，其前后内容分属两行，不拼接复原。",
    "evd-bantu-002": "L175「缓慢地……向南迁移」为本章对迁移性质的描述，未给年代序列。",
}

GAPS = [
    ("qin-mausoleum", "place", "L19「西安帝陵的发现就证明了这个事实」仅一句，且与兵马俑模块化卡同句，未单独立卡", "S1 L19"),
    ("qin-imperial-kiln", "institution", "L19「负责生产这些陶俑的是具有高度严密组织的官窑」仅一句，机构类字段不足三个，未立卡", "S1 L19"),
    ("white-porcelain", "work", "L29 白瓷一句已由陶瓷技术序列卡取证，本批不重复立卡", "S1 L29"),
    ("warrington-smyth", "person", "L31 三句中两句已被中国帆船卡取证，剩余仅「历史学家……认为」一处，未达门槛", "S1 L31"),
    ("breast-strap-harness", "term", "L33「防止马匹窒息的胸带马具」与 ch04 马匹颈圈卡（胸部颈圈马具）同指，不另建卡", "S1 L33"),
    ("vertical-waterwheel-china", "work", "L33 垂直水轮机与既有垂直水磨卡同指，证据并入原卡，不另建", "S1 L33"),
    ("longquan-kiln", "institution", "L53「龙泉窑专门生产青瓷」为半句，已被陶瓷技术序列卡取证，未单独立卡", "S1 L53"),
    ("jun-kiln", "institution", "L57 钧窑仅在列举句中出现，无形制、年代与产品陈述，未立卡", "S1 L57"),
    ("stepped-saggar", "procedure", "L55 阶梯式筒形窑具一句已由既有定窑卡取证，本批不重复立卡", "S1 L55"),
    ("quyuan-plough", "work", "L59 仅「如改良了唐朝的曲辕犁」一处带过，无独立形制与工序陈述，未立卡", "S1 L59"),
    ("song-firearm-workshop", "institution", "L65「有生产使用火药的『火器』大型制造厂」一句已被宋代火药武器卡取证", "S1 L65"),
    ("southern-port-cities", "place", "L67 一句并列泉州、广州、厦门三城，各城无独立陈述，未拆分立卡", "S1 L67"),
    ("joseph-needham", "person", "L67 两处引述，其中明轮船一句已被既有卡取证，剩余一处未达门槛", "S1 L67"),
    ("diamond-sutra", "work", "L73《金刚经》全句已被既有雕版印刷卡取证，本批不重复立卡", "S1 L73"),
    ("shen-kuo", "person", "L83 沈括与《梦溪笔谈》同处一句，人物仅「宋代的科学家和官员」一处限定，未立卡", "S1 L83"),
    ("nara", "place", "L100「710年到784年的奈良时代」是时代名而非地点陈述，未立卡", "S1 L100"),
    ("otokode", "term", "L116 男手（otokode）与女手（onnade）同句，男手只有半句，未立卡", "S1 L116"),
    ("murasaki-shikibu", "person", "L118 藤原紫式部与《源氏物语》同句，该句已被既有卡取证", "S1 L118"),
    ("wang-xizhi", "person", "L120 仅「4世纪中国行书大家王羲之（年代不详）」一处，无第二处支撑", "S1 L120"),
    ("kharosthi", "term", "L140 佉卢文全句已被婆罗米文卡取证，本批不重复立卡", "S1 L140"),
    ("meroe-script", "term", "L157 麦罗埃文与吉兹语、柏柏尔语同处一句，已被提非纳文卡取证", "S1 L157"),
    ("kairouan-great-mosque", "building", "L163 凯鲁万大清真寺整句已被既有倭马亚北非卡取用；为避免同句双卡重复取证，本批不另立卡", "S1 L163"),
    ("soninke", "term", "L169「加纳由索宁克人的先民建立」为半句，已被加纳帝国贸易卡取证", "S1 L169"),
    ("mali-empire", "polity", "L171 末句「新马里（Mali）帝国所取代」已被既有卡取证，未单独立卡", "S1 L171"),
    ("maya-hieroglyphic", "term", "L191 玛雅文字系统与日历系统同处一句，已被玛雅文明卡取证", "S1 L191"),
    ("quetzal-feather", "term", "L187 绿咬鹃羽毛一句已被特奥蒂瓦坎文明卡取证", "S1 L187"),
    ("dorset-culture", "culture", "L205 多塞特文化整句已被既有图勒文化卡取用；为避免同句双卡重复取证，本批不另立卡", "S1 L205"),
]
