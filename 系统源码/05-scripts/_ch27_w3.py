# -*- coding: utf-8 -*-
"""第 27 章 · 第 3 批：意大利·未来主义平面设计与法西斯关系（L93—L111）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

FU = "意大利·未来主义"

ITEMS = [
    card("C7654", "nicolai-diulgheroff", "person", "尼古拉·丢勒格若夫", "Nicolai Diulgheroff", "L93",
         "比利时建筑师（1901—1982），包豪斯学生、「都灵未来主义者」成员，为奥比索拉的马佐蒂之家设计陶瓷，自创「炮弹海报」式动态构成。",
         "Nicolai Diulgheroff, Bauhaus-trained Belgian futurist of the Turin group.",
         [("birth_death", "L93", "比利时人尼古拉·丢勒格若夫（Nicolai Diulgheroff, 1901—1982）"),
          ("contribution_scope", "L93", "创作了许多广告招贴、出版物封面、展览，并为奥比索拉的“马佐蒂之家”设计陶瓷品"),
          ("education", "L93", "建筑师出身，曾为包豪斯学生的比利时人")],
         section=FU, sub=""),

    card("C7655", "shell-poster", "term", "炮弹海报", "shell poster", "L93",
         "丢勒格若夫自创的动态构成形式：抽象物体、形态与字母沿对角线多方向运动，或直接表现为运动的印象。",
         "Diulgheroff's 'shell poster', a dynamic diagonal composition.",
         [("term_original", "L93", "他创作出了一种他称作“炮弹海报”的动态构成形式"),
          ("definition", "L93", "这种形式表现为在多方向上沿着对角线运动的抽象物体、形态和字母或者干脆创作为一些运动的印象")],
         section=FU, sub=""),

    card("C7656", "vinicio-paladini", "person", "维尼西奥·帕拉蒂尼", "Vinicio Paladini", "L95",
         "意大利设计师（1902—1971），政治上的左派，1920 年代初活跃于未来主义运动，作品受俄国构成主义、达达主义与包豪斯影响，是意大利最早使用蒙太奇者之一。",
         "Vinicio Paladini, left-wing futurist and early Italian montage designer.",
         [("birth_death", "L95", "维尼西奥·帕拉蒂尼（Vinicio Paladini, 1902—1971）"),
          ("contribution_scope", "L95", "他们的作品影响了俄罗斯构成主义、达达主义和包豪斯"),
          ("representative_works", "L101", "他们也是意大利最早使用蒙太奇的设计师")],
         section=FU, sub=""),

    card("C7657", "ivo-pannaggi", "person", "伊沃·帕纳吉", "Ivo Pannaggi", "L95",
         "意大利未来主义设计师（1901—1981），与帕拉蒂尼同为左翼，1920 年代初活跃，作品影响俄国构成主义与包豪斯。",
         "Ivo Pannaggi, futurist designer of the early 1920s.",
         [("birth_death", "L95", "伊沃·帕纳吉（Ivo Pannaggi, 1901—1981）"),
          ("contribution_scope", "L95", "他们在20世纪20年代初的未来主义运动中表现活跃")],
         section=FU, sub=""),

    card("C7658", "bruno-munari", "person", "布鲁诺·莫那", "Bruno Munari", "L103",
         "意大利设计师（1907—1998），放弃未来主义平面传统转向达达、超现实主义与「新版式」，与瑞卡斯合办意大利最早的平面设计工作室之一，1937 年为马里内蒂《牛奶背心的诗》设计封面。",
         "Bruno Munari, designer who moved from futurism to the New Typography.",
         [("birth_death", "L103", "布鲁诺·莫那（Bruno Munari, 1907—1998）"),
          ("contribution_scope", "L105", "莫那和瑞卡斯创办了他们自己的平面设计工作室，也是意大利最早的平面设计工作室之一"),
          ("representative_works", "L105", "瑞卡斯-莫那工作室在20世纪30年代关闭前一直非常活跃")],
         section=FU, sub=""),

    card("C7659", "ricas", "person", "瑞卡斯", "Ricas", "L103",
         "理查多·卡斯塔格尼迪（1912—1999）的笔名，与莫那合办瑞卡斯-莫那工作室，为法西斯航空杂志《意大利之翼》设计大量封面。",
         "Ricas, pen name of Riccardo Castagnedi, Munari's studio partner.",
         [("birth_death", "L103", "理查多·卡斯塔格尼迪（Riccardo Castagnedi, 1912—1999），笔名“瑞卡斯”（Ricas）"),
          ("contribution_scope", "L105", "两位艺术家为法西斯航空杂志《意大利之翼》设计了大量封面")],
         section=FU, sub=""),

    card("C7660", "milk-vest-poem", "work", "《牛奶背心的诗》封面", "Il poema del vestito di latte", "L105",
         "莫那 1937 年为马里内蒂长诗设计的封面与版式，不学早期喧闹版式而取「新版式」手法，以照片与穿过文字的照片碎片赋予书籍电影感。",
         "Munari's 1937 cover and layout for Marinetti's long poem.",
         [("title_original", "L105", "1937年，莫那为马里内蒂名为《牛奶背心的诗》的长诗设计了封面和版式"),
          ("creator", "L105", "莫那并没有学习马里内蒂早期的繁华喧闹的版式设计，而是采用了“新版式”的方式"),
          ("visual_features", "L105", "莫那通过照片和穿过文字的照片碎片，赋予书籍以一种电影的感觉")],
         section=FU, sub=""),

    card("C7661", "enrico-prampolini", "person", "安里科·普兰波利尼", "Enrico Prampolini", "L109",
         "未来主义运动早期成员、展示设计中最重要的人物（1894—1956），以抽象绘画与舞台设计闻名，为法西斯政权设计法西斯革命展房间、矿产展、海外领土展等。",
         "Enrico Prampolini, the futurists' leading exhibition designer.",
         [("birth_death", "L109", "安里科·普兰波利尼（Enrico Prampolini, 1894—1956）"),
          ("contribution_scope", "L109", "作为未来主义运动的早期成员，他在欧洲以抽象绘画和舞台设计闻名"),
          ("representative_works", "L109", "普兰波利尼设计了电子展台，用巨大的弧形金属结构组织空间")],
         section=FU, sub=""),

    card("C7662", "gerardo-dottori", "person", "赫拉尔多·托里", "Gerardo Dottori", "L109",
         "意大利未来主义画家（1884—1977），1932 年与普兰波利尼合作设计法西斯革命展的一个房间。",
         "Gerardo Dottori, futurist painter and Prampolini's collaborator.",
         [("birth_death", "L109", "赫拉尔多·托里(Gerardo Dottori, 1884—1977)"),
          ("contribution_scope", "L109", "合作为“法西斯革命展”设计的一个房间")],
         section=FU, sub=""),

    card("C7663", "futurism-and-fascism", "concept", "未来主义与法西斯的关系", "futurism and Fascism", "L111",
         "两者关系错综复杂：马里内蒂长期与墨索里尼保持联系，第二未来主义参与者众多、趣味各异，不能一概说未来主义倾向法西斯；部分人借国家项目深化艺术理念，其视觉与修辞也经多种途径进入政权文化实践。",
         "The entangled, non-uniform relationship between futurism and Fascism.",
         [("thesis", "L111", "整体而言，未来主义与法西斯的关系错综复杂"),
          ("context", "L111", "因此，我们很难说未来主义都倾向法西斯主义"),
          ("influence", "L111", "其中一些人，如普兰波利尼，通过一些国家项目深化自己的艺术理念")],
         section=FU, sub=""),

    card("C7664", "cossio-studio", "institution", "科西奥工作室", "Cossio", "L103",
         "意大利率先使用卡通动画广告的工作室，1929 年莫那开始为其自由供稿。",
         "Cossio, the studio that pioneered cartoon animation advertising in Italy.",
         [("official_name", "L103", "其中包括率先在意大利使用卡通动画广告的科西奥工作室（Cossio）"),
          ("institution_type", "L103", "自由服务于多个工作室")],
         section=FU, sub=""),

    card("C7665", "ali-ditalia", "publication", "《意大利之翼》", "Ali d'Italia", "L105",
         "法西斯航空杂志，瑞卡斯-莫那工作室为其设计大量封面，试验拼贴、蒙太奇与更概念化的图形。",
         "Ali d'Italia, the Fascist aviation magazine covered by Ricas-Munari.",
         [("title_original", "L105", "法西斯航空杂志《意大利之翼》"),
          ("contents", "L105", "他们尝试了许多新技术，如拼贴、蒙太奇以及更多概念化的图形")],
         section=FU, sub=""),
]
