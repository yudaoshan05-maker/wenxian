# -*- coding: utf-8 -*-
"""第 28 章 · 第 38 批：纽约世博会 1939—1940（L682—L719）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

FAIR = "美国·世界博览会"

ITEMS = [
    card("C8552", "fair-theme-building-tomorrow", "concept", "「建造明日世界」主题的确立", "the shift to 'Building the World of Tomorrow'", "L684",
         "纽约世博会原拟纪念华盛顿就任首任总统 150 周年，但设计委员会把重点移向未来、定题「建造明日世界」；关键人物是工业设计师提革，他既影响场地布局，其事务所又设计了多家公司展厅。",
         "How the New York fair turned to the future.",
         [("thesis", "L684", "但设计委员会，这个代替规划“世纪进程展”的建设委员会的组织，将重点移向未来，把主题定为“建造明日世界”"),
          ("context", "L684", "做出这项决定的核心人物是设计委员会成员之一的工业设计师沃尔特·道文·提革")],
         section=FAIR),

    card("C8553", "designers-take-over-the-fair", "concept", "工业设计师主导世博会", "industrial designers in charge", "L684",
         "如果说建筑师决定了世纪进程展的外观与内容，纽约世博会则由工业设计师承担这一职能：他们不仅做大量公司展示，还设计了制造、销售、运输、传播、食品等多数主题区的核心展区。",
         "Industrial designers replace architects at the New York fair.",
         [("thesis", "L684", "如果说建筑师在“世纪成就展”的外观和内容上起到了决定性的作用，那么纽约世博会则由工业设计师承担了这样的职能"),
          ("constitutive_terms", "L684", "这些展区包括制造、销售、运输、传播和食品")],
         section=FAIR),

    card("C8554", "trylon-perisphere", "building", "三角塔与球体", "Trylon and Perisphere", "L686",
         "纽约世博会的中心标志建筑：三角塔为三边针形、自地面收聚至 700 英尺高的一点，旁附巨大球体，即德雷夫斯设计、容纳主题展的「演示厅」；观众乘自动扶梯入球，出球过桥回塔，再沿「螺旋坡路」下行。",
         "The Trylon and Perisphere, the fair's symbol.",
         [("building_type", "L686", "纽约世博会的中心标志建筑物——“三角塔和球体”由华莱士·K.哈里森（Wallace K. Harrison, 1895—1981）和安德烈·富尤（André Fouilhoux, 1879—1945）的建筑事务所设计"),
          ("plan", "L686", "为了观看展览，观众通过自动扶梯进入球体，退出时经过一座桥，将他们带回三角塔，再从三角塔沿着一个巨大的叫作“螺旋坡路”的弧形斜坡下来"),
          ("scale", "L686", "三角塔是一座巨大的三边的针形建筑物，从地面向上聚集在700英尺高的一点")],
         section=FAIR),

    card("C8555", "wallace-k-harrison", "person", "华莱士·K.哈里森", "Wallace K. Harrison", "L686",
         "美国建筑师（1895—1981），与富尤的事务所共同设计纽约世博会的三角塔与球体。",
         "Wallace K. Harrison, co-designer of the Trylon.",
         [("birth_death", "L686", "华莱士·K.哈里森（Wallace K. Harrison, 1895—1981）"),
          ("contribution_scope", "L686", "安德烈·富尤（André Fouilhoux, 1879—1945）的建筑事务所设计")],
         section=FAIR),

    card("C8556", "andre-fouilhoux", "person", "安德烈·富尤", "André Fouilhoux", "L686",
         "建筑师（1879—1945），与哈里森的事务所共同设计纽约世博会的三角塔与球体。",
         "André Fouilhoux, co-designer of the Trylon.",
         [("birth_death", "L686", "安德烈·富尤（André Fouilhoux, 1879—1945）")],
         section=FAIR),

    card("C8557", "democracity", "work", "民主城（演示厅）", "Democracity", "L688",
         "德雷夫斯为球体「演示厅」所作的巨型城市立体模型，展示未来 100 年的城市生活；以旋转舞台与大胆灯光结合音乐叙事，用沉浸氛围传达情感体验，是他舞台设计经验向展览的转化。",
         "Dreyfuss's Democracity inside the Perisphere.",
         [("title_original", "L688", "“演示厅”是一座巨大的城市立体模型，展示了未来100年的城市生活"),
          ("creator", "L686", "它是亨利·德雷夫斯设计的“演示厅”，容纳了世博会的主要主题展览"),
          ("visual_features", "L693", "舞台设计的知识，将旋转舞台和大胆的灯光结合起来，还加入了精彩的音乐和叙事，通过整体氛围的沉浸，传达出一种情感体验")],
         section=FAIR),

    card("C8558", "democracity-planning-sources", "concept", "民主城的规划思想来源", "the planning sources behind Democracity", "L693",
         "德雷夫斯从当下与过去的城市规划理论取材，如霍华德在密集住区之间设环形绿地的辐射状花园城市构想；米克尔指出其设计基于一种静态秩序、象征控制下的景象，但它刻意避免高技术未来城，转而强调现在与未来的连续性，以便公司参展者说服公众。",
         "The planning ideas behind Democracity.",
         [("context", "L693", "他从现在和过去的城市规划理论中吸收概念，例如19世纪后期英国城市规划设计师埃比尼泽·霍华德（Ebenezer Howard）提出的，在密集的居住区之间，设置带有环形绿地的辐射状的城市花园"),
          ("critique", "L693", "演示厅的设计基于一种静态的设计，象征了控制秩序下的景象"),
          ("thesis", "L693", "他提出了一种在现在与未来之间的连续性")],
         section=FAIR),

    card("C8559", "rocketport", "work", "火箭港", "Rocketport", "L695",
         "罗维为纽约世博会交通展区所作的方案：不处理汽车、公交与铁路如何接入高效国家交通系统，而是设想未来火箭把乘客迅速从一个大洲送到另一个大洲的「火箭港」。",
         "Loewy's Rocketport for the transport zone.",
         [("title_original", "L695", "而是创造了一个“火箭港”（Rocketport），精彩地展现了在未来的世界，火箭如何将乘客迅速地从一个大洲带到另一个大洲"),
          ("creator", "L695", "对于备受关注的交通展区，雷蒙德·罗维采用了其他方式")],
         section=FAIR),

    card("C8560", "russel-wright-food-exhibit", "work", "赖特的食品展区", "Russell Wright's food exhibit", "L695",
         "拉塞尔·赖特在食品展区设计的展位，以戏剧化手段解释 1879 年以来食品种植、加工与销售的过程；高潮是一个带窗的巨大卵形造型，窗内可见超现实主义式排列的鳄梨、飞行的龙虾等场面。",
         "Russell Wright's theatrical food exhibit.",
         [("title_original", "L695", "在食品展区，拉塞尔·赖特设计了一个展位，用娱乐性的戏剧手段解释1879年以来食品种植、加工和销售的过程"),
          ("visual_features", "L695", "它的最高潮是一个巨大的带窗户的卵形造型，通过窗户，参观者能看到超现实主义风格的宝石迷阵排列的鳄梨、飞行的龙虾和其他一些精彩场面的展示")],
         section=FAIR),

    card("C8561", "teague-corporate-pavilions", "concept", "提革的公司展厅群", "Teague's corporate pavilions", "L697",
         "提革未做主题区的重要展区，却设计了比任何设计师都多的公司展厅，客户含国家现金出纳机公司、杜邦、福特、爱迪生联合电气、柯达、A.B.迪克与美国钢铁；其成功本身即证明「渗透情感的展览是有价值的销售工具」。",
         "Teague's many corporate pavilions at the New York fair.",
         [("thesis", "L697", "这个博览会事实上正有力地证明了提革的观念，即渗透情感的展览是有价值的销售工具，值得投入成本"),
          ("constitutive_terms", "L697", "他还为其他一些客户设计了展位，包括杜邦、福特、爱迪生联合电气公司、柯达、A.B.迪克和美国钢铁")],
         section=FAIR),

    card("C8562", "cash-register-tower", "work", "国家现金出纳机公司展塔", "the NCR cash register tower", "L697",
         "提革为国家现金出纳机公司设计的巨型现金出纳机，能报出观众号码并高亮显示，成为纽约世博会的重要标志之一。",
         "Teague's giant cash register for NCR.",
         [("title_original", "L697", "他为国家现金出纳机公司设计了一个巨大的现金出纳机，能拨打观众号码，并突出地展示出来，成为了博览会重要的标志之一")],
         section=FAIR),

    card("C8563", "city-of-light", "work", "灯光之城", "City of Light", "L697",
         "提革为爱迪生联合电气公司设计的展区，内含比三层楼还高的纽约微缩模型，以灯光、音效与旁白戏剧化呈现电、燃气与蒸汽在城市生活中的功能。",
         "Teague's City of Light for Con Edison.",
         [("title_original", "L697", "提革为爱迪生联合电气公司设计了“灯光之城”，其中有一个纽约的微缩模型，它不仅仅是一个城市街区，比三层楼的建筑还要高"),
          ("what_it_encodes", "L697", "通过灯光、音效以及声音叙述，它以戏剧化的方式展示了电、燃气和蒸汽在城市生活中的功能")],
         section=FAIR),

    card("C8564", "ford-cycle-of-production", "work", "福特生产周期", "Ford Cycle of Production", "L697",
         "提革为福特在纽约世博会设计的豪华展区，超越其 1933 年福特展厅：巨大转盘载 80 余件展品，呈现从原料到成车的全过程，与红河工厂的流程同构；并加设「明日之路」，观众乘车绕馆观看未来超级高速公路壁画。",
         "Ford's Cycle of Production, staged by Teague.",
         [("title_original", "L697", "这个叫作“福特生产周期”的展区有一个巨大的转盘，上面有超过80个展品，展示了从原料到成品车的全过程"),
          ("evolution", "L697", "提革还增加了“明日之路”，参观者被引导坐上汽车环绕整个展馆，经过并欣赏描绘未来超级高速公路的壁画")],
         section=FAIR),

    card("C8565", "futurama", "work", "未来世界", "Futurama", "L699",
         "贝尔·盖迪斯为通用汽车设计的展区，被视为纯剧场：核心是描绘 1960 年未来城市的微缩景观，含 50 万件缩微建筑与 5 万辆汽车，观众乘移动座椅穿越微缩美国。它以勒·柯布西耶 1922 年「当代城市」为蓝本，主题不是新车而是「不断增加的高速公路」这一基础设施。",
         "Futurama, Bel Geddes's GM exhibit.",
         [("title_original", "L699", "但它们无法和诺曼·贝尔·盖迪斯为通用汽车精心设计的“未来世界”相提并论"),
          ("visual_features", "L712", "“未来世界”拥有50万个缩小比例的建筑物和5万辆汽车，是那时曾有过的最大的微缩景观"),
          ("what_it_encodes", "L699", "主题选择的不是最新的汽车或高效的生产流程，而是基础设施，即“不断增加的高速公路”，在未来需要它支持一个日趋依赖汽车的社会")],
         section=FAIR),

    card("C8566", "futurama-as-theatre", "concept", "「未来世界」的剧场性", "Futurama as pure theatre", "L701",
         "「未来世界」把所有舞台与灯光技术用到极致，正因如此，贝尔·盖迪斯才是 20—30 年代初美国最重要的剧场舞台设计师；其未来城市大量借用柯布西耶「当代城市」的构想，移动座椅带观众穿过含农场、山脉与 14 道高速公路的微缩美国园林。",
         "The theatrical machinery of Futurama.",
         [("thesis", "L701", "“未来世界”是纯粹的剧场，它将所有舞台和灯光技术运用其中，使贝尔·盖迪斯成为20世纪20年代和30年代初期美国最重要的剧场舞台设计师"),
          ("context", "L712", "移动座椅带着观众穿过一个大型的微缩美国园林，里面包含农场和山脉以及一条14道的高速公路")],
         section=FAIR),

    card("C8567", "highway-as-infrastructure", "concept", "高速公路作为基础设施主题", "the highway as infrastructure", "L712",
         "通用汽车不选最新车型或高效流程，而把主题定为不断增加的高速公路：在「未来世界」中，政府投资建设的清洁、现代、高质量公路被呈现为国家基础设施的核心要素，并将受到热烈欢迎。",
         "Why GM chose highways rather than cars.",
         [("thesis", "L712", "在“未来世界”，政府投资建造的清洁、现代、高质量的高速公路，作为国家基础设施的核心要素会受到热烈欢迎"),
          ("context", "L712", "对通用汽车而言，它的准确性比起作为公认的未来景观的象征而言，并不那么重要")],
         section=FAIR),

    card("C8568", "fair-foreign-pavilions", "concept", "纽约世博会的外国展区", "the foreign pavilions", "L714",
         "各国展区都占据突出位置展示经济、社会或文化成就：巴西馆为科斯塔与尼迈耶的现代建筑，芬兰馆由阿尔托夫妇展示自然资源作为设计资源的潜力，意大利法西斯政权展出纪念性建筑与墨索里尼巨像，日本以古代神社为原型掩饰帝国野心，苏联馆在德苏互不侵犯条约签订后被拆除。",
         "How nations presented themselves at the fair.",
         [("thesis", "L714", "博览会也为其他国家设置了专门的展区，它们都选择突出的位置展示经济、社会或文化成就"),
          ("context", "L714", "为了隐藏任何帝国野心，日本展厅的设计基于古代神社")],
         section=FAIR),

    card("C8569", "brazil-pavilion-1939", "building", "巴西馆（1939）", "Brazilian pavilion, 1939", "L714",
         "纽约世博会的巴西展馆，由科斯塔与尼迈耶设计，属现代建筑；二人于 50 年代又设计了巴西新首都巴西利亚。",
         "The Brazilian pavilion by Costa and Niemeyer.",
         [("building_type", "L714", "此外，巴西建造了由卢希奥·考斯塔（Lucio Costa）和奥斯卡·尼迈耶（Oscar Niemeyer）设计的现代建筑"),
          ("commissioner", "L714", "他们两位在20世纪50年代曾设计了巴西的新首都“巴西利亚”")],
         section=FAIR),

    card("C8570", "japan-pavilion-1939", "building", "日本馆（1939）", "Japanese pavilion, 1939", "L714",
         "日本在侵华、扶植伪满傀儡政权的背景下所建的展馆，设计以古代神社为原型，意在掩饰其帝国野心。",
         "The Japanese pavilion, built on the model of an ancient shrine.",
         [("building_type", "L714", "日本那时正在侵略中国，成立了伪满傀儡政府，为了隐藏任何帝国野心，日本展厅的设计基于古代神社")],
         section=FAIR),

    card("C8571", "ussr-pavilion-1939", "building", "苏联馆（1939）", "Soviet pavilion, 1939", "L714",
         "苏联展馆，形制接近其 1937 年巴黎世博会的展馆；世博会第二年斯大林与希特勒签订德苏互不侵犯协议后，该馆被拆除。",
         "The Soviet pavilion, dismantled after the Nazi-Soviet pact.",
         [("building_type", "L714", "俄国的展厅非常接近他们在1937年巴黎世博会上修建的展厅"),
          ("current_state", "L714", "但世博会第二年，斯大林和希特勒签订了德国-苏联互不侵犯协议后展厅被拆除")],
         section=FAIR),

    card("C8572", "fair-salesmanship", "concept", "美国展厅的销售取向", "the salesmanship of the American pavilions", "L719",
         "与各国展区相比，美国工业设计师设计的展厅极重销售与市场策略，而这一事实被公司客户许诺的灿烂未来所掩盖；与世纪进程展一样，纽约世博会的目的是提振国家精神、传达对未来的乐观。",
         "The sales-driven American pavilions.",
         [("thesis", "L719", "与这些国家的展览相比，美国工业设计师设计的展厅非常注重销售和市场策略，虽然这个事实被掩盖在他们的公司客户可能带来的灿烂未来的华丽辞藻之下"),
          ("context", "L719", "和“世纪进程展”一样，纽约世博会的目的是提升国家精神，传达对未来的乐观情绪")],
         section=FAIR),

    card("C8573", "fair-purpose-undone", "concept", "世博会目的的落空", "the fair's purpose undone", "L719",
         "第二年博览会的财务困难与欧亚战事破坏了提振士气、传达乐观的目的；世博会结束不久美国即卷入冲突，罗斯福团队转向军工生产，战后广告公司才重新激发消费冲动。",
         "How financial trouble and war undid the fair's purpose.",
         [("thesis", "L719", "然而，第二年博览会的财务困难和欧洲与亚洲的战争破坏了这一目的"),
          ("result", "L719", "世博会结束不久后，美国卷入了冲突，迫使罗斯福的管理团队侧重于战争物资而不是消费品的生产")],
         section=FAIR),
]
