# -*- coding: utf-8 -*-
"""第 28 章 · 第 8 批：卡斯尔顿瓷器、殖民地复兴与钢管家具（L165—L182）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·大批量制造"

ITEMS = [
    card("C8103", "castleton-china", "institution", "卡斯尔顿瓷器公司", "Castleton China Company", "L167",
         "新组建的瓷器企业，因 MoMA 有机设计展而主动寻求知名设计师设计晚宴餐具，以创新打开市场。",
         "Castleton China, which sought a designer through MoMA.",
         [("official_name", "L167", "新组建的卡斯尔顿瓷器公司（Castleton China Company）"),
          ("institution_type", "L167", "这家公司试图创新")],
         section=US, sub=""),

    card("C8104", "eva-zeisel", "person", "伊娃·蔡塞尔", "Eva Zeisel", "L167",
         "匈牙利陶瓷艺术家，在欧洲享有盛誉、曾在苏联工作，1938 年移民纽约；由诺伊斯推荐为卡斯尔顿设计晚宴餐具，其造型按 MoMA 的包豪斯美学而简朴。",
         "Eva Zeisel, the Hungarian ceramicist MoMA recommended to Castleton.",
         [("occupation", "L167", "匈牙利陶瓷艺术家伊娃·蔡塞尔（Eva Zeisel）"),
          ("contribution_scope", "L167", "诺伊斯推荐了在欧洲享有盛誉，曾在苏联工作，1938年移民到纽约的匈牙利陶瓷艺术家"),
          ("representative_works", "L169", "按照现代艺术博物馆的包豪斯美学，蔡塞尔设计的造型也是简朴的")],
         section=US, sub=""),

    card("C8105", "castleton-dinnerware", "work", "卡斯尔顿晚宴餐具", "Castleton dinner service", "L167",
         "蔡塞尔为卡斯尔顿设计的瓷器晚宴餐具，1943 年着手、战后投产并在 MoMA 特展中推出；与流行的陶器美国现代风格不同，以薄胎、有机曲线与鲜明几何形式体现 MoMA 的美学。",
         "Zeisel's Castleton dinner service, launched after the war.",
         [("title_original", "L167", "请他们为一套新的晚宴餐具推荐一名设计师"),
          ("year", "L169", "尽管这套晚宴餐具1943年就已经着手准备"),
          ("material", "L169", "卡斯尔顿的餐具采用瓷器"),
          ("visual_features", "L169", "无论盘子、杯子、碗还是咖啡壶，都采用了鲜明的几何形式")],
         section=US, sub=""),

    card("C8106", "moma-design-endorsement", "concept", "博物馆的设计认证", "museum endorsement of design", "L167",
         "MoMA 与卡斯尔顿之间的非常规协议：允许企业使用博物馆名字，换取投产前逐件审核设计的权利；这是把博物馆趣味权威转化为商业认证的制度创新。",
         "MoMA's bargain: its name for a veto over production.",
         [("thesis", "L167", "博物馆允许公司使用它的名字，作为交换条件，他们保留投产前审核每一件蔡塞尔设计的产品的权利"),
          ("context", "L167", "现代艺术博物馆试图树立其对公众趣味的影响力")],
         section=US, sub=""),

    card("C8107", "colonial-revival", "term", "殖民地复兴风格", "Colonial Revival", "L176",
         "一战后的美国大众家具趣味，被威尔逊解释为面对大萧条严酷现实时歌颂美国历史神话的方式；与博物馆、画廊、百货公司所推广的现代风格并行。",
         "Colonial Revival, the popular taste modernism had to displace.",
         [("term_original", "L176", "殖民地复兴风格（Colonial Revival）"),
          ("definition", "L176", "这是一种面对大萧条的严酷现实，歌颂美国历史神话的方式")],
         section=US, sub="style_term"),

    card("C8108", "christina-wilson", "person", "克里斯蒂娜·威尔逊", "Christina Wilson", "L176",
         "历史学家，指出殖民地复兴风格是对大萧条现实的一种神话化回应。",
         "Christina Wilson, historian of Colonial Revival taste.",
         [("occupation", "L176", "如历史学家克里斯蒂娜·威尔逊所指出的那样")],
         section=US, sub=""),

    card("C8109", "dunbar-company", "institution", "邓巴公司", "Dunbar Company", "L176",
         "印第安纳的家具制造商，1931 年起同时销售传统与现代两种风格，聘沃姆利为设计师；至 1944 年现代家具畅销，遂减少传统家具生产。",
         "Dunbar, which sold traditional and modern lines side by side.",
         [("official_name", "L176", "邓巴公司（Dunbar Company）"),
          ("location", "L176", "在印第安纳"),
          ("collections", "L176", "从1931年开始同时销售传统和现代风格的两种家具")],
         section=US, sub=""),

    card("C8110", "edward-wormley", "person", "爱德华·沃姆利", "Edward Wormley", "L176",
         "美国家具设计师（1907—1995），原为芝加哥马歇尔·菲尔德百货公司设计传统家具，1931 年起为邓巴公司设计，很快以新款家具替换古董样式，推动该公司转向现代生产。",
         "Edward Wormley, who moved Dunbar from antiques to modern.",
         [("birth_death", "L176", "设计师爱德华·沃姆利（Edward Wormley, 1907—1995）"),
          ("associated_institutions", "L176", "曾为芝加哥的马歇尔·菲尔德百货公司设计传统家具的设计师"),
          ("contribution_scope", "L176", "虽然沃姆利开始设计古董家具，但他很快就用新款家具填满了每个房间")],
         section=US, sub=""),

    card("C8111", "marshall-field", "institution", "马歇尔·菲尔德百货公司", "Marshall Field's", "L176",
         "芝加哥百货公司，沃姆利早年为它设计传统家具，是百货渠道介入家具设计的例证。",
         "Marshall Field's, where Wormley designed traditional furniture.",
         [("official_name", "L176", "芝加哥的马歇尔·菲尔德百货公司"),
          ("collections", "L176", "设计传统家具")],
         section=US, sub=""),

    card("C8112", "deskey-steel-furniture", "work", "戴斯凯钢管家具", "Deskey tubular steel furniture", "L178",
         "戴斯凯先为自家公司小批制造钢管餐桌与座椅，1928 年前后为伊普西兰蒂·里德设计客厅全套；与同期美国钢管家具同源于欧洲样式，区别在以毛绒靠垫与扶手软化简单金属框架。",
         "Deskey's tubular steel furniture for Ypsilanti Reed.",
         [("title_original", "L178", "他最初为自己的公司戴斯凯-沃尔默设计钢管餐桌和座椅"),
          ("visual_features", "L178", "座椅将舒适的毛绒靠垫和扶手与简单的金属框架组合在一起"),
          ("what_it_encodes", "L178", "就像20世纪30年代大部分美国制造的钢管家具，戴斯凯的家具源自欧洲样式")],
         section=US, sub="furniture"),

    card("C8113", "ypsilanti-reed", "institution", "伊普西兰蒂·里德家具公司", "Ypsilanti Reed", "L178",
         "位于大急流城耐克塞斯、专营大批量制造家具的企业，1928 年前后请戴斯凯设计钢管客厅家具与藤沙发、桥牌桌椅等系列。",
         "Ypsilanti Reed, the Grand Rapids firm that commissioned Deskey.",
         [("official_name", "L178", "伊普西兰蒂·里德（Ypsilanti Reed）家具公司"),
          ("location", "L178", "大急流城耐克塞斯"),
          ("collections", "L178", "设计了一套客厅家具，包括钢管沙发、安乐椅和餐桌")],
         section=US, sub=""),

    card("C8114", "estey-manufacturing", "institution", "埃斯制造公司", "Estey Manufacturing", "L180",
         "戴斯凯为其设计木质卧室家具的制造商，产品采用几何现代主义美学，与传统的华丽卧室家具形成对比。",
         "Estey, maker of Deskey's geometrically modern bedroom furniture.",
         [("official_name", "L180", "戴斯凯为埃斯（Estey）制造公司设计的木质家具更加新颖"),
          ("institution_type", "L180", "采用了几何的现代主义美学风格")],
         section=US, sub=""),

    card("C8115", "deskey-estey-bedroom", "work", "埃斯卧室家具", "Estey bedroom furniture", "L180",
         "戴斯凯为埃斯公司设计的床架、衣柜、梳妆台与床头桌系列，以暗白冬青木配多节胡桃木面板与把手，构成抽象直线组合体量。",
         "Deskey's Estey bedroom suite in holly and walnut.",
         [("title_original", "L180", "对于床架、衣柜、梳妆台、床头桌和其他卧室家具"),
          ("medium", "L180", "戴斯凯将轻便而暗白色的冬青木和有树节的胡桃木面板和把手组合在一起"),
          ("visual_features", "L180", "设计了抽象的直线型组合，与传统华丽的卧室家具形成了鲜明对比")],
         section=US, sub="furniture"),

    card("C8116", "heywood-wakefield-modern-line", "work", "海伍德-韦克菲尔德现代家具系列", "Heywood-Wakefield Modern", "L182",
         "百年家具厂 1930 年代推出的现代系列，聘罗德、赖特等设计师，以浅色桦木与柔和圆角取得外观一致，与传统系列并行销售。",
         "Heywood-Wakefield's modern line in pale birch.",
         [("title_original", "L182", "“海伍德-韦克菲尔德现代家具系列”"),
          ("creator", "L182", "这家公司聘请了吉尔伯特·罗德、拉塞尔·赖特和其他一些设计师"),
          ("visual_features", "L182", "它们都采用浅色的桦木作为材质，并使用柔和的圆角")],
         section=US, sub="furniture"),

    card("C8117", "w-joseph-carr", "person", "W.约瑟夫·卡尔", "W. Joseph Carr", "L182",
         "海伍德-韦克菲尔德的多产设计师员工，该公司传统家具系列多出其手，与现代系列构成同厂双轨的产品结构。",
         "W. Joseph Carr, the firm's prolific in-house designer of traditional furniture.",
         [("occupation", "L182", "许多是由一位多产的设计师员工W.约瑟夫·卡尔设计的（W.Joseph Carr，生卒不详）")],
         section=US, sub=""),
]
