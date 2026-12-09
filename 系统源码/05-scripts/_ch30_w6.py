# -*- coding: utf-8 -*-
"""ch30 第 6 批：智利左翼图形（L170—L176）。"""
import _chapter_util as U
U.CHAPTER = "ch30"
U.CHAPTER_ZH = "拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭"
U.VERSION = "1.4.0"
from _chapter_util import card

CL = "拉丁美洲·智利左翼图形"

ITEMS = [
    card("C9011", "chile-leftist-graphics-tradition", "concept", "智利左翼图形的 19 世纪传统", "19th-century tradition in Chilean leftist graphics", "L170",
         "世纪之交至 30 年代末，智利左翼图形沿用 19 世纪形式，多用于为社会事业提供信息、说服与宣传。",
         "Chilean leftist graphics followed 19th-century forms into the 1930s.",
         [("thesis", "L170", "从世纪之交到20世纪30年代末，智利政治左翼图形依然遵循着19世纪的传统形式，尤其体现在为社会事业提供信息、说服和宣传之用的出版物中")],
         section=CL),

    card("C9012", "sociedad-union-de-los-tipografos", "institution", "排字工联合会", "Sociedad Unión de los Tipógrafos", "L170",
         "印刷行业工人的组织，其成员拥有自己的简报与插图封面。",
         "The printers' union had its own bulletins with illustrated covers.",
         [("official_name", "L170", "排字工联合会（Sociedad Unión de los Tipografos）"),
          ("publishing_roles", "L170", "新闻简报、公告和期刊等许多出版物是专门为印刷行业的工人设计的")],
         section=CL),

    card("C9013", "mauricio-amster", "person", "毛里西奥·阿姆斯特", "Mauricio Amster", "L170",
         "移民书籍设计师，二战后为简报创作具视觉冲击力的封面，黑线勾边格里芬轮廓配大胆红色字体。",
         "Émigré book designer Mauricio Amster made a striking griffin cover for a bulletin.",
         [("occupation", "L170", "移民书籍设计师毛里西奥·阿姆斯特为简报创作了一个很具视觉冲击力的封面"),
          ("visual_features", "L170", "用黑线勾边的格里芬（griffin）怪兽轮廓，并配以下方的大胆红色字体")],
         section=CL),

    card("C9014", "chilean-leftist-party-publications", "concept", "智利左翼政党出版物", "Chilean leftist party publications", "L170",
         "社会党、社会主义工人党、社会主义青年联合会与共产党各有出版物，包括《社会主义者》《命令》《方向》《阻塞》《人民的觉醒》《世纪》《红旗》。",
         "Chile's leftist parties each published their own journals and newspapers.",
         [("thesis", "L170", "许多左翼政治团体，特别是智利社会党、智利社会主义工人党、智利社会主义青年联合会（the Federation of Socialist Youth）和智利共产党都有自己的出版物"),
          ("constitutive_terms", "L170", "包括《社会主义者》（El Socialista）、《命令》（Consigna）、《方向》（Rumbos）、《阻塞》（Barricada）、《人民的觉醒》（El Despertar del Pueblo）、《世纪》（El Siglo）和《红旗》（Bandera Roja）")],
         section=CL),

    card("C9015", "leftist-poster-artists-applied-arts", "concept", "左翼海报艺术家与应用艺术学院", "Leftist poster artists and the applied arts school", "L172",
         "社会主义与共产党海报多数出自应用艺术学院毕业生，学院政治气氛开放，接纳工人阶级学生并设夜校。",
         "Most socialist and communist posters came from open-minded applied-arts graduates.",
         [("thesis", "L172", "为社会主义或共产党制作海报的大多数艺术家都是应用艺术学院的毕业生"),
          ("context", "L172", "爱德华多·卡斯蒂略·埃斯皮诺萨曾表示该学院的政治气氛极其开放"),
          ("context", "L172", "学院敞开怀抱接纳工人阶级背景的学生，学生们不仅可以选择日常的白天课程，也可以选择夜校课程")],
         section=CL),

    card("C9016", "fernando-marcos", "person", "费尔南多·马科斯", "Fernando Marcos", "L174",
         "应用艺术学院毕业，为社会主义青年联合会服务的活跃设计师，为《方向》工作，吸收俄革命、墨西哥与西班牙内战海报元素。",
         "Fernando Marcos designed posters for the Socialist Youth Federation.",
         [("birth_death", "L174", "费尔南多·马科斯（Fernando Marcos，生卒不详）"),
          ("education", "L174", "毕业于学院的费尔南多·马科斯"),
          ("associated_institutions", "L174", "是一位为社会主义青年联合会服务的活跃设计师。他为青年联合会的杂志《方向》工作"),
          ("influence", "L174", "马科斯从俄罗斯革命（Russian Revolution）的海报以及墨西哥革命后衍变的图形中吸取视觉参考元素，为青年联合会设计了不少海报"),
          ("influence", "L174", "西班牙内战（Spanish Civil War）的海报对马科斯也有影响，正如这些海报对其他左翼设计师产生的那样")],
         section=CL),

    card("C9017", "mario-corvalan", "person", "马里奥·科瓦兰", "Mario Corvalán", "L174",
         "艺术家，常以 KOR 为作品签名，与马科斯在《方向》杂志合作。",
         "Mario Corvalán signed his work KOR and collaborated with Marcos.",
         [("contribution_scope", "L174", "并在此与艺术家马里奥·科瓦兰（Mario Corvalán，生卒不详）合作，后者常以KOR作为自己作品的签名")],
         section=CL),

    card("C9018", "marcos-socialist-youth-conference-poster", "work", "马科斯社会主义青年联合会会议海报", "Marcos's Socialist Youth conference poster", "L174",
         "为青年联合会会议设计，绘两男一女向苏联进军，背景工厂象征工业生产，红星旗帜为行军背景。",
         "Marcos's conference poster showed three figures marching toward the USSR.",
         [("creator", "L174", "在马科斯为社会主义青年联合会的某个会议设计的海报中"),
          ("visual_features", "L174", "他塑造了三个战斗任务形象，分别是两男一女，向着苏联进军"),
          ("what_it_encodes", "L174", "背景中的工厂代表工业生产，带有红星标志的青年联合会旗帜则成为了行军青年们的背景")],
         section=CL),

    card("C9019", "marcos-land-reform-poster", "work", "马科斯土地改革海报", "Marcos's land reform poster", "L174",
         "为社会党设计，绘威武农民举着一块土地，其上有小房子与沟耕田。",
         "Marcos's land reform poster showed a peasant holding a plot of land.",
         [("creator", "L174", "马科斯还曾为社会党设计过一张促进土地改革的海报"),
          ("visual_features", "L174", "上面绘制了一位威武雄壮的农民举着一块土地，其上还有一所小房子和一片沟耕田")],
         section=CL),

    card("C9020", "communist-poster-designers-chile", "concept", "智利共产党海报设计师", "Chilean communist poster designers", "L176",
         "共产党员海报设计师包括莫里、萨格雷多、纳蒂诺、奥维多；莫里保留概念性欧式现代主义，而非激进左翼形象。",
         "Communist poster designers included Mori, Sagredo, Nattino and Oviedo.",
         [("constitutive_terms", "L176", "身为共产党成员的海报设计师包括卡米洛·莫里、卡洛斯·萨格雷多（Carlos Sagredo，生卒不详）、圣地亚哥·纳蒂诺和路易斯·奥维多等人"),
          ("thesis", "L176", "相比于马科斯采用的那些使人联想到俄国革命或西班牙内战的激进形象，莫里的设计保留了一种欧式的现代主义风格，这种风格是概念性的，而非左翼倾向")],
         section=CL),

    card("C9021", "el-siglo-relaunch-poster", "work", "《世纪》复刊海报", "El Siglo relaunch poster", "L176",
         "1940 年共产党报纸《世纪》复刊，莫里以头部剪影与张开的手表现呼喊，并将国旗元素融入标志，连接出版物与国家利益。",
         "Mori's 1940 poster for El Siglo's relaunch used a head silhouette and open hand.",
         [("creator", "L176", "1940年，共产党报纸《世纪》复刊，在宣布复刊的海报中，莫里选择一个头部的剪影轮廓和一只张开的手来表现一种呼喊的状态，并将这些图形元素放在一个带报头的页面上"),
          ("what_it_encodes", "L176", "通过将智利国旗的一部分分布在海报的标志性元素中，莫里的设计将新出版物与国家利益联系在一起")],
         section=CL),

    card("C9022", "estudios-norte", "institution", "北方工作室", "Estudios Norte", "L176",
         "党员路易斯·奥维多创办，主要使用廉价的丝网印刷技术制作海报。",
         "Luis Oviedo founded Estudios Norte, using cheap screen-printing for posters.",
         [("publishing_roles", "L176", "另一个党员路易斯·奥维多创办了北方工作室（Estudios Norte），主要使用廉价的丝网印刷技术制作海报")],
         section=CL),
]
