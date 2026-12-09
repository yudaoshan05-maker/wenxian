# -*- coding: utf-8 -*-
"""第 27 章 · 第 15 批：苏联·五年计划、社会主义现实主义与宣传（L497—L532）。"""
import _chapter_util as U

U.CHAPTER = "ch27"
U.CHAPTER_ZH = "意大利、德国、苏联和葡萄牙"
U.VERSION = "1.4.0"
from _chapter_util import card

SU = "苏联·五年计划与宣传"

ITEMS = [
    card("C7860", "joseph-stalin", "person", "约瑟夫·斯大林", "Joseph Stalin", "L499",
         "1924 年列宁去世后进入执政「三驾马车」，1928 年成为党内最有权势者，次年确立领袖地位；以五年计划、农业集体化、社会主义现实主义与个人崇拜统治苏联。",
         "Joseph Stalin, Soviet leader from the late 1920s.",
         [("contribution_scope", "L499", "1924年弗拉基米尔·伊里奇·列宁去世后，共产党的领导权移交给包括约瑟夫·斯大林在内的执政“三驾马车”"),
          ("representative_works", "L499", "到了1928年，斯大林已经成为了共产党内最有权势的人物"),
          ("occupation", "L505", "斯大林也制造个人崇拜")],
         section=SU, sub=""),

    card("C7861", "five-year-plans", "concept", "五年计划", "Five-Year Plans", "L501",
         "斯大林自 1928 年起推行的一系列国家计划，以集体农业与巨型工业单位取代新经济政策的开放氛围，要求人民作出巨大牺牲以建成经济与政治领先的政权。",
         "The Five-Year Plans that ended the New Economic Policy.",
         [("thesis", "L501", "这些目标被编入了一系列五年计划"),
          ("context", "L501", "他呼吁俄罗斯人民做出巨大牺牲来实现英雄主义的目标"),
          ("influence", "L503", "以大型国家农业合作社取代私人农场以及巨大的工业单位的建立")],
         section=SU, sub=""),

    card("C7862", "socialism-in-one-country", "term", "单一国家的社会主义", "socialism in one country", "L501",
         "斯大林与托洛茨基「不断拓展革命边界」相对的路线信条，主张先在一国建成社会主义。",
         "Socialism in one country, Stalin's doctrine against Trotsky's expansionism.",
         [("term_original", "L501", "斯大林则和他不同，拥护“单一国家的社会主义”信条"),
          ("definition", "L501", "斯大林的竞争对手列夫·托洛茨基（Leon Trotsky）相信共产党必须拓展苏联的边界才能获得胜利")],
         section=SU, sub=""),

    card("C7863", "collectivization", "concept", "农业集体化", "collectivization", "L503",
         "把农民私有土地并入大型国有合作农场、强制农民先为国家工作的政策；过程残酷，1933 年百万农民死于大饥荒。",
         "Collectivization, the forced merger of peasant land into state farms.",
         [("thesis", "L503", "斯大林将他们的私有土地并入大型国有合作农场，并且强迫所有农民首先为国家工作"),
          ("critique", "L503", "这种农业集体化是个残酷的过程，导致农民巨大的个人消耗"),
          ("influence", "L503", "1933 年百万农民死于一场大饥荒")],
         section=SU, sub=""),

    card("C7864", "socialist-realism", "term", "社会主义现实主义", "Socialist Realism", "L505",
         "1934 年作协会议确定的苏联官方美学，以英雄主义行为与成就的神话故事歌颂国家与领袖，通行于文学、绘画、摄影、展览与建筑。",
         "Socialist Realism, the official Soviet aesthetic from 1934.",
         [("term_original", "L505", "1934年的作协会议上，社会主义现实主义被确定为文学和其他艺术的官方美学"),
          ("definition", "L505", "它的目的是通过塑造英雄主义行为和成就的神话故事，歌颂国家和它的领导者"),
          ("scope_note", "L505", "1932年，一项政府法令规定取消所有独立艺术团体")],
         section=SU, sub=""),

    card("C7865", "great-purges", "event", "大清洗运动", "Great Purges", "L507",
         "1930 年代末的恐怖政治运动，迫害工程师、艺术家、管理者乃至高级军官，制造全社会恐惧氛围，直到 1941 年抗德动员才结束。",
         "The Great Purges of the late 1930s.",
         [("date", "L507", "20世纪30年代末，毁灭了许多苏联公民的“大清洗运动”开始"),
          ("result", "L507", "迫害了许多国家杰出的工程师、艺术家、管理者甚至一些高级军官")],
         section=SU, sub=""),

    card("C7866", "pressa-cologne-1928", "event", "科隆出版国际展苏联馆", "Pressa Cologne 1928", "L513",
         "1928 年德国政府在科隆举办印刷、广告与出版国际展，苏联馆由李茨斯基领衔设计，以 20 个展区、220 多个展位的规模为大型国家展览立下新标准。",
         "The Soviet pavilion at Pressa, Cologne 1928.",
         [("date", "L513", "为1928年德国政府在科隆组织的印刷、广告和出版方面的“出版国际展”上的苏联馆创作一个大型展览"),
          ("participants", "L513", "EI.李茨斯基成为了这些展览设计的领导人物"),
          ("result", "L515", "这次展览包括20个展区，220多个独立展位")],
         section=SU, sub=""),

    card("C7867", "sergei-senkin", "person", "谢尔盖·森金", "Sergei Senkin", "L517",
         "苏联设计师，与李茨斯基合作科隆苏联馆中伸展的照片壁画墙，叙述出版业对大众教育的贡献。",
         "Sergei Senkin, Lissitzky's collaborator on the photomural wall.",
         [("occupation", "L517", "李茨斯基与谢尔盖·森金（Sergei Senkin）一起创作的伸展的照片壁画墙"),
          ("contribution_scope", "L517", "他们将大量照片拼贴在一起，描述苏联出版业如何为大众教育做出贡献")],
         section=SU, sub=""),

    card("C7868", "red-star-motif", "work", "科隆苏联馆红星装置", "red star installation", "L517",
         "苏联馆的核心装置：一颗巨大红星，政治文本环绕其周，上方悬挂带一系列悬浮球体的环形造型，垂直传送带呈现信息与「U.S.S.R」巨大图形。",
         "The giant red star at the centre of the Soviet pavilion.",
         [("title_original", "L517", "展览的核心是一颗巨大的红星"),
          ("visual_features", "L517", "一个带有一系列悬浮的球体的惊人环形造型悬挂在它的上面"),
          ("what_it_encodes", "L517", "移动的垂直传送带上呈现着信息和拼成“U.S.S.R”的巨大图形")],
         section=SU, sub=""),

    card("C7869", "isogiz", "institution", "国家艺术出版社", "ISOGIZ", "L527",
         "五年计划时期协调全苏海报制作的国家机构，负责各类主题海报；1930 年代末起斯大林形象在其出品中出现愈频。",
         "ISOGIZ, the state publisher coordinating Soviet poster production.",
         [("official_name", "L527", "海报的协调机构是ISOGIZ，即“国家艺术出版社”"),
          ("institution_type", "L527", "它负责各种主题的海报的制作"),
          ("collections", "L527", "到了20世纪30年代末，斯大林的形象开始更经常地出现")],
         section=SU, sub=""),

    card("C7870", "gustav-klucis", "person", "古斯塔夫·克卡西斯", "Gustav Klucis", "L529",
         "拉脱维亚裔苏联海报艺术家，1930 年代初创作系列照片拼贴海报，把工人农民与劳动工具并置，以军旅式方阵构图歌颂五年计划。",
         "Gustav Klucis, master of the Soviet photomontage poster.",
         [("occupation", "L529", "20世纪30年代初期古斯塔夫·克卡西斯（Gustav Klucis）设计了一系列照片拼贴海报"),
          ("contribution_scope", "L529", "将苏联工人和农民与劳动工具组合在一起"),
          ("representative_works", "L529", "他的海报上的三名矿工，年龄从年轻到年老")],
         section=SU, sub=""),

    card("C7871", "valentina-kulagina", "person", "瓦伦蒂娜·克卡西斯", "Valentina Kulagina", "L529",
         "苏联海报艺术家（1902—1987），克卡西斯之妻，少数擅长描绘劳动妇女的女性海报作者之一。",
         "Valentina Kulagina, one of the few women poster artists depicting working women.",
         [("birth_death", "L529", "瓦伦蒂娜·克卡西斯（Valentina Kulagina, 1902—1987）"),
          ("contribution_scope", "L529", "是擅长描绘劳动妇女的少数女性海报艺术家之一")],
         section=SU, sub=""),

    card("C7872", "natalia-pinus", "person", "娜塔莉亚·皮纽斯", "Natalia Pinus", "L529",
         "克卡西斯的学生、苏联海报艺术家（1901—1980），1933 年三联张《集体农场的妇女有力量》画斯大林与两名劳动妇女。",
         "Natalia Pinus, author of the 1933 triptych on collective-farm women.",
         [("birth_death", "L529", "娜塔莉亚·皮纽斯（Natalia Pinus, 1901—1980）"),
          ("contribution_scope", "L529", "设计者是克卡西斯的学生")],
         section=SU, sub=""),

    card("C7873", "women-of-collective-farms", "work", "《集体农场的妇女有力量》", "Women of the Collective Farm", "L529",
         "皮纽斯 1933 年的三联张海报：斯大林居中，两侧各一名妇女，一开拖拉机、一在脱粒；以正面形象掩盖农业集中化的粗暴。",
         "Pinus's 1933 triptych linking Stalin with collective-farm women.",
         [("title_original", "L529", "1933年一套的题为《集体农场的妇女有力量》的三联张海报"),
          ("visual_features", "L529", "画面上斯大林两侧是两名妇女，一位开着拖拉机，另一位正在给麦子脱粒"),
          ("what_it_encodes", "L529", "掩盖了农业集中化的粗暴政策")],
         section=SU, sub=""),

    card("C7874", "soviet-poster-1930s", "concept", "1930 年代苏联宣传画", "Soviet poster of the 1930s", "L529",
         "五年计划重启的宣传画以男女工人为主角，把劳动歌颂为计划脊梁；与内战时期「团结对敌」的图像不同，其正面形象与现实之间的落差构成其时代特征。",
         "The 1930s Soviet poster, whose affirmative imagery masked reality.",
         [("thesis", "L527", "随着五年计划的开始，宣传海报又活跃起来，但这个时候，主角成为男女工人"),
          ("context", "L529", "五年计划的海报中女性是很常见的主题，特别是女农民"),
          ("critique", "L529", "外表和现实之间的差异使20世纪30年代的苏联宣传画不同于内战时期的海报")],
         section=SU, sub=""),

    card("C7875", "soviet-exhibitions-abroad", "concept", "苏联海外展览宣传", "Soviet exhibitions abroad", "L513",
         "1928—1930 年苏联以参加海外大型展览为主要对外宣传手段，展示一个在思想与社会经济成就上均与西方竞争的国家形象；李茨斯基是这套展览设计的领导者。",
         "Soviet participation in foreign exhibitions as image-building, 1928-1930.",
         [("thesis", "L513", "展示的主要媒介是苏联政府1928年到1930年之间在国外参加的一些大型展览"),
          ("context", "L513", "这是一个开始与西方列强竞争的国家，不仅仅在思想领域，而且在社会和经济成就上"),
          ("influence", "L515", "为大型国家展览建立了新标准")],
         section=SU, sub=""),
]
