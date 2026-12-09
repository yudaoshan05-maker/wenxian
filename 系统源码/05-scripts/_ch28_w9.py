# -*- coding: utf-8 -*-
"""第 28 章 · 第 9 批：钢管家具、有机金属、赖特的办公系统与赖特的「美国现代家具」（L182—L202）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·大批量制造"

ITEMS = [
    card("C8118", "howell-steel-furniture", "work", "豪威尔镀铬钢管家具", "Howell tubular steel furniture", "L184",
         "芝加哥豪威尔公司（原产铁艺家具）在看到米斯与布劳耶的钢管悬臂椅后转产，1933 年「世纪进程展」时已开发办公、浴室与家居多套系列，展品 80% 使用钢管部件；其厨房家具线以乙烯塑料座面的悬臂椅成为全美厨房标准。",
         "Howell's tubular steel lines, 80% steel at the 1933 fair.",
         [("title_original", "L184", "到了1933年的“世纪进程展”时，豪威尔公司开发了针对办公室、浴室和家居使用的不同的钢管家具系列"),
          ("visual_features", "L184", "其中有靠背和座位采用乙烯塑料的悬臂座椅"),
          ("what_it_encodes", "L184", "这些后来成为了全美国厨房的标准家具")],
         section=US, sub="furniture"),

    card("C8119", "warren-mcarthur", "person", "沃伦·麦克阿瑟", "Warren McArthur", "L189",
         "受工程师教育、后转产家具的美国制造商（1885—1961），1929 年在洛杉矶创办金属家具公司；发明新的金属件连接法以适应适度批量生产，以彩色金属与「太阳法斯特」户外躺椅知名。",
         "Warren McArthur, the engineer who made coloured metal furniture.",
         [("birth_death", "L189", "沃伦·麦克阿瑟（Warren McArthur, 1885—1961）"),
          ("occupation", "L189", "麦克阿瑟原来接受工程师的教育"),
          ("contribution_scope", "L189", "然而很快他找到了连接金属件的新方法，从而便于面向商业市场生产适度批量的家具"),
          ("representative_works", "L189", "他公司最重要的家具之一是麦克阿瑟的户外躺椅，他称之为“太阳法斯特”（Sun Fast）")],
         section=US, sub=""),

    card("C8120", "sun-fast-lounge", "work", "「太阳法斯特」躺椅", "Sun Fast lounge chair", "L189",
         "麦克阿瑟公司最重要的产品之一，户外铝质躺椅，因能承受日晒雨淋而得名，是彩色金属家具的代表。",
         "McArthur's Sun Fast outdoor lounge, built to weather sun and rain.",
         [("title_original", "L189", "他称之为“太阳法斯特”（Sun Fast）"),
          ("visual_features", "L189", "因为它能承受日晒和雨淋"),
          ("medium", "L189", "他使用了一种工艺，使染色层成为金属的一部分而不只是外涂层")],
         section=US, sub="furniture"),

    card("C8121", "anodised-colour-metal", "term", "整体染色金属工艺", "integrally coloured metal", "L189",
         "麦克阿瑟使染色层成为金属本体而非外涂层的工艺，让家具获得高尔夫绿、爱丽丝蓝等彩色金属色调，是其产品差异化的技术基础。",
         "McArthur's process for colouring the metal itself.",
         [("term_original", "L189", "使染色层成为金属的一部分而不只是外涂层"),
          ("definition", "L189", "因而他销售的家具能具有高尔夫绿、爱丽丝蓝等彩色金属色调")],
         section=US, sub=""),

    card("C8122", "johnson-wax-building", "building", "约翰逊石蜡公司办公大楼", "Johnson Wax headquarters", "L191",
         "赖特设计的办公楼及其室内，以巨大开敞式工作区为特征，成为战后开敞式办公室的先驱；家具由赖特按整体系统设计，最终依工程部图纸交斯蒂尔凯斯公司制作。",
         "Wright's Johnson Wax building, precursor of the open office.",
         [("building_type", "L191", "赖特的约翰逊石蜡公司办公大楼以及配套的室内装饰，在很多方面都有创新"),
          ("plan", "L191", "特别是巨大的开敞空间，成为了战后开敞办公室的先驱"),
          ("commissioner", "L191", "当弗兰克·劳埃德·赖特为约翰逊石蜡公司办公大楼规划办公家具的时候")],
         section=US, sub=""),

    card("C8123", "steelcase", "institution", "斯蒂尔凯斯公司", "Steelcase", "L191",
         "办公家具制造商，经投标获得约翰逊石蜡公司办公家具的制造合同，依赖特工程部图纸生产三条腿椅与圆形面板桌。",
         "Steelcase, which executed Wright's office furniture.",
         [("official_name", "L191", "斯蒂尔凯斯（Steelcase）公司"),
          ("institution_type", "L191", "根据工程部绘制的图纸")],
         section=US, sub=""),

    card("C8124", "wright-johnson-office-furniture", "work", "约翰逊石蜡公司办公家具", "Johnson Wax office furniture", "L191",
         "赖特为开敞工作区设计的三条腿椅与带圆形面板、金属支撑的桌子；按整体系统处理，纺织品的颜色标示员工所属部门。",
         "Wright's system furniture for Johnson Wax.",
         [("title_original", "L191", "赖特为巨大的开敞式工作区设计了一种三条腿的椅子和带圆形面板和金属支撑的桌子"),
          ("what_it_encodes", "L191", "赖特按照整体系统设计了家具"),
          ("visual_features", "L191", "不仅纺织品的颜色代表了员工的部门")],
         section=US, sub="furniture"),

    card("C8125", "eog-system", "work", "「经理办公室组合家具」", "Executive Office Group", "L196",
         "罗德为赫尔曼·米勒设计的办公系统，由 15 件模块元素组成，可组合出 400 种配置，把该公司带入办公家具市场，战后在此领域占据优势。",
         "Rohde's Executive Office Group, 15 modules into 400 combinations.",
         [("title_original", "L196", "他的“经理办公室组合家具”（EOG）"),
          ("visual_features", "L196", "这套系统包括15件模块元素，能组合出400种不同组合"),
          ("what_it_encodes", "L196", "这套系统将赫尔曼·米勒公司带入办公家具市场")],
         section=US, sub="furniture"),

    card("C8126", "rohde-combination-furniture", "work", "家居—睡眠—用餐组合家具", "Rohde's combination furniture", "L196",
         "罗德的另一项创新：把起居、睡眠与用餐功能合于一组家具，不再像传统华丽大套房那样被限定于特定空间。",
         "Rohde's combined living-sleeping-dining units.",
         [("title_original", "L196", "家居一睡一用餐组合家具系列"),
          ("what_it_encodes", "L196", "这些家具不像为传统的华丽大套房配备的家具那样只能限定于特定的空间"),
          ("influence", "L196", "他将一种新的灵活性带入到大多数美国家具制造商僵化的系统中")],
         section=US, sub="furniture"),

    card("C8127", "herman-miller-showroom", "work", "赫尔曼·米勒展厅", "Herman Miller showroom", "L198",
         "罗德设计的芝加哥公司展厅，以仿生形态的下沉天花板、弧形 Flexwood 木墙、无直射灯光、组合沙发与有机玻璃咖啡桌构成现代商业内室。",
         "Rohde's biomorphic Herman Miller showroom in Chicago.",
         [("title_original", "L198", "罗德也将公司展厅改为了现代风格"),
          ("visual_features", "L198", "他设计了一种仿生形态的下沉的天花板、弧形Flexwood（品牌名）木墙壁、无直射的灯光、组合沙发以及有机玻璃咖啡桌")],
         section=US, sub=""),

    card("C8128", "freda-diamond", "person", "弗雷达·戴蒙德", "Freda Diamond", "L198",
         "装饰顾问（1905—1998），1930 年代末至 40 年代初负责赫尔曼·米勒的传统家具生产线，与罗德的现代线并行。",
         "Freda Diamond, who ran Herman Miller's traditional line.",
         [("birth_death", "L198", "弗雷达·戴蒙德（Freda Diamond, 1905—1998）"),
          ("occupation", "L198", "这条生产线后来由一位装饰顾问"),
          ("contribution_scope", "L198", "从20世纪30年代末到40年代初为赫尔曼·米勒公司设计传统家具")],
         section=US, sub=""),

    card("C8129", "russel-wright", "person", "拉塞尔·赖特", "Russel Wright", "L200",
         "美国设计师（1904—1976），1934 年为海伍德-韦克菲尔德设计 60 件家具系列而市场平平，次年推出「美国现代家具」系列大获成功；以「软边」圆角与「瑞典现代风格」定位，主张设计表达美国价值观。",
         "Russel Wright, whose American Modern made modern design democratic.",
         [("birth_death", "L200", "拉塞尔·赖特（Russel Wright, 1904—1976）"),
          ("representative_works", "L200", "设计的一套包含60件家具的产品线"),
          ("contribution_scope", "L202", "这种风格不断强调他的设计表达美国的价值观")],
         section=US, sub=""),

    card("C8130", "american-modern-furniture", "work", "「美国现代家具」系列", "American Modern furniture", "L202",
         "赖特 1935 年由科南特·贝尔公司推出的家具系列，受欧洲现代主义与包豪斯影响，以当代方式重释美国殖民地设计的诚实与简朴；提供深浅两色，浅色系列称「金发女郎」。",
         "Wright's American Modern line of 1935.",
         [("title_original", "L200", "1934年，海伍德-韦克菲尔德家具公司推出了由拉塞尔·赖特（Russel Wright, 1904—1976）设计的一套包含60件家具的产品线"),
          ("what_it_encodes", "L202", "“美国现代家具”代表了现代风格家具真正的民主化，无论风格还是价格"),
          ("context", "L202", "它挑战了要配合特定房间和位置设计家具的传统观念")],
         section=US, sub="furniture"),

    card("C8131", "conant-bell", "institution", "科南特·贝尔公司", "Conant Bell", "L200",
         "1935 年推出赖特「美国现代家具」系列的企业，是该系列进入大众市场的渠道。",
         "Conant Bell, the firm that launched American Modern.",
         [("official_name", "L200", "科南特·贝尔公司（Conant Bell）"),
          ("institution_type", "L200", "受到欧洲现代主义或包豪风格的影响")],
         section=US, sub=""),

    card("C8132", "mary-wright", "person", "玛丽·赖特", "Mary Wright", "L200",
         "拉塞尔·赖特之妻（1905—1952），负责赖特设计的全部宣传工作，把浅色系列命名为「金发女郎」，并与丈夫共同把「美国现代家具」定位为「瑞典现代风格」。",
         "Mary Wright, who named the light range Blonde.",
         [("birth_death", "L200", "妻子玛丽（1905—1952）"),
          ("occupation", "L200", "负责赖特设计的所有宣传"),
          ("contribution_scope", "L202", "赖特和他的妻子还将它定位为“瑞典现代风格”")],
         section=US, sub=""),

    card("C8133", "swedish-modern", "term", "「瑞典现代风格」", "Swedish Modern", "L202",
         "赖特夫妇为「美国现代家具」贴上的促销标签，实为欧洲风格在美国的变体，1930 年斯德哥尔摩展览后流行。",
         "Swedish Modern, a promotional label for an American variant.",
         [("term_original", "L202", "“瑞典现代风格”"),
          ("definition", "L202", "这种也许作为一种促销词汇的欧洲风格的美国变体"),
          ("scope_note", "L202", "这种风格在1930年斯特哥尔摩展览后非常流行")],
         section=US, sub=""),

    card("C8134", "soft-edge-furniture", "term", "「软边」家具", "soft-edge furniture", "L202",
         "赖特对「美国现代家具」圆角处理的称呼，用以区别于方角现代家具，是其大众化策略的语汇之一。",
         "Soft-edge, Wright's name for his rounded corners.",
         [("term_original", "L202", "赖特称之为“软边”家具"),
          ("definition", "L202", "它们不是方角，而是圆角")],
         section=US, sub=""),

    card("C8135", "democratic-modern-furniture", "concept", "现代家具的民主化", "democratising modern furniture", "L202",
         "以中产阶级品味与郊区住宅为指向、价格适中、可置于住宅各处而不绑定特定房间的现代家具路线；「美国现代家具」被视作这一民主化在风格与价格两方面的实现。",
         "Making modern furniture for the middle-class suburb.",
         [("thesis", "L202", "“美国现代家具”系列非常适合中产阶级的品味。它适合典型的郊区家居，并且价格适中"),
          ("context", "L202", "就像大多数其他现代风格的家具，它挑战了要配合特定房间和位置设计家具的传统观念")],
         section=US, sub=""),
]
