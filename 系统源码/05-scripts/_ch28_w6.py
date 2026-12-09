# -*- coding: utf-8 -*-
"""第 28 章 · 第 6 批：美国设计师画廊、AUDAC 与无线城音乐厅（L121—L141）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·设计组织与商业室内"

ITEMS = [
    card("C8065", "eugene-schoen", "person", "尤金·舍恩", "Eugene Schoen", "L121",
         "奥地利、德国与法国风格取向的美国设计师（1880—1957），学建筑出身，擅为私宅、银行、剧院与百货公司做室内；为「利维坦」号设计夜总会，并为芝加哥「世纪进程展」纽约州展厅提供咨询，品味近法国装饰家。",
         "Eugene Schoen, the most French-minded of the New York designers.",
         [("birth_death", "L121", "尤金·舍恩（Eugene Schoen, 1880—1957）"),
          ("occupation", "L121", "舍恩早期学习建筑，擅长为私人住宅、银行、剧院和百货公司做室内设计"),
          ("representative_works", "L121", "他也为远洋轮船“利维坦”号（Leviathan）设计了夜总会"),
          ("contribution_scope", "L121", "为芝加哥“世纪进程展”的纽约州展厅提供设计咨询")],
         section=US, sub=""),

    card("C8066", "american-designer-gallery", "institution", "美国设计师画廊", "American Designer Gallery", "L123",
         "纽约移民设计师的协会组织，负责宣传成员作品；1928 年办第一次展览，与梅西「工业中的艺术展」同年，并采用同样的分区策略。",
         "The American Designer Gallery, the émigrés' exhibiting association.",
         [("official_name", "L123", "这个叫作“美国设计师画廊”的协会"),
          ("institution_type", "L123", "一个设计师协会负责宣传他们的作品"),
          ("active_period", "L123", "1928年举办了第一次展览")],
         section=US, sub=""),

    card("C8067", "adg-exhibition-1928", "event", "美国设计师画廊第一次展览", "first American Designer Gallery exhibition", "L123",
         "1928 年与梅西展同年开幕，为每位设计师设独立空间，提供 10 个房间及其他产品展区，意在展示美国设计可能呈现的新面貌。",
         "The 1928 exhibition that gave each designer his own room.",
         [("date", "L123", "1928年举办了第一次展览，与梅西百货的“工业中的艺术展”同年"),
          ("participants", "L125", "参加者有保罗·弗兰克尔、沃尔夫冈和宝拉·霍夫曼、唐纳德·戴斯凯、伊隆卡·卡拉斯、彼特·穆勒-芒克"),
          ("result", "L125", "它的目的是宣传美国设计可能呈现的新面貌")],
         section=US, sub=""),

    card("C8068", "one-room-per-designer", "term", "一人一室的展陈策略", "one room per designer", "L123",
         "为每位设计师设立独立空间的展览手法，可上溯至 1900 年巴黎世界博览会塞缪尔·宾为盖拉德、德·费尔等人预留的独立空间，也是法国艺术家—装饰家协会在两战间展览中的做法。",
         "The device of giving each designer a separate room.",
         [("term_original", "L123", "为每个设计师设立了独立的空间"),
          ("definition", "L123", "并且采用了同样的策略"),
          ("scope_note", "L123", "这种策略以前在欧洲展览中也曾用过，至少可追溯到1900年的巴黎世界博览会")],
         section=US, sub=""),

    card("C8069", "rosse-metal-dining-room", "work", "金属餐厅", "the metal dining room", "L127",
         "赫尔曼·罗斯在美国设计师画廊展中设计的餐厅，天花板、墙壁、家具乃至餐盘全部以金属制成，是展览中最具煽动性的空间之一。",
         "Herman Rosse's all-metal dining room.",
         [("title_original", "L127", "赫尔曼·罗斯设计了一个餐厅"),
          ("visual_features", "L127", "餐厅的天花板、墙壁、家具甚至餐盘都用金属制成")],
         section=US, sub=""),

    card("C8070", "gentlemens-smoking-room", "work", "男士吸烟室", "the gentleman's smoking room", "L127",
         "戴斯凯在 1928 年展中设计的吸烟室，铝质天花板、褐色软木墙、管型灯具、油毡地板与棕色猪皮座椅，是全场亮点，并预示其后无线城的材料实验。",
         "Deskey's gentleman's smoking room, the highlight of the show.",
         [("title_original", "L127", "唐纳德·戴斯凯设计的“男士吸烟室”"),
          ("visual_features", "L127", "它具有铝质的天花板、褐色和棕色的软木墙、管型灯具、油毡地板和棕色的猪皮座椅")],
         section=US, sub=""),

    card("C8071", "audac", "institution", "美国装饰艺术和手工艺联合会", "AUDAC", "L129",
         "1928 年与设计师画廊展同年创办的跨行业组织，成员含工业设计师、建筑师、摄影师、手工艺人及应用艺术与室内设计师；部分是对巴赫 1929 年邀建筑师设计家具办展的回应，大萧条后因经费不继停止活动。",
         "AUDAC, the short-lived American counterpart of the Werkbund.",
         [("official_name", "L129", "美国装饰艺术和手工艺联合会”（AUDAC）"),
          ("active_period", "L129", "几乎所有在“美国设计师画廊”举办过展览的设计师都加入了同年创办的"),
          ("institution_type", "L129", "这个组织的成员来源广泛，包括工业设计师、建筑师、摄影师、手工艺人以及应用艺术和室内设计师")],
         section=US, sub=""),

    card("C8072", "audac-exhibition-1930", "event", "AUDAC 1930 年展览", "AUDAC exhibition of 1930", "L129",
         "在基斯勒领导下举办，反对巴赫「建筑师应在应用艺术领域承担领导作用」的观点；展品横跨纺织品、家具、无线电机柜、工业设计、排版、建筑与应用艺术品，被批评家视为「美国设计的原创学派」的证据。",
         "AUDAC's 1930 exhibition under Frederick Kiesler.",
         [("date", "L129", "1930年，AUDAC在奥地利人弗雷德里克·基斯勒（Frederick Kiesler, 1890—1965）的领导下，举办了自己的展览"),
          ("cause", "L129", "反对巴赫的观点，即建筑师应在应用艺术领域承担领导作用"),
          ("result", "L129", "但它将包括纺织品、家具、无线电机柜、工业设计、排版、建筑和应用艺术品等多种多样的物品放在一起")],
         section=US, sub=""),

    card("C8073", "frederick-kiesler", "person", "弗雷德里克·基斯勒", "Frederick Kiesler", "L129",
         "奥地利建筑师与设计师（1890—1965），1930 年领导 AUDAC 举办展览，与巴赫争夺应用艺术的领导权。",
         "Frederick Kiesler, who led AUDAC in 1930.",
         [("birth_death", "L129", "弗雷德里克·基斯勒（Frederick Kiesler, 1890—1965）"),
          ("nationality", "L129", "奥地利人")],
         section=US, sub=""),

    card("C8074", "brooklyn-museum-exhibition-1931", "event", "布鲁克林博物馆 1931 年展", "the 1931 Brooklyn Museum exhibition", "L129",
         "霍夫曼与韦伯在布鲁克林博物馆举办的 AUDAC 第二次展览，影响超过 1930 年首展；批评家认为它表明美国设计师正在形成可与各地最高成就比肩的原创学派。",
         "The 1931 AUDAC show at the Brooklyn Museum.",
         [("date", "L129", "1931年沃尔夫冈·霍夫曼和克姆·韦伯在布鲁克林博物馆举办的第二次展览"),
          ("result", "L129", "这次展览表明设计师正在发展“一所美国设计的原创学派，值得与其他地方的最杰出的成就比肩而立”")],
         section=US, sub=""),

    card("C8075", "modern-american-design", "publication", "《现代美国设计》", "Modern American Design", "L131",
         "AUDAC 展览后出版的图册，伊隆卡·卡拉兹设计装饰艺术风格封面；分章讨论商店室内、建筑、家居、新材料、平面设计与商业摄影，赞美机械化生产并以舒适的中产阶级生活方式为设计目的。",
         "Modern American Design, the book that followed the AUDAC shows.",
         [("title_original", "L131", "组织者出版了一本名为《现代美国设计》的书"),
          ("contents", "L131", "书的各个章节分别是关于商店室内设计、建筑设计、家居设计、新材料的使用、平面设计和商业摄影"),
          ("author", "L131", "作者们的愿望是推广一种具有更广泛适用的、更民主的设计")],
         section=US, sub="monograph"),

    card("C8076", "lewis-mumford", "person", "刘易斯·芒福德", "Lewis Mumford", "L131",
         "批评家，《现代美国设计》作者中最极端者：批评炫耀性消费、不满欧洲阶级体系，呼唤「不势利和不存在阶级区隔」的新设计伦理，视机械化生产为普及优质设计的手段。",
         "Lewis Mumford, the sharpest critic among the book's authors.",
         [("occupation", "L131", "批评家刘易斯·芒福德(Lewis Mumford)是其中最极端的"),
          ("critique", "L131", "他批评了炫耀性消费，表达对欧洲阶级体系的不满，呼唤一种“不势利和不存在阶级区隔”的新的设计伦理")],
         section=US, sub=""),

    card("C8077", "audac-decline", "concept", "AUDAC 的解散", "the collapse of AUDAC", "L133",
         "布鲁克林展后不久即停止活动：若无大萧条造成的经费困难，它很可能成为美国版德意志制造联盟或法国装饰家—艺术家协会；差别在于会员集中于纽约、缺乏制造商与政府支持，而制造联盟有遍布德国的地方分会与期刊 Die Form。",
         "Why AUDAC never became an American Werkbund.",
         [("thesis", "L133", "在布鲁克林展览后不久，它就停止了活动"),
          ("cause", "L133", "如果不是大萧条使 AUDAC 难以获得资金继续举办活动，它很可能成为美国版的德意志制造联盟"),
          ("critique", "L133", "它的会员集中在纽约，缺乏制造商和政府的支持以维持它的活动")],
         section=US, sub=""),

    card("C8078", "radio-city-music-hall", "building", "无线城音乐厅", "Radio City Music Hall", "L135",
         "纽约豪华剧院，斯通任主建筑师、小洛克菲勒投资、戴斯凯规划室内；1932 年 12 月开放，以「现代洛可可」风格与大众吸引力成为美国现代室内设计的示范，影响后来餐馆、赌场、俱乐部与酒店的装修转向。",
         "Radio City Music Hall, Deskey's modernistic interior.",
         [("location", "L135", "纽约的“无线城音乐厅”"),
          ("building_type", "L135", "豪华剧院"),
          ("built_when", "L135", "1932年12月正式开放"),
          ("commissioner", "L135", "由D.小洛克菲勒投资")],
         section=US, sub=""),

    card("C8079", "samuel-rosaphy", "person", "S.L.「罗克斯」·罗萨菲", "S.L. 'Roxy' Rothafel", "L135",
         "无线城音乐厅经理，与美国无线电公司及小洛克菲勒合作建院；原欲采用「葡萄牙洛可可」室内，被戴斯凯说服转向现代风格。",
         "Rothafel, the manager who wanted Portuguese rococo.",
         [("occupation", "L135", "经理S.L.“罗克斯”·罗萨菲合作"),
          ("contribution_scope", "L137", "罗萨菲最初想将音乐厅的室内设计为一种精致的“葡萄牙洛可可”风格")],
         section=US, sub=""),

    card("C8080", "edward-durrell-stone", "person", "爱德华·杜瑞尔·斯通", "Edward Durrell Stone", "L135",
         "建筑师，无线城音乐厅项目的主建筑师。",
         "Edward Durrell Stone, architect of record for Radio City.",
         [("occupation", "L135", "这个项目聘请爱德华·杜瑞尔·斯通（Edward Durrell Stone）担任主建筑师")],
         section=US, sub=""),

    card("C8081", "modern-roccoco", "term", "「现代洛可可」", "modern rococo", "L137",
         "戴斯凯为推销无线城室内方案而戏称的现代风格，是其向客户推介现代主义的话术，也是装饰艺术风格商业内室的自我命名。",
         "Modern rococo, Deskey's sales label for his Radio City interiors.",
         [("term_original", "L137", "他戏称之为“现代洛可可”以推销这个理念"),
          ("definition", "L137", "戴斯凯劝说他采用一种现代风格")],
         section=US, sub=""),

    card("C8082", "ruth-reeves", "person", "露丝·李维斯", "Ruth Reeves", "L139",
         "纺织品、地毯与壁纸设计师（1892—1966），美国设计师画廊创始人之一、AUDAC 活跃分子；为无线城大会堂前厅设计「剧场的历史」壁纸与立体主义乐器图案地毯。",
         "Ruth Reeves, who papered Radio City's Grand Foyer.",
         [("birth_death", "L139", "露丝·李维斯（Ruth Reeves, 1892—1966）"),
          ("occupation", "L139", "纺织品、地毯和壁纸设计师"),
          ("contribution_scope", "L139", "曾是“美国设计师画廊”的创始人，也是AUDAC的活跃分子"),
          ("representative_works", "L139", "她设计的壁纸的主题是“剧场的历史”")],
         section=US, sub=""),
]
