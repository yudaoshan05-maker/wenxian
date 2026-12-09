# -*- coding: utf-8 -*-
"""ch29 第 5 批：墨西哥书籍出版与 Estridentistas（L314—L336）。"""
import _chapter_util as U
U.CHAPTER = "ch29"
U.CHAPTER_ZH = "拉丁美洲：古巴、墨西哥和巴西"
U.VERSION = "1.4.0"
from _chapter_util import card

MXB = "拉丁美洲·墨西哥书籍出版"

ITEMS = [
    card("C8822", "mexican-book-publishing-porfiriato", "concept", "波费里奥时代墨西哥书籍出版", "Book publishing in the Porfiriato", "L314",
         "波费里奥时代墨西哥出版书籍较少，严肃书籍出版直到迪亚斯政权结束才开始，珀如阿与博塔斯是第一批出版者。",
         "Few books were published in Mexico during the Porfiriato; serious publishing began after Díaz.",
         [("thesis", "L314", "在波费里奥时代，在墨西哥出版的书籍相对较少，严肃书籍的出版直到迪亚斯政权结束时才开始"),
          ("participants", "L314", "由赫拉曼诺思·珀如阿（Hermanos Porrùa）和安德鲁·博塔斯（Andrés Botas）出版的书是第一批出现的"),
          ("constitutive_terms", "L314", "珀如阿专注于工具书而非文学出版，虽然该公司曾以平装书版本重印了一系列经典著作")],
         section=MXB),

    card("C8823", "editorial-botas", "institution", "博塔斯编辑", "Editorial Botas", "L314",
         "墨西哥第一批严肃出版者之一，主要出版墨西哥作家著作，也出版法国与葡萄牙作家作品。",
         "Editorial Botas was among Mexico's first serious publishers.",
         [("official_name", "L314", "博塔斯编辑（Editorial Botas）"),
          ("publishing_roles", "L316", "主要出版墨西哥作家的著作"),
          ("publishing_roles", "L316", "其作者不仅有小说家和散文家阿方索·雷耶斯（Alfonso Reyes）和乔斯·瓦斯康塞洛斯（José Vasconcelos），还有曾创作了几部关于墨西哥革命的小说的马丁·路易斯·古斯曼（Martín Luis Guzmán）"),
          ("publishing_roles", "L316", "该公司的外籍作家还包括安尔·弗朗斯（Anatole France）、保罗·维莱因（Paul Verlaine）")],
         section=MXB),

    card("C8824", "editorial-cultura", "institution", "编辑文化出版社", "Editorial Cultura", "L318",
         "1916 年由胡里奥·托里、洛拉兄弟与曼努埃尔·图森等文化领军人物合办，在革命精神下传播经典文学与墨西哥文化书籍。",
         "Editorial Cultura was founded in 1916 by leading Mexican cultural figures.",
         [("official_name", "L318", "编辑文化（Editorial Cultura）"),
          ("active_period", "L318", "1916年"),
          ("participants", "L318", "胡里奥·托里（Julio Torri）、拉斐尔·洛拉和查韦斯（Rafael Loera y Chávez）、阿古斯丁·洛拉和查韦斯（Agustín Loera y Chávez），以及历史学家曼努埃尔·图森（Manuel Toussaint）"),
          ("publishing_roles", "L318", "在革命精神的主导下，他们不仅对在国内传播经典文学著作，而且对关于墨西哥文化的书籍有着浓厚的兴趣")],
         section=MXB),

    card("C8825", "estridentistas", "concept", "Estridentistas 先锋组织", "Estridentistas", "L320",
         "曼努埃尔·梅普尔斯·阿瑟斯 1922—1927 年领导的墨西哥先锋组织，赞美现代机器、批判过去文化，提出新前卫美学。",
         "The Estridentistas were a Mexican avant-garde group led by Maples Arce.",
         [("thesis", "L320", "最具实验性质的书籍是由 Estridentistas 出版的，这是一个由诗人曼努埃尔·梅普尔斯·阿瑟斯（Manuel Maples Arces, 1898—1981）于 1922 年至 1927 年间领导的先锋组织"),
          ("constitutive_terms", "L320", "阿瑟斯极力赞美了现代机器，同时，他还批判了墨西哥过去的文化，并提出了一种新的前卫美学"),
          ("context", "L320", "1921 年年末，梅普尔斯·阿瑟斯在《环球画报》上发表了首个 Estridentistas 宣言，类似于 1909 年的马里内蒂（Marinetti）的“未来主义宣言”")],
         section=MXB),

    card("C8826", "ediciones-estridentistas", "institution", "Estridentistas 出版社", "Ediciones Estridentistas", "L322",
         "1921—1928 年运营的先锋出版社，发行《照明者》《地平线》两本杂志，也出版吸收先锋派潮流的诗集、小说与散文集。",
         "Ediciones Estridentistas published avant-garde magazines and books from 1921 to 1928.",
         [("official_name", "L322", "Ediciones Estridentistas"),
          ("active_period", "L322", "1921 年至 1928 年"),
          ("publishing_roles", "L322", "该社发行了两本杂志：《照明者：国际先锋评论》(Irradiador: Revista Internacional de Vanguardia) 和《地平线》"),
          ("publishing_roles", "L336", "还出版了不少诗集、小说和散文集，其中一些封面吸收了先锋派的潮流")],
         section=MXB),

    card("C8827", "irradiador", "publication", "《照明者：国际先锋评论》", "Irradiador", "L322",
         "1923 年出版只存活三期的先锋杂志，块状封面标题字母与大数字显示对俄罗斯构成主义及罗琴科设计的兴趣。",
         "Irradiador was a 1923 avant-garde magazine that ran only three issues.",
         [("title_original", "L322", "《照明者：国际先锋评论》(Irradiador: Revista Internacional de Vanguardia)"),
          ("publication_year", "L322", "出版于 1923 年的《照明者》只存活了三期"),
          ("visual_features", "L326", "《照明者》的块状封面标题字母和大数字显示了该组织对俄罗斯构成主义的兴趣"),
          ("influence", "L326", "并体现了亚历山大·罗琴科（Alexander Rodchenko）一年前为苏联文学杂志Lef的类似设计")],
         section=MXB),

    card("C8828", "el-horizonte-estridentista", "publication", "《地平线》", "El Horizonte", "L322",
         "1926 年开始出版、持续十期的先锋杂志，封面由门迪兹与阿尔瓦·德·拉·加农设计，对本土元素更具敏感性。",
         "El Horizonte ran ten issues from 1926, with covers by Méndez and Alva de la Canal.",
         [("publication_year", "L322", "于 1926 年开始出版的《地平线》，则持续了十期"),
          ("editor", "L326", "而《地平线》的封面则是由其编辑操刀"),
          ("editor", "L326", "他们是两位与Estridentistas有关联的艺术家，莱奥波多·门迪兹（Leopoldo Méndez, 1902—1969）和拉蒙·阿尔瓦·德·拉·加农（Ramón Alva de la Canal, 1892—1985）")],
         section=MXB),

    card("C8829", "crisol-revista-de-critica", "publication", "《熔炉：批评评论》", "Crisol: Revista de Crítica", "L322",
         "梅普尔斯·阿瑟斯参与的另一份文学出版物，1932 年封面见载，得到韦拉克鲁斯州州长支持并面向更广大受众。",
         "Crisol was a literary publication associated with Maples Arce, supported by Veracruz's governor.",
         [("title_original", "L322", "《熔炉：批评评论》（Crisol: Revista de Criti"),
          ("context", "L334", "的其他出版物一起，得到韦拉克鲁斯州州长（Governor of the State of Veracruz）的支持，并面向更为广大的受众"),
          ("source_basis", "L332", "图 29.08：《熔炉：批评评论》，封面，1932 年")],
         section=MXB),

    card("C8830", "estridentista-movement-cover", "work", "《Estridentista 运动》封面", "El Movimiento Estridentista cover", "L336",
         "1926 年阿尔瓦·德·拉·加农为利斯特·阿苏比德散文集设计的封面，动态标题字母整合进未来主义图形的二维与三维形态。",
         "Alva de la Canal's 1926 cover integrated dynamic letters into futurist forms.",
         [("title_original", "L336", "《Estridentista运动》（El Movimiento Estridentista）"),
          ("creator", "L336", "拉蒙·阿尔瓦·德·拉·加农1926年为日尔曼·利斯特·阿苏比德（German List Arzubide）的散文集"),
          ("visual_features", "L336", "富于动态的标题字母被整合到一个未来主义样式图形的二维及三维形态之中")],
         section=MXB),
]
