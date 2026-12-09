# -*- coding: utf-8 -*-
"""ch32 第 23 批：希伯来印刷术与拉丁化争论（L629—L671）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "近东中东·希伯来印刷术"

ITEMS = [
    card("C9871", "hebrew-revival-ben-yehuda", "person", "埃利泽·本·耶胡达", "Eliezer Ben Yehuda", "L629",
         "立陶宛移民，推动希伯来语成为沟通巴勒斯坦犹太人的现世语言。",
         "Lithuanian immigrant who revived spoken Hebrew in Palestine.",
         [("contribution_scope", "L629", "希伯来语得到广泛使用，得益于19世纪晚期从立陶宛移民来到耶路撒冷的埃利泽·本·耶胡达（Eliezer Ben Yehuda, 1858—1922）。")],
         section=PS),

    card("C9872", "hebrew-typewriters", "concept", "希伯来语打字机", "Hebrew typewriters", "L629",
         "1914年德国Wanderer-Werke售希伯来文打字机，30年代雷明顿推出。",
         "German and American firms marketed Hebrew typewriters by the 1930s.",
         [("context", "L629", "1914年，配有希伯来文字的打字机已经由Wanderer-Werke在德国出售，到了20世纪30年代，美国的打字机制造商雷明顿（Remington）也向市场推出了希伯来语的打字机。")],
         section=PS),

    card("C9873", "hebrew-official-language", "event", "希伯来语成为官方语言", "Hebrew as official language", "L631",
         "第二次移民潮中推广，特拉维夫公示语用希伯来语，英托管时列为三大官方语言。",
         "Hebrew expanded in the Second Aliyah and became an official Mandate language.",
         [("context", "L631", "希伯来语的使用在第二次犹太人移民潮期间得到了扩展，在此期间，许多公开会议和活动都频繁使用希伯来语，特拉维夫市建立后进一步促进了它的发展，那里所有的公示语和公告使用的都是希伯来语，当地居民也被积极鼓励使用。"),
          ("result", "L631", "英国获得巴勒斯坦托管权后，希伯来语、阿拉伯语和英语被确定为巴勒斯坦的三大官方语言。")],
         section=PS),

    card("C9874", "ashkenazi-hebrew-type", "concept", "德系希伯来字体", "Ashkenazi Hebrew type", "L637",
         "15世纪受哥特黑体影响成希伯来粗体，18世纪末迪多特波多尼模板使字母难读。",
         "Ashkenazi type shaped by Gothic; Didot and Bodoni models hindered legibility.",
         [("thesis", "L637", "15世纪，希伯来字体以德系犹太风格（Ashkenazi style）闻名，受哥特式黑体字的影响，最后形成了希伯来粗体字（见第6章）。"),
          ("critique", "L637", "在18世纪末，迪多特（Didot）和波多尼（Bodoni）样式成为希伯来语设计的模板，受到这两种字体的横画粗、竖画细的并不适当的影响，希伯来文字难以阅读。")],
         section=PS),

    card("C9875", "frank-ruhl-typeface", "term", "Frank-Rühl 字体", "Frank-Rühl typeface", "L639",
         "1908年弗兰克为莱比锡Rühl铸字厂设计，修正横竖反差，成流畅圆衬线字体。",
         "A 1908 reform typeface with rounded serifs and softer stroke contrast.",
         [("definition", "L639", "Frank-Rühl 是早期对印刷字体进行的改革，这是 1908 年由拉斐尔·弗兰克（Raphael Frank，生卒不详）为莱比锡城的 Rühl Schriftgiesserei 设计的字体，1918 年被贝特霍尔铸造厂（Berthold Foundry）收购（图 32.39）。"),
          ("scope_note", "L639", "Frank-Rühl 字体改正了 19 世纪希伯来字体横竖笔画的极大反差，创造出了带有圆形衬线的更加流畅的字体。"),
          ("influence", "L639", "Frank-Rühl 摆脱了格式化的因袭，并成为在德国、巴勒斯坦和以色列多年来广泛使用的希伯来字体。")],
         section=PS),

    card("C9876", "francesca-baruch", "person", "弗朗西斯卡·巴鲁克", "Francesca Baruch", "L641",
         "1933年移居巴勒斯坦，在柏林学图形设计与刻字，设计Stam与Schocken-Baruch字体。",
         "Emigrant of 1933 who designed Stam and Schocken-Baruch typefaces.",
         [("birth_death", "L641", "弗朗西斯卡·巴鲁克（Francesca Baruch, 1901—1989）"),
          ("education", "L641", "在柏林的艺术学院（Kunstgewerbeschule）学习图形设计和刻字，1933年移民巴勒斯坦。"),
          ("contribution_scope", "L641", "20世纪20年代期间，巴鲁克在德国的出版社（Schocken Verlag）工作，出版社是一位犹太人开设的，出版了一些希伯来文本，以及使用德语和希伯来语写成的双语文本。"),
          ("contribution_scope", "L641", "为出版社工作时，她在早期意大利画家们的西班牙系犹太人字母的基础上设计了 Schocken-Baruch 字体，而并不是基于阿什肯纳兹犹太人（Ashkenazic）字母的斯塔姆字体。")],
         section=PS),

    card("C9877", "two-hebrew-type-trends", "concept", "希伯来字体两大趋势", "Two trends in Hebrew type", "L641",
         "弗兰克与巴鲁克代表保留衬线与借鉴传统字母两种现代希伯来字体趋势。",
         "Frank and Baruch represent serif retention and traditional letter borrowing.",
         [("thesis", "L641", "弗兰克（Frank）和巴鲁克（Baruch）的字体代表现代希伯来字体设计的两个趋势，即保留衬线字体（serifs）和借鉴传统希伯来字母。"),
          ("context", "L641", "然而，Frank-Rühl 字体与斯坦利·莫里森（Stanley Morison）设计的罗马字体（Times Roman）相比，也具有重要意义。"),
          ("critique", "L641", "Frank-Rühl 字体并不是直接从历史起源发展来的，弗朗西斯卡·巴鲁克设计的字体也是如此。")],
         section=PS),

    card("C9878", "sans-serif-hebrew-trend", "concept", "无衬线希伯来趋势", "Sans-serif Hebrew trend", "L643",
         "第二个趋势放弃传统样式，基于风格派、包豪斯及Akzidenz Grotesk等无衬线体。",
         "A second trend abandoned tradition via De Stijl, Bauhaus and Akzidenz Grotesk.",
         [("thesis", "L643", "第二个趋势是无衬线体（san serif）希伯来字母表对传统样式的放弃。"),
          ("context", "L643", "最早的设计基于20世纪20年代的先锋派字母表，比如荷兰风格派（De Stijl）、包豪斯（Bauhaus）那种粗细均匀的字体风格（Akzidenz Grotesk）。"),
          ("context", "L643", "Akzidenz Grotesk是第一批流行起来的无衬线体（san serif）字体，1898年发行，20世纪20年代发行的无衬线体（san serif）字体还有Gill Sans和Futura。")],
         section=PS),

    card("C9879", "irshay-haim-lettering", "concept", "埃沙依方形无衬线与哈伊姆字母", "Irshay's square sans-serif and Haim letter", "L645",
         "1927年为《明天》设计方形无衬线体，遭抨击仍续作，创哈伊姆新字母未成字体。",
         "Irshay's 1927 square sans-serif for Ha Mahar and his unrealized Haim letters.",
         [("context", "L645", "在巴勒斯坦，潘沙耶·埃沙依（Pesach Irshay）于1927年左右为阿维格多·哈梅瑞（Avigdor Hameiri）的文学杂志《明天》（Ha Mahar）的标题设计了方形无衬线字体（san serif）。"),
          ("critique", "L645", "尽管一些宗教领袖和《以色列国土报》（Haaretz）抨击他背离了传统的书法风格，潘沙耶·埃沙依仍然勇往直前地继续创作无衬线体的希伯来字体。"),
          ("contribution_scope", "L645", "他还为无衬线体（san serif）希伯来字母表设计了一些新的字母，并用诗人哈伊姆·克罗克马尔·比亚利克（Haim Nachman Bialik）的名字将新的字母命名为哈伊姆（Haim），但是这些设计从来没有成为一种字体。")],
         section=PS),

    card("C9880", "jan-lewitt", "person", "扬·勒维特", "Jan LeWitt", "L647",
         "波兰图形艺术家，1929年设计哈伊姆无衬线字体，由横竖线加角度构成字母。",
         "Polish artist who designed the Haim typeface in 1929.",
         [("contribution_scope", "L647", "1929年，波兰图形艺术家扬·勒维特（Jan LeWitt, 1907—1991）设计了一种与无衬线字体（san serif）相仿的字体，并同样命名为哈伊姆。"),
          ("active_period", "L647", "勒维特曾在1927年来到特拉维夫，停留大约一年半的时间，之后回到华沙。")],
         section=PS),

    card("C9881", "haim-typeface-influence", "term", "哈伊姆字体", "Haim typeface", "L659",
         "定义现代希伯来印刷术新方向，以笔画角度联结欧洲先锋派、区别传统手写体。",
         "A typeface defining modern Hebrew printing via European avant-garde angles.",
         [("definition", "L659", "有一段时间，哈伊姆字体是唯一一种和Gill Sans或Futura一样被广泛使用（尤指被商业艺术家使用）的希伯来字体。"),
          ("influence", "L659", "它定义了现代希伯来印刷术的新方向，在它的带领下，托管时期和以色列建国后相继出现了多种无衬线（san serif）字体。"),
          ("scope_note", "L659", "哈伊姆之所以有如此深刻的影响，主要是因为它的笔画角度将其与欧洲先锋派联系起来，而有别于传统的希伯来手写体和印刷体。")],
         section=PS),

    card("C9882", "aharoni-typeface", "term", "Aharoni 字体", "Aharoni typeface", "L661",
         "1932年阿哈若尼创作，保留哈伊姆均匀度但以柔和曲线代锋利角度。",
         "A 1932 type softening Haim's angles with curves.",
         [("definition", "L661", "另一种较为流行的无衬线字体是 Aharoni，它是由波兰艺术家图维亚·阿哈若尼（Tuvia Aharoni，生卒不详）在 1932 年创作完成的。"),
          ("scope_note", "L661", "Aharoni 保留了哈伊姆的横竖线均匀度，用柔和的曲线代替了哈伊姆的锋利角度。"),
          ("critique", "L661", "最终，Aharoni 的混合并不成功，其匀称的粗线和柔和曲线看起来并不匹配。")],
         section=PS),

    card("C9883", "other-modern-hebrew-types", "concept", "其他现代希伯来字体", "Other modern Hebrew typefaces", "L663",
         "30年代Miryam、Sapir等未及哈伊姆成功，希尔亦设计希伯来衬线体。",
         "Miryam, Sapir and Gill types of the 1930s met with less success.",
         [("context", "L663", "其他现代的有衬线（serif）和无衬线（san serif）希伯来字体在20世纪30年代被设计出来，但是没有一个像哈伊姆那样成功。"),
          ("context", "L663", "这些无衬线（san serif）字体包括Miryam字体（拉斐尔·弗兰克Raphael Frank设计）、Sapir（匿名设计师设计）——这是一种有缺陷的字体，使用的是均匀的细线条，对最初的希伯来字母进行了明显的变形，使其符合基于希腊字母先锋派实验的形式主义推动下的现代设计风格。"),
          ("context", "L663", "埃里克·希尔（Eric Gill）在耶路撒冷期间也曾设计过现代风格的希伯来衬线体，但是仅在1950年由耶路撒冷铸造局（the Jerusalem Type Foundry）发行过。")],
         section=PS),

    card("C9884", "secular-hebrew-visual-evolution", "concept", "世俗希伯来视觉演变", "Secular Hebrew visual evolution", "L665",
         "衬线与无衬线实践见于广告海报路标，20—30年代视觉形式加速演变。",
         "Serif and sans-serif practice in ads and signs sped secular Hebrew's evolution.",
         [("thesis", "L665", "对衬线体（Serif）和无衬线字体（san serif）进行的实践，在广告和海报的设计中是显而易见的，特别是有些艺术家在电影海报中毫无顾忌地使用希伯来字母，以创造出过目难忘的效果。"),
          ("context", "L665", "现代的希伯来字母同样被用到了商店的标语和其他一些商业宣传画中。设计师们也在为路标创作一种标准化的字体。"),
          ("result", "L665", "在这一方面，世俗希伯来语的视觉形式在20世纪20年代和30年代加快了演变的过程，与特拉维夫市的现代化进程保持一致的步伐。")],
         section=PS),

    card("C9885", "ittamar-ben-avi", "person", "耶塔马·本-艾维", "Ittamar Ben-Avi", "L667",
         "本-耶胡达之子，拉丁化希伯来语强烈拥护者，1927年出书并办拉丁化报纸。",
         "Ben-Yehuda's son, a leading advocate of Latinizing Hebrew.",
         [("contribution_scope", "L667", "希伯来口语的支持者艾利泽·本-耶胡达（Eliezer Ben-Yehuda）的儿子耶塔马·本-艾维（Ittamar Ben-Avi, 1882—1943）是这一提议的强烈拥护者。"),
          ("contribution_scope", "L667", "1927年，本-艾维发行了一本用拉丁语写的希伯来语书籍《我的父亲》（Avi），这本书包括了一个希伯来字母列表以及各个字母对应的拉丁字母写法。")],
         section=PS),

    card("C9886", "hebrew-latinization-debate", "concept", "希伯来语拉丁化争论", "Hebrew Latinization debate", "L667",
         "宗教界抵制，《自由》等试验失败，内部难以就样式与直译达成一致。",
         "Religious resistance and internal disagreement doomed Latinization experiments.",
         [("thesis", "L667", "在希伯来语的现代化过程中，最彻底的一次改革是用拉丁字母代替希伯来字母的提议。"),
          ("critique", "L667", "宗教艺术界对于本-艾维用拉丁文字改写希伯来语的做法非常抵制，但是并没有妨碍到他做进一步的试验。"),
          ("result", "L667", "和之前的试验一样，《自由》同样只持续了很短的时间即以失败告终，这件事点燃了将希伯来字母拉丁化的运动。"),
          ("context", "L667", "除了强大的外部阻力，希伯来语拉丁化内部的一大阻碍，是很难在不同的支持者之间就样式和直译内容达成一致。")],
         section=PS),

    card("C9887", "schonfield-new-hebrew-typography", "work", "《新的希伯来印刷》", "The New Hebrew Typography", "L669",
         "1932年科恩菲尔德提出重设计希伯来字母，兼具拉丁字母大小写斜体灵活度。",
         "Schonfield's 1932 book proposing redesigned Hebrew letters with Latin flexibility.",
         [("author", "L669", "1932年，休·科恩菲尔德（J. Hugh J. Schonfield）在伦敦出版的《新的希伯来印刷》（The New Hebrew Typography）一书中还提出了另一个关键的提议。"),
          ("thesis", "L669", "科恩菲尔德声称传统的希伯来语无法纳入拉丁字母中的特有的大小写字母、斜体字和其他变形，因此他重新设计了希伯来字母，设计了一些新的字母图形来代替之前的字母，认为重新设计的字母表拥有同拉丁字母类似的灵活度。")],
         section=PS),

    card("C9888", "morison-latin-superiority", "person", "斯坦利·莫里森的拉丁优越论", "Stanley Morison on Latin superiority", "L671",
         "英国印刷商赞同科恩菲尔德，宣称拉丁字母因灵活理性而享征服权力。",
         "Morison endorsed Schonfield and argued for Latin letters' superiority.",
         [("contribution_scope", "L671", "在书籍的引进中，英国著名的印刷商斯坦利·莫里森（Stanley Morison）表示同意科恩菲尔德（Schonfield）的提议，暗示了“印刷时代的犹太人身份（Jew qua Jew）尚未到来”。"),
          ("contribution_scope", "L671", "莫里森鼓吹拉丁文字用于印刷业的优越性，并指出历史上的希伯来印刷商尚未达到印刷改革者弗朗西斯科·格利弗（Francesco Griffo）的高度，所以之前的字母表存在不足，不能在现代社会使用。")],
         section=PS),
]
