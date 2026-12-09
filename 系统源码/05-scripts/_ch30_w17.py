# -*- coding: utf-8 -*-
"""ch30 第 17 批：委内瑞拉广告（L399—L407）。"""
import _chapter_util as U
U.CHAPTER = "ch30"
U.CHAPTER_ZH = "拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭"
U.VERSION = "1.4.0"
from _chapter_util import card

VE = "拉丁美洲·委内瑞拉广告"

ITEMS = [
    card("C9140", "venezuela-advertising-landscape", "concept", "委内瑞拉广告概况", "Advertising in Venezuela", "L399",
         "广告针对城市居民，20 世纪初报纸杂志常见插图广告，设计从纯字体到插图文本结合多样。",
         "Venezuelan advertising targeted urban readers with varied designs.",
         [("thesis", "L399", "由于城市和农村地区的识字和文化程度存在巨大差异，广告针对的是城市居民"),
          ("context", "L399", "到20世纪初，委内瑞拉的报纸和插图杂志上经常出现插图广告"),
          ("constitutive_terms", "L399", "广告的设计各不相同，有在各种展示媒介上制作的纯字体排版，也有插图与分散的文本相结合或者将字体直接整合进插画中的方式")],
         section=VE),

    card("C9141", "venezuela-foreign-product-ads", "concept", "委内瑞拉国内外产品广告", "Domestic and foreign product ads in Venezuela", "L401",
         "产品含食品化妆品香水香烟服装，外国公司有胜利唱机、巴勒斯、高露洁、米其林、拜耳，拜耳推复杂叙事广告。",
         "Foreign companies and Bayer's elaborate ads marked Venezuelan advertising.",
         [("constitutive_terms", "L401", "国内外特色产品包括食品、化妆品、香水、香烟和服装"),
          ("context", "L401", "此期间内，在委内瑞拉宣传的外国公司有美国胜利唱机公司、巴勒斯（Burroughs）、高露洁（Colgate）、米其林（Michelin）和拜耳"),
          ("constitutive_terms", "L401", "尽管大多数早期的广告只是平凡的复制和插图，但拜耳公司为其药品推出了一系列复杂的广告，内容包括长篇叙述性的文字和不同风格的插图，比如回顾新艺术风格的精美图画")],
         section=VE),

    card("C9142", "raul-santana", "person", "劳尔·桑塔纳", "Raúl Santana", "L403",
         "曾在美国学习的画家，1921 年在委内瑞拉开办第一家广告工作室，提升广告水平，30 年代以笔名“桑蒂科”发表漫画。",
         "Raúl Santana opened Venezuela's first advertising studio.",
         [("contribution_scope", "L403", "1921年，曾在美国学习的画家劳尔·桑塔纳（Raúl Santana, 1883—1966）在委内瑞拉开办了第一家广告工作室"),
          ("contribution_scope", "L403", "在他的帮助下，广告设计的水平有所提高，特别是如巴黎的品牌娇兰（Guerlain）等时尚产品和香水领域的广告"),
          ("contribution_scope", "L403", "除了他的广告作品之外，桑塔纳还在20世纪30年代以笔名“桑蒂科”（Santico）在《精英》上发表漫画"),
          ("context", "L403", "绘制第一批广告插图的艺术家大多是匿名的。到20世纪20年代，许多被认可的艺术家和漫画家开始从事广告工作")],
         section=VE),

    card("C9143", "grafica-sum", "institution", "“图形总和”工作室", "Gráfica Sum", "L405",
         "1924 年阿尔法与里奥罗·奥拉马斯创建的广告插画工作室，因缺乏客户很快倒闭。",
         "Gráfica Sum was a short-lived advertising illustration studio.",
         [("official_name", "L405", "广告插画工作室“图形总和”（Gráfica Sum）"),
          ("publishing_roles", "L405", "与劳尔·桑塔纳均有合作的阿尔法和里奥罗·奥拉马斯创建了广告插画工作室"),
          ("result", "L405", "不幸的是，由于缺乏愿意购买插图的客户，工作室很快倒闭了"),
          ("context", "L405", "20世纪20年代，被称为阿尔法的亚历山大·阿方索·拉林（Alejandro Alfonzo Larrain, 1908—?）也在从事广告插图")],
         section=VE),

    card("C9144", "publicidad-alfa", "institution", "阿尔法广告公司", "Publicidad Alfa", "L405",
         "拉林在“图形总和”倒闭后成立的另一家公司，成为此后委内瑞拉广告公司的先驱。",
         "Publicidad Alfa pioneered Venezuelan advertising agencies.",
         [("publishing_roles", "L405", "随后，拉林成立了另一家公司，即阿尔法广告公司（Publicidad Alfa），并成为了此后委内瑞纳广告公司的先驱")],
         section=VE),

    card("C9145", "vepaco-outdoor-advertising", "institution", "委内瑞拉公共广告公司", "Vepaco", "L407",
         "1925 年起率先推出户外广告，以广告牌宣传壳牌石油与红旗香烟等，特色为里奥罗·奥拉马斯设计的临时插图。",
         "Vepaco pioneered outdoor advertising in Venezuela from 1925.",
         [("official_name", "L407", "委内瑞拉公共广告公司（Vepaco）"),
          ("active_period", "L407", "从 1925 年开始"),
          ("publishing_roles", "L407", "率先推出户外广告。他们利用在城市以及路边建造的广告牌宣传新型企业客户的产品，例如壳牌石油公司和红旗香烟（Bandera Roja）的产品"),
          ("context", "L407", "其活动特色是拉斐尔·里奥罗·奥拉马斯设计的临时插图")],
         section=VE),

    card("C9146", "ars-publicidad", "institution", "ARS 广告", "ARS Publicidad", "L407",
         "1938 年卡洛斯·爱德华多·弗里亚斯创立，仿美国模式设广播电影海报新闻部门，视广告为文化活动。",
         "ARS Publicidad was a leading pre-war Venezuelan agency.",
         [("official_name", "L407", "ARS 广告（ARS Publicidad）"),
          ("active_period", "L407", "由卡洛斯·爱德华多·弗里亚斯（Carlos Eduardo Frías, 1906—1986）于 1938 年创立"),
          ("context", "L407", "第二次世界大战之前最重要的广告机构"),
          ("publishing_roles", "L407", "创始人将广告视为一种现代实践，并仿照美国模式发展了公司整合运动的能力"),
          ("publishing_roles", "L407", "他们创建了不同的部门分别负责广播、电影、海报和新闻界"),
          ("context", "L407", "弗里亚斯认为广告是一种文化活动，邀请了一些委内瑞拉甚至拉丁美洲的著名作家参与了这一运动"),
          ("evolution", "L407", "最初，弗里亚斯与来自广播界的埃德加·安佐拉（Edgar Anzola）合作，成立了名为“安佐拉&弗里亚斯”（Anzola & Frías）的公司。很快，公司名字变成了“出版”（Publicitas），最后定为“ARS广告”")],
         section=VE),

    card("C9147", "carlos-eduardo-frias", "person", "卡洛斯·爱德华多·弗里亚斯", "Carlos Eduardo Frías", "L407",
         "作家记者，《现在》联合创始人，创 ARS 广告，视广告为文化活动并邀著名作家参与。",
         "Carlos Eduardo Frías founded ARS Publicidad.",
         [("birth_death", "L407", "卡洛斯·爱德华多·弗里亚斯（Carlos Eduardo Frías, 1906—1986）"),
          ("occupation", "L407", "爱德华多·弗里亚斯是一位作家和记者，也是报纸《现在》的联合创始人之一")],
         section=VE),
]
