# -*- coding: utf-8 -*-
"""ch29 第 11 批：巴西书籍出版与设计（L506—L528）。"""
import _chapter_util as U
U.CHAPTER = "ch29"
U.CHAPTER_ZH = "拉丁美洲：古巴、墨西哥和巴西"
U.VERSION = "1.4.0"
from _chapter_util import card

BRB = "拉丁美洲·巴西书籍"

ITEMS = [
    card("C8896", "brazil-book-trade-post-wwi", "concept", "一战后巴西图书业", "Brazil's book trade after WWI", "L506",
         "一战后图书交易未充分发展，一些巴西作者的书在欧洲出版再国内分销，书店稀少使分销困难。",
         "Brazil's book trade was underdeveloped after WWI.",
         [("thesis", "L506", "在第一次世界大战结束时，图书交易在巴西仍然没有得到充分的发展"),
          ("context", "L506", "一些巴西作者的书是在欧洲出版，然后在国内分销"),
          ("constitutive_terms", "L506", "因为书店和类似售卖图书的卖场很少，这导致分销成为一件很困难的事")],
         section=BRB),

    card("C8897", "monteiro-lobato", "person", "蒙泰罗·洛巴托", "Monteiro Lobato", "L508",
         "巴西现代出版业开山鼻祖，作家、记者、顽固民族主义者；1918 年《白色真菌》成为民族主义运动战斗口号。",
         "Monteiro Lobato was the founder of modern Brazilian publishing.",
         [("birth_death", "L508", "何塞·本尼迪克特·蒙泰罗·洛巴托（José Bento Monteiro Lobato, 1882—1948）"),
          ("contribution_scope", "L508", "巴西现代出版业的开山鼻祖通常被认为是何塞·本尼迪克特·蒙泰罗·洛巴托"),
          ("occupation", "L508", "他既是作家、记者，也是一名顽固的民族主义者"),
          ("representative_works", "L508", "1918年，蒙泰罗·洛巴托出版了一套极其成功的故事书——《白色真菌》（Urupês）"),
          ("contribution_scope", "L508", "这本书也成为了正在兴起的民族主义运动的战斗口号")],
         section=BRB),

    card("C8898", "urupes-nature-cover", "work", "《白色真菌》封面", "Urupês cover", "L508",
         "《白色真菌》封面绘制典型巴西植物插画，被视为民族主义运动战斗口号。",
         "The Urupês cover featured typical Brazilian plants.",
         [("title_original", "L508", "《白色真菌》（Urupês）"),
          ("visual_features", "L508", "该书的封面上绘制了典型的巴西的植物，这些插画")],
         section=BRB),

    card("C8899", "lobato-publishing-innovations", "concept", "洛巴托的出版革新", "Lobato's publishing innovations", "L510",
         "他注重封面设计、现代化版式，以简洁排版取代拥挤页面，并委托重要艺术家、插画家、漫画家设计封面。",
         "Lobato modernized Brazilian book cover design and layouts.",
         [("thesis", "L510", "蒙泰罗·洛巴托开始着手来发展一家出版公司，并在许多方面都尝试进行革新"),
          ("constitutive_terms", "L510", "其中之一便是将更多的注意力放在出版社书籍的封面设计上"),
          ("constitutive_terms", "L510", "蒙泰罗·洛巴托还将自己出版社的书籍版式与《巴西杂志》一道进行了现代化，用采取更加简洁的排版布局取代传统的拥挤的页面"),
          ("constitutive_terms", "L512", "蒙泰罗·洛巴托委托各位重要的艺术家、插画家、漫画家们来为他设计书籍封面")],
         section=BRB),

    card("C8900", "juvenal-prado", "person", "朱韦纳尔·普拉多", "Juvenal Prado", "L510",
         "巴西设计师，受蒙泰罗·洛巴托聘请重新设计《巴西杂志》，也活跃于书籍插画、装饰与封面领域。",
         "Juvenal Prado redesigned Revista do Brasil and designed book covers.",
         [("contribution_scope", "L510", "他还聘请了朱韦纳尔·普拉多（Juvenal Prado, 1895—1980）重新设计《巴西杂志》"),
          ("contribution_scope", "L540", "他像佩姆一样，也是一位活跃于书籍插画、装饰以及书籍封面领域的设计师")],
         section=BRB),

    card("C8901", "jose-olympio", "institution", "何塞·奥林匹亚出版书屋", "Livraria José Olympio Editora", "L514",
         "欣赏洛巴托设计策略的出版商之一，30—40 年代出版大量政治文学作品，以精美图书闻名。",
         "Livraria José Olympio Editora became known for finely designed books.",
         [("official_name", "L514", "何塞·奥林匹亚出版书屋（Livraria José Olympio Edit"),
          ("publishing_roles", "L514", "在为数不多欣赏蒙泰罗·洛巴托的设计策略的出版商中，包括何塞·奥林匹亚（José Olympio）"),
          ("publishing_roles", "L516", "20世纪30年代至40年代间出版了大量政治和文学作品")],
         section=BRB),

    card("C8902", "tomas-santa-rosa", "person", "托马斯·圣·罗沙", "Tomás Santa Rosa", "L516",
         "从巴西东北部迁居里约的艺术家，以设计书籍为生，为奥林匹亚出版赢得精美图书美誉。",
         "Tomás Santa Rosa designed books for José Olympio in Rio.",
         [("birth_death", "L516", "托马斯·圣·罗沙（Tomás Santa Rosa, 1909—1956）"),
          ("active_period", "L516", "他是从巴西的东北部地区迁居到里约的"),
          ("occupation", "L516", "并在此以设计书籍为生"),
          ("contribution_scope", "L516", "奥林匹亚出版之所以能够赢得精美图书的美誉，还要归功于托马斯·圣·罗沙")],
         section=BRB),

    card("C8903", "livraria-do-globo", "institution", "环球书店", "Livraria do Globo", "L520",
         "位于阿雷格里港的出版社，1883 年成立、20 年代末活跃，以译作出版著称，与瓦加斯政府有特殊关系。",
         "Livraria do Globo was a Porto Alegre publisher known for translations.",
         [("official_name", "L520", "环球书店（Livraria do Globo）"),
          ("location", "L520", "位于南里奥格兰德州省（Rio Grande do Sul）的阿雷格里港（Porto Alegre）"),
          ("active_period", "L520", "虽然早在1883年该社便成立了，但直到20世纪20年代末，环球书店才在书籍出版领域活跃起来"),
          ("publishing_roles", "L522", "环球书店则以其译作出版而著称，尤其是英美作家的作品"),
          ("publishing_roles", "L522", "并为政府的教育项目出版了不少道德说教材料")],
         section=BRB),

    card("C8904", "ernst-zeuner", "person", "恩斯特·泽恩", "Ernst Zeuner", "L524",
         "1922 年来巴西的德国移民，曾就读莱比锡图形艺术与书籍设计学院，任环球书店设计部主管。",
         "Ernst Zeuner led the design department at Livraria do Globo.",
         [("occupation", "L524", "环球书店的主要设计师是恩斯特·泽恩(Ernst Zeuner)"),
          ("active_period", "L524", "一位1922年来到巴西的德国移民"),
          ("education", "L524", "在德国时，他曾在莱比锡图形艺术与书籍设计学院（Leipzig Hochschule für Graphische Kunst und Buchgewerbe）求学"),
          ("associated_institutions", "L526", "管理层在出版社内创立了设计部，并指派泽恩作为主管")],
         section=BRB),

    card("C8905", "zeuner-fantoches", "work", "《木偶》设计", "Fantoches design", "L526",
         "泽恩为埃里克·维瑞斯莫小说《木偶》所做的设计，体现其在插画、排版与字体排印上的多才多艺。",
         "Zeuner's design for Fantoches exemplified his versatility.",
         [("creator", "L526", "他为埃里克·维瑞斯莫的小说《木偶》（Fantoches）所做的设计便是很好的例证"),
          ("contribution_scope", "L526", "泽恩多才多艺，在插画、排版以及字体排印方面都很有天赋")],
         section=BRB),

    card("C8906", "globo-design-team", "event", "环球书店设计部", "Globo design department", "L528",
         "泽恩麾下设计师包括法赫伦、科泽、费德里西；前者为儿童书画封面，后者为环球书店设计过百余本书。",
         "Globo's design department included Fahrion, Koetz and Faedrich.",
         [("participants", "L528", "若昂·法赫伦（João Fahrion, 1898—1970），他曾在欧洲学习绘画，并为儿童书籍设计了不少封面和插画"),
          ("participants", "L528", "埃德加·科泽（Edgar Koetz, 1913—1969）"),
          ("participants", "L528", "纳尔逊·博伊拉·费德里西（Nelson Boeira Faedrich, 1912—1994）"),
          ("result", "L528", "曾为环球书店设计过100多本书和许多封面")],
         section=BRB),
]
