# -*- coding: utf-8 -*-
"""第 22 章 · 第 3 批：火车、汽车和飞机（L138—L182）。"""
import _chapter_util as U
U.CHAPTER = "ch22"; U.CHAPTER_ZH = "法国"; U.VERSION = "1.3.18"
from _chapter_util import card

TR = "火车、汽车和飞机"
ITEMS = [
    card("C3728", "raoul-dautry", "person", "拉乌尔·多特里", "Raoul Dautry", "L140",
         "火车工程师（1880—1951），20 年代后期为法国国家铁路做火车设计；1926 年委托亨利·帕孔监督机车、客车车厢及许多火车站的设计。",
         "Railway engineer (1880–1951) who designed trains for the French national railway and in 1926 commissioned Henri Pacon to oversee locomotives, carriages and stations.",
         [("contribution_scope", "L140", "两次世界大战之间，法国少有的复杂设计项目之一是拉乌尔·多特里（Raoul Dautry, 1880—1951）在20世纪20年代后期为法国国家铁路所做的火车设计。")],
         section=TR, sub="engineer"),

    card("C3729", "henri-pacon", "person", "亨利·帕孔", "Henri Pacon", "L142",
         "建筑师和设计师（1882—1946），为铁路工人设计低成本住宅及巴黎、勒阿弗尔、沙特尔的一些火车站，用钢筋混凝土并剥去古典外衣赋予现代外观；作用类似英国弗兰克·皮克之于伦敦地铁。",
         "Architect and designer (1882–1946) of low-cost railway housing and stations, modernised with reinforced concrete; his role paralleled Frank Pick's on the London Underground.",
         [("contribution_scope", "L142", "多特里和帕孔在法国铁路中起到的作用类似英国的弗兰克·皮克之于伦敦地铁。")],
         section=TR, sub="architect"),

    card("C3730", "241-101-etat-train", "work", "241-101 Etat 火车", "241-101 État locomotive", "L140",
         "帕孔重新设计的 1931—1932 年火车，成为法国火车的模板；与诺曼·贝尔·盖迪斯一年后《地平线》中提出的火车相比，大大缺乏流线型。",
         "Pacon's 1931–1932 redesign became the template for French trains, though far less streamlined than Norman Bel Geddes's train in Horizon.",
         [("visual_features", "L140", "帕孔重新设计了1931年到1932年的241-101 Etat火车，它成为法国火车的模板")],
         section=TR, sub="machine"),

    card("C3731", "railway-poster-campaign", "concept", "法国铁路海报宣传", "French railway poster campaign", "L140",
         "多特里和帕孔聘请卡桑德拉、皮埃尔·菲克斯-马尔索和 J.P.朱诺宣传铁路；卡桑德拉的《北线快车》《北部之星》《蓝鸟》等经典海报起到核心作用。",
         "Dautry and Pacon hired Cassandre, Pierre Fix-Masseau and J. P. Junot to publicise the railways; Cassandre's Nord Express, Étoile du Nord and Blue Bird posters were central.",
         [("thesis", "L140", "他们努力的成果的一部分是一套复杂的铁路设计策略，多特里和帕孔聘请了知名海报设计师A.M.卡桑德拉、皮埃尔·菲克斯-马尔索（Pierre Fix-Masseau, 1869—1967）和J.P.朱诺（生卒不详）宣传铁路。")],
         section=TR, sub="theory"),

    card("C3732", "peugeot", "institution", "标致公司", "Peugeot", "L144",
         "早期以五金产品生意成功，制造咖啡研磨机、伞架和自行车；1889 年世博会推出蒸汽三轮交通工具后转向戴姆勒内燃机，1900 年成为法国领先的汽车制造商。",
         "Originally successful in hardware — coffee mills, umbrella stands, bicycles — it turned to Daimler engines after an 1889 steam tricycle and by 1900 led French car making.",
         [("institution_type", "L144", "早在标致公司在1889年世博会上推出了与早期法国汽车设计师里昂·塞波莱（Léon Serpollet, 1858—1907）相关的蒸汽三轮交通工具之前，这家公司就已经在五金产品生意上获得成功")],
         section=TR, sub="firm"),

    card("C3733", "armand-peugeot-ch22", "person", "阿尔芒·标致（第 22 章）", "Armand Peugeot (ch22)", "L144",
         "1889 年博览会之后积极转向戴姆勒内燃机的制造。",
         "After the 1889 exposition he turned decisively to Daimler internal-combustion engines.",
         [("contribution_scope", "L144", "1889年博览会之后，阿尔芒·标致积极转向戴姆勒内燃机的制造，1900年标致公司已经成为法国领先的汽车制造商。")],
         section=TR, sub="merchant", limits="与既有 armand-peugeot 卡为同一人，另立 -ch22 后缀卡。"),

    card("C3734", "ettore-bugatti-ch22", "person", "埃托雷·布加蒂（第 22 章）", "Ettore Bugatti (ch22)", "L144",
         "意大利设计师（1881—1947），标致最早聘请的外部设计师之一；其“宝贝”汽车第一版 1905 年完成，为小型两座车，帆布顶棚配优雅弧线车身。",
         "Italian designer (1881–1947), among the first outside designers Peugeot employed; his first Bébé of 1905 was a small two-seater with canvas roof and curved body.",
         [("representative_works", "L144", "其中意大利的埃托雷·布加蒂（Ettore Bugatti, 1881—1947）是最早的设计师之一。布加蒂的设计的“宝贝”汽车的第一版在1905年完成。")],
         section=TR, sub="engineer", limits="与既有 ettore-bugatti 卡为同一人，另立 -ch22 后缀卡。"),

    card("C3735", "bugatti-bebe", "work", "标致“宝贝”", "Peugeot Bébé", "L144",
         "一战后推出的下一代几年中共生产 10 万辆；意义更在于前轮刹车和六缸发动机，而不是稳重的车身设计。",
         "The postwar generation reached 100,000 units; its significance lay in front-wheel brakes and a six-cylinder engine rather than its sedate body.",
         [("visual_features", "L144", "第一次世界大战后，标致公司推出“宝贝”的下一代，在之后的几年中一共生产了10万辆。")],
         section=TR, sub="machine"),

    card("C3736", "peugeot-eclipse-401", "work", "标致“日食 401”", "Peugeot 401 Éclipse", "L146",
         "1934 年推出，标致以更有活力的车身设计引导法国汽车产业的突破；车身由普尔图公司首席设计师马塞尔·普尔图设计，具世界第一款可伸缩硬质顶棚。",
         "The 1934 breakthrough model, bodied by Marcel Pourtout with the world's first retractable hard top.",
         [("visual_features", "L146", "“日食401”的车身由法国定制车厂普尔图公司的首席设计师马塞尔·普尔图（Marcel Pourtout, 1894—1979）设计，具有世界第一款可伸缩的硬质顶棚")],
         section=TR, sub="machine"),

    card("C3737", "georges-paulin", "person", "乔治·波林", "Georges Paulin", "L146",
         "牙科技师（1902—1942），1932 年获得可伸缩顶棚专利；“日食”成功后与普尔图参军，1934—1938 年为不同汽车公司创造一系列交通工具。",
         "Dental technician (1902–1942) who patented the retractable roof in 1932 and with Pourtout created far-reaching bodies from 1934 to 1938.",
         [("contribution_scope", "L146", "这个顶棚由一位牙科技师乔治·波林（Georges Paulin, 1902—1942）发明，1932年获得专利。")],
         section=TR, sub="inventor"),

    card("C3738", "joseph-figoni", "person", "约瑟夫·菲戈尼", "Joseph Figoni", "L146",
         "车身制造商（1894—不详），生于意大利、童年移居法国；以弧形背部尾翼、装饰性镀铬格栅、低挡风玻璃和优雅仪表盘闻名，被誉为“最伟大的汽车造型师”。",
         "Body builder (1894–unknown) born in Italy who moved to France as a child, famed for sweeping forms, chrome grilles and low windscreens.",
         [("contribution_scope", "L146", "另一家著名车身制造商是约瑟夫·菲戈尼（Joseph Figoni, 1894—不详），他出生于意大利，但在他童年时全家移居法国。")],
         section=TR, sub="craftsman"),

    card("C3739", "peugeot-402", "work", "标致 402", "Peugeot 402", "L154",
         "1935 年标致第一款空气动力学车身设计，设计师之一是亨利·托马斯，另一位是精通空气动力学的工程师让·安捷尔；流畅线条配圆润盾牌形护罩保护大灯。",
         "Peugeot's first aerodynamic body of 1935 by Henri Thomas with Jean Andreau, with flowing lines and rounded shield-shaped lamp guards.",
         [("visual_features", "L154", "标致 402 具有流畅的线条和圆润的盾牌形护罩，它保护了大灯。")],
         section=TR, sub="machine"),

    card("C3740", "jean-andreau", "person", "让·安捷尔", "Jean Andreau", "L152",
         "法国工程师（1890—1953），精通空气动力学造型，30 年代与许多汽车公司合作；其理念带动整个空气动力学交通工具运动，影响标致、雪铁龙及德拉海、德拉赫、塔尔博特·拉戈。",
         "French engineer (1890–1953) and aerodynamicist whose ideas drove the whole aerodynamic vehicle movement.",
         [("contribution_scope", "L152", "另一位设计师是精通空气动力学造型，20世纪30年代曾和许多汽车公司合作过的法国工程师让·安捷尔（Jean Andreau, 1890—1953）。")],
         section=TR, sub="engineer"),

    card("C3741", "sochaux-rocket", "concept", "标致“索肖火箭”系列", "Peugeot Sochaux rocket series", "L156",
         "标致 402 是该系列第一款车，名字来自组装生产线所在的索肖工厂；托马斯可能深受 1934 年克莱斯勒“气流”影响，另一灵感来源是“乔·哈默”乔治·哈默尔的画。",
         "The 402 was the first of the series, named after the Sochaux plant; Thomas was probably influenced by the 1934 Chrysler Airflow and by George Hamel's paintings.",
         [("thesis", "L156", "标致402是标致公司的“索肖火箭”系列的第一款汽车，这一系列空气动力学车身汽车的名字来自它们的组装生产线所在的索肖工厂。")],
         section=TR, sub="theory"),

    card("C3742", "peugeot-darlmat", "work", "标致“达尔马特”", "Peugeot Darl'Mat", "L156",
         "1937 年巴黎标致展会后制造的轻巧运动轿车，有跑车、敞篷车、轿车和赛车四个版本；铝质车身由乔治·波林设计，马塞尔·普尔图负责制造。",
         "A light sports car of 1937 in four versions, with an aluminium body by Paulin built by Pourtout.",
         [("visual_features", "L156", "这款运动车型有四个版本：跑车、敞篷车、轿车和赛车。乔治·波林设计了铝质车身，马塞尔·普尔图负责了汽车的制造。")],
         section=TR, sub="machine"),

    card("C3743", "louis-renault", "person", "路易斯·雷诺", "Louis Renault", "L158",
         "1899 年在巴黎车展推出两款新车；1904 年已有 120 家销售商；一战期间以“马恩”出租车运送法国士兵上前线，也生产军用飞机和坦克；1925 年公司因耐久性赢得声誉。",
         "Showed two cars in 1899, had 120 dealers by 1904, moved troops in Marne taxis and built aircraft and tanks; by 1925 the firm was known for durability.",
         [("contribution_scope", "L158", "1899年，在标致公司在巴黎展出第一款蒸汽动力交通工具10年后，路易斯·雷诺在巴黎车展上推出了他的两款新车。")],
         section=TR, sub="engineer"),

    card("C3744", "renault-nn", "work", "雷诺 NN", "Renault NN", "L158",
         "带弧形引擎盖，以从不出故障著称。",
         "Known as a car that never broke down, with its curved bonnet.",
         [("visual_features", "L158", "带有弧形的引擎盖的雷诺NN作为一款从不出故障的车而闻名。")],
         section=TR, sub="machine"),

    card("C3745", "renault-monasix", "work", "雷诺 Monasix", "Renault Monasix", "L158",
         "1920 年雷诺第一款六缸中型汽车，略微倾斜的后罩和线条简洁的车身；耐用品质和经济油耗适合作出租车，20 年代后期有 5000 多辆充当出租车。",
         "Renault's first six-cylinder mid-size car of 1920; over 5,000 served as taxis in the late 1920s.",
         [("visual_features", "L158", "1920年的另一款汽车是“Monasix”，这是雷诺的第一款采用六缸发动机的中型汽车。")],
         section=TR, sub="machine"),

    card("C3746", "renault-1930s-models", "concept", "雷诺 30 年代的保守造型", "Renault's conservative 1930s styling", "L162",
         "Nervastella、Monaquatre、Celtaquatre 和 Juvaquatre 比空气动力学造型的标致车更保守，但采用倾斜后罩等流线型元素；雷诺更愿保持实用、不那么奢华的造型。",
         "Nervastella, Monaquatre, Celtaquatre and Juvaquatre were more conservative than Peugeot's aerodynamic cars, keeping practical forms.",
         [("thesis", "L162", "20世纪30年代，雷诺谨慎地加入空气动力学元素，和标致相比，它更愿意保持较为实用、不那么奢华的造型。")],
         section=TR, sub="style_concept"),

    card("C3747", "renault-4cv", "work", "雷诺 4CV", "Renault 4CV", "L162",
         "1938 年路易斯·雷诺参观柏林看到大众 KdF“国民车”后，回巴黎开始设计类似小型经济车；1942 年完成原型，1946 年战争结束后才投产。",
         "After seeing the Volkswagen KdF in Berlin in 1938, Louis Renault designed a similar small car; the prototype was finished in 1942 and production began in 1946.",
         [("visual_features", "L162", "1942年他负责完成了原型设计，称之为“4CV”，但这款汽车直到1946年战争结束才投入生产。")],
         section=TR, sub="machine"),

    card("C3748", "andre-citroen", "person", "安德烈·雪铁龙", "André Citroën", "L164",
         "机械工程师（1878—1935），1912 年参观福特美国工厂，1919 年推出模仿福特 A 型车的 A 型车；A 型车可能是欧洲第一辆流水线制造的汽车。",
         "Mechanical engineer (1878–1935) who visited Ford's plant in 1912 and launched the Type A in 1919, probably Europe's first assembly-line car.",
         [("contribution_scope", "L164", "机械工程师安德烈·雪铁龙（André Citroën, 1878—1935）1912年参观了福特的美国工厂，1919年他推出了自己的A型车，这个名字模仿了福特A型车。")],
         section=TR, sub="engineer"),

    card("C3749", "citroen-type-c", "work", "雪铁龙 C 型车", "Citroën Type C", "L164",
         "1921 年末推出的小型两座车，由爱德蒙·莫雅哥设计、朱尔斯·萨洛蒙制造；市场首先面向妇女，销售重点是特别容易驾驶；三种车型都带可折叠引擎罩。",
         "A small two-seater of late 1921 designed by Edmond Moyet and built by Jules Salomon, aimed first at women and sold on ease of driving.",
         [("visual_features", "L164", "1921年年末，雪铁龙推出了C型车，这是一款小型两座车，由爱德蒙·莫雅哥（Edmond Moyet, 1884—1961）设计，工程师朱尔斯·萨洛蒙（Jules Salomon, 1873—1963）负责制造。")],
         section=TR, sub="machine"),

    card("C3750", "petit-citron", "concept", "“小柠檬”与“母鸡的后背”", "Le Petit Citron and the Hen's Back", "L164",
         "C 型旅行车一开始仅有明黄色，宣传昵称“小柠檬”（Le Petit Citron）是“柠檬”与公司名“雪铁龙”的双关；因车身尖尾部也被称为“母鸡的后背”。",
         "The C tourer came only in bright yellow and was advertised as Le Petit Citron, a pun on lemon and Citroën; its pointed tail earned it the name 'hen's back'.",
         [("definition", "L164", "因为车身的尖尾部，它也被称为“母鸡的后背”（图22.12）。")],
         section=TR, sub="theory"),

    card("C3751", "citroen-c2-c3", "work", "雪铁龙 C2 与 C3", "Citroën C2 and C3", "L170",
         "C2 增加第三个座位，C3 变成彻底的三座、两个座位在前一个在后，由此形成“三叶草”之名；为容纳多出的座位尖形造型变得更圆润；C2 成为欧宝“树蛙”的模板。",
         "The C2 added a third seat and the C3 became a true three-seater, giving the trefoil its name; the C2 became the template for Opel's Tree Frog.",
         [("visual_features", "L170", "C2型车成为小型欧宝车的模板，即前面提到过的“树蛙”汽车，它很可能是第一款相对大批量制造的德国汽车。")],
         section=TR, sub="machine"),

    card("C3752", "citroen-all-steel-body", "event", "雪铁龙推出全钢车身", "Citroën introduces the all-steel body", "L170",
         "1925 年雪铁龙成为欧洲第一家推出全钢车身的汽车公司，替换了原来木质框架上用钉子固定的金属板。",
         "In 1925 Citroën became the first European maker to offer an all-steel body, replacing metal panels nailed to a wooden frame.",
         [("date", "L170", "1925年，雪铁龙成为欧洲第一家推出全钢车身的汽车公司，它替换了原来的木质框架上用钉子固定的金属板。")],
         section=TR, sub="founding"),

    card("C3753", "citroen-7-rosalie", "work", "雪铁龙 7 型车", "Citroën Rosalie 7", "L172",
         "30 年代初雪铁龙与标致竞争，任命安德烈·勒费布尔为项目工程师；设计师为 1931 年加入的意大利人弗拉米尼奥·贝托尼；具液压制动器、橡胶发动机座、无仪表盘和全金属车身。",
         "Developed by André Lefebvre with Italian designer Flaminio Bertoni, with hydraulic brakes, rubber engine mounts, no dashboard and an all-metal body.",
         [("visual_features", "L172", "这款时髦的轿车具有液压制动器，发动机装有橡胶发动机座，并且没有仪表盘。")],
         section=TR, sub="machine"),

    card("C3754", "michelin-takeover", "event", "米其林收购雪铁龙", "Michelin buys Citroën", "L174",
         "7 型车的开发使安德烈·雪铁龙破产，推出后几个月公司被米其林收购；皮埃尔·朱尔斯·博兰格尔接管并管理到 1935 年雪铁龙去世，选择开发“微型车”。",
         "The 7's development bankrupted Citroën and Michelin bought the firm within months; Pierre-Jules Boulanger ran it until 1935 and chose a 'miniature car' first.",
         [("result", "L174", "虽然7型车是一款革命性的汽车，生产了许多辆，但它的开发使安德烈·雪铁龙破产，在这款车推出后几个月，雪铁龙公司被轮胎制造商米其林公司收购。")],
         section=TR, sub="founding"),

    card("C3755", "citroen-2cv", "work", "雪铁龙 2CV", "Citroën 2CV", "L174",
         "被称为 2CV 或“两匹马力”，贝托尼设计的倾斜线条风格与“开路先锋”车更丰富的曲线截然不同，灵感部分来自飞机；因二战爆发一直是原型，直到 1948 年才投放市场。",
         "The 2CV, with Bertoni's sloping lines unlike the Traction Avant's richer curves, partly inspired by aircraft; a prototype until 1948.",
         [("visual_features", "L174", "雪铁龙这款车被称为2CV或“两匹马力”，贝托尼设计的倾斜的线条风格与他的“开路先锋”车（Traction Avant）更丰富的曲线截然不同。")],
         section=TR, sub="machine"),

    card("C3756", "air-france", "institution", "法国航空", "Air France", "L176",
         "1933 年 8 月五家法国航空公司联合组成，几年后成为法国国家乘用飞机公司；五家公司控制了遍布欧洲和前往非洲等殖民地的航线。",
         "Formed in August 1933 by five French airlines, later the national carrier, controlling routes across Europe and to African colonies.",
         [("active_period", "L176", "1933年8月，五家法国航空公司联合起来组成法国航空，几年后成为法国国家乘用飞机公司。")],
         section=TR, sub="firm"),

    card("C3757", "marcel-bloch", "person", "马塞尔·布洛克", "Marcel Bloch", "L178",
         "航空工程师（1892—1986），监督制造“科德龙 G3”飞机；制作改进较大的“伊莱尔”螺旋桨，与亨利·波泰建立公司成功销售；1928 年回归并建马塞尔·布洛克航空公司。",
         "Aeronautical engineer (1892–1986) who supervised the Caudron G3, devised the Éclair propeller with Henri Potez and later founded Marcel Bloch Avions.",
         [("contribution_scope", "L178", "法国政府要求航空工程师马塞尔·布洛克（Marcel Bloch, 1892—1986）监督制造“科德龙G3”飞机。")],
         section=TR, sub="engineer"),

    card("C3758", "henri-potez", "person", "亨利·波泰", "Henri Potez", "L178",
         "航空工程师（1891—1981），与布洛克一起销售“伊莱尔”螺旋桨；1919 年创建自己的公司，设计“波泰 25”双翼机、“波泰 36”“波泰 60”及四引擎“波泰 661”。",
         "Aeronautical engineer (1891–1981) who sold the Éclair propeller with Bloch and founded his own firm in 1919, designing the Potez 25, 36, 60 and 661.",
         [("contribution_scope", "L178", "后来，他们和路易斯·科罗莱（Louis Coroller, 1893—1988）一起，创造了一款革新的两座飞机SAE4。")],
         section=TR, sub="engineer"),

    card("C3759", "potez-661", "work", "“波泰 661”", "Potez 661", "L178",
         "当时最快的民用飞机，四引擎，1937 年完成首飞，但只生产了一架。",
         "The fastest civil aircraft of its time, with four engines; it flew in 1937 and only one was built.",
         [("visual_features", "L178", "以及当时最快的民用飞机，拥有四个引擎的“波泰661”，它在1937年完成了首飞，但只生产了一架。")],
         section=TR, sub="machine"),

    card("C3760", "louis-charles-breguet-ch22", "person", "路易斯-查尔斯·宝玑（第 22 章）", "Louis-Charles Bréguet (ch22)", "L182",
         "电气工程师（1880—1955），1909 年制造自己的飞机，1907 年设计旋翼机原型，1912 年制造水上飞机；1919 年成立“航空快运公司”，1933 年完成跨大西洋 4500 英里无停顿飞行。",
         "Electrical engineer (1880–1955) who built an aircraft in 1909, a gyroplane prototype in 1907 and a seaplane in 1912, and made the longest non-stop Atlantic flight in 1933.",
         [("contribution_scope", "L182", "法国飞机设计中第三位重要人物是电气工程师路易斯-查尔斯·宝玑（Louis-Charles Bréguet, 1880—1955），他在1909年制造了自己的飞机。")],
         section=TR, sub="engineer", limits="与既有 louis-charles-breguet 卡为同一人，另立 -ch22 后缀卡。"),

    card("C3761", "breguet-gyroplane", "work", "宝玑的旋翼机", "Bréguet gyroplane", "L182",
         "1907 年设计的直升机原型机；1934 年左右与工程师雷内·多朗合作重新设计，称第一次合作为“旋翼机实验室”；二战开始时创造的直升机可升起并短途飞行，但远不完美而被搁置。",
         "A 1907 helicopter prototype; around 1934 Bréguet and René Dorand redesigned it as the 'gyroplane laboratory', and a pre-war helicopter could lift off but was far from perfect.",
         [("visual_features", "L182", "在那之前的1907年，他设计了一款直升机的原型机——旋翼机，接着在1912年制造了一架水上飞机。")],
         section=TR, sub="machine"),
]
