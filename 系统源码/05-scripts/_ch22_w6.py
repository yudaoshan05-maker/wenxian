# -*- coding: utf-8 -*-
"""第 22 章 · 第 6 批：平面设计和排版（L299—L321）。"""
import _chapter_util as U
U.CHAPTER = "ch22"; U.CHAPTER_ZH = "法国"; U.VERSION = "1.3.18"
from _chapter_util import card

GT = "平面设计和排版"
ITEMS = [
    card("C3815", "deberny-peignot", "institution", "德贝尔尼和佩尼奥公司", "Deberny & Peignot", "L301",
         "1923 年由两个重要字体公司合并组成，是 20 世纪二三十年代最重要的造字公司；由查尔斯·佩尼奥领导，延续委托著名艺术家和设计师设计字体的传统。",
         "Formed in 1923 by the merger of two type houses, the leading French foundry of the 1920s–30s, led by Charles Peignot who commissioned famous artists and designers to draw type.",
         [("active_period", "L301", "1923年，两个重要的字体公司合并组成了“德贝尔尼和佩尼奥”公司，这是20世纪二三十年代最重要的造字公司。")],
         section=GT, sub="firm"),

    card("C3816", "georges-peignot-ch22", "person", "乔治·佩尼奥（第 22 章）", "Georges Peignot (ch22)", "L301",
         "19 世纪 90 年代领导佩尼奥造字厂，生产了包括“格拉塞”（Grasset）和“奥里奥尔”（Auriol）在内的最著名新艺术风格字体。",
         "Led the Peignot foundry in the 1890s, producing the best-known Art Nouveau faces including Grasset and Auriol.",
         [("contribution_scope", "L301", "更早的19世纪90年代，佩尼奥造字厂在乔治·佩尼奥（Georges Peignot, 1872—1915）的领导下，生产了包括“格拉塞”（Grasset）和“奥里奥尔”（Auriol）在内的最著名的新艺术风格的字体。")],
         section=GT, sub="artist", limits="与既有 georges-peignot 卡为同一人，另立 -ch22 后缀卡。"),

    card("C3817", "charles-peignot", "person", "查尔斯·佩尼奥", "Charles Peignot", "L301",
         "乔治之子（1897—1983），合并后领导新造字厂；强烈感到造字厂应创造现代字体而不是依靠过去的设计；在完成父亲开始的几种字体后推出实验性字体“斯芬克斯”。",
         "Georges's son (1897–1983), who led the merged foundry and insisted it should create modern type rather than rely on past designs.",
         [("contribution_scope", "L301", "乔治的儿子，查尔斯·佩尼奥（Charles Peignot, 1897—1983）在合并后领导了新的造字厂，延续了以往的传统，委托著名艺术家和设计师设计字体。")],
         section=GT, sub="artist"),

    card("C3818", "sphinx-typeface", "term", "“斯芬克斯”（Sphinx）字体", "Sphinx", "L301",
         "查尔斯·佩尼奥推出的实验性字体，具有 19 世纪罗马粗黑体（Fat Face）的特点，但他增加了一点花体赋予其装饰性。",
         "Peignot's experimental face with the character of a nineteenth-century Fat Face plus a touch of script for decoration.",
         [("definition", "L301", "在完成了几种他父亲开始的字体后，他推出了自己的实验性的字体“斯芬克斯”（Sphinx），这种字体具有19世纪罗马粗黑体（Fat Face）的特点，但佩尼奥增加了一点花体，赋予它装饰性。")],
         section=GT, sub="style_term"),

    card("C3819", "bifur-typeface", "term", "“毕弗”体（Bifur）", "Bifur", "L303",
         "卡桑德拉为德贝尔尼和佩尼奥设计的该公司最激进字体，1929 年发布后成为重要的装饰艺术风格字体；几何形状与粗细线条组合把它与立体派美学联系起来，主要用于广告。",
         "Cassandre's most radical face for the foundry, issued in 1929 and a key Art Deco typeface whose geometry and thick-thin lines link it to cubist aesthetics.",
         [("definition", "L303", "卡桑德拉设计了“德贝尔尼和佩尼奥”公司最激进的一种字体“毕弗”体（Bifur），这种字体在1929年发布后成为一种重要的装饰艺术风格的字体（彩图15）。")],
         section=GT, sub="style_term"),

    card("C3820", "acier-typeface", "term", "“钢铁”体（Acier）", "Acier", "L305",
         "卡桑德拉 1930 年为德贝尔尼和佩尼奥设计的第二款字体，大写字母是粗壮的无衬线字体，颜色采用黑白灰的组合。",
         "Cassandre's second face for the foundry in 1930: heavy sans-serif capitals in a combination of black, white and grey.",
         [("definition", "L305", "那一年，卡桑德拉为“德贝尔尼和佩尼奥”公司设计了第二款字体“钢铁”体（Acier），这种字体的大写字母是粗壮的无衬线字体，颜色采用黑白灰的组合。")],
         section=GT, sub="style_term"),

    card("C3821", "peignot-typeface", "term", "“佩尼奥”体（Peignot）", "Peignot", "L305",
         "卡桑德拉约 1933—1934 年开始设计的第三款字体，1937 年发布；许多字母大小写相同，使文字具威严感，粗细笔画和延伸出上下字体线的长笔画又赋予优雅感；1937 年被巴黎国际展选为官方字体。",
         "Cassandre's third face, begun around 1933–34 and issued in 1937, with many letters sharing upper and lower case; chosen as the official typeface of the 1937 Paris fair.",
         [("definition", "L305", "1937年“佩尼奥”体被巴黎国际展选为官方字体，大张旗鼓地隆重推出，定义了一种与20世纪30年代相联系的特殊的法国字体的优雅。")],
         section=GT, sub="style_term"),

    card("C3822", "banjo-typeface", "term", "“班卓琴”体（Banjo）", "Banjo", "L307",
         "公司 1932 年推出的字体，纤细大写字母适合时装广告，但延伸出去又紧凑的字母间距形成极端对比，影响字母间平衡，使字体显得脆弱而不显眼。",
         "The foundry's 1932 face: slender capitals suited to fashion advertising, but extreme spacing made it fragile and inconspicuous.",
         [("definition", "L307", "这家公司1932年推出的“班卓琴”体（Banjo），其纤细的大写字母适合用于时装广告，但是它延伸出去而又紧凑的字母间距形成了极端的对比，这影响了字母之间的平衡，使这种字体显得脆弱而不显眼。")],
         section=GT, sub="style_term"),

    card("C3823", "film-typeface", "term", "“电影”体（Film）", "Film", "L307",
         "1934 年推出的较成功字体，由平面设计师马塞尔·贾诺设计的三维字母组成。",
         "A more successful 1934 face made of three-dimensional letters designed by Marcel Jacno.",
         [("definition", "L307", "比较成功的是1934年的字体“电影”体（Film），以平面设计师马塞尔·贾诺（Marcel Jacno, 1904—1989）设计的三维字母组成。")],
         section=GT, sub="style_term"),

    card("C3824", "futura-french-licence", "concept", "“未来体”的法国版权", "French licence for Futura", "L307",
         "佩尼奥没有推出类似保罗·伦纳“未来体”或蒙诺 Gill Sans 的现代主义无衬线字体，因此他购买了“未来体”的法国版权，以“欧洲”为名字在法国销售。",
         "Having no modernist sans of his own, Peignot bought the French rights to Renner's Futura and sold it in France under the name Europe.",
         [("context", "L307", "佩尼奥并没有像保罗·伦纳的“未来体”（Futura）或莫诺整行铸排机公司的Gill Sans体相似的现代主义无衬线字体，因此他购买了“未来体”的法国版权，以“欧洲”为名字在法国销售。")],
         section=GT, sub="theory"),

    card("C3825", "arts-et-metiers-graphiques", "publication", "《工艺美术图形》", "Arts et Métiers Graphiques", "L309",
         "查尔斯·佩尼奥 1927 年出版的新设计杂志，持续到 1939 年；可能受德国《工艺美术工作者》影响，以更宽泛的文化视角对待排版和设计，关注印刷史文章、限量版书评论和字体文章，并出版摄影和广告特刊；杂志字体都来自公司目录。",
         "Peignot's design journal of 1927–1939, taking a broad cultural view of typography with printing history, book reviews and type articles, plus special issues on photography and advertising, set entirely in the foundry's faces.",
         [("active_period", "L309", "1927年他出版了一本新的设计杂志《工艺美术图形》，并且持续出版到1939年。")],
         section=GT, sub="periodical"),

    card("C3826", "maximilian-vox", "person", "马西米兰·沃克斯", "Maximilian Vox", "L311",
         "排版师、美术总监和批评家（1894—1974），与佩尼奥以“印刷娱乐”为标题合作制作一系列样本书，每本都试图成为印刷者的灵感来源，包含让·科克托等著名作者的文本。",
         "Typographer, art director and critic (1894–1974) who with Peignot produced the 'typographic entertainment' specimen books, each with texts by writers such as Jean Cocteau.",
         [("contribution_scope", "L311", "佩尼奥也与排版师、美术总监和批评家马西米兰·沃克斯（Maximilian Vox，1894—1974）合作，以“印刷娱乐”为标题制作了一系列令人惊叹的样本书。")],
         section=GT, sub="scholar"),

    card("C3827", "alexandre-tolmer", "person", "亚历山大·托尔梅", "Alexandre Tolmer", "L313",
         "法国印刷商和设计批评家，1931 年出版重要著作《布局的理论与实践》；虽以英语出版并带法语摘要，但其理念符合佩尼奥把现代排版定位为大艺术文化一部分的渴望。",
         "French printer and design critic whose 1931 Mise en page: The Theory and Practice of Layout aligned with Peignot's ambition to place typography within high artistic culture.",
         [("contribution_scope", "L313", "1931年，法国印刷商和设计批评家亚历山大·托尔梅出版了一本重要的著作《布局的理论与实践》。")],
         section=GT, sub="scholar"),

    card("C3828", "tolmer-vs-tschichold", "concept", "托尔梅与奇肖尔德的分歧", "Tolmer versus Tschichold", "L313",
         "托尔梅的方法完全不同于扬·奇肖尔德和“新排版”的德国支持者：后者主张完全与历史决裂、创造全新的平面交流方式，而托尔梅相信从古至今的艺术知识可以丰富排版艺术；一名德国批评家评论说他的一些布局“如此有趣或者如此疯狂，以至于它们不能满足德国人的趣味”。",
         "Tolmer's method differed wholly from Tschichold's break with history; a German critic wrote that some of his layouts were so interesting or so mad that they could not suit German taste.",
         [("critique", "L313", "虽然托尔梅坚定地支持现代风格，但他的方法完全与扬·奇肖尔德和他的“新排版”的德国支持者不同，后者支持完全与历史决裂，创造一种全新的平面交流方式。")],
         section=GT, sub="theory"),

    card("C3829", "mehemed-fehmy-agha", "person", "穆罕默德·费迈·阿迦博士", "Dr. Mehemed Fehmy Agha", "L315",
         "在乌克兰出生的土耳其人（1896—1978），天才的漫画家和插画家，曾在基辅短暂读过艺术学校，后到巴黎学习东方语言；辞去“多兰社”工作后把优雅的法国时装画与新的装饰性现代主义排版结合，把《时尚》法国版广告部分改为现代风格；1928 年受康泰纳仕聘请任《时尚》德国版美术总监，后赴纽约。",
         "Ukrainian-born Turk (1896–1978), cartoonist and illustrator who modernised the advertising pages of French Vogue and was hired by Condé Nast in 1928 as art director of German Vogue.",
         [("contribution_scope", "L315", "在巴黎他通过将优雅的法国时装画和法国排版中新的富有装饰性的现代主义组合起来，帮助将《时尚》杂志法国版的广告部分改为现代风格。")],
         section=GT, sub="artist"),

    card("C3830", "alexey-brodovitch", "person", "阿列克谢·布罗多维奇", "Alexey Brodovitch", "L317",
         "布尔什维克革命造成的俄国难民；1924 年在一场艺术家舞会海报竞赛中获胜，1925 年在装饰艺术博览会上赢得纺织品、银器、瓷器和珠宝设计五枚奖章，由此为人所知并接到大量委托。",
         "A Russian refugee whose 1924 poster competition win and five medals at the 1925 fair brought him fame and many commissions.",
         [("contribution_scope", "L317", "1924年阿列克谢·布罗多维奇在一场艺术家舞会的海报竞赛中获胜，后来他又在1925年的装饰艺术博览会上赢得了纺织品、银器、瓷器和珠宝等设计的五枚奖章。")],
         section=GT, sub="artist"),

    card("C3831", "athelia-studio", "institution", "“阿瑟利亚”设计工作室", "Athélia studio", "L317",
         "1928 年巴黎百货公司“奥克斯第三区”聘请布罗多维奇为其新建的设计工作室，工作范围涉及室内设计、展示设计、印刷品和广告；项目包括男士精品店“马迪里奥斯”的目录插图和广告，以及被欧洲设计杂志广为宣传的主店临时立面装饰。",
         "The design studio set up by the Paris department store Aux Trois Quartiers in 1928, covering interiors, display, print and advertising, including the Madelios catalogue and a temporary facade.",
         [("institution_type", "L317", "1928年，巴黎百货公司“奥克斯第三区”（Aux Trois Quartiers）聘请布罗多维奇为他们新建的设计工作室“阿瑟利亚”（Athélia）工作。")],
         section=GT, sub="workshop"),

    card("C3832", "madelios-catalogue", "work", "“马迪里奥斯”目录封面", "Madelios catalogue cover", "L319",
         "布罗多维奇 1928 年设计，汇集立体主义常用的片段：店所在地附近马德琳教堂的古典主义立面、富有表现力的树枝，以及近乎黄金分割的几何分割；用文字条和构成线条框住教堂和文本，并用喷笔实现色调的微妙过渡。",
         "Brodovitch's 1928 cover combining cubist fragments — the Madeleine's classical facade, expressive branches and near-golden-section divisions — with airbrushed tonal transitions.",
         [("visual_features", "L319", "1928年他为“马迪里奥斯”商店设计的目录封面汇集了立体主义")],
         section=GT, limits="引文末为 L319／L321 跨页断行残片，不拼接。"),

    card("C3833", "brodovitch-geometric-dream", "concept", "几何造型与情绪模糊感的合并", "Geometry merged with emotional ambiguity", "L321",
         "布罗多维奇像卡桑德拉一样使用喷笔实现色调的微妙过渡，为整体几何设计注入梦幻品质；把几何造型和情绪的模糊感合并在一起，是他为“奥克斯第三区”所做设计的典型特点，代表两次世界大战之间法国广告和平面设计的一种特殊手法。",
         "Like Cassandre, Brodovitch used the airbrush to give geometric design a dreamlike quality, merging geometry with emotional ambiguity — a distinctive interwar French approach.",
         [("thesis", "L321", "和卡桑德拉一样，他使用喷笔实现色调的微妙过度，这为整体的几何设计注入了一种梦幻般的品质。")],
         section=GT, sub="style_concept"),

    card("C3834", "french-graphic-design-character", "concept", "两次大战之间法国平面设计的特征", "Character of interwar French graphic design", "L315",
         "20 世纪二三十年代最优秀的法国平面设计的特点是有趣且与现代艺术相关联；重要实践者中有两名移民设计师：穆罕默德·费迈·阿迦博士和俄国难民阿列克谢·布罗多维奇。",
         "The best interwar French graphic design was witty and linked to modern art, practised notably by two émigré designers, Agha and Brodovitch.",
         [("thesis", "L315", "无论如何，20世纪二三十年代最优秀的法国平面设计的特点是有趣且与现代艺术相关联。")],
         section=GT, sub="style_concept"),
]
