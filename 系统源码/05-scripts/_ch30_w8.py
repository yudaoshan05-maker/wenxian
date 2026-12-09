# -*- coding: utf-8 -*-
"""ch30 第 8 批：阿根廷插图杂志与报纸（L226—L243）。"""
import _chapter_util as U
U.CHAPTER = "ch30"
U.CHAPTER_ZH = "拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭"
U.VERSION = "1.4.0"
from _chapter_util import card

AR = "拉丁美洲·阿根廷出版"

ITEMS = [
    card("C9043", "don-quijote-magazine", "publication", "《唐吉诃德》", "Don Quijote", "L226",
         "1880 年布宜诺斯艾利斯成为首都后出版的第一本插图杂志，1884—1905 年发行，融法国政治讽刺与英国《庞奇》传统。",
         "Don Quijote was Buenos Aires's first illustrated magazine (1884-1905).",
         [("title_original", "L226", "《唐吉诃德》（Don Quijote）"),
          ("active_period", "L226", "该刊从1884年诞生一直出版到1905年"),
          ("context", "L226", "虽然布宜诺斯艾利斯作为一个省会城市拥有悠久的历史，但1880年它才正式成为阿根廷的首都，这也成为促进这座城市文化生活的一个因素"),
          ("contents", "L226", "在法国政治讽刺和漫画的丰富遗产、英国《庞奇》（Punch）的幽默写作和插图的基础上，《唐吉诃德》和之后的插图杂志创造了自己的政治文化新闻传统")],
         section=AR),

    card("C9044", "caras-y-caretas", "publication", "《面孔与面具》", "Caras y Caretas", "L228",
         "1890 年创刊于蒙得维的亚，1898 年佩利塞尔与梅奥尔在布宜诺斯艾利斯以周刊重启，是阿根廷插图杂志楷模。",
         "Caras y Caretas was the model Argentine illustrated magazine.",
         [("title_original", "L228", "杂志《面孔与面具》（Caras y Caretas）"),
          ("active_period", "L228", "1890年首次于乌拉圭的蒙得维的亚发刊"),
          ("active_period", "L228", "1898年，佩利塞尔和西班牙同伴、艺术家曼努埃尔·梅奥尔（Manuel Mayol, 1865—1929）在布宜诺斯艾利斯以周刊形式重新推出了这本杂志"),
          ("editor", "L228", "它由西班牙人欧斯塔基奥·佩利塞尔（Eustaquio Pellicer, 1859—1937）创办"),
          ("contents", "L230", "《面孔与面具》以其对艺术、文学和时事的广泛报道而拥有大量读者。它有着大量插图，并成功地将幽默与严肃的新闻相结合")],
         section=AR),

    card("C9045", "eustaquio-pellicer", "person", "欧斯塔基奥·佩利塞尔", "Eustaquio Pellicer", "L228",
         "西班牙人，《面孔与面具》创办者，1890 年在蒙得维的亚发刊，1898 年与梅奥尔在布宜诺斯艾利斯重启。",
         "Eustaquio Pellicer founded Caras y Caretas.",
         [("birth_death", "L228", "欧斯塔基奥·佩利塞尔（Eustaquio Pellicer, 1859—1937）")],
         section=AR),

    card("C9046", "manuel-mayol", "person", "曼努埃尔·梅奥尔", "Manuel Mayol", "L228",
         "西班牙艺术家，曾以笔名“赫拉克利特”在《唐吉诃德》发表图画，与佩利塞尔重启《面孔与面具》，提升杂志艺术性。",
         "Manuel Mayol improved the artistic quality of Caras y Caretas.",
         [("birth_death", "L228", "曼努埃尔·梅奥尔（Manuel Mayol, 1865—1929）"),
          ("contribution_scope", "L228", "梅奥尔早期曾以笔名“赫拉克利特”（Heraclitus）在《唐吉诃德》杂志上发表图画，并在提升杂志的艺术性方面发挥了重要作用")],
         section=AR),

    card("C9047", "caras-y-caretas-art-direction", "concept", "《面孔与面具》的艺术指导", "Art direction at Caras y Caretas", "L230",
         "艺术总监挑选艺术家绘制封面、文章与故事插图，并督导版面排版与字体设计；诞生阿根廷“漫画”雏形。",
         "Caras y Caretas's art directors oversaw illustration, layout and lettering.",
         [("thesis", "L230", "《面孔与面具》和其他插图杂志的艺术总监选择艺术家来为封面、文章和故事绘制插图，并督导版面排版和字体设计"),
          ("constitutive_terms", "L230", "爱德华多·阿尔瓦雷斯（Eduardo Alvarez, 1892—1967）是其中的艺术家之一，他是一名画家、漫画家和插画家，也为杂志做过修图师、排版艺术家和文字设计师"),
          ("evolution", "L230", "每周出版的漫画插图中都包含着阿根廷“漫画”（historietas）或者连环画的雏形"),
          ("context", "L230", "《面孔与面具》上发表的第一篇漫画是最早出现在1912年的《Viruta y Chicharrón》")],
         section=AR),

    card("C9048", "arte-moderno-style", "term", "现代艺术（arte moderno）", "Arte moderno", "L232",
         "布宜诺斯艾利斯对艺术家采用的来自新艺术运动绘画风格的称呼。",
         "Arte moderno was the Buenos Aires term for art nouveau painting style.",
         [("definition", "L232", "一些艺术家采用的来自新艺术运动的绘画风格，在布宜诺斯艾利斯被称为现代艺术（arte moderno）")],
         section=AR),

    card("C9049", "caras-y-caretas-contributors", "concept", "《面孔与面具》的贡献艺术家", "Contributors to Caras y Caretas", "L232",
         "1898—1941 年发行间吸引西、意、乌、玻、秘等国艺术家，包括希门尼斯、鲁克斯、马拉加·格列奈、曹与西里奥。",
         "Caras y Caretas drew contributors from across South America and Europe.",
         [("thesis", "L232", "在1898年至1941年《面孔与面具》的发行年间，该杂志从阿根廷以及其他国家，包括西班牙、意大利、乌拉圭、玻利维亚和秘鲁等地吸引了许多杰出的漫画家、艺术家、插画家和记者"),
          ("constitutive_terms", "L232", "身为另一本周刊《现代生活》（La Vida Moderna）合伙人的乌拉圭艺术家奥雷利奥·希门尼斯（Aurelio Giménez, 1877—1910）"),
          ("constitutive_terms", "L232", "曾为包括《面孔与面具》在内的许多杂志工作过的高产艺术家，亚历杭德罗·鲁克斯（Alejandro Roux, 1902—1960）"),
          ("constitutive_terms", "L232", "后来成为报纸《国家》（La Nación）的艺术总监，并被认为是阿根廷第一批广告艺术家之一的秘鲁艺术家和漫画师胡里奥·马拉加·格列奈（Julio Málaga Grenet, 1886—1963）")],
         section=AR),

    card("C9050", "jose-maria-cao", "person", "何塞·马利亚·曹", "José María Cao", "L232",
         "加利西亚移民，擅长政治漫画，是《面孔与面具》最突出的设计艺术家，曾因画政治领袖被短期监禁。",
         "José María Cao was a political cartoonist for Caras y Caretas.",
         [("birth_death", "L232", "何塞·马利亚·曹（José María Cao, 1862—1918）"),
          ("contribution_scope", "L232", "为《面孔与面具》杂志进行设计的艺术家中最突出的当属何塞·马利亚·曹"),
          ("contribution_scope", "L232", "他年轻时就从西班牙东北部的加利西亚省来到了布宜诺斯艾利斯"),
          ("contribution_scope", "L232", "曹擅长政治漫画，在他职业生涯初期，还曾因为画了一位阿根廷政治领袖人物而被短期监禁")],
         section=AR),

    card("C9051", "alejandro-sirio", "person", "亚历杭德罗·西里奥", "Alejandro Sirio", "L234",
         "西班牙艺术家，从《面孔与面具》起步，可能首位阿根廷全能商业艺术家，善黑白细腻线条与复杂纹理，为《唐拉米罗的荣耀》作插画。",
         "Alejandro Sirio was arguably Argentina's first all-round commercial artist.",
         [("contribution_scope", "L234", "除了曹，另一位西班牙艺术家亚历杭德罗·西里奥（Alejandro Sirio, 1890—1953）也是从《面孔与面具》杂志开始起步的"),
          ("contribution_scope", "L234", "西里奥可能是阿根廷第一位全能的商业艺术家，他能为周刊和日刊作画，也能创作电影海报或为书籍绘制插图"),
          ("visual_features", "L234", "于是将优雅的线条风格与复杂的纹理结合起来，偶尔与黑色块区形成强烈对比"),
          ("representative_works", "L234", "西里奥最让人记忆犹新的作品是为恩里克·拉雷塔（Enrique Laretta）1908年的历史小说《唐拉米罗的荣耀》（La Gloria de Don Ramiro）所创作的一系列紧凑完整的戏剧插画"),
          ("influence", "L234", "人们很容易便将西里奥视为阿根廷的奥博利·比亚兹莱，但除了学习英国艺术家，西里奥还从其他源泉获得灵感，最终形成了自己的风格")],
         section=AR),

    card("C9052", "plus-ultra-magazine", "publication", "《更超级》", "Plus Ultra", "L239",
         "1915 年《面孔与面具》创办的月刊，平面设计水准高，主要针对西班牙移民社区。",
         "Plus Ultra was a high-design monthly for Spanish immigrants.",
         [("publication_year", "L239", "1915年，《面孔与面具》创办了一份名为《更超级》（Plus Ultra）的月刊"),
          ("contents", "L239", "这份月刊具有很高的平面设计水准，主要针对西班牙移民社区")],
         section=AR),

    card("C9053", "fray-mocho-magazine", "publication", "《弗莱·莫克》", "Fray Mocho", "L239",
         "《面孔与面具》的直接竞争对手，名称取自《面孔与面具》第一编辑的外号。",
         "Fray Mocho was a direct rival of Caras y Caretas.",
         [("context", "L239", "《面孔与面具》的直接竞争对手是《弗莱·莫克》（Fray Mocho）杂志，杂志名称取自《面孔与面具》第一编辑的外号")],
         section=AR),

    card("C9054", "el-hogar-magazine", "publication", "《家》", "El Hogar", "L241",
         "英国人海恩斯创办的家庭杂志，面向不热衷政治讽刺的大众，雇佣许多《面孔与面具》的艺术家。",
         "El Hogar was a family magazine founded by Alberto Haynes.",
         [("publisher", "L241", "在《面孔与面具》创刊几年后，英国人唐·阿尔贝托·海恩斯（Don Alberto Haynes）创办了一本他称之为《家》（El Hogar）的家庭杂志"),
          ("contents", "L241", "相较于《面孔与面具》，《家》是一本大众趣味性杂志，适合不热衷于政治讽刺作品的读者，尽管海恩斯雇佣了许多在《面孔与面具》工作过的艺术家来为《家》中的文章绘制插图"),
          ("editor", "L241", "他的主要合伙人之一是亚历杭德罗·西里奥")],
         section=AR),

    card("C9055", "haynes-publishing-empire", "concept", "海恩斯的出版帝国", "Haynes's publishing empire", "L243",
         "海恩斯以插图杂志构建出版帝国，包括《阿根廷世界》《体育世界》《农业世界》《儿童世界》，报纸《世界》与老报竞争。",
         "Haynes built a publishing empire of illustrated magazines and a newspaper.",
         [("thesis", "L241", "海恩斯开始用其他插画杂志来构建自己的出版帝国"),
          ("constitutive_terms", "L241", "比较有名的包括《阿根廷世界》（El Mundo"),
          ("constitutive_terms", "L243", "更专业的出版物如《体育世界》（Mundo Deportivo）、《农业世界》（Mundo Agrario）和《儿童世界》（Mundo Infantil）"),
          ("context", "L243", "海恩斯所创办的报纸《世界》（El Mundo），与拥有《面孔与面具》和《更超级》的布宜诺斯艾利斯两家最老的报纸《新闻》（La Prensa）和《国家》（La Nación）展开竞争"),
          ("context", "L243", "亚历杭德罗·西里奥与这两家出版商都有过广泛的合作，并取代何塞·玛丽亚·曹，担任了多年《国家》的职业艺术家")],
         section=AR),
]
