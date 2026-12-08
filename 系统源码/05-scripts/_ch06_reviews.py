# -*- coding: utf-8 -*-
"""第 6 章证据行级判读裁定（2026-12-07 · 1.3.12）

逐行审阅 04-processing/reports/ch06-review-sheet.txt（638 行 / 52 卡 / 241 证据行）
后的人工语义裁定。本文件只放裁定，不落盘；由 apply_reviews.py --batch ch06 排版写入
03-knowledge/evidence/_review.yml。

口径
----
- 引文「是否逐字见于原文」已在落盘时用 verify_quotes.py 全量比对过（ch06 七批
  241 条，241 匹配 / 0 不匹配）。本轮判的是第二件事：**语义对位** —— 引文是否
  真的支撑该字段里的那句陈述、字段名与证面是否相称。
- 常规行：字段陈述就是从本章原句摘出/照录，引文即其出处，判 supports / confirmed；
  note 写明行号、引文节选、所证字段与证面边界，不写空话。
- 沿用 1.3.11 已确立的判据：**字段值逐字成立 → confirmed；字段归类偏宽 → HINT 标注；
  只有「字段里另有论断未被任何行覆盖」或「对象/事实错配」才判 partial。**
  本轮不因字段名宽义而批量降格（参见 ch04/ch05 的 evd-islamic-metal-inlay-004）。
- 错配或不完备行：判 partial / pending，note 写清错在哪、缺什么。**不伪造证据行，
  不改卡片字段，不把 partial 抬成 confirmed 去凑绿。**
- 字段里写有论断、但本卡没有证据行覆盖的，登记进 GAPS 只报不改，属工作流第四步
  「边界审查与发现」的产出，另出报告。
- ch06 专属边界（见 ch06-boundary-review.md）：原始 MinerU OCR 的图版页书影文字
  （L212-294、L318-358、L364-411、L429-509、L519-552、L567-571、L698-704）不是正文，
  一律排除取证；跨图注断句不拼接复原；OCR 残句照录但不视为已证成字段。
"""

# ---------------------------------------------------------------------------
# 一、错配 / 不完备行：partial + pending（5 条）
#     5 张卡因「整卡取最低」仍判 unverified，是正确的拦截，不是脚本故障。
# ---------------------------------------------------------------------------
SPECIAL = {
    "evd-verrocchio-candlestick-002": (
        "partial", "pending",
        "对象错配。字段 creator 要证「谁制作了这盏铜质灯台」，L53 引文却只说"
        "「安德烈亚·韦罗基奥开设的工坊是最为全能的工坊之一」，证的是工坊的地位，"
        "不是制作者归属；本卡 limits 自己就写明「本章未明言灯台的具体制作者姓名"
        "（只把委托系于韦罗基奥工坊）」。001 行给的是梅蒂奇家族的委托，同样不是制作者。"
        "本卡 5 行中没有一行证成 creator，判 partial、留 pending；"
        "不把「工坊全能」外推为「韦罗基奥本人制作」。"),

    "evd-jenson-roman-type-001": (
        "partial", "pending",
        "对象错配 + 图版断句残句。字段 term_original 要证「简森罗马字模」这一术语的"
        "原名/所指，L360 引文却是「《福音护教论》（De Evangelica Praeparatione）"
        "制作了被一些学者认为是有史以来最为出众的字体（图6.07）」——主语是书名，"
        "句子被前后书影行截断而缺主语，且引文中不含该字模名称。本卡 limits 声称"
        "「已在字段值补出『简森为尤西比乌斯』的所指」，但核对 _ch06_w5.py 的"
        "term_original 字段值仍是这句残句，并未补出；该 limit 与字段实际不一致，"
        "已登记为边界发现，不代改卡片。按 ch06「跨图注断句不拼接复原、OCR 残句"
        "照录但不用作证据」的规则，本行不视为已证成 term_original，判 partial、留 pending。"),

    "evd-tory-champ-fleury-003": (
        "partial", "pending",
        "事实错配。字段 publication_year 要证《鲜花遍野》的出版年，L425 引文"
        "「这很可能是促使弗朗西斯一世在1530年任命他为『国王印刷匠』的原因」中的"
        "1530 是任命年份，整句还是本章对因果的推测（「很可能」），不含任何出版年。"
        "本卡 002 行含「1529年，托里完成了一件重要的字体创作」，那是作品完成年、"
        "且归在 author 字段；本卡没有任何一行落在 publication_year 上证明出版年。"
        "判 partial、留 pending；不把 1530 或 1529 挪来充出版年。"),

    "evd-aldine-press-004": (
        "partial", "pending",
        "证面不足 + 字段名错配。collections 要证出版目录/范围，L362 引文"
        "「但是阿尔都斯并没有把自己限制在古典文学领域」是承前的转折残句，只给出"
        "一个否定式表述，没有列出任何非古典领域的具体书目，单独看无法知道「不限制」"
        "延伸到什么。本卡 003 行给的是 1502 年希腊罗马古典作家系列，恰是被本句"
        "否定的那一部分，不能据以补出另一半。判 partial、留 pending，等回到"
        "L362 后段补证或收窄字段措辞；不伪造书目行。注：字段名宽义本身已在"
        "类型/字段适配登记，本行降格的原因是引文为残句、证面不足以支撑任何具体内容。"),

    "evd-yardeni-hebrew-script-001": (
        "partial", "pending",
        "断行残句，题名不完整。title_original 要证该书题名，L746 引文"
        "「Yardeni, Ada. The Book of Hebrew Script:」止于冒号，副题被书目 OCR 断行"
        "截到 L748；本行只证作者姓与正题前半。完整副题（History, Palaeography, "
        "Script Styles, Calligraphy & Design）只出现在 L714 的中译括注里，而那一句"
        "在本卡归在 005 的 contents 字段。按 ch06「书目断行不擅自拼接复原、不伪造"
        "一条连续书目引文」的规则，不把 005 的副题回填到 title_original、也不重排"
        "字段。本行不视为已完整证成 title_original，判 partial、留 pending；"
        "本卡 limits 已明说书目行 OCR 断裂、本机无该书全文。"),
}

# ---------------------------------------------------------------------------
# 二、行级补充提示：证面边界 / 引文复用 / 转述 / 译名 / 残句 / 宽义用法
#     只给需要额外说明的行；其余行的 note 由 apply_reviews.py 按「行号+引文+字段」生成。
# ---------------------------------------------------------------------------
HINTS = {
    "evd-renaissance-continuity-debate-001":
        "「并非如人们之前想象的那么遥远」是本章对「许多学者」质疑的转述，未给学者姓名"
        "或文献；卡内记录的是「本章如此主张」，不外推为分期定论。",
    "evd-bacon-mechanical-arts-002":
        "转述阿诺德·佩西的论断，非本章作者实证结论。原文拉丁拼写作「Anold Pacey」，"
        "与文献卡 pacey-technology-world-civilization 的「Arnold Pacey / 阿诺德·佩西」"
        "异拼异译，按原文照录，不统一改写。",
    "evd-galileo-scaling-theory-005":
        "本行引 L27，本卡其余 4 行引 L29；跨小节背景取证。「这些著作」指当时的机械"
        "著作，不是伽利略本人著述，字段 context 只作背景，不并入 thesis。",
    "evd-disegno-concept-005":
        "「这就是后来制造商在工厂生产产品时寻找艺术家作图指导的原因」是本章的"
        "前瞻性论断，未举例证；卡内作为 influence 记录，不外推为已证实的因果。",
    "evd-verrocchio-candlestick-003":
        "medium 字段下放的是「融化蜡质、浇铸铜液、冷却后打磨组装」这一铸造工序，"
        "不是材质；「失蜡法」是本章工序的描述而非本章用词（limits 已说明）。",
    "evd-verrocchio-candlestick-004":
        "句末「这可能由字体专家来完成」是本章推测，字段照录，不外推为定论。",
    "evd-leonardo-workshop-role-002":
        "occupation 记的是达·芬奇在寄给公爵的申请信中的自评（「评价自己是一位…」），"
        "属自述而非第三方认定。",
    "evd-leonardo-workshop-role-005":
        "representative_works 下放的是图纸，且明言其中对未来飞行器、直升机、降落伞、"
        "潜水艇和汽车「描述就笼统得多」；这些是未实现的构想，不是完成作品"
        "（limits 已说明本章未给画作名、手稿编号或工程实现案例）。",
    "evd-murano-glass-industry-001":
        "official_name 下放的是「慕拉诺是现在威尼斯的一座小岛，曾是这个行业的中心」，"
        "是地名/产业中心的描述，不是正式机构名（limits 已说明）。",
    "evd-caravel-002":
        "「原创发明」是本章的归属说法；引文同时说亨利「用来探索非洲海岸」，未区分"
        "发明者与使用者。creator 字段不外推为全球首创，也不把探索用途当创制证据。",
    "evd-carrack-001":
        "本卡 derived_from → caravel 的关系证面由 001（「被克拉克大帆船所取代」）与"
        "004（「融合了已知船只类型的各方面设计」）两行合看构成，单行不足。谓词由"
        "predecessor_of 改为 derived_from，是因前者 domain/range 不含 work（E031），"
        "属选词纠正，不是为过门禁硬换。",
    "evd-vargueno-cabinet-004":
        "visual_features 下放的是「西班牙王室奢华的生活方式…对外贸易」的背景因果，"
        "不含任何形制或外观描述，是受控字段宽义用法最宽松的一档。判 confirmed 仅就"
        "「引文逐字支撑字段这句陈述」而言，不代表认可字段归类；已在"
        "ch06-type-field-adaptation.md 登记。",
    "evd-dutch-east-india-company-004":
        "「一些观点认为」是转述，不抬为定论；collections 下放的是发动战争、条约谈判、"
        "铸印钱币、建立殖民地等国家权力清单，既非馆藏亦非出版目录。",
    "evd-cellini-salt-cellar-001":
        "引的是「原为红衣主教伊波利托·艾斯特设计盐罐的陶土模具」，与 003 行"
        "「1540 到 1543 年间为国王完成的黄金珐琅作品」不是同一件器物；"
        "title_original 承接的是缘起，不是本卡作品的题名。",
    "evd-boulle-style-004":
        "related_terms 下放的是「勒·布朗的工匠们…洋溢着法国巴洛克风格的作品」，"
        "既不是相关术语，对象也偏离布勒风格本身，属字段归类错配；"
        "证面逐字成立，按 1.3.11 口径不降格，只标注。",
    "evd-british-east-india-company-001":
        "official_name 下放的是「最成功、延续时间最长的公司」这一评价，不是公司全称"
        "（limits 已说明本章未给全称、特许状日期或股本）。",
    "evd-drawer-chest-tallboys-003":
        "「到了本世纪80年代」承前指 17 世纪，本行与字段均未点明；按原文照录，"
        "不补世纪、不换算为 1680 年代写进字段。",
    "evd-gutenberg-bible-001":
        "「福斯特与皮特」与 limits 中「福斯特—舍弗合伙公司」的译名/所指不一致，"
        "按原文照录不统一改写；title_original 下放的是「达成共同印刷《圣经》的协议」，"
        "是印书协议而非题名，「四十二行本」是据版式拟的称谓（limits 已说明）。",
    "evd-gutenberg-bible-002":
        "「并使其于1455年问世」承 001 的残句，只取 1455 年这一可核点，完整句在"
        "L188 前半。",
    "evd-gutenberg-bible-003":
        "publisher 字段的句子「这是奠定两人…的第一家合伙公司」不含出版者姓名，"
        "只证「第一家合伙公司」；出版者线索（福斯特与皮特）在 001 行且归"
        "title_original，本卡无独立行落在 publisher 上。",
    "evd-nuremberg-chronicle-001":
        "本章拉丁书名作 Liber Chronicarium（常见著录为 Liber Chronicarum），"
        "按原文照录，不擅自改正（limits 已说明）。",
    "evd-luther-ninety-five-theses-003":
        "「一些学者认为」是转述性归因，卡内 cause 记录的是「本章如此转述」，"
        "不抬为定论（limits 已说明）。",
    "evd-roman-type-sweynheym-pannartz-001":
        "「他们两人」承前指斯温海姆与帕纳茨，本行未点名（002 行才给出）；"
        "term_original 下放的是字体形成过程而非术语原名，属宽义用法。",
    "evd-roman-type-sweynheym-pannartz-004":
        "本章明言意大利作家「错认为」卡洛林小草书体是古典罗马文本中的字母副本；"
        "不替其改正，也不外推为字体史定论（limits 已说明）。",
    "evd-aldine-press-001":
        "「他在1494年成立了阿尔丁出版社」的「他」承前指阿尔都斯·马努蒂乌斯，"
        "本行未点名（002 行才给出）。",
    "evd-italic-type-griffo-004":
        "含「可能是口袋书的发明人」「可能是因为字母被压缩」两处推测"
        "（limits 已说明不抬为定论）；related_terms 下放的是阿尔都斯与口袋书，"
        "不是术语关系。",
    "evd-hypnerotomachia-poliphili-002":
        "与 001 同引 L371 一句，002 引文是 001 的子串（只到作者名）；"
        "本卡内引文复用，证面不同（001 证书名、002 证作者），非重复计证。",
    "evd-hypnerotomachia-poliphili-005":
        "本行引 L415，本卡其余行引 L371，中间隔着 L364-411 图版页书影区间；"
        "本行是区间之后的正文，不与图注拼接复原。bibliographic_boundary 下放的是"
        "排版评价与影响，不是版本边界。",
    "evd-tory-champ-fleury-004":
        "「第二，他重新审视了…」是托里三项主张之第二，承前残句；第一项因跨断句"
        "只取行内残句无法取证（limits 已说明不编造复原）。本行引 L511，"
        "其余行引 L425，隔着 L429-509 书影区间，跨页但不拼接。",
    "evd-romain-du-roi-004":
        "「到了1692年，他的继任者路易十四…」中「他的继任者」所指未在本卡点明；"
        "broader_terms 下放的是召集学者设委员会的背景，不是上位词。",
    "evd-printing-entrepreneur-003":
        "「三万到三万五千种」「一千五百万本到两千万本」是本章给出的估计区间，"
        "无统计来源；不外推为精确数据（limits 已说明）。",
    "evd-london-gazette-003":
        "contents 下放的是「小幅新闻传单被称为库朗特（coranto），用于登载有报道价值的"
        "事件」这一体裁说明，对象不是《伦敦宪报》，本卡也没有其他行给出该报实际"
        "登载内容；已登记为缺口，不视为已证成 contents。",
    "evd-london-gazette-005":
        "「可能要追溯到1604年」是本章谨慎措辞（limits 已说明不外推确定创刊年）；"
        "引文对象其实是德国《通告——报道或新闻报》，不是本卡的《伦敦宪报》，"
        "bibliographic_boundary 只作报业前史背景。",
    "evd-ottoman-empire-007":
        "「最近的研究表明」未给出处，卡内 historiographic_note 记录的是本章的"
        "转述，不抬为定论（limits 已说明）。",
    "evd-topkapi-palace-005":
        "material 下放的是陈设与家具来源（路易十四自设工厂、穆罕默德从中国进口陶瓷、"
        "委托法国工匠），不是建筑结构材料（limits 已说明宽义）；引文并列两位君主、"
        "两处宫殿，字段未区分对象。",
    "evd-saz-style-005":
        "related_terms 下放的「另一种装饰风格」并未给出名称，只说由卡拉·梅米在"
        "16 世纪 40 年代创造；本卡无可挂靠的独立术语名，不外推风格名。",
    "evd-utility-of-printing-002":
        "author 由「穆特菲卡呈给苏丹的请愿书中，一篇…论文」归属推断，本章未明言"
        "作者；与 001 同引 L685 一句、引文高度重叠，证面不同（001 证题名与主旨、"
        "002 证归属），非重复计证。",
    "evd-meggs-history-graphic-design-001":
        "文献卡 role=reference：本卡 001–004 行是 L732 书目行，005 行是 L714 本章"
        "转述；本机无该书全文。不得据本卡承接一手证据，也不把本章转述升格为"
        "该书原文引文（limits 已说明）。以下 5 张文献卡同此口径。",
    "evd-steinberg-five-hundred-years-005":
        "引文是 L714 文献综述列举中的残句（只到书名、无谓语），只证该书名出现在"
        "本章资料来源清单，不证该书内容；「同样还有」不扩大为本章逐条引用"
        "（limits 已说明）。",
    "evd-updike-printing-types-005":
        "同为 L714 列举残句；文献综述中译名与 L740 书目英文题名略有出入，"
        "两者照录不统一改写（limits 已说明）。",
    "evd-pacey-technology-world-civilization-005":
        "同为 L714 列举残句；本章转述的佩西论断（见 bacon-mechanical-arts-002 的"
        "「Anold Pacey」）不能据本卡升格为一手引文；两处异拼异译按原文照录。",
    "evd-lucie-smith-furniture-history-005":
        "证的是本章对该文献的评价（「包含了…丰富内容」），不是该书原文；"
        "L101 的转述不能回填为本书的原文引文（limits 已说明）。",
    "evd-yardeni-hebrew-script-002":
        "author 取 L714 文献综述中的「艾达·亚德尼（Ada Yardeni）」，而非 L746 书目行的"
        "「Yardeni, Ada.」；跨行取证、译名照录不统一改写。",
    "evd-yardeni-hebrew-script-004":
        "引文「Design. London: The British Library」是书目 OCR 断行的产物："
        "前半「Design.」是副题末词，后半才是出版地/出版社。"
        "bibliographic_boundary 只取「London: The British Library」这一可核部分，"
        "不跨断行拼接复原成连续书目行。",
    "evd-yardeni-hebrew-script-005":
        "contents 行含 L714 中译与英文括注给出的完整副题，是本章唯一一处完整题名；"
        "但它归在 contents 字段，按边界规则不回填到 title_original、不重排字段"
        "（见 SPECIAL 001）。",
}

# ---------------------------------------------------------------------------
# 三、字段—证据缺口（只报不改，不伪造证据行）
#     (slug, 字段, 字段里没有证据行覆盖的论断 / 证面缺口, 原文位置)
# ---------------------------------------------------------------------------
GAPS = [
    ("verrocchio-candlestick", "creator",
     "本章未明言灯台制作者姓名；creator 行只证「韦罗基奥工坊最为全能」，"
     "本卡 5 行无一证成制作者归属", "S1 L53"),
    ("jenson-roman-type", "term_original",
     "L360 图版断句残句缺主语、不含字模名称；完整句被书影行截断，按边界规则不拼接复原",
     "S1 L360"),
    ("tory-champ-fleury", "publication_year",
     "字段无出版年；1530 是任命「国王印刷匠」年份，1529 是作品完成年且在 002 行归 author 字段",
     "S1 L425"),
    ("aldine-press", "collections",
     "承前转折残句「但是…并没有把自己限制在古典文学领域」未给出非古典领域的具体书目",
     "S1 L362"),
    ("yardeni-hebrew-script", "title_original",
     "书目行止于冒号、副题被断行截断；完整副题只在 L714 括注且归在 005 的 contents 行，"
     "不跨断句回填", "S1 L746 / L748 / L714"),
    ("london-gazette", "contents",
     "本卡无一行给《伦敦宪报》实际登载内容；003 行给的是 coranto 新闻传单的体裁说明",
     "S1 L603"),
    ("gutenberg-bible", "publisher",
     "003 行不含出版者姓名（只证「第一家合伙公司」）；出版者线索在 001 行且归 title_original",
     "S1 L188"),
    ("muteferrika-press", "official_name",
     "本章未给出版社正式名称，字段只能是「设立于伊斯坦布尔的出版社」的描述性指称",
     "S1 L683"),
    ("murano-glass-industry", "official_name",
     "以地名代称产业中心，全章无正式机构名", "S1 L76"),
    ("british-east-india-company", "official_name",
     "本章未给公司全称，字段只给「最成功、延续时间最长」的评价", "S1 L148"),
    ("saz-style", "related_terms",
     "「另一种装饰风格」未给名称，只给卡拉·梅米与 16 世纪 40 年代，无术语可挂靠",
     "S1 L625"),
    ("cassone-chest", "(limits 文本)",
     "limits 中「经典样式…古典图案经由印刷图形设计传播」一句在本卡 4 个字段中"
     "并无对应内容，疑为相邻卡复制残留；本轮只登记、不改卡", "—"),
]

# ---------------------------------------------------------------------------
# 四、报告用的批次说明（由 apply_reviews.py 消费）
# ---------------------------------------------------------------------------
SPECIAL_KIND = {
    "evd-verrocchio-candlestick-002": "对象错配：证工坊地位，非制作者",
    "evd-jenson-roman-type-001": "对象错配 + 图版断句残句",
    "evd-tory-champ-fleury-003": "事实错配：字段无出版年",
    "evd-aldine-press-004": "证面不足：承前转折残句",
    "evd-yardeni-hebrew-script-001": "书目断行残句，题名不完整",
}

REPORT = {
    "sheet": "ch06-review-sheet.txt（638 行 / 52 卡 / 241 证据行）",
    "quote_note": "ch06 七批共 241 条引文逐字比对，241 匹配 / 0 不匹配",
    "section_intro":
        "字段里写有明确论断、但本卡没有证据行覆盖，或字段名与证面明显不相称的位置。"
        "这些**不是**可以靠再填一条判读补上的，而是本轮取证时就没有落行；\n"
        "按手册「不删只标」登记，供下一轮回到原文补证或收窄字段措辞。",
    "gap_intro":
        "包含 5 条已判 partial / pending 的错配位置，以及字段名与证面不相称"
        "但仍判 confirmed 的位置；\n后者按 1.3.11 已确立的口径只标注、不降格，"
        "判读 note 里已逐条写明证面边界。",
    "field_empty_note":
        "本轮 52 张卡落盘时按「每字段至少一条逐字证据行」收紧，机械检出"
        "**整字段无证据行 0 处**；下表为空表不是漏检。第三节 3B 的 12 条"
        "是逐行语义审读发现的证面缺口与字段归类错配，与 3A 不同类，不混算。",
    "gap_section_title": "3B 全集：证面缺口与字段错配",
    "gap_column_head": "缺证据行覆盖 / 证面不成立之处",
    "status_note":
        "历史章节（ch01—ch03 及更早批次）**874 行**证据仍未判读，属既有欠账，"
        "本轮未代判；该数字由 `semantic_review.py` 报告。`--semantic` 当前实际由"
        "「准入未裁定 41 张」驱动（口径更正见 08-quality.md 第三节），"
        "不把两个数字说成同一门禁的两条失败项。",
    "extra": [
        "## 五、本轮专属边界（ch06）",
        "",
        "- 原始 MinerU OCR 的图版页书影文字（L212-294、L318-358、L364-411、"
        "L429-509、L519-552、L567-571、L698-704）不是本章正文，一律排除取证；"
        "排除了约 250 行书影拉丁文/法文/英文 OCR。",
        "- 跨图注断句不拼接复原；OCR 残句照录但不视为已证成字段"
        "（本轮 5 条 partial 中 2 条由此而来）。",
        "- 6 张 publication 文献卡一律 role=reference，全库一手文献仍为 0；"
        "靠继续读章节无法补，须另找一手全文。",
        "- 本轮新卡只用 type-rules.yml 受控字段组，零新增扩展字段键；"
        "1.3.11 遗留的 10 个扩展键归并方向仍待裁定，本轮未动。",
        "- `work.transport` 已过 ≥5 门槛（13 张已落盘卡 + 1 个仅登记候选对象），"
        "仍待裁定是否转正；`work.lighting` / `procedure.shipbuilding` / "
        "`person.official` 未达标，留空登记。",
    ],
}
