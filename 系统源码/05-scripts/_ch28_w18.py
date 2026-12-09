# -*- coding: utf-8 -*-
"""第 28 章 · 第 18 批：中西部事务所与布鲁克斯·史蒂文斯（L345—L355）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·驻厂设计"

ITEMS = [
    card("C8255", "van-doren-rideout", "institution", "凡·杜伦与里德奥特事务所", "Van Doren & Rideout", "L345",
         "1933 年在俄亥俄州托莱多开设的顾问设计事务所，可能是中西部第一家；客户包括曾拒绝贝尔·盖迪斯方案的托莱多量器公司与美国国家公司。",
         "Van Doren & Rideout, possibly the Midwest's first consultancy.",
         [("official_name", "L345", "他们1933年在俄亥俄州的托莱多开设事务所"),
          ("institution_type", "L345", "这也许是中西部地区的第一家顾问设计事务所"),
          ("collections", "L345", "凡·杜伦和里德奥特吸引了大批本地和附近区域的客户")],
         section=US, sub=""),

    card("C8256", "john-gordon-rideout", "person", "约翰·戈登·里德奥特", "John Gordon Rideout", "L345",
         "美国设计师（1898—1951），与凡·杜伦合伙在托莱多开设事务所，为托莱多量器公司等本地企业设计产品。",
         "John Gordon Rideout, Van Doren's Toledo partner.",
         [("birth_death", "L345", "约翰·戈登·里德奥特（John Gordon Rideout, 1898—1951）"),
          ("occupation", "L345", "1933年在俄亥俄州的托莱多开设事务所")],
         section=US, sub=""),

    card("C8257", "toledo-scale", "institution", "托莱多量器公司", "Toledo Scale", "L345",
         "衡器制造商，曾拒绝贝尔·盖迪斯大胆的产品与工厂设计，后成为凡·杜伦与里德奥特的客户，接受摩天大楼造型的量器设计。",
         "Toledo Scale, which first said no to Bel Geddes.",
         [("official_name", "L345", "其中包括托莱多量器公司"),
          ("institution_type", "L345", "它过去曾拒绝了诺曼·贝尔·盖迪斯大胆的产品和工厂设计")],
         section=US, sub=""),

    card("C8258", "american-national-company", "institution", "美国国家公司", "American National Company", "L345",
         "托莱多的玩具车辆制造商，凡·杜伦与里德奥特为其设计流线型儿童滑板车、小手推车与三轮车，1930 年代初上市，正逢流线型开始用于各类交通工具。",
         "American National, maker of streamlined children's vehicles.",
         [("official_name", "L345", "另一家托莱多的公司是美国国家公司（American National Company）"),
          ("collections", "L345", "他们设计了一系列流线型的儿童滑板车、小手推车和三轮车")],
         section=US, sub=""),

    card("C8259", "air-king-radio", "work", "「空中国王」袖珍收音机", "Air King radio", "L347",
         "凡·杜伦与里德奥特 1933 年设计的袖珍收音机，以尼龙合成材料加金属与玻璃制成，采用装饰艺术风格的摩天大楼造型，展示模具塑造塑料流体形态的可能；一件式外壳降低成本，豌豆绿色使销售提升逾 300%。",
         "The Air King, a skyscraper-shaped plastic radio.",
         [("title_original", "L347", "1933年凡·杜伦和里德奥特设计的“空中国王”袖珍收音机"),
          ("medium", "L347", "这款收音机采用一种叫作“尼龙”的合成材料，加上金属和玻璃制成"),
          ("visual_features", "L347", "采用了装饰艺术风格的摩天大楼的造型"),
          ("what_it_encodes", "L349", "“空中国王”袖珍收音机的一件式外壳降低了制造成本，它的豌豆绿色也使销售提高超过300%")],
         section=US, sub=""),

    card("C8260", "coloured-plastic", "term", "彩色塑料", "coloured plastics", "L347",
         "据切尼夫妇研究，凡·杜伦是最早尝试彩色塑料的设计师；其意义在于以模具把塑料做成各种流体造型，开辟了此前只有木、金属可及的形式。",
         "Coloured plastics and the fluid forms moulding made possible.",
         [("term_original", "L347", "哈罗德·凡·杜伦是最早尝试使用彩色塑料的设计师"),
          ("definition", "L347", "它体现了使用模具将塑料制作各种流体造型的可能性")],
         section=US, sub=""),

    card("C8261", "toledo-scale-dials", "work", "托莱多量器", "Toledo scales", "L349",
         "凡·杜伦与里德奥特 1931 年为托莱多量器公司设计的各类量器，率先把摩天大楼标志用于产品，与木质教堂风格的收音机形成对照。",
         "Van Doren and Rideout's skyscraper-marked scales.",
         [("title_original", "L349", "凡·杜伦和里德奥特开始将摩天大楼的标志用在1931年他们为托莱多量器公司设计的各种量器上")],
         section=US, sub=""),

    card("C8262", "brooks-stevens", "person", "布鲁克斯·史蒂文斯", "Brooks Stevens", "L351",
         "美国工业设计师（1911—1995），1933 年在密尔沃基开办事务所，专注产品造型，认为造型能取悦「顾客夫人」；他称颂有计划废止制，将其定义为让顾客比真实需要早一点购买新品。",
         "Brooks Stevens, styling for Mrs. Consumer.",
         [("birth_death", "L351", "布鲁克斯·史蒂文斯（Brooks Stevens, 1911—1995）"),
          ("contribution_scope", "L351", "1933年创办了一家工业设计事务所，轻而易举地将重点放在产品造型上"),
          ("critique", "L351", "他称颂“有计划废止制度”，他将这种制度定义为灌输给客户一种渴望，比真实需要早一点购买新商品")],
         section=US, sub=""),

    card("C8263", "mrs-consumer", "term", "「顾客夫人」", "Mrs. Consumer", "L351",
         "史蒂文斯用以指称家庭主妇在购买决策中的权威的称呼，其造型策略即以取悦这一角色为目标。",
         "Mrs. Consumer, the housewife as the real buyer.",
         [("term_original", "L351", "他相信产品造型能够取悦“顾客夫人”（“Mrs. Consumer”）"),
          ("definition", "L351", "他用这个词说明家庭主妇在购买中的权威性")],
         section=US, sub=""),

    card("C8264", "steam-o-matic", "work", "「蒸汽-O-马提克」电熨斗", "Steam-O-Matic", "L353",
         "世界第一款家用蒸汽电熨斗，史蒂文斯战前的商业成功作品之一。",
         "The Steam-O-Matic, the first domestic steam iron.",
         [("title_original", "L353", "世界第一款家用蒸汽电熨斗“蒸汽-O-马提克”（Steam-O-Matic）")],
         section=US, sub=""),

    card("C8265", "hamilton-dryer", "work", "汉密尔顿干衣机", "Hamilton dryer", "L353",
         "史蒂文斯为汉密尔顿设计的新发明干衣机，圆角白盒子外形近于贝尔·盖迪斯为美国标准公司所作电炉，但加上凹槽垂直面板：凹槽如窗帘，让家庭主妇看见衣物在机内翻腾，以强化其为家庭服务的感受。",
         "Stevens's Hamilton dryer with its window-like fluting.",
         [("title_original", "L353", "新发明“汉密尔顿干衣机”"),
          ("visual_features", "L353", "史蒂文斯为它设计了一个带圆角的白盒子"),
          ("what_it_encodes", "L353", "这些凹槽的功能就像是窗户两侧的窗帘，能让史蒂文斯预想的用户——家庭主妇们，看到待洗的衣物在机器里翻腾")],
         section=US, sub=""),
]
