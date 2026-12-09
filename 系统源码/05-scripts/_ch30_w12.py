# -*- coding: utf-8 -*-
"""ch30 第 12 批：哥伦比亚手工艺培训与平面设计基础（L321—L333）。"""
import _chapter_util as U
U.CHAPTER = "ch30"
U.CHAPTER_ZH = "拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭"
U.VERSION = "1.4.0"
from _chapter_util import card

CO = "拉丁美洲·哥伦比亚设计教育"
COG = "拉丁美洲·哥伦比亚平面设计"

ITEMS = [
    card("C9090", "colombia-artes-y-oficios-schools", "institution", "艺术和贸易学院", "Escuelas de Artes y Oficios", "L323",
         "19 世纪 70 年代起官方建立的技术教育系统，在传统工艺与现代行业课程间摇摆，部分加入珠宝、银饰、皮革与木雕。",
         "Colombia's artes y oficios schools balanced traditional crafts and modern trades.",
         [("official_name", "L323", "许多艺术和贸易学院（Escuelas de Artes y Oficios）建立起来"),
          ("active_period", "L323", "早在19世纪70年代，哥伦比亚就有官方活动负责建立一个技术教育系统"),
          ("collections", "L323", "这些学校在到底教授如铁工、木工和剪裁的传统工艺，还是教授如力学、建筑、铁器和陶器等适应更现代行业的课程之间摇摆不定"),
          ("collections", "L323", "一些学校的课程中也加入了珠宝制作、银饰、皮革制品和木雕等艺术手工艺品制作课"),
          ("context", "L323", "考虑到当时工业发展乏力的现状")],
         section=CO),

    card("C9091", "escuela-profesional-artes-decorativas", "institution", "装饰工业艺术专业学校", "Escuela Profesional de Artes Decorativas e Industriales", "L325",
         "1904 年雷耶斯在波哥大成立，课程循欧洲装饰艺术传统，含银器、陶瓷、金属、木雕、石雕，校长为画家圣塔·马利亚。",
         "The Bogotá decorative arts school followed European traditions.",
         [("official_name", "L325", "装饰工业艺术专业学校（Escuela Profesional de Artes Decorativas e Industriales）"),
          ("active_period", "L325", "1904年，雷耶斯总统在波哥大成立"),
          ("collections", "L325", "他们的课程是遵循欧洲装饰艺术学校的传统路线设置的，包括银器、陶瓷、金属制品、木雕和石雕"),
          ("publishing_roles", "L325", "学校的创始人和第一任校长是画家安德烈斯·德·圣塔·马利亚（Andrés de Santa Maria, 1860—1945），他在法国学习艺术多年，深受印象派的影响"),
          ("context", "L325", "圣塔·马利亚一直担任该校的校长，直到1911年返回欧洲为止"),
          ("context", "L325", "此外，为准备在家工作的妇女而建立的专业院校也出现了")],
         section=CO),

    card("C9092", "colombia-graphic-design-painter-training", "concept", "哥伦比亚平面设计师的画家训练", "Painters as Colombia's early graphic designers", "L329",
         "早期平面设计师、广告艺术家、漫画家与插画家多按画家模式训练，或学于麦德林美术学院，或学于波哥大美术学院。",
         "Early Colombian graphic designers were trained as painters.",
         [("thesis", "L329", "大部分哥伦比亚早期平面设计师、广告艺术家、漫画家和插画家都是按照画家的模式接受训练"),
          ("constitutive_terms", "L329", "其中一部分人曾在创办于1910年的麦德林美术学院学习，包括里卡多·伦多（Ricardo Rendón, 1894—1931）、佩佩·墨西亚（Pepe Mexía, 1895—1978）、何塞·波萨达·埃切维里（José Posada Echeverri, 1906—1952）和埃拉迪奥·维莱兹（Eladio Vélez, 1897—1967）等"),
          ("context", "L329", "其他的商业艺术家则在于1886年成立的波哥大美术学院学习")],
         section=COG),

    card("C9093", "los-panidas", "concept", "“洛斯·潘尼达斯”", "Los Panidas", "L329",
         "伦多与墨西亚创始的组织，以牧神潘命名，拥护艺术、文学与哲学最新观点，1915 年《潘尼达斯评论》出版达顶峰。",
         "Los Panidas was an avant-garde Medellín artists' group.",
         [("thesis", "L329", "伦多和墨西亚都是“洛斯·潘尼达斯”（Los Panidas）的创始人"),
          ("constitutive_terms", "L329", "“洛斯·潘尼达斯”是一个以牧神潘（god Pan）之名来命名的组织，它拥护各种艺术、文学和哲学的最新观点"),
          ("context", "L329", "1915年《潘尼达斯评论》（Revista las Panidas）出版时，该组织达到了顶峰"),
          ("influence", "L329", "虽然存在时间短，但它对哥伦比亚艺术和文学新趋势的发展产生了强烈影响")],
         section=COG),

    card("C9094", "el-grafico-magazine", "publication", "《图形》", "El Gráfico", "L331",
         "1910 年在波哥大发行的周刊，目的之一是促进广告的应用。",
         "El Gráfico was a Bogotá weekly promoting advertising.",
         [("active_period", "L331", "1910年，周刊《图形》（El Grafico）在波哥大发行"),
          ("contents", "L331", "其目的之一是促进广告的应用")],
         section=COG),

    card("C9095", "el-tiempo-newspaper", "publication", "《天气》", "El Tiempo", "L331",
         "1911 年首次在波哥大出版的报纸，早期广告刊登于此类大都市报纸。",
         "El Tiempo was a Bogotá newspaper carrying early advertising.",
         [("title_original", "L331", "《天气》（El Tiempo）"),
          ("active_period", "L331", "1911年首次在波哥大出版的报纸"),
          ("context", "L331", "早期广告刊登在大都市报纸上")],
         section=COG),

    card("C9096", "cromos-magazine", "publication", "《科洛莫斯》", "Cromos", "L331",
         "1916 年成立的早期插画杂志，常复制哥伦比亚与欧洲艺术家作品作封面，首用科里奥拉诺·雷多作品。",
         "Cromos was an illustrated magazine founded in 1916.",
         [("title_original", "L331", "《科洛莫斯》（Cromos）"),
          ("active_period", "L331", "一本成立于1916年的早期插画杂志"),
          ("contents", "L331", "《科洛莫斯》的编辑通常会复制哥伦比亚和欧洲艺术家的作品作为杂志封面"),
          ("editor", "L331", "第一个被使用的作品来自科里奥拉诺·雷多（Coriolano Leudo, 1866—1957）。他是一名杰出的波哥大画家，也是波哥大美术学院第一批教授之一"),
          ("context", "L331", "雷多还是一位插画家，其作品包括被广泛使用的批评酒类消费的政府教科书插图等")],
         section=COG),

    card("C9097", "rinaldo-scandroglio", "person", "里纳尔多·斯堪多洛格里克", "Rinaldo Scandroglio", "L331",
         "1926 年从意大利抵波哥大，为《科洛莫斯》创作大量插图，借鉴立体派与未来主义。",
         "Rinaldo Scandroglio brought cubist and futurist motifs to Cromos.",
         [("birth_death", "L331", "里纳尔多·斯堪多洛格里克（Rinaldo Scandroglio，生卒不详）"),
          ("active_period", "L331", "1926年，从意大利抵达波哥大的意大利艺术家"),
          ("contribution_scope", "L331", "也为《科洛莫斯》创作了大量插图，其中不少绘画借鉴了立体派和未来主义的先例")],
         section=COG),
]
