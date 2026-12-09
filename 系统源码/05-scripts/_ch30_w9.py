# -*- coding: utf-8 -*-
"""ch30 第 9 批：阿根廷广告（L247—L261）。"""
import _chapter_util as U
U.CHAPTER = "ch30"
U.CHAPTER_ZH = "拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭"
U.VERSION = "1.4.0"
from _chapter_util import card

AR = "拉丁美洲·阿根廷广告"

ITEMS = [
    card("C9056", "argentina-advertising-landscape", "concept", "阿根廷广告概况", "Advertising in Argentina", "L247",
         "因布宜诺斯艾利斯出版物众多广告蓬勃发展，多为食品饮料、香烟、服装、健康卫生与化妆品的国内厂商宣传。",
         "Argentine advertising flourished amid abundant periodicals and domestic goods.",
         [("thesis", "L247", "由于布宜诺斯艾利斯有大量的日刊、周刊和月刊出版，广告得到了蓬勃发展，许多做创作插图的艺术家也开始创作广告"),
          ("constitutive_terms", "L247", "阿根廷生产的非快消商品很少，所以许多广告是用于宣传食品和饮料、香烟、服装、健康和卫生产品以及化妆品"),
          ("context", "L247", "广告大多数来自国内厂商，但一些像力士香皂这样的外国公司也用广告开展广泛宣传"),
          ("context", "L247", "广告主要出现在插图杂志和日报上，尽管户外围板上的海报偶尔也被用于宣传产品和电影")],
         section=AR),

    card("C9057", "argentine-early-ad-art-nouveau", "concept", "阿根廷早期广告艺术风格", "Early Argentine advertising styles", "L249",
         "世纪之交至二战期间广告技巧迅速成熟，早期延续 19 世纪轶事插图配手写字体，新艺术风格影响显著。",
         "Argentine ads evolved from anecdotal illustration to art nouveau.",
         [("thesis", "L249", "从世纪之交到第二次世界大战期间，和世界其他地方的广告发展类似，阿根廷广告的技巧和风格迅速成熟"),
          ("constitutive_terms", "L249", "插图杂志中的早期广告延续了19世纪的策略，轶事插图（anecdotal illustration）配以偶尔精心设计的手写字体"),
          ("context", "L249", "新艺术风格也颇具影响，有时甚至到了艺术家直接从早期欧洲的设计范例中提取元素的地步")],
         section=AR),

    card("C9058", "steimberg-traversa-ad-transitions", "concept", "史蒂伯格与特拉维萨的广告过渡论", "Steimberg and Traversa on ad transitions", "L251",
         "媒体学者界定阿根廷广告从 19 世纪轶事插图，经新艺术，到 20—30 年代美国式装饰艺术、写实绘画的转变。",
         "Scholars mapped Argentine advertising's stylistic transitions.",
         [("thesis", "L251", "媒体学者奥斯卡·史蒂伯格（Oscar Steimberg）和奥斯卡·特拉维萨（Oscar Traversa）曾对这一时期阿根廷广告中的过渡变化进行过研究界定"),
          ("constitutive_terms", "L251", "其转变是从19世纪的轶事插图转变为新艺术风格，然后到20世纪20年代和30年代美国风格的装饰艺术风格、写实绘画和油画"),
          ("context", "L251", "装饰艺术风格在20世纪20年代后期被引入阿根廷，从那时起直到20世纪30年代，在广告插图中都得到了广泛运用"),
          ("influence", "L251", "法国时装插画师如吉尔特（Erté）的精致线条插画对化妆品和其他女性产品的广告设计产生了很大影响"),
          ("evolution", "L251", "但到20世纪30年代末，美国实用主义设计方法变得相对普遍，即将写实风格的插图与“为什么要买”的文字整合在一起，向消费者硬性推销售产品"),
          ("evolution", "L251", "到此时，摄影也取代插图，得到了广泛使用")],
         section=AR),

    card("C9059", "achille-mauzan", "person", "阿喀琉斯·马泽西", "Achille Mauzan", "L253",
         "法国出身、久居意大利的著名海报艺术家，1927—1932 年驻布宜诺斯艾利斯，将欧洲海报文化带来，精细程度远超本地设计。",
         "Achille Mauzan brought sophisticated European poster culture to Buenos Aires.",
         [("nationality", "L253", "虽然是法国人，但马泽西曾在意大利居住"),
          ("contribution_scope", "L253", "并且与阿道夫·霍恩斯坦（Adolfo Hohenstein）和利奥波尔多·梅替科维茨（Leopoldo Metlicovitz）一起被认为是20世纪初期意大利最著名的海报艺术家"),
          ("contribution_scope", "L253", "他沉浸在欧洲海报广告的文化中，并将这些知识带到了布宜诺斯艾利斯"),
          ("contribution_scope", "L253", "马泽西的海报的精细复杂程度远远超过了当时在阿根廷生产的任何设计"),
          ("active_period", "L255", "马泽西在1927年抵达布宜诺斯艾利斯，并在此一直待到1932年"),
          ("context", "L253", "不过也有不按照史蒂伯格和特拉维萨所提出的过渡风格进行创作的人，那就是海报艺术家阿喀琉斯·马泽西(Achille Mauzan)")],
         section=AR),

    card("C9060", "editorial-affiches-mauzan", "institution", "马泽西海报出版社", "Editorial Affiches Mauzan", "L255",
         "马泽西在布宜诺斯艾利斯建立的海报工作室，曾与前学生、意大利海报艺术家波卡西莱短期合作。",
         "Mauzan founded the Editorial Affiches Mauzan workshop in Buenos Aires.",
         [("official_name", "L255", "他建立了一个名为“马泽西海报出版社”（Editorial Affiches Mauzan）的工作室"),
          ("collections", "L255", "正是在这里，他与曾在其米兰工作室一起共事过的前学生，意大利海报艺术家吉诺·波卡西莱（Gino Boccasile, 1901—1952）进行了一小段时期的合作"),
          ("context", "L255", "波卡西莱是墨索里尼的支持者，并且因为他海报中所描绘的享受各种当代产品的俊男靓女，而在意大利十分出名")],
         section=AR),

    card("C9061", "mauzan-clients", "concept", "马泽西的客户群体", "Mauzan's clientele", "L257",
         "客户含拜耳阿司匹林、克罗斯利收音机、克兰芬香烟、卡帕诺苦艾酒、航普汽车、季里奥止痛药与阿尔帕戈塔斯便鞋。",
         "Mauzan served international and Argentine corporate clients.",
         [("thesis", "L257", "马泽西迅速发展了一个客户群体，包括许多国际企业和阿根廷公司，如拜耳阿司匹林、克罗斯利（Crosley）收音机、克兰芬（Craven）香烟、卡帕诺（Carpano）苦艾酒、航普汽车（Hupmobile）、季里奥（Geniol）止痛药和阿尔帕戈塔斯（Alpargatas）便鞋"),
          ("constitutive_terms", "L257", "马泽西为季里奥公司创造了一系列表现产品镇痛能力的海报"),
          ("context", "L257", "其中有一张颇具幽默感的海报，刻画了一位承受着钉子和钢针锥头的痛苦，居然还能面带微笑的男士"),
          ("context", "L257", "此外，他还为药房和其他售卖季里奥药品的商店设计了一个类似的立体人物"),
          ("result", "L257", "因为马泽西，季里奥公司的广告变得非常流行")],
         section=AR),

    card("C9062", "mauzan-poster-visual-language", "concept", "马泽西海报的视觉语汇", "Mauzan's poster visual language", "L259",
         "为阿根廷客户带来全新视觉语汇：丰富色彩、独有手绘字体、情感意象、层次惊喜与精湛图文整合。",
         "Mauzan introduced a new visual vocabulary to Argentine posters.",
         [("thesis", "L259", "马泽西制作的海报为阿根廷客户提供了一种全新的视觉语汇"),
          ("constitutive_terms", "L259", "第一，由高超的平版印刷技术产生的丰富多样的色彩"),
          ("constitutive_terms", "L259", "第二，每个客户独有的漂亮的手绘字体"),
          ("constitutive_terms", "L259", "第三，马泽西将奇思妙想转变为更深层的符合工作要求的情感意象的能力"),
          ("constitutive_terms", "L259", "第四，他充分理解如何通过创造富有层次性变化的海报来带给客户惊喜"),
          ("constitutive_terms", "L259", "第五也是最后一点，其精湛的绘画技法和图文整合能力"),
          ("context", "L259", "马泽西的海报也在拉丁美洲的其他国家展示，例如在巴西，当地的一些海报也用葡萄牙文印刷")],
         section=AR),

    card("C9063", "argentine-film-posters", "concept", "阿根廷电影海报", "Argentine film posters", "L261",
         "1896 年卢米埃电影在布宜诺斯艾利斯上映，1899 年阿根廷产首部无声纪录片；早期海报多为明星照加黑框大字。",
         "Early Argentine film posters were simple star photos with black frames.",
         [("thesis", "L261", "用于宣传阿根廷电影的海报和电影卡片，都没有表现出马泽西产品广告的视觉复杂性和品质"),
          ("context", "L261", "1896年，在巴黎预演后不久，卢米埃兄弟制作的第一批电影在布宜诺斯艾利斯上映"),
          ("context", "L261", "1899年，阿根廷也制作了本国的第一部无声电影，一部简短的纪录片"),
          ("constitutive_terms", "L261", "早期电影制片人之一马克斯·格吕克斯曼（Max Glücksmann）主要通过海报和报纸广告大力推广自己的电影"),
          ("visual_features", "L261", "海报上通常是一两张电影明星的照片，外面加上一个黑色线框，再加上大字号的电影标题和小字号的其他信息"),
          ("evolution", "L261", "后来，才出现了各种各样的海报，其表现手法也从卡通画到蒙太奇不一而足。不过，在蒙太奇海报创作领域没有出现重要的海报艺术家")],
         section=AR),
]
