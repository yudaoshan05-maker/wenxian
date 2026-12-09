# -*- coding: utf-8 -*-
"""ch32 第 16 批：一战后贝扎雷、早期工业与斯泰因公司（L385—L407）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "近东中东·巴勒斯坦工业起步"

ITEMS = [
    card("C9744", "bezalel-closed-1929", "event", "贝扎雷学校1929年关闭", "Closure of Bezalel in 1929", "L385",
         "一战后贝扎雷陷入困境，勉强维持后于1929年关闭。",
         "Bezalel struggled after WWI and closed in 1929.",
         [("date", "L385", "第一次世界大战后，贝扎雷学校遭遇了困境，勉强维持了一段时间后于1929年关闭。")],
         section=PS),

    card("C9745", "schatz-trades-article-1921", "concept", "斯科特斯1921年贸易文章", "Schatz's 1921 article on trades", "L387",
         "描述约30种可在巴勒斯坦发展的贸易，主张培养大师级工匠而非工业化生产。",
         "Schatz listed 30 trades and favored master craftsmen over industrial production.",
         [("thesis", "L387", "1921年，斯科特斯（Schatz）发表了一篇重要文章，文中描述了约30种可以在巴勒斯坦发展起来的贸易。"),
          ("context", "L387", "在文章的引言中，斯科特斯（Schatz）讨论了关于工业发展的不同选择，包括家庭手工业、工业化生产和大师级工匠的培养。"),
          ("critique", "L387", "类似于威廉·莫里斯（William Morris）的观念，斯科特斯（Schatz）对工业化生产并不抱积极态度，因而建议发展大师级工匠作为犹太地区最可行的经济战略。")],
         section=PS),

    card("C9746", "schatz-craft-taxonomy", "concept", "斯科特斯的手工艺分类", "Schatz's craft taxonomy", "L389",
         "详列金银丝、地毯、木雕等多种手工艺，重点面向游客与出口。",
         "Schatz detailed many crafts, focusing on tourist and export goods.",
         [("constitutive_terms", "L389", "金银丝工艺、地毯编织、木雕、镶嵌技术、刺绣、藤制家具、玻璃制品和皮革制品"),
          ("critique", "L389", "他分析了每一种工艺的市场，然而他仍然将重点放在了针对旅游者和在国外出售的专门产品上，没有过多关注当地生活的日常用品。")],
         section=PS),

    card("C9747", "schatz-industrial-shift", "concept", "斯科特斯转向工业化", "Schatz's shift toward industrialization", "L391",
         "对贝扎雷兴趣减弱，转而支持特拉维夫工业化；未能提供可持续财政政策。",
         "Schatz turned to Tel Aviv industrialization but failed to fund Bezalel sustainably.",
         [("thesis", "L391", "20世纪20年代早期，在犹太复国主义运动期间，斯科特斯（Schatz）对贝扎雷的兴趣逐渐减弱，转而支持特拉维夫（Tel Aviv）更多的工业化举措。"),
          ("context", "L391", "斯科特斯将希望寄托于1926年纽约的贝扎雷产品的大型展会上，但是由于展会没有筹到足够的资金来维持学校的运行，经过几年的艰难维系，贝扎雷被迫关闭。"),
          ("critique", "L391", "斯科特斯没能为贝扎雷提供可行的财政政策，一部分原因在于他更关心的是在犹太人的土地上建立一个可以实现传统手工艺社会理想愿景的学校，而不是一所能服务于现实需要的可持续发展的工艺美术学校。")],
         section=PS),

    card("C9748", "palestine-agricultural-industry", "concept", "巴勒斯坦早期工业在农业领域", "Early Palestinian industry in agriculture", "L395",
         "与欧洲城市工业革命不同，巴勒斯坦早期工业发展发生于农业领域。",
         "Unlike Europe's urban industrial revolution, early Palestinian industry grew in agriculture.",
         [("thesis", "L395", "与发端于城市、在消费品生产的驱使下产生的欧洲工业革命不同，巴勒斯坦的早期工业发展发生于农业领域。"),
          ("context", "L395", "参与其中的分别有美国农民、1868年建立第一个殖民地的德国圣殿骑士（the German Templars）以及继圣殿骑士到来10年后开始在这里发展农业的犹太人。")],
         section=PS),

    card("C9749", "templer-farm-machinery", "concept", "圣殿骑士引进农业机械", "Templers introducing farm machinery", "L397",
         "圣殿骑士带来收割机、打谷机、铁耙等，但机械不服水土且缺乏维修技工。",
         "Templers brought harvesters and harrows, but machines ill-suited local conditions.",
         [("thesis", "L397", "圣殿骑士带来了收割机、打谷机、轻重型铁耙，包括马力铁耙和之后的蒸汽动力铁耙。"),
          ("context", "L397", "另外，他们还引进了长柄大镰刀、收割机、电钻和割草机。"),
          ("critique", "L397", "这些被引进的机械工具并不适合当地的实际情况而屡遭挫折，由于本地几乎没有精通维修这些机器的技工，也造成了一些实际问题。")],
         section=PS),

    card("C9750", "miqwe-ysrael-agricultural-school", "institution", "以色列犹太农业学校", "Miqwe Ysrael agricultural school", "L397",
         "以现代机器发展农业科技，但多数犹太农民无力购买昂贵机器。",
         "The school advanced farm technology while most Jewish farmers could not afford machines.",
         [("official_name", "L397", "位于以色列（Miqwe Ysrael）的犹太农业学校"),
          ("context", "L397", "通过现代化的机器发展了农业科技，但是大部分犹太农民仍然使用简单的农具，因为他们无力购买那些昂贵的机器。")],
         section=PS),

    card("C9751", "arab-traditional-farming", "concept", "阿拉伯人的传统农作", "Arab traditional farming", "L399",
         "农业机械主要为德国与犹太农民使用，阿拉伯人仍偏传统方式。",
         "Machinery served German and Jewish farmers; Arabs kept traditional methods.",
         [("thesis", "L399", "农业机械主要由德国农民和犹太农民使用，而阿拉伯人的农作方式仍然更偏向于传统的方式。"),
          ("context", "L399", "托马斯·莱维（Thomas Levy）认为阿拉伯企业家一般不会投资农业科技，因为他们对此知之甚少，而在自己更为熟悉的经济领域活动比较自如。")],
         section=PS),

    card("C9752", "irrigation-drilling-system", "concept", "钻井灌溉系统", "Irrigation drilling system", "L401",
         "钻井取水取代畜力抽水，19世纪80年代成立两家公司引进并改造灌溉装备。",
         "Drilling replaced animal-driven wheels; two firms imported and adapted irrigation gear.",
         [("thesis", "L401", "提高灌溉最为重要的就是钻井取水系统。"),
          ("evolution", "L401", "最初，主要由蓄力带动抽水轮子，不过很快被从欧洲引进的石油和煤炭天然气发动机取代。"),
          ("context", "L401", "19世纪80年代，当地成立了两家公司从事引进必要的灌溉系统装备，对其进行组装和改造后在当地使用，同时囤积必要配件，承担维修工作。")],
         section=PS),

    card("C9753", "wagner-brothers", "institution", "瓦格纳兄弟公司", "Wagner Brothers", "L401",
         "由圣殿骑士家庭建立的灌溉设备公司，位于雅法门。",
         "A Templer-family firm supplying irrigation equipment at Jaffa Gate.",
         [("official_name", "L401", "一个是由圣殿骑士家庭建立的瓦格纳兄弟公司（Wagner Brothers）")],
         section=PS),

    card("C9754", "stein-company", "institution", "斯泰因公司", "L. Stein and Company", "L401",
         "犹太人斯泰因创办的灌溉设备公司，位于雅法门，推动地区工业中心形成。",
         "A Jewish irrigation firm at Jaffa Gate that helped build an industrial center.",
         [("official_name", "L401", "另一个是犹太人斯泰因（Leo Stein，生卒不详）的斯泰因公司（L. Stein and Company）"),
          ("location", "L401", "两家公司均位于雅法门，靠近特拉维夫市的未来城市"),
          ("contribution_scope", "L401", "都在将该地区建设成为工业发展中心的过程中起到了重要作用。")],
         section=PS),

    card("C9755", "stein-workshop-metalwork", "concept", "斯泰因作坊的金属加工", "Stein workshop metalwork", "L403",
         "从维修进口器材逐步转为生产磨粉机、粮筒仓底座等金属部件。",
         "Stein's shop shifted from repair to making mills and metal parts.",
         [("thesis", "L403", "起初，斯泰因（Stein）的作坊制造金属工具、维修器材，并为手推车和货车制造轴承和轮缘。"),
          ("evolution", "L403", "斯泰因逐渐将自己的作坊从维修进口器材转变成生产各式金属部件，例如磨粉机和粮筒仓的底座等。"),
          ("result", "L403", "最后，他的公司可以制造除了发动机以外的完整的磨粉机。"),
          ("context", "L403", "这种发展模式反映了在类似中国等其他国家，大工厂的机械化生产是从建立最初的专门维修器材的小作坊发展而来的。")],
         section=PS),

    card("C9756", "metal-barrel-and-press", "concept", "金属木桶与铁制压榨机", "Metal barrels and iron presses", "L403",
         "雅法门铁匠设计金属木桶替代木桶，机械压榨机取代木制压榨机创造商机。",
         "Jaffa Gate smiths designed metal barrels; iron presses opened new business.",
         [("thesis", "L403", "雅法门的两名铁匠设计制造了金属木桶，用来替代之前用于灌溉系统的木桶，斯泰因也效仿了这一做法。"),
          ("context", "L403", "制造金属木桶需要在作坊增设锻造车间，木质螺旋压榨机被机械化铁制压榨机取代用来压榨橄榄油，同样创造了新的商机。")],
         section=PS),

    card("C9757", "stein-factory-scale", "event", "斯泰因工厂规模与关闭", "Stein factory scale and closure", "L405",
         "1908年有150名员工，一战中发明木炭设备，战后衰落并于1935年关闭。",
         "The factory had 150 workers in 1908 but closed in 1935 after postwar decline.",
         [("date", "L405", "到1908年，斯泰因的工厂拥有150名员工。"),
          ("cause", "L405", "由于不断增加的竞争和管理以及财务问题，斯泰因公司（L. Stein & Co.）发展势头随之减弱。"),
          ("context", "L405", "在第一次世界大战期间，斯泰因发明了可以将小木料转换为木炭的设备，推进了蒸汽发动机的使用。"),
          ("result", "L405", "斯泰因于1926年去世，接管其公司的银行没能继续经营下去，而于1935年关闭。")],
         section=PS),

    card("C9758", "jewish-immigration-wave", "event", "两次大战间犹太移民潮", "Interwar Jewish immigration wave", "L407",
         "大批犹太人因逃避纳粹移入巴勒斯坦，推动工业继续发展。",
         "Jewish refugees fleeing Nazis swelled Palestine and drove industrial growth.",
         [("cause", "L407", "两次世界大战期间，大批犹太人移民来到巴勒斯坦，使犹太人的数量激增，其中大多是在1933年希特勒上台之后，为了逃避纳粹而来到这里的。"),
          ("result", "L407", "随着一波又一波的移民潮，工业继续发展。"),
          ("context", "L407", "许多人定居在了特拉维夫市的新市区中心。")],
         section=PS),

    card("C9759", "tel-aviv-founding", "event", "特拉维夫建城", "Founding of Tel Aviv", "L407",
         "1909年建立、1921年正式宣布为城镇，1933年前为工业中心，后让位于海法。",
         "Founded 1909 and declared a town in 1921, Tel Aviv led industry until Haifa overtook it.",
         [("cause", "L407", "特拉维夫这个名字来自西奥多·赫茨尔（Theodore Herzl）的著作《古老的新国家》（The Old-New Land）中的希伯来语标题。"),
          ("date", "L407", "特拉维夫于1909年建立，托管政府于1921年正式宣布其为城镇。"),
          ("result", "L407", "在1933年以前，这里是工业发展的主要中心城市，之后因新的港口建设完成，海法（Haifa）成为新的中心。")],
         section=PS),
]
