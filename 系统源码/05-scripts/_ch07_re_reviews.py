# -*- coding: utf-8 -*-
"""第 7 章重读证据行级判读裁定（2026-12-07 · 1.3.17）。

逐行审阅 ch07 重读七批（162 卡 / 243 证据行）后的人工语义裁定。
引文逐字性由 verify_quotes.py 全量核对（243 匹配 / 0 不匹配）；
本文件判第二件事：**字段与证面的对位**。

口径
----
- 多证据卡：字段值逐字取自本章原句，引文即其出处 → supports / confirmed。
- 单证据卡：本章对该对象只有 1 句可引，按最低门槛收，判 partial / pending；
  待他章或他源补证再升格（94 张卡，见 SPECIAL）。
- 旧卡已占用的句子不重复取证；被占对象与半句材料登记进 GAPS，只报不改。
- 原始 OCR 的书影页（L75—L135、L161—L172、L216—L241、L253—L327、
  L458—L469）不是正文，一律排除取证；不跨图注断句拼接复原（L424/L426
  的图版页码「165 作的水平」处即按行断开，不接读）。
- 原文疑误照录不改，逐条记进 HINTS：L29「the Asenta kingdom」、L53
  「Paccba／Chicba」、L137「Rebbeca／Rebecca」、L149「Guatamala」、L490
  「Reeser／Reese」「Anant Kakbar／Kakba」、L71「Nahautl」。
"""

SPECIAL = {
    'evd-east-india-company-india-001': (
        'partial', 'pending',
        '单句证面。本章未给公司特许状年份、股本与在印据点；两处证据分属简介与印度节。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-chinese-maritime-trade-without-conquest-001': (
        'partial', 'pending',
        '单句证面。本章未给具体朝代、港口与贸易机构；仅 1 句（含转折），判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-congo-terracotta-before-portuguese-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给器形、年代与窑址；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 原文作「赤土陶器」，非「赤陶器」；本卡引文照录原字。'),
    'evd-african-iron-tool-repertoire-001': (
        'partial', 'pending',
        '单句证面。本章以品类列举成句，未给单件器物形制、尺寸与出处；本卡按「品类集合」收，不作单件器物卡。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-african-craft-conservatism-001': (
        'partial', 'pending',
        '单句证面。本章为概括判断，未给反例与地域差异；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-african-woven-mat-furniture-001': (
        'partial', 'pending',
        '单句证面。本章未给尺寸、编法与地域类型；本卡按品类收，不作单件器物卡。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-african-chair-european-diffusion-001': (
        'partial', 'pending',
        '单句证面。本章未给年代、数量与具体器例；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-maya-oldest-and-900-peak-001': (
        'partial', 'pending',
        '单句证面。玛雅文明本体卡已于第 5 章立于 civilizations/maya-civilization，本章此句只作年代与位次的比较陈述，故按观念卡收而不重复立文明卡；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 「帝国」为原文用语；玛雅实际政治形态为诸城邦，本卡不代改、不引申。'),
    'evd-nahuatl-001': (
        'partial', 'pending',
        '单句证面。本章两处拼写并存：L43 作 Nahuatl，L71 作 Nahautl；照录不校，不代为统一。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 L43 作 Nahuatl，L71 作 Nahautl，同一语言两种拼写；照录不校。'),
    'evd-hernan-cortes-001': (
        'partial', 'pending',
        '单句证面。本章未给生卒年与远征路线；「将领」为原文身份用语。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-tenochtitlan-world-center-001': (
        'partial', 'pending',
        '单句证面。本章以「一些考古学家认为」转述，非定论；太阳石形制与尺寸归既有 aztec-sun-stone 卡，本卡不重复。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-francisco-pizarro-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给生卒年、远征年份与路线；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-cuzco-001': (
        'partial', 'pending',
        '单句证面。本章未给城址海拔、布局与建筑遗存；仅 1 句拆两片段。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-indigenous-mold-made-figurines-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给模制工序、胎土与器例；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-aztec-temple-clay-vessels-001': (
        'partial', 'pending',
        '单句证面。本章按用途列举，未给单件形制与尺寸；本卡以品类集合收，不作单件器物卡。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-inca-textile-ceramic-patterning-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给纹样母题清单与织造技法；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-inca-paccha-vessel-001': (
        'partial', 'pending',
        '单句证面。本章拼写作 Paccba／Chicba，与前文 Urpu 卡的 Chicba 同指；照录不校。未给尺寸与藏地。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-paccha-planting-cycle-001': (
        'partial', 'pending',
        '单句证面。本章以「米勒的研究描述了」转述，属他人释读；未给释读所据器物编号。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-icipalli-throne-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给材质、尺寸与藏地；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-moctezuma-ii-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给生卒年与在位年；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-quipucamayoc-001': (
        'partial', 'pending',
        '单句证面。本章未给结绳官的选拔、层级与任职年限。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-maya-folding-book-innovation-001': (
        'partial', 'pending',
        '单句证面。本章未给折叠册页数与书写年代；「第一次」为本章判断。仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-maya-huan-paper-001': (
        'partial', 'pending',
        '单句证面。本章未给纤维原料与抄造工序；比较判断以「一些学者称」转述。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 「Huan」为原文转写，未给对应玛雅语词形；不代为还原。'),
    'evd-codex-destruction-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给销毁地点、数量与幸存者清单。仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-sahagun-ethnographic-project-001': (
        'partial', 'pending',
        '单句证面。本章未给整理方法（如问询土著耆老的程序）；书志信息归既有 sahagun-florentine-codex 卡。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-guaman-poma-critique-001': (
        'partial', 'pending',
        '单句证面。本章未给所批判的具体事件与章节分布；著作书志归既有 guaman-poma-nueva-coronica 卡。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-guaman-poma-typographic-drama-001': (
        'partial', 'pending',
        '单句证面。本章未给字号层级与具体页例；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 「是身也，事也，床也，案也，轿也……」为原文所引《闲情偶寄》原文，非译者叙述；本卡只证版面手法，不释文义。'),
    'evd-catholic-mission-printing-001': (
        'partial', 'pending',
        '单句证面。本章未给教区指令、印量与发放对象；仅 1 句，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-antonio-ricardo-001': (
        'partial', 'pending',
        '单句证面。生卒年原文作「1532—约1605/1606年」，末年为约数并存两说；照录不校。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-antonio-izidoro-da-fonseca-001': (
        'partial', 'pending',
        '单句证面。本章未给其出版物与停业原因；生卒作「1728—约1760年」，末年约数。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-rio-press-first-documented-001': (
        'partial', 'pending',
        '单句证面。本章只此半句判断，社址与设备另见丰塞卡人物卡；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-tarifa-general-medicinas-001': (
        'partial', 'pending',
        '单句证面。本章未给篇幅、语种与藏地；「第一份见载」为原文判断，此前另有印刷物记载而不存。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-habre-french-types-001': (
        'partial', 'pending',
        '单句证面。本章未给字体名、字模来源与比对样本；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-guatemala-press-1660-001': (
        'partial', 'pending',
        '单句证面。原文拼作 Guatamala（通作 Guatemala），照录不改；未给主持人、设备与出版物。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-gazeta-de-la-habana-001': (
        'partial', 'pending',
        '单句证面。本章未给刊期、主办者与存续年。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-papel-periodico-de-la-habana-001': (
        'partial', 'pending',
        '单句证面。本章未给创办人与刊期；与 1764 年的期刊读物分属两类。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-gaceta-mensual-guatemala-001': (
        'partial', 'pending',
        '单句证面。本章只在并列列举中一提，未给刊期与主持人。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-gaceta-de-lima-001': (
        'partial', 'pending',
        '单句证面。本章只在并列列举中一提，未给刊期、主办者与存续年。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-gaceta-de-santa-fe-001': (
        'partial', 'pending',
        '单句证面。本章只在并列列举中一提，未给刊期与主持人；「最晚出」为按所列年份的比较，非原文用语。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-pre-1607-indigenous-craft-001': (
        'partial', 'pending',
        '单句证面。本章未给族群清单与工艺门类；仅 1 句，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-indigenous-visual-decoration-knowledge-001': (
        'partial', 'pending',
        '单句证面。本章未给具体母题与技法；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-southwest-women-potters-001': (
        'partial', 'pending',
        '单句证面。本章未给族群名与具体器例；「西南方」承上文地域划分。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-jernigan-artisan-slave-types-001': (
        'partial', 'pending',
        '单句证面。第一、二型已被旧卡占用，本卡只取三、四型；四型总述归既有卡，不重复。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-puritan-dissent-and-migration-001': (
        'partial', 'pending',
        '单句证面。本章未给教派名、航线与定居点；20000 移民一句已被旧卡占用。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-colonial-crown-noninterference-001': (
        'partial', 'pending',
        '单句证面。本章未给具体法令与总督指令；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-colonial-scythe-elongation-001': (
        'partial', 'pending',
        '单句证面。本章未给刃长、柄长与工时数据；斧的改良条目已被旧卡占用。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-john-dunlap-001': (
        'partial', 'pending',
        '单句证面。本章只在图注中出现，未给生卒年、印厂名与印数；正文未及此人。仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-nastaliq-script-001': (
        'partial', 'pending',
        '单句证面。本章未给书体特征、使用地域与形成年代；词条仅由并称一句引出。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-islamic-aniconism-in-taj-001': (
        'partial', 'pending',
        '单句证面。本章未给所据教法条文与各部装饰的分布；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-mughal-workshop-disincentive-001': (
        'partial', 'pending',
        '单句证面。本章未给工坊数目、匠籍与产出；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-indian-furniture-european-vogue-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给品类、外销渠道与「闻名」的依据；仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-indian-carving-specialty-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给工艺细节与器例；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-hybrid-furniture-critique-001': (
        'partial', 'pending',
        '单句证面。本章为作者评断，未给具体器例与比较样本；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-indian-furniture-marginal-economy-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给各业产值比重；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-calico-import-ban-acts-001': (
        'partial', 'pending',
        '单句证面。本章未给法案名称、税率与议会辩论；「两项」为原文计数。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-goa-roman-type-printing-001': (
        'partial', 'pending',
        '单句证面。本章未给 1556 至 1679 年间的书目；字典一句已被旧卡占用，此处不复述。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-tamil-type-for-mission-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给所印书目；制字一句已归旧卡，不重复。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-tamil-new-testament-001': (
        'partial', 'pending',
        '单句证面。本章未给译者姓名、出版年与印地；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 译文出自「一位德国学者」，本章未具名；不补 Name。'),
    'evd-ming-official-kilns-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给官窑数目、烧造年份与御用制度；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-jingdezhen-001': (
        'partial', 'pending',
        '单句证面。本章未给窑数、匠户与产量；「china」得名一句已归旧卡，不重复。仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-european-supplied-ornament-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给图样来源、加绘工坊与数量；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 「德国、荷兰和英国的艺术家」为原文并列，未给各人工坊与年份。'),
    'evd-blue-and-white-asian-markets-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给各市场数量与器类差异；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-guanmao-chair-roundback-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给尺寸、材质与藏地；直杆式官帽椅已归旧卡。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-za-guild-formation-001': (
        'partial', 'pending',
        '单句证面。原文以 TeX 残留「$^{2}$」代「座」字，本卡标题按上下文读作「座」，引文照录不含该符号；行会性质一句已归旧卡。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 原文以 TeX 残留「$^{2}$」代替「座」字，本卡标题按上下文读作「座」，引文不含该符号。'),
    'evd-ashikaga-takauji-001': (
        'partial', 'pending',
        '单句证面。本章未给生卒年与战功；「皇室地位最终消失」另见室町幕府卡。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 姓名在 L410 行末，动作在 L412 行首，两行分属同一句；本卡只取 L412 片段，不跨行拼接。'),
    'evd-muromachi-bakufu-001': (
        'partial', 'pending',
        '单句证面。本章未给守护大名、应仁之乱与幕府财政；开府年份 1338 见足利尊氏卡。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-craft-diffusion-from-kyoto-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给具体产地与工匠名；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-tokugawa-ieyasu-001': (
        'partial', 'pending',
        '单句证面。本章未给生卒年、关原之战与开幕年份；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-meiji-restoration-1868-001': (
        'partial', 'pending',
        '单句证面。本章未给王政复古的进程与参与者；「重掌大权」为原文用语，不代补「维新」等未出之词。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-heian-steel-swordmaking-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给炼钢工序、刃形参数与年代；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-japanese-matchlock-mass-production-001': (
        'partial', 'pending',
        '单句证面。本章未给产量、工场数与制式；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-japanese-invasion-korea-1592-001': (
        'partial', 'pending',
        '单句证面。本章未给战事进程、兵力与结果；仅作一句背景交代。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。 「1592年」在句中，本卡按句取，未拆为 date 字段以免同句重复取证。'),
    'evd-tea-ceremony-as-spiritual-rite-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给仪式程序与流派；「16世纪影响陶瓷」一句已归旧卡，不重复。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-rikyu-garden-stone-lantern-001': (
        'partial', 'pending',
        '单句证面。本章未给石灯形制、庭园实例与器具清单；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-mon-commercial-adoption-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给各组织的具体纹样；家纹定义与起源已归旧卡。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-mon-protected-crests-001': (
        'partial', 'pending',
        '单句证面。本章未给授权程序与罚则；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-japanese-print-stagnation-001': (
        'partial', 'pending',
        '单句证面。本章只此一句判断，未给技术比较的指标；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-jesuit-primer-readership-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给印量与学生人数；「罗马字表音」一句已归旧卡，不重复。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-ieyasu-ten-thousand-blocks-001': (
        'partial', 'pending',
        '单句证面。本章未给书目与部数；「十万片」为原文单一数字，未注统计口径。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-kornicki-private-printing-001': (
        'partial', 'pending',
        '单句证面。本章为转述，未给所据论著页码；科尼克基《日本图书》已另有出版物卡。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-cheap-books-for-wider-market-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给书目、价格与印数；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-japanese-wood-type-choice-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给成本核算与工价；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-ukiyo-e-artists-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给各人代表作与年代；浮世绘术语已归旧卡。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-european-admiration-japanese-craft-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给资源清单与工艺门类；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-dutch-china-exception-001': (
        'partial', 'pending',
        '单句证面。本章未给出岛商馆、许可年与贸易量；「似乎」为原文的推测语。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-japan-tech-gap-after-seclusion-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给技术门类与追赶措施；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-korean-print-destruction-001': (
        'partial', 'pending',
        '单句证面。本章只此一句，未给毁灭原因与数量；1377 年印本一句已归旧卡，不重复。仅 1 条证据。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-oliver-fage-short-history-africa-001': (
        'partial', 'pending',
        '单句证面。本章只此一条书目行，未给论点；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-chasteen-born-in-blood-001': (
        'partial', 'pending',
        '单句证面。本章只此一条书目行，未给论点；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-keen-wasserman-latin-america-001': (
        'partial', 'pending',
        '单句证面。本章只此一条书目行；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-de-schweinitz-british-india-001': (
        'partial', 'pending',
        '单句证面。本章只此一条书目行；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-beurdeley-chinese-furniture-001': (
        'partial', 'pending',
        '单句证面。本章只此一条书目行；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-clunas-chinese-furniture-001': (
        'partial', 'pending',
        '单句证面。本章只此一条书目行；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
    'evd-christensen-east-asian-printing-001': (
        'partial', 'pending',
        '单句证面。本章未给该文论点与篇幅；仅 1 条证据，判读按 partial。本卡仅 1 条证据行，按最低门槛收，判 partial、留 pending。'),
}

HINTS = {
    'evd-mughal-empire-001': '原文作「莫卧儿王朝（Mughal, 1526—1857年）」，同章 L352 另作「1556—1707年」；两说照录不校，不代为统一。',
    'evd-japan-warring-states-attrition-001': '「近200年」为原文概数，未给起讫年；不代为推算。',
    'evd-moveable-type-abandoned-japan-001': '「17世纪50年代」为原文表述，未给具体年；「复兴」亦未给年。',
    'evd-perry-arrival-1853-001': '1853 抵日与 L476 末「1854年正式结束」分属两年，本卡不合并。',
    'evd-kanagawa-convention-001': '原文作「日本由此对外国重新开放」，与「恢复开放」义同；照录原字。',
    'evd-alan-smith-world-economy-001': '题名与副题跨 L496—L498 断行，本卡分行取证，不拼接成一行。',
    'evd-william-reeser-first-hundred-years-001': '正文作 Reeser，书目作 Reese，同名异拼；照录不校。',
    'evd-kesavan-printing-in-india-001': '书目仅第一卷，其余卷次本章未列。',
    'evd-priolkar-printing-press-india-001': '正文作 Anant Kakbar，书目作 Anant Kakba；照录不校。',
    'evd-rebecca-stone-miller-andes-001': '正文拼作 Rebbeca，书目作 Rebecca；照录不校。',
    'evd-jorge-bermudez-grafica-001': '书目行未写完出版地（L515—L517 为窜入的英文页眉与下行），不据残行补全。',
    'evd-mongol-invasion-sword-reinforcement-001': 'L424 行末截断于「刀剑制」，次行以图版页码「165 作的水平」起，本卡不跨行拼接，只取 L426 两句。',
}

GAPS = [
    ('akbar', 'person', 'L352「第一代皇帝阿克巴（Akbar）是包括书法在内的艺术活动的重要资助人」已被旧卡 mughal-court-workshops 占用，剩余无独立人物陈述，未立卡', 'S1 L352'),
    ('jahangir', 'person', 'L354 与沙贾汗并列提名，该句已作宫廷工坊卡取证，未另立人物卡', 'S1 L354'),
    ('shah-jahan', 'person', '同上句；本章其事迹改以 shah-jahan-luxury-turn 观念卡收，不重复立人物卡', 'S1 L354'),
    ('hamza', 'person', 'L352「先知穆罕默德的叔叔哈姆扎（Hamza）」仅作《艾穆孜纳玛》主人公出现，该句已归旧卡，未立卡', 'S1 L352'),
    ('tenochtitlan', 'place', 'L43/L49 两处提及均附于陷落事件与太阳石卡，无独立地点陈述，未立地点卡', 'S1 L43'),
    ('stephen-day', 'person', 'L214「英国锁匠史蒂芬·戴（Stephen Day，约 1594—1698 年）」已被旧卡 bay-psalm-book 占用，未立人物卡', 'S1 L214'),
    ('benjamin-harris', 'person', 'L249 生卒年与创刊两句均被旧卡 publik-occurrences 占用，未立人物卡', 'S1 L249'),
    ('john-campbell', 'person', 'L251「来自波士顿的书商、邮政局长约翰·坎贝尔」已被旧卡 boston-news-letter 占用，未立人物卡', 'S1 L251'),
    ('john-pablos', 'person', 'L141「改名为胡安·帕布洛（Juan Pablos）的乔瓦尼·佩奥利」已被旧卡 casa-de-juan-cromberger 占用，未立人物卡', 'S1 L141'),
    ('melchoir-ocharte', 'person', 'L143「他的儿子梅尔吉奥（Melchoir, 1571—约 1616 年）继承了他在墨西哥的出版事业」已被旧卡 pedro-ocharte 占用', 'S1 L143'),
    ('alonso-de-molina', 'person', 'L143《西墨双语词典》一句已作出版物卡取证，作者仅并列提名，未立人物卡', 'S1 L143'),
    ('bernardino-de-sahagun', 'person', 'L71 生卒年与著作两句均被旧卡 sahagun-florentine-codex 占用；本章改以 sahagun-ethnographic-project 观念卡收', 'S1 L71'),
    ('sejong', 'person', 'L484 世宗大王召集学者、1446 年颁谚文两句均被旧卡 hangul 占用，未立人物卡', 'S1 L484'),
    ('matthew-perry', 'person', 'L476 率舰抵日一句已作 perry-arrival-1853 事件卡取证，未另立人物卡', 'S1 L476'),
    ('go-yozei', 'person', 'L448 后阳成天皇启用日文字型一句已作 imperial-editions-japan 出版物卡取证，未另立人物卡', 'S1 L448'),
    ('hokusai-hiroshige-sharaku', 'person', 'L470 三人并列句已作 ukiyo-e-artists 观念卡取证，未逐人立卡', 'S1 L470'),
    ('chojiro', 'person', 'L436 制瓦师朝次郎与乐烧茶碗句已被旧卡 raku-ware 占用，未立人物卡', 'S1 L436'),
    ('kato-shirozaemon', 'person', 'L432 加藤景正赴华学陶、归国设濑户窑一句已被旧卡 seto-ceramics 占用，未立人物卡', 'S1 L432'),
    ('sheraton', 'person', 'L370 与齐本德尔并列提名，该句已作 chippendale-sheraton-india 观念卡取证；齐本德尔另有 thomas-chippendale 卡，谢拉顿未立卡', 'S1 L370'),
    ('ocr-page-fragments', 'archive', 'L75—L135（古阿曼·波马书影）、L161—L172（拉丁文造船记）、L216—L241（《海湾圣诗》标题页）、L253—L327（《独立宣言》全文）、L458—L469（《伊势物语》书影）均属图版 OCR，排除取证', 'S1 L75'),
    ('cross-line-break', 'archive', 'L424 行末「刀剑制」与 L426 行首「165 作的水平」之间有图版页码，属跨书影断行；按铁律不拼接，该句只取 L426 部分', 'S1 L424'),
]

SPECIAL_KIND = {
    'evd-fall-of-tenochtitlan-001': '宽义归类：陷落年份≠围城过程',
    'evd-portuguese-congo-contact-001': '宽义归类：接触年份≠贸易制度',
    'evd-carlos-habre-001': '单句证面：仅身份与籍贯',
    'evd-john-dunlap-001': '单句证面：图注所记印工',
    'evd-antonio-ricardo-001': '单句证面：仅身份与生卒',
    'evd-east-india-company-india-001': '单句证面：institution类实体',
    'evd-chinese-maritime-trade-without-conquest-001': '单句证面：concept类实体',
    'evd-congo-terracotta-before-portuguese-001': '单句证面：concept类实体',
    'evd-african-iron-tool-repertoire-001': '单句证面：work类实体',
    'evd-african-craft-conservatism-001': '单句证面：concept类实体',
    'evd-african-woven-mat-furniture-001': '单句证面：work类实体',
    'evd-african-chair-european-diffusion-001': '单句证面：concept类实体',
    'evd-maya-oldest-and-900-peak-001': '单句证面：concept类实体',
    'evd-nahuatl-001': '单句证面：term类实体',
    'evd-hernan-cortes-001': '单句证面：person类实体',
    'evd-tenochtitlan-world-center-001': '单句证面：concept类实体',
    'evd-francisco-pizarro-001': '单句证面：person类实体',
    'evd-cuzco-001': '单句证面：place类实体',
    'evd-indigenous-mold-made-figurines-001': '单句证面：concept类实体',
    'evd-aztec-temple-clay-vessels-001': '单句证面：work类实体',
    'evd-inca-textile-ceramic-patterning-001': '单句证面：concept类实体',
    'evd-inca-paccha-vessel-001': '单句证面：work类实体',
    'evd-paccha-planting-cycle-001': '单句证面：concept类实体',
    'evd-icipalli-throne-001': '单句证面：work类实体',
    'evd-moctezuma-ii-001': '单句证面：person类实体',
    'evd-quipucamayoc-001': '单句证面：term类实体',
    'evd-maya-folding-book-innovation-001': '单句证面：concept类实体',
    'evd-maya-huan-paper-001': '单句证面：term类实体',
    'evd-codex-destruction-001': '单句证面：concept类实体',
    'evd-sahagun-ethnographic-project-001': '单句证面：concept类实体',
    'evd-guaman-poma-critique-001': '单句证面：concept类实体',
    'evd-guaman-poma-typographic-drama-001': '单句证面：concept类实体',
    'evd-catholic-mission-printing-001': '单句证面：concept类实体',
    'evd-antonio-izidoro-da-fonseca-001': '单句证面：person类实体',
    'evd-rio-press-first-documented-001': '单句证面：institution类实体',
    'evd-tarifa-general-medicinas-001': '单句证面：publication类实体',
    'evd-habre-french-types-001': '单句证面：concept类实体',
    'evd-guatemala-press-1660-001': '单句证面：institution类实体',
    'evd-gazeta-de-la-habana-001': '单句证面：publication类实体',
    'evd-papel-periodico-de-la-habana-001': '单句证面：publication类实体',
    'evd-gaceta-mensual-guatemala-001': '单句证面：publication类实体',
    'evd-gaceta-de-lima-001': '单句证面：publication类实体',
    'evd-gaceta-de-santa-fe-001': '单句证面：publication类实体',
    'evd-pre-1607-indigenous-craft-001': '单句证面：concept类实体',
    'evd-indigenous-visual-decoration-knowledge-001': '单句证面：concept类实体',
    'evd-southwest-women-potters-001': '单句证面：concept类实体',
    'evd-jernigan-artisan-slave-types-001': '单句证面：concept类实体',
    'evd-puritan-dissent-and-migration-001': '单句证面：concept类实体',
    'evd-colonial-crown-noninterference-001': '单句证面：concept类实体',
    'evd-colonial-scythe-elongation-001': '单句证面：concept类实体',
    'evd-nastaliq-script-001': '单句证面：term类实体',
    'evd-islamic-aniconism-in-taj-001': '单句证面：concept类实体',
    'evd-mughal-workshop-disincentive-001': '单句证面：concept类实体',
    'evd-indian-furniture-european-vogue-001': '单句证面：concept类实体',
    'evd-indian-carving-specialty-001': '单句证面：concept类实体',
    'evd-hybrid-furniture-critique-001': '单句证面：concept类实体',
    'evd-indian-furniture-marginal-economy-001': '单句证面：concept类实体',
    'evd-calico-import-ban-acts-001': '单句证面：event类实体',
    'evd-goa-roman-type-printing-001': '单句证面：concept类实体',
    'evd-tamil-type-for-mission-001': '单句证面：concept类实体',
    'evd-tamil-new-testament-001': '单句证面：publication类实体',
    'evd-ming-official-kilns-001': '单句证面：concept类实体',
    'evd-jingdezhen-001': '单句证面：place类实体',
    'evd-european-supplied-ornament-001': '单句证面：concept类实体',
    'evd-blue-and-white-asian-markets-001': '单句证面：concept类实体',
    'evd-guanmao-chair-roundback-001': '单句证面：work类实体',
    'evd-za-guild-formation-001': '单句证面：concept类实体',
    'evd-ashikaga-takauji-001': '单句证面：person类实体',
    'evd-muromachi-bakufu-001': '单句证面：polity类实体',
    'evd-craft-diffusion-from-kyoto-001': '单句证面：concept类实体',
    'evd-tokugawa-ieyasu-001': '单句证面：person类实体',
    'evd-meiji-restoration-1868-001': '单句证面：event类实体',
    'evd-heian-steel-swordmaking-001': '单句证面：concept类实体',
    'evd-japanese-matchlock-mass-production-001': '单句证面：concept类实体',
    'evd-japanese-invasion-korea-1592-001': '单句证面：event类实体',
    'evd-tea-ceremony-as-spiritual-rite-001': '单句证面：concept类实体',
    'evd-rikyu-garden-stone-lantern-001': '单句证面：concept类实体',
    'evd-mon-commercial-adoption-001': '单句证面：concept类实体',
    'evd-mon-protected-crests-001': '单句证面：concept类实体',
    'evd-japanese-print-stagnation-001': '单句证面：concept类实体',
    'evd-jesuit-primer-readership-001': '单句证面：concept类实体',
    'evd-ieyasu-ten-thousand-blocks-001': '单句证面：concept类实体',
    'evd-kornicki-private-printing-001': '单句证面：concept类实体',
    'evd-cheap-books-for-wider-market-001': '单句证面：concept类实体',
    'evd-japanese-wood-type-choice-001': '单句证面：concept类实体',
    'evd-ukiyo-e-artists-001': '单句证面：concept类实体',
    'evd-european-admiration-japanese-craft-001': '单句证面：concept类实体',
    'evd-dutch-china-exception-001': '单句证面：concept类实体',
    'evd-japan-tech-gap-after-seclusion-001': '单句证面：concept类实体',
    'evd-korean-print-destruction-001': '单句证面：concept类实体',
    'evd-oliver-fage-short-history-africa-001': '单句证面：publication类实体',
    'evd-chasteen-born-in-blood-001': '单句证面：publication类实体',
    'evd-keen-wasserman-latin-america-001': '单句证面：publication类实体',
    'evd-de-schweinitz-british-india-001': '单句证面：publication类实体',
    'evd-beurdeley-chinese-furniture-001': '单句证面：publication类实体',
    'evd-clunas-chinese-furniture-001': '单句证面：publication类实体',
    'evd-christensen-east-asian-printing-001': '单句证面：publication类实体',
}

REPORT = {
    'gap_intro': '下列对象在本章有可指称的原文，但或因旧卡已占用同一句、或因只有并列提名、或因属图版 OCR 残句，本轮未建卡，只登记不改。',
}
