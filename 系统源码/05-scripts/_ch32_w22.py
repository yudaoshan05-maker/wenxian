# -*- coding: utf-8 -*-
"""ch32 第 22 批：特拉维夫电影海报（L610—L625）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

PS = "近东中东·特拉维夫电影海报"

ITEMS = [
    card("C9859", "eden-cinema-1914", "building", "伊甸园电影院", "Eden Cinema", "L610",
         "特拉维夫第一家电影院，建于1914年。",
         "Tel Aviv's first cinema, built in 1914.",
         [("building_type", "L610", "特拉维夫市的第一家电影院伊甸园（Eden）"),
          ("built_when", "L610", "建于1914年。")],
         section=PS),

    card("C9860", "zionist-attitude-to-cinema", "concept", "犹太复国主义对电影态度", "Zionist attitudes to cinema", "L610",
         "态度褒贬不一，有人认为电影消磨时间，更支持文学诗词艺术。",
         "Zionists were divided, some dismissing film as time-wasting.",
         [("thesis", "L610", "尽管电影院最终成为了特拉维夫文化的一个必不可少的部分，但早期的犹太复国主义者对此的态度褒贬不一。"),
          ("critique", "L610", "但是，一些犹太复国主义者认为电影是一种消磨时间的方式，更愿意支持文学、诗词、影剧院和艺术。")],
         section=PS),

    card("C9861", "early-tel-aviv-cinemas", "institution", "特拉维夫早期影院", "Early Tel Aviv cinemas", "L610",
         "奥斯菲尔、歌剧院、雷纳公园等，商人相信能为电影娱乐创造观众。",
         "Ophir, Opera Mograbi and Rena Park cinemas built for film audiences.",
         [("official_name", "L610", "这些影院包括奥斯菲尔（the Ophir）、歌剧院（the Opera Mograbi）和雷纳公园（the Rena Park）。"),
          ("context", "L610", "显而易见的是，建立了最早一批电影院的热心的商人相信他们能为电影娱乐业创造观众")],
         section=PS),

    card("C9862", "imported-films-limit", "concept", "电影依赖进口", "Reliance on imported film", "L610",
         "电影全依赖进口，导演演员未成为新文化一部分，有声片后观众感受与祖国联系。",
         "Films were all imported; sound film let audiences feel tied to homelands.",
         [("thesis", "L610", "多年来，电影一直有一个弊端，全部依赖进口；因此导演、演员并没有成为大多犹太复国主义者为之奋斗的新文化的一部分。"),
          ("context", "L610", "这里的电影都是从美国、欧洲和苏联引进的。"),
          ("result", "L610", "特拉维夫市的外国影片比较吸引人的地方，尤其是有声电影出现以后，在于很多观众在看电影的过程中感受到了与他们的祖国的联系。")],
         section=PS),

    card("C9863", "cinema-poster-advertising", "concept", "影院海报宣传", "Cinema poster advertising", "L617",
         "影院靠海报宣传每周影讯，初用传统希伯来文字，20年代末改用彩色图像。",
         "Cinemas used posters for weekly billings, shifting to color in the late 1920s.",
         [("thesis", "L617", "电影院依靠海报来宣传每周的影讯。"),
          ("evolution", "L617", "起初，这些海报采用传统的希伯来文字印刷，张贴在特拉维夫市的每一个开阔地带。20世纪20年代末，电影院使用彩色的图像和海报。")],
         section=PS),

    card("C9864", "tel-aviv-poster-artists", "concept", "电影海报艺术家群", "Tel Aviv poster artists", "L617",
         "埃廷格、基利波、希尔施等以海报与刻字技术知名，多为未入设计团体者。",
         "Ettinger, Gilboa, Hirsch and others known for posters and lettering.",
         [("context", "L617", "很少有人了解设计和制作这些海报的艺术家们。"),
          ("context", "L617", "例如埃利泽·埃廷格（Eliezer Ettinger，生卒不详）、戴维·基利波（David Gilboa, 1910—1976）、依瑞埃尔·希尔施（Israel Hirsch，生卒不详）、葛特索维兹（Gertsovitz）、塞斯勒维斯基（Zaslevsky）和塞特林（Zeitlin），主要因为他们的海报设计和富有创造力的刻字技术为人们所熟知，另外还包括一些没有加入图形设计团体的艺术家。")],
         section=PS),

    card("C9865", "linocut-technique", "term", "浮雕（油毡）技术", "Linocut technique", "L617",
         "将图画转到油毡表面雕刻，连续印刷交替片段创造混合或多种颜色。",
         "A relief print from linoleum producing mixed or multiple colors.",
         [("definition", "L617", "他们的海报使用了浮雕技术（linocut），将图画转移到油毡表面，由艺术家和技术人员雕刻，通过连续印刷的方式交替呈现出各个片段，从而创造出混合色系或多种颜色的图像。")],
         section=PS),

    card("C9866", "cairo-tel-aviv-poster-contrast", "concept", "开罗与特拉维夫海报对比", "Cairo versus Tel Aviv posters", "L619",
         "开罗推广埃及电影造国内明星，特拉维夫演员全为外国人，两者都求轰动浪漫。",
         "Cairo promoted local stars; Tel Aviv had foreign actors; both sought romance.",
         [("thesis", "L619", "特拉维夫市的电影海报与开罗的海报并没有相互影响，开罗是巴勒斯坦的另一个电影活动中心。"),
          ("context", "L619", "不同的是开罗的设计师设计海报是为了推广埃及电影，而并非外国电影；他们通过海报刻画的当地演员，创造了一众优秀的国内明星，而特拉维夫市的导演和演员全都是外国人。"),
          ("result", "L619", "不过，开罗和特拉维夫的艺术家都在寻求轰动效应和浪漫的图像来推广各自的电影。")],
         section=PS),

    card("C9867", "poster-foreign-influence", "concept", "海报的国外影响", "Foreign influence on posters", "L621",
         "受美国欧洲及苏联斯坦伯格兄弟影响，形象不同于广告中的新希伯来人。",
         "Influenced by US, Europe and the Stenberg Brothers, unlike 'new Hebrew' ads.",
         [("thesis", "L621", "很有可能，来自美国和欧洲的海报以及苏联的斯坦伯格兄弟（Stenberg Brothers）设计的海报影响了特拉维夫市的艺术家们。"),
          ("context", "L621", "从这个意义上说，特拉维夫市电影海报里的形象远远不同于“新希伯来人”，由弗朗兹（Franz Krausz）、鲁迪（Rudy Deutsch）、奥特（Otte Wallish）等设计师在广告和宣传海报中设计的形象。")],
         section=PS),

    card("C9868", "hstromberg-poster-themes", "concept", "电影海报主题类型", "Film poster themes", "L621",
         "煽情场景、主角画像、爱的场景；希尔施以强烈精神肖像表达戏剧化。",
         "Sentimental scenes, portraits and love; Hirsch used intense psychological portraiture.",
         [("thesis", "L621", "特拉维夫海报中的形象可以分为以下几种：煽情的场景、男女主角的单个或多个画像或爱的场景。"),
          ("context", "L621", "希尔施（Israel Hirsch）为《克佩尼克区的上尉》（The Captain from Köpenick）和《普多夫金在亚洲的暴风雨》（Pudovkin's Storm Over Asia）设计的几张海报，通过对单个人物的精神深处刻画强烈的画像，表达电影的戏剧化。")],
         section=PS),

    card("C9869", "ein-bischen-liebe-poster", "work", "《给你一些爱》海报", "Ein Bischen Liebe für Dich poster", "L621",
         "纽菲尔德电影海报，描绘主角画像并展示浮雕工艺浓郁色彩。",
         "A Neufield film poster showing the lead with rich linocut color.",
         [("visual_features", "L621", "马克斯·纽菲尔德（Max Neufield）的电影《给你一些爱》（Ein Bischen Liebe für Dich）的一幅海报同样描绘了主角的画像，另一方面也展示了浮雕印刷工艺带来的浓郁色彩（图32.38）。")],
         section=PS),

    card("C9870", "end-of-tel-aviv-poster-era", "event", "特拉维夫电影海报时代终结", "End of Tel Aviv film poster era", "L621",
         "30年代末彩色浮雕海报停制，影院老板改文字缩小尺寸，特色时代告终。",
         "Late 1930s color linocuts ceased as cinema owners shifted to text.",
         [("date", "L621", "20世纪30年代末，彩色的浮雕海报不再制作。"),
          ("result", "L621", "设计师、评论家戴维（David Tartakover）指出，影院老板自己组织并规范他们的广告形式，将图像换成文字，减小海报的尺寸，将电影海报变成文字印刷。就此结束了特拉维夫电影广告独具特色的一个时代。")],
         section=PS),
]
