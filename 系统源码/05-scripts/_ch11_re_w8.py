# -*- coding: utf-8 -*-
"""第 11 章 第 8 批：意大利（杂志设计，L235—L245）。"""
import _chapter_util as U
U.CHAPTER = "ch11"
U.CHAPTER_ZH = "博览会时代：英国之外的欧洲"
U.VERSION = "1.3.18"
from _chapter_util import card

SEC = "杂志设计"

ITEMS = [
    card("C1446", "italian-illustrated-weeklies", "concept", "意大利画报周刊的兴起", "The rise of Italian illustrated weeklies", "L237",
         "本章记画报周刊随中产阶级一同出现，在「图画新闻」之后迅速流行于欧美；虽然后来摄影异军突起，意大利杂志仍获巨大读者群，成为作家与艺术家接触广大读者的途径。",
         "Illustrated weeklies appeared alongside the middle class and, following the 'illustrated news', quickly spread in Europe and America; though photography later intruded, Italian magazines kept large readerships and became writers' and artists' route to a broad public.",
         [("thesis", "L237", "与中产阶级在意大利相伴随而一起出现的是几份发展迅速的主要画报周刊"),
          ("context", "L237", "它们在“图画新闻”之后很快便在欧洲和美国变得非常流行"),
          ("critique", "L237", "尽管几年后摄影在这些出版物中异军突起，意大利杂志仍然获得了巨大的读者群"),
          ("influence", "L237", "成为一种作家和艺术家接触广大读者的方式")],
         section=SEC, sub="theory",
         limits="本章未给各刊发行量、定价与读者构成；「图画新闻」为通称，未具指某刊。"),

    card("C1447", "l-illustrazione-italiana", "publication", "《意大利图画》", "L'Illustrazione Italiana", "L239/L241",
         "本章记该刊为这批杂志中的第一份，1873 年由特乌斯在米兰创办，最初名《新世界图画》，发行两年后改名；以中产阶级为读者，培养优秀作家与艺术家为撰稿人。",
         "The first of these magazines, founded by Treves in Milan in 1873; first called Nuova Illustrazione Universale and renamed two years later, it addressed the bourgeoisie and cultivated good writers and artists as contributors.",
         [("title_original", "L239", "《意大利图画》（L'Illustrazione Italiana）"),
          ("publisher", "L239", "由艾米利·特乌斯（Emilio Treves, 1834—1916年）"),
          ("publication_year", "L239", "1873年在米兰创办"),
          ("contents", "L239", "这些杂志中的第一份是"),
          ("bibliographic_boundary", "L241", "但特乌斯在发行两年后改了名字")],
         section=SEC, sub="periodical",
         limits="原名在 L239 末与 L241 首断行（「（Nuova」/「Illustrazione Universale）」），按不拼接规则只取 L239 段，卡内不补全；本章未给刊期与发行量。"),

    card("C1448", "emilio-treves", "person", "艾米利·特乌斯", "Emilio Treves", "L239/L241",
         "本章记其为出版商、编辑与记者，1873 年在米兰创办《意大利图画》并任首席编辑，1863 年已成立一家出版公司；作为严肃出版人，他把意大利中产阶级视为读者，故培养优秀作家与艺术家供稿。",
         "A publisher, editor and journalist who founded L'Illustrazione Italiana in Milan in 1873 and edited it, having set up a publishing house in 1863; a serious publisher, he addressed the Italian bourgeoisie and cultivated good writers and artists.",
         [("birth_death", "L239", "艾米利·特乌斯（Emilio Treves, 1834—1916年）"),
          ("occupation", "L241", "特乌斯是一个出版商、编辑以及记者"),
          ("contribution_scope", "L241", "1863年成立了一家出版公司，成为《意大利图画》的首席编辑"),
          ("representative_works", "L241", "他将意大利资产阶级（borghesia）或者说中产阶级视为他杂志的读者")],
         section=SEC, sub="scholar",
         limits="出版公司名本章未给；「严肃的出版人」为本章评语，未入字段。"),

    card("C1449", "luigi-bompard", "person", "伦基·伯庞德", "Luigi Bompard", "L241",
         "本章记其为绘画与海报艺术家，受英国《工作室》与德国《青年》等 19 世纪晚期杂志影响，发展出讽刺风格的绘画。",
         "A painter and poster artist who, influenced by late-19th-century magazines such as Britain's Studio and Germany's Jugend, developed a satirical drawing style.",
         [("birth_death", "L241", "伦基·伯庞德（Luigi Bompard, 1879—1953年）"),
          ("occupation", "L241", "一位绘画和海报艺术家"),
          ("contribution_scope", "L241", "他受19世纪晚期杂志如英国的《工作室》杂志和德国的《青年》杂志影响，发展出一种讽刺风格的绘画")],
         section=SEC, sub="artist",
         limits="《工作室》与《青年》只作影响来源列名，未单独立卡；本章未给其作品清单。"),

    card("C1450", "italian-magazine-illustrators", "concept", "意大利画报的插图供给者", "The illustrators of the Italian illustrated press", "L241/L243",
         "本章记这类杂志的图画供稿人多为插图上有天分的画家，如印象派画家科佩特，以及更以雕塑家知名的希梅内斯。",
         "Contributors were largely painters gifted at illustration, such as the Impressionist Scoppetta and Ximenes, better known as a sculptor than an illustrator.",
         [("thesis", "L243", "它的许多图画供稿人是在插图方面很有天分的画家"),
          ("context", "L241", "印象派画家彼得罗·科佩特（Pietro Scoppetta, 1863—1920年）"),
          ("critique", "L241", "埃托雷·希梅内斯（Ettore Ximenes, 1855—1926年），作为一位雕塑家而不是插画家更加广为人知")],
         section=SEC, sub="theory", aliases=["Pietro Scoppetta", "Ettore Ximenes"],
         limits="科佩特与希梅内斯各只有姓名与身份一句，不足独立立卡门槛，合为一卡；本章未给二人作品。"),

    card("C1451", "la-tribuna-illustrata", "publication", "《论坛画报》", "La Tribuna Illustrata", "L243",
         "本章记该刊 1890 年作为《论坛》报副刊在罗马出版，为周刊；以封面醒目的彩色平版印刷和刊内大量插图为特色。",
         "A weekly published in Rome from 1890 as a supplement to La Tribuna, notable for striking colour lithography on the cover and numerous illustrations inside.",
         [("title_original", "L243", "《论坛画报》（La Tribuna Illustrata）"),
          ("publication_year", "L243", "于1890年作为《论坛》报的副刊在罗马出版的周刊"),
          ("contents", "L243", "以其封面上引人注目的彩色平版印刷和杂志里面无数的插图为特色")],
         section=SEC, sub="periodical",
         limits="《论坛》报只作为母报出现，未单独立卡；本章未给刊期与发行量。"),

    card("C1452", "alerdo-terzi", "person", "阿雷多·特兹", "Alerdo Terzi", "L243",
         "本章记为《论坛画报》供稿画家之一，最初是米兰海报公司「办公室图画记录」的海报设计师。",
         "One of La Tribuna Illustrata's illustrators, initially a poster designer for the Milan poster firm Officine Grafiche Ricordi.",
         [("birth_death", "L243", "阿雷多·特兹（Alerdo Terzi, 1870—1943年）"),
          ("occupation", "L243", "他最初是著名的米兰海报公司“办公室图画记录”（Officine Graphiche Ricordi）的海报设计师"),
          ("representative_works", "L243", "在插图方面很有天分的画家")],
         section=SEC, sub="artist",
         limits="「办公室图画记录」只随此句出现，未单独立卡；本章未给其作品名。"),

    card("C1453", "basilio-cascella", "person", "毕沙罗·卡斯切拉", "Basilio Cascella", "L243",
         "本章记其为 19 世纪现实主义画家，并自办两家插图出版公司「阿布鲁奇图画」与「南意大利图画」。",
         "A 19th-century realist painter who also founded two illustrated publishing houses, L'Illustrazione Abruzzese and L'Illustrazione Meridionale.",
         [("birth_death", "L243", "毕沙罗·卡斯切拉（Basilio Cascella, 1860—1950年）"),
          ("occupation", "L243", "一位19世纪现实主义画家"),
          ("contribution_scope", "L243", "也成立了自己的插图出版公司“阿布鲁奇图画”（L'Ilustrazione Arbuzzese）和“南意大利图画”（L'Ilustrazione Meridionale）")],
         section=SEC, sub="artist",
         limits="两家公司名原文均作 L'Ilustrazione（单 l），照录；本章未给公司规模与刊物名。"),

    card("C1454", "la-domenica-del-corriere", "publication", "《星期天邮报》", "La Domenica del Corriere", "L245",
         "本章记其为 19 世纪后期第三份主要画报，是米兰《夜晚邮报》的周日副刊，1899 年创刊、发行 90 年；以戏剧性的封面插图著称，40 余年间主要由贝尔特拉姆绘制。",
         "The third major illustrated magazine, a Sunday supplement of Milan's Corriere della Sera founded in 1899 and published for ninety years; its dramatic cover illustrations were mostly by Beltrame over more than forty years.",
         [("title_original", "L245", "《星期天邮报》（La Domenica del Corriere）"),
          ("publication_year", "L245", "创刊于1899年，发行了90年"),
          ("contents", "L245", "该副刊以其戏剧性的封面插图而尤其为人注意"),
          ("bibliographic_boundary", "L245", "米兰的《夜晚邮报》（Corriere della Sera）的周日副刊")],
         section=SEC, sub="periodical",
         limits="《夜晚邮报》只作母报出现，未单独立卡；彩图 37 未取。"),

    card("C1455", "achille-beltrame", "person", "阿奇·贝尔特拉姆", "Achille Beltrame", "L245",
         "本章记其为画家，40 余年间主要为《星期天邮报》绘戏剧性封面插图；与特兹一样，也曾在该米兰海报公司任海报艺术家。",
         "A painter who supplied the dramatic covers of La Domenica del Corriere for over forty years and, like Terzi, had worked as a poster artist at the Milan firm.",
         [("birth_death", "L245", "阿奇·贝尔特拉姆（Achille Beltrame, 1871—1945年）"),
          ("occupation", "L245", "画家"),
          ("contribution_scope", "L245", "他同阿雷多·特兹一样，也曾在“办公室图画记录”公司做一名海报艺术家")],
         section=SEC, sub="artist",
         limits="「40 多年」与「90 年」均为本章约数；本章未给其教育与其他作品。"),
]
