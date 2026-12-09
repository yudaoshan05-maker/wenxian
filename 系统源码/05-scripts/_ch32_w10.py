# -*- coding: utf-8 -*-
"""ch32 第 10 批：埃及画报、讽刺杂志与图书出版（L200—L220）。"""
import _chapter_util as U
U.CHAPTER = "ch32"
U.CHAPTER_ZH = "近东及中东地区"
U.VERSION = "1.4.0"
from _chapter_util import card

EG = "近东中东·埃及画报与出版"

ITEMS = [
    card("C9682", "al-musawar", "publication", "《插画》", "Al-Musawar", "L200",
         "新月出版公司非政治周刊，1924 年创刊，封面结合书法标题、漫画与时事照片。",
         "Al-Musawar combined calligraphic titles, cartoons and topical photos.",
         [("title_original", "L200", "《插画》（al-Musawar, The Illustrated）"),
          ("contents", "L200", "这本非政治性的周刊创刊于1924年"),
          ("visual_features", "L200", "它的封面是由粗体的书法体标题与漫画或者与当下时事相关的巨幅照片组成，如埃及国王福阿德一世与国外领导人的合影等"),
          ("visual_features", "L200", "其他封面主题有著名政治家的肖像，如领导民族主义政党华夫脱党（Wafd Party）的领导人巴沙扎克卢勒（Sa'ad Basha Zaghloul）（图32.12）")],
         section=EG),

    card("C9683", "al-ithnayn", "publication", "《星期一》", "Al-Ithnayn", "L200",
         "1934 年发行的周刊画报，加入方言幽默、上流社会戏仿和电影演员图片。",
         "Al-Ithnayn added vernacular humour and popular culture.",
         [("bibliographic_boundary", "L200", "1934年，新月出版公司（Dar al-Hilal）发行了另外一本周刊画报《星期一》（al-Ithnayn, The Two），在对现代生活的报道中大量增加了幽默和大众流行文化因素"),
          ("contents", "L200", "内容方面，加入了当地方言书写的幽默短篇，以及对埃及上流社会的拙劣的模仿；排版方面采用和以往不同的图片并列方式，主要是一些西方和埃及电影演员以及表演艺术家")],
         section=EG),

    card("C9684", "juan-sintes", "person", "胡安·森特斯", "Juan Sintes", "L200",
         "生卒不详，久居埃及的西班牙人，精通卡通与漫画，绘制封面和文章插图。",
         "Juan Sintes drew covers and illustrations for Egyptian magazines.",
         [("birth_death", "L200", "胡安·森特斯（Juan Sintes，生卒不详）"),
          ("nationality", "L200", "一位久居埃及的西班牙人"),
          ("contribution_scope", "L200", "胡安·森特斯（Juan Sintes）精通卡通及漫画创作，不仅绘制杂志封面，也为文章提供插图与小插画")],
         section=EG),

    card("C9685", "al-ithnayn-photo-covers", "concept", "《星期一》照片封面", "Al-Ithnayn photo covers", "L200",
         "一度以整幅照片作封面，国王法鲁克一世与欧美女演员成为视觉焦点。",
         "Full-page photo covers featured the king and film actresses.",
         [("thesis", "L200", "《星期一》（al-Ithnayn）曾经一度开始以整幅照片作为封面"),
          ("context", "L200", "如封面上频繁出现的埃及国王法鲁克一世，封底是当红的埃及或者美国女演员的特写，如巴菲德雅·海菲兹（Bahidja Hafez）和罗莎琳德·罗素（Rosalind Russell）（图32.13）")],
         section=EG),

    card("C9686", "al-kashkul", "publication", "《剪贴报》", "Al-Kashkul", "L206",
         "1921 年创刊的政治讽刺杂志，每周配四页彩色漫画抨击政治人物。",
         "Al-Kashkul used full-page colour cartoons to attack politicians.",
         [("bibliographic_boundary", "L206", "该杂志由所罗门·法齐（Sulayman Fawzi）创刊于1921年"),
          ("contents", "L206", "该刊物每周发行，每期配有4张占满全页的彩色漫画，经常抨击著名的政治人物"),
          ("context", "L206", "与《星期一》不同的是，《剪贴报》（al-Kashkul, Scrapbook）的评论对象大多是政府而非文化人物或者名人")],
         section=EG),

    card("C9687", "ruz-al-yusuf", "publication", "《罗斯·阿尔-约瑟夫》", "Ruz al-Yusuf", "L208",
         "1928 年由女演员法蒂玛·阿尔-约瑟夫创刊，艺术文化类刊物，曾支持华夫脱党。",
         "Ruz al-Yusuf was an arts magazine founded by an actress.",
         [("title_original", "L208", "《罗斯·阿尔-约瑟夫》（Ruz al-Yusuf, Rose al-Yusuf）"),
          ("contents", "L208", "于1928年创刊（图32.14）"),
          ("context", "L208", "在阿尔-泰比依（al-Tabi'i）担任主编期间，《罗斯·阿尔-约瑟夫》（Ruz al-Yusuf）起初支持华夫脱党（Wafd），之后又分道扬镳")],
         section=EG),

    card("C9688", "fatima-al-yusuf", "person", "法蒂玛·阿尔-约瑟夫", "Fatima al-Yusuf", "L208",
         "著名女演员，1928 年创刊《罗斯·阿尔-约瑟夫》。",
         "Fatima al-Yusuf founded Ruz al-Yusuf in 1928.",
         [("contribution_scope", "L208", "由著名女演员法蒂玛·阿尔-约瑟夫（Fatima al-Yusuf）于1928年创刊（图32.14）")],
         section=EG),

    card("C9689", "alexander-saroukhan", "person", "亚历山大·萨罗汉恩", "Alexander Saroukhan", "L208",
         "1898—1977 年，1924 年避迫害来埃及，绘制《罗斯·阿尔-约瑟夫》封面后转投《终结时刻》。",
         "Saroukhan drew covers for Ruz al-Yusuf and Akhir Sa'a.",
         [("birth_death", "L208", "亚历山大·萨罗汉恩（Alexander Saroukhan, 1898—1977）"),
          ("nationality", "L208", "为躲避土耳其人的迫害于1924年来到埃及"),
          ("contribution_scope", "L208", "并与《罗斯·阿尔-约瑟夫》合作至1934年。之后与阿尔-泰比依（al-Tabi'i）一起离开，为阿尔-泰比依（al-Tabi'i）创办的新的幽默杂志《终结时刻》（Akhir Sa'a, The Final Hour）服务")],
         section=EG),

    card("C9690", "al-misri-effendi", "concept", "al-Misri Effendi 漫画形象", "al-Misri Effendi cartoon figure", "L218",
         "1929 年创造的保守埃及中产阶级形象，出现在《终结时刻》封面与日常生活讽刺中。",
         "A cartoon figure of the conservative Egyptian middle class.",
         [("thesis", "L218", "萨罗汉恩（Alexander Saroukhan）于1929年创作了这个代表保守的埃及中产阶级的漫画形象"),
          ("context", "L218", "亚历山大·萨罗汉恩（Alexander Saroukhan）为《终结时刻》（Akhir Sa'a）所创作的首个封面，描绘了漫画家本人和阿尔-泰比依（al-Tabi'i）手持写有杂志标题的横幅，并与漫画家笔下为大家熟知并喜爱的卡通人物 al-Misri Effendi（Mr.Average Egyptian）手挽手行进"),
          ("context", "L218", "其余的封面多表现具有讽刺意味的埃及日常生活的画面（图32.15）")],
         section=EG),

    card("C9691", "egypt-book-publishing-after-1922", "concept", "1922 年后埃及图书出版", "Egyptian book publishing after 1922", "L220",
         "独立与中产形成带来自由世俗学术氛围，阿拉伯语小说诗歌市场繁荣。",
         "Independence and a new middle class energized Arabic book publishing.",
         [("thesis", "L220", "1922年的独立，以及中产阶级的形成共同孕育了振奋人心的学术氛围，其中为数众多的知识分子在政治、科学、艺术领域拥护自由世俗的观念"),
          ("context", "L220", "埃及小说家、短篇小说家以及诗人采用阿拉伯语创作的新写作市场也繁荣起来"),
          ("context", "L220", "通常，书籍的封面更多采用文字标题而不是插图，书籍正文文本的设计倾向于遵循标准的格式")],
         section=EG),

    card("C9692", "dar-al-maarif-children-books", "publication", "马里夫出版公司儿童图画书", "Dar al-Maarif children's books", "L220",
         "1912 年首次出版阿拉伯儿童图画书，封面与内页双色插图具创新性。",
         "Dar al-Maarif pioneered Arabic children's picture books.",
         [("bibliographic_boundary", "L220", "1912年，马里夫出版公司（The Dar al-Maarif）首次出版了面向儿童的阿拉伯图画书，主要包括《苏苏》（Zouzou）和《弗弗》（Foufou）、《农民的乡村》（The Peasants' Country）和《红色女孩》（The Red Girl）"),
          ("contents", "L220", "封面和内页的双色插图在当时是具有创新性的")],
         section=EG),
]
