# -*- coding: utf-8 -*-
"""第 27 章 · 第 7 批：意大利·奥利维蒂设计项目（L232—L251）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

OL = "意大利·奥利维蒂"

ITEMS = [
    card("C7720", "adriano-olivetti", "person", "阿德里亚诺·奥利维蒂", "Adriano Olivetti", "L234",
         "奥利维蒂创始人卡米洛之子（1901—1960），1929 年任总经理，赴美考察新理性主义的企业组织，把单件作业改为高效生产，并将艺术家、建筑师与工程师编入统一设计流程。",
         "Adriano Olivetti, the general manager who made design a corporate programme.",
         [("birth_death", "L234", "阿德里亚诺·奥利维蒂（1901—1960）"),
          ("contribution_scope", "L234", "1929年担任奥利维蒂的总经理"),
          ("representative_works", "L234", "将打字机的制造时间从12个小时降到4小时，并且产量增加了30%")],
         section=OL, sub=""),

    card("C7721", "olivetti-development-office", "institution", "开发与公共实务部", "Olivetti development office", "L239",
         "1931 年阿德里亚诺组建的部门，把具有现代主义视角的艺术家、设计师与诗人集合在一起，由泽维特瑞米奇领导，是公司设计策略的实验室。",
         "The Olivetti office set up in 1931 to unite modernist artists and designers.",
         [("official_name", "L239", "1931年，他组建了“开发与公共实务部”，将具有现代主义视角的艺术家、设计师和诗人集合在一起"),
          ("institution_type", "L239", "他任命与米兰艺术和设计圈联系紧密的雷纳托·泽维特瑞米奇（Renato Zveteremich，生卒不详）担任部门领导")],
         section=OL, sub=""),

    card("C7722", "renato-zveteremich", "person", "雷纳托·泽维特瑞米奇", "Renato Zveteremich", "L239",
         "与米兰艺术和设计圈联系紧密，1931 年起出任奥利维蒂开发与公共实务部领导。",
         "Renato Zveteremich, head of Olivetti's development office.",
         [("occupation", "L239", "与米兰艺术和设计圈联系紧密"),
          ("contribution_scope", "L239", "担任部门领导")],
         section=OL, sub=""),

    card("C7723", "ivrea-factory", "building", "伊夫雷亚工厂", "Ivrea factory", "L239",
         "奥利维蒂的厂区，由七人组成员菲吉尼与波里尼扩建以适应现代化，随后又设计新总部、工人住宅与公共设施；阿德里亚诺把它设想为理想的工厂小镇。",
         "Olivetti's Ivrea works, extended by Figini and Pollini.",
         [("built_when", "L239", "他任命“七人建筑师组织”成员菲吉尼和波里尼扩建奥利维蒂的伊夫雷亚（Ivrea）工厂"),
          ("structure", "L239", "后来还委托他们设计了新的总部大楼、工人住宅以及公共设施"),
          ("current_state", "L239", "他将伊夫雷亚设想为理想的工厂小镇")],
         section=OL, sub=""),

    card("C7724", "mpi-typewriter", "work", "MPI 打字机", "MPI", "L243",
         "奥利维蒂最早的便携打字机，1932 年投产，由工程师阿尔多·马涅利设计；首次把外壳从机械结构上分离，机身因此比前代扁平。",
         "The MPI, Olivetti's first portable typewriter.",
         [("title_original", "L243", "MPI打字机在1932年生产，由工程师阿尔多·马涅利（Aldo Magnelli，生卒不详）设计"),
          ("visual_features", "L243", "未来的奥利维蒂设计最重要的部分是外壳，这是第一次将它从机械结构上分离出来")],
         section=OL, sub=""),

    card("C7725", "aldo-magnelli", "person", "阿尔多·马涅利", "Aldo Magnelli", "L243",
         "工程师（生卒不详），MPI 打字机的设计者，可能得到其兄弟、抽象艺术家阿尔伯托·马涅利的协助。",
         "Aldo Magnelli, engineer and designer of the MPI.",
         [("occupation", "L243", "工程师阿尔多·马涅利"),
          ("contribution_scope", "L243", "很可能得到了他的兄弟、抽象艺术家阿尔伯托·马涅利（Alberto Magnelli, 1888—1971）的帮助")],
         section=OL, sub=""),

    card("C7726", "xanti-schawinsky", "person", "桑迪·沙文斯基", "Xanti Schawinsky", "L243",
         "包豪斯出身的艺术家，1935 年为 MPI 设计着色拼贴照片海报，把打字机与时尚女性形象关联；并为奥利维蒂设计以小写字母构成的新 LOGO。",
         "Xanti Schawinsky, Bauhaus-trained artist who gave Olivetti its modern image.",
         [("occupation", "L243", "1935年艺术家桑迪·沙文斯基（Xanti Schawinsky）设计的海报上"),
          ("contribution_scope", "L243", "采用了着色的拼贴照片"),
          ("representative_works", "L243", "沙文斯基还为这家公司设计了新LOGO，采用大的小写字母书写的公司名字")],
         section=OL, sub=""),

    card("C7727", "studio-42", "work", "工作室 42 号打字机", "Studio 42", "L245",
         "1935 年开始销售，由沙文斯基与菲吉尼、波里尼同工程师勒扎提合作设计；外壳大于 MPI，打破方正垂直造型，并采用多样色彩而非黑色。",
         "The Studio 42 typewriter of 1935.",
         [("title_original", "L245", "公司1935年开始销售的“工作室42号”打字机"),
          ("visual_features", "L245", "它的外壳比MPI大，但它打破了早期方方正正、垂直款的打字机的造型"),
          ("what_it_encodes", "L245", "并且色彩多样，而不是为了更易于搭配家居环境而使用的黑色")],
         section=OL, sub=""),

    card("C7728", "summa-calculator", "work", "大全计算器", "Summa", "L247",
         "尼佐里 1940 年为奥利维蒂设计的第一款产品，圆润造型后来成为战后奥利维蒂打字机的主要特征。",
         "The Summa calculator of 1940, Nizzoli's first Olivetti product.",
         [("title_original", "L247", "他为这家公司设计的第一款产品是1940年的“大全”（Summa）计算器"),
          ("visual_features", "L247", "这款机器具有圆润的造型")],
         section=OL, sub=""),

    card("C7729", "leonardo-sinisgalli", "person", "列奥纳多·斯尼斯戈利", "Leonardo Sinisgalli", "L249",
         "诗人、数学家与艺术家（1908—1981），沙文斯基离开后与平托里共同领导奥利维蒂广告部，为战后广告的声誉奠基。",
         "Leonardo Sinisgalli, poet-mathematician who led Olivetti's advertising.",
         [("birth_death", "L249", "列奥纳多·斯尼斯戈利（Leonardo Sinisgalli, 1908—1981）"),
          ("contribution_scope", "L249", "成为了广告部的领导"),
          ("representative_works", "L249", "战后奥利维蒂广告世界闻名，其中斯尼斯戈利和平托里起到了重要作用")],
         section=OL, sub=""),

    card("C7730", "giovanni-pintori", "person", "乔凡尼·平托里", "Giovanni Pintori", "L249",
         "奥利维蒂广告部领导之一，曾在佩西科、帕加诺与尼佐里执教的蒙扎 ISIA 学艺术。",
         "Giovanni Pintori, ISIA-trained head of Olivetti advertising.",
         [("occupation", "L249", "乔凡尼·平托里（Giovanni Pintori）成为了广告部的领导"),
          ("education", "L249", "平托里曾经在佩西科、帕加诺和尼佐里执教的蒙扎ISIA学习艺术")],
         section=OL, sub=""),

    card("C7731", "olivetti-design-model", "concept", "奥利维蒂的设计项目", "Olivetti design programme", "L251",
         "两次大战之间意大利少有的、由顶级艺术家与管理层社会愿景共同引导的企业设计体系：建筑、产品与广告统一，设计部充当现代公司设计策略的实验室。",
         "Olivetti's integrated design programme, a laboratory for corporate design strategy.",
         [("thesis", "L251", "奥利维蒂成为了意大利甚至其他国家在内少有的由顶级艺术家和管理层的社会愿景所引导的公司"),
          ("context", "L234", "是最积极地将建筑、产品设计和广告整合为统一的设计项目的公司之一"),
          ("influence", "L251", "它的设计部充当了现代公司设计策略发展的实验室")],
         section=OL, sub=""),
]
