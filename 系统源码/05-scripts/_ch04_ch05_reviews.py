# -*- coding: utf-8 -*-
"""第 4、5 章证据行级判读裁定（2026-12-07 · 1.3.11）

逐行审阅 04-processing/reports/_ch04-ch05-review-sheet.txt（822 行 / 71 卡 / 344 证据行）
后的人工语义裁定。本文件只放裁定，不落盘；由 apply_reviews.py 排版写入
03-knowledge/evidence/_review.yml。

口径
----
- 引文「是否逐字见于原文」已在落盘时用 verify_quotes.py 全量比对过（ch04 157 条、
  ch05 187 条，均逐字匹配）。本轮判的是第二件事：**语义对位** —— 引文是否真的
  支撑该字段里的那句陈述。
- 常规行：字段陈述就是从本章原句摘出/改写，引文即其出处，判 supports / confirmed；
  note 必须写明行号、引文节选、所证字段与证面边界，不写空话。
- 错配或不完备行：判 partial / pending，note 写清错在哪、缺什么。**不伪造证据行，
  不为了让整卡变绿而把 partial 抬成 confirmed。**
- 字段里写有论断、但本卡没有证据行覆盖的，登记进 GAPS 只报不改，属工作流第四步
  「边界审查与发现」的产出，另出报告。
"""

# ---------------------------------------------------------------------------
# 一、错配 / 不完备行：partial + pending（7 条）
# ---------------------------------------------------------------------------
SPECIAL = {
    "evd-carolingian-minuscule-002": (
        "partial", "pending",
        "引文只到「约3世纪左右出现了两种新样式：一是希腊人发明的安色尔字体开始复兴」，"
        "证的是「3 世纪出现新样式、其一为安色尔字体复兴」。字段 historical_usage 另外还写了"
        "「安色尔是随性绘制的大写字母，比罗马方正字体和粗糙大写体更适合书写」以及"
        "「半安色尔字体在基准线上下有上升和下降的笔触」，这两点都不在本行引文里，"
        "本卡也没有其他证据行覆盖。单行不足以证整字段，判 partial、留 pending。"),

    "evd-islamic-aniconic-decoration-006": (
        "partial", "pending",
        "引文给的是「宣布阿拉伯语为伊斯兰教官方语言，同时颁布法令用阿拉伯语书写统治者的名字"
        "替换硬币上统治者的肖像」，证的是法令本身。字段 critique 另外断言「7世纪末期」以及"
        "「这个法令同罗马帝国对君主的膜拜形成强烈对比，后者硬币上都印有君主肖像」——"
        "年代与罗马对比两句都不在本行引文中，本卡也无其他行覆盖。判 partial。"),

    "evd-arabic-calligraphy-standardization-006": (
        "partial", "pending",
        "对象对、事实不对。引文是「在创建阿拉伯书法现代风格的过程中，第三个重要人物便是"
        "雅古特·穆斯泰阿绥米（Yaqut al-Mustasimi，13世纪早期—1298年）」，只证人物身份、"
        "次序与生卒；字段 evolution 要证的是「雅古特对书写工具进行了改良，如缩短了盖兰的笔尖，"
        "从而可以写出更为精细且多变的线条」。该改良行为在 L153 后段，本卡未落证据行。"
        "判 partial，并登记为待补证据，不外推为已证实。"),

    "evd-islamic-glazed-ceramics-006": (
        "partial", "pending",
        "引文「其典型作品是药罐（albarello，译者注：阿尔巴雷洛罐），这最初是一种药店用来"
        "装药膏和草药的马略卡陶罐」只证药罐是什么、最初用途。字段 evolution 另断言"
        "「从15世纪上半叶开始，这种陶罐逐渐在佛罗伦萨、法恩扎及其他地区生产制造」，"
        "本行不含该传播路径与年代，本卡也无其他行覆盖。判 partial。"),

    "evd-islamic-automatic-control-004": (
        "partial", "pending",
        "引文证「其中一个喷水器可以交替喷出盾形或百合花形的水流」及双喷头改良型；"
        "字段 products 另外写「兄弟几人还预想了首个风力驱动的喷泉」，本行引文不含，"
        "本卡也无其他行覆盖。判 partial，风力喷泉一句暂不视为已证。"),

    "evd-lucas-industrial-milling-004": (
        "partial", "pending",
        "引文「并将其同工业革命何时兴起的问题联系起来」证的是作者的研究问题意识"
        "（把水磨材料接到工业革命起源之争上）。字段 significance 写「中世纪欧洲工业革命调查」，"
        "那是书名副标题的中译，两者同源但不是同一断言；单行不足以支撑该概括。"
        "判 partial，等补 L208 完整副标题或改字段措辞，不直接抬成 confirmed。"),

    "evd-thule-culture-001": (
        "partial", "pending",
        "对象错配。本卡主题是图勒文化（thule-culture），但 period 字段与本行引文写的却是"
        "「在公元前 500 年至公元 1500 年期间……被称为多塞特（Dorset）文化」——证的是"
        "多塞特文化的时段，不是图勒文化。本卡 002 才给出图勒/原始因纽特人的"
        "公元 1000 年—13 世纪线索。把前序文化时段当作本卡 period 会外推出"
        "「图勒文化始于前 500 年」的错误结论，判 partial、留 pending，待拆卡或改 period 措辞。"),
}

# ---------------------------------------------------------------------------
# 二、行级补充提示：证面边界 / 引文复用 / 转述 / 译名 / 残句 / 归纳
#     只给需要额外说明的行；其余行的 note 由 apply_reviews.py 按「行号+引文+字段」生成。
# ---------------------------------------------------------------------------
HINTS = {
    "evd-medieval-global-framing-005":
        "字段 evolution 前半「差距不断加大、地区差异愈发显著」未单独落行；本行只证"
        "「权力开始有选择地集中于某些地区」这一收束句，须与 001–004 合看才见全章框架。",
    "evd-mechanical-timekeeping-001":
        "这是本章转述芒福德《技术与文明》的论断（本卡 004 行点明出处）。卡内作为 thesis 记录的是"
        "「本章如此主张」，不外推为已被独立证实的经济史定论。",
    "evd-medieval-horse-gear-004":
        "本行只证「拖力增长到此前公牛拖力的三到四倍」；字段 parameters 中「马匹颈圈最早起源于中国」"
        "「第一款胸部颈圈马具于 8 世纪被引入欧洲」未落证据行，见缺口清单。",
    "evd-guild-system-003":
        "membership 字段含大师 / 雇佣工 / 学徒三层，本行只证学徒一层"
        "（10 到 12 岁、依附雇佣工受其合法监护），前两层在字段句首、本卡无独立证据行。",
    "evd-guild-system-006":
        "critique 字段前半「规则限制创新空间 / 可认为是中世纪经济停滞的原因」未落证据行；"
        "本行只证「行会更愿意把技术整理成章法保存，而不求创新」这半句。",
    "evd-gothic-cathedral-003":
        "字段用直角引号「教堂的十字军东征」，原文为弯引号“教堂的十字军东征”；系字段排版规范化，非异文。",
    "evd-book-of-knowledge-mechanical-devices-004":
        "引文以代词「它」起首，字段补出主语「水钟」；系据同段上文补全，未改动事实。",
    "evd-book-of-knowledge-mechanical-devices-005":
        "本行证 structure 字段后半「当凸轮轴移动杠杆时，五个乐师自动会演奏音乐（图4.08）」，"
        "与 004 合起来才覆盖整段水钟结构。卡片 context 字段（L198 出版年残句）没有任何证据行覆盖，"
        "见缺口清单；本行引文不是那句残句。",
    "evd-white-medieval-technology-003":
        "转述历史学家小林恩·怀特关于马镫与骑手作战的观点，卡内记为该文献的 usage，"
        "不是本章作者自己的实证结论。",
    "evd-gimpel-medieval-machine-003":
        "原文此处译名作「吉姆·佩尔」，与本卡 title 字段及 L208 的「珍·吉姆佩尔」"
        "为同一人 Jean Gimpel 的译名不统一；按原文照录，不合并、不改字。",
    "evd-lucas-industrial-milling-001":
        "对照表显示为截断，落盘数据文件里是 L208 的完整长书名，verify_quotes 已逐字匹配。",
    "evd-lucas-industrial-milling-003":
        "与 evd-medieval-water-mill-debate-002 同引 L72 一句；那卡用它证「卢卡斯的质疑依据」，"
        "本卡用它证该文献的 usage，证面不同，非重复计证。本轮 3 条跨卡复用之一。",
    "evd-pirenne-medieval-cities-003":
        "与 evd-medieval-urban-merchants-003 同引 L23 一句；那卡用它证「皮雷纳的判断」，"
        "本卡用它证该文献的 significance，证面不同，非重复计证。",
    "evd-rubin-islamic-metalwork-003":
        "与 evd-islamic-metal-inlay-007 同引 L168 一句；那卡证工艺的家族传统，"
        "本卡证文献 significance，证面不同。",
    "evd-islamic-metal-inlay-004":
        "字段名 tools 下放的是「13 世纪波斯或阿富汗金属笔盒」这一器物实例，并非工具清单；"
        "内容逐字成立，字段归类偏宽已在类型/字段适配记录标注。",
    "evd-arabic-calligraphy-standardization-001":
        "字段 thesis 用「六种笔法」直角引号，原文用弯引号“六种笔法”；排版差异，非异文。",
    "evd-cai-lun-papermaking-002":
        "引文「在105年的发明」是原文片段（残句），只取年份这一可核点，完整句在 L71 前半。",
    "evd-bi-sheng-movable-type-005":
        "引文作「……《梦溪笔谈》手稿中记载了毕昇」，字段写「记载了这一发明」；"
        "指同一事（沈括记毕昇活字），措辞等义，未改动事实。",
    "evd-kana-writing-system-004":
        "字段用「男手」「sosho」直角引号，原文用弯引号；排版规范化。",
    "evd-woodland-culture-001":
        "本轮数据文件曾误写为「林地」直角引号，已按原文改回弯引号“林地”；见 w5 修正记录。",
    "evd-thule-culture-005":
        "字段用「库立克」，原文用“库立克”；引号规范化，非异文。",
    "evd-caste-and-indian-craft-001":
        "字段 thesis 前半「印度是仅次于中国的第二大地理区域 / 生产与印刷文化发展缓慢」未落证据行；"
        "本行只证「原因之一是种姓制度，它严格限制个人只能做特定的工作」。",
    "evd-song-agriculture-steel-002":
        "字段 constitutive_terms 中「改良了唐朝的曲辕犁」未落证据行（该句在 L59 前半）；"
        "本行只证「铁犁专为开垦荒地、附短厚刀片切断芦苇和根茎」。",
    "evd-trebuchet-004":
        "字段 typological_role 后半「与投石机不同，弩炮把弹丸置于碗形容器、可一次投许多小弹丸」"
        "未落证据行；本行只证「重型投石机是抛石机的一个变种」。",
    "evd-medieval-water-mill-debate-005":
        "字段 critique 前半「西欧将水磨用于生产 17 种不同产品（麦芽、呢绒……颜料）」未落证据行；"
        "本行只证「解放一批工人 / 恰似蒸汽机在工业革命中的作用」这一论断。",
    "evd-bellifortis-standardization-005":
        "字段 influence 前半「1540 年设计的一套系统补充完善了标准化概念」未落证据行；"
        "本行只证标准化向组织演习、制服、批量生产可替换部件的扩散。",
    "evd-islamic-aniconic-decoration-004":
        "本行引 L141（阿拉伯语书写体系），本卡其余行引 L143 / L145 / L147；跨小节取证，均在同一章内。",
    "evd-chinese-ceramic-sequence-003":
        "字段 constitutive_terms 后半「这就是欧洲人梦寐以求的著名青花制品」未落证据行；"
        "本行只证 14 世纪景德镇首先出现钴料绘制纹饰的技术。",
    "evd-chinese-ceramic-sequence-006":
        "products 字段句尾还列「磁州窑、青白窑」，本行引文只含越窑 / 建窑 / 耀州窑 / 钧窑，"
        "后半未落独立证据行。",
    "evd-japan-chinese-technology-adoption-004":
        "字段 constitutive_terms 中「中国的织布工和铁匠等工匠移民到日本」未落证据行；"
        "本行只证 4 世纪中国表意文字与孔子思想传入。",
    "evd-brahmi-script-005":
        "字段 evolution 后半「佉卢文受婆罗米文影响、随婆罗米文广泛使用而衰落」未落证据行；"
        "本行只证佉卢文存在与最早铭文约前 250 年。",
    "evd-tifinagh-script-004":
        "字段 evolution 后半「吉兹语 / 伊索闪米特铭文」未落证据行；本行只证麦罗埃文与前 2 世纪。",
    "evd-umayyad-north-africa-004":
        "字段 evolution 后半「伊斯兰教沿横穿撒哈拉的贸易路线传到西非」未落证据行；"
        "本行只证 10 世纪北非大部分人口接受该教。",
    "evd-teotihuacan-civilization-004":
        "「15,000 多个陶土模具」逐字见于 L181，是本卡最强的量化证据行；未作估算或换算。",
    "evd-song-paddle-warships-004":
        "原文译名作「乔瑟芬·李约瑟（Joseph Needham）」，按原文照录，不替换为通行译名。",
    "evd-ledderose-ten-thousand-001":
        "与 002 同引 L211 一句；本行证书名，002 证作者自述的取材关系，证面不同。",
    "evd-ledderose-ten-thousand-002":
        "与 001 同引 L211 一句；本行证「我对中国模块化生产的阐述来源于此书」这一取材自述。",
}

# ---------------------------------------------------------------------------
# 三、字段—证据缺口（只报不改，不伪造证据行）
#     (slug, 字段, 字段里没有证据行覆盖的论断, 原文位置)
# ---------------------------------------------------------------------------
GAPS = [
    ("medieval-urban-merchants", "critique", "城镇扩张使城乡劳动分工问题更加尖锐", "S1 L23"),
    ("medieval-horse-gear", "parameters", "马匹颈圈最早起源于中国；8 世纪引入欧洲", "S1 L25"),
    ("medieval-horse-gear", "critique", "马镫和马具可能从中国传入；怀特论马镫", "S1 L27"),
    ("bellifortis-standardization", "influence", "1540 年的一套系统补充完善标准化概念", "S1 L31"),
    ("guild-system", "membership", "行会大师在自己住宅工坊工作；雇佣工按日取酬", "S1 L39"),
    ("guild-system", "critique", "规则限制创新空间 / 行会导致中世纪经济停滞", "S1 L37"),
    ("medieval-folding-chair", "function", "罗马克尔利斯椅与埃及王座的类比细节", "S1 L53"),
    ("oak-chest", "context", "多数不加装饰；圆形或复杂环形雕刻纹饰", "S1 L61"),
    ("trebuchet", "typological_role", "弩炮碗形容器可一次投掷许多小弹丸", "S1 L70"),
    ("medieval-water-mill-debate", "critique", "西欧水磨用于生产 17 种不同产品的清单", "S1 L76"),
    ("heraldry-public-signs", "critique", "客栈取名红色狮子 / 绿色的龙 / 国王的力量", "S1 L135"),
    ("islamic-aniconic-decoration", "constitutive_terms", "书法家是神圣职业、含部分女性、社会地位崇高", "S1 L145"),
    ("islamic-aniconic-decoration", "critique", "7 世纪末期；与罗马帝国君主膜拜的对比", "S1 L143"),
    ("arabic-calligraphy-standardization", "evolution", "雅古特缩短盖兰笔尖、写出更精细多变的线条", "S1 L153"),
    ("arabic-calligraphy-standardization", "context", "建筑物铭文设计与硬质材料工匠的配合", "S1 L162"),
    ("islamic-metal-inlay", "evolution", "一些匠人在庇护人手下工作、另一些是自由匠人", "S1 L168"),
    ("islamic-glazed-ceramics", "parameters", "9—11 世纪「铭文器」（epigraphic ware）", "S1 L172"),
    ("islamic-glazed-ceramics", "evolution", "15 世纪上半叶起在佛罗伦萨、法恩扎生产药罐", "S1 L176"),
    ("islamic-automatic-control", "products", "兄弟几人预想首个风力驱动的喷泉", "S1 L186"),
    ("islamic-automatic-control", "products", "《精巧装置之书》描述了许多自动喷水器", "S1 L186"),
    ("terracotta-army-modular", "context", "陶瓷模块与团队组织标志中国对批量生产的思考", "S1 L25"),
    ("chinese-ceramic-sequence", "constitutive_terms", "青花制品为欧洲人梦寐以求", "S1 L29"),
    ("chinese-ceramic-sequence", "products", "磁州窑黑白花瓷、青白窑有色釉料", "S1 L57"),
    ("song-agriculture-steel", "constitutive_terms", "改良唐朝的曲辕犁", "S1 L59"),
    ("song-paddle-warships", "evolution", "灯塔、港口仓库建设；泉州、广州、厦门海港兴起", "S1 L67"),
    ("tang-cursive-calligraphy", "evolution", "《古诗四帖》与其笔法韵律", "S1 L81"),
    ("wang-zhen-type-disc", "career", "两张表：押韵类型表与最常用字符表", "S1 L87"),
    ("huang-tingjian-calligraphy", "critique", "由此导致黄庭坚被贬谪到南方城市", "S1 L92"),
    ("japan-chinese-technology-adoption", "constitutive_terms", "中国织布工和铁匠移民日本", "S1 L96"),
    ("japan-chinese-technology-adoption", "evolution", "794 年在平安京（今京都）建立朝廷", "S1 L100"),
    ("japanese-sword", "critique", "木材金属加工、陶瓷、漆器、纺织与朝廷的关联", "S1 L104"),
    ("tale-of-genji", "context", "清少纳言《枕草子》为宫廷生活回忆录代表", "S1 L118"),
    ("japanese-calligraphy-three-traces", "evolution", "受 4 世纪王羲之行书影响", "S1 L120"),
    ("caste-and-indian-craft", "thesis", "印度为亚洲第二大地理区域；生产印刷文化发展缓慢", "S1 L124"),
    ("delhi-sultanate", "evolution", "朱罗王朝以精心雕刻人像的寺庙闻名", "S1 L128"),
    ("vishwakarma-craftsmen", "constitutive_terms", "工作地为寺庙建筑周围形成的村庄和城镇", "S1 L136"),
    ("brahmi-script", "evolution", "佉卢文受婆罗米文影响并逐渐衰落", "S1 L140"),
    ("tifinagh-script", "evolution", "吉兹语与伊索闪米特铭文（前 9 世纪）", "S1 L157"),
    ("umayyad-north-africa", "evolution", "伊斯兰教沿撒哈拉贸易路线传播到西非", "S1 L163"),
    ("ghana-empire-trade", "period", "干旱与其他金矿的发现等衰落因素", "S1 L171"),
    ("zapotec-culture", "artifact_assemblage", "有金匠和陶工，但属农耕定居文明", "S1 L179"),
    ("zapotec-culture", "religion", "人形瓮棺描绘的是祖先而非神", "S1 L179"),
    ("maya-civilization", "critique", "多色花瓶复杂场景描绘历史事件或神话", "S1 L191"),
    ("thule-culture", "period", "本卡 period 实为多塞特文化时段，对象错配", "S1 L205"),
    # 以下 4 条由 status.py「整字段无证据行」机械检出 + 逐卡自查补入（本轮第二轮复查）
    ("viking-longship", "design_significance", "帆船的设计、建造及装饰可能是维京手工艺人的首要任务", "S1 L15"),
    ("trebuchet", "critique", "阿米蒂奇论工程师即手工匠人、火药前建造大型围攻机器", "S1 L68"),
    ("cathedral-design-team", "critique", "匠人在教堂建筑中的强烈使命感", "S1 L96"),
    ("book-of-knowledge-mechanical-devices", "context", "相较同类型的另一本较晚出的书于 1206 年出版（残句）", "S1 L198"),
]
