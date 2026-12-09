# -*- coding: utf-8 -*-
"""第 28 章 · 第 17 批：纽约之外的工业设计——西尔斯、蒙哥马利·沃德与通用电气（L329—L343）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·驻厂设计"

ITEMS = [
    card("C8237", "montgomery-ward", "institution", "蒙哥马利·沃德公司", "Montgomery Ward", "L331",
         "芝加哥大型邮购商，1931 年创办设计部，早于西尔斯；其设计部总监长期由斯文森担任，是驻厂设计制度的先行者。",
         "Montgomery Ward, the first mail-order house with a design department.",
         [("official_name", "L331", "对手蒙哥马利·沃德公司"),
          ("active_period", "L333", "设计部总监长期由安·斯文森（Ann Swainson, 1900—1955）担任")],
         section=US, sub=""),

    card("C8238", "sears-design-dept", "institution", "西尔斯商店规划与展示部", "Sears store planning department", "L331",
         "西尔斯 1932 年组建的部门，负责导向标识、室内展示装置与灯具等店铺空间规划，多年由莱斯·琼斯领导；西尔斯另设设计部，很可能是受蒙哥马利·沃德 1931 年设部提示。",
         "Sears's store planning and display department.",
         [("official_name", "L331", "1932年，西尔斯组建了自己的商店规划和展示部"),
          ("institution_type", "L331", "它制定了商店空间规划的规定，包括导向标识、室内展示装置和灯具等装置的设置")],
         section=US, sub=""),

    card("C8239", "les-jones", "person", "莱斯·琼斯", "Les Janes", "L331",
         "西尔斯公司员工（生卒不详），多年领导其商店规划与展示部，负责导向标识、室内展示装置与灯具的设置规定。",
         "Les Janes, who ran Sears's store planning.",
         [("occupation", "L331", "多年由公司的一名员工莱斯·琼斯（Les Janes，生卒不详）领导")],
         section=US, sub=""),

    card("C8240", "jack-morgan", "person", "杰克·摩根", "Jack Morgan", "L331",
         "美国产品设计师（1903—1986），出身通用汽车公司、曾设计第一件整合进整车造型的汽车保险杠；1934 年任西尔斯首席产品设计师，主设家电，也设计过流线型轮滑鞋。",
         "Jack Morgan, Sears's first chief product designer.",
         [("birth_death", "L331", "杰克·摩根（Jack Morgan, 1903—1986）"),
          ("occupation", "L331", "担任首席产品设计师"),
          ("contribution_scope", "L331", "摩根来自通用汽车公司，曾设计了第一件整合到整车设计中的汽车保险杠"),
          ("representative_works", "L331", "但也曾负责设计了一双流线型的轮滑鞋")],
         section=US, sub=""),

    card("C8241", "ann-swainson", "person", "安·斯文森", "Ann Swainson", "L333",
         "瑞典出生的美国设计主管（1900—1955），蒙哥马利·沃德第一位女性主管、设计部总监；曾在哥伦比亚大学学纯艺术与应用艺术，此前任蔡斯黄铜和青铜公司设计总监，在芝加哥组建建筑师与产品、包装设计师团队。",
         "Ann Swainson, the first woman to head a department at Ward's.",
         [("birth_death", "L333", "安·斯文森（Ann Swainson, 1900—1955）"),
          ("occupation", "L333", "她是这家公司的第一位女性主管"),
          ("contribution_scope", "L333", "她在芝加哥组建了一个相当大的由建筑师、产品和包装设计师组成的团队"),
          ("representative_works", "L333", "她曾担任康涅狄格州的蔡斯黄铜和青铜公司的设计总监")],
         section=US, sub=""),

    card("C8242", "ward-mail-order-catalogue", "work", "蒙哥马利·沃德邮购目录", "Ward's mail-order catalogue", "L335",
         "斯文森在沃德的首要工程，历时五年完成：以金属版、最终以有样品的现代照片取代陈旧的木刻传单，公司利润随之呈指数级增长。",
         "The catalogue redesign that took five years.",
         [("title_original", "L335", "重新设计公司的邮购目录"),
          ("visual_features", "L335", "目录的主要的变化是更换了陈旧的木刻传单，最初更换为使用金属版，但最后改为有样品的现代照片"),
          ("what_it_encodes", "L335", "通过新的产品目录，公司利润呈指数级增长")],
         section=US, sub=""),

    card("C8243", "in-house-design-team", "concept", "驻厂设计部", "the in-house design department", "L337",
         "大企业自设的设计部门：1935 年沃德已有 18 名产品设计师与 14 名包装设计师，重设从收音机、家具到冰箱、衣服、餐具的各类商品；与提革式顾问事务所不同，主管的精力用于指导员工而非寻找客户。",
         "The in-house department as an alternative to the consultants.",
         [("thesis", "L337", "到了1935年，设计部已经有了18名设计师负责产品设计，14名设计师负责包装设计"),
          ("context", "L337", "这个部门的员工重新设计从收音机、家具到冰箱、衣服和餐具的各种商品"),
          ("critique", "L337", "这份工作和沃尔特·道文·提革那样的顾问设计师不太一样")],
         section=US, sub=""),

    card("C8244", "dave-chapman", "person", "大卫·查普曼", "Dave Chapman", "L337",
         "美国工业设计师（1909—1978），原蒙哥马利·沃德首席产品设计师，离任后自创事务所。",
         "Dave Chapman, Ward's chief product designer turned consultant.",
         [("birth_death", "L337", "大卫·查普曼（Dave Chapman, 1909—1978）"),
          ("occupation", "L337", "曾是公司的首席产品设计师")],
         section=US, sub=""),

    card("C8245", "richard-latham", "person", "理查德·莱瑟姆", "Richard Latham", "L337",
         "美国设计师（1920—1991），蒙哥马利·沃德出身，二战后加入雷蒙德·罗维的芝加哥事务所。",
         "Richard Latham, who moved from Ward's to Loewy's Chicago office.",
         [("birth_death", "L337", "理查德·莱瑟姆（Richard Latham, 1920—1991）"),
          ("contribution_scope", "L337", "二战后他离开蒙哥马利·沃德，加入了雷蒙德·罗维的芝加哥事务所")],
         section=US, sub=""),

    card("C8246", "joseph-palma", "person", "约瑟夫·帕尔马", "Joseph Palma", "L337",
         "美国设计师（1909—2007），查普曼 1934 年离开里德公司后，成为蒙哥马利·沃德设计部的主设计师。",
         "Joseph Palma, who succeeded Chapman as Ward's chief designer.",
         [("birth_death", "L337", "约瑟夫·帕尔马（Joseph Palma, 1909—2007）"),
          ("contribution_scope", "L337", "他成为了这个部门的主设计师")],
         section=US, sub=""),

    card("C8247", "ellen-manderfield", "person", "艾伦·曼德菲尔德", "Ellen Manderfield", "L337",
         "美国设计师（1916—1999），原殖民地广播公司（后称喜万年）造型指导，1947—1951 年间为蒙哥马利·沃德设计上百件产品。",
         "Ellen Manderfield, who designed over a hundred products for Ward's.",
         [("birth_death", "L337", "艾伦·曼德菲尔德（Ellen Manderfield, 1916—1999）"),
          ("contribution_scope", "L337", "1947年到1951年间为蒙哥马利·沃德公司设计了上百件产品")],
         section=US, sub=""),

    card("C8248", "american-radiator-standard-sanitary", "institution", "美国散热器和标准洁具公司", "American Radiator and Standard Sanitary", "L339",
         "美国卫浴设备企业，1927 年起由塞奇尔设计浴室设备，他后任该公司设计部总监；1933 年其全套预制卫浴单元售出上千套。",
         "American Radiator, where Sakier designed bathrooms.",
         [("official_name", "L339", "美国散热器和标准洁具公司"),
          ("institution_type", "L339", "不仅创造了现代浴室设备")],
         section=US, sub=""),

    card("C8249", "prefabricated-bathroom", "work", "预制卫浴单元", "prefabricated bathroom unit", "L339",
         "塞奇尔 1933 年设计的全套预制卫浴单元，售出上千套，是其兼受艺术与工程教育背景下的产品成果。",
         "Sakier's prefabricated bathroom, sold by the thousand.",
         [("title_original", "L339", "1933年他还设计了全套预制卫浴单元"),
          ("what_it_encodes", "L339", "并售出上千套")],
         section=US, sub=""),

    card("C8250", "ge-product-styling-committee", "institution", "通用电气产品造型委员会", "GE product styling committee", "L341",
         "通用电气 1920 年代初设立的企业内设计建制，其员工的工作最初称「外观设计」，1948 年才改称「工业设计」，是工业设计职业名称在企业内部确立的例证。",
         "GE's styling committee, where the job was not yet called design.",
         [("official_name", "L341", "通用电气公司建立了“产品造型”委员会"),
          ("institution_type", "L341", "最初，他的员工的工作被称为“外观设计”，直到1948年这个名字才改为“工业设计”")],
         section=US, sub=""),

    card("C8251", "ray-patten", "person", "雷·帕滕", "Ray Patten", "L341",
         "美国设计师（1897—1948），1928 年加入通用电气，指导家电产品的设计工作。",
         "Ray Patten, who directed appliance design at GE.",
         [("birth_death", "L341", "雷·帕滕（Ray Patten, 1897—1948）"),
          ("occupation", "L341", "加入这家公司指导家电产品的设计")],
         section=US, sub=""),

    card("C8252", "combination-kitchen", "work", "「组合厨房」", "the combination kitchen", "L341",
         "通用电气 1937 年投放市场的整体厨房，以冰箱、垃圾处理装置、洗碗机等新家电翻新包豪斯「吹响号角的房子」与法兰克福厨房等先例；所有家电皆模块化，以便置入同一空间。",
         "GE's 1937 combination kitchen of modular appliances.",
         [("title_original", "L341", "20世纪30年代，来自通用电气公司的创新产品有1937年投放市场的“组合厨房”"),
          ("context", "L341", "GE厨房以许多新家电产品翻新了这些先例，除了冰箱之外，还有垃圾处理装置和洗碗机"),
          ("what_it_encodes", "L341", "所有家电都采用模块化设计，以便被安置在某个空间内")],
         section=US, sub=""),

    card("C8253", "donald-dohner", "person", "唐纳德·多纳", "Donald Dohner", "L343",
         "美国工业设计师（1897—1943），曾任西屋电器顾问并在卡耐基理工学院任教，1930 年前后成为西屋工程部设计总监；直接加入工程团队，与把设计师当作「造型和色彩男孩」的惯例形成对比。",
         "Donald Dohner, who joined Westinghouse's engineering team.",
         [("birth_death", "L343", "唐纳德·多纳（Donald Dohner, 1897—1943）"),
          ("occupation", "L343", "开始曾担任匹兹堡的西屋电器公司的顾问，同时在卡耐基理工学院任教"),
          ("contribution_scope", "L343", "1930年前后成为西屋工程部的设计总监"),
          ("critique", "L343", "和蒙哥马利·沃德百货公司的安·斯文森不同，多纳直接加入公司的工程团队")],
         section=US, sub=""),

    card("C8254", "styling-and-colour-boys", "term", "「造型和色彩男孩」", "styling and colour boys", "L343",
         "工程师对工业设计师的贬称，反映设计在企业内部被排除在工程决策之外的处境；多纳进入西屋工程部正是对这一惯例的突破。",
         "Styling and colour boys: engineers' dismissive name for designers.",
         [("term_original", "L343", "将工业设计师当作“造型和色彩男孩”排除在外的方式")],
         section=US, sub=""),
]
