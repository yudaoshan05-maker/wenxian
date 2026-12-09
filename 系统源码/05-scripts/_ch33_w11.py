# -*- coding: utf-8 -*-
"""ch33 第 11 批：文字、出版社与音节文字（L288—L316）。"""
import _chapter_util as U
U.CHAPTER = "ch33"
U.CHAPTER_ZH = "非洲（1900—1945）"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "非洲·文字与出版起步"

ITEMS = [
    card("C10094", "african-literacy-languages", "concept", "非洲读写与语言", "African literacy and languages", "L288",
         "口头语言众多，伊斯兰传播使许多人学阿拉伯语，埃塞俄比亚用古埃塞文字。",
         "Oral languages abounded; Islam spread Arabic literacy and Ge'ez in Ethiopia.",
         [("thesis", "L288", "尽管整个非洲大陆的部落群体使用了大量的口头语言，但文本的制作经历了漫长的历史，首先是手工制作，然后是机械手段。"),
          ("context", "L288", "经过数世纪的伊斯兰教传播，特别是在撒哈拉和西非，许多非洲人学会了阿拉伯语的读写。"),
          ("context", "L288", "在埃塞俄比亚，在古埃塞俄比亚文字（the ancient Ge'ez script）被用作书写方式之前，阿姆哈拉语（Amharic）作为口头语存在了数个世纪（图33.07）。")],
         section=PS),

    card("C10095", "missionary-presses", "concept", "传教出版社", "Missionary presses", "L294",
         "出版社主为传播基督教，传教士18世纪末起频繁，企业与殖民政府亦设出版社。",
         "Presses mainly spread Christian doctrine from the late 18th century.",
         [("thesis", "L294", "用于各种用途的出版社创立起来。其主要目的是传播基督教教义，这项工作由各传教协会和组织完成。"),
          ("context", "L294", "在15世纪，一些传教士去了非洲，传教活动从18世纪末变得频繁，持续到19世纪末20世纪初。"),
          ("context", "L294", "其他设立出版社的团体是外国企业以及殖民政府。")],
         section=PS),

    card("C10096", "sierra-leone-company-press", "institution", "塞拉利昂公司印刷机", "Sierra Leone Company press", "L294",
         "1794进口印刷机，出安哥拉期刊与南非商业广告报，仅代表外国企业利益。",
         "A trading company imported a press in 1794 for foreign interests.",
         [("active_period", "L294", "进行农产品交易的塞拉利昂公司，早在1794年就进口了一台印刷机。"),
          ("collections", "L294", "这些企业的出版物有安哥拉期刊《安哥拉商业》（O Comercio de Loanda, 1867）、莫桑比克和南非的《南非商业广告报》（the South African Commercial Advertiser）。"),
          ("critique", "L294", "但是这些出版物仅代表国外企业利益，并非出自当地文化。")],
         section=PS),

    card("C10097", "portuguese-official-press-1836", "event", "葡萄牙官方出版社法令", "Portuguese official press decree", "L296",
         "1836法令殖民地政府设本地出版社发官方公告，1842执行佛得角首设。",
         "A 1836 decree requiring colonial presses for official notices.",
         [("date", "L296", "1836年，葡萄牙政府颁布了一项法令，为了官方公告（Boletins Oficiais）以及其他文件的颁布，殖民地政府应该拥有在当地的出版社。"),
          ("result", "L296", "这项法令直到1842年才执行，当时佛得角（Cape Verde）成立了第一家出版社，随后1845年在安哥拉、1854年在美国分别成立了一家出版社。"),
          ("context", "L296", "葡萄牙可能是第一个在其殖民地创立官方出版物的殖民政府。")],
         section=PS),

    card("C10098", "french-language-colonial", "concept", "法语殖民推行", "French language imposition", "L298",
         "殖民者语言教学融当地人入殖民系统，法国不容本土语言，学校重点推法语。",
         "Colonial language teaching integrated locals into the system.",
         [("thesis", "L298", "欧洲语言的传播有不同的来源，特别是殖民政府需要一些初级职员办公，殖民者的语言教学是把当地人融入殖民系统的一种方式。"),
          ("context", "L298", "例如，法国殖民地管理者无法容忍本土语言，在殖民地学校重点推行法语教学。")],
         section=PS),

    card("C10099", "ahmadou-diagne", "person", "阿哈马杜·迪亚涅", "Ahmadou Mapaté Diagne", "L298",
         "非洲作家用法语创作，1920《马利克的三个遗嘱》或为首位黑人用殖民语言的小说。",
         "An African writer whose French novel was perhaps the first of its kind.",
         [("contribution_scope", "L298", "因此，非洲作家如阿哈马杜·迪亚涅（Ahmadou Mapaté Diagne）的早期文学创作用的是法语，他在1920年出版了《马利克的三个遗嘱》（Les trois volontés de Malic）。"),
          ("result", "L298", "迪亚涅的小说也许是第一个由非洲黑人创作的使用殖民地语言的小说。")],
         section=PS),

    card("C10100", "southern-africa-mission-presses", "concept", "南非传教出版", "Missionary publishing in Southern Africa", "L300",
         "卫理公会用茨瓦纳语科萨语，圣公会入传教地，1837创最早报纸，1844班图杂志。",
         "Methodists and Anglicans introduced vernacular presses in Southern Africa.",
         [("context", "L300", "在非洲南部，卫斯理卫理公会（Wesleyan Methodists）和公理会（Congregationalists）教友在茨瓦纳语（the Tswana，南非班图族人）的传教场所内部和开普殖民地使用科萨语（Xhosa，居住在开普敦的牧民）的人群中，引进了一些出版物，而圣公会教徒（the Anglicans）在19世纪六七十年代也将一些出版物带到了几个传教地中。"),
          ("active_period", "L300", "卫理公会在1837年至1841年创造了已知最早的非洲南部报纸——《新闻发布者》（Umshumayeli Wendaba）。"),
          ("active_period", "L300", "1844年发行的《晨光》（Ikhwezi）是一本班图（Bantu）杂志。")],
         section=PS),

    card("C10101", "two-mission-press-centers", "concept", "两大传教出版中心", "Two mission press centers", "L302",
         "勒弗戴尔社1861英科萨语，莫里亚印刷厂1874用45种语言面向撒哈拉以南。",
         "Lovedale and Morija presses served Southern Africa in many languages.",
         [("thesis", "L302", "在19世纪后期，对于促进南非本土人传教出版物发展起到重大作用的是两大主要中心，一个是开普殖民地的勒弗戴尔，1861年长老会在此创办勒弗戴尔传教出版社；另外一个是巴苏陀兰的莫里亚，1874年巴黎福音传教士协会在这里建立莫里亚印刷厂。"),
          ("context", "L302", "勒弗戴尔传教出版社印刷的材料主要使用英语和科萨语，而莫里亚印刷厂出版的书籍、小册子和期刊等却用到多达45种语言，面向整个撒哈拉以南非洲的殖民地。")],
         section=PS),

    card("C10102", "chaka", "work", "《沙卡》", "Chaka", "L302",
         "托马斯·姆弗罗塞索托语小说，1925巴黎福音传道会出版。",
         "A Sesotho novel published in 1925.",
         [("title_original", "L302", "托马斯·姆弗罗（Thomas Mfolo）使用塞索托语写的小说《沙卡》（Chaka），于1925年由巴黎福音传道会出版。")],
         section=PS),

    card("C10103", "samuel-crowther", "person", "塞缪尔·克罗塞", "Samuel Crowther", "L304",
         "获释奴隶，译圣经时用罗马字母书写约鲁巴语使其获书写形式。",
         "A freed slave who wrote Yoruba in Roman script for Bible translation.",
         [("contribution_scope", "L304", "在这本杂志发行的几年前，一名被释放的奴隶塞缪尔·克罗塞（Samuel Crowther, 1809—1891）在翻译圣经时，使用罗马字母来书写约鲁巴语，使得约鲁巴语获得了书写的形式。")],
         section=PS),

    card("C10104", "iwe-irohim", "publication", "Iwe Irohim 杂志", "Iwe Irohim", "L304",
         "1859年发行的约鲁巴语杂志。",
         "A Yoruba-language magazine issued in 1859.",
         [("active_period", "L304", "Irohim 于 1859 年发行。")],
         section=PS),

    card("C10105", "ethiopia-government-press-1911", "institution", "埃塞俄比亚政府出版社", "Ethiopian government press", "L306",
         "1863引印刷机，1911孟尼利克二世建政府出版社，为现代化项目一部分。",
         "Menalik II founded a government press in 1911 as part of modernization.",
         [("active_period", "L306", "第一台印刷机在1863年被引进到埃塞俄比亚，但直到1911年莫纳利克二世（Menalik）才建立了一个政府出版社，这为以后出版业的发展提供了主要动力。"),
          ("context", "L306", "莫纳利克国王的政府出版社只是他广泛的现代化项目的一部分，其他还包括现代化的桥梁和现代公路建设、电报线架设、国家银行和邮政系统的建立，以及医院、西式学校和酒店的开放。")],
         section=PS),

    card("C10106", "berhanena-salam-press", "institution", "光与和平出版社", "Berhanena Salam", "L308",
         "海尔塞拉西1923宫办摄政王出版社，古埃塞与阿姆哈拉语出宗教书与报纸，30员工皆埃塞人。",
         "Haile Selassie's palace press issuing religious books and newspapers.",
         [("active_period", "L308", "1923年，他在皇宫里创办了自己的出版社。当时被称为摄政王出版社，后更名为“光与和平”（Berhanena Salam）。"),
          ("collections", "L308", "出版社用古埃塞俄比亚语和阿姆哈拉语出版了众多宗教书籍，还有一些公共和私人组织的文件以及报纸。30名员工都是埃萨俄比亚人。"),
          ("context", "L308", "1935年意大利入侵，在亚的斯亚贝巴（埃塞俄比亚首都）共有7家出版社。")],
         section=PS),

    card("C10107", "prewar-african-print-design", "concept", "战前非洲印刷设计", "Pre-war African print design", "L310",
         "二战前出版物少设计感，插图少排版保守，字体国外引进纸张差。",
         "Pre-war African printing showed little design input and poor materials.",
         [("thesis", "L310", "总体而言，二战前在非洲印制的书籍、小册子、报纸和其他出版物显示出很少的设计感或几乎没有设计参与。"),
          ("context", "L310", "插图作品很少，排版倾向于按照最保守的惯例处理页面布局。字体是从国外引进，可供选择的字体种类有限。纸张质量往往也不尽人意。")],
         section=PS),

    card("C10108", "african-syllabaries", "concept", "非洲音节文字", "African syllabaries", "L312",
         "除罗化阿文化外非洲人创音节表：索马里坎纳德1921、门德语卡马拉195字符等。",
         "Africans devised syllabaries alongside Roman and Arabic scripts.",
         [("thesis", "L312", "除了把口头语言翻译成罗马文字（如 Samuel Crowther 项目），或翻译成阿拉伯字母外，还有一些非洲人发起的创建由音标组成的音节表计划。"),
          ("context", "L312", "1921年索马里学者坎纳德（Yaasiin Cismaan Kenadiid, 1919—1988）创建了索马里语音节表，不过并未被广泛使用。"),
          ("context", "L312", "另外一些由个人发明的音节表，例如卡马拉（Kisimi Kamara, 1890—1962），萨拉里昂的一位穆斯林裁缝，他在1921年为门德语创造了195个字符的音节表"),
          ("context", "L312", "利比里亚的巴萨人拥有一种被称为“瓦赫”（Vah）的较为古老的书写形式，是巴萨人发明的最初用来逃避奴隶贸易的书写音节表。")],
         section=PS),

    card("C10109", "bamum-script-njoya", "concept", "巴姆穆文字", "Bamum script", "L314",
         "恩乔亚国王与大臣发明SHü-mom文字记史创日历，配艺术家图像，一战后被法摧毁。",
         "King Njoya's Bamum script was destroyed after the French took Cameroon.",
         [("thesis", "L314", "使用音节进行的最广泛的出版计划，是兴建于19世纪末的喀麦隆（Cameroon）巴姆穆王国（Bamum Kingdom，最初是德国殖民地）。"),
          ("contribution_scope", "L316", "和他的大臣们不仅发明了文字，而且还用它记录了大量的关于人民的历史手稿。"),
          ("context", "L316", "他还创造了日历，保持行政记录，并撰写了一部著作，被萨奇·马弗恩迪克瓦（Saki Mafundikwa）拿来与印度圣经（Kama Sutra）相媲美，上述这些均采用了一种叫作“SHü-mom”的写作系统。"),
          ("result", "L316", "一战后，法国人从德国人手里争夺喀麦隆时，他们摧毁了恩乔亚国王发明的印刷出版系统，摧毁了他的图书馆，焚烧了很多他的著作。")],
         section=PS),
]
