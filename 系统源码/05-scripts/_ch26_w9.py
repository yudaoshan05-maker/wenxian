# -*- coding: utf-8 -*-
"""第 26 章 · 第 9 批：斯堪的纳维亚平面设计（L269—L318）。"""
import _chapter_util as U

U.CHAPTER = "ch26"
U.CHAPTER_ZH = "斯堪的纳维亚"
U.VERSION = "1.4.0"
from _chapter_util import card

SE = "瑞典"
DK = "丹麦"
NO = "挪威"
FI = "芬兰"
PL = "斯堪的纳维亚平面设计"

ITEMS = [
    card("C7590", "akke-kumlien", "person", "阿克·科穆丽亚", "Akke Kumlien", "L277",
         "瑞典书籍设计师（1884—1949），受协会推荐任 Norstedt 出版社全职艺术顾问，以新古典风格作大量封面，并创科穆丽亚字体。",
         "Akke Kumlien, Swedish book designer and designer of the Kumlien typeface.",
         [("occupation", "L277", "艺术家阿克·科穆丽亚（Akke Kumlien, 1884—1949）"),
          ("contribution_scope", "L277", "科穆丽亚设计了无数新古典主义风格的书籍封面及标题页"),
          ("representative_works", "L277", "他还创造了一种重要的且使用广泛的瑞典字体——科穆丽亚，由邮票铸造厂（Stempel）于1943年在德国发布")],
         section=PL, sub=""),

    card("C7591", "karl-erik-forsberg", "person", "卡尔-艾瑞克·福斯贝格", "Karl-Erik Forsberg", "L277",
         "科穆丽亚的继承者（1914—1995），Almqvist & Wiksell 艺术总监与书籍设计师，设计 Parad（1938）与 Lunda（1941）字体。",
         "Karl-Erik Forsberg, book designer and designer of the Parad and Lunda types.",
         [("occupation", "L277", "二战后科穆丽亚继承者卡尔-艾瑞克·福斯贝格（Karl-Erik Forsberg, 1914—1995）"),
          ("contribution_scope", "L277", "曾担任过出版商Almqvist & Wiksell的艺术总监和书籍设计师"),
          ("representative_works", "L277", "同科穆丽亚一样他也设计字体，包括1938年的Parad和1941年的Lunda")],
         section=PL, sub=""),

    card("C7592", "georg-pauli", "person", "乔治·保利", "Georg Pauli", "L277",
         "瑞典画家与《女孩》杂志编辑（1855—1935），时尚立体主义倡导者，其新版式取法马拉美与马里内蒂的自由排版。",
         "Georg Pauli, painter-editor whose layouts followed Mallarmé and Marinetti.",
         [("occupation", "L277", "《女孩》的编辑同时也是画家的乔治·保利（Georg Pauli, 1855—1935）是瑞典时尚立体主义的倡导者"),
          ("contribution_scope", "L277", "保利的新版式来源于玛拉美（Mallarmé）和马里内蒂（Marinetti）诗歌的自由排版")],
         section=PL, sub=""),

    card("C7593", "sigurd-lewerentz", "person", "西格德·莱韦伦兹", "Sigurd Lewerentz", "L279",
         "瑞典早期现代主义建筑师（1885—1975），设计 1930 年斯德哥尔摩展官方海报（日期数字剪影）与广告柱发光板。",
         "Sigurd Lewerentz, architect of the 1930 Stockholm exhibition poster.",
         [("occupation", "L279", "西格德·莱韦伦兹（Sigurd Lewerentz, 1885—1975）"),
          ("contribution_scope", "L279", "展览的官方海报中的主要的图像是印着展览日期的几个数字剪影"),
          ("representative_works", "L279", "莱韦伦兹同时负责设计作为展览会标志的发光板，挂于高大的广告柱上")],
         section=PL, sub=""),

    card("C7594", "anders-billow", "person", "安德斯·比罗", "Anders Billow", "L281",
         "瑞典书籍设计师（1890—1964），受 1930 年展览影响，为北欧凹版印刷厂设计书籍时采用功能主义，专注书籍与图片杂志。",
         "Anders Billow, Swedish book designer who adopted functionalist layout.",
         [("occupation", "L281", "安德斯·比罗（Anders Billow, 1890—1964）"),
          ("contribution_scope", "L283", "在他为北欧凹版印刷厂（Nordisk Rotogravyr）设计书籍时便采用了功能主义风格"),
          ("representative_works", "L283", "比罗开始专注于设计书籍及图片类杂志")],
         section=PL, sub=""),

    card("C7595", "anders-beckman", "person", "安德斯·贝克曼", "Anders Beckman", "L285",
         "瑞典广告设计师（1907—1967），1930 年代现代海报风格领军人物，以喷枪图像配粗壮无衬线字，客户含 AB Aero 航空。",
         "Anders Beckman, Sweden's leading modern poster designer of the 1930s.",
         [("occupation", "L285", "安德斯·贝克曼（Anders Beckman, 1907—1967）"),
          ("contribution_scope", "L285", "他在20世纪30年代成为现代海报风格的领军人物"),
          ("influence", "L287", "贝克曼在斯德哥尔摩经营一家小工作室，他推动提高了瑞典广告艺术家的地位")],
         section=PL, sub=""),

    card("C7596", "swedish-poster-artists-association", "institution", "瑞典海报艺术家协会", "Swedish poster artists' association", "L287",
         "贝克曼 1936 年与同行组成的行业组织，1937 年在现代画廊办成员作品展，标志瑞典广告艺术家职业地位上升。",
         "The Swedish poster artists' association formed in 1936.",
         [("official_name", "L287", "瑞典海报艺术家协会"),
          ("active_period", "L287", "其成员于1937年在艺术画廊现代画廊（Galerie Moderne）展示自己的作品")],
         section=PL, sub=""),

    card("C7597", "gota-tradgardh", "person", "戈塔·特拉德加", "Göta Trädgårdh", "L287",
         "瑞典时尚插画与纺织品设计师（1904—1984），创办学校为创意产业培养设计师，师生专业作品联系紧密。",
         "Göta Trädgårdh, illustrator who founded a design school in Stockholm.",
         [("occupation", "L287", "瑞典领先时尚插画和纺织品设计师戈塔·特拉德加（GöTA TRäDGäRDH, 1904—1984）"),
          ("contribution_scope", "L287", "创办学校以为瑞典将来的创意产业提供有训练有素的设计师")],
         section=PL, sub=""),

    card("C7598", "torvald-bindesboll", "person", "托瓦德·宾斯保尔", "Torvald Bindesbøll", "L294",
         "丹麦建筑师与艺术家（1846—1908），1904 年为嘉士伯设计标识与啤酒标签，亦为著名陶瓷艺术家。",
         "Torvald Bindesbøll, architect-artist who designed the Carlsberg identity in 1904.",
         [("occupation", "L294", "建筑师和艺术家托瓦德·宾斯保尔（Torvald Bindesbøll, 1846—1908）"),
          ("contribution_scope", "L294", "在1904年为丹麦大型啤酒厂嘉士伯（Carlsberg）设计的标识和啤酒标签"),
          ("representative_works", "L294", "同时宾斯保尔也是著名的陶瓷器艺术家")],
         section=PL, sub=""),

    card("C7599", "knud-engelhardt", "person", "克鲁德·V. 因格哈特", "Knud V. Engelhardt", "L294",
         "常被视为丹麦第一位专业设计师（1882—1931），兼通建筑与工艺，为哥本哈根电车公司做标志与手册，并为电话簿建立清晰信息层次。",
         "Knud V. Engelhardt, often called Denmark's first professional designer.",
         [("occupation", "L294", "克鲁德·V.因格哈特（Knud V. Engelhardt, 1882—1931）有时被认为是丹麦的第一个专业设计师"),
          ("contribution_scope", "L294", "凭借建筑和工艺的背景，他对所有形式的设计感兴趣"),
          ("influence", "L294", "因格哈特表示有兴趣在哥本哈根电话簿的新设计中将装饰性和使用性结合起来")],
         section=PL, sub=""),

    card("C7600", "gunnar-biilman-petersen", "person", "冈纳尔·比尔曼·彼得森", "Gunnar Biilman Petersen", "L299",
         "丹麦设计师（1897—1968），曾在因格哈特工作室工作，设计图书、标识、广告与字母表，1925 年起在皇家美术学院教平面艺术。",
         "Gunnar Biilman Petersen, graphic designer and teacher of typography.",
         [("occupation", "L299", "冈纳尔·比尔曼·彼得森（Gunnar Biilman Petersen, 1897—1968）"),
          ("contribution_scope", "L299", "曾在因格哈特工作室工作过一段时间，故因格哈特的多面倾向性在其作品中也很明显"),
          ("influence", "L299", "从1925年开始，彼得森开始在丹麦皇家美术学院教图形艺术")],
         section=PL, sub=""),

    card("C7601", "kai-friis-moller", "person", "凯·弗里斯·莫勒", "Kai Friis Møller", "L301",
         "丹麦书籍设计师（1888—1960），坚持传统经典印刷方法，反对书籍的大规模量产。",
         "Kai Friis Møller, defender of traditional book printing against mass production.",
         [("occupation", "L301", "在书籍设计师中，凯·弗里斯·莫勒（Kai Friis Møller, 1888—1960）"),
          ("contribution_scope", "L301", "偏爱传统经典书籍印刷方法，反对大规模量产书籍")],
         section=PL, sub=""),

    card("C7602", "steen-eiler-rasmussen", "person", "斯特恩·埃勒·阿斯穆森", "Steen Eiler Rasmussen", "L301",
         "丹麦建筑师（1898—1990），1932 年筹办英国应用艺术展，并按齐休的新排版原则设计展览目录。",
         "Steen Eiler Rasmussen, architect who designed the 1932 British applied art exhibition catalogue.",
         [("occupation", "L301", "建筑师斯特恩·埃勒·阿斯穆森（Steen Eiler Rasmussen, 1898—1990）"),
          ("contribution_scope", "L301", "安排了一个英国应用艺术（Britisk Brugskunst）的开创性展览，为此他设计了一个沿用齐休（Tschichold）新排版原则的目录")],
         section=PL, sub=""),

    card("C7603", "valdemar-andersen", "person", "瓦尔德玛尔·安德森", "Valdemar Andersen", "L303",
         "丹麦海报设计师（1875—1978），被视为丹麦第一，受图卢兹-劳特累克影响，形成重说明、减描绘的叙事体系。",
         "Valdemar Andersen, regarded as Denmark's foremost poster designer.",
         [("occupation", "L303", "瓦尔德玛尔·安德森（Valdemar Andersen, 1875—1978）"),
          ("contribution_scope", "L303", "被认为是丹麦位列第一的海报设计师"),
          ("influence", "L303", "最初他受图卢兹-劳特勒克（Toulouse-Lautrec）影响，开发出一种与之相近的叙事体系，减少了描绘增加了说明")],
         section=PL, sub=""),

    card("C7604", "tor-boglund", "person", "托·博隆德", "Tor Bøglund", "L303",
         "丹麦海报设计师（1890—1959），与安德森同道，尤重字体设计，受伯恩哈德与霍尔温影响。",
         "Tor Bøglund, Danish poster artist especially interested in lettering.",
         [("occupation", "L303", "托·博隆德（Tor Bøglund, 1890—1959）"),
          ("contribution_scope", "L303", "其中博隆德对字体设计尤其感兴趣，并深受路西恩·伯恩哈德（Lucian Bernhard）和路德维希·霍尔温的影响")],
         section=PL, sub=""),

    card("C7605", "sven-brasch", "person", "斯温·博拉西", "Sven Brasch", "L303",
         "两次大战之间丹麦最多产的海报与插画家（1886—1970），约作五百张电影海报，长于描绘中产日常。",
         "Sven Brasch, the most prolific Danish poster artist of the interwar years.",
         [("occupation", "L303", "斯温·博拉西（Sven Brasch, 1886—1970）"),
          ("contribution_scope", "L303", "也许是战争期间丹麦最为多产的海报设计师和插画家"),
          ("representative_works", "L303", "在一战和30年代之间，他制作了大约500个电影海报")],
         section=PL, sub=""),

    card("C7606", "per-lasson-krogh", "person", "佩·拉森·克隆格", "Per Lasson Krogh", "L305",
         "挪威画家与海报设计师（1889—1965），以独特描绘风格在 1920 年代获得国际声誉，客户含啤酒商与 Dag Bladet 报。",
         "Per Lasson Krogh, Norwegian poster designer with an international reputation in the 1920s.",
         [("occupation", "L305", "画家佩·拉森·克隆格（Per Lasson Krogh, 1889—1965）"),
          ("contribution_scope", "L305", "却拥有独特的描绘风格，因此在20世纪20年代作为一名海报设计师在国际上非常知名")],
         section=PL, sub=""),

    card("C7607", "olaf-krohn", "person", "奥拉夫·克罗恩", "Olaf Krohn", "L305",
         "挪威艺术家（1863—1933），与 Fabritius 广告机构合作生产海报。",
         "Olaf Krohn, Norwegian artist who made posters with the Fabritius agency.",
         [("occupation", "L305", "奥拉夫·克罗恩（Olaf Krohn, 1863—1933）"),
          ("contribution_scope", "L305", "和其他艺术家与Fabritius广告机构合作生产海报")],
         section=PL, sub=""),

    card("C7608", "de-tre", "institution", "「三」广告与海报公司", "De Tre", "L310",
         "1913 年前后成立的芬兰早期本地广告与海报公司，由维克斯特等三人创办，两年后理念分歧。",
         "De Tre, an early Finnish advertising and poster firm founded around 1913.",
         [("official_name", "L310", "“三”（De Tre）"),
          ("active_period", "L310", "成立于1913年左右"),
          ("description", "L310", "两年后，他们的理念出现分歧")],
         section=PL, sub=""),

    card("C7609", "toivo-vikstedt", "person", "托伊沃·维克斯特", "Toivo Vikstedt", "L310",
         "芬兰插画师与书籍设计师（1891—1930），奥塔瓦出版社常驻设计师，1926 年创办中心学校平面设计学院，开芬兰平面设计教育。",
         "Toivo Vikstedt, Otava's book designer and founder of Finland's graphic design school.",
         [("occupation", "L310", "托伊沃·维克斯特（Toivo Vikstedt, 1891—1930）"),
          ("contribution_scope", "L310", "作为一个插画师和出版社设计师继续工作"),
          ("influence", "L310", "1926年，维克斯特成为艺术与工艺中心学校之平面设计学院的创始人")],
         section=PL, sub=""),

    card("C7610", "otava", "institution", "奥塔瓦出版社", "Otava", "L310",
         "芬兰出版社，1923 年聘维克斯特为常驻图书设计师，其封面从古典转向立体派风格。",
         "Otava, the Finnish publisher that employed Vikstedt as resident book designer.",
         [("official_name", "L310", "奥塔瓦（Otava）出版社"),
          ("publishing_roles", "L310", "成为常驻图书设计师")],
         section=PL, sub=""),

    card("C7611", "jorma-suhonen", "person", "乔尔玛·萨霍勒", "Jorma Suhonen", "L312",
         "芬兰海报设计师（1911—1987），为竞争 1940 年奥运会设计「参观芬兰赫尔辛基」海报，因二战而未办成。",
         "Jorma Suhonen, designer of the Helsinki 1940 Olympic poster that never ran.",
         [("occupation", "L312", "乔尔玛·萨霍勒（JormaSuhonen,1911—1987）"),
          ("contribution_scope", "L314", "为了竞争1940年奥运会的举办权，萨霍勒设计了海报“参观芬兰赫尔辛基”")],
         section=PL, sub=""),
]
