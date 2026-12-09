# -*- coding: utf-8 -*-
"""ch31 第 4 批：全国工艺品运动组织（L75—L89）。"""
import _chapter_util as U
U.CHAPTER = "ch31"
U.CHAPTER_ZH = "英联邦国家：加拿大、澳大利亚和新西兰"
U.VERSION = "1.4.0"
from _chapter_util import card

NA = "英联邦·加拿大工艺品运动"

ITEMS = [
    card("C9212", "morris-influence-canada", "concept", "莫里斯在加拿大影响", "Morris's influence in Canada", "L75",
         "威廉·莫里斯著作作品为多伦多蒙特利尔学者艺术家熟知，里德推崇艺术与手工艺结合观点。",
         "William Morris's ideas were well known in Canada.",
         [("thesis", "L75", "威廉·莫里斯的著作和作品被多伦多和蒙特利尔的学者、艺术家和艺术资助人所熟知"),
          ("constitutive_terms", "L75", "乔治·里德（George A. Reid, 1860—1947）是一位学院派叙事画家和壁画师，他于1912年成为安大略省艺术学院（Ontario College of Art）的第一任校长"),
          ("context", "L75", "里德推崇莫里斯的设计思想，特别是其所提倡的艺术应与手工艺相结合的观点")],
         section=NA),

    card("C9213", "eden-smith", "person", "埃顿·史密斯", "Eden Smith", "L75",
         "19 世纪 80 年代从英国移民的建筑师，在多伦多设计许多私人住宅与工艺品风格教堂。",
         "Eden Smith designed arts-and-crafts buildings in Toronto.",
         [("contribution_scope", "L75", "建筑师埃顿·史密斯（Eden Smith, 1858—1949）曾在19世纪80年代从英国移民至加拿大，他在多伦多设计了许多建筑，主要为私人住宅，但也不乏工艺品风格的教堂")],
         section=NA),

    card("C9214", "arts-and-crafts-society-of-canada", "institution", "加拿大工艺美术协会", "Arts and Crafts Society of Canada", "L75",
         "1903 年里德等创办，1904 年办首个应用艺术展，次年更名加拿大应用艺术协会，涵盖金属陶器家具木雕等。",
         "The Arts and Crafts Society of Canada was founded in 1903.",
         [("official_name", "L75", "加拿大工艺美术协会（Arts and Crafts Society of Canada）"),
          ("active_period", "L75", "1903年，里德等人创办了加拿大工艺美术协会"),
          ("publishing_roles", "L75", "该协会于1904年举办了第一个应用艺术展。第二年改名为加拿大应用艺术协会（Canadian Society of Applied Art），并再次举办了几次展览，直到1912年左右结束"),
          ("collections", "L75", "协会确定了以手工艺为中心的应用艺术，范围涉及从金属制品、陶器、家具和木雕到皮革、书籍装帧、纺织和编篮工艺")],
         section=NA),

    card("C9215", "guild-of-all-arts", "institution", "全艺术行会", "The Guild of All Arts", "L77",
         "1930 年代初克拉克夫妇创办，仿阿什比手工艺行会与罗伊克罗夫特，制作手工织机纺织、铸铁锡器家具等。",
         "The Guild of All Arts was a Canadian craft guild.",
         [("official_name", "L77", "全艺术行会（the Guild of All Arts）"),
          ("active_period", "L77", "19世纪30年代初，一位名为赫伯特·斯宾塞·克拉克（Herbert Spencer Clark, 1903—1986）的电气工程师兼社会民主主义者与其妻罗斯·克拉克（Rose Clark，生卒不详）创办了全艺术行会"),
          ("context", "L77", "虽然没有直接受到工艺美术运动的启发，但他们仍致力于成为一个与查尔斯·罗伯特·阿什比（Charles Robert Ashbee）的手工艺行会（Guild of Handicraft）齐名的工艺团体"),
          ("context", "L77", "一个可直接借鉴的范本是罗伊克罗夫特（Roycroft），它是由埃尔伯特·哈伯德（Elbert Hubbard）于1895年在纽约东奥罗拉（East Aurora）创办的一家工艺与美术协会"),
          ("publishing_roles", "L77", "克拉克夫妇在罗斯·克拉克家族拥有的物业中开办了工作坊，来制作手工织机纺织、印花布、铸铁、锡器、细木家私、家具以及其他木制品"),
          ("context", "L77", "他们所引进的熟练工匠大部分都来自欧洲"),
          ("result", "L77", "在1947年前后该行会停止运转时，克拉克夫妇的手工织机的制造和销售业务已经颇具规模，并在英国获得了专利")],
         section=NA),

    card("C9216", "guild-craft-shops", "concept", "全艺术行会工艺品店", "Guild of All Arts craft shops", "L77",
         "1934 年行会开工艺品店，三年后多伦多市中心又开一家；克拉克夫妇受工人所有制共同管理思想影响。",
         "The guild opened craft shops in 1934 and 1937.",
         [("thesis", "L77", "1934年，全艺术行会在此处开设了一家工艺品店，三年后，在多伦多市中心又开了另一家"),
          ("context", "L77", "克拉克夫妇也受到美国人亚瑟·纳什（Arthur Nash）和他的学生威廉·哈普古德（William Hapgood）观点的影响，他们都是工人所有制和共同管理制度的倡导者")],
         section=NA),

    card("C9217", "canadian-handicrafts-guild", "institution", "加拿大手工艺品行会", "the Canadian Handicrafts Guild", "L81",
         "1905 年佩克与菲利普斯创立，多年为最积极推动加拿大手工艺品的组织，在培育展览营销方面发挥核心作用。",
         "The Canadian Handicrafts Guild was founded in 1905.",
         [("official_name", "L81", "加拿大手工艺品行会（the Canadian Handicrafts Guild）"),
          ("active_period", "L81", "是由两名蒙特利尔女性爱丽丝·佩克（Alice Peck，生卒不详）和玛丽菲·利普斯（Mary Phillips,1856—1937）于1905年建立的"),
          ("contribution_scope", "L81", "多年来，该行会是最积极推动加拿大手工艺品的组织"),
          ("result", "L85", "通过佩克和菲利普斯的不懈努力，加拿大手工艺品行会在加拿大手工艺的培育、展览和营销方面发挥了核心的作用"),
          ("constitutive_terms", "L85", "协会的妇女从全国各地的手工艺人那里搜罗作品，并通过展览和销售活动的形式来推广它们")],
         section=NA),

    card("C9218", "mary-phillips", "person", "玛丽菲·利普斯", "Mary Phillips", "L81",
         "1892 年任蒙特利尔维多利亚艺术学院联合校长，倡导妇女工艺美术教育，三年后创应用艺术与设计学院。",
         "Mary Phillips championed women's craft education.",
         [("birth_death", "L81", "玛丽菲·利普斯（Mary Phillips,1856—1937）"),
          ("contribution_scope", "L81", "菲利普斯在早期倡导关于妇女的工艺美术教育，并于1892年成为蒙特利尔维多利亚艺术学院（the Victoria School of Art）的联合校长"),
          ("contribution_scope", "L81", "该校教授妇女和儿童设计、瓷器彩绘和陶艺"),
          ("contribution_scope", "L81", "三年后，她成为了属于她自己的应用艺术与设计学院（School of Applied Art and Design）的院长，院内课程旨在培养学生成为建筑师和厂商的设计师"),
          ("context", "L81", "不过，该协会不到十年就败落了")],
         section=NA),

    card("C9219", "womens-art-association-canada", "institution", "加拿大妇女艺术协会", "Women's Art Association of Canada", "L83",
         "1894 年蒙特利尔分部，佩克与菲利普斯创始，重手工艺与应用设计，办讲座展览与“我们的工艺品店”。",
         "The WAAC focused on crafts and applied design.",
         [("active_period", "L83", "菲利普斯和爱丽丝·佩克是1894年加拿大妇女艺术协会（the Women's Art Association of Canada，简称WAAC）蒙特利尔分部的创始成员"),
          ("publishing_roles", "L83", "从创立以来，协会通过开设工作坊和举办讲座的方式将工作重心全部投入到手工艺和应用设计中"),
          ("constitutive_terms", "L83", "讲座内容涉及英国美学运动和工艺美术运动的艺术家们——但丁·加布里埃尔·罗塞蒂（Dante Gabriel Rosetti）、爱德华·伯恩-琼斯（Edward Burne-Jones）、威廉·莫里斯和瓦尔特·克兰（Walter Crane）"),
          ("publishing_roles", "L83", "同时它还举办了一系列的展览，并开设了销售场所，简称为“我们的工艺品店”（Our Handicraft Shop）")],
         section=NA),

    card("C9220", "guild-multicultural-agenda", "concept", "行会的多元文化社会议程", "Guild's multicultural social agenda", "L87",
         "行会强调多元文化，支持孤立残疾移民群体尤其加拿大印度人工艺，及雪鞋锻造藤椅等独立工匠。",
         "The guild supported multicultural and indigenous crafts.",
         [("thesis", "L87", "该行会强大的社会议程影响了其对工艺生产的态度：强调多元文化方面，并支持那些被孤立的、残疾的和移民群体的工作"),
          ("constitutive_terms", "L87", "行会尤其支持加拿大印度人的工艺品"),
          ("constitutive_terms", "L87", "同时，它还支持独立工匠的工作，如雪鞋制造商、锻造工和藤条椅编织工"),
          ("context", "L87", "除了年度展览，行会成员还开展了许多其他教育性质方面的展览，而这所有的活动都是为了推进工艺品和手工艺人的发展")],
         section=NA),

    card("C9221", "made-in-canada-movement", "event", "“加拿大制造”运动", "Made in Canada movement", "L89",
         "1915 年行会发起，一战弥补德国饰品短缺，办加拿大饰品比赛，1924 年温布利大英帝国展获荣誉证书。",
         "The Made in Canada movement promoted local crafts.",
         [("date", "L89", "1915年，行会发起了“加拿大制造”运动，并在第一次世界大战中发挥了重要作用"),
          ("cause", "L89", "它为加拿大饰品举办了几场比赛，以弥补因战争而导致的德国饰品短缺的问题"),
          ("result", "L89", "同时，它还在国外推动加拿大手工艺品，并在1924年在温布利（Wembley）举办的大英帝国展会上获得荣誉证书"),
          ("context", "L89", "然而，令人惊讶的是，魁北克政府并没有将该行会列入20世纪20年代末的工艺品复兴计划中，这或许是因为男性沙文主义，又或许是他们希望保持该项目作为法语地区项目的主动性")],
         section=NA),
]
