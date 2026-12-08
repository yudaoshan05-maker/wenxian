# -*- coding: utf-8 -*-
"""第 22 章 · 第 4 批：国际殖民地展览、海洋大客轮、1937 年巴黎展（L184—L222）。"""
import _chapter_util as U
U.CHAPTER = "ch22"; U.CHAPTER_ZH = "法国"; U.VERSION = "1.3.18"
from _chapter_util import card

CE = "国际殖民地展览"; OC = "海洋大客轮"; P37 = "1937年巴黎展"
ITEMS = [
    card("C3762", "international-colonial-exhibition-1931", "event", "1931 年国际殖民地展", "International Colonial Exhibition, 1931", "L186",
         "此前 1906—1922 年马赛办过其他展览；1931 年展将整个帝国的代表物品带到巴黎；潜在目的是政府的教化使命，把帝国居民转变为良好的法国人。",
         "Preceded by Marseille exhibitions from 1906 to 1922, the 1931 show brought the empire's objects to Paris with the civilising mission as its underlying purpose.",
         [("date", "L186", "1931年“国际殖民地展”举办前，1906年到1922年曾在马赛举办过其他几次展览，1931年殖民地展将整个帝国的代表物品带到巴黎")],
         section=CE, sub="founding"),

    card("C3763", "colonial-exhibition-pavilions", "concept", "殖民地展的展厅与展品", "Colonial exhibition pavilions and exhibits", "L192",
         "中心舞台属于法国，它搭建一排展厅展示非洲、近东、远东及太平洋人民的本土建筑；法国公司控制殖民地农业和原材料提取物，当地人主要是劳工、工匠和贸易商；展出北非地毯、铜装饰品和手工皮革。",
         "France built pavilions showing the vernacular architecture of Africa, the Near and Far East and the Pacific, and exhibited North African carpets, copperwork and leather.",
         [("thesis", "L192", "中心舞台属于法国，它搭建了一排展厅，展示了生活在非洲、近东、远东以及太平洋国家的人民的本土建筑。")],
         section=CE, sub="theory"),

    card("C3764", "west-africa-pavilion", "building", "西非展厅", "West African pavilion", "L194",
         "强化原始风格的刻板形象：由法国建筑师设计，采用巨大木质结构、挂着笨重茅草；内陈民族手工器物和说明法国文化影响的立体模型；没有非洲人或其他殖民地居民在展场穿欧洲服装。",
         "Reinforcing primitive stereotypes: a huge timber structure hung with thatch by French architects, filled with ethnographic objects and dioramas, with no colonial visitors in European dress.",
         [("structure", "L194", "西非展厅强化了原始风格的刻板形象。展厅由法国建筑师设计，采用巨大的木质结构，挂着笨重的茅草。")],
         section=CE, sub="workshop_building"),

    card("C3765", "colonial-exhibition-poster", "work", "国际殖民地展海报", "Colonial exhibition poster", "L194",
         "艺术家让-维克多·德默尔设计，展现一派效忠法国的殖民地东方景象：戴独特头巾的阿拉伯柏柏尔人、裸露身体的非洲人、戴苦力帽的亚洲人，以及暗示法国在北美探险的美国印第安人。",
         "Designed by Jean-Victor Desmeures: a Berber in a distinctive turban, a naked African, an Asian in a coolie hat and an American Indian, all united in loyalty to France.",
         [("visual_features", "L194", "海报描绘了一个阿拉伯柏柏尔人戴有独特的头巾，一个裸露身体的非洲人，一个戴着苦力帽的亚洲人")],
         section=CE),

    card("C3766", "angkor-wat-replica", "building", "吴哥窑复制品展厅", "Angkor Wat replica", "L196",
         "所有法国殖民地展厅中最令人印象深刻者，由查尔斯和加布里埃尔·布兰奇的“法国建筑公司”建造；有批评家认为它更代表法国人试图恢复的文化，而不那么能代表当代柬埔寨的伟大遗产。",
         "The most impressive colonial pavilion, built by the Blanches' French architecture firm; a critic said it represented a culture France was trying to revive rather than Cambodia's living heritage.",
         [("commissioner", "L196", "在所有法国殖民地展厅中，最令人印象深刻的是柬埔寨吴哥窑的复制品，这是由查尔斯和加布里埃尔·布兰奇的“法国建筑公司”建造的。")],
         section=CE, sub="temple"),

    card("C3767", "colonial-exhibition-propaganda", "concept", "殖民地展的教化宣传", "Civilising propaganda of the colonial exhibition", "L196",
         "展览展示当地建筑、文化以及大量健康和福利改进的统计数据，向法国公众证明殖民地是法国作为帝国和国家的基础；通过乐观图表、立体模型和本地人展示，试图证明法国的文化教化正在发挥作用。",
         "Statistics on health and welfare improvements were meant to prove that France's civilising mission was working and deserved continued public support.",
         [("thesis", "L196", "通过乐观的图表和立体模型，以及本地人的展示，它试图展现法国的文化教化正在发挥作用，应该继续得到法国公众的支持。")],
         section=CE, sub="ideology"),

    card("C3768", "paul-iribe-ch22", "person", "保罗·艾里布（第 22 章）", "Paul Iribe (ch22)", "L200",
         "艺术家和设计师（1883—1935），20 年前曾为保罗·波切利绘制时装；1931 年发表《利润与损失》，提出机器摧毁了法国装饰艺术以及西方文化，对 1919 年包豪斯宣言作出奇怪回应，呼吁回归手工艺。",
         "Artist and designer (1883–1935) who drew fashions for Paul Poiret and in 1931 published Profits and Losses, arguing that the machine had destroyed French decorative art.",
         [("contribution_scope", "L200", "1931年，20年前曾为保罗·波切利绘制时装的艺术家和设计师保罗·艾里布（Paul Iribe, 1883—1935），发表了一篇文章《利润与损失》")],
         section=OC, sub="artist", limits="与既有 paul-iribe 卡为同一人，另立 -ch22 后缀卡。"),

    card("C3769", "profit-and-loss", "publication", "《利润与损失》", "Profits et pertes", "L200",
         "艾里布 1931 年的文章，认为选择在于“标准化和个性化”，批评德国和瑞士对法国装饰艺术的毒害，尤其德意志制造联盟和勒·柯布西耶；观点被法国报纸广泛转载，延缓了法国大批量制造文化的发展。",
         "Iribe's 1931 essay posing the choice between standardisation and individuality and blaming the Werkbund and Le Corbusier; widely reprinted, it slowed the growth of mass-production culture in France.",
         [("contents", "L200", "对他而言，选择在于“标准化和个性化”。")],
         section=OC, sub="monograph"),

    card("C3770", "french-line", "institution", "跨大西洋总公司", "Compagnie Générale Transatlantique", "L202",
         "20 世纪二三十年代装饰艺术的主要赞助者，负责运营法国客轮船队；1855 年以另一个名字创建；总裁约翰·达尔·皮亚斯受 1925 博览会影响，决定造一艘装饰彻底打破历史风格的新船“法兰西”号。",
         "The chief Art Deco patron of the interwar years, operating the French liner fleet; its president John Dal Piaz decided on a ship whose decoration broke entirely with historic styles.",
         [("institution_type", "L202", "20世纪二三十年代装饰艺术的主要赞助者是“跨大西洋总公司”，它负责运营法国的客轮船队。")],
         section=OC, sub="firm"),

    card("C3771", "ile-de-france-ship", "work", "“法兰西”号", "SS Île de France", "L204",
         "1927 年启用；除大量模制玻璃和漆艺家具外还大量使用木板，船舱安装铜床，部分是装饰精巧镶嵌物的木艺双层床；酒吧长 27 英尺，是大西洋航线中最长的；马丁工作室、苏和米尔工作室及鲁尔曼工作室参与装饰，设计服务持续近 30 年。",
         "In service from 1927 with moulded glass, lacquer furniture, timber panelling, copper beds and a 27-foot bar; decorated by the Atelier Martine, Süe et Mare and Ruhlmann's studio over nearly thirty years.",
         [("visual_features", "L204", "“法兰西”号1927年启用。除了大量实用的模制玻璃和漆艺家具，设计师还大量使用木板。")],
         section=OC, sub="vessel"),

    card("C3772", "normandie-ship", "work", "“诺曼底”号", "SS Normandie", "L206",
         "1931 年开始工作，装备配置和室内装饰直到 1935 年年初首航才完成；因美国股市崩盘造成经济困难，跨大西洋总公司不得不要求法国政府出资支持建造。",
         "Begun in 1931 but fully fitted only for her maiden voyage in early 1935; after the crash the company needed French government funding to build her.",
         [("built_when", "L206", "这艘船1931年开始工作，但它的装备配置，包括所有机器和室内装饰直到1935年年初首航才彻底完成。")],
         section=OC, sub="vessel"),

    card("C3773", "vladimir-yourkevitch", "person", "弗拉迪米尔·亚克维奇", "Vladimir Yourkevitch", "L206",
         "俄国移民船舶建筑师（1885—1964），曾设计俄国战舰，以开发现代船体闻名；为“诺曼底”号设计两端狭窄的船体和水下球首，并把所有甲板机械遮蔽起来，实现沿甲板无遮挡的远景。",
         "Russian émigré naval architect (1885–1964) who designed the Normandie's narrow-ended hull and bulbous bow and concealed all deck machinery for unobstructed views.",
         [("contribution_scope", "L206", "诺曼底号在结构上有很多创新，特别是俄国移民船舶建筑师弗拉迪米尔·亚克维奇（Vladimir Yourkevitch, 1885—1964）设计的两端狭窄的船体和水下的球首")],
         section=OC, sub="engineer"),

    card("C3774", "normandie-design-programme", "concept", "“诺曼底”号的装饰设计纲领", "Normandie's decoration programme", "L208",
         "用于豪华旅行，聘请法国顶级装饰艺术风格建筑师和装饰艺术家；政府在室内设计上花费的巨额资金支持聘请了上百名设计师和工艺师，功能上类似罗斯福的“工作项目部”。",
         "For luxury travel it engaged France's top Art Deco architects and decorators; government funding supported over a hundred designers and craftsmen, much like Roosevelt's Works Progress Administration.",
         [("context", "L208", "政府在室内设计上花费的巨额资金支持聘请了上百名设计师和工艺师。这个项目在功能上类似富兰克林·德拉诺·罗斯福的“工作项目部”")],
         section=OC, sub="theory"),

    card("C3775", "roger-henri-expert", "person", "罗杰-亨利·艾斯珀特", "Roger-Henri Expert", "L210",
         "建筑师（1882—1955），设计“诺曼底”号主沙龙，装饰黑色和金色挂毯和尚·杜帕制作的镀银玻璃板；沙龙还展示让·杜南的主题为“游戏和男士娱乐”的镀金和漆艺面板。",
         "Architect (1882–1955) of the Normandie's main salon, with black and gold tapestries, silvered glass panels by Jean Dupas and Dunand's gilded lacquer panels on 'Games and Men's Amusements'.",
         [("representative_works", "L210", "建筑师罗杰-亨利·艾斯珀特（Roger-Henri Expert, 1882—1955）设计了主沙龙，里面装饰着黑色和金色挂毯和尚·杜帕制作的镀银玻璃板（图22.14）。")],
         section=OC, sub="architect"),

    card("C3776", "normandie-dining-room", "work", "“诺曼底”号晚宴厅", "Normandie dining room", "L210",
         "高度等于三层甲板、中间没有干涉阳台的巨大房间；跨大西洋总公司称它比凡尔赛镜厅还要长；由 12 面从内部点亮的巨大玻璃幕墙照明，保持非直射光照，设计源自“法兰西”号。",
         "A hall three decks high without balconies, said to be longer than the Hall of Mirrors at Versailles, lit indirectly by twelve great glass walls lit from within.",
         [("visual_features", "L210", "激动人心的晚宴厅高度等于三层甲板，中间没有干涉的阳台。它只是一个巨大的房间，带给人一种宏伟的感觉。")],
         section=OC, sub="model"),

    card("C3777", "normandie-fate", "event", "“诺曼底”号的结局", "Fate of the Normandie", "L212",
         "为轮船室内设计制定了未来设计都不得不参照的高标准；法国 1940 年沦陷后船泊纽约港被美国海军截获改为运兵舰，改造中着火，救火船灌入的水导致翻船，修复花费过大，1946 年被报废。",
         "It set a benchmark for liner interiors; after France fell in 1940 it was seized in New York and converted to a troopship, caught fire, capsized from firefighting water and was scrapped in 1946.",
         [("result", "L212", "1946年跨大西洋总公司决定报废“诺曼底”号。")],
         section=OC, sub="disaster"),

    card("C3778", "paris-1937-exhibition", "event", "1937 年巴黎国际博览会", "Paris International Exposition, 1937", "L220",
         "计划用一排从现代主义到纪念式古典主义风格的展厅展示国家辉煌；与 1925 年主要来自私人资金不同，因大萧条由政府提供主要经费；大批展厅展示木质和金属制品、家具、瓷器、航空和铁路，并有专门的时装、珠宝和香水展厅。",
         "Planned as a row of pavilions from modernist to monumental classical; unlike 1925 it was mainly state-funded, with pavilions for wood and metalwork, furniture, ceramics, aviation and railways plus fashion, jewellery and perfume.",
         [("context", "L220", "因为大萧条，与1925年博览会主要来自私人资金不同，这次政府提供了展会的主要经费支持。")],
         section=P37, sub="founding"),

    card("C3779", "no-french-industrial-design-pavilion", "concept", "1937 年展缺少工业设计展厅", "No industrial design pavilion in 1937", "L220",
         "SAD 保持展示富裕阶层全比例房屋的传统，UAM 第一次有自己的展厅但内容按成员分别展出、很难创新；尤其缺少一个确认法国工业设计成就的展厅，工业设计理念仍不能进入法国人意识。",
         "The SAD kept its full-scale houses for the wealthy and the UAM showed member by member; above all there was no pavilion for French industrial design, a concept still absent from French consciousness.",
         [("critique", "L220", "尤其是缺少一个展厅确认法国工业的设计成就。尽管家居艺术沙龙成功地宣传了家居中的工业产品，但工业设计的理念仍然不能进入法国人的意识，因此也就没有理由存在一个独立的工业产品展厅。")],
         section=P37, sub="theory"),

    card("C3780", "boris-iofan", "person", "鲍里斯·艾芬", "Boris Iofan", "L222",
         "苏联建筑师（1891—1976），设计 1937 年巴黎展俄罗斯展厅，顶部是拉·穆欣娜的巨型雕塑《工人和集体农场的女孩》。",
         "Soviet architect (1891–1976) of the Russian pavilion at the 1937 Paris fair, topped by Vera Mukhina's giant sculpture Worker and Kolkhoz Woman.",
         [("representative_works", "L222", "俄罗斯展厅由建筑师鲍里斯·艾芬（Boris Iofan, 1891—1976）设计，顶部是拉·穆欣娜（Vera Mukhina）的巨型雕塑《工人和集体农场的女孩》。")],
         section=P37, sub="architect"),

    card("C3781", "albert-speer", "person", "阿尔伯特·斯佩尔", "Albert Speer", "L222",
         "希特勒的首席建筑师，设计 1937 年巴黎展德国展厅：高耸的新古典主义建筑立面，顶部有一只鹰栖息在纳粹“卍”字标志上。",
         "Hitler's chief architect, designer of the German pavilion: a towering neo-classical facade topped by an eagle on the Nazi swastika.",
         [("representative_works", "L222", "而德国展厅由希特勒的首席建筑师阿尔伯特·斯佩尔设计，高耸的新古典主义建筑立面，顶部有一只鹰栖息在纳粹“卍”字标志上，传达了纳粹的理念。")],
         section=P37, sub="architect"),

    card("C3782", "paris-1937-power-confrontation", "concept", "1937 年展的苏德对峙", "Soviet–German confrontation at the 1937 fair", "L222",
         "超过 40 个外国展厅中俄国和德国最引人注意且不吉利地面对面；这种权力观念的象征性对峙很大程度上预示了欧洲不久的未来，尽管法国政府的建造计划让每个人都相信另一面；1939 年 3 月德国入侵捷克斯洛伐克，9 月二战爆发。",
         "Among over forty foreign pavilions the Soviet and German ones faced each other ominously, prefiguring Europe's future; Germany invaded Czechoslovakia in March 1939 and war broke out in September.",
         [("context", "L222", "这种权力观念的象征性的对峙很大程度上预示了欧洲不久的未来，尽管法国政府野心勃勃的建造计划和乐观的展览让每个人都相信另一面。")],
         section=P37, sub="ideology"),
]
