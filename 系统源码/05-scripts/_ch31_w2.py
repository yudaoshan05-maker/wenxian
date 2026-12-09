# -*- coding: utf-8 -*-
"""ch31 第 2 批：百货公司、收音机与加拿大工业设计推广（L31—L37）。"""
import _chapter_util as U
U.CHAPTER = "ch31"
U.CHAPTER_ZH = "英联邦国家：加拿大、澳大利亚和新西兰"
U.VERSION = "1.4.0"
from _chapter_util import card

CAF = "英联邦·加拿大家具"
CAI = "英联邦·加拿大工业设计"

ITEMS = [
    card("C9190", "canadian-department-stores-furniture", "concept", "加拿大百货公司与家具品位", "Department stores and furniture taste in Canada", "L31",
         "伊顿与辛普森百货借橱窗推广新风格、委设计师原创；1925 年后购法国现代家具或直接仿制进口。",
         "Canadian department stores shaped public furniture taste.",
         [("thesis", "L31", "大型百货商店，尤其是位于多伦多的伊顿公司（Eaton's）和辛普森公司，对塑造大众对家具的品位方面有着很大的影响"),
          ("constitutive_terms", "L31", "与巴黎的同行一样，它们通过橱窗展示来推广新风格，偶尔也会委托外界设计师设计原创作品"),
          ("context", "L31", "1925年，在巴黎艺术装饰博览会（Exposition des Arts Décoratifs）期间或是博览会后不久，T. 伊顿公司（T. Eaton Company）、伊顿公司的业主们和其他零售商纷纷在巴黎购买了法国现代艺术（art moderne）风格的家具与家装配件"),
          ("context", "L31", "这些公司要么直接售卖这些产品，要么仿制，同时还从密歇根州大急流城的工厂进口所谓的“法国”现代（moderne）风格家具")],
         section=CAF),

    card("C9191", "rene-cera-eatons", "person", "勒内·塞拉", "René Cera", "L31",
         "法国建筑师，受伊顿聘请为门店做家具与室内设计并为客户提供装潢，门店位于蒙特利尔。",
         "René Cera designed furnishings for Eaton's stores.",
         [("contribution_scope", "L31", "伊顿公司聘请了一位法国建筑师——勒内·塞拉（René Cera, 1895—1992）来为他们的门店进行家具设计与室内设计，同时也为他们的客户提供家居室内装潢"),
          ("context", "L31", "门店位于蒙特利尔，这是一座设计风格与法国相近，而风格趋势又超越了加拿大的城市")],
         section=CAF),

    card("C9192", "jeannette-meunier", "person", "珍妮特·梅尼耶", "Jeannette Meunier", "L31",
         "1928 年伊顿聘请的法国装饰师，巴黎艺术学院毕业，创“现代室内”部门展示当地与进口家具面料壁纸。",
         "Jeannette Meunier led Eaton's modern interiors department.",
         [("contribution_scope", "L31", "1928年，T. 伊顿公司也聘请了一位法国装饰师，毕业于巴黎艺术学院（École des Beaux Arts）的珍妮特·梅尼耶（Jeannette Meunier，生卒不详）"),
          ("contribution_scope", "L31", "她广泛关注现代家具装饰风格，而不局限于法国风格的家具"),
          ("contribution_scope", "L31", "随后，她创立了一个新的现代风格部门（l'Intérieur Moderne），展示当地和进口的家具、面料、壁纸和配件"),
          ("context", "L31", "1937年，位于蒙特利尔的伊顿公司引进了瑞典现代（Swedish Modern）风格和美国风格的小部分家具")],
         section=CAF),

    card("C9193", "ted-rogers-batteryless-radio", "person", "泰德·罗杰斯", "Ted Rogers", "L33",
         "发明可用家用电流运行的收音机取得突破，1927 年获交流管专利后销售胡桃木落地收音机。",
         "Ted Rogers pioneered batteryless radios in Canada.",
         [("contribution_scope", "L33", "早期的收音机依靠电池，但泰德·罗杰斯（Ted Rogers, 1900—1939）发明了可以在家用电流下运行的收音机，取得了重大突破"),
          ("result", "L33", "随后，罗杰斯无电池收音机接收装置（Rogers Batteryless Radio Receiving Sets）拥有了加拿大收音机市场上的极大份额"),
          ("contribution_scope", "L33", "但在1927年罗杰斯获得了交流管（AC tube）专利后，他开始销售一种落地收音机，它由胡桃木制成，接收机则收纳在一个由四条弯腿支撑的盒子里"),
          ("context", "L33", "早期用电池的收音机基本上都是一个前方带有表盘的抛光木箱")],
         section=CAI),

    card("C9194", "canada-no-industrial-designers", "concept", "加拿大工业设计师缺位", "Absence of industrial designers in Canada", "L35",
         "加拿大制造商极少雇工业设计师，该行业二战后才出现；家具靠内部员工定产品线，家电仅复制现代风格。",
         "Canada lacked industrial designers before WWII.",
         [("thesis", "L35", "不管产品是哪种类型，加拿大的制造商极少或根本不雇佣工业设计师，而这一行业也直到二战后才出现在加拿大"),
          ("constitutive_terms", "L35", "恰如弗吉尼亚·怀特所指出的，家具制造商主要依赖包括销售部门在内的内部员工，来确定新的产品线"),
          ("constitutive_terms", "L35", "销售经理与商店买家进行磋商，来了解竞争对手的产品，从而进一步确定公司应当生产什么样的产品"),
          ("context", "L35", "诸如泰德·罗杰斯这样的家电企业只是简单地复制现代风格设计，却没有尝试创造新的设计"),
          ("context", "L35", "显然，这些年美国工业设计师所创造的现代流线型风格对加拿大制造商影响不大")],
         section=CAI),

    card("C9195", "canadian-industrial-arts-exhibition-1938", "event", "1938 加拿大工业艺术展", "Canadian Industrial Arts exhibition (1938)", "L37",
         "1938 年皇家艺术学院办展推广工业设计，目的吸引艺术家设计制造、唤起公众需求，但展品多无原创依据。",
         "A 1938 exhibition sought to promote Canadian industrial design.",
         [("date", "L37", "1938年，加拿大皇家艺术学院（The Royal Canadian Academy of Arts）在安大略省的美术馆举办了加拿大工业艺术展（Canadian Industrial Arts）"),
          ("cause", "L37", "举办展览的目的之一是吸引加拿大艺术家根据其自身对美的敏感度来进行设计制造，而另一个目的则是唤起公众对加拿大产品更高设计质量的需求"),
          ("result", "L37", "由于展览是由家具、餐具、包装和一些没有提供任何原创设计依据的家电组成，所以此次展览并非激动人心"),
          ("context", "L37", "1942年，新加拿大艺术家联合会(Federation of Canadian Artists)成立，并将工业工艺品纳入其中，使得工业设计又向前迈进了一步")],
         section=CAI),
]
