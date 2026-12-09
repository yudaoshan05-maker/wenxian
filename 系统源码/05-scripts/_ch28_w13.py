# -*- coding: utf-8 -*-
"""第 28 章 · 第 13 批：工业设计实践与流线型（L257—L274）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·工业设计实践"

ITEMS = [
    card("C8179", "raymond-loewy", "person", "雷蒙德·罗维", "Raymond Loewy", "L257",
         "法国移民出身的美国工业设计师（1893—1986），原为插图画家并受过电力工程师教育；为《时尚》《时尚芭莎》与萨克斯第五大道作插图时把法国装饰艺术风格带入美国，后成为第一代工业设计师之一。",
         "Raymond Loewy, illustrator turned industrial designer.",
         [("birth_death", "L257", "雷蒙德·罗维（Raymond Loewy, 1893—1986）"),
          ("education", "L257", "罗维也曾受过电力工程师的教育"),
          ("occupation", "L257", "开始是插图画家"),
          ("contribution_scope", "L257", "他在为《时尚》（Vogue）、《时尚芭莎》（Harper's Bazaar）以及《萨克斯第五大道》（Saks Fifth Avenue）等杂志设计插图时，将法国的装饰艺术风格带入作品中")],
         section=US, sub=""),

    card("C8180", "bel-geddes-office", "institution", "贝尔·盖迪斯事务所", "Bel Geddes office", "L263",
         "贝尔·盖迪斯 1927 年创办的纽约事务所，是美国重要工业设计师中最早开业者，承接从西蒙公司现代家具到托莱多量器公司量器与新厂房草图等概念设计。",
         "Bel Geddes's office, the first of the consultant studios.",
         [("official_name", "L263", "1927年他创办了自己的事务所"),
          ("institution_type", "L263", "是这些重要的美国工业设计师中的第一个"),
          ("collections", "L263", "从设计西蒙公司的现代风格的家具到为托莱多量器公司的重新设计量器和绘制新工厂大楼的草图")],
         section=US, sub=""),

    card("C8181", "j-walter-thompson", "institution", "智威汤逊广告公司", "J. Walter Thompson", "L263",
         "纽约广告代理公司，其总裁里索把贝尔·盖迪斯介绍给制造商客户，是广告业为工业设计提供业务来源的典型环节。",
         "J. Walter Thompson, which handed Bel Geddes his first clients.",
         [("official_name", "L263", "智威汤逊广告公司"),
          ("institution_type", "L263", "他们可以将工业设计师推荐给他们的客户")],
         section=US, sub=""),

    card("C8182", "stanley-resor", "person", "斯坦利·里索", "Stanley Resor", "L263",
         "智威汤逊广告公司总裁，1920 年代末把贝尔·盖迪斯介绍给制造商，使其开始为企业工作。",
         "Stanley Resor, the agency president who promoted Bel Geddes.",
         [("occupation", "L263", "智威汤逊广告公司总裁斯坦利·里索")],
         section=US, sub=""),

    card("C8183", "standard-gas-equipment", "institution", "标准燃气设备公司", "Standard Gas Equipment", "L263",
         "美国炉具制造商，1933 年聘贝尔·盖迪斯设计金属电炉，并把该设计署名为他一人之作以强化「艺术品」形象。",
         "Standard Gas Equipment, maker of Bel Geddes's stove.",
         [("official_name", "L263", "标准燃气设备公司"),
          ("collections", "L265", "标准燃气设备公司还指定贝尔·盖迪斯为这款设计的唯一责任人")],
         section=US, sub=""),

    card("C8184", "standard-gas-range", "work", "标准燃气电炉", "Standard Gas electric range", "L264",
         "贝尔·盖迪斯 1933 年的电炉设计：以问卷确认「清洁」为女性消费者首要关切，遂设计延伸至地面的金属挡板与炉面盖，釉面取白色以示洁净，并解决釉面开裂问题；圆角边缘、有序排布的按钮与隔间，加标准零件系统可搭配出不同型号。",
         "Bel Geddes's 1933 range, designed around cleanliness.",
         [("title_original", "L263", "1933年为标准燃气设备公司设计的金属电炉"),
          ("visual_features", "L265", "每个表面边缘都是圆角，按钮、用于烧烤和烘焙的隔间以及存储间都有序排列"),
          ("what_it_encodes", "L263", "他设计了一片延伸到地面的金属挡板，还为炉面设计了盖子"),
          ("format", "L265", "他还设计了一套标准零件系统，能混合搭配创造不同的电炉设计")],
         section=US, sub=""),

    card("C8185", "questionnaire-driven-design", "concept", "问卷驱动的设计", "questionnaire-driven design", "L263",
         "贝尔·盖迪斯以消费者调查确定设计问题的做法，超越了卡尔金斯「美是设计师给制造商的首要品质」的立场，把设计依据从事美转向使用情境。",
         "Designing from consumer research rather than styling.",
         [("thesis", "L263", "贝尔·盖迪斯通过问卷调查，揭示了电炉清洁是女性消费者最关心的问题"),
          ("context", "L263", "这个项目提出了一种设计方式，超越了卡尔金斯提出的美是设计师应该提供给制造商的首要品质的观点")],
         section=US, sub=""),

    card("C8186", "horizon", "publication", "《地平线》", "Horizons", "L267",
         "贝尔·盖迪斯 1932 年的著作，首次系统提出流线型概念，并附他与员工制作的流线型火车、飞机、汽车、游艇与建筑模型照片；其火车模型说服铁路放弃传统蒸汽机车与方形客车。",
         "Horizons (1932), the book that launched streamlining.",
         [("title_original", "L267", "他最先在1932年出版的著作《地平线》中提出这个概念"),
          ("contents", "L267", "物品是流线型的，当它的外表面是这样设计的，在通过水或者空气那样的流体时，这个物体以涡旋或局部真空的形式，在造成阻力的流体中创造的最小扰动。"),
          ("bibliographic_boundary", "L272", "在《地平线》中，贝尔·盖迪斯加入了一些照片，是他和他的员工制作的流线型的火车、飞机、汽车、游艇以及建筑物模型")],
         section=US, sub="monograph"),

    card("C8187", "streamlining", "term", "流线型", "streamlining", "L267",
         "以减小流体阻力为初衷的形体处理，在 1930 年代脱离空气动力学起源而成为风格手段，遍及火车、面包机乃至胸罩与字体；其风格功能在于赋予产品现代感、暗示竞争商品的过时。",
         "Streamlining: from aerodynamics to a style of efficiency.",
         [("term_original", "L267", "流线型"),
          ("definition", "L267", "提高交通工具运动时的效率，因为它能减小风阻"),
          ("scope_note", "L267", "它成为了一种风格手段，用于从火车和面包机，到胸罩和字体的每一件物品上")],
         section=US, sub="style_term"),

    card("C8188", "jeffrey-meikle", "person", "杰夫瑞·米克尔", "Jeffrey Meikle", "L267",
         "设计史家，指出流线型脱离空气动力学起源后成为象征制造、销售与消费整体工业系统效率感的标志，并可赋予产品现代感、暗示缺乏它的商品陈旧过时。",
         "Jeffrey Meikle, historian of American streamlining.",
         [("occupation", "L267", "历史学家杰夫瑞·米克尔写道"),
          ("contribution_scope", "L267", "流线型也脱离了它最初的空气动力学的起源，并成为一种标志，象征制造、销售和消费这一整体工业系统的某种效率感")],
         section=US, sub=""),

    card("C8189", "hugo-gernsback", "person", "雨果·根斯巴克", "Hugo Gernsback", "L274",
         "作家与出版家（1884—1967），「科幻小说」一词的提出者，1926 年创办第一本专门杂志《奇妙故事》，后又出《科学奇幻故事》《空中奇幻故事》。",
         "Hugo Gernsback, who coined the term science fiction.",
         [("birth_death", "L274", "雨果·根斯巴克（Hugo Gernsback, 1884—1967）"),
          ("contribution_scope", "L274", "“科幻小说”这个词语出自作家和出版商雨果·根斯巴克")],
         section=US, sub=""),

    card("C8190", "amazing-stories", "publication", "《奇妙故事》", "Amazing Stories", "L274",
         "1926 年创刊的第一本科幻专门杂志，与后续两刊在 1932 年前后合并；其封面与插图由保罗绘制未来交通工具、机器乃至整座城市，为流线型形式提供了想象先例。",
         "Amazing Stories, where streamlining's imagery came from.",
         [("title_original", "L274", "他致力于这种题材的第一本杂志《奇妙故事》1926年开始发行"),
          ("bibliographic_boundary", "L274", "随后，根斯巴克出版了两本其他杂志《科学奇幻故事》《空中奇幻故事》，它们在1932年前后合并为一本杂志")],
         section=US, sub="periodical"),

    card("C8191", "frank-r-paul", "person", "法兰克·R.保罗", "Frank R. Paul", "L274",
         "美国插图家（1884—1963），为根斯巴克的科幻杂志绘制封面与插图，内容包括未来主义的交通工具、机器甚至整个城市。",
         "Frank R. Paul, illustrator of the science-fiction future.",
         [("birth_death", "L274", "法兰克·R.保罗（Frank R. Paul, 1884—1963）"),
          ("representative_works", "L274", "包括未来主义的交通工具、机器甚至整个城市")],
         section=US, sub=""),
]
