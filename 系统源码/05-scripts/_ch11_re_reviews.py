# -*- coding: utf-8 -*-
"""第 11 章证据行级判读裁定（2026-12-07 · 1.3.18）。

逐行审阅 ch11 重读十一批（208 卡 / 715 证据行）后的人工语义裁定。
引文逐字性由 verify_quotes.py 全量核对；本文件判第二件事：**字段与证面的对位**。

口径
----
- 多句证面卡：字段值逐字取自本章原句，引文即其出处 → supports / confirmed。
- 单句证面卡：全卡引文同出一行（≤2 条），按最低门槛收，判 partial / pending（9 张，见 SPECIAL）。
- 图注与书影页（图 11.03—11.16、L348—L356 希腊文校勘页、L291—L305 英文广告传单、
  L368 以后参考文献）一律不作取证；跨页断句（L239/L241、L346/L364、L151/L158、L217/L223）行内截断，不拼接。
- 原文疑误照录不改，逐条记进 HINTS。
"""

SPECIAL = {}
SPECIAL_KIND = {}
SPECIAL = {'evd-south-kensington-museum-exemplar-001': ('partial',
                                              'pending',
                                              '单句证面。本卡 2 条证据行同出 L7，按最低门槛收，判 partial、留 '
                                              'pending；本章未给接受范例的具体国家清单与年份；馆本体另有旧卡，本卡只记「作为范例」这一层。'),
 'evd-south-kensington-museum-exemplar-002': ('partial',
                                              'pending',
                                              '单句证面。本卡 2 条证据行同出 L7，按最低门槛收，判 partial、留 '
                                              'pending；本章未给接受范例的具体国家清单与年份；馆本体另有旧卡，本卡只记「作为范例」这一层。'),
 'evd-second-empire-industrial-policy-001': ('partial',
                                             'pending',
                                             '单句证面。本卡 2 条证据行同出 L13，按最低门槛收，判 partial、留 '
                                             'pending；本章未给预算、法律与机构名录；「同情心」为本章叙事的评价语。'),
 'evd-second-empire-industrial-policy-002': ('partial',
                                             'pending',
                                             '单句证面。本卡 2 条证据行同出 L13，按最低门槛收，判 partial、留 '
                                             'pending；本章未给预算、法律与机构名录；「同情心」为本章叙事的评价语。'),
 'evd-department-store-001': ('partial',
                              'pending',
                              '单句证面。本卡 2 条证据行同出 L28，按最低门槛收，判 partial、留 pending；本章未给各店营业额与顾客构成；以巴黎三家为实例。'),
 'evd-department-store-002': ('partial',
                              'pending',
                              '单句证面。本卡 2 条证据行同出 L28，按最低门槛收，判 partial、留 pending；本章未给各店营业额与顾客构成；以巴黎三家为实例。'),
 'evd-louis-charles-boileau-001': ('partial',
                                   'pending',
                                   '单句证面。本卡 2 条证据行同出 L28，按最低门槛收，判 partial、留 pending；本章未给其独立作品；与埃菲尔的分工未细分。'),
 'evd-louis-charles-boileau-002': ('partial',
                                   'pending',
                                   '单句证面。本卡 2 条证据行同出 L28，按最低门槛收，判 partial、留 pending；本章未给其独立作品；与埃菲尔的分工未细分。'),
 'evd-galerie-des-machines-1878-001': ('partial',
                                       'pending',
                                       '单句证面。本卡 2 条证据行同出 L34，按最低门槛收，判 partial、留 pending；本章未给跨度、设计师与存续；1889 '
                                       '年另有「机械馆」（Galerie des Machines），两者同名不同届，本卡只记 1878。'),
 'evd-galerie-des-machines-1878-002': ('partial',
                                       'pending',
                                       '单句证面。本卡 2 条证据行同出 L34，按最低门槛收，判 partial、留 pending；本章未给跨度、设计师与存续；1889 '
                                       '年另有「机械馆」（Galerie des Machines），两者同名不同届，本卡只记 1878。'),
 'evd-ferdinand-dutert-001': ('partial',
                              'pending',
                              '单句证面。本卡 2 条证据行同出 L36，按最低门槛收，判 partial、留 pending；本章未给该馆跨度与用钢量；与其合作的康泰明见同句。'),
 'evd-ferdinand-dutert-002': ('partial',
                              'pending',
                              '单句证面。本卡 2 条证据行同出 L36，按最低门槛收，判 partial、留 pending；本章未给该馆跨度与用钢量；与其合作的康泰明见同句。'),
 'evd-victor-contamin-001': ('partial',
                             'pending',
                             '单句证面。本卡 2 条证据行同出 L36，按最低门槛收，判 partial、留 pending；本章未给其结构计算细节；只作合作者一端。'),
 'evd-victor-contamin-002': ('partial',
                             'pending',
                             '单句证面。本卡 2 条证据行同出 L36，按最低门槛收，判 partial、留 pending；本章未给其结构计算细节；只作合作者一端。'),
 'evd-schneider-laboratory-001': ('partial',
                                  'pending',
                                  '单句证面。本卡 2 条证据行同出 L48，按最低门槛收，判 partial、留 pending；本章未给实验室规模与人员；「约」为原文约数。'),
 'evd-schneider-laboratory-002': ('partial',
                                  'pending',
                                  '单句证面。本卡 2 条证据行同出 L48，按最低门槛收，判 partial、留 pending；本章未给实验室规模与人员；「约」为原文约数。'),
 'evd-german-industrial-transition-001': ('partial',
                                          'pending',
                                          '单句证面。本卡 2 条证据行同出 L101，按最低门槛收，判 partial、留 '
                                          'pending；本章未给增长率、铁路里程与城市人口数据；「相当大」为本章措辞。'),
 'evd-german-industrial-transition-002': ('partial',
                                          'pending',
                                          '单句证面。本卡 2 条证据行同出 L101，按最低门槛收，判 partial、留 '
                                          'pending；本章未给增长率、铁路里程与城市人口数据；「相当大」为本章措辞。')}
SPECIAL_KIND = {'evd-south-kensington-museum-exemplar-001': '单句证面',
 'evd-south-kensington-museum-exemplar-002': '单句证面',
 'evd-second-empire-industrial-policy-001': '单句证面',
 'evd-second-empire-industrial-policy-002': '单句证面',
 'evd-department-store-001': '单句证面',
 'evd-department-store-002': '单句证面',
 'evd-louis-charles-boileau-001': '单句证面',
 'evd-louis-charles-boileau-002': '单句证面',
 'evd-galerie-des-machines-1878-001': '单句证面',
 'evd-galerie-des-machines-1878-002': '单句证面',
 'evd-ferdinand-dutert-001': '单句证面',
 'evd-ferdinand-dutert-002': '单句证面',
 'evd-victor-contamin-001': '单句证面',
 'evd-victor-contamin-002': '单句证面',
 'evd-schneider-laboratory-001': '单句证面',
 'evd-schneider-laboratory-002': '单句证面',
 'evd-german-industrial-transition-001': '单句证面',
 'evd-german-industrial-transition-002': '单句证面'}
HINTS = {'evd-michael-thonet-002': '「莱茵之舞」（Bopped-am-Rheine）为原文排印，疑指莱茵地区风格，照录不更正；比德迈风格另有第 8 章卡，本章不重复立卡。',
 'evd-josef-von-storck-002': '本章未给其作品与职务；Kunstgewerbereform 原文连写，照录。',
 'evd-bremen-baroque-004': '「青年风格」原文写作 Jugend stil（分写），照录；本章未给该风格的建筑先例与影响范围。',
 'evd-magyar-iparmuveszet-001': '刊名原文作 Magyar Iparművészvet（疑为 Iparművészet 之误），照录不更正；本章未给主编与刊期。',
 'evd-aldus-manutius-001': '抄书吏名原文作 Immanuel Rheostats（疑为 Rhosaites 的误排），照录；本章未给其生卒年与印所名。',
 'evd-angelo-salmoiraghi-003': '公司新名原文作 Ofcina（疑为 Officina 之误），照录；本章未给其教育与其他作品。',
 'evd-gustavsberg-002': '原文「900\\~1,000名雇员」带转义符，照录；本章未给产品线与产量。',
 'evd-theophilus-hansen-001': '原文拼作 Teophilus（少一个 h），照录；本章未给其教育、雅典作品与其他建筑。',
 'evd-ignazio-porro-001': '原文名作 Ignacio（意大利语惯作 Ignazio），照录；公司原名「拉·奥菲那·菲乐特柯尼卡」见同句，未另立卡。',
 'evd-gil-blas-003': '本章把《吉尔·布拉斯》的作者写作「拉泽里·德·托马斯」并附《小癞子》原名，属原书排印/翻译问题，不更正、不合并两书；未给出版年与出版者。',
 'evd-alerdo-terzi-002': '「办公室图画记录」只随此句出现，未单独立卡；本章未给其作品名。',
 'evd-basilio-cascella-003': "两家公司名原文均作 L'Ilustrazione（单 l），照录；本章未给公司规模与刊物名。",
 'evd-toulouse-lautrec-001': '本章把 Pierre Bonnard 与 Lautrec 之名连写为一人，照录不拆；浮世绘影响见 L86，本库另有第 7 章浮世绘卡，本章不重复立卡。',
 'evd-malling-hansen-001': '原文以「名为马林·汉森的牧师」连写身份与生卒，`occupation` 字段不再单列（与生卒片段重叠），身份写入 desc；本章未给其教区。',
 'evd-kalman-kando-001': '原文写作 Kándo（o 无重音），照录；本章未给其教育与其他工程。',
 'evd-siemens-halske-003': '原文两处分别写作「西门子-哈尔斯克」与「西门子－哈尔斯克」（半角/全角连接号不同），照录；「19时期后期」亦为原文排印，未改。'}
GAPS = []

REPORT = {'status_note': '本章 208 卡 / 715 证据行全部逐行判读：多句证面卡判 supports+confirmed；9 张单句证面卡（同一行 ≤2 条）判 partial，留 '
                'pending。历史章节约 900 行未判读的欠账仍存，`--semantic` 门禁因此仍会红。',
 'gap_intro': '本章字段值一律由证据行铺出，字段名与证据行字段名一一对应，故「整字段无行」为 0；下表 3B 只登记**引文证不到字段全部措辞**的条目，已在卡内 limits 逐条写明。'}
