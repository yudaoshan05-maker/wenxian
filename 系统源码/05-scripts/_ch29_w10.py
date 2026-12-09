# -*- coding: utf-8 -*-
"""ch29 第 10 批：巴西现代艺术周与先锋出版（L483—L502）。"""
import _chapter_util as U
U.CHAPTER = "ch29"
U.CHAPTER_ZH = "拉丁美洲：古巴、墨西哥和巴西"
U.VERSION = "1.4.0"
from _chapter_util import card

BRGD = "拉丁美洲·巴西平面设计"

ITEMS = [
    card("C8886", "semana-de-arte-moderna", "event", "现代艺术周", "Semana de Arte Moderna", "L483",
         "1922 年在圣保罗举行，与巴西独立百周年国际展相呼应，组织者意在将巴西现代主义与欧洲现代主义区分开。",
         "The Semana de Arte Moderna was held in São Paulo in 1922.",
         [("date", "L483", "1922年"),
          ("location", "L483", "在圣保罗举行"),
          ("cause", "L483", "这次活动是为了与纪念巴西脱离葡萄牙获得独立而举办的巴西独立百周年国际展览会（International Exhibition of the Centennial of Brazilian Independence）相呼应"),
          ("result", "L483", "组织者是想将巴西的现代主义与发源于欧洲的现代主义区分开来")],
         section=BRGD),

    card("C8887", "emiliano-di-cavalcanti", "person", "埃米利亚诺·迪·卡瓦尔坎蒂", "Emiliano Di Cavalcanti", "L485",
         "现代艺术周组织者之一，设计目录封面；受比亚兹莱影响，以强烈黑白对比的严肃插画风格著称。",
         "Emiliano Di Cavalcanti designed the Semana's catalog cover.",
         [("contribution_scope", "L485", "在现代艺术周组织者之一埃米利亚诺·迪·卡瓦尔坎蒂（Emiliano Di Cavalcanti）所设计的封面目录中得到了明显的体现"),
          ("visual_features", "L485", "其上是一幅随意渲染的钢笔画，描绘一位躺在座屏上周围被树叶和其他装饰造型环绕的裸女"),
          ("contribution_scope", "L485", "受到奥博利·比亚兹莱及其他欧洲艺术家惯用的强烈的黑白对比的绘画方式影响，他使用了一种更为严肃的插画风格")],
         section=BRGD),

    card("C8888", "oswald-de-andrade", "person", "奥斯瓦尔德·德·安德拉德", "Oswald de Andrade", "L487",
         "巴西现代主义诗人与辩论家，1924 年《巴西木》宣言与 1928 年《食人族宣言》作者。",
         "Oswald de Andrade authored the Pau-Brasil and Anthropophagic manifestos.",
         [("birth_death", "L487", "奥斯瓦尔德·德·安德拉德（Oswald de Andrade, 1890—1954）"),
          ("occupation", "L487", "诗人和辩论家"),
          ("representative_works", "L487", "1924年的宣言《巴西木》（Pau-Brasil）和1928年《食人族宣言》（Manifesto Antropófago）的作者")],
         section=BRGD),

    card("C8889", "mario-de-andrade", "person", "马里奥·德·安德拉德", "Mário de Andrade", "L487",
         "诗人、小说家、艺术史学家兼批评家，现代艺术周主要参与者，也是《号角》评论期刊创办者之一。",
         "Mário de Andrade was a leading figure of Brazilian modernism and founder of Klaxon.",
         [("birth_death", "L487", "马里奥·德·安德拉德（Mário de Andrade, 1893—"),
          ("occupation", "L487", "诗人、小说家、艺术历史学家兼批评家"),
          ("associated_institutions", "L489", "紧随艺术周，包括马里奥·德·安德拉德在内的一些展览组织者创办了一本文化评论期刊")],
         section=BRGD),

    card("C8890", "klaxon", "publication", "《号角》", "Klaxon", "L489",
         "现代艺术周后创办的文化评论期刊，仅持续 9 期，完全引入苏联先锋派视觉语言，广告也具创造性。",
         "Klaxon was a Brazilian cultural review that ran only nine issues.",
         [("title_original", "L489", "《号角》（Klaxon）"),
          ("active_period", "L489", "这本评论期刊，持续了仅9期"),
          ("visual_features", "L489", "完全引入了苏联先锋派的视觉语言"),
          ("contents", "L491", "该评论期刊的广告也十分有创意，甚至包括了对某家工厂的广告戏仿")],
         section=BRGD),

    card("C8891", "terra-roxa-e-outras-terras", "publication", "《紫色世界和其他世界》", "Terra Roxa e Outras Terras", "L496",
         "1925 年创刊的先锋派评论，与《号角》同为 20 年代最具代表性的先锋排版刊物，由保利斯塔排版公司印制。",
         "Terra Roxa e Outras Terras was a 1925 avant-garde typographic review.",
         [("title_original", "L496", "《紫色世界和其他世界》（Terra Roxa e Outras Terras）"),
          ("publication_year", "L496", "创刊于1925年的先锋派评论"),
          ("medium", "L496", "它们均由圣保罗的保利斯塔排版公司（Typografia Paulista）印制"),
          ("context", "L496", "是20世纪20年代两本最具代表性的先锋派排版刊物")],
         section=BRGD),

    card("C8892", "typografia-paulista", "institution", "保利斯塔排版公司", "Typografia Paulista", "L496",
         "圣保罗印刷商，印制《号角》《紫色世界》等先锋刊物，也出版意大利社团相关著作。",
         "Typografia Paulista printed Brazil's leading avant-garde reviews.",
         [("official_name", "L496", "保利斯塔排版公司（Typografia Paulista）"),
          ("location", "L496", "圣保罗"),
          ("publishing_roles", "L496", "该公司也在出版意大利社团相关的著作方面颇有建树")],
         section=BRGD),

    card("C8893", "brazil-immigrant-printers", "institution", "巴西移民印刷出版机构", "Immigrant printers in Brazil", "L500",
         "19 世纪至 20 世纪初里约与圣保罗是出版中心，多数机构由移民创办，出版双语书籍、杂志与海报。",
         "Most early Brazilian printing houses were founded by immigrants.",
         [("active_period", "L500", "在19世纪和20世纪初"),
          ("location", "L500", "里约热内卢和圣保罗都是出版社的中心"),
          ("publishing_roles", "L500", "绝大多数印刷出版机构，尤其是在圣保罗，都是由移民们创办的"),
          ("publishing_roles", "L500", "这些印刷品通常是双语并用，既有葡萄牙语也有移民们的母语")],
         section=BRGD),

    card("C8894", "henrique-grobel", "person", "亨利克·格罗贝尔", "Henrique Gröbel", "L500",
         "1887 年创办巴西历史最长的印刷商之一，曾印制 20 世纪 20 年代的刊物。",
         "Henrique Gröbel founded one of Brazil's longest-running printers in 1887.",
         [("active_period", "L500", "由亨利克·格罗贝尔（Henrique Gröbel）于1887年创办"),
          ("contribution_scope", "L500", "其中历史最长的一家印刷商"),
          ("contribution_scope", "L500", "它曾印制了20世纪20年")],
         section=BRGD),

    card("C8895", "brazil-type-shortage", "concept", "巴西字体铸造的短缺", "Shortage of type foundries in Brazil", "L502",
         "巴西印刷厂商过剩但字体铸造厂短缺，字体多从法国、德国进口，连《号角》也依赖进口字体。",
         "Brazil had few type foundries and relied on imported French and German type.",
         [("thesis", "L502", "尽管巴西的印刷厂商过剩，但字体铸造工厂却十分短缺"),
          ("constitutive_terms", "L502", "字体是从国外引进的，主要源自法国和德国"),
          ("constitutive_terms", "L502", "甚至一些像《号角》这种有着实验精神的出版物也只能依赖于可提供进口字体的某些打")],
         section=BRGD),
]
