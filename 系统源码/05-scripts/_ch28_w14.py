# -*- coding: utf-8 -*-
"""第 28 章 · 第 14 批：未来想象的先例、德雷夫斯与罗维的早期实践（L276—L298）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·工业设计实践"

ITEMS = [
    card("C8192", "metropolis-film", "work", "《大都会》", "Metropolis", "L276",
         "弗里茨·朗 1925 年的德国表现主义电影，呈现高速公路远离地面、在建筑物之间延伸的城市，是早于《地平线》的未来场景先例。",
         "Fritz Lang's Metropolis, an earlier image of the elevated future.",
         [("title_original", "L276", "德国导演弗里茨·朗（Fritz Lang）1925年的表现主义电影《大都会》"),
          ("visual_features", "L276", "展现了一个城市，高速公路远离地面，在建筑物之间延伸")],
         section=US, sub=""),

    card("C8193", "hugh-ferriss", "person", "休·费里斯", "Hugh Ferriss", "L276",
         "纽约建筑师与建筑画家（1889—1962），1929 年出版《明天的大都会》，其摩天大楼绘画比例超越任何已建建筑，并绘有升高的高速公路，直接受《大都会》影响。",
         "Hugh Ferriss, draughtsman of the coming skyscraper city.",
         [("birth_death", "L276", "休·费里斯（Hugh Ferris, 1889—1962）"),
          ("occupation", "L276", "纽约建筑师和建筑画家"),
          ("representative_works", "L276", "1929年出版的书《明天的大都会》中对摩天大楼精彩的绘画")],
         section=US, sub=""),

    card("C8194", "tomorrows-metropolis", "publication", "《明天的大都会》", "The Metropolis of Tomorrow", "L276",
         "费里斯 1929 年的建筑绘画集，所绘建筑物形态与贝尔·盖迪斯模型不同，却同样在比例上超越现实，并画出升高的高速公路。",
         "Ferriss's 1929 book of future skyscraper drawings.",
         [("title_original", "L276", "1929年出版的书《明天的大都会》"),
          ("contents", "L276", "它们的比例超越了任何以往建造的建筑，并且在一些画中，费里斯像朗在电影中所设计的那样，绘制了升高的高速公路")],
         section=US, sub="monograph"),

    card("C8195", "popular-mechanics", "publication", "《流行力学》", "Popular Mechanics", "L278",
         "大众科技杂志，定期刊登贝尔·盖迪斯等顾问设计师构想、有时已造出的流线型交通工具，把未来想象扩散给公众。",
         "Popular Mechanics, which spread the streamlined future.",
         [("title_original", "L278", "《流行力学》等杂志定期刊登他和其他顾问设计师构想以及有时是设计出来的流线型交通工具")],
         section=US, sub="periodical"),

    card("C8196", "dreyfuss-office", "institution", "德雷夫斯事务所", "Dreyfuss office", "L280",
         "德雷夫斯 1928 年创办的事务所（晚于贝尔·盖迪斯一年）；虽在 1930 年代末的机车上用流线型，后期转向以分析产品整体改进需求来开展设计。",
         "Dreyfuss's office, which moved from styling to analysis.",
         [("official_name", "L280", "亨利·德雷夫斯在贝尔·盖迪斯开设事务所一年后的1928年也创办了自己的事务所"),
          ("institution_type", "L280", "通过分析产品的整体改进需求来开展设计")],
         section=US, sub=""),

    card("C8197", "ge-refrigerator", "work", "通用电气冰箱", "GE refrigerator", "L280",
         "德雷夫斯 1933 年起为通用电气重新设计的冰箱：以「白盒子」隐藏冷凝器、取消传统座椅式支腿；此前冷凝器置于顶部并被当作不可替代的标记，连贝尔·盖迪斯 1930 年的改进也未能说服公司改动。",
         "Dreyfuss's white-box GE refrigerator.",
         [("title_original", "L280", "德雷夫斯早期的委托中就有对通用电气公司的冰箱的重新设计"),
          ("visual_features", "L280", "德雷夫斯事务所创造了一种清洁的“白盒子”，冷凝器被隐藏起来，来自传统座椅设计的腿被取消"),
          ("what_it_encodes", "L280", "冰箱以前的设计师将冷凝器放在顶部，作为一个不可替代的标记")],
         section=US, sub=""),

    card("C8198", "cleanlining", "term", "「清爽风」", "cleanlining", "L282",
         "德雷夫斯对标准电炉与 GE 冰箱所代表的简化现代视觉语言的命名；此前现代主义主要用于家具与灯具，经贝尔·盖迪斯与德雷夫斯之手才进入电炉、冰箱等家电。",
         "Cleanlining, Dreyfuss's name for the simplified appliance look.",
         [("term_original", "L282", "德雷夫斯后来将它定义为“清爽风”（“cleanlining”）"),
          ("definition", "L282", "贝尔·盖迪斯设计的标准电炉和德雷夫斯的GE冰箱都为家用电器和其他工业产品使用了简化的现代视觉语言")],
         section=US, sub="style_term"),

    card("C8199", "sears-roebuck", "institution", "西尔斯·罗巴克", "Sears Roebuck", "L284",
         "美国邮购与零售巨头，1933 年聘德雷夫斯事务所设计高端洗衣机以求摆脱「农民邮件订购商品供应商」的名声并避开价格战；1935 年又推出罗维设计的冷点冰箱。",
         "Sears Roebuck, which used design to move upmarket.",
         [("official_name", "L284", "西尔斯·罗巴克（Sears Roebuck）聘请德雷夫斯事务所设计一款新的高端洗衣机"),
          ("institution_type", "L284", "农民邮件订购商品供应商")],
         section=US, sub=""),

    card("C8200", "toprator-washer", "work", "托普瑞特洗衣机", "Toperator washer", "L284",
         "德雷夫斯 1933 年为西尔斯设计的高端洗衣机，控制器集中置于洗衣桶上的榨干臂上；发动机与洗衣桶同藏于整体外壳，配镀铬环镶边的蓝绿色搪瓷外壳。西尔斯仿效标准燃气公司以设计师之名命名产品以提升声望。",
         "Dreyfuss's Toperator washer for Sears.",
         [("title_original", "L284", "他称之为“托普瑞特”（“Toperator”）"),
          ("visual_features", "L284", "镀铬环镶边的蓝绿色搪瓷外壳增强了外观的吸引力"),
          ("what_it_encodes", "L284", "因为它的控制器都位于洗衣桶上的榨干臂上")],
         section=US, sub=""),

    card("C8201", "bell-labs", "institution", "贝尔电话实验室", "Bell Telephone Laboratories", "L286",
         "美国电话系统的研究机构，1930 年起与德雷夫斯合作，分析消费者对现有设计的反馈并提出外观改进，最终委托其设计贝尔 302 桌面电话。",
         "Bell Labs, where designer and engineers worked side by side.",
         [("official_name", "L286", "1930年，德雷夫斯开始与贝尔实验室合作"),
          ("institution_type", "L286", "分析消费者对当前设计的反馈，提出外观改进的建议")],
         section=US, sub=""),

    card("C8202", "bell-302", "work", "贝尔 302 桌面电话", "Bell 302 desk telephone", "L286",
         "德雷夫斯为贝尔实验室设计的桌面电话，1937 年投产；在琼·海尔伯格 1930 年为爱立信所作设计的基础上发展，是工业设计师与公司工程师紧密合作的例证。",
         "The Bell 302, product of designer-engineer collaboration.",
         [("title_original", "L286", "委托他设计了后来的贝尔302桌面电话"),
          ("year", "L286", "这款电话1937年投入生产"),
          ("what_it_encodes", "L286", "德雷夫斯在琼·海尔伯格（Jean Heiberg）1930年为瑞典爱立信公司所做设计的基础上设计")],
         section=US, sub=""),

    card("C8203", "jean-heiberg", "person", "琼·海尔伯格", "Jean Heiberg", "L286",
         "设计师，1930 年为瑞典爱立信公司所作电话设计成为德雷夫斯贝尔 302 的基础。",
         "Jean Heiberg, whose Ericsson design preceded the 302.",
         [("occupation", "L286", "琼·海尔伯格（Jean Heiberg）1930年为瑞典爱立信公司所做设计")],
         section=US, sub=""),

    card("C8204", "gestetner-duplicator", "work", "盖斯特纳复印机", "Gestetner duplicator", "L294",
         "罗维 1929 年受盖斯特纳委托、五天内重新设计的油印机：把许多暴露部件封入整体外壳，1933 年投产时外壳采用被视为第一种合成树脂塑料的胶木；外观与机械功能同时改进。",
         "Loewy's five-day redesign of the Gestetner duplicator.",
         [("title_original", "L294", "在雷蒙德·罗维1929年重新设计的盖斯特纳复印机上得到最佳诠释"),
          ("visual_features", "L294", "随后将它们封入一个整体外壳下"),
          ("medium", "L294", "外壳采用被认为是第一种合成树脂制成的塑料材料的胶木")],
         section=US, sub="machine"),

    card("C8205", "sigmund-gestetner", "person", "西玛德·盖斯特纳", "Sigmund Gestetner", "L294",
         "英国油印机制造商，在伦敦晚宴上结识罗维，委托其五天内重新设计机器。",
         "Sigmund Gestetner, who gave Loewy five days.",
         [("occupation", "L294", "西玛德·盖斯特纳（Sigmund Gestetner）在一次伦敦晚宴上遇到罗维"),
          ("contribution_scope", "L294", "委托他5天内重新设计他的油印机")],
         section=US, sub=""),

    card("C8206", "shelton-looms", "institution", "谢尔顿织布机", "Shelton Looms", "L296",
         "纺织企业，罗维在盖斯特纳项目成功后为其做纺织品设计，是其业务从机器扩展到织物的例证。",
         "Shelton Looms, for whom Loewy designed textiles.",
         [("official_name", "L296", "谢尔顿织布机（Shelton Looms）")],
         section=US, sub=""),

    card("C8207", "hupmobile", "work", "霍普莫比尔汽车", "Hupmobile", "L296",
         "罗维 1934 年设计的汽车，使他进入最难的汽车制造领域；此后他大量发布效果图，演示电话、轮船、汽车、服装由传统风格转为流线型后的变化。",
         "Loewy's 1934 Hupmobile, his entry into car design.",
         [("title_original", "L296", "通过1934年的霍普莫比尔（Hupmobile）汽车设计进入了最难的汽车制造领域")],
         section=US, sub=""),

    card("C8208", "multidisciplinary-office", "concept", "多学科顾问事务所", "the multidisciplinary consultancy", "L298",
         "第一代顾问设计师的组织成就：把工程师、建筑师、绘图员与模型师编入同一事务所，为产品制作效果图与模型，业务范围用罗维的话说是「从唇膏到轮船」。",
         "The consultancy that pooled engineers, architects and model makers.",
         [("thesis", "L298", "他们组织起包括工程师、建筑师、绘图员和模型师在内的多学科的事务所，为产品制作效果图和模型"),
          ("context", "L298", "用罗维的话说领域涵盖“从唇膏到轮船”"),
          ("critique", "L298", "事实上这揭示了顾问设计师最大的成就之一")],
         section=US, sub=""),

    card("C8209", "contemporary-american-industrial-art-1934", "event", "当代美国工业艺术展", "Contemporary American Industrial Art exhibition", "L298",
         "1934 年大都会博物馆展览，罗维与舞台设计师西蒙森为其设计事务所模型，把设计师本人塑造成衣冠楚楚的商人形象，用以向客户证明设计的价值。",
         "The 1934 Met exhibition where Loewy staged himself.",
         [("date", "L298", "为1934年大都会博物馆的“当代美国工业艺术展”"),
          ("participants", "L298", "他和舞台设计师李·西蒙森（Lee Simonson）一起")],
         section=US, sub=""),
]
