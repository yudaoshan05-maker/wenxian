# -*- coding: utf-8 -*-
"""第 27 章 · 第 12 批：德国·纳粹宣传体制与党报党刊（L384—L421）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

DE = "德国·纳粹宣传"

ITEMS = [
    card("C7811", "nsdap", "institution", "德国国家社会主义工人党", "NSDAP", "L386",
         "1920 年由德国工人党（DAP）改名的纳粹政党，推崇德国民族主义、反犹太主义与对抗大企业，联合小店主、商人与手工艺者。",
         "The NSDAP, the Nazi party renamed from the DAP in 1920.",
         [("official_name", "L386", "1920年这个政党更名为“德国国家社会主义工人党”（NSDAP）"),
          ("institution_type", "L386", "他推崇德国民族主义、反犹太主义和与大企业对抗"),
          ("collections", "L386", "这个政党联合了小店主、商人和手工艺者")],
         section=DE, sub=""),

    card("C7812", "mein-kampf", "publication", "《我的奋斗》", "Mein Kampf", "L391",
         "希特勒在兰茨贝格狱中所写的著作，暴露其种族主义与强者统治弱者的信念；其中论战争的章节阐述了以重复简单理念征服大众的宣传策略。",
         "Mein Kampf, written in prison, setting out Hitler's propaganda doctrine.",
         [("title_original", "L391", "他因叛国罪入狱，在狱中写了《我的奋斗》一书"),
          ("contents", "L391", "这本书暴露了他恶毒的种族主义以及他认为强者有权统治弱者的信念"),
          ("bibliographic_boundary", "L391", "只有在简单的理念被上千次地重复之后，大众才会最终记住它们")],
         section=DE, sub=""),

    card("C7813", "joseph-goebbels", "person", "约瑟夫·戈培尔", "Joseph Goebbels", "L395",
         "纳粹宣传主管（1897—1945），哲学博士；信奉说服性宣传与简单口号可以征服大众，首要任务是重组所有艺术家、设计师、作家等创意工作者以效忠纳粹。",
         "Joseph Goebbels, head of Nazi propaganda.",
         [("birth_death", "L395", "约瑟夫·戈培尔（Joseph Goebbels, 1897—1945）"),
          ("contribution_scope", "L395", "他就指派一位加入纳粹党的哲学博士"),
          ("representative_works", "L400", "戈培尔还致力于创作组织手册，规定纳粹的标志，特别是卐字标志和老鹰可以在哪儿使用和如何使用")],
         section=DE, sub=""),

    card("C7814", "propaganda-ministry", "institution", "大众启蒙和宣传部", "Ministry of Public Enlightenment and Propaganda", "L395",
         "1933 年 1 月希特勒就任元首后第一个建立的机构，统辖全部宣传与文化活动，并重组创意工作者队伍。",
         "The Propaganda Ministry created in 1933.",
         [("official_name", "L395", "1933年1月，希特勒成为德国元首后的第一个行动就是建立了“大众启蒙和宣传部”"),
          ("institution_type", "L395", "相信说服性的宣传和简单的口号可以征服大众"),
          ("collections", "L395", "他首要的任务之一就是重新组织所有的艺术家、电影制片、设计师、建筑师、作家和其他创意工作者")],
         section=DE, sub=""),

    card("C7815", "voelkischer-beobachter", "publication", "《人民观察报》", "Völkischer Beobachter", "L404",
         "纳粹党 1925 年起由希特勒出版的第一份党报，不登长篇学术讨论，而以短小恶毒的宣传文字配暴行照片，把犹太人与共产主义者指为德国公敌。",
         "Völkischer Beobachter, the Nazi party's first newspaper.",
         [("title_original", "L404", "这些党报中第一家是希特勒从1925年开始出版的《人民观察报》"),
          ("contents", "L404", "《人民观察报》并不刊登对民主和左翼书刊的长篇文章和学术讨论"),
          ("bibliographic_boundary", "L404", "而是一些短小恶毒的宣传文章，配上令人震惊的对无辜妇女施暴的照片")],
         section=DE, sub=""),

    card("C7816", "der-stuermer", "publication", "《先锋报》", "Der Stürmer", "L404",
         "1923 年由施特莱歇尔在纽伦堡创办的恶毒反犹报纸，比《人民观察报》更强硬；与后者同样采用侵略性刊头与哥特体粗标题。",
         "Der Stürmer, Streicher's virulently antisemitic Nuremberg paper.",
         [("title_original", "L404", "比《人民观察报》更强硬的还有《先锋报》"),
          ("publisher", "L404", "这是1923年由朱利斯·斯特莱切（Julius Streicher）在纽伦堡创办的恶毒反犹太报纸"),
          ("contents", "L404", "这两份报纸的设计都是严厉的，采用了侵略性的刊头和哥特体的粗体标题")],
         section=DE, sub=""),

    card("C7817", "julius-streicher", "person", "朱利斯·施特莱歇尔", "Julius Streicher", "L404",
         "《先锋报》创办人，在纽伦堡发行这份反犹报纸。",
         "Julius Streicher, founder of Der Stürmer.",
         [("occupation", "L404", "朱利斯·斯特莱切（Julius Streicher）在纽伦堡创办的恶毒反犹太报纸"),
          ("contribution_scope", "L404", "这是1923年由朱利斯·斯特莱切（Julius Streicher）在纽伦堡创办的")],
         section=DE, sub=""),

    card("C7818", "beobachter-illustrierte", "publication", "《观察家画报》", "Beobachter Illustrierte", "L404",
         "纳粹模仿资产阶级周刊创办的图画周刊，在柏林、慕尼黑等地发行，以政党会议、声明与游行照片歌颂纳粹运动。",
         "The Nazi illustrated weekly modelled on bourgeois magazines.",
         [("title_original", "L404", "纳粹党也直接模仿了资产阶级周刊，创办了自己的周刊《观察家画报》"),
          ("contents", "L404", "上面刊发的政党会议、声明和游行的照片都试图歌颂纳粹运动")],
         section=DE, sub=""),

    card("C7819", "die-brennessel", "publication", "《荨麻》", "Die Brennnessel", "L404",
         "1931—1938 年纳粹出版的不成功讽刺杂志，主要漫画家为普兰克（笔名塞帕拉），以漫画嘲弄犹太人、共产党人及后来的英美。",
         "Die Brennnessel, the Nazis' unsuccessful satirical magazine.",
         [("title_original", "L404", "1931年到1938年之间，纳粹还出版过一本不成功的讽刺杂志《荨麻》（The Nettle）"),
          ("contents", "L404", "他擅长绘制讽刺和嘲笑纳粹敌人的漫画，主要是犹太人和共产党人")],
         section=DE, sub=""),

    card("C7820", "josef-plank", "person", "约瑟夫·普兰克", "Josef Plank", "L404",
         "笔名塞帕拉的漫画家（生卒不详），《荨麻》主要作者，曾把丘吉尔画成抱住地球的章鱼。",
         "Josef Plank ('Seppla'), cartoonist of Die Brennnessel.",
         [("occupation", "L404", "它的主要漫画家是约瑟夫·布兰特（Josef Plank，生卒不详），也叫作塞帕拉（Seppla）"),
          ("representative_works", "L404", "他的一张漫画将温斯顿·丘吉尔描绘为一只章鱼，试图把整个地球抱在触角里")],
         section=DE, sub=""),

    card("C7821", "mjolnir", "person", "摩吉尼尔", "Mjølnir", "L411",
         "汉斯·史怀哲（1901—1980）的笔名，北欧语意为「打碎它」；1920 年代起为纳粹报纸作画，风格原生态、高姿态，兼用绘画与木版画。",
         "Mjølnir, pen name of Hans Schweitzer, Nazi poster artist.",
         [("birth_death", "L411", "擅长绘制这类招贴的艺术家有汉斯·史怀哲(Hans Schweitzer, 1901—1980)，他的笔名为“摩吉尼尔”"),
          ("contribution_scope", "L411", "从20世纪20年代起，摩吉尼尔为纳粹报纸画了许多插图"),
          ("representative_works", "L411", "他的一张木版画描绘了一队坚定的纳粹党徒，第一名头部因街战绑上了绷带")],
         section=DE, sub=""),

    card("C7822", "organized-will-poster", "work", "《一个国家有组织的意志》", "Organized Will of a Nation", "L411",
         "摩吉尼尔 1920 年代末的木版画海报：一队坚定的纳粹党徒前行，为首者头部因街战缠着绷带，背景是纳粹旗，下刻粗糙字母「一个国家有组织的意志」。",
         "Mjølnir's woodcut poster of marching Nazis under the slogan of national will.",
         [("title_original", "L411", "下面刻着粗糙的字母，写着“一个国家有组织的意志”"),
          ("visual_features", "L411", "他们后面是纳粹的旗帜"),
          ("what_it_encodes", "L411", "他的画无论是绘画还是木版画，风格都是原生态和高姿态的")],
         section=DE, sub=""),

    card("C7823", "ludwig-hohlwein", "person", "路德维希·霍尔维恩", "Ludwig Hohlwein", "L415",
         "魏玛时期的商业广告艺术家，1930 年代转为纳粹绘制英俊党徒形象；沿用战前描绘富裕阶层的自信表情，只把服装换成制服或巴伐利亚民族服装。",
         "Ludwig Hohlwein, Weimar commercial artist turned Nazi poster designer.",
         [("occupation", "L415", "擅长描绘英俊的纳粹党徒"),
          ("contribution_scope", "L415", "他曾经是魏玛共和国的一位广告艺术家"),
          ("representative_works", "L415", "霍尔维恩描绘的纳粹形象和他在魏玛时期绘制的形象具有相同的自信表情")],
         section=DE, sub=""),

    card("C7824", "albert-speer", "person", "阿尔伯特·斯皮尔", "Albert Speer", "L417",
         "希特勒的首席建筑师，以古典主义语汇设计城市建筑，为纳粹政权塑造纪念性外观。",
         "Albert Speer, Hitler's chief architect.",
         [("occupation", "L417", "希特勒的首席建筑师阿尔伯特·斯皮尔（Albert Speer）"),
          ("contribution_scope", "L417", "使用了古典主义的语言设计")],
         section=DE, sub=""),

    card("C7825", "tannenberg-type", "term", "坦嫩博格体", "Tannenberg", "L419",
         "斯坦珀尔铸字厂创造的现代哥特式黑体，声称具有德国性格；实则把现代主义几何特征与传统黑体书法元素拼合，外表生硬。",
         "Tannenberg, the Nazi-era 'German' blackletter typeface.",
         [("term_original", "L419", "斯坦珀尔铸字厂创造了“坦嫩博格”体（Tannenberg）"),
          ("definition", "L417", "涌现了一系列现代哥特式黑体字体，他们声称这些字体都具有德国性格"),
          ("scope_note", "L417", "因此它们外表生硬而不流畅"),
          ("critique", "L417", "这些字体其实将现代主义几何特征与传统黑体字的书法元素组合在一起")],
         section=DE, sub=""),

    card("C7826", "georg-trump", "person", "乔治·坎普", "Georg Trump", "L419",
         "字体设计师（1896—1985），为伯特霍尔德铸字厂设计「德语」体（Deutsch）。",
         "Georg Trump, designer of the Deutsch typeface.",
         [("birth_death", "L419", "乔治·坎普（Georg Trump, 1896—1985）"),
          ("contribution_scope", "L419", "“德语”体（Deutsch）两种字体")],
         section=DE, sub=""),

    card("C7827", "element-type", "term", "元素体", "Element", "L419",
         "马克思·比特若夫为鲍尔铸字厂设计的黑体，广告中被称作「新版式的清晰的德国版」，是纳粹时期借用魏玛先锋派语汇的典型。",
         "Element, Bittrof's blackletter marketed as a German New Typography.",
         [("term_original", "L419", "设计了一种黑体字体“元素”体（Element）"),
          ("definition", "L419", "将“元素”体称为“新版式的清晰的德国版”")],
         section=DE, sub=""),

    card("C7828", "max-bittrof", "person", "马克思·比特若夫", "Max Bittrof", "L419",
         "平面设计师，为鲍尔铸字厂设计「元素」体。",
         "Max Bittrof, designer of the Element typeface.",
         [("occupation", "L419", "平面设计师马克思·比特若夫"),
          ("contribution_scope", "L419", "设计了一种黑体字体")],
         section=DE, sub=""),

    card("C7829", "nazi-type-policy", "concept", "纳粹的字体政策", "Nazi type policy", "L417",
         "纳粹提倡回归哥特体，但同时广泛使用无衬线与罗马体；其「德国风格」字体实为现代几何与黑体书法的混合，生硬而不流畅，反映文化传统主义的 selectivity。",
         "The selective traditionalism of Nazi type policy.",
         [("thesis", "L417", "在字体方面，纳粹提倡回归传统的哥特式，但无衬线体和罗马体也广泛被使用"),
          ("context", "L417", "按照希特勒想要使德国风格字体更有力量的设想"),
          ("critique", "L421", "这种吸纳传统平面设计形式是有选择性的")],
         section=DE, sub=""),
]
