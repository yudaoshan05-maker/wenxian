# -*- coding: utf-8 -*-
"""第 28 章 · 第 32 批：设计教育·设计学校（卡耐基、普拉特、纽大、哥伦比亚、帕萨迪纳）（L611—L621）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

EDU = "美国·设计教育"

ITEMS = [
    card("C8456", "carnegie-tech-id-course", "event", "卡耐基理工工业设计专业开办", "first industrial design course at Carnegie Tech", "L615",
         "1934 年匹兹堡卡耐基理工学院开办美国第一个培养工业设计师的项目：由多纳主持，考斯特罗教先导课程，学生学材料、模型制作与工业流程，并参观工厂。",
         "The first American programme for training industrial designers, 1934.",
         [("date", "L615", "美国第一个培养工业设计师的项目于1934年开办于匹兹堡的卡耐基理工学院"),
          ("participants", "L615", "主要教师有曾经在西屋电器公司担任设计师的唐纳德·多纳（Donald Dohner, 1897—1943）"),
          ("result", "L615", "学生也学习材料、模型制作和工业流程，并且通过参观工厂了解生产")],
         section=EDU, rel=[("occurred_in", "carnegie-institute-of-technology", "L615 载该项目开办于匹兹堡的卡耐基理工学院。", "卡耐基理工学院")]),

    card("C8457", "alexander-kostellow", "person", "亚历山大·考斯特罗", "Alexander Kostellow", "L615",
         "美国设计教育家（1900—1954），原油画教授；在卡耐基理工教先导课程，后随多纳转入普拉特，长期主持工业设计教育。",
         "Alexander Kostellow, who taught the foundation course.",
         [("birth_death", "L615", "亚历山大·考斯特罗（Alexander Kostellow, 1900—1954）"),
          ("occupation", "L615", "油画教授"),
          ("contribution_scope", "L615", "教授先导课程，向学生展示如何将艺术和实用的品质加入到工业产品设计中")],
         section=EDU, rel=[("employed_by", "pratt-institute", "L615 载其与妻子随多纳转入普拉特任教。", "普拉特艺术学院")]),

    card("C8458", "rowena-reed", "person", "罗威娜·里德", "Rowena Reed", "L615",
         "美国设计教育家（1900—1988），曾在卡耐基理工教雕塑，后与考斯特罗一同在普拉特任教多年，是普拉特工业设计教学的长期支柱。",
         "Rowena Reed, long-time Pratt design teacher.",
         [("birth_death", "L615", "罗威娜·里德（Rowena Reed, 1900—1988）"),
          ("occupation", "L615", "曾在卡耐基理工教雕塑的"),
          ("contribution_scope", "L615", "亚历山大·考斯特罗和罗威娜·里德还在这里任教了许多年")],
         section=EDU, rel=[("employed_by", "pratt-institute", "L615 载其在普拉特任教多年。", "普拉特艺术学院")]),

    card("C8459", "pratt-institute", "institution", "普拉特艺术学院", "Pratt Institute", "L615",
         "纽约的艺术与设计学校；1935 年多纳在此开设与卡耐基理工相似的工业设计专业，聘考斯特罗夫妇任教，成为美国工业设计教育的第二个据点。",
         "Pratt Institute, where Dohner set up a parallel programme.",
         [("official_name", "L615", "普拉特艺术学院"),
          ("collections", "L615", "一年后他聘用了考斯特罗和他的妻子")],
         section=EDU),

    card("C8460", "pratt-industrial-design", "concept", "普拉特承接的卡耐基模式", "the Carnegie model at Pratt", "L615",
         "普拉特的工业设计教育直接承自卡耐基理工：多纳、考斯特罗、里德三人把同一套课程与人马搬到纽约，形成以先导课程＋材料与工艺训练为核心的「卡耐基模式」，延续至 1944 年后。",
         "How the Carnegie model was transplanted to Pratt.",
         [("thesis", "L615", "考斯特罗夫妻和多纳随后在普拉特发展来自卡耐基模式的工业设计教育"),
          ("context", "L615", "直到1944年多纳去世后")],
         section=EDU, rel=[("instantiates", "pratt-institute", "L615 载该模式在普拉特落地并延续。", "普拉特艺术学院")]),

    card("C8461", "nyu-industrial-design", "event", "纽约大学创办工业设计系", "NYU industrial design department", "L615",
         "1940 年纽约大学邀请唐纳德·戴斯凯协助创办工业设计系；动因之一是普拉特的专业教育给人留下深刻印象，说明工业设计教育此时已被高校视为独立学科。",
         "NYU's industrial design department, founded 1940.",
         [("date", "L615", "1940年纽约大学邀请唐纳德·戴斯凯协助创办工业设计系"),
          ("cause", "L615", "也许普拉特学院的专业教育令人印象深刻")],
         section=EDU, rel=[("involves_person", "donald-deskey", "L615 载纽大邀戴斯凯协助创办该系。", "唐纳德·戴斯凯")]),

    card("C8462", "kiesler-columbia-lab", "institution", "哥伦比亚大学设计实验室", "Kiesler's design laboratory at Columbia", "L617",
         "1927—1943 年由基斯勒领导、设在哥伦比亚大学建筑系下的设计实验室；比其先锋派背景所暗示的更商业化，研究人如何使用空间。",
         "The design laboratory Kiesler ran at Columbia.",
         [("official_name", "L617", "哥伦比亚大学建筑系下的设计相关的实验室"),
          ("active_period", "L617", "从1927年到1943年"),
          ("institution_type", "L617", "这个项目比凯斯勒的先锋派艺术家的背景可能暗示得更商业化")],
         section=EDU, rel=[("led_by", "frederick-kiesler", "L617 载该实验室由基斯勒领导。", "弗雷德里克·基斯勒")]),

    card("C8463", "contemporary-art-in-shop-display", "publication", "《商店及其展示中的当代艺术》", "Contemporary Art in Shop and Display", "L617",
         "基斯勒 1930 年出版的著作，总结其在纽约所做的商店橱窗设计等商业项目，把先锋派手法带入商品展示。",
         "Kiesler's 1930 book on shop display.",
         [("title_original", "L617", "《商店及其展示中的当代艺术》"),
          ("publication_year", "L617", "并在1930年出版了一本这方面的书"),
          ("contents", "L617", "他参与了一些商业项目，如商店橱窗设计")],
         section=EDU, rel=[("authored_by", "frederick-kiesler", "L617 载该书为基斯勒所出。", "弗雷德里克·基斯勒")]),

    card("C8464", "endless-house", "work", "无尽住宅", "Endless House", "L617",
         "基斯勒 1958—1959 年的住宅方案，把「人如何利用空间」的理论落成连续、无明确尽端的生物形态空间，是其空间研究的集中体现。",
         "Kiesler's Endless House project.",
         [("title_original", "L617", "“无尽住宅”（Endless House）项目"),
          ("year", "L617", "1958年到1959年的"),
          ("what_it_encodes", "L617", "他在设计中探索了相关理论")],
         section=EDU, rel=[("created_by", "frederick-kiesler", "L617 载该项目为基斯勒所作。", "弗雷德里克·基斯勒")]),

    card("C8465", "walter-baermann", "person", "沃尔特·贝尔曼", "Walter Baermann", "L619",
         "在德国获建筑与工程学位、在慕尼黑大学获博士学位的教育家（1903—1972）；1929 年应厄本之邀赴美，1937 年协助创办帕萨迪纳设计研究学院并任院长，把社会科学引入设计训练。",
         "Walter Baermann, who shaped the Pasadena school.",
         [("birth_death", "L619", "沃尔特·贝尔曼（Walter Baermann, 1903—1972）"),
          ("education", "L619", "曾在德国获得建筑和工程学位并在慕尼黑大学获得博士学位的"),
          ("contribution_scope", "L619", "1937年帮助他在帕萨迪纳创立了私立的设计研究学院，后来还成为了它的院长")],
         section=EDU, rel=[("employed_by", "design-research-school", "L619 载其后来成为该学院院长。", "设计研究学院")]),

    card("C8466", "design-research-school", "institution", "设计研究学院", "Design Research School", "L619",
         "1937 年由厄本在帕萨迪纳创办、贝尔曼协助建立的私立设计学校；第一年做材料与制造课题并修经济、社会、技术课程，第二年独立完成论文，1941 年并入加州理工学院。",
         "The Design Research School in Pasadena.",
         [("official_name", "L619", "私立的设计研究学院"),
          ("location", "L619", "在帕萨迪纳"),
          ("collections", "L619", "第一年期间，学生参加涉及工业材料和制造过程的设计项目和工作室"),
          ("parent_institution", "L619", "学院1941年成为了加利福尼亚理工学院的一部分")],
         section=EDU),

    card("C8467", "baermann-curriculum", "concept", "设计研究学院的课程结构", "the Pasadena curriculum", "L619",
         "两年制、由具体到抽象：第一年做材料与制造课题并修经济社会技术课，第二年处理更大的问题并独立写论文；贝尔曼以此把更严谨的智力方法引入设计训练，区别于职业化课程。",
         "The two-year curriculum at Pasadena.",
         [("thesis", "L619", "贝尔曼将社会科学课程列入学院课程，将更严谨的智力方法用于设计训练，而不是其他课程的传统方式"),
          ("context", "L619", "同时也选修经济、社会和技术方面的课程和讲座"),
          ("evolution", "L619", "第二年，学院会给出更大的问题，并要求学生独立完成一篇论文")],
         section=EDU, rel=[("instantiates", "design-research-school", "L619 载该课程即该学院的安排。", "设计研究学院")]),

    card("C8468", "design-education-two-paths", "concept", "设计教育的两条路线", "two paths in design education", "L621",
         "美国设计教育此时分成两支：卡耐基、普拉特一路实用而职业化，为产业培养学生、不鼓动其改变行业处境；另一路更理想主义，接英格兰与斯堪的纳维亚的手工艺协会传统、以及魏玛与德绍包豪斯的先锋派。",
         "The vocational and the idealist paths in American design education.",
         [("thesis", "L621", "卡耐基、普拉特和其他学习它们的学院的设计专业都是实用的、职业化的"),
          ("critique", "L621", "它们为产业培养学生，并没有试图灌输学生改变设计职业或设计师工作条件的想法"),
          ("context", "L621", "然而，其他一些项目的设计教育则更加理想主义，一方面学习英格兰和斯堪的纳维亚过去的手工艺协会，另一方面与欧洲的先锋派艺术运动，特别是魏玛和德绍包豪斯出现的艺术运动联系起来")],
         section=EDU),
]
