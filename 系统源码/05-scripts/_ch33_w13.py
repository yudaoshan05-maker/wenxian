# -*- coding: utf-8 -*-
"""ch33 第 13 批：报纸和杂志——激进报刊、白人报刊与西非出版（L334—L340）。"""
import _chapter_util as U
U.CHAPTER = "ch33"
U.CHAPTER_ZH = "非洲（1900—1945）"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "非洲·报纸和杂志"

ITEMS = [
    card("C10122", "workers-herald", "publication", "《工人先驱》", "Workers' Herald", "L334",
         "工商业工会创办的多语不定期激进报纸。",
         "A radical multilingual paper of the Industrial and Commercial Workers' Union.",
         [("contents", "L334", "《工人先驱》（Workers'Herald）是较为激进的报纸之一，它不定期地以四种语言发行。"),
          ("publisher", "L334", "1923年，工商业工会（the Industrial and Commercial Workers' Union）正式创刊该报纸")],
         section=PS),

    card("C10123", "industrial-and-commercial-workers-union", "institution", "工商业工会", "Industrial and Commercial Workers' Union", "L334",
         "1923年创办《工人先驱》，20年代后期成为最重要黑人政治组织。",
         "A union that became the most important Black political organisation by the late 1920s.",
         [("active_period", "L334", "到20世纪20年代后期，该工会已成为最重要的黑人政治组织。")],
         section=PS),

    card("C10124", "white-south-african-press", "concept", "南非白人报刊与采矿业", "White South African press and mining", "L336",
         "英语/南非荷兰语报刊多与采矿相关，首报由奴隶贩子创办。",
         "White newspapers tied to mining; the first paper founded by slave traders.",
         [("thesis", "L336", "也有许多报纸用英语和南非荷兰语为南非白人撰写文章，其中的大多数都与采矿业相联，如20世纪初首版发行的《兰德每日邮报》（the Rand Daily Mail）和《周日时光报》（the Sunday Times）。"),
          ("context", "L336", "比南非第一家报纸《开普敦公报与非洲广告主》（the Cape Town Gazette and African Advertiser）晚了近100年的时间，该报刊由两个奴隶贩子创办，于1800年出版发行。")],
         section=PS),

    card("C10125", "umlindi-we-nyanga", "publication", "Umlindi we Nyanga", "Umlindi we Nyanga", "L338",
         "1934年科萨语—英语月刊，战后成为图片型杂志。",
         "A 1934 Xhosa-English monthly that became a photographic magazine.",
         [("publication_year", "L338", "其中，Umlindi we Nyanga创办于1934年，是科萨语-英语的月刊，它由一家为南非市场生产产品的伦敦公司出版。"),
          ("contents", "L338", "虽然最初只是该公司产品的广告媒介，该月刊在第二次世界大战后重开，成为以新闻摄影照片、绘画和漫画为特点的图片型杂志。")],
         section=PS),

    card("C10126", "photo-news-experiments", "concept", "1930年代图片新闻试验", "1930s photo-news experiments", "L338",
         "版式少创新，少数报纸开始尝试图片新闻。",
         "Little layout innovation, with a few experiments in photo journalism.",
         [("thesis", "L338", "这些报纸在版式与印刷样式上很少有创新，除了《班图世界》，还有几家报纸在19世纪30年代开始尝试图片新闻。")],
         section=PS),

    card("C10127", "black-newspaper-entrepreneurship-east-west-africa", "concept", "东非与西非黑人报业机会", "Black newspaper entrepreneurship in East and West Africa", "L340",
         "英属东非西非的黑人报业机会多于南非。",
         "Black newspaper entrepreneurs had more opportunity in British East and West Africa.",
         [("thesis", "L340", "在东非和西非的英属殖民地，想要开展报纸业的黑人企业家比在南非拥有更多的机会。"),
          ("context", "L340", "在这些殖民地中，报纸出版业繁荣的地方有黄金海岸、塞拉利昂、乌干达和尼日利亚。")],
         section=PS),

    card("C10128", "pan-african-press-influences", "concept", "泛非洲报刊思想影响", "Pan-African influences on the press", "L340",
         "编辑受华盛顿、杜波依斯、布莱登与加维影响。",
         "Editors inspired by Washington, Du Bois, Blyden and Garvey.",
         [("thesis", "L340", "这些报纸的许多编辑是泛非洲民族主义的支持者，还有一些是受布克·华盛顿（Booker T. Washington）、W. E. B. 杜·波依斯（W. E. B. Du Bois）、爱德华·布莱登（Edward Blyden）和马库斯·加维（Marcus Garvey）的激励，特别是加维的报纸《黑人世界》。")],
         section=PS),

    card("C10129", "joseph-casely-hayford", "person", "约瑟夫·卡斯李-福德", "Joseph Casely-Hayford", "L340",
         "联合创办《黄金海岸领袖》，该报1902至30年代发行。",
         "Co-founder of the Gold Coast Leader, issued from 1902 to the 1930s.",
         [("contribution_scope", "L340", "在黄金海岸，约瑟夫·卡斯李-福德（Joseph Casely-Hayford）联合创办了《黄金海岸领袖》，该报纸在1902年到30年代期间公开发行。")],
         section=PS),

    card("C10130", "sierra-leone-press-landscape", "concept", "塞拉利昂报刊群", "Sierra Leone press landscape", "L340",
         "《塞拉利昂周刊》《奥罗拉》《哨兵》各有编辑与取向。",
         "Three papers edited by May, Betts and Johnson.",
         [("context", "L340", "在塞拉利昂，有克拉迪亚斯·梅（J. Claudius May）的制作精良的《塞拉利昂周刊》，欧内斯特·班茨（Ernest Beoku Betts）创办的《奥罗拉》，彻底的劳工激进分子华莱士·约翰逊（Wallace Johnson）创立的《哨兵》。")],
         section=PS),

    card("C10131", "nigerian-press-1880-1937", "concept", "尼日利亚报刊1880—1937", "Nigerian press, 1880–1937", "L340",
         "51份报纸，杰克逊与威廉姆斯持反帝立场。",
         "Fifty-one papers, with Jackson and Williams taking anti-imperial stances.",
         [("context", "L340", "在尼日利亚，1880年至1937年之间共发行了51份报纸。"),
          ("context", "L340", "第一批建立的有约翰·杰克逊（John Payne Jackson）的《拉各斯周录》，该报纸很早就持有反帝主义立场。"),
          ("context", "L340", "同时期的另一个重要刊物是由乔治·威廉姆斯（George Alfred Williams）创办的《拉各斯标准》，他年轻时学过印刷艺术。"),
          ("context", "L340", "像杰克逊一样，威廉姆斯也采取强硬的反帝国主义的立场，也受到了爱德华·布莱登（Edward Blyden）的泛非主义的影响。")],
         section=PS),

    card("C10132", "nnamdi-azikiwe", "person", "纳姆迪·阿兹珂瓦", "Nnamdi Azikiwe", "L340",
         "1937年创办《西非飞行员》，为泛非思想支持者。",
         "Founder of the West African Pilot in 1937 and a Pan-Africanist.",
         [("contribution_scope", "L340", "在1937年，作为泛非思想的坚强支持者纳姆迪·阿兹珂瓦（Dr. Nnamdi Azikewe）创办了另一个尼日利亚报纸《西非飞行员》。")],
         section=PS),

    card("C10133", "european-owned-east-african-press", "concept", "欧洲人所有的东非报刊", "European-owned East African press", "L340",
         "《尼亚萨时报》《乌干达阿格斯》传达白人殖民者声音。",
         "European-owned papers voiced white settler interests.",
         [("thesis", "L340", "《尼亚萨时报》和《乌干达阿格斯》等其他报纸系欧洲人所有，传达着在东非的白人殖民者的声音。"),
          ("context", "L340", "1916年，尼日尔公司和其他欧洲贸易公司一起投资了西非出版公司，而该公司出版了一本期刊《西非》。")],
         section=PS),
]
