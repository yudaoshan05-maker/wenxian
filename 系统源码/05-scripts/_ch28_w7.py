# -*- coding: utf-8 -*-
"""第 28 章 · 第 7 批：现代艺术博物馆的「现代主义」设计批评（L145—L161）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·MoMA 的设计批评"

ITEMS = [
    card("C8083", "modernistic", "term", "「现代主义」（modernistic）", "modernistic", "L145",
         "MoMA 策展人使用的贬义词，指任何未体现「国际主义风格」纯粹性的物品或建筑；这套判词也被用于 AUDAC 与大都会博物馆的设计展。",
         "Modernistic, MoMA's pejorative for impure modern work.",
         [("term_original", "L145", "定义为“现代主义”（modernistic）"),
          ("definition", "L145", "他们轻蔑地用这个词语描述任何没有体现“国际主义风格”（International Style）的纯粹性的物品或建筑"),
          ("scope_note", "L145", "他们的态度也被用于在AUDAC展览和大都会博物馆的设计展览中展现的东西上")],
         section=US, sub=""),

    card("C8084", "international-style", "term", "国际主义风格", "International Style", "L145",
         "指 1920 年代在欧洲兴起的建筑与设计新运动，在 MoMA 的用法中带有正统标准的意味，以清晰体量与减少装饰为统一原则。",
         "The International Style, the norm MoMA measured everything against.",
         [("term_original", "L145", "“国际主义风格”（International Style）"),
          ("definition", "L145", "描述上个10年中在欧洲出现的建筑和设计的新运动")],
         section=US, sub=""),

    card("C8085", "museum-of-modern-art", "institution", "现代艺术博物馆", "Museum of Modern Art", "L147",
         "纽约 MoMA，1929 年创建时以展示现代艺术与雕塑为目的，在巴瑞主持下迅速把功能扩展到建筑与设计，经由展览、年展与工业设计部成为美国设计趣味最有力的仲裁者。",
         "MoMA, which turned itself into the arbiter of design.",
         [("official_name", "L147", "现代艺术博物馆"),
          ("institution_type", "L147", "用来展示现代艺术和雕塑"),
          ("active_period", "L147", "创建于1929年")],
         section=US, sub="museum"),

    card("C8086", "alfred-barr", "person", "小阿尔弗雷德·H.巴瑞", "Alfred H. Barr Jr.", "L147",
         "前艺术史教授、MoMA 馆长，把博物馆的展示范围扩展到建筑与设计；主张艺术家—设计师的职责是精炼、简化与完善，认为几何是美的基础，可见于平底锅或机器的功能形式。",
         "Alfred H. Barr Jr., who made design a MoMA subject.",
         [("occupation", "L147", "它的经理小阿尔弗雷德·H.巴瑞（Alfred H. Barr Jr.）是一位前艺术史教授"),
          ("contribution_scope", "L147", "很快将博物馆的展示功能扩展到建筑和设计"),
          ("representative_works", "L149", "他写道：几何是美的基础，它可以在平底锅质朴的设计或机器的功能性形式中找到")],
         section=US, sub=""),

    card("C8087", "international-style-exhibition-1932", "event", "国际主义风格展", "International Style exhibition", "L147",
         "1932 年 MoMA 展览，由希区柯克与约翰逊策展，展出大量近期欧美建筑，确立以清晰体量与减少装饰为标志的统一原则。",
         "MoMA's 1932 International Style exhibition.",
         [("date", "L147", "1932年博物馆举办的“国际主义风格展”"),
          ("participants", "L147", "由历史学家亨利·卢赛尔·希区柯克（Henry Russell Hitchcock）和建筑师菲利普·约翰逊（Philip Johnson）策展"),
          ("result", "L147", "展出了大量近期设计的欧洲和美国建筑，代表了一套基于清晰的体量和减少装饰的统一原则")],
         section=US, sub=""),

    card("C8088", "machine-art-exhibition-1934", "event", "机器艺术展", "Machine Art exhibition", "L147",
         "1934 年约翰逊与巴瑞策划的 MoMA 展览，把弹簧、烧杯、螺旋桨等工业产品与家具、办公用品并置，以目录封面上的滚珠轴承特写宣示「机器美学」。",
         "The 1934 Machine Art exhibition.",
         [("date", "L147", "约翰逊和巴瑞1934年举办的“机器艺术展”"),
          ("result", "L149", "这次展览将弹簧、实验室烧杯和螺旋桨等工业产品与代表相似美学的家具或办公室的日用产品一起展出")],
         section=US, sub=""),

    card("C8089", "machine-aesthetics", "term", "机器美学", "machine aesthetics", "L147",
         "MoMA 策展人提倡的审美纲领：以滚珠轴承式的纯粹几何为范例，要求物品形式至少在某种程度上体现功能，而不必严格「形式追随功能」。",
         "Machine aesthetics, MoMA's doctrine of functional purity.",
         [("term_original", "L147", "策展人所提倡的“机器美学”"),
          ("definition", "L149", "物品的形式至少应该在某种形式上体现功能")],
         section=US, sub=""),

    card("C8090", "henry-russell-hitchcock", "person", "亨利·卢赛尔·希区柯克", "Henry Russell Hitchcock", "L147",
         "建筑史家，与约翰逊共同策划 1932 年 MoMA「国际主义风格展」，为该风格的命名与经典化奠定基础。",
         "Henry-Russell Hitchcock, co-curator of the International Style show.",
         [("occupation", "L147", "历史学家亨利·卢赛尔·希区柯克（Henry Russell Hitchcock）"),
          ("contribution_scope", "L147", "和建筑师菲利普·约翰逊（Philip Johnson）策展")],
         section=US, sub=""),

    card("C8091", "philip-johnson", "person", "菲利普·约翰逊", "Philip Johnson", "L147",
         "建筑师，与希区柯克策展 1932 年国际主义风格展；在目录评论中提出 MoMA 提倡的纯粹主义设计介于「法国装饰艺术运动」与「流线型」之间，并借用贝尔·盖迪斯《地平线》解释流线型原理。",
         "Philip Johnson, curator and codifier of the International Style.",
         [("occupation", "L147", "建筑师菲利普·约翰逊（Philip Johnson）"),
          ("contribution_scope", "L149", "菲利普·约翰逊在其目录评论中提出：现代艺术博物馆提倡的纯粹主义设计介于“法国装饰艺术运动”和“流线型”之间")],
         section=US, sub=""),

    card("C8092", "bauhaus-exhibition-1938", "event", "MoMA 包豪斯展", "the 1938 Bauhaus exhibition", "L156",
         "1938 年在 MoMA 开幕，由前包豪斯教师赫伯特·拜耶设计；公众与批评家反应冷淡，凡·杜伦认为其观念难以适应美国产业的实用氛围。",
         "MoMA's 1938 Bauhaus show, designed by Bayer.",
         [("participants", "L156", "现代艺术博物馆的包豪斯展由前包豪斯教师赫伯特·拜耶设计"),
          ("result", "L156", "1938年展览开幕时，批评家和公众并不太关注")],
         section=US, sub=""),

    card("C8093", "harold-van-doren", "person", "哈罗德·凡·杜伦", "Harold Van Doren", "L158",
         "经验丰富的美国工业设计师，1940 年著经典教科书《工业设计：实用手册》，认为「包豪斯的方式缺乏我们美国人无论对错都要求的现实品质」，其深奥观念难以适配美国产业。",
         "Harold Van Doren, sceptic of the Bauhaus in American industry.",
         [("occupation", "L156", "在经验丰富的工业设计师哈罗德·凡·杜伦（Harold Van Doren）看来"),
          ("representative_works", "L156", "他在1940年撰写的经典教科书《工业设计：实用手册》"),
          ("critique", "L156", "包豪斯的方式缺乏我们美国人无论对错都要求的现实品质")],
         section=US, sub=""),

    card("C8094", "industrial-design-handbook", "publication", "《工业设计：实用手册》", "Industrial Design: A Practical Guide", "L158",
         "凡·杜伦 1940 年的教科书，是美国工业设计职业化的标志性文本，其中判断包豪斯深奥的观念很难适应美国产业讲求实际的氛围。",
         "Van Doren's 1940 textbook of industrial design.",
         [("title_original", "L156", "经典教科书《工业设计：实用手册》"),
          ("author", "L156", "他在1940年撰写的经典教科书"),
          ("contents", "L156", "我相信很难使包豪斯深奥的观念适应美国产业的讲求实际的氛围")],
         section=US, sub="monograph"),

    card("C8095", "useful-objects-exhibitions", "event", "「5 美元以下的有用的家居产品」年展", "the Useful Objects annual exhibitions", "L158",
         "MoMA 在包豪斯展期间推出的第 1 届年展，以低价日用品影响大众趣味，此后连年举办且价格逐年上调；因美学标准严格与对流线型的反感，影响力不及巴赫在大都会的包容性展览。",
         "MoMA's Useful Objects series, priced under five dollars.",
         [("date", "L158", "这是第1届年展，这种年展持续多年"),
          ("result", "L158", "物品的价格每年提高一点"),
          ("cause", "L158", "现代艺术博物馆尝试采用一种不同的方式影响大众趣味")],
         section=US, sub=""),

    card("C8096", "bach-exhibition-1940", "event", "巴赫 1940 年大都会展", "Bach's 1940 Metropolitan exhibition", "L158",
         "巴赫在大都会博物馆举办的最大规模设计展，观众逾 13.9 万人，展出 238 位设计师的 1000 多件作品，包括拉塞尔·赖特与戴斯凯。",
         "Bach's largest Metropolitan show, seen by 139,000 visitors.",
         [("date", "L158", "1940年，巴赫举办了他最大的一场展览"),
          ("result", "L158", "参观者超过13.9万人，展出了来自238名设计师的1000多件设计作品"),
          ("participants", "L158", "其中包括拉塞尔·赖特、唐纳德·戴斯凯和其他一些行业内的顶级设计师")],
         section=US, sub=""),

    card("C8097", "eliot-noyes", "person", "艾略特·诺伊斯", "Eliot Noyes", "L160",
         "格罗皮乌斯在哈佛的学生（1910—1977），经其推荐主持 MoMA 新设的工业设计部；首场重要展览为 1941 年「家居有机设计展」，并促成卡斯尔顿瓷器与现代艺术博物馆的认证式合作。",
         "Eliot Noyes, first curator of MoMA's industrial design department.",
         [("birth_death", "L160", "艾略特·诺伊斯（Eliot Noyes, 1910—1977）"),
          ("education", "L160", "作为沃尔特·格罗皮乌斯在哈佛的学生"),
          ("contribution_scope", "L160", "负责的第一场重要展览是1941年的“家居有机设计展”")],
         section=US, sub=""),

    card("C8098", "organic-design", "term", "有机设计", "organic design", "L160",
         "MoMA 1941 年展的评奖标准：整体中部件的和谐组织，且不得有「徒劳的装饰或丰富性」，是纯粹主义现代设计在家具上的操作化定义。",
         "Organic design, defined by harmonious organisation of parts.",
         [("term_original", "L160", "“有机设计”被定义为整体中部件的和谐组织"),
          ("definition", "L160", "并且限定不能有“徒劳的装饰或丰富性”")],
         section=US, sub=""),

    card("C8099", "organic-design-exhibition-1941", "event", "家居有机设计展", "Organic Design in Home Furnishings", "L160",
         "1941 年 MoMA 家具设计竞赛展，优胜者为伊姆斯与沙里宁；作品以轻巧夹板外壳、无装饰、橡胶基座覆纺织面料为特征，其家具来源是斯堪的纳维亚现代风格、托内特座椅、慕尼黑工作室与阿尔托的桦木家具。",
         "The 1941 Organic Design competition and exhibition.",
         [("date", "L160", "1941年的“家居有机设计展”"),
          ("cause", "L160", "展览展出了一场按照博物馆提倡的纯粹主义现代设计风格举办的家具设计比赛的优胜作品"),
          ("result", "L165", "它的来源是正在兴起的斯堪的纳维亚现代风格以及托内特公司的座椅和“慕尼黑工作室”的家具")],
         section=US, sub=""),

    card("C8100", "charles-eames", "person", "查尔斯·伊姆斯", "Charles Eames", "L160",
         "美国设计师（1907—1978），密歇根州克兰布鲁克艺术学院学生，1941 年与沙里宁共同赢得 MoMA 家居有机设计竞赛，作品以轻巧夹板外壳与标准化木质存储单元见长。",
         "Charles Eames, co-winner of the 1941 Organic Design competition.",
         [("birth_death", "L160", "查尔斯·伊姆斯（Charles Eames, 1907—1978）"),
          ("education", "L160", "两者都是密歇根州克兰布鲁克艺术学院的学生"),
          ("representative_works", "L160", "他们两人也都设计了许多标准化的、不同尺寸的木质存储单元")],
         section=US, sub=""),

    card("C8101", "eero-saarinen", "person", "埃罗·沙里宁", "Eero Saarinen", "L160",
         "芬兰裔美国设计师（1910—1961），克兰布鲁克艺术学院学生，与伊姆斯共同赢得 1941 年 MoMA 有机设计竞赛，座椅以轻巧夹板外壳、无精巧装饰、橡胶基座覆纺织面料为特征。",
         "Eero Saarinen, co-winner at MoMA in 1941.",
         [("birth_death", "L160", "埃罗·沙里宁（Eero Saarinen, 1910—1961）"),
          ("representative_works", "L160", "他们设计的座椅有几个版本，采用了轻巧的夹板外壳，没有精巧的装饰")],
         section=US, sub=""),

    card("C8102", "cranbrook-academy", "institution", "克兰布鲁克艺术学院", "Cranbrook Academy of Art", "L160",
         "密歇根州的设计学校，伊姆斯与沙里宁均出自此校，是 1940 年代美国现代家具设计的人才来源之一。",
         "Cranbrook, the Michigan school behind Eames and Saarinen.",
         [("official_name", "L160", "克兰布鲁克艺术学院"),
          ("location", "L160", "密歇根州")],
         section=US, sub="school"),
]
