# -*- coding: utf-8 -*-
"""第 7 章证据行级判读裁定（2026-12-07 · 1.3.13）

逐行审阅 04-processing/reports/ch07-review-sheet.txt（996 行 / 68 卡 / 396 证据行）
后的人工语义裁定。本文件只放裁定，不落盘；由 apply_reviews.py --batch ch07 排版写入
03-knowledge/evidence/_review.yml。

口径（沿用 1.3.11 / 1.3.12，本轮不改）
----------------------------------------
- 引文「是否逐字见于原文」已在落盘时用 verify_quotes.py 全量比对过（ch07 十批
  396 条，396 匹配 / 0 不匹配）。本轮判的是第二件事：**语义对位** —— 引文是否
  真的支撑该字段里的那句陈述、字段名与证面是否相称。
- 常规行：字段陈述就是从本章原句摘出/照录，引文即其出处，判 supports / confirmed；
  note 由 apply_reviews.py 按「行号+引文+字段」生成，不写空话。
- 字段值逐字成立 → confirmed；字段归类偏宽、但引文自身是完整可读片段 → HINT 标注，
  **不降格**（参见 ch04/ch05 的 evd-islamic-metal-inlay-004、ch06 的 evd-boulle-style-004）。
- 只有「引文为跨图注/跨书目断行残句，缺主语或缺宾语，以致该字段所要求的信息在
  该行内根本不存在」或「对象/事实错配」才判 partial / pending。本轮 3 条 partial
  全属前一类（L73→L137 人名断裂、L335 改名短语无宾语、L352 引导语无宾语）。
  **不伪造证据行，不改卡片字段，不把 partial 抬成 confirmed 去凑绿。**
- 字段里写有论断、但本卡没有证据行覆盖的，登记进 GAPS 只报不改，属工作流第四步
  「边界审查与发现」的产出，另出报告。
- ch07 专属边界（详见 ch07-type-field-adaptation.md / ch07-boundary-review.md）：
  非正文 168 行（图片链接 / 图注 / 版权行 / 书影 OCR）一律排除取证；五个伪标题
  不作章节标题；五处跨图注/跨页断句（L31→L37、L73→L137、L339→L346、
  L362→L368、L450→L452）不拼接复原；L178 段首残句、L414 缺字占位 $^{2}$、
  L426 页码串入正文「165」、L470 日文假名与中文正文粘连，均照录不补；
  书目断行不擅自补副题、不统一改写异拼。
"""

# ---------------------------------------------------------------------------
# 一、错配 / 不完备行：partial + pending（3 条）
#     3 张卡因「整卡取最低」仍判 unverified，是正确的拦截，不是脚本故障。
# ---------------------------------------------------------------------------
SPECIAL = {
    "evd-guaman-poma-nueva-coronica-002": (
        "partial", "pending",
        "断行残句，著者名不完整。L73 只有「菲利佩·古阿曼·波马·德·阿亚拉（Felipe」，"
        "L137 以「Guamán Poma de Ayala，约1535—约1616年）是土生土长的秘鲁人」接上；"
        "中间隔着 L75-L135《新西班牙风物通志》纳瓦特尔文/拉丁文书影 OCR，人名被图版页"
        "切断。author 字段只取 L137 行内片段，中文名与教名 Felipe 在另一行、且本行末尾"
        "带一个孤立的右括号。按 ch07「跨图注断句不拼接复原」的边界规则，不把两段合并、"
        "不补中文名、不删右括号；本行不视为已完整证成 author。章内 001 行给出的是著作题名，"
        "其余行给的是内容与形制，没有任何一行补出完整著者。判 partial、留 pending；"
        "与 limits 中「照录不补」的处置一致，缺口另登记进 GAPS。"),

    "evd-pennsylvania-gazette-002": (
        "partial", "pending",
        "断行残句 + 证面不足。publisher 要证该报的出版者，L335 引文却止于"
        "「他收购了一家费城报纸，将其改名为」——「改名为」缺宾语，句中没有出现任何"
        "出版者姓名或机构名，「他」承前指富兰克林而本卡 6 行无一处点名。改名后的报名"
        "《宾夕法尼亚公报》在 001 行且归 title_original，按边界规则不跨片段拼接复原。"
        "C353 的 006 行（富兰克林卡）才是同一句的完整形态，但那是另一张卡的证据行，"
        "本卡不能据此充数。publisher 字段在本卡没有任何一行证成，判 partial、留 pending；"
        "与 C353 的 publisher_of 关系边是两件事，关系边的证面注记另见 w5 数据文件。"),

    "evd-hamzanama-004": (
        "partial", "pending",
        "断行残句 + 证面不足。edition 要证该手抄本的版本/版次，L352 引文"
        "「在这间工坊里，最雄心勃勃的作品可能就是」止于系词，缺宾语（书名在 001 行的"
        "title_original），整句还带「可能就是」的推测语气；引文中不含任何卷数、刊年、"
        "版本或抄写信息。本卡 4 行中没有一行落在 edition 上，limits 自己写明本章未给"
        "作者、成书年、卷数或现存藏地。按「不编造复原、不跨片段补宾语」判 partial、"
        "留 pending；字段名与内容不相称本身按 1.3.11 口径只标注，降格的原因是残句"
        "导致字段所要求的信息完全不存在。"),
}

# ---------------------------------------------------------------------------
# 二、行级补充提示：证面边界 / 断句 / 书影排除 / 转述 / 推测 / 异拼 / 宽义用法
#     只给需要额外说明的行；其余行的 note 由 apply_reviews.py 按「行号+引文+字段」生成。
# ---------------------------------------------------------------------------
HINTS = {
    # --- 第一小节：非洲（w1）---
    "evd-benin-kingdom-005":
        "「据传」是本章对奥巴王位世系的传说性叙述，未给史料出处；historiographic_note "
        "记的是本章如此转述，不作史实核定（limits 已说明）。",
    "evd-benin-kingdom-007":
        "evidence_basis 引的是全章开篇「数个非洲部落已经发展出了高度发达的工艺文化」，"
        "是本章的证据语境，不是贝宁王国本身的疆界/年代证据；generic 字段不并入其他字段。",
    "evd-benin-craft-guilds-005":
        "collections 下放的是「他占据着几乎所有的工艺品…允许其他人按照社会等级拥有」，"
        "讲奥巴对工艺品的占有与分配，既非馆藏亦非目录；证面逐字成立，按 1.3.11 口径"
        "只标注不降格（limits 已说明）。",
    "evd-asante-brass-weights-005":
        "what_it_encodes 下放的是「谁拥有或有渠道挑选一组符合自己社会地位的砝码」，"
        "不是砝码刻绘所编码的谚语内容；宽义用法，标注不降格。本章未给重量单位或计量制度。",
    "evd-african-headrest-001":
        "title_original 下放的是「头枕是非洲历史上一件非常流行的家具」这一概述句，"
        "不是题名或原名；本章未给该器类的本地语专名，字段按行内句照录。",
    "evd-african-headrest-004":
        "「一个是宗教或政治功能」承前指本章列举的两项功能之一，本行未给总起句；"
        "不替原文补出「另一种」，另一项在 005 行。",
    "evd-african-headrest-005":
        "visual_features 下放的是「避免弄乱精致的发型」这一实用性，不是外观或形制；"
        "宽义用法，标注不降格。",
    "evd-african-headrest-006":
        "evidence_basis 引 L37 编织垫「垫子通常用芦苇、纸莎草和竹子编织而成」，"
        "与 L31 头枕段之间是 L31→L37 跨图注断句；按边界规则不拼接复原。本行是本章"
        "家居品语境，不是头枕本身的材料证据（limits 已说明）。",
    "evd-asipim-chair-001":
        "「这可能是阿桑特王国特有的埃斯皮孟座椅的雏形」中「可能是」是本章推测，"
        "字段照录，不外推为形制传承定论（limits 已说明）。",
    "evd-asipim-chair-005":
        "format 记的是名称含义（坚固的构造 / 稳定的政权），不是形制；宽义用法"
        "（limits 已说明）。括注「图7.02」只作图版指认，不计为内容证据。",
    "evd-african-craft-tradition-002":
        "「一般」「倾向于」是本章对性别分工的概括，非绝对规则；不抬为制度定论。",
    "evd-african-craft-tradition-006":
        "本行引 L21，本卡其余 5 行引 L27，属跨段取证；「与欧洲行会制度类似的学徒制度」"
        "是本章比较，不作制度同源结论。此行承接 C321 让出的父子/叔舅相传与学徒训练内容，"
        "两张卡不重复计证（C321 limits 已注明）。",

    # --- 第二小节：阿兹特克 / 印加 / 玛雅 / 西属美洲（w2）---
    "evd-aztec-sun-stone-006":
        "「四个矩形则可能代表着…四个纪元」含「可能」，与 007 行「最有可能」同属本章"
        "对用途的连续推测；字段照录，不作神话年表定论（limits 已说明）。",
    "evd-aztec-sun-stone-007":
        "evidence_basis 记「考古学家目前仍没确定它的具体用途，但最有可能的是用于宗教活动」，"
        "是未定用途的推测，不是已证用途；generic 字段只登记本章证据状态。",
    "evd-aztec-pottery-005":
        "「他们对此一无所知」是本章对轮制技术缺席的判断，未给论证或考古材料；"
        "不外推为技术史定论（limits 已说明）。",
    "evd-inca-urpu-paccha-005":
        "「Chicba」按本章原文照录，未核其词源与所指；不改写、不补释义。",
    "evd-inca-urpu-paccha-006":
        "evidence_basis 转述瑞贝卡·斯通·米勒（原文作 Rebbeca Stone Miller）的研究，"
        "不是本章自证；Paccha 的象征含义不抬为考古定论（limits 已说明）。异拼照录不改写。",
    "evd-quipu-003":
        "「不同的颜色可能代表了非数值类的信息」含「可能」，本章明言颜色含义还需继续解读；"
        "不作破译成果陈述（limits 已说明）。",
    "evd-quipu-005":
        "「最近有学者提出，绳结可能也包含着语义信息」是转述性推测，且 visual_features "
        "下放的是语义假说而非外观；宽义用法，只标注不降格。",
    "evd-maya-codices-001":
        "「如今我们称之为古抄本（Codices）」是类名而非单部书题名；本章未给任何一部"
        "古抄本的专名、册数或收藏地，故 publication_year / publisher / edition 留空不造"
        "（limits 已说明）。括注「图7.04」只作图版指认。",
    "evd-maya-codices-002":
        "author 下放的是「抄写员将插图和象形文字绘在上面」这一行为，本章未给任何"
        "抄写员姓名；字段名宽义，按 1.3.11 口径只标注不降格。",
    "evd-maya-codices-003":
        "contents 下放的是「阿兹特克人和印加人亦绘制了相似的古抄本」，对象不是玛雅"
        "古抄本的内容，而是别的文明也制作同类书；证面逐字成立，按 1.3.11 口径只标注。",
    "evd-maya-codices-005":
        "「一些学者称」是转述，Huan 纸与罗马纸/埃及莎草纸的耐用性比较未给出处；"
        "不作定论（limits 已说明）。",
    "evd-sahagun-florentine-codex-003":
        "edition 下放的是「这本书分为 12 个章节，有明显为西班牙入侵辩护的倾向」，"
        "是章节数与倾向评价，不是版次；宽义用法（limits 已说明）。",
    "evd-sahagun-florentine-codex-005":
        "bibliographic_boundary 记手写语言与「2,000 余幅原版版画」，系本章计数、未核原书；"
        "Nahautl 是本章拼法，不统一改写。L75–L135 该书纳瓦特尔文/拉丁文书影 OCR 不是正文，"
        "排除取证（limits 已说明）。",
    "evd-guaman-poma-nueva-coronica-001":
        "「他的著作《新历史与好政府》持有不同观点」中「不同」承前指与萨哈贡等西班牙"
        "叙述相对立，本行未点明参照对象；不据本行补出观点内容。",
    "evd-guaman-poma-nueva-coronica-006":
        "evidence_basis 记「近400幅原版的全页插图…其中不少刻画了西班牙征服者的暴行」，"
        "是本章对手稿内容的描述，不是该书原文引文；文献卡 role=reference，本机无该书全文。",
    "evd-colonial-spanish-craft-guild-003":
        "parent_institution 下放的是「这些美洲的殖民公司会从征服者手上买来大批非洲奴隶"
        "并训练他们」，对象为殖民公司，不是本卡行会的上级机构；limits 已明说两者是两类"
        "组织，按宽义用法只标注，不据此立组织关系边。",
    "evd-colonial-spanish-craft-guild-004":
        "publishing_roles 下放的是非洲奴隶在工坊培训印第安学徒，属培训职能而非出版角色；"
        "宽义用法（limits 已说明）。",
    "evd-colonial-spanish-craft-guild-005":
        "collections 下放的是土著自制陶器/衣物/日用品的产品语境，不是藏品或目录；"
        "宽义用法。",

    # --- 第三小节：新大陆印刷（w3）---
    "evd-casa-de-juan-cromberger-001":
        "official_name 含括注「详见第六章」，但 ch06 并无同名的克伦伯格机构卡；"
        "本轮不凭这句立跨章边，也不据括注补机构信息，待第 6 章回读时再核"
        "（limits 已说明）。",
    "evd-casa-de-juan-cromberger-005":
        "「并在次年发行了第一部书《成人手艺指南》」的「次年」承前指 1539 年末帕布洛"
        "抵墨之后，本行未给年份；按原文照录，不换算为 1540 写进字段。括注「图7.06」"
        "只作图版指认。",
    "evd-antonio-de-espinosa-001":
        "birth_death 取括号内残段「生年不详—1630 年」，不含姓名，属行内连续片段；"
        "不跨行补姓名（limits 已说明）。",
    "evd-vocabulario-castellana-mexicano-005":
        "「这也许是受到了德国字体设计的启发」是推测语气；edition 字段在此记字体源流"
        "推测而非版次，宽义用法，不作字体源流定论（limits 已说明）。",
    "evd-pedro-ocharte-004":
        "associated_institutions 下放的是其子梅尔吉奥继承出版事业，不是机构关联；"
        "宽义用法（limits 已说明）。",
    "evd-pedro-ocharte-005":
        "evidence_basis 引 L145「此前，他在墨西哥城与佩德罗·欧恰特一起工作」中的「他」"
        "指里卡多，本行未点名；只作本章人物关联语境，不并入本卡生平（limits 已说明）。",
    "evd-jesuit-wooden-type-press-004":
        "outputs 引「玻利维亚已知的第一份印刷品约于1613年由一家耶稣会出版社出版」，"
        "是区域印本史实而非本卡工序的产出物；「约」为不确定措辞，照录不精确化。",
    "evd-jesuit-wooden-type-press-006":
        "constraints 下放的是「耶稣会成员在其他国家亦是活跃的印刷商」，属组织分布"
        "而非工序限制；宽义用法（limits 已说明）。",

    # --- 第四小节：北美殖民地（w4）---
    "evd-birchbark-canoe-006":
        "evidence_basis 引 L180 的跨小节概述句，本卡其余 5 行引 L157；属本章给出的"
        "设计知识语境，不是独木舟形制证据。与 C340 的 L180 引文是本行内不同句子，"
        "不构成引文复用。",
    "evd-plains-tipi-001":
        "title_original 下放的是「发明了一种轻便可携带以供居住的圆锥形帐篷」整句，"
        "不是专名；本章未给该帐篷的本地语名称。",
    "evd-enslaved-artisan-labor-001":
        "「正如詹姆斯·波特（James Porter）所言」是本章转述，未给著作完整书目；"
        "thesis 记的是本章如此引述，不外推为该学者原文（limits 已说明）。",
    "evd-enslaved-artisan-labor-002":
        "「将…关系分成了四种类型」是转述杰尼根的分类，本行只给分类数与分类对象，"
        "不据本行补出具体类型（第三、四种见 GAPS）。",
    "evd-enslaved-artisan-labor-005":
        "evolution 只列第一、二种类型（「第一种…第二种…」），第三、四种未落证据行、"
        "只在 desc 里叙述；按「不删只标」登记缺口，不补造类型行。",
    "evd-new-england-self-sufficiency-004":
        "constitutive_terms 下放的是 1635 年移民数量与清教徒身份，不是概念构成项；"
        "宽义用法，标注不降格。",
    "evd-new-england-self-sufficiency-006":
        "critique 取 L196 对改良性质的判断「朴素的手工改进，而非传统手艺」，与 C343 的"
        "L196 人物身份句、C344 的 L194 功能优先句互不重叠，三卡不共用同一引文"
        "（limits 已说明）；属跨小节取证。",
    "evd-colonial-improved-axe-005":
        "creator 记的是「既不是工匠也不是工程师，他们是务实的普通人」这一否定式身份，"
        "本章未给任何改良者姓名；宽义用法，不外推具体制作者（limits 已说明）。",
    "evd-colonial-functionalism-004":
        "「这与平原印第安人传统的工具改良思路类似」是本章类比，不作影响关系定论；"
        "influence 字段只记本章对照，本轮不据此立边。",
    "evd-william-and-mary-style-002":
        "definition 下放的是「1700 年新任皇家总督向殖民地引进…巴洛克风格家具」这一"
        "事件句，不是风格定义；宽义用法（limits 已说明）。",
    "evd-william-and-mary-style-005":
        "related_terms 下放的是「遵循了英国家具工匠格利特·杰森的设计思想」，是人物"
        "影响而非相关术语；生卒按原文照录、未核其作品（limits 已说明）。",
    "evd-queen-anne-style-003":
        "「借鉴自希腊和罗马」是本章判断，不作源流定论（limits 已说明）。",
    "evd-queen-anne-style-006":
        "evidence_basis 只取句首引导语「殖民地另一种典雅的家具风格是」，是 L202 行内"
        "短片段、无谓语宾语；generic 字段只作本章语境，不视为已证成风格定义"
        "（limits 已说明）。",
    "evd-windsor-chair-colonies-002":
        "format 下放的是「代表着流行的第三种风格，这种风格最终也被认定为美国殖民地风格」，"
        "是风格归属而非形制；「第三种」承前指前两风格之后，本行未列，且本章未给认定者"
        "与年代（limits 已说明）。",

    # --- 第五小节：英属北美印刷与富兰克林（w5）---
    "evd-bay-psalm-book-002":
        "publisher 下放的是「英国锁匠史蒂芬·戴…成立了坎布里奇印刷厂」，本章未明言"
        "其即为《海湾圣诗》的出版者；字段名宽义，只标注不降格。L216–L241 英文标题页"
        "书影是 OCR，不是正文，不据以辨认书名或年代（limits 已说明）。",
    "evd-bay-psalm-book-004":
        "bibliographic_boundary 引 L243「他们的业务效仿英国印刷同行的生意模式…」，"
        "对象是该印刷厂的一般业务，不是本书的版本边界；跨页取证（L214→L243，中间"
        "L216–L241 为标题页书影，排除且不拼接）。",
    "evd-caslon-type-colonies-001":
        "term_original 为行内短片段「卡斯隆体」，本章未给字样样本、字号谱系或铸造年份；"
        "按行内片段照录（limits 已说明）。",
    "evd-caslon-type-colonies-003":
        "「最终应用到了《独立宣言》上」据 L243；L253–L331《独立宣言》全文书影是 OCR "
        "残文，不作证据行、不据其辨认字体（limits 已说明）。括注「图7.12」只作图版指认。",
    "evd-caslon-type-colonies-005":
        "related_terms 引 L335 富兰克林选字体句，属跨小节取证；「巩固了这种字体在美国"
        "印刷业中的主导地位」是本章判断，且下放的是人物用例而非相关术语。",
    "evd-colonial-printing-control-005":
        "critique 下放的是 18 世纪二三十年代印刷业急速扩张的时段转折，不是批评或争议；"
        "宽义用法（limits 已说明）。",
    "evd-colonial-printing-control-006":
        "influence 下放的是出版社地理扩张（波士顿→费城、纽约），不是影响关系；"
        "宽义用法。",
    "evd-publik-occurrences-001":
        "title_original 的西文题名照录本章异拼「Domestik」，不统一改写为 Domestic；"
        "「首份报纸」是本章判断（limits 已说明）。",
    "evd-boston-news-letter-002":
        "author 引文止于「发行了」，宾语（报名）在 001 行；按边界规则不跨片段拼接，"
        "本行只证坎贝尔其人、身份与年代。",
    "evd-boston-news-letter-005":
        "edition 引 L333「双侧分栏格式，报头则使用大号字体置顶」，跨小节取证（其余行"
        "引 L251）；该句讲当时美国报纸的一般版式，不是本报版次，宽义用法"
        "（limits 已说明）。",
    "evd-benjamin-franklin-printer-006":
        "与 C354 的 002 行同出 L335 收购改名句，但两卡引文不相同、证面不同（本行证"
        "收购年份与经营事实，C354 证改名动作）；publisher_of 关系边据收购经营事实立，"
        "原文未出现「出版商」字样，按证面边界标注（w5 关系注记已说明）。",
    "evd-pennsylvania-gazette-005":
        "edition 引 L346「他把广告分散于报纸中…」，是 L339→L346 跨图注断句之后的正文；"
        "edition 字段记排版做法而非版次，宽义用法。1758 年「采用更大的纸张，并扩展至"
        "三个分栏」因断句被排除，不写入字段（limits 已说明）。",
    "evd-join-or-die-cartoon-002":
        "creator 引「他在1754年创作了此漫画，并将其刊载于《宾夕法尼亚公报》上」，"
        "「他」承前指富兰克林，本行未点名；创作归属由 C353 的 creator_of 与本卡的"
        "created_by 两端镜像共同成立，两端都取自 L335 同段。",
    "evd-join-or-die-cartoon-005":
        "「这可能是美国的首份政治漫画」是推测，字段照录，不作「首份」定论"
        "（limits 已说明）。",

    # --- 第六小节：印度 / 莫卧儿 / 中印贸易（w6）---
    "evd-jamdani-textile-002":
        "medium 下放的是「到了16世纪，在棉织品主产区之一的孟加拉」这一产区与年代"
        "语境，不是纤维成分；宽义用法（limits 已说明）。",
    "evd-mughal-court-workshops-004":
        "publishing_roles 下放的是阿克巴及继承者为纺织品、木器、珠宝、武器、金属器、"
        "玉器设立专门工坊，属职能分工而非出版角色；宽义用法。",
    "evd-mughal-court-workshops-007":
        "location 引「除了为艺术家设置宫廷工坊之外」是句首让步状语，不含任何地点；"
        "本章未给工坊地点（limits 已说明），只标注并登记缺口，不外推地名。",
    "evd-hamzanama-003":
        "「1,400 幅图画」「耗时15年」是本章计数，未核原书；括注「彩图17」只作图版"
        "指认，不计为内容证据（limits 已说明）。",
    "evd-taj-mahal-001":
        "building_type 下放的是「作为世界上最伟大的建筑和工艺的结合体之一」这一评价句，"
        "不是建筑类型词；「这座宏伟的陵墓」出现在 002 行（built_when），本行不替字段"
        "补类型（limits 已说明）。",
    "evd-taj-mahal-002":
        "L357 图注作「1632—1653 年」、L354 正文作「1632至1648年」，两者不一致；"
        "按「图注不作证据行」只取正文，差异照录不改写、不裁定、不取中值"
        "（limits 已说明）。",
    "evd-indo-european-furniture-001":
        "term_original 下放的是「一种新的印欧风格开始显现，而后又反过来影响了欧洲」"
        "整句，不是术语原形；本章未给该风格的专名（limits 已说明 term_original 偏长）。"
        "括注「图7.15」只作图版指认。",
    "evd-indo-european-furniture-005":
        "related_terms 引 L370 英国势力扩张句，跨小节取证（其余行引 L362）；"
        "科罗曼德海岸的荷兰影响因断句排除，未写入字段（limits 已说明）。",
    "evd-surat-shipbuilding-limits-004":
        "「正如伊尔凡·哈比卜（Irfan Habib）所记载的那样」是转述，本章未给其著作"
        "完整书目（见本章参考文献 C385）；critique 记的是本章如此转述，不外推为该学者"
        "原文（limits 已说明）。",
    "evd-calico-trade-004":
        "visual_features 下放「印度生产商也根据外国人的品位供应花纹布匹」，是供货"
        "取向而非外观纹样；宽义用法（limits 已说明）。",
    "evd-calico-trade-005":
        "year 下放「17 世纪英国与印度贸易关系开始升温…」，是贸易时段而非器物年代；"
        "宽义用法。1720/1721 两项法案只作本章叙述，未核法令原文（limits 已说明）。",
    "evd-goa-printing-press-006":
        "collections 下放「出版社把葡文原文的活字和泰米尔字母的雕版混合在了一起」，"
        "是混排工艺而非藏品；宽义用法（limits 已说明）。",
    "evd-goa-printing-press-007":
        "「这是印度语中的第一套金属活字」是本章判断；evidence_basis 只登记本章给出的"
        "证据语境，不抬为技术史定论。",

    # --- 第七小节：明清中国（w7）---
    "evd-ming-blue-and-white-002":
        "definition 是行内短片段「最流行的装饰需要结合釉」，不构成「青花」的定义；"
        "本章未给该术语的释义（limits 已说明），只标注并登记缺口。",
    "evd-ming-blue-and-white-003":
        "「一定程度上受到波斯陶瓷风格的影响」是本章判断，不作源流定论"
        "（limits 已说明）。",
    "evd-jingdezhen-modular-production-003":
        "「制作一件瓷器的工匠多达70人」是 18 世纪早期一位耶稣会传教士的记载，本章"
        "未给其姓名或著作；属转述，不抬为独立统计（limits 已说明）。",
    "evd-jingdezhen-modular-production-006":
        "quality_checks 下放「景德镇完成瓷器制作后，大部分的装饰交由专业工坊中的"
        "艺术家完成」，是工序衔接而非质量检验；宽义用法（limits 已说明）。",
    "evd-ming-qing-furniture-workshops-002":
        "「与法国路易十四时期的哥白林厂作用类似」是本章类比，不作制度同源结论；"
        "ch06 已建 gobelins-manufactory，本轮不据此立跨章边（limits 已说明）。",
    "evd-xianqing-ouji-004":
        "edition 下放「李渔提倡家居装饰的原创性，极力主张室内陈设应当时常变更」，"
        "是具体主张而非版次；bibliographic_boundary 行同理（limits 已说明）。"
        "L406 只说「有关室内装饰的一部研究著作」，未明言即《闲情偶寄》，不作书名证据。",
    "evd-xianqing-ouji-006":
        "evidence_basis 记李渔辞官与园艺、织物、家具制作经验，属本章人物语境，"
        "不是该书版本或内容证据；文献卡 role=reference，本机无该书全文。",
    "evd-li-yu-warm-chair-005":
        "creator 只取「李渔也提倡实用性」这一短片段，不含制作者身份或制作行为；"
        "制作者线索在 001 行「他设想了…」，本行不替补（limits 已说明）。",
    "evd-li-yu-warm-chair-006":
        "evidence_basis 引「是身也，事也，床也，案也…总以一物焉代之。」为本章所引"
        "古文；译者注标其出处为《闲情偶寄·器玩部》，但 L406 正文只称「有关室内装饰的"
        "一部研究著作」，未明言即《闲情偶寄》，不据此为 C368 补书名证据"
        "（limits 已说明）。",

    # --- 第八小节：日本（w8）---
    "evd-japanese-za-guild-001":
        "L414 的「座」字被 OCR 记作 $^{2}$，出现 4 处；按「照录不补」原则，本卡只取"
        "行内不含占位符的连续片段，译者注（座 / za / 同业组合）写入 desc 但不作证据行，"
        "不跨占位符拼接复原（limits 已说明）。",
    "evd-japanese-za-guild-004":
        "collections 下放的是工种清单（鞋、马鞍、伞、毛笔、弓箭、草席、篮筐、纸张、"
        "陶瓷、盔甲、刀剑），不是藏品；宽义用法。",
    "evd-japanese-za-guild-005":
        "publishing_roles 下放的是与欧洲行会的比较（日本行会不能获取官方认证或批准），"
        "不是出版角色；宽义用法。",
    "evd-japanese-za-guild-007":
        "location 引「（Ginza）的意思是银座，亦即银制品贸易行会的所在地」，是词语"
        "释义而非「座」行会的地点；本章未给行会的具体所在地（limits 已说明）。",
    "evd-oda-nobunaga-reforms-004":
        "associated_institutions 下放的是开放行会、免税政策与商业融资渠道，不是机构"
        "关联；宽义用法（limits 已说明）。",
    "evd-oda-nobunaga-reforms-005":
        "representative_works 下放的是火器应用与长枪/火枪结合的战术，不是著作；"
        "「第一次将火器应用于战事」是本章判断，未给战例（limits 已说明）。",
    "evd-atakebune-ironclad-002":
        "「这是历史上的第一艘铁甲战船」是本章判断，不作技术史定论（limits 已说明）。",
    "evd-atakebune-ironclad-003":
        "format 下放的是「装备上火炮和大口径步枪之后…击败了敌方的木质船」这一战果，"
        "不是形制；宽义用法（limits 已说明）。",
    "evd-uchigatana-daisho-002":
        "format 下放的是「相比为骑兵设计的长利刃太刀更短」这一比较句，不是形制数据；"
        "L426 行首串入页码「165」，跨页断句已排除，前半蒙古来袭与铸剑改良句只写入 desc"
        "（limits 已说明）。",
    "evd-uchigatana-daisho-005":
        "「被一些人认为是日本铸剑的黄金时期」是转述性评价；evidence_basis 只作本章"
        "语境，不抬为定论。",
    "evd-seto-ceramics-004":
        "parent_institution 下放的是加藤景正约 1227 年赴中国学习陶瓷技术，是创始者"
        "事迹而非上级机构；宽义用法（limits 已说明）。",
    "evd-seto-ceramics-006":
        "publishing_roles 下放的是「古代日本的陶艺六都」称号，不是出版角色；"
        "另外五城本章未列名，不补（limits 已说明）。",
    "evd-sen-rikyu-tea-aesthetics-004":
        "associated_institutions 下放的是独立茶室的构想，不是机构关联；宽义用法"
        "（limits 已说明）。",
    "evd-sen-rikyu-tea-aesthetics-005":
        "representative_works 下放的是极简、不对称的茶具风格，不是著作；L436 茶室"
        "双入口、低门楣、石灯等句写入 desc，未单列字段（limits 已说明）。",

    # --- 第九小节：乐烧 / 家纹 / 长崎 / 嵯峨本 / 浮世绘 / 朝鲜（w9）---
    "evd-raku-ware-004":
        "outputs 下放的是「特殊烧制技术流传到了后世，形成了日本陶瓷生产的独特风格」，"
        "是技术传承而非工序产出物；宽义用法（limits 已说明）。",
    "evd-raku-ware-005":
        "「其中『Raku』意为『欣赏、放松』」是本章释义，不作语源考订；evidence_basis "
        "只登记本章语境（limits 已说明）。",
    "evd-japanese-mon-crests-002":
        "「和欧洲的纹章盾类似」是本章类比，不作符号学同源结论；受控 term 六个子类中"
        "classification 与家族纹饰不合，sub_type 留空并进 term.emblem 候选池"
        "（limits 已说明）。",
    "evd-jesuit-press-nagasaki-004":
        "collections 引「以及葡萄牙耶稣会教父诺昂·罗德格斯的日语词典和语法著作」，"
        "以「以及」承 003 行，是出版物而非藏品；宽义用法（limits 已说明）。",
    "evd-saga-books-001":
        "title_original 下放的是「他们的书籍根据印刷所在地命名，即京都的左贺区（Saga）」，"
        "是命名说明而非题名；「左贺区」按本章译名照录，不改写为通称「嵯峨」"
        "（limits 已说明）。",
    "evd-saga-books-002":
        "author 下放的是本阿弥光悦与角仓素庵的身份介绍，本章未明言二人即为嵯峨本的"
        "作者/刊行者；跨页断句使本阿弥光悦的中西文名与生卒无法在同一行内完整取证，"
        "按边界规则不补、不合并（limits 已说明）。",
    "evd-saga-books-006":
        "evidence_basis 引 L454《伊势物语》活字美学句，属跨小节取证；图 7.19 图注与"
        "L458–L469《伊势物语》日文假名书影只作图版指认、排除取证（limits 已说明）。",
    "evd-ukiyo-e-001":
        "L470 行首「かし衣き所もれりれが生まえ進い」与 L458–L469 是《伊势物语》日文"
        "假名书影 OCR 与中文正文粘连；按边界规则只取中文正文片段，假名部分排除、"
        "不拼接复原；L456「插图也越来越普遍，一些」亦为断句，未取（limits 已说明）。",
    "evd-ukiyo-e-002":
        "definition 下放「雕版彩色印刷术是此时期一大重要发展」，是技术史评价而非"
        "「浮世绘」的定义；宽义用法，标注不降格。",
    "evd-korean-metal-type-003":
        "process_steps 下放的是「由于在铜质钟、雕像和造币上的经验与成就，朝鲜在金属"
        "活字制作技术上也有其优势」，是技术优势而非工序步骤；宽义用法"
        "（limits 已说明）。",
    "evd-korean-metal-type-006":
        "quality_checks 下放「朝鲜的活字印刷早于德国，这标志着排版印刷术源于东亚」，"
        "是史学结论而非质量检验；L482 未给论证文献，不抬为定论，也不与 ch06 古腾堡"
        "活字体系合并或立跨章 supported 边（单源封顶，limits 已说明）。",
    "evd-hangul-003":
        "「不是线性书写，而是以字块集合形成音节」是本章描述，不作文字学定论；"
        "本章未给字母数量、字形表或颁行文书名称（limits 已说明）。",

    # --- 第十小节：本章参考文献书目卡（w10）---
    "evd-sieber-african-furniture-002":
        "author 取 L508 书目行片段「Sieber, Roy.」，003 行的「1980.」取同一行；"
        "均属本章书目著录，不是该书正文引文。文献卡 role=reference，本机无该书全文。",
    "evd-sieber-african-furniture-004":
        "contents 引 L490 文献综述长行中书名之后的谓语片段，以「中」起头，主语（书名）"
        "在本行前半；按边界规则不跨片段拼接复原，只证本章对该书的评价与用途定位，"
        "不是该书原文内容（limits 已说明）。",
    "evd-pulos-american-design-ethic-004":
        "contents 同为 L490 文献综述残句「中介绍了美洲殖民地期间的手工艺发展」，"
        "L490 只给简题与一句用途定位，不外推为本章逐条引用；且 C341/C342 的论述"
        "未标明引自本书，故不立关系边（limits 已说明）。",
    "evd-habib-technology-medieval-india-004":
        "contents 同为 L490 残句；L490 作「哈比布」、L372 作「哈比卜」，两种译名按"
        "各自原文照录、不统一改写（limits 已说明）。",
    "evd-kornicki-book-in-japan-005":
        "bibliographic_boundary 引 L561「A Cultural History from the Beginnings to the "
        "Nineteenth Century. Leiden: Brill」，是 L559 书目断行的后半；按「书目断行不"
        "擅自补副题、不拼接复原」只取行内片段。L490 作「彼得·弗兰西斯·科尼克基」、"
        "L450 作「彼得·科尼克基」，两种称谓照录不统一改写（limits 已说明）。",
    "evd-kornicki-book-in-japan-006":
        "evidence_basis 引 L559「The Book in Japan:」止于冒号，副题被书目断行截到 "
        "L561；按边界规则不跨断行复原成连续书目行，本行只证题名首段出现在本章书目行，"
        "不证副题（limits 已说明）。",
    "evd-oswald-printing-in-americas-004":
        "contents 只取 L490 并列句末的共同谓语「中，介绍了拉丁美洲早期印刷业的相关"
        "问题」，该谓语同时指向贝穆德斯与奥斯瓦尔德两书；本卡不把对贝穆德斯的评价"
        "挪到奥斯瓦尔德名下（limits 已说明）。L512→L517 贝穆德斯书目断行按门槛只"
        "登记 hold、未建卡。",
}

# ---------------------------------------------------------------------------
# 三、字段—证据缺口（只报不改，不伪造证据行）
#     (slug, 字段, 字段里没有证据行覆盖的论断 / 证面缺口, 原文位置)
# ---------------------------------------------------------------------------
GAPS = [
    ("guaman-poma-nueva-coronica", "author",
     "L73「…（Felipe」与 L137「Guamán Poma de Ayala…）」被 L75-L135 图版书影切断；"
     "author 行只余西文姓与孤立右括号，中文名与教名不补、不拼接", "S1 L73 / L137"),
    ("pennsylvania-gazette", "publisher",
     "引文止于「将其改名为」，缺宾语、无出版者姓名；本卡 6 行无一给出出版者，"
     "完整句在 C353 的 006 行但属另一张卡", "S1 L335"),
    ("hamzanama", "edition",
     "引文止于「最雄心勃勃的作品可能就是」，缺宾语且带推测语气；本卡 4 行无一落在"
     "版本/版次上", "S1 L352"),
    ("mughal-court-workshops", "location",
     "引文「除了为艺术家设置宫廷工坊之外」是句首让步状语，不含地点；本章未给工坊地点",
     "S1 L354"),
    ("queen-anne-style", "evidence_basis",
     "只取句首引导语「殖民地另一种典雅的家具风格是」，无谓语宾语", "S1 L202"),
    ("taj-mahal", "building_type",
     "下放的是「世界上最伟大的建筑和工艺的结合体之一」评价句，不含类型词；"
     "「陵墓」一词在 002 行（built_when），不跨字段回填", "S1 L360 / L354"),
    ("li-yu-warm-chair", "creator",
     "只取「李渔也提倡实用性」短片段，无制作者身份或制作行为；制作者线索在 001 行",
     "S1 L406"),
    ("ming-blue-and-white", "definition",
     "「最流行的装饰需要结合釉」是行内短片段，不构成「青花」的术语释义", "S1 L382"),
    ("ukiyo-e", "definition",
     "「雕版彩色印刷术是此时期一大重要发展」是技术史评价，不是「浮世绘」的定义",
     "S1 L470"),
    ("japanese-za-guild", "location",
     "下放的是 Ginza 词源释义，本章未给「座」行会的具体所在地；且 L414 有 4 处 "
     "$^{2}$ 缺字占位", "S1 L414"),
    ("colonial-spanish-craft-guild", "parent_institution",
     "引文对象是殖民公司购买并训练非洲奴隶，不是本卡行会的上级机构；两类组织不混",
     "S1 L61"),
    ("maya-codices", "author",
     "本章未给任何抄写员姓名，author 行只记「抄写员将插图和象形文字绘在上面」这一行为",
     "S1 L65"),
    ("enslaved-artisan-labor", "evolution",
     "只列第一、二种类型，第三、四种类型未落证据行、只写入 desc", "S1 L186"),
    ("sahagun-florentine-codex", "edition",
     "下放的是「分为 12 个章节…为西班牙入侵辩护的倾向」，不是版次；本章未给出版地、"
     "出版年、出版社或现存版本", "S1 L71"),
    ("xianqing-ouji", "edition / bibliographic_boundary",
     "两字段记的都是李渔的具体主张，本章未给《闲情偶寄》卷数、刊年、版本或出版社；"
     "L406 只称「有关室内装饰的一部研究著作」，不据以为本书补书名证据",
     "S1 L404 / L406"),
    ("kornicki-book-in-japan", "bibliographic_boundary",
     "L559 止于「The Book in Japan:」、L561 才是副题与出版项，书目断行不拼接复原",
     "S1 L559 / L561"),
    ("sieber-african-furniture", "contents",
     "L490 文献综述残句只给本章对该书的评价，本机无该书全文，不视为该书内容证据",
     "S1 L490"),
    ("pulos-american-design-ethic", "contents",
     "L490 残句只给一句用途定位，本章 C341/C342 的论述未标明引自本书", "S1 L490"),
    ("habib-technology-medieval-india", "contents",
     "L490 残句只给一句用途定位；哈比布/哈比卜两种译名不统一改写", "S1 L490 / L372"),
    ("korean-metal-type", "quality_checks",
     "下放的是「早于德国…源于东亚」这一史学结论，L482 未给论证文献；"
     "与 ch06 古腾堡活字体系不合并、不立跨章 supported 边（单源封顶）", "S1 L482"),
    ("asante-brass-weights", "what_it_encodes",
     "下放的是「谁拥有/挑选砝码」，本章未给砝码谚语造型所编码的具体含义；"
     "且未给重量单位或计量制度", "S1 L29"),
    ("benin-craft-guilds", "collections",
     "下放的是奥巴占有与按社会等级分配工艺品，非藏品目录；本章未给行会章程或人数",
     "S1 L19"),
]

# ---------------------------------------------------------------------------
# 四、报告用的批次说明（由 apply_reviews.py 消费）
# ---------------------------------------------------------------------------
SPECIAL_KIND = {
    "evd-guaman-poma-nueva-coronica-002": "断行残句：著者名跨图版页断裂",
    "evd-pennsylvania-gazette-002": "断行残句：publisher 无出版者名",
    "evd-hamzanama-004": "断行残句：edition 无版次信息",
}

REPORT = {
    "sheet": "ch07-review-sheet.txt（996 行 / 68 卡 / 396 证据行）",
    "quote_note": "ch07 十批共 396 条引文逐字比对，396 匹配 / 0 不匹配",
    "section_intro":
        "字段里写有明确论断、但本卡没有证据行覆盖，或字段名与证面明显不相称的位置。"
        "这些**不是**可以靠再填一条判读补上的，而是本轮取证时就没有落行；\n"
        "按手册「不删只标」登记，供下一轮回到原文补证或收窄字段措辞。",
    "gap_intro":
        "包含 3 条已判 partial / pending 的断行残句位置，以及字段名与证面不相称"
        "（或字段要求的信息根本未落行）但仍判 confirmed 的位置；\n后者按 1.3.11 已确立"
        "的口径只标注、不降格，判读 note 里已逐条写明证面边界。",
    "field_empty_note":
        "本轮 68 张卡落盘时按「每字段至少一条逐字证据行」收紧，机械检出"
        "**整字段无证据行 0 处**；下表为空表不是漏检。第三节 3B 的 22 条"
        "是逐行语义审读发现的证面缺口与字段归类错配，与 3A 不同类，不混算。",
    "gap_section_title": "3B 全集：证面缺口与字段错配",
    "gap_column_head": "缺证据行覆盖 / 证面不成立之处",
    "status_note":
        "历史章节（ch01—ch03 及更早批次）**874 行**证据仍未判读，属既有欠账，"
        "本轮未代判；该数字由 `semantic_review.py` 报告。`--semantic` 当前实际由"
        "「准入未裁定 41 张」驱动（口径更正见 08-quality.md 第三节），"
        "不把两个数字说成同一门禁的两条失败项。",
    "extra": [
        "## 五、本轮专属边界（ch07）",
        "",
        "- 原始 MinerU OCR 的非正文共 168 行（图片链接 / 图注 / 版权行 / 书影 OCR），"
        "主要书影段为：萨哈贡《新西班牙风物通志》纳瓦特尔文与拉丁文 L75-L135、"
        "弗吉尼亚独木舟拉丁文书影 L161-L171、《海湾圣诗》标题页 L216-L237、"
        "《独立宣言》全文 L253-L327、《伊势物语》日文假名 L458-L469；一律排除取证。",
        "- 五个伪标题（如 `## 11070`、`# Lintrium conficiendorum ratio.`、"
        "`# IN CONGRESS, JULY 4, 1776...`）不作章节标题；五处跨图注/跨页断句"
        "（L31→L37、L73→L137、L339→L346、L362→L368、L450→L452）不拼接复原；"
        "L178 段首残句、L414 缺字占位 `$^{2}$`、L426 页码串入正文「165」、"
        "L470 日文假名与中文正文粘连，均照录不补。",
        "- 书目断行不擅自补副题、不统一改写异拼：Nahautl / Rebbeca Stone Miller / "
        "Domestik / 哈比布—哈比卜 / 左贺区—嵯峨 / 科尼克基两种称谓，均按各自原文照录。",
        "- 68 张新卡只用 `type-rules.yml` 受控字段组，**零新增扩展字段键**；"
        "1.3.11 遗留的 10 个扩展键归并方向仍待裁定，本轮未动。",
        "- `publication` 文献卡一律 `role=reference`，全库一手文献仍为 0；"
        "靠继续读章节无法补，须另找一手全文。",
        "- 候选池：`work.transport` 15 张已落盘卡 + 1 个仅登记候选对象（已过 ≥5，"
        "转正待裁定）；`work.diagram` 2 个对象；新建 `work.weight` / `work.shelter` / "
        "`term.emblem` 各 1 个，均未达标，`sub_type` 留空。",
        "- `adapt_types.py` 的 `field_layer_violation` 107 = 历史 74 + ch07 新卡 33"
        "（`title_original` ×32、`historiographic_note` ×1）；这些键在 "
        "`type-rules.yml` 中已是受控 core 字段，属旧表 `LAYER_VIOLATIONS` 口径冲突。"
        "本轮只报告，不改脚本、不改卡片，留待裁定。",
        "- 待用户裁定项（本轮一律未动）：`work.transport` 是否转正、10 个扩展键"
        "归并方向、三类同义键是否一次性归并、`LAYER_VIOLATIONS` 旧表与受控字段表"
        "是否统一口径、是否继续读第 8 章。",
    ],
}
