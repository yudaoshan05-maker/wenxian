# -*- coding: utf-8 -*-
"""ch29 第 12 批：巴西杂志（L532—L556）。"""
import _chapter_util as U
U.CHAPTER = "ch29"
U.CHAPTER_ZH = "拉丁美洲：古巴、墨西哥和巴西"
U.VERSION = "1.4.0"
from _chapter_util import card

BRM = "拉丁美洲·巴西杂志"

ITEMS = [
    card("C8907", "revista-illustrada", "publication", "《画报评论》", "Revista Illustrada", "L532",
         "1879 年由意大利漫画家昂格洛·阿戈斯蒂尼在里约创办的巴西主要杂志之一。",
         "Revista Illustrada was founded in Rio in 1879 by Ângelo Agostini.",
         [("title_original", "L532", "《画报评论》（Revista Illustrada）"),
          ("publication_year", "L532", "1879年"),
          ("editor", "L532", "由意大利漫画家昂格洛·阿戈斯蒂尼（Ângelo Agostini）在里约创办"),
          ("context", "L532", "画报杂志在巴西有着很长的历史")],
         section=BRM),

    card("C8908", "kosmos-magazine", "publication", "《科斯摩斯》", "Kosmos", "L534",
         "1904 年出版、持续到 1909 年的文化杂志，新艺术运动装饰与文字设计对其影响重大。",
         "Kosmos was a Brazilian cultural magazine published 1904-1909.",
         [("title_original", "L534", "《科斯摩斯》（Kosmos）"),
          ("active_period", "L534", "1904年出版并且持续到1909年"),
          ("visual_features", "L534", "新艺术运动装饰，特别是文字设计给新文化杂志以重大的影响"),
          ("context", "L534", "法国平面设计风格的影响以另一种不同的形式持续产生着影响")],
         section=BRM),

    card("C8909", "o-malho", "publication", "《槌子》", "O Malho", "L536",
         "1902 年成立的巴西画报，描绘现代城市生活，倚重新一代讽刺漫画家绘制封面、插图与卡通。",
         "O Malho was a Brazilian illustrated magazine founded in 1902.",
         [("title_original", "L536", "《槌子》（O Malho）"),
          ("publication_year", "L536", "成立于1902年"),
          ("contents", "L536", "这些杂志致力于描绘现代城市生活"),
          ("contents", "L536", "它们不依靠纯艺术家，而是倚重于新一代的讽刺漫画家，他们能绘制封面、插图和卡通")],
         section=BRM),

    card("C8910", "o-tico-tico", "publication", "O Tico-Tico", "O Tico-Tico", "L536",
         "1907 年出现的巴西儿童杂志，由 S.A. 公司出版，是 20 世纪初首批画报之一。",
         "O Tico-Tico was a Brazilian children's magazine launched in 1907.",
         [("title_original", "L536", "儿童杂志O Tico-Tico"),
          ("publication_year", "L536", "三年后出现的"),
          ("publisher", "L538", "一些主要的画报杂志都是由该公司出版的，如《至所有》（Para Todos）、《巴西插图》（Ilustração Brasileira）和 O Tico-Tico")],
         section=BRM),

    card("C8911", "a-careta-fon-fon", "publication", "Fon-Fon！与《鬼脸》", "Fon-Fon! and A Careta", "L536",
         "1908 年首发的巴西画报，与《槌子》《O Tico-Tico》同为描绘现代城市生活的新世纪画报。",
         "Fon-Fon! and A Careta were illustrated magazines launched in 1908.",
         [("title_original", "L536", "于1908年首发的Fon-Fon！和《鬼脸》（A Careta）"),
          ("context", "L536", "在新世纪第一批出现的画报中"),
          ("contents", "L536", "它们不依靠纯艺术家，而是倚重于新一代的讽刺漫画家")],
         section=BRM),

    card("C8912", "j-carlos", "person", "J. 卡洛斯", "J. Carlos", "L536",
         "巴西讽刺漫画家翘楚，1908—1921 年任《鬼脸》首席插画师，后任《槌子》艺术总监及插画师。",
         "J. Carlos was a leading Brazilian satirical cartoonist.",
         [("birth_death", "L536", "J.卡洛斯（J.Carlos,1884—1950）"),
          ("occupation", "L536", "其全名为何塞·卡洛斯·德·布里托·厄"),
          ("associated_institutions", "L538", "J. 卡洛斯是《槌子》、Fon-Fon! 和《鬼脸》的定期撰稿人"),
          ("active_period", "L538", "在 1908 年到 1921 年间，他还是《鬼脸》的首席插画师"),
          ("contribution_scope", "L538", "随后他离开《鬼脸》担任了《槌子》的艺术总监及插画师")],
         section=BRM),

    card("C8913", "a-garoa", "publication", "《毛毛雨》", "A Garoa", "L540",
         "安东尼奥·佩姆·维埃拉 1921 年创办的巴西杂志，艺术编辑为朱韦纳尔·普拉多。",
         "A Garoa was founded by Antônio Paim Vieira in 1921.",
         [("title_original", "L540", "《毛毛雨》（A Garoa）"),
          ("publication_year", "L540", "于1921年创办"),
          ("editor", "L540", "《毛毛雨》的艺术编辑是朱韦纳尔·普拉多")],
         section=BRM),

    card("C8914", "a-maca", "publication", "《苹果》", "A Maçã", "L545",
         "1922 年首发、持续 7 年的里约热门讽刺周刊，由温贝托·德·坎波斯发行，设计融合法国时尚元素与原创内容。",
         "A Maçã was a popular Rio satirical weekly launched in 1922.",
         [("title_original", "L545", "《苹果》（A Maçã）"),
          ("publication_year", "L545", "首次出现于1922年"),
          ("context", "L545", "并迅速成为里约热内卢最受欢迎的周刊，虽然它只持续了短短的7年"),
          ("editor", "L545", "由以批评文章和讽刺故事闻名的著名作家温贝托·德·坎波斯（Humberto de Campos, 1886—1934）发行"),
          ("visual_features", "L545", "其设计既采用了法国时尚出版物的许多元素，也包含不少原创内容")],
         section=BRM),

    card("C8915", "a-maca-covers", "work", "《苹果》封面", "A Maçã covers", "L547",
         "封面常有波波头现代女性形象，绘画风格多样、报头数度变化。",
         "A Maçã covers often featured modern flapper women.",
         [("title_original", "L547", "《苹果》的封面"),
          ("visual_features", "L547", "更常出现一些有伤风化的场景，或至少会出现一个留着波波头，有魅力的年轻现代女性"),
          ("visual_features", "L547", "封面的绘画风格极其多样，报头也改变过若干次")],
         section=BRM),

    card("C8916", "o-cruzeiro", "publication", "《十字架》", "O Cruzeiro", "L549",
         "1928 年创刊的巴西杂志，广泛运用摄影技术，内容涵盖现代生活各方面，从室内设计到陶瓷艺术。",
         "O Cruzeiro was founded in 1928 and made extensive use of photography.",
         [("title_original", "L549", "《十字架》（O Cruzeiro）"),
          ("publication_year", "L549", "创刊于1928年"),
          ("contents", "L549", "荟萃了各类文章，主要涉及现代生活的各个方面，从当代室内设计到陶瓷艺术无所不包"),
          ("visual_features", "L549", "一些流行的杂志广泛地运用了摄影技术"),
          ("visual_features", "L549", "摄影文章的排版，往往以不同样式的风格字体作为标题")],
         section=BRM),

    card("C8917", "s-paulo-magazine", "publication", "《圣保罗》", "S. Paulo", "L556",
         "瓦加斯政府每月出版的大开本宣传杂志，刊载摄影文章与照片蒙太奇，推崇先进现代主义美学。",
         "S. Paulo was a government propaganda magazine using photomontage.",
         [("publisher", "L556", "当权者也有自己的宣传杂志，就像在建筑领域那样，他们推崇最为先进的现代主义美学"),
          ("visual_features", "L556", "对每月出版的大开本宣传杂志《圣保罗》（S. Paulo）而言，这便意味着要刊载一些摄影文章和照片蒙太奇"),
          ("context", "L556", "许多画报杂志，如出现在第一次世界大战前后的《槌子》和《鬼脸》，尽管受到瓦加斯政府的严格审查，但它们在20世纪30年代还在继续发行")],
         section=BRM),
]
