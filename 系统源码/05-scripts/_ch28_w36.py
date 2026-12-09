# -*- coding: utf-8 -*-
"""第 28 章 · 第 36 批：联邦艺术项目与社区艺术中心（L651）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

EDU = "美国·设计教育"

ITEMS = [
    card("C8519", "community-art-centers", "concept", "社区艺术中心", "community art centres", "L651",
         "联邦艺术项目资助的一类机构：把艺术与手工艺的培训、展览带到远离艺术学校、画廊或博物馆的边远地区与郊区；许多设在非洲裔美国人社区。",
         "Community art centres funded by the Federal Art Project.",
         [("thesis", "L651", "“联邦艺术项目”也资助社区艺术中心，试图将艺术与手工艺培训和展览带到难以接触到艺术学校、画廊或博物馆的边远地区或郊区"),
          ("context", "L651", "许多社区艺术中心建立在非洲裔美国人社区")],
         section=EDU),

    card("C8520", "harlem-community-art-center", "institution", "哈莱姆社区艺术中心", "Harlem Community Art Center", "L651",
         "联邦艺术项目支持下最有名的社区艺术中心；1937—1942 年间向大量黑人学生提供艺术、手工艺与设计课程，先后由萨维奇与班尼特主持。",
         "The Harlem Community Art Center.",
         [("official_name", "L651", "哈莱姆社区艺术中心"),
          ("active_period", "L651", "1937年到1942年之间"),
          ("collections", "L651", "向大量黑人学生提供了艺术、手工艺和设计课程")],
         section=EDU),

    card("C8521", "augusta-savage", "person", "奥古斯塔·萨维奇", "Augusta Savage", "L651",
         "女雕刻家、著名艺术教育家（1892—1962），1938 年之前任哈莱姆社区艺术中心主管。",
         "Augusta Savage, the centre's first director.",
         [("birth_death", "L651", "奥古斯塔·萨维奇（Augusta Savage, 1892—1962）"),
          ("occupation", "L651", "女雕刻家"),
          ("contribution_scope", "L651", "她也是一名著名的艺术教育家")],
         section=EDU, rel=[("employed_by", "harlem-community-art-center", "L651 载其为中心主管。", "哈莱姆社区艺术中心")]),

    card("C8522", "gwen-bennett", "person", "格温·班尼特", "Gwen Bennett", "L651",
         "诗人、艺术家与插画家（1902—1981），1938 年接任哈莱姆社区艺术中心主管。",
         "Gwen Bennett, who succeeded Savage at the centre.",
         [("birth_death", "L651", "格温·班尼特（Gwen Bennett, 1902—1981）"),
          ("occupation", "L651", "接着诗人、艺术家和插画家"),
          ("contribution_scope", "L651", "接任这个工作")],
         section=EDU, rel=[("employed_by", "harlem-community-art-center", "L651 载其接任中心主管。", "哈莱姆社区艺术中心")]),

    card("C8523", "louise-e-jefferson", "person", "路易丝·E.杰佛逊", "Louise E. Jefferson", "L651",
         "商业艺术家（1908—2002），在哈莱姆社区艺术中心教授纺织品设计，是该中心非裔美国女性教师群体的一员。",
         "Louise E. Jefferson, who taught textiles at the Harlem centre.",
         [("birth_death", "L651", "路易丝·E.杰佛逊（Louise E. Jefferson, 1908—2002）"),
          ("occupation", "L651", "教授纺织品设计的商业艺术家")],
         section=EDU, rel=[("employed_by", "harlem-community-art-center", "L651 载其在该中心授课。", "哈莱姆社区艺术中心")]),

    card("C8524", "octavia-clark", "person", "奥克塔维亚·克拉克", "Octavia Clark", "L651",
         "擅长礼服设计的教师（生卒不详），在哈莱姆社区艺术中心任教。",
         "Octavia Clark, who taught dress design there.",
         [("birth_death", "L651", "奥克塔维亚·克拉克（Octavia Clark，生卒不详）"),
          ("occupation", "L651", "擅长礼服设计的")],
         section=EDU, rel=[("employed_by", "harlem-community-art-center", "L651 载其在该中心授课。", "哈莱姆社区艺术中心")]),

    card("C8525", "sarah-west", "person", "萨拉·维斯特", "Sarah West", "L651",
         "教授金属工艺的教师（生卒不详），在哈莱姆社区艺术中心任教。",
         "Sarah West, who taught metalwork there.",
         [("birth_death", "L651", "萨拉·维斯特（Sarah West，生卒不详）"),
          ("occupation", "L651", "教授金属工艺的")],
         section=EDU, rel=[("employed_by", "harlem-community-art-center", "L651 载其在该中心授课。", "哈莱姆社区艺术中心")]),

    card("C8526", "south-side-community-art-center", "institution", "南部社区艺术中心", "South Side Community Art Center", "L651",
         "1940 年创办于芝加哥，为非裔美国人提供艺术教育，并成为讨论「非裔美国人能否从事设计工作」的场所；主要创立者为艺术家巴勒斯。",
         "The South Side Community Art Center in Chicago.",
         [("official_name", "L651", "南部社区艺术中心"),
          ("active_period", "L651", "1940年创办的"),
          ("location", "L651", "在芝加哥"),
          ("collections", "L651", "也成为非洲裔美国人接受艺术教育的场所")],
         section=EDU),

    card("C8527", "margaret-burroughs", "person", "玛格丽特·巴勒斯", "Margaret Burroughs", "L651",
         "艺术家（1915—2010），芝加哥南部社区艺术中心的主要创立者。",
         "Margaret Burroughs, founder of the South Side center.",
         [("birth_death", "L651", "玛格丽特·巴勒斯（Margaret Burroughs, 1915—2010）"),
          ("occupation", "L651", "它的主要创立者是艺术家")],
         section=EDU, rel=[("founded_by", "south-side-community-art-center", "L651 载其为该中心主要创立者。", "南部社区艺术中心")]),

    card("C8528", "william-mcbride", "person", "威廉·迈克布莱德", "William McBride", "L651",
         "艺术家（?—2000），芝加哥南部社区艺术中心对设计感兴趣的著名教师。",
         "William McBride, the design-minded teacher at the South Side center.",
         [("birth_death", "L651", "威廉·迈克布莱德（William McBride, ?—2000）"),
          ("occupation", "L651", "其中对设计感兴趣的著名教师还有")],
         section=EDU, rel=[("employed_by", "south-side-community-art-center", "L651 载其在该中心任教。", "南部社区艺术中心")]),

    card("C8529", "black-women-design-teachers", "concept", "非裔美国女性在社区艺术中心的教学作用", "African American women as design teachers", "L651",
         "社区艺术中心的教师男女兼有，但非裔美国女性起了重要作用：杰佛逊教纺织品、克拉克教礼服、维斯特教金属工艺；南部社区艺术中心更把「非裔美国人从事设计工作的可能性」变成公开议题。",
         "The role of African American women teaching design in the centres.",
         [("thesis", "L651", "虽然教师有男有女，但非洲裔美国妇女作为教师起到了重要作用"),
          ("context", "L651", "并且在那里，人们讨论了非洲裔美国人从事设计工作的可能性")],
         section=EDU),
]
