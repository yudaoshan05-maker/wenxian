# -*- coding: utf-8 -*-
"""ch33 第 1 批：殖民主义总论与后果（L7—L33）。"""
import _chapter_util as U
U.CHAPTER = "ch33"
U.CHAPTER_ZH = "非洲（1900—1945）"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "非洲·殖民主义总论"

ITEMS = [
    card("C9951", "scramble-for-africa", "event", "瓜分非洲与殖民体系", "Scramble for Africa", "L7",
         "1880至一战欧洲列强巩固控制，建殖民地保护国委任国统治体系。",
         "European powers consolidated control through colonies and protectorates.",
         [("date", "L7", "在1880年至第一次世界大战期间，一群欧洲强国巩固了对非洲大部分地区的控制。"),
          ("result", "L7", "通过军事征服以及其他手段，他们建立了一个包括殖民地、保护国、委任国在内的统治体系，这使得列强获得了新非洲财富的决定权。"),
          ("context", "L7", "葡萄牙是率先在非洲建立殖民地的欧洲国家，16世纪时于安哥拉（Angola）建立。")],
         section=PS),

    card("C9952", "berlin-conference-1884", "event", "1884年柏林会议", "Berlin Conference of 1884", "L9",
         "俾斯麦主持确定瓜分规则，英法比各有势力范围，埃及归中东章。",
         "The conference set rules for partitioning Africa among European powers.",
         [("date", "L9", "1884年，由德国总理奥托·冯·俾斯麦（Otto Von Bismarck）主持召开的柏林会议（Berlin Conference），确定了欧洲强国瓜分非洲大陆的基本规则。"),
          ("result", "L9", "会议之后，英国获得了非洲南部部分地区、东部大部分地区以及西部部分地区的控制权；同时，法国控制了撒哈拉附属地区的西非以及马格里布地区（Maghreb），这包括阿尔及利亚（Algeria）、突尼斯（Tunisia）、摩洛哥（Morocco）；19世纪80年代初，英国占领了埃及与苏丹。"),
          ("context", "L9", "由于埃及与中近东地区经济与文化的联系更为紧密，该部分内容被归入中东地区的章节中进行介绍。")],
         section=PS),

    card("C9953", "colonial-territories", "concept", "各殖民势力范围", "Colonial territories", "L11",
         "葡安哥拉莫桑比克，意厄立特里亚利比亚索马里埃塞俄比亚，德一战失地，刚果归比利时。",
         "Portugal, Italy, Germany and Belgium held distinct African territories.",
         [("context", "L11", "葡萄牙的主要殖民地是安哥拉（Angola）和莫桑比克（Mozambique）。"),
          ("context", "L11", "意大利在1936年以前一直占领着非洲北部和东部的部分地区——厄立特里亚（Eritrea）、利比亚（Libya）、索马里（Somaliland）和之后的埃塞俄比亚（Ethiopia）。"),
          ("context", "L11", "1885年，比利时的利奥波德国王将非洲中部的刚果自由邦（Congo Free State）纳入其私人领地，1908年，刚果成为比利时的殖民地。"),
          ("context", "L11", "最初，利比里亚（Liberia）是除埃塞俄比亚（Ethiopia）之外唯一保持领土独立的国家。")],
         section=PS),

    card("C9954", "colonialism-consequences", "concept", "殖民主义后果", "Consequences of colonialism", "L13",
         "强加外来政治经济条件，殖民边界成新国家疆域，非洲人纳入国际市场经济。",
         "Colonial rule imposed foreign conditions and drew new territorial borders.",
         [("thesis", "L13", "殖民主义带来一系列后果。"),
          ("context", "L13", "一方面，欧洲列强占领了属于非洲人的领土，强加了外来的政治和经济的条件。另一方面，殖民地的领地划分边界，成为了之后非洲新独立国家的疆域依据。"),
          ("result", "L13", "受殖民地经济政策的影响，越来越多的非洲人逐步参与到国际市场经济之中，尽管大多数人只是提供原材料或者在国外企业（如采矿业）担任劳工。")],
         section=PS),

    card("C9955", "colonial-economic-model", "concept", "殖民经济模式", "Colonial economic model", "L15",
         "进口原材料出口欧洲产品，本土经济纳入殖民框架，工厂极少。",
         "Colonies imported raw materials and exported European goods, with few factories.",
         [("thesis", "L15", "欧洲的主要殖民手段是从非洲进口原材料，再出口欧洲产品到非洲。"),
          ("result", "L15", "其结果是，越来越多的原有的本土经济被纳入到了殖民经济的利益框架内。"),
          ("context", "L15", "鉴于殖民地已经成为欧洲产品和原材料来源的市场，殖民政府并不倾向于促进非洲的制造业；因此，在殖民地时期建立的工厂相对较少。")],
         section=PS),

    card("C9956", "colonial-development-act-1929", "event", "1929年殖民地发展法案", "Colonial Development Act 1929", "L17",
         "法案几无资金用于本地工业，1935地方长官认工业化不明智，1939基金仅2%用于制造业。",
         "The 1929 act gave almost no funds to local industry in the colonies.",
         [("date", "L17", "在英国，1929年通过了《殖民地发展法案》（the Colonial Development Act），但几乎没有一项资金用于本地工业。"),
          ("context", "L17", "直到1935年，若干东非殖民地的地方长官在一次伦敦会上，认为在殖民地推进工业化是不明智的行为，因为它会对英国依赖的农产品再加工产业造成危害。"),
          ("result", "L19", "直到1939年，殖民地发展基金只有百分之二用于殖民地制造业。由于担心殖民地制造商与其产生商业竞争，许多法国公司也反对非洲的工业化进程。")],
         section=PS),

    card("C9957", "forced-labor-system", "concept", "高压劳工制度", "Coercive labor system", "L21",
         "殖民抵制奴隶买卖但用高压劳工满足采矿农业铁路，征沉重赋税。",
         "Colonial rule curbed slavery but imposed coercive labor and heavy taxes.",
         [("thesis", "L21", "殖民主义的一个较为积极的影响体现在劳动力领域，即殖民国对殖民地奴隶制度的抵制。"),
          ("context", "L21", "随着殖民统治的开始，向国内外贩卖非洲奴隶的交易历史虽然没有立刻停止，但随着时间推移，数量逐步减少。"),
          ("critique", "L21", "然而，殖民者采用高压的劳工制度，以满足大规模的采矿、农业生产与铁路建设的需要，还对殖民地的项目征收沉重的赋税。")],
         section=PS),

    card("C9958", "africa-infrastructure", "concept", "非洲基础设施建设", "Infrastructure in Africa", "L23",
         "1870至30年代铺数千英里铁轨，主要服务原材料出口而非内部贸易。",
         "Railways served raw-material export rather than internal trade.",
         [("thesis", "L23", "将非洲的殖民主义与欧洲的工业革命所产生的影响进行对比，具有一定的意义，由此可以察觉到两个大陆之间存在的显著差异。"),
          ("context", "L23", "两者都进行了类似的基础设施建设，特别是道路、港口、铁路以及为货物运输而引进的机械化设备。"),
          ("result", "L23", "在1870年至20世纪30年代期间，非洲铺设了数千英里的铁轨，其主要目的是确保任何偏远的地方或港口的原材料可以顺利运往欧洲。因此，运输路线建设多有利于出口市场的发展，而不是以促进殖民地内部贸易为目的。")],
         section=PS),

    card("C9959", "african-transport-services", "concept", "非洲运输服务", "African transport services", "L25",
         "非洲人成机修技工，铁路欧洲拥有经营，车辆油料依赖进口。",
         "Africans became mechanics but railways and vehicles were foreign-owned.",
         [("context", "L25", "一些非洲人经过培训成为机修车间的技工，但欧洲人拥有并经营铁路。"),
          ("context", "L25", "非洲的企业经营着一定数量的运输服务业，但铁路车辆是从国外进口的，汽车、卡车和公共汽车也均购自海外。"),
          ("context", "L25", "汽油由诸如壳牌这样的外国石油公司提供，20世纪20年代末期时，这些公司开始在非洲建设加油站。")],
         section=PS),

    card("C9960", "belgian-congo-industry", "concept", "比利时刚果工业", "Industry in the Belgian Congo", "L27",
         "利奥波德特许下外商建植物加工厂产棕榈油，非洲广泛工业化例外。",
         "Foreign concessions built palm-oil plants in the Belgian Congo.",
         [("thesis", "L27", "工业体系在非洲没有得到发展。欧洲工业生产商只愿销售商品给非洲的消费者，几乎没有动力去建立一个工业生产体系。"),
          ("context", "L27", "由于利奥波德国王（King Leopold）对外国制造商的慷慨特许，广泛的工业化出现在比利时的刚果殖民地（the Belgian Congo）。"),
          ("result", "L27", "这里开设了外商独资的植物加工厂，以生产棕榈油等其他产品，这提高了本地原材料转化成更有价值商品的效率。")],
         section=PS),

    card("C9961", "absent-middle-class", "concept", "无中产阶级与有限消费", "Absent middle class and limited consumption", "L29",
         "非洲未形成企业家与中产，工人收入低缺大众消费，南非为例外但限白人。",
         "Africa lacked an entrepreneurial and middle class; South Africa was an exception.",
         [("thesis", "L29", "与欧洲不同，由于工业发展水平的限制，无论是企业家阶层还是广泛的中产阶级，非洲都没有出现。"),
          ("context", "L29", "尽管采矿业的开放、种植园的建立和其他欧洲企业的进入促使初期工人阶层出现，但他们没有赚取更多的金钱，因而缺乏大众消费。"),
          ("context", "L29", "也许南非是唯一例外的地区，那里的非洲工厂制度形成了大规模商品生产和中产阶级消费群体，但这主要是白人群体，南非与南罗得西亚的大量黑人依然处于社会地位和经济地位的最底层。")],
         section=PS),

    card("C9962", "peripheral-capitalism", "term", "外围资本主义", "Peripheral capitalism", "L31",
         "萨米尔·阿明描述非洲殖民经济：高度融入世界市场而内部发展低级、农业主导。",
         "Samir Amin's term for Africa's highly integrated yet underdeveloped colonial economy.",
         [("definition", "L31", "经济学家萨米尔·阿明（Samir Amin）引入了“外围资本主义”（peripheral capitalism）这一术语，来描述非洲的殖民经济体系。"),
          ("scope_note", "L31", "他认为非洲高度融入世界资本主义市场，而内部发展程度却依然处于低级阶段，与欧洲工业革命的主要区别在于，农业仍居于主导地位，农产品构成了非洲的主要出口商品。")],
         section=PS),

    card("C9963", "colonial-urbanization", "concept", "殖民城市化", "Colonial urbanization", "L33",
         "殖民致大规模城市化，达喀尔拉各斯等发展，约翰内斯堡成非洲最大国际化城市。",
         "Colonialism drove urbanization; Johannesburg became Africa's largest city.",
         [("thesis", "L33", "殖民主义导致了较大规模的城市化。"),
          ("context", "L33", "在比利时刚果（Belgian Congo）和北罗得西亚（Northern Rhodesia），新城镇多位于矿场的周围，这更类似于欧洲的工业城镇。"),
          ("context", "L33", "与此同时，其他地区如拉各斯（Lagos）、阿克拉（Accra）、阿比让（Abidjan）、蒙巴萨（Mombasa）和内罗毕（Nairobi）等住居中心则发展成为了小型城市，以满足更大规模的良好的生活条件，不同于上述提及的工业城镇，抑或类似于马格里布（Maghreb）那样主要为了安置法国管理人员家庭以及企业人员居住。"),
          ("result", "L33", "至20世纪30年代时，除埃及的开罗之外，南非的约翰内斯堡（Maghreb）已经成为非洲最大、最国际化的城市。")],
         section=PS),
]
