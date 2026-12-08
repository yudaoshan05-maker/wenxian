# -*- coding: utf-8 -*-
"""第 5 章重读 第 4 批：拉丁美洲 / 北美洲 / 文献综述（L187—L217）。"""
import _chapter_util as U
U.CHAPTER = "ch05"
U.CHAPTER_ZH = "亚洲、非洲和美洲"
U.VERSION = "1.3.16"
from _chapter_util import card

ITEMS = [
    card("C745", "maya-fine-line-vessel", "work", "玛雅细线描绘容器", "Maya fine-line painted vessels", "L189",
         "本章记玛雅陶器以细线描绘日常生活场景，叙事性强于其他拉美古文化。",
         "Recorded as Maya pottery painting daily scenes in fine line, more narrative than other ancient American cultures.",
         [("title_original", "L189", "他们留下了大量用细线描绘场景的容器"),
          ("what_it_encodes", "L189", "玛雅人在陶器上描绘了许多日常生活的不同场景")],
         section="拉丁美洲",
         limits="本章未给具体器号、尺寸与藏地；「细线」未给笔法或工具说明。"),

    card("C746", "maya-polychrome-vase", "work", "玛雅多色花瓶", "Maya polychrome vase", "L191",
         "本章记其描绘历史事件、超自然或神话场景（图 5.11）。",
         "Recorded as depicting historical, supernatural or mythological scenes (Fig. 5.11).",
         [("title_original", "L191", "多色花瓶上的复杂场景"),
          ("what_it_encodes", "L191", "描绘的是当时的历史事件，或者超自然，或神话故事（图5.11）")],
         section="拉丁美洲",
         limits="本章未给该瓶的高度、出土与馆藏；图 5.11 图注另标 600—900 年，不并入正文引文。"),

    card("C747", "teotihuacan-pottery-molds", "work", "特奥蒂瓦坎陶土模具", "Teotihuacan pottery moulds", "L187",
         "本章记出土模具数量之大与所制器类的多样。",
         "Recorded for the sheer number of excavated moulds and the variety of forms they produced.",
         [("title_original", "L187", "大量已经出土的模具表明，特奥蒂瓦坎的陶工生产了各种各样的物品"),
          ("visual_features", "L187", "从杯子、盘子、大小不同的圆柱形花瓶到海豹雕像和一些小雕像等"),
          ("what_it_encodes", "L187", "容器种类和大小各不相同")],
         section="拉丁美洲",
         limits="「一个作坊 15,000 多个模具」一句已由既有卡取证，本卡只取 L187 剩余三句，不重复引用。"),

    card("C748", "dog-sled", "work", "木质狗拉雪橇", "Wooden dog sled", "L213",
         "本章记图勒—因纽特人制造由北极特种犬拉动的木质雪橇。",
         "Recorded as a wooden sled drawn by Arctic sled dogs, made by Thule-Inuit people.",
         [("title_original", "L213", "他们还制造了一种由北极地区的特种犬拉动的木质雪橇")],
         section="北美洲",
         limits="本章只此一句，未给橇体结构、犬种与载重；多塞特文化一条另见既有 thule-culture 卡，本批不重复取证。",
         adm=("L213 给出制造者、动力来源与材质三项要素的单句陈述，实体可指称；证面仅 1 句，按最低门槛只作单条证据收",
              "work 类可指称端点：可制造、可使用的具体雪橇",
              "与本章其他器物不同指；与既有库卡无同名重复",
              "subject，可建卡但证据单薄，判读按 partial 处理")),

    card("C749", "chinese-arts-and-crafts", "publication", "《中国工艺：历史、技艺与形式》", "Chinese Arts & Crafts: History, Techniques and Forms", "L211",
         "杭间、郭秋惠著，本章列为其中国工艺叙述的文献来源之一。",
         "By Hang Jian and Guo Qiuhui, listed among the chapter's sources on Chinese craft.",
         [("title_original", "L211", "杭间和郭秋惠的《中国工艺：历史、技艺与形式》（Chinese Arts & Crafts: History, Techniques and Forms）"),
          ("contents", "L211", "提供了其他关于中国手工艺品的信息"),
          ("bibliographic_boundary", "L211", "这本书是关于中国工艺品的宝贵文献来源")],
         section="文献综述",
         limits="本章未给版次、页码与具体征引段落；作者名的中译按本章照录。"),

    card("C750", "habib-medieval-india-technology", "publication", "《中世纪印度科技 650—1750》", "Technology in Medieval India c. 650-1750", "L215",
         "伊尔凡·哈比布著，本章称其为早期印度科技信息的有用来源。",
         "By Irfan Habib, called a useful source for early Indian technology.",
         [("title_original", "L215", "伊尔凡·哈比布（Irfan Habib）的《中世纪印度科技650—1750》（Technology in Medieval Indiac 650—1750）"),
          ("contents", "L215", "是早期印度科技信息的有用文献来源")],
         section="文献综述",
         limits="原文英文书名作「Medieval Indiac」多一 c，照录不改；本章未给版次与页码。"),

    card("C751", "vanina-urban-crafts", "publication", "《中世纪印度的城市手工业和工匠》", "Urban Crafts and Craftsmen in Medieval India", "L215",
         "尤金尼亚·瓦里纳著，本章与哈比布书并列。",
         "By Eugenia Vanina, listed alongside Habib's book.",
         [("title_original", "L215", "尤金尼亚·瓦里纳（Eugenia Varina）的《中世纪印度的城市手工业和工匠：十三至十八世纪》（Urban Crafts and Craftsmen in Medieval India: Thirteenth-Eighteenth Centuries）")],
         section="文献综述",
         limits="本章只以「也是如此」带过，未给该书内容要点；作者名的两种转写（Varina/Vanina）照录本章正文。"),

    card("C752", "blier-royal-arts-africa", "publication", "《非洲皇家艺术：形式的威严》", "The Royal Arts of Africa: The Majesty of Form", "L215",
         "布莉尔著，本章称其对早期非洲艺术作了精彩叙述。",
         "By Suzanne Preston Blier, praised for its account of early African art.",
         [("title_original", "L215", "苏珊娜·普莱斯顿·布莉尔（Suzanne Preston Blier）的《非洲皇家艺术：形式的威严》（The Royal Arts of Africa: The Majesty of Form）"),
          ("contents", "L215", "对早期的非洲艺术作了精彩的叙述")],
         section="文献综述",
         limits="本章未给版次与页码；「精彩」是本章评语，保留为评价不加引号外推。"),

    card("C753", "perani-smith-visual-arts-africa", "publication", "《非洲视觉艺术：性别、权力和生命轮回仪式》", "The Visual Arts of Africa: Gender, Power, and Life Cycle Rituals", "L215",
         "佩兰尼与史密斯合著，本章归入非洲工艺的社会问题一类。",
         "By Judith Perani and Fred T. Smith, grouped with works on social questions in African craft.",
         [("title_original", "L215", "朱迪斯·佩兰尼（Judith Perani）和弗雷德·T.史密斯(Fred T. Smith)的《非洲视觉艺术：性别、权力和生命轮回仪式》")],
         section="文献综述",
         limits="本章只列书名，未给内容要点与版次；书名后半在本行随换行处截断，不跨行拼接。"),

    card("C754", "miller-art-of-mesoamerica", "publication", "《中美洲艺术——从奥尔梅克文明到阿兹特克文明》", "The Art of Mesoamerica from Olmec to Aztec", "L217",
         "玛丽·艾伦·米勒著，修订版，本章列为拉美工艺文献。",
         "By Mary Ellen Miller, revised edition, listed among sources on Latin American craft.",
         [("title_original", "L217", "玛丽·艾伦·米勒（Mary Ellen Miller）的《中美洲艺术——从奥尔梅克文明到阿兹特克文明·修订版》（The Art of Mesoamerica from Olmec to Aztec, Rev. ed.）"),
          ("contents", "L217", "都是拉丁美洲手工艺领域的有用文献来源")],
         section="文献综述",
         limits="「都是」同时指涉本句两书，本卡只取与该书对应的前半，不把它读作单书评语。"),

    card("C755", "stone-miller-art-of-andes", "publication", "《安第斯艺术——从查文文化到印加文化》", "Art of the Andes from Chavin to Inca", "L217",
         "丽贝卡·斯通·米勒著，第二版，本章与米勒书中美洲并列。",
         "By Rebecca Stone Miller, second edition, listed alongside Miller's Mesoamerica volume.",
         [("title_original", "L217", "丽贝卡·斯通·米勒（Rebecca Stone Miller）的《安第斯艺术——从查文文化到印加文化·第二版》（Art of the Andes from Chavin to Inca, 2nd ed.）")],
         section="文献综述",
         limits="本章只列书名与版次；未给内容要点，不据书名推该书论点。"),

    card("C756", "salinas-flores-tecnologia", "publication", "《前哥伦布时期的墨西哥科技与设计》", "Tecnología y Diseño en el México Prehispánico", "L217",
         "萨利纳斯·弗洛里斯著，本章称其从设计师角度审视前哥伦布时期墨西哥手工艺。",
         "By Oscar Salinas Flores, said to examine pre-Columbian Mexican craft from a designer's viewpoint.",
         [("title_original", "L217", "奥斯卡·萨利纳斯·弗洛里斯（Oscar Salinas Flores）在《前哥伦布时期的墨西哥科技与设计》（Tecnología y Diseño en el México Prehispánico）"),
          ("contents", "L217", "则从设计师的角度审视了前哥伦布时期的墨西哥手工艺领域")],
         section="文献综述",
         limits="本章未给版次与页码；「设计师的角度」是本章对该书取向的概括。"),
]
