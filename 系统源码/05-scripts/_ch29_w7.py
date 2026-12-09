# -*- coding: utf-8 -*-
"""ch29 第 7 批：墨西哥左派政治图形（L383—L398）。"""
import _chapter_util as U
U.CHAPTER = "ch29"
U.CHAPTER_ZH = "拉丁美洲：古巴、墨西哥和巴西"
U.VERSION = "1.4.0"
from _chapter_util import card

MXL = "拉丁美洲·墨西哥左派图形"

ITEMS = [
    card("C8848", "mexican-leftist-organizations", "event", "墨西哥左派组织涌现", "Mexican leftist organizations", "L383",
         "墨俄革命后左派组织雨后春笋般出现：共产党 1919 年、工人总工会 1921 年、SOTPE 1923 年成立。",
         "Leftist organizations proliferated in Mexico after the Russian and Mexican revolutions.",
         [("date", "L383", "紧随墨西哥和俄罗斯革命，各种左派组织在墨西哥如雨后春笋般出现"),
          ("participants", "L383", "墨西哥共产党（The Communist Party of Mexico）于1919年成立"),
          ("participants", "L383", "工人总工会（Confederación General de Trabajadores）于1921年成立"),
          ("participants", "L383", "技工、画家及雕塑家联盟（Sindicato de Obreros Técnicos, Pintores y Sculptores，缩写为SOTPE）于1923年成立")],
         section=MXL),

    card("C8849", "sotpe", "institution", "技工、画家及雕塑家联盟", "SOTPE", "L383",
         "1923 年成立的墨西哥第一个由艺术家组织的社团；领袖包括泽维尔·格雷罗。",
         "SOTPE was the first artists' organization in Mexico, founded in 1923.",
         [("official_name", "L383", "技工、画家及雕塑家联盟（Sindicato de Obreros Técnicos, Pintores y Sculptores，缩写为SOTPE）"),
          ("active_period", "L383", "于1923年成立"),
          ("publishing_roles", "L383", "在SOTPE，第一个由艺术家组织的社团的领袖中，包括泽维尔·格雷罗")],
         section=MXL),

    card("C8850", "el-machete-newspaper", "publication", "《开山刀》报", "El Machete", "L386",
         "左派喉舌报纸，报头加入锤子与镰刀符号；1929 年停刊，由泽维尔·格雷罗设计报头。",
         "El Machete was a leftist newspaper whose masthead bore hammer and sickle.",
         [("editor", "L386", "泽维尔·格雷罗设计的带报头的《开山刀》，头版，1935年"),
          ("visual_features", "L388", "锤子与镰刀的符号也被加进了报头"),
          ("bibliographic_boundary", "L388", "1929年，该报停刊"),
          ("context", "L388", "翌年，普卢塔库·卡莱斯（Plutarco Calles）总统明令取缔了墨西哥共产党")],
         section=MXL),

    card("C8851", "frente-a-frente", "publication", "《前线对前线》", "Frente a Frente", "L392",
         "LEAR 1934 年起出版的杂志，以阶级斗争理念为出发点；头三期只用木刻版画插图，共发行十二期。",
         "Frente a Frente was LEAR's magazine from 1934, using woodcut illustrations.",
         [("title_original", "L392", "《前线对前线》（Frente a Frente）"),
          ("publication_year", "L392", "从1934年开始"),
          ("contents", "L392", "这本杂志以阶级斗争的理念为出发点"),
          ("contents", "L392", "这本杂志的头三期一般被视为其发展初期，编辑只用木刻版画作为插图"),
          ("bibliographic_boundary", "L394", "该刊总共发行了十二期")],
         section=MXL),

    card("C8852", "calavera-cover-mendez", "work", "骷髅封面", "Calavera cover", "L392",
         "门迪兹为《前线对前线》第一期设计的封面，用 19 世纪「骷髅」版画风格，描绘艺术宫集会的一群骷髅人。",
         "Méndez's calavera cover drew on 19th-century Mexican print tradition.",
         [("title_original", "L392", "“骷髅”（calavera）的19世纪版画风格"),
          ("creator", "L392", "第一期的封面由莱奥波多·门迪兹（Leopoldo Mendez, 1902—1969）设计"),
          ("visual_features", "L392", "这一风格十分突出人物的骨骼"),
          ("visual_features", "L392", "门迪兹的封面描绘了一群在墨西哥城艺术宫举行集会的骷髅人")],
         section=MXL),

    card("C8853", "frente-a-frente-photo-turn", "concept", "《前线对前线》的摄影转向", "Frente a Frente's turn to photography", "L394",
         "头三期后编辑变化，采用欧洲摄影照片与照片蒙太奇封面展现世界大事，并结合哈特菲尔德与俄国构成主义。",
         "Later issues of Frente a Frente adopted photomontage and European photographs.",
         [("thesis", "L394", "在《前线对前线》头三期之后，编辑发生了变化，一系列新的不同于之前的版式得到运用"),
          ("constitutive_terms", "L394", "摄影照片许多都来自欧洲"),
          ("constitutive_terms", "L394", "以摄影和照片蒙太奇为特色的封面，也被更多地用于展现世界大事，而非国内冲突"),
          ("constitutive_terms", "L394", "当时，约翰·哈特菲尔德和俄国构成主义的作品在墨西哥家喻户晓，因而，有一期《前线对前线》便将两者整合在了一起")],
         section=MXL),

    card("C8854", "taller-de-grafica-popular", "institution", "大众图形工作室", "Taller de Gráfica Popular (TGP)", "L396",
         "由门迪兹、阿雷纳尔、希金斯在 LEAR 解散后成立，艺术家既设计平面图形也自制版画宣传政治事件、促进社会事业。",
         "TGP was founded by Méndez, Arenal and O'Higgins to make politically committed prints.",
         [("official_name", "L396", "大众图形工作室（Taller de Gráfica Popular，缩写为TGP）"),
          ("participants", "L396", "创办工作室的想法来自莱奥波多·门迪兹，他与路易斯·阿雷纳尔（Luis Arenal，1908/1909—1985）和保罗·O.希金斯（Pablo O'Higgins, 1904—1983）一起"),
          ("publishing_roles", "L396", "在这里艺术家们不仅能够设计平面图形，还能制作自己的版画来宣传政治事件，促进社会事业"),
          ("publishing_roles", "L396", "为了服务墨西哥人民，而共同合作")],
         section=MXL),

    card("C8855", "tgp-trays-and-volantes", "concept", "TGP 的茶盘与传单", "TGP trays and volantes", "L398",
         "茶盘是推广 TGP 与推动征订的主要手段，格雷罗制作的早期茶盘含亚麻油毡标志；查韦斯·莫拉多的传单用图像反抗压迫。",
         "TGP used trays and linoleum-cut volantes to promote its work and political causes.",
         [("thesis", "L398", "在最初的一些项目中，除了版画之外，茶盘是用来推广TGP并推动征订工作的主要手段"),
          ("constitutive_terms", "L398", "其中由泽维尔·格雷罗为了提高每月发行的简报的订阅量而制作的一张早期茶盘中还包括了一个亚麻油毡雕版印制的该工作室标志"),
          ("constitutive_terms", "L398", "另一张由乔斯·查韦斯·莫拉多完成的volante则促进平面图形宣传成为一种联合社区反抗压迫的有效手段"),
          ("constitutive_terms", "L398", "TGP继承了LEAR强烈的反法西斯理念")],
         section=MXL),
]
