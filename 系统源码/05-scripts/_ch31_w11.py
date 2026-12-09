# -*- coding: utf-8 -*-
"""ch31 第 11 批：加拿大展览设计（L166—L172）。"""
import _chapter_util as U
U.CHAPTER = "ch31"
U.CHAPTER_ZH = "英联邦国家：加拿大、澳大利亚和新西兰"
U.VERSION = "1.4.0"
from _chapter_util import card

CAE = "英联邦·加拿大展示设计"

ITEMS = [
    card("C9258", "canadian-national-exhibition", "institution", "加拿大国家展览", "Canadian National Exhibition", "L166",
         "展示加拿大新发明与制造品的主要场所，1879 年起于多伦多办，初名多伦多工业展览会，1912 年改今名。",
         "The Canadian National Exhibition began in 1879.",
         [("official_name", "L166", "加拿大国家展览（Canadian National Exhibition）"),
          ("active_period", "L166", "其年展始于1879年的多伦多"),
          ("contribution_scope", "L166", "加拿大国内用于展示加拿大新发明及制造业产品，如家具、家用电器与许多其他产品的主要场所"),
          ("context", "L166", "当时，它被命名为多伦多工业展览会（Toronto Industrial Exhibition），直到1912年才改为现在的名称")],
         section=CAE),

    card("C9259", "canada-pre-1930-exhibitions", "concept", "加拿大 1930 年前国际展览", "Canada's pre-1930 international exhibitions", "L168",
         "二战前加拿大展览展馆默默无闻，多以英殖民地身份参展，1924 年参温布利大英帝国展，未参加 1925 巴黎展。",
         "Canada exhibited internationally as a British colony.",
         [("thesis", "L168", "在第二次世界大战之前的国际展览中，加拿大的展览和展馆无人知晓"),
          ("context", "L168", "在1851年的伦敦展会和19世纪的其他展会上，加拿大一般是以英国殖民地身份参展的"),
          ("context", "L168", "作为一个与英国有着强烈政治联系的国家，加拿大于1924年在温布利参与了大英帝国展"),
          ("context", "L168", "它没有参加1925年的巴黎艺术博览会"),
          ("result", "L168", "在1931年威斯敏斯特法规使其成为主权国家后，加拿大才在1937年巴黎世界博览会和1939年纽约展览会上拥有了自己的展馆")],
         section=CAE),

    card("C9260", "canada-1937-paris-pavilion", "building", "1937 巴黎世博加拿大馆", "Canadian pavilion at the 1937 Paris Exposition", "L168",
         "由政府展览委员会在伦敦设计，外观如缩小版混凝土谷物升降机依附英国馆，家具与应用艺术部门陈列现代家具。",
         "The 1937 Canadian pavilion resembled a grain elevator.",
         [("building_type", "L168", "在巴黎世博会上，由加拿大政府展览委员会在伦敦设计完成的加拿大馆"),
          ("material", "L168", "看起来就像一个缩小版的混凝土谷物升降机，依附在英国馆的建筑上"),
          ("context", "L168", "然而，家具和应用艺术部门已经竭尽全力完成了陈列在馆内的现代家具展品")],
         section=CAE),

    card("C9261", "canada-1939-ny-pavilion", "building", "1939 纽约世博加拿大馆", "Canadian pavilion at the 1939 New York World's Fair", "L170",
         "独立式体面展馆，威廉姆斯设计现代主义风格，入口四柱与直线厚重体量，内部展示日常生活与资源。",
         "The 1939 Canadian pavilion had a modernist design.",
         [("building_type", "L170", "而在1939年的纽约世界博览会上，加拿大馆看起来体面多了，它是独立式的"),
          ("commissioner", "L170", "威廉姆斯（W.F.Williams，生卒不详）设计了一个暂可称为现代主义风格的展馆"),
          ("visual_features", "L170", "这种风格体现在入口处的四根柱子和整个建筑所呈现的直线的厚重体量上"),
          ("context", "L170", "其内部设计更具有企图性，充分展示了加拿大人的日常生活和丰富的资源")],
         section=CAE),

    card("C9262", "james-crockart-exhibit", "person", "詹姆斯·克罗卡特", "James Crockart", "L170",
         "蒙特利尔商业艺术家画家蚀刻师，指导 1939 世博加拿大馆内部展品，重全景图动画地图立体景观蒙太奇。",
         "James Crockart directed the 1939 exhibit design.",
         [("contribution_scope", "L170", "内部展品是由詹姆斯·克罗卡特（James Crockart, 1885—1974）指导的，他是一名蒙特利尔的商业艺术家、画家和蚀刻师"),
          ("contribution_scope", "L170", "展览将重点放在对全景图、动画地图、立体景观和蒙太奇照片的展示上，以期吸引更多美国游客和商人造访加拿大"),
          ("visual_features", "L170", "其中有一幅大型彩色地图，或许反映了克罗卡特的蚀刻师背景，他用锃亮的铜金属描绘出航空路线、皇家骑警前哨所、田野和矿区"),
          ("context", "L170", "但在展览上几乎没有展示工业产品")],
         section=CAE),

    card("C9263", "canada-1939-exhibit-critique", "concept", "1939 世博展品批评", "Critique of Canada's 1939 exhibit", "L172",
         "第二展厅展自然资源和矿业农业林业，评论家称展品过时，未体现加拿大作为制造业大国的竞争力。",
         "Critics said Canada's exhibit was outdated.",
         [("thesis", "L172", "第二展厅主要展出了加拿大的自然资源和主要产业，如矿业、农业、林业等"),
          ("critique", "L172", "评论家抱怨道：这些展品已经过时，没能足够代表当代的加拿大"),
          ("critique", "L172", "尽管日益活跃的制造业在农具、铁路发动机、无线电和飞机设计上取得了重大突破，但加拿大在纽约的展品却没有强调本国并非只是一个资源国，而是作为制造业大国的潜在竞争力")],
         section=CAE),
]
