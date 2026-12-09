# -*- coding: utf-8 -*-
"""ch33 第 8 批：意属北非殖民与展会（L188—L227）。"""
import _chapter_util as U
U.CHAPTER = "ch33"
U.CHAPTER_ZH = "非洲（1900—1945）"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "非洲·意属北非"

ITEMS = [
    card("C10051", "italian-colonial-expansion", "event", "意大利殖民扩张", "Italian colonial expansion", "L188",
         "1890厄立特里亚、1905索马里、1911的黎波里塔尼亚昔兰尼加、1935埃塞俄比亚。",
         "Italy's sequential invasion of Eritrea, Somalia, Libya and Ethiopia.",
         [("context", "L188", "19世纪末期，为了与其他欧洲国家竞争非洲殖民地，意大利入侵厄立特里亚（Eritrea），其于1890年成为意大利殖民地。"),
          ("context", "L188", "占领厄立特里亚是意大利一系列侵略北非行动中的第一步。随后，1905年入侵索马里（Somalia），1911年占领特里波利塔尼亚（Tripolitania）和塞伦尼亚（Cyrenaica），1922年法西斯上台后，于1935年入侵埃塞俄比亚（Ethiopia）。"),
          ("result", "L188", "一年后，墨索里尼将这些殖民地联合成一个短暂的帝国——意大利东非（Italian East Africa），这个帝国只持续到1941年，随着英国入侵而崩塌。")],
         section=PS),

    card("C10052", "italian-settlers", "concept", "意大利移民定居", "Italian settlers", "L188",
         "意派遣数千公民赴殖民地务农，鼓励建比家乡更好的生活。",
         "Italy sent thousands of citizens to farm the colonies.",
         [("thesis", "L188", "从维克托·伊曼纽二世时代起，在占领厄立特里亚之后，意大利向殖民地派遣了数千名自己的公民，并鼓励他们建立比家乡更美好的生活。"),
          ("context", "L188", "被派遣的意大利人中的大多数在此从事农业生产。")],
         section=PS),

    card("C10053", "colonial-architecture-art-deco", "concept", "殖民建筑装饰艺术", "Colonial Art Deco architecture", "L190",
         "19世纪90年代起设计标志建筑，30年代阿斯马拉与的黎波里出现装饰艺术与现代主义。",
         "Art Deco and modernist buildings marked Asmara and Tripoli in the 1930s.",
         [("thesis", "L190", "从19世纪90年代开始，意大利建筑师设计标志性的建筑以容纳殖民地办事处、酒店、市场、银行以及剧院。"),
          ("context", "L190", "20世纪30年代，在厄立特里亚（Eritrean）的阿斯马拉镇（Asmara）和特里波利塔尼亚（Tripolitania），大量的装饰艺术建筑（Art Deco）和其他现代主义建筑（modernist）出现，这些建筑旨在把殖民者的欧洲美学建筑风格与摩尔人或者本土的建筑风格相区分。"),
          ("result", "L190", "墨索里尼选择把埃塞俄比亚的亚的斯亚贝巴（Addis Ababa）作为新的意大利殖民帝国的首都。虽然对这个城市的规划从来没有完全实现，但它突出了欧洲人与本土埃塞俄比亚人之间明显的差异。")],
         section=PS),

    card("C10054", "tripoli-trade-fair", "event", "的黎波里贸易展览会", "Tripoli Trade Fair", "L196",
         "1927—1939一年一度，源于沃尔皮经济发展计划，展示意大利殖民潜力与商品市场。",
         "An annual fair from 1927 to 1939 showcasing Italian colonial potential.",
         [("date", "L196", "殖民者与被殖民者的显著差异，在一年一度（1927—1939）的黎波里（Tripoli）贸易展览会（Tripoli Trade Fair）设计中体现得十分明显。"),
          ("cause", "L196", "的黎波里贸易展览会源于的黎波里塔尼亚（Tripolitania）和昔兰尼加（Cyrenaica）经济发展的宏伟计划，该计划由朱塞佩·沃尔皮（Giuseppe Volpi）在1921年至1925年担任州长期间发起。"),
          ("result", "L196", "如布莱恩·麦克拉恩（Brian McLaren）所说，对于意大利的本国人以及外国观众来说，展会旨在展示意大利作为殖民势力的潜力，促进本土工业的发展以及创造意大利商品的市场。")],
         section=PS),

    card("C10055", "first-tripoli-fair-layout", "concept", "首届展会布局", "First fair layout", "L198",
         "循米兰展会先例，罗马城市馆为象征入口，斜倚雕像表罗马世界，呼应法西斯复古。",
         "The first fair followed Milan's model with a symbolic Roman city pavilion.",
         [("thesis", "L198", "第1届展会的布局遵循米兰年度展会的先例。"),
          ("context", "L198", "意大利产品的展示按行业和地区组织，其中最杰出的展馆展现了罗马城市（图33.02），由建筑师菲利斯·诺里（Felice Nori，生卒不详）设计，是整个展览的象征性入口。"),
          ("context", "L198", "位于入口处两侧的巨大斜倚雕像代表了罗马或者罗马人的人世界。回归昔日罗马的荣光是墨索里尼法西斯主义宣传的中心，并延伸至殖民地，特别强调罗马早期对北非的占领（图33.03）。")],
         section=PS),

    card("C10056", "native-applied-arts-office", "institution", "本土应用艺术政府办公室", "Ufficio Governativo delle Arte Applicate Indigene", "L200",
         "沃尔皮设办公室发展地方应用艺术尤重珠宝金属与织毯。",
         "An office promoting local applied arts, jewelry, metalwork and carpets.",
         [("official_name", "L200", "本土应用艺术政府办公室”（the Ufficio Governativo delle Arte Applicate Indigene）"),
          ("active_period", "L200", "朱塞佩·沃尔皮（Giuseppe Volpi）发展地方产业（主要包括农业）的举措之一，是成立了“本土应用艺术政府办公室”"),
          ("contribution_scope", "L200", "以增强地方应用艺术的发展，特别是珠宝制作、金属加工和织毯。")],
         section=PS),

    card("C10057", "libya-art-pavilion-1936", "event", "1936利比亚艺术馆", "Libya art pavilion 1936", "L211",
         "办公室办展与博览会，1936展利比亚艺术馆，1928都灵展办真实的黎波里村。",
         "The office mounted fairs, including a 1936 Libya pavilion and Turin village.",
         [("contribution_scope", "L211", "“本土应用艺术政府办公室”组织博览会和展览，特别是一年一度的黎波里贸易博览会。"),
          ("contribution_scope", "L211", "1936年的展览会上展出了利比亚艺术馆（Tripolitania和Cyrenaica于1935年联合起来组成了利比亚殖民地）。"),
          ("context", "L211", "1928年的都灵国际展览会上，政府组织了的一个的黎波里村，以土著市场为特色，供应商像在家中那样销售他们的手工艺品。")],
         section=PS),

    card("C10058", "italian-craft-policy", "concept", "意大利手工艺政策", "Italian craft policy", "L209",
         "意仿法国，认保持人口劳动密集型低水平工作有价值，兼避高等教育生反叛。",
         "Italy copied France, valuing low-level labor to avoid educated rebels.",
         [("thesis", "L209", "在制定针对土著手工艺的政策时，意大利人效仿了法国在北非的做法。"),
          ("critique", "L209", "他们认识到保持当地人口积极参与劳动密集型低水平工作的价值，不仅是为了经济，也是为了避免有可能因高等教育而产生的反叛派别。")],
         section=PS),

    card("C10059", "badoglio-craft-study", "event", "巴多利奥手工艺研究", "Badoglio craft study", "L213",
         "1929办公室成艺校，巴多利奥委土著艺术研究，1932报告指干预不足致衰落。",
         "A 1932 study attributing craft decline to insufficient state intervention.",
         [("date", "L213", "1929年，“本土应用艺术政府办公室”成为艺术与手工艺学校，其目的是在推广活动的同时增加对应用艺术教学的参与。"),
          ("contribution_scope", "L213", "时任的黎波里塔尼亚（Tripolitania）和昔兰尼加（Cyrenaica）总督的皮埃特罗·巴多利奥（Pietro Badoglio）元帅委托进行了一项关于土著艺术的研究。"),
          ("result", "L213", "在1932年出版的研究报告显示，政府干预不足造成应用艺术衰落的部分原因。")],
         section=PS),

    card("C10060", "muslim-indigenous-crafts-school", "institution", "穆斯林本土艺术和手工艺学校", "Muslim School of Indigenous Arts and Crafts", "L215",
         "1935巴尔博创立，设妇女专区教装饰艺术，为旅游手工区产瓷砖。",
         "A 1935 school with a women's section training decorative arts.",
         [("active_period", "L215", "1935 年，巴尔博创立了 “穆斯林本土艺术和手工艺学校” （Muslim School of Indigenous"),
          ("institution_type", "L217", "Arts and Crafts），其中这有一个独立的妇女专区，年轻女孩在那里接受各种装饰艺术的培训。"),
          ("collections", "L217", "在这些项目中，该学校为的黎波里苏克穆西尔(Suq al-Mushir)的手工区生产瓷砖，巴尔博设立该区的目的，是为了给利比亚旅游和酒店协会(Libyan Tourism and Hotel Association)从意大利争取来的大批游客创造一种“真实的”体验。")],
         section=PS),

    card("C10061", "fascist-corporatist-craft", "concept", "法西斯社团主义工艺", "Fascist corporatist craft", "L217",
         "学校是重建利比亚工艺结构更大努力一部分，政府以许可证控公司与工人。",
         "The school was part of a corporatist restructuring licensing firms and workers.",
         [("thesis", "L217", "“穆斯林土著工艺美术学校”也是根据法西斯社团主义模式（a Fascist corporatist model）重建利比亚工艺生产结构的更大努力的一部分"),
          ("context", "L217", "根据法西斯社团主义模式，殖民政府可以通过要求每家公司获得许可证和每位工人获得许可证来控制劳动力。")],
         section=PS),

    card("C10062", "craft-as-cultural-symbol", "concept", "手工艺作为文化象征", "Craft as cultural symbol", "L219",
         "本土工匠为真正本土文化典范，政府赞助展会与旅游商店售手工艺为异国物证。",
         "Artisans were displayed as emblems of authentic native culture for tourists.",
         [("thesis", "L219", "比本土工匠在满足当地居民日常需求方面的作用更重要的是，他们是“真正”本土文化的典范。"),
          ("result", "L219", "为此，政府支持“穆斯林土著工艺美术学校”，赞助贸易展览会上的展览和展馆，并在诸如苏格穆希尔（Suq al-Mushir）这样的旅游场馆以及利比亚旅游和酒店协会（(Tourism and Hotel Association)）在整个殖民地建立的酒店网络中创建商店。"),
          ("context", "L219", "旅游和酒店协会也在意大利的商店里出售利比亚本土手工制品，这些手工制品对利比亚的潜在游客而言，是异国文化的物证。")],
         section=PS),

    card("C10063", "carlo-enrico-rava", "person", "卡洛·恩里科·拉瓦", "Carlo Enrico Rava", "L221",
         "殖民现代性话语支持者，青年理性主义建筑师团体创始成员，倡地中海现代美学。",
         "A leading voice of colonial modernity and Rationalist architect.",
         [("contribution_scope", "L221", "卡洛·恩里科·拉瓦（Carlo Enrico Rava, 1903—1986）是殖民现代性话语的主要支持者，1927年成立的青年理性主义建筑师团体（the group of young Rationalist architects, Gruppo Sette）的创始成员。"),
          ("thesis", "L221", "在卡洛·恩里科·拉瓦早期的关于殖民地建筑的著作中，他信奉一种地中海建筑美学，这种美学本质上是现代的，但却借鉴了当地建筑传统中兼容的元素。")],
         section=PS),

    card("C10064", "milan-triennale-1940", "event", "1940米兰三年展殖民地设计", "1940 Milan Triennale colonial design", "L223",
         "拉瓦展殖民地设计，组织设备展，含皮钦纳托与佩莱格里尼等原型，主由意公司产。",
         "Rava's 1940 colonial equipment exhibition at the Milan Triennale.",
         [("date", "L223", "在1940年米兰第七届建筑与设计三年展上，拉瓦展出了自己的殖民地设计方案。"),
          ("context", "L223", "为此，拉瓦组织了一次殖民地设备展，展出了他和一群建筑师同事专为三年展设计的范围广泛的设计原型，设计师包括路易吉（Luigi Piccinato, 1899—1983）和乔凡尼（Giovanni Pellegrini，生卒不详）在内——1936年“殖民地建筑宣言”的作者。"),
          ("context", "L223", "尽管有一部分是由利比亚手艺人在意大利建筑设计师的指导下制作的，但主要是由意大利公司生产。这些物品的潜在使用者不是那些被鼓励去殖民地务农的贫穷的意大利人，而是上层社会的行政人员和商人。")],
         section=PS),

    card("C10065", "nomadism-furniture", "concept", "游牧生活家具", "Nomadic furniture", "L225",
         "为殖民条件设计新用物系统：蚊帐露营床、金属吊床、折叠椅，围绕游牧生活。",
         "A furniture system for colonial nomadism: camp beds, hammocks and folding seats.",
         [("thesis", "L225", "拉瓦将展品分类，包括家具、家居用品和旅行设备。这次展览包含几个方面的实验。"),
          ("context", "L225", "首先是为殖民条件设计的新的用物系统。"),
          ("visual_features", "L225", "其中包括一张带蚊帐的露营床、带有轻型金属框架的吊床，以及小的皮革折叠座椅，所有这些均围绕“游牧”生活（nomadism）而展开设计，拉瓦认为这是殖民体验的特色所在。")],
         section=PS),

    card("C10066", "material-experiments", "concept", "材料实验", "Material experiments", "L225",
         "拉瓦测柳条金属塑料家具，核心卧室家具刨花板制、无钉螺丝可拆装运输。",
         "Rava tested wicker, metal and plastic; a knock-down bedroom set in chipboard.",
         [("thesis", "L225", "其次是对材料的关注。拉瓦想要在新的气候条件下测试的家具种类繁多，从柳条设计、办公室用的金属件，再到塑料实验件。"),
          ("visual_features", "L225", "这类家具的核心是一套卧室家具，可以拆卸、运输或储存在专门设计的容器中。它由刨花板制成，无需使用钉子、螺钉或工具即可组装。")],
         section=PS),

    card("C10067", "rava-craft-revival-stance", "concept", "拉瓦的手工艺复兴立场", "Rava's craft revival stance", "L227",
         "支持复兴但反对延续利比亚民俗主题，展同事设计利比亚工匠制的织陶毯。",
         "Rava backed revival but rejected Libyan folk motifs.",
         [("thesis", "L227", "拉瓦支持手工艺复兴，但反对延续利比亚民俗主题，他认为这些是利比亚传统文化的典范。"),
          ("context", "L227", "相反，他展出了织物面料、陶瓷餐具和许多地毯，这些都是他的同事设计，由利比亚工匠制作完成。"),
          ("context", "L227", "在他的殖民建筑项目中，拉瓦信奉地中海式的建筑风格——这种风格融合了地中海文化的痕迹，尤其是早期征服的罗马人用强烈的现代情感塑造了这种风格。")],
         section=PS),
]
