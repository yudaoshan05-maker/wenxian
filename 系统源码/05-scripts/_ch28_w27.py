# -*- coding: utf-8 -*-
"""第 28 章 · 第 27 批：流线型火车（L506—L534）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·铁路"

ITEMS = [
    card("C8377", "otto-kuhler", "person", "奥托·库勒", "Otto Kuhler", "L508",
         "德国汽车设计师（1894—1977），1923 年移民美国；在 1920—30 年代美国火车外观改造上的影响不低于贝尔·盖迪斯、德雷夫斯与罗维，为 ALCO 与多家铁路设计流线型机车。",
         "Otto Kuhler, the quiet author of the American streamliner.",
         [("birth_death", "L508", "德国汽车设计师奥托·库勒（Otto Kuhler, 1894—1977）"),
          ("contribution_scope", "L508", "在20世纪二三十年代的美国火车外观改造方面有着不低于他们的影响力")],
         section=US, sub=""),

    card("C8378", "samuel-calthrop", "person", "塞缪尔·R.卡瑟罗普", "Samuel R. Calthrop", "L512",
         "美国牧师（生卒不详），1865 年为一种锥形的「抗空气阻力火车」申请专利，但当年未造出实物；该构想直到 1928 年前后才被重新提出。",
         "Calthrop, who patented a streamlined train in 1865.",
         [("occupation", "L512", "塞缪尔·R.卡瑟罗普神父（Samuel R. Calthrop，生卒不详）1865年为一种锥形的“抗空气阻力火车”的设计申请了专利")],
         section=US, sub=""),

    card("C8379", "tomorrows-trains", "publication", "《明天的火车》", "trains of tomorrow", "L512",
         "阿伦斯 1931 年发表的鼓吹流线型火车的文章，寄发给所有主要铁路管理层，与同年贝尔·盖迪斯的管状流线型火车效果图共同推动铁路接受新造型。",
         "Arens's 1931 article, mailed to every railway board.",
         [("title_original", "L512", "1931年，埃格蒙特·阿伦斯（Egmont Arens）发表了一篇名为《明天的火车》的文章"),
          ("contents", "L512", "并且将它发送给所有主要铁路的管理层")],
         section=US, sub=""),

    card("C8380", "union-pacific", "institution", "联合太平洋铁路", "Union Pacific Railroad", "L514",
         "美国铁路公司，1930 年代以公司式方式整体推进列车现代化：先办「蛋形火车」竞标，继而委托 M-10000、波特兰市、洛杉矶市与多佛市等流线型列车。",
         "Union Pacific, which modernised its fleet as a corporate programme.",
         [("official_name", "L514", "参加联合太平洋铁路的“蛋形火车”的竞标"),
          ("collections", "L524", "20世纪30年代，联合太平洋铁路还为其他路线委托设计流线型火车")],
         section=US, sub=""),

    card("C8381", "m-10000", "work", "M-10000 列车", "M-10000", "L522",
         "联合太平洋 1934 年投入使用的流线型列车：子弹头造型、源自大量风洞实验的管形车身，铝质车身显著减重、车高远低于传统列车，门窗水平排列以减阻；内设诱人色彩、舒适座椅与自助餐厨房。",
         "The M-10000, an aluminium bullet on rails.",
         [("title_original", "L522", "1934年，联合太平洋铁路的M-10000投入使用"),
          ("visual_features", "L522", "它具有子弹头的造型和来自大量空洞实验的管形车身"),
          ("what_it_encodes", "L522", "铝质车身明显减轻了火车的重量，而它的高度也比其他火车矮了很多")],
         section=US, sub=""),

    card("C8382", "city-of-portland", "work", "「波特兰市」列车", "City of Portland", "L524",
         "联合太平洋在 M-10000 之后订购的更长列车（M-10001），1935 年投入运营；是第一列编入全餐车与三节包厢／卧室卧铺车的流线型列车，另带餐车与邮包车。",
         "The City of Portland, the first streamlined sleeper.",
         [("title_original", "L524", "1935年这款“波特兰市”列车投入使用"),
          ("what_it_encodes", "L524", "它是第一辆包含一节全餐车和三节分为包厢和卧室的卧铺车厢的流线型火车")],
         section=US, sub=""),

    card("C8383", "burlington-zephyr", "work", "「伯灵顿和风」号", "Burlington Zephyr", "L526",
         "1934 年推出的不锈钢柴油流线型列车，仅比 M-10000 晚不到两个月；由巴迪公司为芝加哥、伯灵顿和昆西铁路制造，靠脉冲焊接获得浑然一体的车身。",
         "The Burlington Zephyr, welded into one seamless body.",
         [("title_original", "L526", "1934年推出的“伯灵顿和风”列车"),
          ("medium", "L528", "并且由不锈钢制成"),
          ("what_it_encodes", "L528", "它具有一项重要的设计革新")],
         section=US, sub=""),

    card("C8384", "shotwelding", "term", "脉冲焊接", "shotwelding", "L528",
         "巴迪公司的专利连接技术：把两片金属壳彼此压紧，让电流通过连接处使其熔为一体，避免传统焊接破坏接缝强度，使车身得以浑然一体。",
         "Shotwelding, Budd's patented seam-welding process.",
         [("term_original", "L528", "巴迪公司拥有一项叫作“脉冲焊接”的专利技术"),
          ("definition", "L528", "脉冲焊接使两片金属壳彼此压紧，再让电流通过连接处使它们熔为一体")],
         section=US, sub=""),

    card("C8385", "edward-budd", "institution", "爱德华·巴迪制造公司", "Edward G. Budd Manufacturing", "L528",
         "费城的车身与车辆制造企业，为芝加哥、伯灵顿和昆西铁路制造「和风」号，以不锈钢与脉冲焊接技术立名。",
         "Budd, builder of the stainless Zephyr.",
         [("official_name", "L528", "“和风”火车由爱德华·巴迪（Edward Budd）制造公司为芝加哥、伯灵顿和昆西铁路制造"),
          ("location", "L530", "位于费城，也是巴迪制造公司的所在地")],
         section=US, sub=""),

    card("C8386", "albert-gardner-dean", "person", "艾伯特·加德纳·迪安", "Albert Gardner Dean", "L530",
         "航空工程师（生卒不详），「和风」号外观主设计师，创造了斜车头造型。",
         "Albert Dean, who gave the Zephyr its slanted nose.",
         [("occupation", "L530", "“和风”号火车外观的主设计师是一位航空工程师艾伯特·加德纳·迪安（Albert Gardner Dean，生卒不详）"),
          ("contribution_scope", "L530", "他创造了斜车头造型")],
         section=US, sub=""),

    card("C8387", "paul-philippe-cret", "person", "鲍尔·菲利普·克瑞特", "Paul Philippe Cret", "L530",
         "法国出生的美国建筑师（1876—1945），学传统艺术建筑，却把「和风」客车厢设计为当代风格以配合流线外观：带衬垫座椅、非直射灯、柔和色彩；其事务所为巴迪多数流线型列车设计内饰。",
         "Paul Cret, classicist turned streamliner interior designer.",
         [("birth_death", "L530", "鲍尔·菲利普·克瑞特（Paul Phillipe Cret, 1876—1945）"),
          ("contribution_scope", "L530", "将“和风”的乘客车厢设计为当代风格以配合外观的流线型风格")],
         section=US, sub=""),

    card("C8388", "john-harbeson", "person", "约翰·哈比森", "John Harbeson", "L530",
         "美国建筑师（1888—1986），与克瑞特合作修改「和风」号两侧的横向钢槽，并共同为巴迪制造的流线型列车设计内饰。",
         "John Harbeson, Cret's partner on the Zephyr.",
         [("birth_death", "L530", "约翰·哈比森（John Harbeson, 1888—1986）")],
         section=US, sub=""),

    card("C8389", "alco", "institution", "美国机车公司", "American Locomotive Company", "L532",
         "美国第二大蒸汽机车厂（1901 年创办），1924 年造出首台成功的柴油-电力机车；1932 年起聘库勒为顾问，由其设计「海华沙」等流线型机车。",
         "ALCO, where Kuhler designed the Hiawatha.",
         [("official_name", "L532", "通过担任美国机车公司（ALCO）的顾问"),
          ("institution_type", "L532", "ALCO 创建于 1901 年，在 1924 年建造了它的第一辆成功的柴油 - 电力机车之前，已经是美国第二大的蒸汽机车制造商")],
         section=US, sub=""),

    card("C8390", "hiawatha", "work", "「海华沙」机车", "Hiawatha", "L532",
         "库勒为 ALCO 完成的首个成功设计（约 1934 年），属密尔沃基铁路；以光滑护罩包裹机车、前端略凸出如「伯灵顿和风」，但司机座在后方；1935 年投入后实现世界最快客运服务。",
         "The Hiawatha, fastest passenger service in the world.",
         [("title_original", "L532", "库勒为 ALCO 最早完成的成功设计是 1934 年左右的密尔沃基铁路的“海华沙”机车（Hiawatha）"),
          ("visual_features", "L532", "他为发动机设计了一个光滑的护罩，它略微凸出的前端让人想到“伯灵顿和风”列车"),
          ("what_it_encodes", "L532", "1935 年，当“海华沙”的引擎投入使用时，它们实现了世界上最快的客运服务")],
         section=US, sub=""),

    card("C8391", "kuhler-style", "term", "「库勒风格」", "the Kuhler style", "L534",
         "行业对库勒子弹头式机车头造型的称呼；他又以弧形车顶替换带天窗的旧车顶、用围裙板整体覆盖车轮与车厢间隙，使列车外观成为连贯的流线整体。",
         "The Kuhler style: bullet nose, skirted wheels, one continuous form.",
         [("term_original", "L534", "这种造型在行业内被称为“库勒风格”"),
          ("definition", "L534", "库勒和他的两位助手为这辆火车的发动机部分采用了他的一款子弹头造型")],
         section=US, sub="style_term"),
]
