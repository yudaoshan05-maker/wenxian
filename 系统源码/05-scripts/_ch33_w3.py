# -*- coding: utf-8 -*-
"""ch33 第 3 批：锻造、葫芦、制船与农业（L71—L84）。"""
import _chapter_util as U
U.CHAPTER = "ch33"
U.CHAPTER_ZH = "非洲（1900—1945）"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "非洲·手工业变迁"

ITEMS = [
    card("C9983", "iron-forging-tradition", "concept", "传统锻造业", "Traditional iron forging", "L71",
         "铁匠建鼓风炉冶铁矿石捶打成器，进口铁条与废铁使冶炼需求减少。",
         "Smiths smelted ore in furnaces; imported iron reduced smelting.",
         [("thesis", "L71", "锻造业是因进口商品而发生显著改变的行业之一。"),
          ("context", "L71", "按照传统工艺做法，锅和工具类的铁器生产包含铁矿石的冶炼工艺，两者都是锻铁贸易的一部分。"),
          ("context", "L71", "铁匠们需要建造各种不同设计的鼓风炉。鼓风炉的尺寸取决于矿石的熔炼量，加热炉受不同类型的风箱控制，这些风箱用木棍或木框和山羊皮制成。"),
          ("result", "L71", "随着铁条和铁器械的进口量的增加，铁匠开始使用进口铁条或熔炼废弃的铁轨等其他类型的废旧金属，如旧汽车等，所以冶炼的需要明显减少了。")],
         section=PS),

    card("C9984", "smiths-new-products", "concept", "铁匠转向新产品", "Smiths shifting to new products", "L76",
         "铁匠面对进口锄头竞争，转向汽车织布机零件、货车卡车车身。",
         "Smiths faced import competition and moved to vehicle parts.",
         [("thesis", "L76", "铁匠也需要面对与国外进口锄头的激烈竞争。"),
          ("context", "L76", "一些人开始转向新的途径以增加收入，即为汽车和织布机加工零部件。"),
          ("result", "L76", "肯尼思·金（Kenneth King）指出，在20世纪二三十年代，肯尼亚的铁匠开始广泛地开展生产活动，包括金属板的生产。他引用了一个生产车间的转型案例，该车间的生产范围由锄头与犁转向了货车与卡车的车身。")],
         section=PS),

    card("C9985", "calabash-craft", "concept", "葫芦器皿业", "Calabash craft", "L76",
         "葫芦价廉小型轻，作碗杯水壶容器，几何装饰因村而异，抗欧洲陶瓷冲击。",
         "Lightweight decorated calabashes withstood European ceramics.",
         [("thesis", "L76", "相比之下，生产制作种类丰富的容器的葫芦业，因其价格低廉以及小型化生产，这些器皿比铁匠的铁制品更成功地经受住了来自欧洲的陶瓷和搪瓷的冲击。"),
          ("context", "L76", "由于其重量较轻，备受游牧部落青睐。各种尺寸和形状的葫芦器皿可以作为很多类型的容器使用，例如碗、杯子、水壶和头顶的盛放货物的大型容器。"),
          ("context", "L76", "葫芦器皿的装饰是特殊的专门行业，葫芦的几何形装饰会因村庄不同而呈现一定的差异性（图33.01）。")],
         section=PS),

    card("C9986", "women-pottery-basketry", "concept", "女性陶器与编织", "Women's pottery and basketry", "L76",
         "陶器与编织篮筐主要由妇女从事，少受国外产品竞争继续存在。",
         "Women's pottery and basketry persisted with little import competition.",
         [("thesis", "L76", "陶器和编织篮筐等主要由妇女从事的行业，无须太多关注国外产品的竞争而继续存在。")],
         section=PS),

    card("C9987", "forbes-canoes-1933", "work", "福布斯独木舟研究", "Forbes on canoes", "L78",
         "1933文章考察内陆河湖独木舟木筏，森林区用单根原木挖成。",
         "Forbes's 1933 article on indigenous canoes and rafts.",
         [("title_original", "L78", "罗伯特·福布斯（Robert Forbes）在1933年的文章中，对内陆地区河流、湖泊中土著人的独木舟和木筏进行了考察。"),
          ("contents", "L78", "在靠近森林的水运线路上，船工使用单根原木挖成独木舟，作为从森林运到水岸的运输工具。")],
         section=PS),

    card("C9988", "jefferson-gold-coast-boats", "person", "路易丝·杰斐逊", "Louise Jefferson", "L78",
         "区分黄金海岸森林独木舟木匠与岸边装饰花样设计人员，记蟒蛇水神主题。",
         "Jefferson distinguished canoe carvers from shore decorators.",
         [("contribution_scope", "L78", "路易丝·杰斐逊（Louise Jefferson）对黄金海岸的制船工种做了区分，即在森林里制作独木舟的木匠和在岸边对船只进行装饰的花样设计人员。"),
          ("contribution_scope", "L80", "杰佛逊（Jefferson）还记述了船桨与渔矛上的精美装饰，特别是被视作水神的蟒蛇主题。")],
         section=PS),

    card("C9989", "canoe-propulsion", "concept", "独木舟推进方式", "Canoe propulsion", "L80",
         "浅水撑篙深水划桨，机动渔船取代致本土制船业衰退。",
         "Punting in shallows and paddling deeper; motor boats displaced local craft.",
         [("thesis", "L80", "这种船在浅水区域以撑篙前行，在深水航线则划桨。"),
          ("result", "L80", "对于黄金海岸的渔民来说，虽然木制独木舟被广泛接受，而其他类型的机动渔船开始取代本地船只，如轮船和商业公司推销的驳船，从而使得本土制船业开始衰退。"),
          ("context", "L80", "越来越多的新型船只被投入使用，这表明人们需要更快、更有效的河运，以适应该地区不断提高的经济活动水平。")],
         section=PS),

    card("C9990", "african-resistance-plough", "concept", "非洲农民抵制犁", "African resistance to the plough", "L82",
         "农民继续用锄头排斥畜力犁，奥斯丁称犁不适地形、拖拉机成本维护太高。",
         "Farmers kept hoes; Austen found ploughs unsuited and tractors too costly.",
         [("thesis", "L82", "农业领域的变化要缓慢得多，这与农民对变革的抵制有关。"),
          ("context", "L82", "他们继续以锄头进行劳作，排斥需要畜力来拉动的犁的引进。"),
          ("context", "L82", "拉尔夫·奥斯丁（Ralph Austen）对此进行了说明，事实上犁并不适合非洲的西部、中西部和东部的大多数地形。"),
          ("result", "L82", "他还指出将牵引类畜力纳入现行农业制度存在的问题，并认为对于普通农民来说，拖拉机的成本过于高昂，也将面临在管理维护方面的特殊困难，因为与之相适应的汽油供应、修理或零部件之类的基础设施并没有发展起来。")],
         section=PS),

    card("C9991", "appropriate-small-tools", "concept", "适宜小型农具", "Appropriate small tools", "L84",
         "奥斯丁举轻犁脱壳设备油压机喷雾器等适合非洲的小型进口工具。",
         "Austen cited small imported tools suited to African conditions.",
         [("thesis", "L84", "对新耕作模式的抵制令殖民地的农业专家倍感沮丧，他们无权改变各自殖民地的农业管理部门。"),
          ("context", "L84", "虽然如此，拉尔夫·奥斯丁（Austen）却提到一些从欧洲进口的小型工具较为适宜，这包括轻犁、小脱壳设备、手动油压机、农药喷雾器，它们是根据非洲实际情况而特别设计的。"),
          ("result", "L84", "奥斯丁（Austen）还指出，尽管农民并不那么乐于使用这些工具，殖民地管理者还是竭尽所能向农民推广它们。")],
         section=PS),
]
