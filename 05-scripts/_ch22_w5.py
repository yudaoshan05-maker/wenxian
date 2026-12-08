# -*- coding: utf-8 -*-
"""第 22 章 · 第 5 批：杂志和广告、商标和标志（L224—L297）。"""
import _chapter_util as U
U.CHAPTER = "ch22"; U.CHAPTER_ZH = "法国"; U.VERSION = "1.3.18"
from _chapter_util import card

MG = "杂志和广告"; TM = "商标和标志"
ITEMS = [
    card("C3783", "gazette-du-bon-ton-ch22", "publication", "《风雅公报》（Gazette du Bon Ton）", "Gazette du Bon Ton", "L228",
         "战前巴黎顶级时尚杂志，一战后继续成为巴比尔、勒帕普、马蒂和马丁等插画家的主要阵地；1925 年停刊，被康泰纳仕收购并合并进《时尚》。",
         "A prewar Paris fashion journal that remained the main outlet for Barbier, Lepape, Marty and Martin; it closed in 1925 and was absorbed by Condé Nast's Vogue.",
         [("contents", "L228", "第一次世界大战后，Gazette du Bon Ton、Jardin des Modes和其他战前巴黎顶级时尚杂志继续成为乔治·巴比尔（George Barbier, 1882—1932）、乔治·勒帕普（GeorgeLepape, 1887—1971）、安德烈·马蒂（André Marty, 1886—1956）和查尔斯·马丁（Charles Martin, 1884—1934）等插画家的主要阵地。")],
         section=MG, sub="periodical", limits="与既有 gazette-du-bon-ton 卡为同一刊物，另立 -ch22 后缀卡。"),

    card("C3784", "charles-martin", "person", "查尔斯·马丁", "Charles Martin", "L228",
         "插画家（1884—1934），战后立体主义对插画和商业美术的影响在他身上明显，大量参考毕加索和莫迪利亚尼；细曲线与斜角线混合及体量色条产生轻盈感。",
         "Illustrator (1884–1934) whose work shows cubism's postwar impact, drawing on Picasso and Modigliani with thin curves, diagonals and volumetric colour bars.",
         [("contribution_scope", "L228", "在马丁的绘画中明显表现出来，他大量参考了毕加索和莫迪利亚尼的作品。")],
         section=MG, sub="artist"),

    card("C3785", "satie-sports-divertissements", "work", "《运动和娱乐》插图", "Sports et divertissements illustrations", "L228",
         "吕西安·沃格尔委托马丁为作曲家埃里克·萨蒂 1923 年出版的钢琴曲《运动和娱乐》珍藏本所作的插图。",
         "Charles Martin's illustrations for the deluxe edition of Erik Satie's 1923 piano suite Sports et divertissements, commissioned by Lucien Vogel.",
         [("creator", "L228", "他的风格可以在吕西安·沃格尔委托他为作曲家埃里克·萨蒂1923年出版的钢琴曲《运动和娱乐》的珍藏本插图上（彩图13）看到。")],
         section=MG),

    card("C3786", "conde-nast", "institution", "康泰纳仕", "Condé Nast", "L230",
         "美国出版商，1925 年收购《风雅公报》并合并进自己的《时尚》；1920 年推出法国版《时尚》，一些《风雅公报》插画家开始为它绘制插图。",
         "American publisher who bought the Gazette du Bon Ton in 1925 and merged it into Vogue, having launched the French edition in 1920.",
         [("institution_type", "L230", "1925年吕西安·沃格尔的Gazette du Bon Ton杂志停刊，美国出版商康泰纳仕收购了这本杂志并将它合并到了自己的《时尚》杂志中。")],
         section=MG, sub="publisher"),

    card("C3787", "georges-lepape-ch22", "person", "乔治·勒帕普（第 22 章）", "Georges Lepape (ch22)", "L230",
         "插画家（1887—1971），曾为《时尚》纽约版和伦敦版绘图，接着为法国版绘制封面直到 1939 年；风格更接近 20 年代立体主义美学，主题变为高而苗条、运动短发、穿香奈儿、朗文、维奥服装的人物。",
         "Illustrator (1887–1971) who drew for the New York and London editions of Vogue and then its French covers until 1939, with tall slender figures in Chanel, Lanvin and Vionnet.",
         [("contribution_scope", "L230", "乔治·勒帕普以前就曾为《时尚》纽约版和伦敦版绘制插图，接着他为法国版绘制封面直到1939年。")],
         section=MG, sub="artist", limits="与既有 georges-lepape 卡为同一人，另立 -ch22 后缀卡。"),

    card("C3788", "photo-replaces-fashion-drawing", "concept", "摄影取代时装画", "Photography replaces fashion drawing", "L232",
         "1925 年后摄影逐渐替代时装画，但《时尚》等杂志的时尚编辑仍用埃尔特、贝拉尔、布埃-维劳米斯、德里昂、鲍奇等插画家的插图强调著名服装设计师的作品；法国没有像德国那样争论是否以摄影取代插图。",
         "After 1925 photography gradually replaced fashion drawing, though editors still used Erté, Bérard, Bouét-Willaumez, Drian and Bouché; France had no German-style debate about photography versus illustration.",
         [("thesis", "L232", "1925年后，摄影逐渐开始替代时装画，但《时尚》和其他杂志的时尚编辑还继续使用埃尔特（Erté, 1892—1990）、克里斯蒂安·贝拉尔（Christian Bérard, 1902—1949）、雷内·布埃-维劳米斯（René Bouét-Willaumez, 1900—1979）、德里昂（Drian, 1885—1961）和雷内·鲍奇（René Bouché, 1906—1963）等插画家的插图强调著名服装设计师的作品。")],
         section=MG, sub="theory"),

    card("C3789", "man-ray-ch22", "person", "曼·雷（第 22 章）", "Man Ray (ch22)", "L232",
         "顶级时尚摄影师（1890—1976），曾与马塞尔·杜尚合作过。",
         "Top fashion photographer (1890–1976) who had worked with Marcel Duchamp.",
         [("contribution_scope", "L232", "顶级的时尚摄影师包括与马塞尔·杜尚合作过的曼·雷（Man Ray, 1890—1976）")],
         section=MG, sub="artist", limits="与既有 man-ray 卡为同一人，另立 -ch22 后缀卡。"),

    card("C3790", "vu-magazine", "publication", "《Vu》杂志", "Vu", "L234",
         "1928 年吕西安·沃格尔创办的新闻周刊，几乎全部依赖照片，成为法国第一本这样的杂志；20 年代末许多摄影家为它制作扩展人物报道和复杂的跨页广告。",
         "Lucien Vogel's 1928 news weekly, relying almost entirely on photographs — the first such magazine in France.",
         [("active_period", "L234", "1928年，吕西安·沃格尔创办了一本新的新闻周刊 $Vu$ 杂志，它几乎全部依赖照片，成为法国第一本这样的杂志。")],
         section=MG, sub="periodical"),

    card("C3791", "pierre-boucher", "person", "皮埃尔·布歇", "Pierre Boucher", "L236",
         "摄影家（1908—2000），对罗德钦科的构成主义摄影和莫霍利-纳吉的“新视角”特别有兴趣；为《工艺美术图形》创作摄影封面，也在 Vu 发表图片。",
         "Photographer (1908–2000) drawn to Rodchenko's constructivist photography and Moholy-Nagy's 'new vision'; he made photographic covers for Arts et Métiers Graphiques.",
         [("contribution_scope", "L236", "布歇对亚历山大·罗德钦科的构成主义摄影作品和包豪斯导师拉兹洛·莫霍利-纳吉的“新视角”特别有兴趣。")],
         section=MG, sub="artist"),

    card("C3792", "boucher-experimental-techniques", "concept", "布歇的实验摄影技术", "Boucher's experimental techniques", "L238",
         "在摄影技术上投入大量精力，对摄影蒙太奇、曝光过度以及将一个图像叠加到另一个图像上等实验性技术抱有浓厚兴趣，并把这些技术用于广告摄影和个人作品。",
         "He invested heavily in technique, exploring photomontage, overexposure and superimposition for both advertising and personal work.",
         [("thesis", "L238", "布歇在摄影技术上投入了大量精力，对一些实验性的技术抱有浓厚的兴趣，如摄影蒙太奇、曝光过度，以及将一个图像叠加到另一个图像上。")],
         section=MG, sub="theory"),

    card("C3793", "francois-kollar", "person", "弗朗索瓦·科勒", "François Kollar", "L238",
         "摄影家（1904—1979），擅长商业和工业摄影，客户包括玻璃器皿公司克里斯托夫勒、皮革用品制造商爱马仕和香水制造商科蒂；也为《时尚芭莎》和斯基亚帕雷、香奈儿拍摄时装。",
         "Photographer (1904–1979) of commercial and industrial work for clients such as Cristalleries, Hermès and Coty, and of fashion for Harper's Bazaar, Schiaparelli and Chanel.",
         [("contribution_scope", "L238", "弗朗索瓦·科勒（François Kollar, 1904—1979）和布歇相似，擅长商业和工业摄影，他的客户包括一些奢侈品制造商，如玻璃器皿公司克里斯托夫勒、皮革用品制造商爱马仕以及香水制造商科蒂。")],
         section=MG, sub="artist"),

    card("C3794", "french-advertising-photography", "concept", "法国广告摄影的混合风格", "Hybrid style of French advertising photography", "L257",
         "法国广告摄影把德国“新客观主义”和超现实主义的影响混合起来，常为图片添加奇特或诗歌般的元素；安德烈·维哥诺为佩鲁贾鞋拍摄的广告把鞋子表现为神秘之物，放在黑白方格子里营造秩序感。",
         "French advertising photography mixed German Neue Sachlichkeit with surrealism; André Vigneau's Perugia shoe ad placed the shoe in a black-and-white checkerboard that conveyed order.",
         [("thesis", "L257", "法国广告摄影将德国“新客观主义”和超现实主义的影响混合起来，常常为图片添加奇特的或诗歌般的元素。")],
         section=MG, sub="style_concept"),

    card("C3795", "leonetto-cappiello", "person", "莱奥内托·卡皮耶罗", "Leonetto Cappiello", "L259",
         "生动活泼的海报自 20 世纪初起点缀巴黎户外广告牌；他以单一人物动作表现产品或事件、省略背景细节的能力影响了后一代法国海报设计师。",
         "His lively posters decorated Paris hoardings from the early 1900s; his ability to express a product through a single figure's action influenced later French poster designers.",
         [("contribution_scope", "L259", "意义更深远的是莱奥内托·卡皮耶罗生动活泼的海报，自20世纪初开始，它们就点缀了巴黎的户外广告牌。")],
         section=MG, sub="artist", limits="L257／L259 跨页断行，L259 行首残片未拼入引文。"),

    card("C3796", "cappiello-successors", "concept", "卡皮耶罗之后的海报分流", "Poster designers after Cappiello", "L259",
         "让·迪兰和亨利·勒·莫尼耶只是延续卡皮耶罗风格；卡桑德拉、卡吕、柯林和卢波明显偏离，立体主义影响更深，以物品碎片构成并强调用线条表达体量，纯粹主义构成也是灵感来源。",
         "Jean d'Ylen and Henri Le Monnier simply continued Cappiello, while Cassandre, Carlu, Colin and Loupot departed towards cubist fragments and purist composition.",
         [("thesis", "L259", "对后面这一群设计师而言，立体主义影响更深，特别是以物品碎片形式构成，以及强调用线条表达原本被描绘为体量的事物。")],
         section=MG, sub="theory"),

    card("C3797", "am-cassandre", "person", "A. M. 卡桑德拉", "A. M. Cassandre", "L261",
         "海报艺术家（1901—1968），精于通过图像和文字片段创造全新的海报语言；也设计目录、画册甚至排版，是一丝不苟的字体设计师，偏好厚重无衬线字体。",
         "Poster artist (1901–1968) who created a new poster language from fragments of image and text, also designing catalogues and typography with heavy sans-serif faces.",
         [("contribution_scope", "L269", "卡桑德拉不像谢列特或卡皮耶罗，他是一位一丝不苟的字体设计师，仔细地将手写的字母加入他的构成元素中。")],
         section=MG, sub="artist"),

    card("C3798", "intransigeant-poster", "work", "《不妥协者》海报", "L'Intransigeant poster", "L261",
         "卡桑德拉 1925 年为巴黎报纸《不妥协者》制作：为表现传递新闻的速度，选择了一个电报线连接耳朵的男人头部，画面仅包括头部、电线柱和电线。",
         "Cassandre's 1925 poster for the Paris paper L'Intransigeant: a man's head connected to a telegraph wire, with only head, pole and wire.",
         [("visual_features", "L261", "为了表现这份报纸传递新闻的速度，他选择了一个电报线连接耳朵的男人头部。画面构成仅包括头部、电线柱、电线，足够鲜明的报纸标题使观众易于理解。")],
         section=MG),

    card("C3799", "cassandre-poster-language", "concept", "卡桑德拉的海报语言", "Cassandre's poster language", "L263",
         "被组合的语言迫使观众自行填补失去的信息，如布拉克和毕加索早期立体派静物；它通过去除不相关细节使陈述更直接、通过以部分替代整体使陈述更简洁、通过夸张使陈述更精彩。",
         "The combined language forces viewers to fill in missing information, as in early cubist still lifes; it makes statements more direct, more concise and more striking.",
         [("thesis", "L263", "这些被组合的语言迫使观众自行填补失去的信息，正如布拉克和毕加索在他们早期的立体派静物绘画中所做的那样。")],
         section=MG, sub="theory"),

    card("C3800", "nord-express-poster", "work", "《北线快车》海报", "Nord Express poster", "L269",
         "卡桑德拉 1927 年为法国铁路设计，以斜角表现运动中的火车；《北部之星》描绘轨迹的动态线条和角度，收敛到消失点，象征已消失到地平线外的火车速度。",
         "Cassandre's 1927 railway poster showing the train in motion on diagonals; Étoile du Nord converged dynamic lines on a vanishing point.",
         [("visual_features", "L269", "他为法国铁路设计的海报《北线快车》（1927年）以斜角表现了运动中的火车")],
         section=MG),

    card("C3801", "cassandre-airbrush-collage", "concept", "卡桑德拉的喷笔与照片拼贴", "Cassandre's airbrush and photo collage", "L269",
         "许多海报使用平版画，但他也是使用喷笔的大师，偶尔还使用照片拼贴，例如为法国铁路酒吧车设计的海报，在火车轮子的照片上覆盖用喷笔绘制的矿泉水瓶、一条面包和一瓶红酒。",
         "Mostly a lithographer, he was also a master of the airbrush and sometimes used photo collage, as in the railway bar-car poster overlaying airbrushed bottle, bread and wine on a wheel photograph.",
         [("thesis", "L269", "虽然，卡桑德拉的许多海报使用了平版画，但他也是使用喷笔的大师，偶尔还使用照片拼贴")],
         section=MG, sub="theory"),

    card("C3802", "jean-carlu", "person", "让·卡吕", "Jean Carlu", "L271",
         "海报设计师（1900—1997），采用立体主义手法但海报不像卡桑德拉那样富有动感；为摩纳哥水族馆设计海报，1929 年为奥迪恩唱片公司设计海报；1932 年成立“和平平面宣传事务所”设计政治海报，1937 年任巴黎国际博览会公共宣传主管。",
         "Poster designer (1900–1997) using cubist means; made posters for the Monaco aquarium and Odéon records, founded an office for peace propaganda in 1932 and directed publicity for the 1937 fair.",
         [("contribution_scope", "L271", "让·卡吕和瑞士艺术家查尔斯·卢波也采用了立体主义的手法，但两者的海报都不像卡桑德拉的海报那么富有动感。")],
         section=MG, sub="artist"),

    card("C3803", "odeon-poster", "work", "奥迪恩唱片公司海报", "Odéon poster", "L271",
         "卡吕 1929 年设计，包括一些环的形式：一个是唱片，另一个是“Odéon”中的“O”，两者一起组成了唱片的标志。",
         "Carlu's 1929 poster built from rings: a record and the 'O' of Odéon together forming the record's emblem.",
         [("visual_features", "L271", "而1929年他为由奥迪恩唱片公司设计的海报包括一些环的形式。一个是唱片，另一个是“Odéon”中的“O”，两者一起组成了唱片的标志。")],
         section=MG),

    card("C3804", "carlu-disarmament-poster", "work", "《为了国家裁军》海报", "Pour la défense de la paix poster", "L271",
         "卡吕 1932 年设计，采用安德烈·维哥诺拍摄照片的一部分，表现一位极度痛苦的母亲和孩子的头部，当炸弹在面前落下时他们尖叫的样子。",
         "Carlu's 1932 poster using part of an André Vigneau photograph of a mother and child screaming as bombs fall.",
         [("visual_features", "L271", "1932年他的海报《为了国家裁军》采用了安德烈·维哥诺拍摄的一张照片的一部分，表现了一位极度痛苦的母亲和孩子的头部，当炸弹在面前落下时他们尖叫的样子。")],
         section=MG),

    card("C3805", "charles-loupot", "person", "查尔斯·卢波", "Charles Loupot", "L273",
         "瑞士艺术家（1892—1962），最为人所记住的是为奎宁水生产商圣·拉斐尔制作的系列海报；从 1937 年起用公司重新设计的商标创作，商标包括一红一白、一矮胖一瘦高的两名侍者。",
         "Swiss artist (1892–1962) remembered for the Saint-Raphaël quinine posters, using the firm's redesigned trademark of one red and one white waiter, one stout and one tall.",
         [("representative_works", "L273", "查尔斯·卢波最为人所记住的是他为奎宁水生产商圣·拉斐尔制作的系列海报（图22.18）。")],
         section=MG, sub="artist"),

    card("C3806", "french-trademark-taste", "concept", "法国人偏好的商标风格", "French taste in trademarks", "L273",
         "卢波设计的人物形象展现法国人偏好的商标和标志风格，应该是有趣的而不是抽象的；这一现象在卡桑德拉为杜本内开胃酒设计的标志中的小胡子男人身上也能看到。",
         "Loupot's figures show the French preference for trademarks that are amusing rather than abstract, also seen in Cassandre's moustached man for Dubonnet.",
         [("thesis", "L273", "卢波设计的人物形象展现了法国人偏好的商标和标志风格，应该是有趣的而不是抽象的。这个现象在卡桑德拉为杜本内的开胃酒设计的标志中的小胡子男人身上也能看到。")],
         section=TM, sub="theory"),

    card("C3807", "paul-colin", "person", "保罗·柯林", "Paul Colin", "L284",
         "海报设计师（1892—1985），擅长描绘音乐厅和夜总会中的演员，如劳特累克在上世纪末所做；1925 年描绘约瑟芬·贝克和伴奏音乐家；还开办学校，几千名有抱负的海报设计师在此受教育。",
         "Poster designer (1892–1985) of music-hall and nightclub performers, who depicted Josephine Baker in 1925 and ran a school where thousands of poster designers trained.",
         [("contribution_scope", "L284", "卡桑德拉、卡吕和卢波设计的海报主要面向商业，保罗·柯林擅长描绘音乐厅和夜总会中的演员，正如图鲁斯·劳特累克在上个世纪末所做的那样。")],
         section=MG, sub="artist"),

    card("C3808", "colin-josephine-baker", "work", "柯林的约瑟芬·贝克海报", "Colin's Josephine Baker poster", "L284",
         "1925 年巴黎音乐厅最流行的表演是黑人舞蹈家和歌手约瑟芬·贝克的表演；柯林描绘了她和一些伴奏的音乐家，但黑人音乐家的形象不太好看，暴露了他不熟悉非洲裔美国人的面相。",
         "Colin depicted Josephine Baker and her accompanists in 1925; the unflattering rendering exposed his unfamiliarity with African-American features.",
         [("visual_features", "L284", "黑人音乐家的形象不太好看，暴露了柯林不熟悉非洲裔美国人的面相，他用了法国传统上对殖民地非洲人描绘的滑稽形象。")],
         section=MG),

    card("C3809", "charles-gesmar", "person", "查尔斯·盖斯曼", "Charles Gesmar", "L284",
         "设计师（1900—1928），许多海报描绘法国最流行的歌唱家之一蜜丝婷瑰，同时设计她的道具和礼服。",
         "Designer (1900–1928) whose posters depicted the singer Mistinguett and who designed her props and costumes.",
         [("contribution_scope", "L284", "蜜丝婷瑰是法国最流行的歌唱家之一，查尔斯·盖斯曼（Charles Gesmar, 1900—1928）的许多海报中描绘了她的形象，他同时也设计她的道具和礼服。")],
         section=MG, sub="artist"),

    card("C3810", "poster-schools", "concept", "法国海报设计学校", "French poster design schools", "L286",
         "柯林开办学校，伯纳德·威勒摩特和瑞士人赫伯特·勒平是下一代重要的海报艺术家；卡桑德拉在 30 年代也开办过更小的学校，其学生雷蒙德·萨维那成为成功的海报艺术家。",
         "Colin ran a school whose pupils included Bernard Villemot and Herbert Leupin; Cassandre ran a smaller school in the 1930s, where Raymond Savignac studied.",
         [("thesis", "L286", "柯林主要是一名海报设计师，他还开办了一所学校，几千名有抱负的海报设计师在那里接受教育。")],
         section=MG, sub="theory"),

    card("C3811", "michelin-man-ch22", "work", "“米其林人”", "Michelin Man", "L290",
         "身体像一堆轮胎的形象，是最早的法国商标之一；这个合并产品特点的奇形怪状形象成为具有幽默感的人物商标的先驱。",
         "A figure built like a pile of tyres, among the earliest French trademarks and the forerunner of humorous character marks.",
         [("visual_features", "L290", "身体像一堆轮胎的“米其林人”是最早的法国商标之一。这个合并了产品特点的奇形怪状的形象，成为具有一种幽默感的人物商标的先驱。")],
         section=TM, limits="与既有 michelin-man 卡为同一形象，另立 -ch22 后缀卡。"),

    card("C3812", "french-trademark-tradition", "concept", "法国商标的本地文化传统", "French trademarks and local culture", "L290",
         "20 年代和 30 年代设计商标的艺术家多最初是装饰艺术家，只是把绘画技能用于新公司，作品大多匿名；法国没有德国威廉·德夫克这样的商标理论家，商标更多来自本地文化而非字母或抽象形态的图形变形。",
         "Many 1920s–30s trademark designers were former decorators working anonymously; France had no theorist like Wilhelm Defke, so its marks came from local culture rather than letter or abstract transformations.",
         [("thesis", "L290", "法国没有德国的威廉·德夫克这样的商标或标志设计理论家，他擅长这门艺术并且千方百计研究它的历史。因而，法国商标更多来自本地文化，而不是字母或抽象形态的图形变形。")],
         section=TM, sub="theory"),

    card("C3813", "benjamin-rabier", "person", "本杰明·拉比耶", "Benjamin Rabier", "L292",
         "多产的插图画家（1864—1939），成功的广告美术家，也是儿童书插画家和漫画家；自 1921 年起为奶酪公司设计戴小奶酪耳坠的微笑奶牛商标，其“鲸鱼盐”标志可能最为著名。",
         "Prolific illustrator (1864–1939), advertising artist, children's-book illustrator and cartoonist, designer of the Laughing Cow mark and the famous Whale salt logo.",
         [("contribution_scope", "L292", "这个商标的设计者是本杰明·拉比耶（Benjamin Rabier, 1864—1939），他是一位多产的插图画家，他不仅是成功的广告美术家，而且也是一位儿童书插画家和漫画家（图22.19）。")],
         section=TM, sub="artist"),

    card("C3814", "french-trademark-figures", "concept", "法国商标的人物与动物形象", "Human and animal figures in French trademarks", "L294",
         "法国商标形象多样，从穿泳衣或长袜的时尚模特到宣传阿拉伯咖啡的大胡子阿拉伯人；和当时许多西方国家一样，法国对贬低性的有色人种形象漠不关心；人和动物商标在数量上比抽象标识占绝对优势。",
         "French marks ranged from fashion models to bearded Arabs advertising coffee, and included demeaning racial figures; human and animal marks far outnumbered abstract ones.",
         [("thesis", "L294", "人和动物商标在数量上比起抽象标识占绝对优势，这可以被视为法国深厚的海报传统造成的结果")],
         section=TM, sub="theory"),
]
