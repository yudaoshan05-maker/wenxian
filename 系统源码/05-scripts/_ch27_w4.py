# -*- coding: utf-8 -*-
"""第 27 章 · 第 4 批：意大利·手工艺论战与 20 世纪艺术运动（L113—L132）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

NOV = "意大利·20世纪艺术运动"

ITEMS = [
    card("C7666", "liberty-style", "term", "自由风格", "Liberty Style", "L115",
         "意大利本土的新艺术运动变体，与「鲜花样式」并列；两者均极华丽，构成流行的历史主义的对立面，一战结束时影响力下降。",
         "Liberty Style, Italy's own Art Nouveau variant.",
         [("term_original", "L115", "即“自由风格”（Liberty Style）和“鲜花样式”（Floral Style）"),
          ("definition", "L115", "两者都非常华丽，但成为了流行的历史主义的对立面"),
          ("scope_note", "L115", "一战结束时，它们的影响力下降，历史风格又开始盛行")],
         section=NOV, sub=""),

    card("C7667", "lombard-exhibition-1919", "event", "伦巴第地区装饰艺术博览会", "Lombard decorative arts exhibition", "L115",
         "1919 年在米兰举办的博览会，是一战后意大利首次装饰艺术集中展示，显示出该国在应用艺术方面的落后。",
         "The 1919 Milan exhibition of decorative arts, Italy's first since the war.",
         [("date", "L115", "这次1919年在北意大利的时尚中心米兰召开的展会"),
          ("location", "L115", "这些都体现在“伦巴第地区装饰艺术博览会”上"),
          ("result", "L115", "它是一战后意大利首次装饰艺术的集中展示")],
         section=NOV, sub=""),

    card("C7668", "guido-marangoni", "person", "吉都·马瑞高尼", "Guido Marangoni", "L117",
         "意大利艺术批评家与出版商（生卒不详），人道主义协会成员，1919 年伦巴第展会组织者，后创办 ISIA 与蒙扎国际装饰艺术展并长期任总监。",
         "Guido Marangoni, critic and publisher who organised the Monza exhibitions.",
         [("occupation", "L117", "组织者中有一位是艺术批评家和出版商吉都·马瑞高尼（Guido Marangoni，生卒不详）"),
          ("contribution_scope", "L117", "他是社会主义组织“人道主义协会”的成员"),
          ("representative_works", "L147", "第3届双年展是吉都·马瑞高尼最后一次担任总监")],
         section=NOV, sub=""),

    card("C7669", "umanitaria", "institution", "人道主义协会", "Umanitaria", "L117",
         "1893 年成立于米兰的社会主义组织，致力于改善工人阶级生活条件，办有蒙台梭利主持的儿童实验学校、员工办公室与剧院，1903 年开办应用工业艺术学校。",
         "The Umanitaria, the Milanese socialist society that ran applied-arts schooling.",
         [("official_name", "L117", "“人道主义协会”在1893年成立于米兰"),
          ("institution_type", "L117", "致力于改善工人阶级的生活条件"),
          ("collections", "L117", "1903年，这个组织开办了一所应用工业艺术学校，为有抱负的艺术家和手工艺人提供课程和建议")],
         section=NOV, sub=""),

    card("C7670", "isia", "institution", "国家艺术工业学院", "ISIA", "L119",
         "1921 年在蒙扎开办的应用艺术学校，被史家安提·潘塞拉比作意大利的包豪斯；课程由培养本地手工艺转向现代应用艺术，广告与招贴设计为其优势专业。",
         "ISIA, the Monza school of applied arts likened to an Italian Bauhaus.",
         [("official_name", "L119", "这所叫作ISIA（国家艺术工业学院）的学校"),
          ("active_period", "L119", "1921年开办了学校，1923年举办了展览"),
          ("collections", "L119", "但ISIA成为了其中最重视为当代世界培养设计人才的")],
         section=NOV, sub=""),

    card("C7671", "edoardo-persico", "person", "厄多纳多·佩西科", "Edoardo Persico", "L119",
         "意大利批评家（1900—1936），ISIA 教员、Casabella 主编，理性主义设计首要倡导者；与尼佐里合作设计航空展金质奖章大厅与派克笔商店，1936 年三年展开幕时去世。",
         "Edoardo Persico, critic and the leading advocate of Rationalist design.",
         [("birth_death", "L119", "批评家厄多纳多·佩西科（Edoardo Persico, 1900—1936）"),
          ("contribution_scope", "L119", "试图使课程现代化，让学生为从事工业界的工作做好准备"),
          ("representative_works", "L166", "它由现代主义批评家厄多纳多·佩西科（Edoardo Persico）和画家及海报艺术家")],
         section=NOV, sub=""),

    card("C7672", "giuseppe-pagano", "person", "朱赛佩·帕加诺", "Giuseppe Pagano", "L119",
         "意大利建筑师（1896—1945），ISIA 与 Casabella 的核心人物，1936 年与佩西科组织第 6 届三年展，法西斯党员，1942 年彻底绝望后退党。",
         "Giuseppe Pagano, architect and organiser of the 1936 Triennale.",
         [("birth_death", "L119", "建筑师朱赛佩·帕加诺（Giuseppe Pagano, 1896—1945）"),
          ("contribution_scope", "L181", "1936年第6届三年展由朱赛佩·帕加诺(Giuseppe Pagano)和厄多纳多·佩西科(Edoardo Persico）负责组织，专注于理性主义建筑和设计"),
          ("representative_works", "L196", "帕加诺组织了一次“国际系列产品博览会”")],
         section=NOV, sub=""),

    card("C7673", "enapi", "institution", "国家手工艺与小工业组织", "ENAPI", "L121",
         "法西斯政府设立的手工艺扶持机构，办课程与工作坊促进小批量制造，推动竞赛、鼓励艺术家设计、工匠制作，并办装饰艺术展与贸易展会。",
         "ENAPI, the Fascist body supporting craft and small industry.",
         [("official_name", "L121", "一个是国家手工艺与小工业组织，ENAPI（National Organization for Craftsmanship and Small Industries）"),
          ("collections", "L121", "政府组建了两个组织为手工艺者提供课程"),
          ("institution_type", "L121", "ENAPI 也推动举办竞赛、鼓励艺术家设计、工匠制作产品")],
         section=NOV, sub=""),

    card("C7674", "giovanni-guerrini", "person", "乔瓦尼·盖里尼", "Giovanni Guerrini", "L121",
         "意大利艺术家与建筑师（1887—1972），1928 年起领导 ENAPI，为 1925 年蒙扎装饰艺术展设计海报，趣味明确属新古典主义。",
         "Giovanni Guerrini, artist-architect and ENAPI's head from 1928.",
         [("birth_death", "L121", "艺术家、建筑师乔瓦尼·盖里尼（Giovanni Guerrini, 1887—1972）"),
          ("contribution_scope", "L121", "他为 1925年蒙扎装饰艺术展设计了海报"),
          ("occupation", "L121", "他自己的艺术趣味是明确的新古典主义")],
         section=NOV, sub=""),

    card("C7675", "monza-biennial", "event", "蒙扎国际装饰艺术展", "Monza Biennial / Triennial", "L123",
         "马瑞高尼发起的展览，在蒙扎皇家别墅举办，起初两年一届、1930 年代改为三年展；从侧重本地工艺品逐渐转向综合的应用艺术与建筑展，1933 年永久迁往米兰。",
         "The Monza exhibition, biennial then triennial, later moved to Milan.",
         [("date", "L123", "马瑞高尼发起的“国际装饰艺术展”在蒙扎的皇家别墅举办，开始是两年一届，20世纪30年代改为三年展"),
          ("result", "L151", "1930年，双年展改为三年展，并更名为“国际装饰和现代工业艺术三年展”"),
          ("location", "L153", "1930年的三年展还保留在蒙扎，1933年才永久搬迁到米兰")],
         section=NOV, sub=""),

    card("C7676", "novecento-movement", "concept", "20 世纪艺术运动", "Novecento", "L123",
         "1922 年由画家、雕塑家与作家发起的意大利艺术运动，受萨尔法季推动，寻求既能保留强烈意大利传统元素（尤其新古典主义）又具现代性的风格。",
         "Novecento, the Italian movement seeking a modern style rooted in classical tradition.",
         [("thesis", "L123", "“20世纪艺术运动”的艺术家们寻求一种现代风格，能保留强烈的意大利传统元素，尤其是新古典主义元素"),
          ("context", "L123", "1922年它作为一场画家、雕塑家和作家的运动"),
          ("influence", "L129", "“20世纪艺术运动”风格的设计在意大利展区占主导地位")],
         section=NOV, sub=""),

    card("C7677", "margherita-sarfatti", "person", "玛格丽塔·萨尔法季", "Margherita Sarfatti", "L123",
         "艺术批评家（1880—1961），墨索里尼的情妇，自运动之初即推动「20 世纪艺术运动」。",
         "Margherita Sarfatti, critic and promoter of Novecento.",
         [("occupation", "L123", "艺术批评家玛格丽塔·萨尔法季"),
          ("birth_death", "L123", "（Margharita Sarfatti, 1880—1961）"),
          ("contribution_scope", "L123", "墨索里尼的情妇")],
         section=NOV, sub=""),

    card("C7678", "gio-ponti", "person", "吉奥·庞蒂", "Gio Ponti", "L123",
         "意大利建筑师与设计师（1891—1979），20 世纪艺术运动核心成员；1923—1930 年任理查德-吉诺里艺术总监创作近千款陶瓷，1926 年与蓝旗亚办工作室推多姆斯·诺娃家具，1928 年创办《多姆斯》。",
         "Gio Ponti, architect-designer, art director of Richard-Ginori and founder of Domus.",
         [("birth_death", "L123", "建筑师吉奥·庞帝（Gio Ponti, 1891—1979）"),
          ("contribution_scope", "L125", "1923年进入托斯卡纳陶瓷制造商理查德-吉诺里（Richard-Ginori）公司担任艺术总监"),
          ("representative_works", "L125", "他创作了近1000款作品")],
         section=NOV, sub=""),

    card("C7679", "richard-ginori", "institution", "理查德-吉诺里陶瓷公司", "Richard-Ginori", "L125",
         "托斯卡纳陶瓷制造商，雇员逾千人，是意大利顶级陶瓷厂；庞蒂任艺术总监期间实现国内设计师与大工厂的首次密切合作。",
         "Richard-Ginori, the Tuscan porcelain manufacturer with over a thousand employees.",
         [("official_name", "L125", "托斯卡纳陶瓷制造商理查德-吉诺里（Richard-Ginori）公司"),
          ("institution_type", "L125", "是一家雇员人数超过1000人的意大利顶级陶瓷制造商"),
          ("collections", "L125", "他适应模具生产的设计参考了约书亚·魏德伍德18世纪的经典形式")],
         section=NOV, sub=""),

    card("C7680", "domus-nova", "institution", "多姆斯·诺娃", "Domus Nova", "L131",
         "庞蒂与蓝旗亚 1926 年推出、受米兰「文艺复兴」商场委托的家具品牌，精致而价格适中，放弃表面装饰、风格明确现代，试图在有限批量中采用大批量制造。",
         "Domus Nova, Ponti and Lancia's moderately priced modern furniture line.",
         [("official_name", "L131", "他们推出了一个精致但价格适中的家具品牌——多姆斯·诺娃（Domus Nova）"),
          ("collections", "L131", "销售客厅、餐厅和卧室用品"),
          ("institution_type", "L131", "多姆斯·诺娃家具放弃了表面的装饰，是明确的现代风格")],
         section=NOV, sub=""),

    card("C7681", "la-rinascente", "institution", "文艺复兴商场", "La Rinascente", "L131",
         "1917 年成立的米兰百货商场，通常销售奢侈家具，委托庞蒂与蓝旗亚推出多姆斯·诺娃；店名与宣传口号出自诗人邓南遮。",
         "La Rinascente, the Milan department store that commissioned Domus Nova.",
         [("official_name", "L131", "这个品牌是受到米兰“文艺复兴”商场的委托推出的"),
          ("active_period", "L131", "“文艺复兴”商场成立于1917年"),
          ("collections", "L131", "这家商场通常销售奢侈家具")],
         section=NOV, sub=""),
]
