# -*- coding: utf-8 -*-
"""ch30 第 10 批：阿根廷书籍设计（L265—L277）。"""
import _chapter_util as U
U.CHAPTER = "ch30"
U.CHAPTER_ZH = "拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭"
U.VERSION = "1.4.0"
from _chapter_util import card

AR = "拉丁美洲·阿根廷书籍设计"

ITEMS = [
    card("C9064", "argentina-spanish-book-publishing-1936", "concept", "阿根廷西班牙语书籍出版", "Argentina as Spanish-language book publisher", "L265",
         "1936 年阿根廷成世界最大西语书籍出版国，欧洲与拉美移民（多为逃弗朗科的西班牙人）聚集布宜诺斯艾利斯。",
         "By 1936 Argentina was the world's largest Spanish-language book publisher.",
         [("thesis", "L265", "到 1936 年，阿根廷已经成为世界上最大的西班牙语书籍出版商"),
          ("cause", "L265", "大量知识分子、艺术家甚至印刷工作者都从欧洲和拉丁美洲其他地方移民到阿根廷"),
          ("context", "L265", "许多西班牙人逃离了造成西班牙内战的弗朗西斯科·弗朗科将军的专制政权"),
          ("context", "L265", "大多数移民定居在布宜诺斯艾利斯，因为这里是阿根廷国内最大的印刷企业聚集地，有着装订厂、纸张供应商以及出版企业需要的其他所有服务"),
          ("context", "L265", "许多移民都受过良好教育，成为阿根廷中产阶级并购买书籍、杂志和报纸")],
         section=AR),

    card("C9065", "argentine-immigrant-ideas", "concept", "移民带来的新理念", "Immigrant ideas in Argentina", "L267",
         "西班牙移民带来社会主义、无政府主义与构成主义等前卫运动的视觉遗产，印刷工人多为无政府主义者。",
         "Spanish immigrants brought socialist, anarchist and constructivist ideas.",
         [("thesis", "L267", "随着西班牙移民的到来，许多新理念都纷纷涌现，如关于社会主义、无政府主义，还有诸如构成主义之类的前卫运动留下的视觉遗产等"),
          ("context", "L267", "大多数印刷店工人都是无政府主义者，其中不少还加入了不同的无政府主义联盟")],
         section=AR),

    card("C9066", "nosotros-magazine", "publication", "《我们》", "Nosotros", "L269",
         "阿根廷第一批文学杂志之一，1907—1943 年发行，20 年代被以博尔赫斯为代表的先锋作家抵制。",
         "Nosotros was an early Argentine literary magazine (1907-1943).",
         [("title_original", "L269", "《我们》（Nosotros）"),
          ("active_period", "L269", "在1907年至1943年之间发行"),
          ("contents", "L269", "是阿根廷第一批文学杂志之一"),
          ("context", "L269", "但到了20世纪20年代，该杂志却变成了被以豪尔赫·路易斯·博尔赫斯（Jorge Luis Borges）为代表的先锋作家强烈抵制的刊物")],
         section=AR),

    card("C9067", "jorge-luis-borges", "person", "豪尔赫·路易斯·博尔赫斯", "Jorge Luis Borges", "L269",
         "佛罗里达作家团体成员，尝试前卫技法写作，与杂志《马丁·费罗》密切相关，抵制《我们》。",
         "Jorge Luis Borges was a leading Argentine avant-garde writer.",
         [("contribution_scope", "L269", "博尔赫斯是尝试用前卫技法写作的佛罗里达作家团体的一分子"),
          ("associated_institutions", "L269", "他们与1923年至1927年间出版的杂志《马丁·费罗》（Martin Fierro）密切相关")],
         section=AR),

    card("C9068", "argentine-avant-garde-magazines", "concept", "阿根廷先锋文学杂志群", "Argentine avant-garde literary magazines", "L269",
         "包括《马丁·费罗》《棱镜》《弓》《南方》等实验性杂志，构成佛罗里达作家团地的阵地。",
         "Martin Fierro, Prisma, Proa and Sur were experimental literary magazines.",
         [("thesis", "L269", "其他的实验性杂志还有《棱镜》（Prisma, 1921—1922）、《弓》（Proa, 1924—1926）和《南方》（Sur, 1931—1970）")],
         section=AR),

    card("C9069", "boedo-group", "concept", "博埃小组", "Boedo group", "L269",
         "与佛罗里达作家团体对立，与明晰出版社联系紧密，偏爱致力于社会变革的现实主义写作。",
         "The Boedo group favored realist writing for social change.",
         [("thesis", "L269", "站在佛罗里达作家团体对立面的，是博埃小组（Boedo group）的成员，他们与明晰出版社（Editorial Claridad）联系紧密"),
          ("constitutive_terms", "L269", "与佛罗里达作家对文学实验的兴趣相反，博埃小组偏爱致力于社会变革的现实主义写作")],
         section=AR),

    card("C9070", "antonio-zamora", "person", "安东尼奥·萨莫拉", "Antonio Zamora", "L271",
         "爱好社会主义的西班牙移民，1922 年创办明晰出版社，出版平价丛书《思想家》，后自购莱诺铸排机自行设计书籍。",
         "Antonio Zamora founded Editorial Claridad in 1922.",
         [("contribution_scope", "L271", "明晰出版社是由爱好社会主义的西班牙移民安东尼奥·萨莫拉（Antonio Zamora, 1896—1976）于1922年创办的"),
          ("representative_works", "L271", "该社的首次冒险尝试，是出版一系列的平价小书《思想家》（Los Pensadores），一套阿根廷和外国社会进步作家的著作译丛"),
          ("evolution", "L271", "起初他依靠外界的印刷公司，但最终自己购买了莱诺铸排机（linotype machine），得以自行打印并设计书籍"),
          ("context", "L271", "该系列译丛在1924年停止出版，但是萨莫拉还是出版了包括小说和非小说的许多其他书籍")],
         section=AR),

    card("C9071", "claridad-magazine", "publication", "《明晰》", "Claridad", "L273",
         "萨莫拉 1926 年创办，成为左翼作家喉舌，封面配大幅图片，报头遵循法国《明晰》原型后改脚本形式。",
         "Claridad became the voice of left-wing writers from 1926.",
         [("publication_year", "L273", "1926年，萨莫拉开始出版一本名为《明晰》（Claridad）的杂志"),
          ("contents", "L273", "这本杂志很快成为左翼作家的喉舌。每期的封面都配以大幅图片，有时是一张照片，有时是一幅带有政治挑衅主题的绘画"),
          ("visual_features", "L273", "报头的字母和所有大写字母都遵循《明晰》的法国原型，双周刊《明晰》（Clarté）的设计，是由左翼知识分子亨利·巴布斯（Henri Barbusse）编辑的"),
          ("evolution", "L273", "然而，随着时间的推移，报头被改造成一种脚本形式，这样一来报头就被清除了，而且从头至尾得到了“明晰”")],
         section=AR),

    card("C9072", "attilio-rossi", "person", "阿蒂利奥·罗西", "Attilio Rossi", "L275",
         "意大利画家与平面设计师，共同创办《坎普画报》，1933 年逃墨索里尼迁居布宜诺斯艾利斯，任洛萨达艺术总监引入欧洲现代设计。",
         "Attilio Rossi brought modern European design to Argentine book publishing.",
         [("contribution_scope", "L275", "其创始人之一是意大利画家和平面设计师阿蒂利奥·罗西（Attilio Rossi）"),
          ("contribution_scope", "L275", "1933年，罗西曾帮助建立并共同编辑了第一个致力于现代平面设计的意大利杂志《坎普画报》（Campo Grafico）"),
          ("active_period", "L275", "1933年，罗西为逃离墨索里尼和意大利法西斯，搬到了布宜诺斯艾利斯，并积极融入包括豪尔赫·路易斯·博尔赫斯在内的阿根廷作家圈"),
          ("contribution_scope", "L275", "作为洛萨达出版社的艺术总监，他把现代欧洲设计的知识带到了工作中，首次尝试提高当时正要在布宜诺斯艾利斯发行的大规模生产的书籍质量"),
          ("representative_works", "L275", "西班牙诗人胡安·拉蒙·希门内斯（Juan Ramón Jimenez）创作的流行儿童读物《普拉特罗和我》（Platero y Yo）是洛萨达的独有书籍之一，罗西设计了书的封面并绘制了其中的插图")],
         section=AR),

    card("C9073", "editorial-losada", "institution", "洛萨达出版社", "Editorial Losada", "L275",
         "1938 年成立于二战期间的著名出版社，罗西任艺术总监，致力于提高大规模生产书籍的质量。",
         "Editorial Losada was a leading Argentine publisher founded in 1938.",
         [("official_name", "L275", "洛萨达出版社"),
          ("active_period", "L275", "成立于1938年"),
          ("publishing_roles", "L275", "西班牙诗人胡安·拉蒙·希门内斯（Juan Ramón Jimenez）创作的流行儿童读物《普拉特罗和我》（Platero y Yo）是洛萨达的独有书籍之一")],
         section=AR),

    card("C9074", "luis-seoane", "person", "路易斯·塞亚内", "Luis Seoane", "L277",
         "西班牙艺术家与印刷制作人，1939 年起为艾莫西设计系列书籍，1943 年创诺瓦出版社与《文学邮件》杂志。",
         "Luis Seoane designed important book series in Buenos Aires.",
         [("birth_death", "L277", "路易斯·塞亚内（Luis Seoane, 1910—1979）"),
          ("contribution_scope", "L277", "从1939年开始，塞亚内为艾莫西出版社（Emecé Editores）设计了重要的系列书籍"),
          ("contribution_scope", "L277", "1943年，他创建了诺瓦出版社（Editorial Nova），并为其继续设计了许多知名的系列书籍"),
          ("contribution_scope", "L277", "同年，他与人合伙创立了文学评论《文学邮件》（Correo Literario），该杂志在1943年至1945年发行期间的排版设计引发了很大的关注"),
          ("context", "L277", "在布宜诺斯艾利斯，对书籍设计产生深刻影响的其他移民平面设计师是德国雅各布·赫梅林（Jacobo Hermelin，生卒不详）和西班牙艺术家、印刷制作人路易斯·塞亚内")],
         section=AR),
]
