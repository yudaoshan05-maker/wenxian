# -*- coding: utf-8 -*-
"""第 26 章 · 第 4 批：丹麦·工业化产品与商店展厅（L126—L148）。"""
import _chapter_util as U

U.CHAPTER = "ch26"
U.CHAPTER_ZH = "斯堪的纳维亚"
U.VERSION = "1.4.0"
from _chapter_util import card

DK = "丹麦"

ITEMS = [
    card("C7510", "peder-a-fisker", "person", "佩德·A. 菲斯克", "Peder A. Fisker", "L128",
         "丹麦企业家（1875—1975），与尼尔森共同创办电机公司并为真空吸尘器申请专利，又设计了尼巴斯摩托车。",
         "Peder A. Fisker, Danish entrepreneur and designer of the Nimbus motorcycle.",
         [("occupation", "L128", "两位丹麦企业家佩德·A.菲斯克（Peder A. Fisker, 1875—1975）"),
          ("contribution_scope", "L128", "为其产品真空吸尘器申请了专利"),
          ("representative_works", "L136", "由佩德·A. 菲斯克设计的尼巴斯（Nimbus）")],
         section=DK, sub=""),

    card("C7511", "hm-nielsen", "person", "H.M. 尼尔森", "H.M. Nielsen", "L128",
         "丹麦企业家（1870—1954），与菲斯克合创公司生产小型电动马达，为丹麦电器工业的起点。",
         "H.M. Nielsen, co-founder of the Danish electric motor firm.",
         [("occupation", "L128", "H.M.尼尔森（H.M. Nielsen, 1870—1954）"),
          ("contribution_scope", "L128", "二人于四年前创建公司来生产小型电动马达")],
         section=DK, sub=""),

    card("C7512", "nilfsk-vacuum", "work", "Nilfsk 真空吸尘器", "Nilfsk vacuum cleaner", "L134",
         "丹麦第一款便携式吸尘器，以创始人命名；把原本需要大量劳力的清洁工作压缩进小机器，1930 年代改为更优雅的外形以吸引家庭主妇。",
         "The Nilfsk, Denmark's first portable vacuum cleaner.",
         [("what_it_encodes", "L134", "是第一款此类便携式吸尘器，其名字来源于公司创始人"),
          ("description", "L134", "20 世纪 30 年代，它采用了更加优雅的外观，以吸引作为主要用户的家庭主妇们")],
         section=DK, sub=""),

    card("C7513", "nimbus-motorcycle", "work", "尼巴斯摩托车", "Nimbus motorcycle", "L136",
         "菲斯克 & 尼尔森公司的摩托车，菲斯克设计；A 型以巨大圆形框架作气缸被称为「火炉管」，C 型因排气声被称为「大黄蜂」。",
         "The Nimbus motorcycle, nicknamed 'the stovepipe' for its circular frame.",
         [("creator", "L136", "费舍尔 & 尼尔森公司也生产了一款流行的摩托车，由佩德·A. 菲斯克设计的尼巴斯（Nimbus）"),
          ("visual_features", "L136", "这款摩托车由于采用一个巨大的圆形框架作为气缸而被称为“火炉管”"),
          ("description", "L136", "1934 年，费舍尔的儿子设计出更加流线和长久耐用的版本—型号 C")],
         section=DK, sub=""),

    card("C7514", "bang-olufsen", "institution", "邦 & 奥拉夫森公司", "Bang & Olufsen", "L138",
         "1925 年由两位工程师创办的丹麦音响公司，早期按钮式收音机即把复杂技术与优雅视觉结合，1939 年流线型胶木收音机为标志产品。",
         "Bang & Olufsen, the Danish audio manufacturer founded in 1925.",
         [("official_name", "L138", "邦&奥拉夫森公司"),
          ("active_period", "L138", "于1925年由两位工程师彼得·博阿斯·邦（Peter Boas Bang, 1900—1957）"),
          ("description", "L138", "在后来几年内成为高端音响设备的首要制造商")],
         section=DK, sub=""),

    card("C7515", "beolit-39", "work", "Beolit 39 收音机", "Beolit 39", "L140",
         "邦 & 奥拉夫森 1939 年的流线型胶木收音机，被视为该公司技术与视觉结合的代表。",
         "The Beolit 39, B&O's streamlined bakelite radio of 1939.",
         [("description", "L140", "这点在他们1939年产的流线型Bakelite收音机中非常显著"),
          ("what_it_encodes", "L140", "从一开始就展现出创新性，将复杂的技术和优雅的视觉效果完美结合起来")],
         section=DK, sub=""),

    card("C7516", "den-permanente", "institution", "登·普尔莫特", "Den Permanente", "L144",
         "哥本哈根的合作销售协会，设大型展厅供设计师展示并售卖作品，作为分销工具让设计师绕开制造商的偏好直接进入市场。",
         "Den Permanente, the Copenhagen cooperative showroom for designers.",
         [("official_name", "L144", "合作协会登·普尔莫特（Den Permanente）"),
          ("description", "L144", "该协会位于哥本哈根，拥有大规模的展览厅，在那里设计师可以展示并售卖他们的作品"),
          ("active_period", "L144", "登·普尔莫特作为一种分销工具使每个设计师能够直接进入市场，因此绕开了丹麦制造商的喜好和品位")],
         section=DK, sub=""),

    card("C7517", "kaj-dessau", "person", "卡耶·德绍", "Kaj Dessau", "L144",
         "丹麦零售商，在哥本哈根创办 BO 商店，以包豪斯、德意志制造联盟与英国 DIA 的经验低价销售良品，1940 年德军入侵后关店。",
         "Kaj Dessau, founder of the BO store that shaped Danish reception of modern design.",
         [("occupation", "L144", "卡耶·德绍（Kaj Dessau）在哥本哈根创建了BO（生活）"),
          ("contribution_scope", "L144", "德绍基于他对包豪斯、德意志协会和英国设计与工业协会的了解，兑现承诺，以吸引人的价格销售那些精心设计的商品"),
          ("influence", "L148", "到1941年，BO通过其网格化的商品和创意的展品已经成为丹麦现代设计的重要推动者")],
         section=DK, sub=""),

    card("C7518", "bo-store", "institution", "BO（生活）商店", "BO", "L144",
         "德绍在哥本哈根开设的家居用品零售店，供应家具、织物、陶瓷、玻璃与灯具，对丹麦接受现代设计影响强烈。",
         "BO, Dessau's Copenhagen store for modern household goods.",
         [("official_name", "L144", "BO（生活）"),
          ("description", "L144", "这是一个贩卖室内家具和家居用品的零售店，对丹麦接受现代设计的进程产生了强烈的影响"),
          ("collections", "L144", "这家商店为提供一切家居用品：家具、室内装潢织物、陶瓷、玻璃和照明装置")],
         section=DK, sub=""),

    card("C7519", "marianne-strengell", "person", "玛丽安·加维尔", "Marianne Strengell", "L146",
         "德绍织造车间主任（1909—1988），1937 年赴克兰布鲁克艺术学院织造部门学习。",
         "Marianne Strengell, head of Dessau's weaving workshop.",
         [("occupation", "L146", "他的织造车间主任是玛丽安·加维尔（Marianne Strengell, 1909—1988）"),
          ("education", "L146", "他曾于1937年离开美国前往克兰布鲁克艺术学院的织造部门学习")],
         section=DK, sub=""),

    card("C7520", "saxbo", "institution", "萨克斯博石器", "Saxbo", "L146",
         "丹麦陶瓷工坊，以科雷布斯的彩釉著称，低价量产高质量石器；也是索尔托表现性容器的生产典范。",
         "Saxbo, the Danish stoneware workshop known for Natalie Krebs's glazes.",
         [("official_name", "L146", "萨克斯博石器（Saxbo）"),
          ("description", "L146", "工厂以低价出售大规模生产的高质量石器，这与德绍自己的价值观念相符"),
          ("collections", "L146", "萨克斯博同时是阿克塞尔·索尔托（Axel Salto, 1889—1961）")],
         section=DK, sub=""),

    card("C7521", "natalie-krebs", "person", "娜塔莉·科雷布斯", "Natalie Krebs", "L146",
         "丹麦陶艺家（1895—1978），以浓厚彩釉著称于萨克斯博石器工坊。",
         "Natalie Krebs, ceramicist known for her dense glazes at Saxbo.",
         [("occupation", "L146", "娜塔莉·科雷布斯（Natalie Krebs, 1895—1978）"),
          ("contribution_scope", "L146", "彩釉著称")],
         section=DK, sub=""),

    card("C7522", "axel-salto", "person", "阿克塞尔·索尔托", "Axel Salto", "L146",
         "丹麦陶艺家（1889—1961），曾在哥本哈根皇家瓷器厂任职，其石器显示战后对有机形式的兴趣，并为萨克斯博立范。",
         "Axel Salto, Danish ceramicist drawn to organic form after the war.",
         [("occupation", "L146", "索尔托曾在根本哈根皇家瓷器厂工作出色"),
          ("contribution_scope", "L146", "萨克斯博同时是阿克塞尔·索尔托（Axel Salto, 1889—1961）表现艺术容器的典范"),
          ("representative_works", "L146", "他开发出的许多石器件都显示出其战后对有机形式的兴趣")],
         section=DK, sub=""),

    card("C7523", "marie-gudme-leth", "person", "玛丽·古德梅·莱斯", "Marie Gudme Leth", "L148",
         "丹麦面料设计师（1910—1997），创办丹麦花布印刷厂，布料绘民俗题材而不怀旧，同时画工厂以显示工业化。",
         "Marie Gudme Leth, textile printer of folk motifs that also picture factories.",
         [("occupation", "L148", "面料设计师玛丽·古德梅·莱斯（Marie Gudme Leth, 1910—1997）"),
          ("contribution_scope", "L148", "成立了自己的纺织品车间——丹麦花布印刷厂（Dansk Kattuntrykkeri）"),
          ("representative_works", "L148", "她1935年和1935年I、II期布料图案上不但绘制农村住宅和风车，同时也绘制了工厂以显示工业化的发展")],
         section=DK, sub=""),

    card("C7524", "dansk-kattuntrykkeri", "institution", "丹麦花布印刷厂", "Dansk Kattuntrykkeri", "L148",
         "莱斯创办的纺织品印花工坊，因德绍承诺销售其网织物而设立，图案以民俗风格而非抽象为主。",
         "Dansk Kattuntrykkeri, the textile printing workshop founded by Marie Gudme Leth.",
         [("official_name", "L148", "丹麦花布印刷厂（Dansk Kattuntrykkeri）"),
          ("description", "L148", "莱斯的布料以绘制民俗风格而不是抽象的图案著称")],
         section=DK, sub=""),

    card("C7525", "haderslev-klaedefabrik", "institution", "哈泽斯莱乌织布厂", "Haderslev Klaedefabrik", "L148",
         "丹麦动力织机地毯厂，与德绍合作生产 Hadersbo 地毯，抽象图案由德绍与德鲁森设计。",
         "Haderslev Klaedefabrik, producer of Hadersbo rugs with Dessau.",
         [("official_name", "L148", "哈泽斯莱乌织布厂（Haderslev Klaedefabrik）"),
          ("description", "L148", "Hadersbo地毯的抽象图案由德绍他自己和布里塔·德鲁森（Brita Drewsen, 1887—1983）合作设计")],
         section=DK, sub=""),
]
