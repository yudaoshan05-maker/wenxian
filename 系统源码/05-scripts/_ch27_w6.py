# -*- coding: utf-8 -*-
"""第 27 章 · 第 6 批：意大利·法西斯政权下的工业与消费产品（L202—L230）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

IN = "意大利·工业与消费产品"

ITEMS = [
    card("C7702", "iri", "institution", "工业重建委员会", "IRI", "L206",
         "1933 年设立的意大利国家控股机构，接管大量工业融资项目，把工业从银行整合进政治系统，从而控制最大企业的绝大部分股份。",
         "IRI, the Institute for Industrial Reconstruction created in 1933.",
         [("official_name", "L206", "工业重建委员会（IRI）"),
          ("institution_type", "L206", "接管了许多工业融资项目，从银行将工业整合到政治系统中"),
          ("collections", "L206", "IRI控制了意大利最大企业的绝大部分股份")],
         section=IN, sub=""),

    card("C7703", "confindustria", "institution", "意大利工业总联合会", "Confindustria", "L204",
         "20 世纪 20 年代后期至 30 年代前期代表私人企业主要力量的行业组织，会员从大公司到仅 5 名雇员的小企业。",
         "Confindustria, the peak association of Italian private industry.",
         [("official_name", "L204", "“意大利工业总联合会”代表了私人企业的主要力量"),
          ("institution_type", "L204", "它的会员既包括大公司，也包括小到只有5个雇员的小企业")],
         section=IN, sub=""),

    card("C7704", "corporativism", "term", "社团主义", "corporativism", "L204",
         "法西斯政府试图在共产主义与资本主义之间开辟的「第三种经济方式」，把公司与劳动者结合进由国家掌握的大组织或集团；1930 年代初已明显失效。",
         "Corporativism, the Fascist 'third way' between communism and capitalism.",
         [("term_original", "L204", "社团主义（corporativism）"),
          ("definition", "L204", "将公司和劳动者结合到由国家掌握的大组织或集团中去"),
          ("scope_note", "L204", "到了20世纪30年代初期，这套系统便已明显无法像最初预期的那样发展了")],
         section=IN, sub=""),

    card("C7705", "autarky", "term", "自给自足", "autarky", "L208",
         "墨索里尼 1936 年 3 月用来描述政府经济控制与自给的术语；起因是国际联盟因意大利入侵埃塞俄比亚而实施制裁，结果是国内原料如铝被广泛使用。",
         "Autarky, the term Mussolini used for economic self-sufficiency from 1936.",
         [("term_original", "L208", "“自给自足”（autarky）"),
          ("definition", "L208", "描述政府对经济的控制和经济上的自给自足"),
          ("scope_note", "L208", "1935年法西斯袭击埃塞俄比亚后，国际联盟对意大利实施制裁")],
         section=IN, sub=""),

    card("C7706", "montecatini", "institution", "蒙特卡蒂尼", "Montecatini", "L208",
         "意大利最大的矿产与化学公司、最主要的金属制造商；庞蒂为其总部以铝材设计屋顶、大门与全部办公家具，较早示范了铝的潜力。",
         "Montecatini, the mining and chemicals firm whose headquarters Ponti fitted out in aluminium.",
         [("official_name", "L208", "蒙特卡蒂尼总部"),
          ("institution_type", "L208", "意大利最大的矿产和化学公司和最主要的金属制造商"),
          ("collections", "L208", "庞蒂选用铝材制作蒙特卡蒂尼办公楼的屋顶和大门")],
         section=IN, sub=""),

    card("C7707", "aluminium-typist-chair", "work", "铝质打字员座椅", "aluminium typist's chair", "L208",
         "庞蒂为蒙特卡蒂尼设计的办公椅之一，沿用上一代钢管家具的设计元素，但基座更重，并以旋钮调节座高与靠背。",
         "Ponti's aluminium typist's chair for Montecatini.",
         [("title_original", "L208", "他设计的铝质打字员座椅采用了上一代钢管家具的设计元素"),
          ("visual_features", "L208", "但又设计了一个更重的基座，还用旋钮调节座椅的高度和靠背"),
          ("medium", "L208", "他设计了许多款书桌、打字员办公桌和椅子，其中许多都被生产出来")],
         section=IN, sub=""),

    card("C7708", "metals-exhibition-1939", "event", "意大利自给自足金属展", "Mostra delle Metalli", "L208",
         "1939 年由政府资助在罗马举办的展览，意在推广铝等金属、减少武器制造对铁的依赖。",
         "The 1939 state-funded metals exhibition in Rome.",
         [("date", "L208", "政府还资助了1939年的“意大利自给自足金属展”"),
          ("location", "L208", "这个展览在罗马举办"),
          ("cause", "L208", "它的意图在于推广像铝这样的金属，减少武器制造所需要的铁的使用")],
         section=IN, sub=""),

    card("C7709", "scaem", "institution", "SCAEM", "SCAEM", "L212",
         "意大利本地电器制造商，1928 年以马瑞利电机、参照瑞典伊莱克斯的产品生产卧式真空吸尘器，刷子木把手仍由手工艺人制作。",
         "SCAEM, the Italian appliance maker that copied Electrolux's vacuum cleaner.",
         [("official_name", "L212", "本地电器制造商SCAEM"),
          ("institution_type", "L212", "采用一种马瑞利电机"),
          ("collections", "L212", "基于国外，主要是瑞典的伊莱克斯的产品生产了一款真空吸尘器")],
         section=IN, sub=""),

    card("C7710", "zerowatt", "institution", "安诺尼玛·泽若瓦特", "Anonima Zerowatt", "L212",
         "意大利电器公司，生产电扇、熨斗、咖啡机等，许多部件来自柏林 AEG 等外国公司。",
         "Anonima Zerowatt, maker of fans, irons and coffee machines.",
         [("official_name", "L212", "安诺尼玛·泽若瓦特（Anonima Zerowatt）公司生产电扇、熨斗、咖啡机以及其他相关产品"),
          ("collections", "L212", "这些产品的许多部件来自柏林AEG公司这样的外国公司")],
         section=IN, sub=""),

    card("C7711", "necchi", "institution", "耐奇", "Necchi", "L212",
         "意大利缝纫机制造商，产品最初模仿美国胜家，1934 年推出更原创的 BDA 并成功大批量制造。",
         "Necchi, the sewing-machine firm that moved from copying Singer to original design.",
         [("official_name", "L212", "一种在意大利广泛使用的家电产品是耐奇（Necchi）缝纫机"),
          ("collections", "L212", "这款产品最初模仿了美国胜家缝纫机（Singer）")],
         section=IN, sub=""),

    card("C7712", "necchi-bda", "work", "BDA 缝纫机", "Necchi BDA", "L212",
         "耐奇 1934 年推出的更原创机型，成为意大利少见的成功大批量制造的家电产品。",
         "The Necchi BDA sewing machine of 1934.",
         [("title_original", "L212", "1934年耐奇开发了更原创的产品BDA"),
          ("what_it_encodes", "L212", "它成为了一种成功的大批量制造的产品")],
         section=IN, sub=""),

    card("C7713", "frigidaire", "institution", "北极公司", "Frigidaire", "L212",
         "美国电器公司在意大利取得稳定销量，靠成功压制飞亚达等本地竞争者占据份额。",
         "Frigidaire, the foreign brand that outsold local Italian competitors.",
         [("official_name", "L212", "国外的公司，如北极公司（Frigidaire）在意大利取得了一定销量"),
          ("institution_type", "L212", "原因在于它们成功地战胜了飞亚达之类的本地竞争者")],
         section=IN, sub=""),

    card("C7714", "alfonso-bialetti", "person", "阿方索·比亚乐堤", "Alfonso Bialetti", "L218",
         "意大利金属工艺师与发明家（1888—1970），1933 年开始销售摩卡壶；因其工艺师出身而非装饰艺术家，才把昂贵银质茶具的语汇用于铝制家用咖啡壶。",
         "Alfonso Bialetti, metalworker and inventor of the Moka Express.",
         [("birth_death", "L218", "阿方索·比亚乐堤（Alfonso Bialetti, 1888—1970）"),
          ("occupation", "L218", "比亚乐堤是一位金属工艺师和发明家，而非装饰艺术家"),
          ("representative_works", "L218", "开始销售摩卡壶（Moka Express）")],
         section=IN, sub=""),

    card("C7715", "moka-express", "work", "摩卡壶", "Moka Express", "L218",
         "1933 年问世的意式家用铝质炉面蒸馏咖啡壶，多面体造型暗示与装饰艺术的关系；一直以手工艺方式制造，战后由其子雷纳托转向大批量生产。",
         "The Moka Express, the aluminium stovetop espresso pot of 1933.",
         [("title_original", "L218", "摩卡壶（Moka Express）"),
          ("visual_features", "L218", "它的多面体造型暗示了与装饰艺术运动的关系"),
          ("medium", "L218", "这是一种小型家用铝质炉面蒸馏咖啡机")],
         section=IN, sub=""),

    card("C7716", "radiomarelli", "institution", "马瑞利收音机公司", "Radiomarelli", "L220",
         "由汽车电池制造商马瑞利电力公司于 1930 年创办，开始大批量制造收音机以满足大众需求；此前意大利收音机多为工匠制作的木质外壳家具。",
         "Radiomarelli, founded by Magneti Marelli to mass-produce radio sets.",
         [("official_name", "L220", "马瑞利收音机公司（Radiomarelli）"),
          ("parent_institution", "L220", "一家由汽车电池制造商马瑞利电力公司（Magneti Marelli factory）创办的公司"),
          ("collections", "L220", "开始生产大批量制造的收音机来满足日益增长的大众需求")],
         section=IN, sub=""),

    card("C7717", "radio-balilla", "work", "巴利拉收音机", "Radio Balilla", "L225",
         "1937 年推出的受补贴廉价收音机，以 18 世纪热那亚反抗哈布斯堡的青年命名；政权借此推动收音机普及以服务宣传。",
         "The subsidised Radio Balilla of 1937.",
         [("title_original", "L225", "1937年推出了一种享有补贴的便宜的巴利拉收音机（Radio Balilla）"),
          ("what_it_encodes", "L225", "他们以18世纪热那亚的一位反抗哈布斯堡王朝军队的年轻人为这款收音机命名")],
         section=IN, sub=""),

    card("C7718", "securit-radio", "work", "安全收音机", "Securit", "L227",
         "阿比尼为 1940 年第 7 届三年展设计的收音机，把调谐筒与话筒置于透明平板之下，由另一块后板支撑。",
         "Albini's Securit radio shown at the 1940 Triennale.",
         [("title_original", "L227", "这次展览最精彩的设计是弗兰克·阿比尼设计的“安全”（Securit）无线收音机"),
          ("visual_features", "L227", "它将调谐器筒和话筒放在透明材料的平板下")],
         section=IN, sub=""),

    card("C7719", "phonola-radio", "work", "弗诺拉收音机", "Phonola", "L227",
         "1939 年由卡恰·多米尼奥尼兄弟与卡斯蒂格利奥尼为弗诺拉公司设计，首用合成树脂外壳替代木质，被学者视为意大利第一款真正的工业设计产品。",
         "The Phonola radio of 1939, often called Italy's first true industrial-design product.",
         [("title_original", "L227", "“弗诺拉”（Phonola）收音机"),
          ("creator", "L227", "由建筑师卢吉·卡恰·多米尼奥尼（1913—？）、利维奥（1911—1979）和皮埃尔·加科莫·卡斯蒂格利奥尼（Pier Giacomo Castiglioni, 1913—1968）为弗诺拉公司设计的"),
          ("what_it_encodes", "L227", "使“弗诺拉”成为意大利第一款真正的工业设计产品")],
         section=IN, sub=""),
]
