# -*- coding: utf-8 -*-
"""ch32 第 24 批：叙利亚黎巴嫩托管、工业化与印刷（L675—L715）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "近东中东·叙利亚与黎巴嫩"

ITEMS = [
    card("C9889", "syria-lebanon-communities", "concept", "叙利亚黎巴嫩宗教群体", "Syria and Lebanon communities", "L675",
         "20世纪初为奥斯曼部分，穆斯林与非穆斯林群体多样，黎巴嫩多宗教出版社。",
         "Diverse Muslim and non-Muslim communities under Ottoman rule.",
         [("context", "L675", "20世纪初，叙利亚和黎巴嫩都是奥斯曼帝国的一部分。"),
          ("context", "L675", "这两个省拥有着大量的穆斯林人口和非穆斯林群体，叙利亚有一个小的非穆斯林群体，而黎巴嫩的非穆斯林群体数量庞大，其中包含了马龙派（属于基督教）和德鲁兹派。")],
         section=PS),

    card("C9890", "damascus-beirut-centers", "concept", "大马士革与贝鲁特商业中心", "Damascus and Beirut as centers", "L677",
         "两大商业中心，联系埃及地中海与欧洲，受文艺复兴文化觉醒影响。",
         "Damascus and Beirut linked to Egypt, the Mediterranean and Europe.",
         [("thesis", "L677", "大马士革和贝鲁特是这里的两个重要的商业中心，与外界的联系不仅延伸至埃及和其他地中海地区和国家，同时也延伸到了欧洲地区。"),
          ("context", "L677", "受文艺复兴的影响，文化觉醒在19世纪晚期首先在埃及出现，并向其他的阿拉伯语国家蔓延，贝鲁特受到了这股潮流的影响。"),
          ("context", "L677", "20世纪到来之前，叙利亚和黎巴嫩的西方传教士成立了出版社、学校和专科学院，共同培养有教养的大都会阶级。")],
         section=PS),

    card("C9891", "san-remo-conference", "event", "圣雷莫会议", "San Remo conference", "L679",
         "1920年英法意日瓜分奥斯曼，叙利亚黎巴嫩成法国托管、巴勒斯坦伊拉克约旦归英。",
         "The 1920 conference partitioned Ottoman lands into British and French mandates.",
         [("date", "L679", "圣雷莫会议（The San Remo conference）于1920年召开，与会国为第一次世界大战中四个同盟国的主要成员——英国、法国、意大利和日本，它们共同瓜分了奥斯曼帝国，使以前的包含在帝国领土里的叙利亚和黎巴嫩分别变成英国和法国的被托管国。"),
          ("result", "L679", "英国获得托管权的时候，该地区被划分为巴勒斯坦、伊拉克和约旦。法国则获得了重新建立的叙利亚和黎巴嫩。"),
          ("context", "L687", "法国占领叙利亚和黎巴嫩带来的结果之一是，促进基础设施建设，包括电报邮政系统和道路系统，这引起了机动车的大量增加，但是这些机动车全部来自国外进口。")],
         section=PS),

    card("C9892", "french-mandate-industry-block", "concept", "法国阻挠工业化", "French obstruction of industrialization", "L685",
         "奥斯曼时工业化缺动力，法国统治时阻挠叙黎工业，与土耳其埃及伊朗相反。",
         "France hindered Syrian and Lebanese industry while others industrialized.",
         [("thesis", "L685", "第一次世界大战结束后，叙利亚与黎巴嫩的工业化有了一定的进展。"),
          ("context", "L685", "在奥斯曼人统治下，这里的工业化发展缺乏动力，尽管在大马士革和贝鲁特码头的建设中投入了大量资金，引进了街车和电力，同时发展了供水系统。"),
          ("critique", "L685", "在法国统治下的一段时间，当土耳其、埃及和伊朗在各自强大的君主的领导下不断加强各自的工业发展时，法国却阻挠叙利亚与黎巴嫩的工业化发展。")],
         section=PS),

    card("C9893", "hejaz-railway", "building", "汉志铁路", "Hejaz Railway", "L687",
         "奥斯曼政府项目，联通大马士革到麦地那，助叙农业与海外贸易。",
         "An Ottoman rail link from Damascus to Medina boosting agriculture and trade.",
         [("building_type", "L687", "奥斯曼政府的汉志铁路项目（the Hejaz Railway）"),
          ("result", "L687", "联通了从大马士革到麦地那之间的各区域，帮助叙利亚增加了农业生产和海外贸易。")],
         section=PS),

    card("C9894", "vehicle-growth-1918-1939", "event", "机动车增长", "Vehicle growth 1918–1939", "L689",
         "1918年交通工具有限，1939年汽车卡车公交摩托超11000辆。",
         "Vehicles rose from few in 1918 to over 11,000 by 1939.",
         [("date", "L689", "1918年，该地区的交通工具非常少，截至1939年，汽车、卡车、公共汽车和摩托车的数量增加至超过11000辆。"),
          ("context", "L689", "同时，随着到达这里的欧洲人不断增加，对消费品、住宅建筑以及各方面现代化水平的要求不断提高。"),
          ("context", "L689", "20世纪30年代期间，电话逐渐普及，主要涉及富裕家庭和政府办公室，公共区域的电话亭数量也相当多。")],
         section=PS),

    card("C9895", "syrian-handicraft-decline", "concept", "叙利亚手工业兴衰", "Syrian handicraft decline", "L693",
         "世纪之交占重要地位，一战衰落、战间有限恢复，面临时尚成本与机械竞争。",
         "Handicrafts were central, declined in WWI and faced mechanized competition.",
         [("thesis", "L693", "在世纪之交，手工业在叙利亚的经济发展中占据了重要的地位，但是在第一次世界大战期间迅速衰落，在两次世界大战期间得到了有限的恢复。"),
          ("context", "L693", "皮革制品、金属制品、瓷砖、手工纺织和地毯编织等传统手工艺的从业者要面对不断变化的时尚和不断升高的成本，同时要艰难地与机械化生产技术进行竞争。")],
         section=PS),

    card("C9896", "small-factories-1920s", "concept", "20年代小工厂", "Small factories of the 1920s", "L695",
         "小工厂产棉花牛奶纺布肥皂等但几无机械化，1929衰退倒闭后引机器。",
         "Small factories made goods with little mechanization until the 1929 slump.",
         [("thesis", "L695", "20世纪20年代期间，正如经济学家罗杰·欧文（Roger Owen）和帕穆克（Sevket Pamuk）所写的那样，叙利亚和黎巴嫩的小工厂进行棉花、牛奶、纺布、肥皂、皮革制品和烟草生产。"),
          ("context", "L695", "然而，几乎没有机械化。"),
          ("result", "L695", "1929年世界范围内的经济衰退爆发，许多工厂倒闭，有一些不得不引进机器生产的方法。")],
         section=PS),

    card("C9897", "trade-schools-1925", "institution", "贸易学校群", "Trade schools of 1925", "L697",
         "1925年贝鲁特黎巴嫩艺术贸易学校、大马士革商贸学校等成立。",
         "Trade schools founded in Beirut, Damascus and Aleppo in 1925.",
         [("active_period", "L697", "在黎巴嫩和叙利亚对贸易进行了现代化培训的尝试，1925年在贝鲁特成立了黎巴嫩艺术贸易学校（École Libanaise des Arts et Métiers），在大马士革成立了商贸学校（École des Métiers）和在叙利亚阿勒颇成立的一家学校。"),
          ("context", "L697", "大马士革还成立了一家女子贸易学校。")],
         section=PS),

    card("C9898", "trade-school-curriculum", "concept", "贸易培训针对工厂员工", "Training for factory workers", "L699",
         "课程含电机械铸造机器配件纺织，农民地主抵制现代设备。",
         "Courses covered electromechanics and casting while farmers resisted machinery.",
         [("thesis", "L699", "这些培训主要针对工厂的员工而非传统的手工艺人。"),
          ("context", "L699", "例如，在贝鲁特开设的课程包括电机械学、铸造工作、机器配件和纺织品生产。"),
          ("critique", "L699", "另一方面，叙利亚的农民和地主则抵制现代设备的引进，选择依赖传统的器具。"),
          ("context", "L699", "1911年发表的一份针对叙利亚的英国贸易前进的报告指出，叙利亚北部使用的犁的种类超过164种，因为各地的农民坚决不愿使用其他地区的犁，更不用说从国外购买设备。")],
         section=PS),

    card("C9899", "large-factories-1930s", "concept", "30年代大工厂与进口替代", "Large factories of the 1930s", "L701",
         "大工厂产食品水泥纺织肥皂啤酒香烟鞋，黎巴嫩火柴占地区70%，法垄断控制命脉。",
         "Factories made consumer goods while French monopolies controlled infrastructure.",
         [("thesis", "L701", "20世纪20年代晚期开始建立一些较大的工厂，到了30年代，越来越多的大型工厂建成。"),
          ("context", "L701", "它们主要生产食品、水泥、纺织品、肥皂、啤酒、香烟和鞋子——其他一些专注于进口替代品的国家也有类似的生产项目。"),
          ("context", "L701", "该地区的啤酒业主要集中在贝鲁特，黎巴嫩的工厂生产的火柴占到了该地区的70%。"),
          ("critique", "L701", "但是，法国大型垄断企业控制着这里的铁路、城市电车轨道、油气和电力以及大型银行。当地生产实行现代化的主要阻碍是缺少资金和贷款。")],
         section=PS),

    card("C9900", "lebanon-religious-presses", "concept", "黎巴嫩宗教出版社传统", "Lebanon's religious press tradition", "L707",
         "18世纪阿勒颇族长出版社、天主教修道院出版社专印宗教刊物。",
         "Religious presses began in Aleppo and Mount Lebanon in the 18th century.",
         [("thesis", "L707", "黎巴嫩悠久的印刷传统开始于几个宗教出版社。"),
          ("context", "L707", "18世纪初，阿勒颇的族长在阿勒颇成立了一个出版社，1706年至1711年间，该出版社为东正教教堂（the Eastern Orthodox Church）出版发行了许多的宗教刊物。"),
          ("context", "L707", "该出版社于1735年出版了自己的第一本阿拉伯语书籍，采用由该出版社创办人、天主教修道院的阿卜杜拉·扎克哈（Abdallah Zakher, 1684—1748）设计的活字印刷术。")],
         section=PS),

    card("C9901", "beirut-mission-presses", "institution", "贝鲁特宗教出版社", "Beirut religious presses", "L709",
         "19世纪中期美国出版社与天主教出版社成立，1869年出30种书36万册。",
         "American and Jesuit presses made Beirut a leading Arab publishing center.",
         [("official_name", "L709", "美国出版社（the American Mission Press of the Presbyterian Board of Foreign Missions）和天主教出版社（L'Imprimerie Catholique des Pères Jésuites, The Catholic Press of the Jesuit Fathers）"),
          ("active_period", "L709", "19世纪中期，两个重要的宗教出版社在贝鲁特成立"),
          ("collections", "L709", "1869年，这两个出版社共出版了30种图书，共计360000本。"),
          ("collections", "L709", "天主教出版社（L'Imprimerie Catholique）最主要的书册是《圣经》的第一个阿拉伯版本，这一版在1878年巴黎展会上获奖。")],
         section=PS),

    card("C9902", "americani-typeface", "term", "Americani 字体", "Americani typeface", "L711",
         "1836年美国出版社创黎巴嫩铸字厂，据奥斯曼书法家字形在莱比锡雕刻。",
         "A typeface from the American Press foundry based on Ottoman calligraphy.",
         [("definition", "L711", "美国出版社于1836年成立了第一家黎巴嫩铸字工厂。它的阿拉伯字体模型是基于奥斯曼著名书法家的图形作品，在莱比锡进行雕刻的。"),
          ("scope_note", "L711", "被称为Americani的字体生产于贝鲁特，并出售至黎巴嫩其他印刷厂，如天主教出版社（L'Imprimerie Catholique）（图32.41）。"),
          ("influence", "L711", "这些字体还被出口到叙利亚、巴勒斯坦、伊拉克、波斯和非洲北部的马格里布，以及世界其他地方的国家。")],
         section=PS),

    card("C9903", "stambouli-typeface", "term", "Stambouli 字体", "Stambouli typeface", "L713",
         "1874年天主教出版社铸字厂创排版字母表，1902铸亚美尼亚叙利亚古埃及字体。",
         "A 1874 typesetting alphabet from the Catholic Press foundry.",
         [("definition", "L713", "天主教出版社（L'Imprimerie Catholique）在1874年成立了自己的铸字厂，创造了一套排版字母表，被人们称为stambouli，它的字母拥有对应的发音。"),
          ("scope_note", "L713", "这家铸字厂用两种字体刻字，一种是用于整行排版印刷的几何形古阿拉伯字母表。"),
          ("context", "L713", "1902年，铸字厂铸造了亚美尼亚语、叙利亚语和古埃及语等字体。")],
         section=PS),

    card("C9904", "lebanon-journalism-center", "concept", "黎巴嫩新闻业中心", "Lebanon as journalism center", "L715",
         "19世纪末重要阿拉伯新闻中心，1880—1908出版297份报纸，埃及报广泛阅读。",
         "Lebanon published 297 newspapers from 1880 to 1908.",
         [("thesis", "L715", "除了在印刷业和书籍出版方面独占鳌头，黎巴嫩也是19世纪末重要的阿拉伯新闻业中心之一。"),
          ("context", "L715", "布斯塔尼（Butrus al-Bustani，马龙派基督徒）等人帮助创建了现代新闻业的阿拉伯散文。"),
          ("context", "L715", "1880年至1908年，黎巴嫩出版商出版了297份报纸，虽然只有68份保持在黎巴嫩发行，其他的报纸大部分都在别的国家发行。"),
          ("context", "L715", "在叙利亚，只有一小部分报纸在这段时间发行，不过在这两个地区，埃及报纸皆被广泛阅读。")],
         section=PS),
]
