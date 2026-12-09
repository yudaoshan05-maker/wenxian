# -*- coding: utf-8 -*-
"""ch32 第 9 批：埃及报纸、杂志、出版技术（L192—L198）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

EG = "近东中东·埃及出版"

ITEMS = [
    card("C9668", "syrian-publishers-egyptian-press", "concept", "叙利亚出版商与埃及报业", "Syrian publishers and the Egyptian press", "L192",
         "英国控制较弱、叙利亚基督徒出版商聚集，使埃及成为繁荣的阿拉伯出版中心。",
         "Syrian Christian publishers made Egypt a vibrant Arabic publishing centre.",
         [("thesis", "L192", "尽管在英国的统治下，因为英国政府很少控制这些报纸、杂志、期刊以及书籍的出版发行，埃及的阿拉伯出版业繁荣发展"),
          ("context", "L192", "主要的出版商都是叙利亚人，他们大多信仰基督教，而且在埃及的数量十分巨大"),
          ("influence", "L192", "通过高水平的语言造诣、世俗观念、精湛的商业技巧，这些叙利亚出版商使得埃及成为一个繁荣的出版中心"),
          ("context", "L192", "正如亚密·阿亚隆（Ami Ayalon）所说，日报在19世纪80年代末期已经超过周报和月刊的地位，在1900年时，成为了新闻传播的主要工具")],
         section=EG),

    card("C9669", "syrian-founded-dailies", "publication", "叙利亚人创办的日报", "Syrian-founded dailies", "L192",
         "《金字塔报》《穆盖塔姆山》等领先刊物由叙利亚人在 1900 年前创立。",
         "Leading dailies such as al-Ahram were founded by Syrians.",
         [("bibliographic_boundary", "L192", "具有领先地位的刊物都由叙利亚人在1900年以前创立，如《金字塔报》（al-Ahram）和《穆盖塔姆山》（al-Muqattam）")],
         section=EG),

    card("C9670", "ali-yusuf", "person", "阿里·约瑟夫", "Ali Yusuf", "L192",
         "生卒不详，《支持者》创办人，穆斯林与反英观点聚集大量追随者。",
         "Ali Yusuf founded al-Mu'ayyad and attracted anti-British readers.",
         [("birth_death", "L192", "阿里·约瑟夫（Ali Yusuf，生卒不详）"),
          ("occupation", "L192", "约瑟夫（Ali Yusuf）曾在阿资哈尔（al-Azhar university）大学执教"),
          ("contribution_scope", "L192", "因其穆斯林及反英观点，聚集了大量的忠实追随者")],
         section=EG),

    card("C9671", "mustafa-kamil", "person", "穆斯塔法·卡米尔", "Mustafa Kamil", "L192",
         "1874—1908 年，1900 年创办《旗帜》，支持民族主义观点。",
         "Mustafa Kamil founded the nationalist al-Liwa.",
         [("birth_death", "L192", "穆斯塔法·卡米尔（Mustafa Kamil, 1874—1908）"),
          ("contribution_scope", "L192", "于1900年创刊发行《旗帜》（al-Liwa, The Banner），该刊物强烈支持民族主义的观点")],
         section=EG),

    card("C9672", "egypt-newspaper-boom-1900-1914", "event", "埃及报纸激增 1900—1914", "Egyptian newspaper boom, 1900-1914", "L192",
         "1900—1914 年约 250 种新报纸在埃及创刊，主要集中于开罗。",
         "About 250 new papers were founded, mostly in Cairo.",
         [("date", "L192", "1900年至1914年时，期间大约有250种新报纸在埃及创刊，主要集中在开罗"),
          ("context", "L192", "虽然新闻出版业获得了巨大发展，但必须指出的是，埃及依然是一个农业大国，国民的识字率极低，仅有一小群人能够阅读这大量的报纸、杂志和书籍")],
         section=EG),

    card("C9673", "arabic-typewriter-fonts", "concept", "阿拉伯打字机字体", "Arabic typewriter fonts", "L192",
         "铅字样以誊抄体为基准，1911 年整行式排字机字符数量巨大降低效率。",
         "Naqsh-based type and large character sets slowed production.",
         [("thesis", "L192", "大部分阿拉伯打字机字体（铅字样）是在手写体“誊抄体”（Naqsh）的基础上发展而来，这种手写体被用作打印字体设计的标准"),
          ("context", "L192", "1911年，首个阿拉伯语印刷体出现并应用于整行式排字机，但数量巨大的字符延长了生产时间")],
         section=EG),

    card("C9674", "sheila-blair", "person", "希拉·布莱尔", "Sheila Blair", "L192",
         "书法史家，指出阿拉伯印刷铸条设备由 180 键减少至 90 键但损失美感。",
         "Sheila Blair documented the loss of beauty in reduced Arabic keyboards.",
         [("occupation", "L192", "书法史家希拉·布莱尔（Sheila Blair）"),
          ("contribution_scope", "L192", "指出，最初的阿拉伯印刷铸条设备有180个键，后来减少至90个，但这损失了字体的美感")],
         section=EG),

    card("C9675", "nabih-jaroudi-type-design", "concept", "纳比·迦罗迪字体设计", "Nabih Jaroudi's type design", "L192",
         "著名书法家纳比·迦罗迪设计阿拉伯印刷字型。",
         "Nabih Jaroudi designed the Arabic printing types.",
         [("thesis", "L192", "这些字型是由著名书法家纳比·迦罗迪（Nabih Jaroudi，生卒不详）设计的")],
         section=EG),

    card("C9676", "newspaper-layout-and-illustration", "concept", "报纸版式与插图", "Newspaper layout and illustration", "L194",
         "20 世纪 20 年代前报纸模仿西方版式，书法报头、大字标题、专栏与广告渐次加入插图。",
         "Western-style layouts added calligraphic mastheads and illustrated ads.",
         [("thesis", "L194", "在20世纪20年代以前，报纸尚未开始广泛使用图片，版式设计上模仿西方，在头版页，顶部大多是由书法家绘制的报头，接下来是大字标题，然后是刊登的专栏"),
          ("evolution", "L194", "这些报纸上也开始刊登广告，早期只有印刷，之后开始加入插图"),
          ("context", "L194", "规模较大的报纸开始建立团队，如专业写作、商业运营、生产及设计等")],
         section=EG),

    card("C9677", "electric-rotary-press-1906", "event", "1906 年电力轮转印刷机", "Electric rotary press, 1906", "L194",
         "阿里·约瑟夫最早用电力轮转印刷机替代手动或蒸汽动力印刷机。",
         "Ali Yusuf adopted the electric rotary press in 1906.",
         [("participants", "L194", "亚密·阿亚隆（Ami Ayalon）指出，1906年，阿里·约瑟夫（Ali Yusuf）最早使用电力轮转印刷机代替了手动或者蒸汽动力的印刷机")],
         section=EG),

    card("C9678", "weeklies-and-magazines-egypt", "concept", "埃及周刊与杂志", "Egyptian weeklies and magazines", "L196",
         "周刊、月刊与杂志覆盖政治、科学、艺术，《公报》《新月》从贝鲁特迁至开罗。",
         "Weeklies and magazines broadened the Egyptian press market.",
         [("thesis", "L196", "和报纸的普及相伴而生的还有周刊、月刊以及杂志，涵盖了从政治到科学和艺术的日常生活的方方面面"),
          ("context", "L196", "早期的杂志包括《公报》（al-Muqtataf, The Bulletin）和《新月》（al-Hilal, The Crescent）"),
          ("context", "L196", "《公报》由来自叙利亚的基督徒于1876年在贝鲁特创刊，8年后迁址至开罗")],
         section=EG),

    card("C9679", "al-hilal-magazine", "publication", "《新月》杂志", "Al-Hilal", "L196",
         "可能首个埃及大众画报杂志，由新月出版公司运营，政治社会议题以轻松方式呈现。",
         "Al-Hilal was likely Egypt's first mass illustrated magazine.",
         [("title_original", "L196", "《新月》（al-Hilal, The Crescent）"),
          ("publisher", "L196", "后来成为新月出版公司（Dar al-Hilal）一部分的《新月》杂志，可能是第一个埃及的大众画报杂志，新月出版公司（Dar al-Hilal）由扎依丹（Zaidan）和他的两个儿子负责运营"),
          ("contents", "L196", "和其他出版物一样，《新月》所讨论的政治和社会问题都以一种并不十分严肃的方式进行")],
         section=EG),

    card("C9680", "jurji-zaidan", "person", "朱瑞·扎依丹", "Jurji Zaidan", "L196",
         "1861—1914 年，1892 年创办《新月》，家族运营新月出版公司。",
         "Jurji Zaidan founded al-Hilal and a family publishing firm.",
         [("birth_death", "L196", "朱瑞·扎依丹（Jurji Zaidan, 1861—1914）"),
          ("contribution_scope", "L196", "于1892年创办，也由贝鲁特迁至开罗")],
         section=EG),

    card("C9681", "al-hilal-visual-and-advertising", "concept", "《新月》视觉与广告", "Al-Hilal visuals and advertising", "L198",
         "引入时尚、运动、旅游与电影内容，高质量插图为广告商提供视觉机会。",
         "Al-Hilal's illustrated format opened space for visual advertising.",
         [("thesis", "L198", "《新月》（Al-Hilal）率先引入了时尚、运动、旅游和电影的内容，并采用具有吸引力的版式设计来展示，配有高质量的插图、卡通图片和照片"),
          ("influence", "L198", "类似《新月》（Al-Hilal）这样拥有较高的印刷标准、图片展示方式的插图类杂志，为广告商提供了机会，他们可以刊登更具视觉内容的广告")],
         section=EG),
]
