# -*- coding: utf-8 -*-
"""第 28 章 · 第 11 批：史都本、康宁与利贝的现代玻璃器皿（L221—L235）。"""
import _chapter_util as U

U.CHAPTER = "ch28"
U.CHAPTER_ZH = "美国（1917—1941）"
U.VERSION = "1.4.0"
from _chapter_util import card

US = "美国·玻璃器皿"

ITEMS = [
    card("C8147", "steuben-glass-works", "institution", "史都本玻璃工厂", "Steuben Glass Works", "L221",
         "1903 年由霍克斯与卡德创办的玻璃厂，以工艺与色彩见长，与蒂芙尼公司竞争；1918 年被康宁玻璃公司收购为分公司，1930 年代在提革与沃的主导下转向精英化定位。",
         "Steuben Glass Works, absorbed by Corning in 1918.",
         [("official_name", "L221", "史都本玻璃工厂（Steuben Glass Works）"),
          ("active_period", "L221", "1903年创办"),
          ("parent_institution", "L221", "1918年，史都本公司被更大型的康宁玻璃公司收购，成为它的分公司之一")],
         section=US, sub=""),

    card("C8148", "frederick-carder", "person", "弗雷德里克·卡德", "Frederick Carder", "L221",
         "英国出身的美国玻璃工艺家（1863—1963），史都本创办人之一，以玻璃工艺与色彩造诣使史都本可与蒂芙尼竞争；1933 年离厂后任康宁玻璃公司设计总监。",
         "Frederick Carder, the glass technologist behind Steuben.",
         [("birth_death", "L221", "弗雷德里克·卡德（Frederick Carder, 1863—1963）"),
          ("contribution_scope", "L221", "卡德在玻璃工艺和色彩上造诣深厚，使史都本公司成功地与路易斯·康福特·蒂芙尼（Louis Comfort Tiffany）领导的更著名的玻璃公司形成竞争"),
          ("representative_works", "L221", "他的革新性的作品之一是一套玻璃把手的刀叉和勺子"),
          ("occupation", "L221", "成为整个康宁玻璃公司的设计总监")],
         section=US, sub=""),

    card("C8149", "walter-dorwin-teague", "person", "沃尔特·道文·提革", "Walter Dorwin Teague", "L223",
         "美国工业设计师（1883—1960），1932 年前后受史都本聘请设计现代玻璃器皿，并参与其广告与公关、目录制定；主张以命名与形象把史都本玻璃塑造为身份象征，是工业设计师介入大企业产品线的早期范例。",
         "Walter Dorwin Teague, who repositioned Steuben as an elite brand.",
         [("birth_death", "L223", "沃尔特·道文·提革（Walter Dorwin Teague, 1883—1960）"),
          ("contribution_scope", "L223", "设计一批现代风格的玻璃器皿，包括碗盘、花瓶、摆设以及各种水晶高脚杯"),
          ("representative_works", "L223", "他建议公司塑造一个新的形象，使拥有史都本玻璃产品成为身份的象征")],
         section=US, sub=""),

    card("C8150", "steuben-modern-glass", "work", "史都本现代玻璃器皿", "Steuben modern glassware", "L223",
         "提革为史都本设计的碗盘、花瓶、摆设与水晶高脚杯；高脚杯以圣托贝、海滨、蓝色帝国、温斯顿等暗示精英身份的名字命名，配合公司新形象。",
         "Teague's Steuben glassware with elitist model names.",
         [("title_original", "L223", "包括碗盘、花瓶、摆设以及各种水晶高脚杯"),
          ("visual_features", "L223", "他的高脚杯设计都使用了能暗示精英身份的名字，如圣托贝、海滨、蓝色帝国以及温斯顿")],
         section=US, sub=""),

    card("C8151", "sidney-behler-waugh", "person", "西德尼·贝勒·沃", "Sidney Behler Waugh", "L225",
         "美国雕塑家（1904—1963），1936 年受康宁公司之托重组史都本分公司并任主设计师至去世；作品突出无彩水晶，多作带刻花的神话人物或动物碗碟，风格近奥勒福什的瑞典刻花玻璃。",
         "Sidney Waugh, who made Steuben crystal an elite product.",
         [("birth_death", "L225", "西德尼·贝勒·沃（Sidney Behler Waugh, 1904—1963）"),
          ("occupation", "L225", "雕塑家"),
          ("contribution_scope", "L225", "沃一直担任史都本的主设计师"),
          ("representative_works", "L225", "他设计了大量带刻花的水晶碗碟，通常是神话人物或动物")],
         section=US, sub=""),

    card("C8152", "corning-glass", "institution", "康宁玻璃公司", "Corning Glass Works", "L221",
         "美国大型玻璃企业，1918 年收购史都本为其分公司，1930 年代以无彩水晶玻璃确立高端路线，并率先引入工业设计师参与产品线规划。",
         "Corning, the parent company of Steuben.",
         [("official_name", "L221", "康宁玻璃公司"),
          ("collections", "L225", "康宁的无彩水晶玻璃")],
         section=US, sub=""),

    card("C8153", "libbey-glass", "institution", "利贝玻璃公司", "Libbey Glass Company", "L227",
         "美国玻璃企业，19 世纪 90 年代起在切割玻璃上享有国际声誉，率先使用自动化制杯机，在餐馆用玻璃器皿市场取得成功；1930 年代转向家居市场并聘请戴斯凯等设计师。",
         "Libbey, the automated glassworks that turned to designers.",
         [("official_name", "L227", "利贝玻璃公司（Libbey Glass Company）"),
          ("institution_type", "L227", "自19世纪90年代就在切割玻璃方面享有国际声誉，随后率先使用了自动化制造玻璃的新机器")],
         section=US, sub=""),

    card("C8154", "no-nik", "term", "「No-Nik」安全边缘", "No-Nik safety edge", "L227",
         "利贝工程部 1920 年代中期开发的珠唇边缘工艺的专利商标，使玻璃器皿抗碎性更好，是其餐馆用玻璃杯成功的技术基础。",
         "No-Nik, Libbey's patented beaded rim.",
         [("term_original", "L227", "销售时使用专利商标“No-Nik安全边缘”"),
          ("definition", "L227", "在玻璃边缘使用珠唇，使玻璃具有较好的抗碎性")],
         section=US, sub=""),

    card("C8155", "edwin-fuerst", "person", "埃德温·W.富尔斯特", "Edwin W. Fuerst", "L231",
         "美国玻璃设计师（1903—1988），曾在托莱多艺术博物馆设计学校学习与任教，1938 年任利贝设计部主管；其透明玻璃配坚实方形基座的水瓶与杯具近斯堪的纳维亚风格，作为「美国现代风格」系列出售。",
         "Edwin Fuerst, head of design at Libbey from 1938.",
         [("birth_death", "L231", "埃德温·W.富尔斯特（Edwin W. Fuerst, 1903—1988）"),
          ("occupation", "L231", "曾在托莱多艺术博物馆设计学校学习和任教的设计师"),
          ("contribution_scope", "L231", "1938年担任了设计部的主管"),
          ("representative_works", "L231", "他的玻璃水瓶、玻璃杯和其他器皿采用透明玻璃，安装在坚实的方形基座上")],
         section=US, sub=""),

    card("C8156", "libbey-american-modern", "work", "利贝「美国现代风格」系列", "Libbey American Modern", "L231",
         "利贝 1940 年推出的家居玻璃产品线，用以取代因战争难以销售的欧洲当代艺术玻璃器皿，由富尔斯特主导设计。",
         "Libbey's American Modern glass line of 1940.",
         [("title_original", "L231", "它们被作为利贝公司的“美国现代风格”产品系列出售"),
          ("year", "L231", "这条产品线1940年推出"),
          ("what_it_encodes", "L231", "取代了因战争销售变得很困难的欧洲当代艺术玻璃器皿")],
         section=US, sub=""),

    card("C8157", "george-sakier", "person", "乔治·夏凯尔", "George Sakier", "L233",
         "前杂志美编、美国最早的工业设计师之一（1897—1988），为福斯托里亚玻璃公司设计带刻花与棱纹的花瓶。",
         "George Sakier, magazine art director turned industrial designer.",
         [("birth_death", "L233", "乔治·夏凯尔（George Sakier, 1897—1988）"),
          ("occupation", "L233", "前杂志美编和美国最早的工业设计师之一")],
         section=US, sub=""),

    card("C8158", "reuben-haley", "person", "鲁本·黑利", "Reuben Haley", "L235",
         "美国玻璃、金属与陶瓷器皿设计师（1872—1933），1928 年为匹兹堡的联合玻璃公司设计「鲁巴·罗比克」系列。",
         "Reuben Haley, designer of Ruba Rombic.",
         [("birth_death", "L235", "鲁本·黑利（Reuben Haley, 1872—1933）"),
          ("contribution_scope", "L235", "1928年为联合玻璃公司（Consolidated Glass Company）设计了“鲁巴·罗比克”系列")],
         section=US, sub=""),

    card("C8159", "ruba-rombic", "work", "「鲁巴·罗比克」系列", "Ruba Rombic", "L235",
         "黑利 1928 年为联合玻璃公司设计的 30 件玻璃器皿，以不规则霜化玻璃片构成立体派外观，灵感来自拉里科 1925 年巴黎博览会的设计；因过于古怪，三年后停产。",
         "Ruba Rombic, cubist glass too strange for the mass market.",
         [("title_original", "L235", "设计了“鲁巴·罗比克”系列"),
          ("year", "L235", "1928年为联合玻璃公司"),
          ("visual_features", "L235", "这30件器皿采用不规则的霜化玻璃片组成的"),
          ("what_it_encodes", "L235", "它的灵感来自新艺术运动设计师赫奈·拉里科（René Lalique）1925年在巴黎博览会上展出的设计")],
         section=US, sub=""),

    card("C8160", "consolidated-glass", "institution", "联合玻璃公司", "Consolidated Glass Company", "L235",
         "匹兹堡地区的小型玻璃企业，两年前才开始制造艺术玻璃器皿，1928 年推出黑利设计的「鲁巴·罗比克」系列。",
         "Consolidated Glass, the small Pittsburgh firm behind Ruba Rombic.",
         [("official_name", "L235", "联合玻璃公司（Consolidated Glass Company）"),
          ("location", "L235", "匹兹堡地区的一家小公司"),
          ("active_period", "L235", "仅仅在那两年前才开始制造艺术玻璃器皿")],
         section=US, sub=""),
]
