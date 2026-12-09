# -*- coding: utf-8 -*-
"""ch32 第 12 批：埃及电影海报与旅游业推广（L244—L262）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

EG = "近东中东·埃及电影旅游"

ITEMS = [
    card("C9698", "egypt-film-industry-rise", "concept", "埃及电影业兴起", "Rise of the Egyptian film industry", "L244",
         "从 1896 年卢米埃放映到 1930 年代有声片，埃及成为阿拉伯世界主要电影产地。",
         "Egypt became the Arab world's leading film producer.",
         [("thesis", "L244", "除了作为阿拉伯世界的主要出版中心外，埃及也是该地区的主要电影产地，其电影作品广泛传播至整个阿拉伯世界"),
          ("context", "L244", "卢米埃兄弟（Lumière）于1896年在亚历山大港放映了他们自己的电影，吸引了外籍商客们开始进口更多的电影并开设电影院"),
          ("context", "L244", "意大利人制作了首部当地电影，随后的几部由埃及人陆续执导"),
          ("evolution", "L244", "到20世纪30年代初期，埃及已经有可能制作出有声电影，电影业发展出了多个种类，包括喜剧、情景剧、音乐剧，以及得益于生动有趣的沙漠环境带来的贝都因人幻想剧")],
         section=EG),

    card("C9699", "egyptian-theatre-and-cinema-company", "institution", "埃及剧场及影院公司", "Egyptian Theatre and Cinema Company", "L244",
         "1925 年由埃及银行建立，四年后购入显影、印刷和干膜实验室。",
         "The company built laboratory capacity after 1925.",
         [("active_period", "L244", "1925年，埃及电影业迎来了其发展史上的重大突破，即埃及银行建立了埃及剧场及影院公司"),
          ("collections", "L244", "4年后，埃及剧场购买了一个实验室，配备了显影、印刷及干膜")],
         section=EG),

    card("C9700", "egyptian-studios", "institution", "埃及工作室", "Egyptian Studios", "L244",
         "1935 年成立的重要电影生产设施，使公司成为最大电影制造商。",
         "Egyptian Studios made the company the largest film manufacturer.",
         [("active_period", "L244", "1935年，埃及剧场与影院公司成立了一家重要的电影生产设施——埃及工作室，因为成为了最大的电影制造商")],
         section=EG),

    card("C9701", "film-lobby-cards-and-posters", "concept", "电影入场券与海报", "Film lobby cards and posters", "L246",
         "本地印刷厂制作入场券，配逼真剧照和简短文字；早期海报为黑白粗略插画。",
         "Early film promotion used lobby cards and black-and-white posters.",
         [("thesis", "L246", "电影通过海报和入场券（lobby cards）进行宣传"),
          ("context", "L246", "这些入场券（lobby cards）很可能是由本地的印刷厂设计，配有逼真的剧照和简短的文字"),
          ("context", "L248", "这些卡片来自胶版印刷，也许还包含一些手写文字，在制作上要比报纸和杂志上的广告文案更加昂贵，后者主要采用现代印刷机"),
          ("evolution", "L248", "最初，电影海报是用黑白招贴，上面粗略地绘制着类似于报纸和杂志广告那样的插画")],
         section=EG),

    card("C9702", "colour-lithographic-film-posters", "concept", "彩色石印电影海报", "Colour lithographic film posters", "L250",
         "1940 年代初彩色石印成标准，突出演员明星特征与面部，多于剧情。",
         "Colour lithographs foregrounded film stars rather than plots.",
         [("thesis", "L250", "20世纪40年代初期，采用石印术的彩色海报成为推广新电影的标准手法"),
          ("context", "L250", "此类海报往往突出演员而非故事，强调演员的明星特征而非剧情"),
          ("visual_features", "L250", "其典型手法是描绘男女主角的面部，如《心中的子弹》（Bullet in the Heart）的海报中所塑造的著名歌星穆罕默德·阿卜杜尔·瓦哈布（Mohammad Abdel Wahab）那样（彩图63），这种手法也明显地应用在诸多的电影海报中"),
          ("visual_features", "L250", "大体上来说，海报上的字体使用的是传统的书法字体，不过，有的时候也恰恰相反")],
         section=EG),

    card("C9703", "railway-tourist-campaign-1911", "event", "1911 年铁路旅游宣传", "Railway tourist campaign, 1911", "L254",
         "国家铁路局合并线路后发起吸引游客乘火车的广告宣传。",
         "State railways launched a tourism advertising campaign.",
         [("date", "L254", "1911年，国家铁路局将诸多线路合并成立了埃及国家铁路，并开展了一项广告宣传活动来吸引游客乘坐火车")],
         section=EG),

    card("C9704", "orientalist-railway-imagery", "concept", "东方主义铁路图像", "Orientalist railway imagery", "L254",
         "海报以贝都因人、骆驼、帆船、金字塔和尼罗河构造安稳世外桃源。",
         "Railway posters imagined Egypt as a peaceful oriental idyll.",
         [("visual_features", "L254", "推出的一系列海报中描绘着一幅幅这样的画面：贝都因人（Bedouins）和他们的骆驼、原始帆船和一座座金字塔，标题是日落下的尼罗河或黄昏时分的埃及"),
          ("influence", "L254", "通过这些图像把埃及描绘成一个现世安稳的世外桃源，从而勾起了外国读者对东方世界的遐想"),
          ("visual_features", "L254", "而将这一切美景关联起来的似乎是伟大的尼罗河，每一幅海报都有它的身影")],
         section=EG),

    card("C9705", "tutankhamun-tourism-impact", "event", "图坦卡蒙墓室发现与旅游", "Tutankhamun discovery and tourism", "L262",
         "1922 年墓室发现显著提升埃及历史对游客的吸引力。",
         "The 1922 discovery increased Egypt's tourist appeal.",
         [("date", "L262", "1922年图坦卡蒙王墓室的重大发现，大力提升了埃及历史对于游客的吸引力")],
         section=EG),

    card("C9706", "gorey-egypt-railway-posters", "concept", "戈里为埃及铁路设计海报", "Gorey's Egyptian railway posters", "L262",
         "铁路局委托戈里用更当代语言描绘过去，把埃及表现为神秘浪漫之地。",
         "Gorey depicted Egypt with a modern visual language.",
         [("context", "L262", "到20世纪30年代，铁路局在图像识别方面变得更加富有经验并越来越现代化"),
          ("thesis", "L262", "他们委托土耳其平面设计师伊哈珀·胡鲁斯·戈里（Ihap Hulusi Gorey）设计了一些海报，设计师使用更为当代的语言描绘过去的事物，在其中一幅海报中甚至将埃及描绘为神秘浪漫之地")],
         section=EG),

    card("C9707", "ateliers-kalfa-mosque-poster", "work", "阿特里耶·卡尔法清真寺海报", "Ateliers Kalfa mosque poster", "L262",
         "以清真寺替代朦胧浪漫图像，呈现开罗市中心的扎耶德清真寺。",
         "A railway poster replaced romance with a Cairo mosque.",
         [("creator", "L262", "铁路局委托开罗的阿特里耶·卡尔法（Ateliers Kalfa）设计的一幅海报"),
          ("visual_features", "L262", "设计师避免使用胡鲁斯·戈里（Ihap Hulusi Gorey）那种朦胧浪漫的图像，而是代之以一座清真寺，似乎是位于开罗市中心的扎耶德清真寺（Grand Mosque）（图32.17）")],
         section=EG),
]
