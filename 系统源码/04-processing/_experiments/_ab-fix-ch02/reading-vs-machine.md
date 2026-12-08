# 机器提案 vs 人工阅读 · _ab-fix-ch02

- 材料：`02-sources/margolin-world-design-history/ch02/original.md`
- 机器：候选 97（采纳 63 / 挂起 34）
- 人工阅读清单：87 条（strong 81 / weak 6）

> 本脚本不判语义，只对账。它回答三个问题：机器多说了什么、少说了什么、说岔了什么。

## 一、四个数

| 指标 | 值 | 含义 |
|---|---|---|
| 采纳精确率 | **25/63 = 40%** | 采纳的条目里，人读完也认为该建的占比 |
| 采纳召回率 | **25/87 = 29%** | 人工清单里，被机器采纳到的占比 |
| 提案召回率 | **35/87 = 40%** | 放宽到「机器至少在池子里提过」 |
| 判型分歧 | **1 条** | 两边都提到，但 type/sub_type 不一致 |

采纳里非对象 **38 条**（构成见第三节）；人工清单里机器从未提案 **52 条**；两边近似但归一后不等（同指待判）**19 对**。

## 二、机器从未提案的（漏抽）

| 对象 | 人判类型 | 行 | 强弱 | 原文为何必须收 |
|---|---|---|---|---|
| 文明 | concept.- | L11 | strong | 本章唯一给"文明"下定义的地方（有内部组织结构的城市社会：阶级、法律、贸易、分工）。concept 的五个受控子类无一适 |
| 奥贝德文明 | civilization.river_valley | L13 | strong | 约前 5300—前 4000，早于苏美尔；L15 述其定居农业、行业与贸易网络。 |
| 彩陶 | term.- | L15 | strong | 奥贝德工匠创造，需制陶与上釉两道工序。受控表无"器物类别"，与 1.3.1 里 term.object_class 属同 |
| 陶轮 | work.machine | L23 | strong | 奥贝德人可能最早使用；一些学者视其为第一个机械装置。 |
| 犁 | work.machine | L25 | strong | 可能是第一个由动物而非人驱动的复合工具；前 3000 年苏美尔人加青铜刀片。 |
| 城邦 | polity.city_state | L27 | strong | 苏美尔文明由约 12 个城邦组成，各有神庙、祭司与国王——原文当作制度在讲。 |
| 快轮 | work.machine | L31 | strong | 应用变速轮原理的制陶快轮，是奥贝德与乌鲁克物质文化的主要区别。 |
| 印章 | work.seal | L48 | strong | 用于证明文件真实性、确立所有权；与印度河流域所见的相似。 |
| 吕底亚钱币 | work.coin | L56 | strong | 前 7 世纪安纳托利亚西部吕底亚人所制标准重量硬币，承苏美尔印章外形。 |
| 轮动车辆 | work.- | L60 | strong | 前 3500 出现；受控 work 子类无"车/运输器"一档，须留空（本章共 4 类船 + 2 类车，已达候选池转正门槛 |
| 二轮战车 | work.- | L60 | strong | 由轮车发展为军用；车首弯曲以御投石。 |
| 冶铁 | procedure.metalworking | L70 | strong | 赫梯人可能首个用铁作武器；亚述人最善军用。 |
| 铁匠 | person.craftsman | L70 | strong | 铁器时代出现的新型工匠，须先加热软化再成形。 |
| 双排桨快艇 | work.- | L78 | strong | 腓尼基第一艘战船为无甲板长艇，每边 15—25 桨手；希腊人称 biremes。 |
| 三排桨座战船 | work.- | L80 | strong | 前 6 世纪前取代双排桨快艇；结合帆与桨的整体系统构思，单层甲板错层设计。 |
| 阿希拉姆石棺 | work.sculpture | L93 | strong | 比布鲁斯国王阿希雷姆石棺，石灰岩，刻最早的腓尼基字母，前 10 世纪。 |
| 埃及文明 | civilization.river_valley | L99 | strong | 约前 3100 发源于北非尼罗河流域；无苏美尔式城邦体制，凝聚为单一王朝。 |
| 埃及王朝 | polity.dynasty_state | L99 | strong | 早期王朝（前 3100—前 2700），继以古王朝、中王朝、新王朝。 |
| 埃及象形文字 | term.writing_system | L105 | strong | 希腊人称 hieroglyphs；最早约前 3100 第一王朝早期，最晚刻于前 394。 |
| 纸莎草纸 | procedure.writing_material | L107 | strong | 纸莎草编成薄条带、浸湿晒干，靠植物胶质黏合；得名于同名植物。 |
| 祭祀体 | term.script | L107 | strong | 流线型象形文字，最早用于埃及卷轴的记录字体。 |
| 世俗体 | term.script | L107 | strong | 希腊人称 demotic，更易驾驭的书写形式。 |
| 玻璃制造 | procedure.glassmaking | L113 | strong | 前 1500 新王朝时埃及工匠发现生产玻璃壶的特殊方法，限皇家工坊。 |
| 赫特弗瑞丝家具 | work.furniture | L117 | strong | 吉萨大金字塔附近出土王后家具：镀金扶手椅、轿椅、头靠、嵌踏足板的床、储物箱。 |
| 图坦卡蒙王座 | work.furniture | L119 | strong | 木质王座，饰叙事性绘画；扶手镂空雕刻眼镜蛇神，含"上下埃及之王"铭文。 |
| 基克拉迪文化 | culture.archaeological | L136 | strong | 前 3000—前 1600。 |
| 迈锡尼文明 | civilization.- | L136 | strong | 希腊大陆，前 1400—前 1100，短命。 |
| 哈拉帕文化 | culture.archaeological | L148 | strong | 早期文化，沿印度河下游发展出哈拉帕、摩亨佐达罗、昌胡达罗。 |
| 摩亨佐达罗 | place.city | L148 | strong | 街道路网布局，巅峰期为南亚最发达城市。 |
| 印度河流域印模 | work.seal | L150 | strong | 块滑石或皂石雕成；图案以动物为主；功能未定（护身符 vs 辨商品）。 |
| 木轮车 | work.model | L156 | strong | 小型赤褐色雕像证明木轮与牛拉木轮车；有座椅车箱与运输两种。 |
| 磁山文化 | culture.archaeological | L168 | weak | 与裴李岗并列最古老，约前 7000；原文仅提名。 |
| 大汶口文化 | culture.archaeological | L172 | strong | 前 4100—前 2600；三足大口陶器"Lou"，白黏土制，疑用于仪式。 |
| 夏朝 | polity.dynasty_state | L174 | weak | 传统年代学称前 2070—前 1600，与龙山重叠；莎拉·艾兰质疑其存在。 |
| 二里头文化 | culture.archaeological | L176 | strong | 前 2000—前 1500 早期青铜时代；围墙中央宫殿，道路有车辙，早期漆器。 |
| 范铸法 | procedure.metalworking | L178 | strong | 制模→按软黏土成陶范→剥表皮→倒青铜；预铸部件插入范腔与主体结合。 |
| 二里岗文化 | culture.archaeological | L180 | strong | 前 1600—前 1400；青铜器更统一、使用更广；工坊在城墙外。 |
| 鼎 | work.vessel | L184 | strong | 商朝流行礼器；立鼎圆腹三足、方鼎方腹四足，饰兽面。 |
| 簋 | work.vessel | L192 | strong | 碗加圆盘组成盛食器，各带三足，两簋相叠成球体。 |
| 甲骨文 | term.writing_system | L202 | strong | 刻于兽骨龟甲的占卜文辞，约前 1200；以青铜针刻卜辞。 |
| 金文 | term.writing_system | L202 | strong | 雕镌于鼎等青铜器上的文字，亦见于钱币与印章。 |
| 大篆 | term.script | L204 | strong | 周代主要书写文字，由曲线与直线组成，后为多种书法字体基础。 |
| 小篆 | term.script | L212 | strong | 前 2 世纪秦始皇统一文字后的字体，比先前更抽象。 |
| 楷书 | term.script | L212 | strong | 真书/楷书，译"规范"体，使用近 2000 年。 |
| 绳文文化 | culture.archaeological | L216 | strong | 约前 14000—前 300 定居日本；绳压纹陶器。 |
| 萨巴特克文字 | term.writing_system | L218 | weak | 前 500，晚于奥尔梅克。 |
| 长历法 | term.measure | L218 | weak | 奥尔梅克可能是创造者；拉美早期文化采用的历法系统之一。 |
| 泥条盘筑法 | procedure.ceramic | L170 | strong | 仰韶工匠用模制法与泥条盘筑法制作黏土陶器；L23 亦见泥条盘筑制壶。 |
| 模制法 | procedure.ceramic | L170 | strong | 与泥条盘筑法并用；大汶口/仰韶的制陶工序。 |
| 早期王朝 | polity.dynasty_state | L99 | strong | 前 3100—前 2700；埃及由农村公社凝聚成的单一王朝的第一段。 |
| 秦始皇统一文字 | event.reform | L212 | strong | 前 2 世纪；统一后字体为小篆。event 类有判据、无抽取入口，是本章可补的第一批样本。 |
| 波斯征服巴比伦 | event.conquest | L72 | strong | 前 539 居鲁士大帝发动战争，波斯人征服巴比伦。 |

## 三、采纳的 74 条到底由什么组成

四种毛病修法不同，所以必须分开数：碎片修抽取边界，泛称修判型要件，错判修判据，表面污染则是切分问题。

| 类 | 条数 | 修哪一层 | 例 |
|---|---|---|---|
| 命中（与清单逐条对应） | 25 | — | 楔形文字、龙山文化 |
| 表面污染（同一对象，被切坏） | 0 | 抽取边界 | 图 2.01: 奥贝德碗、流线型象形文字 |
| 纯句子碎片 | 0 | 抽取边界 | 每个城邦、证明印度河流域 |
| 泛称／普通名词 | 0 | 判型要件 | 陶壶、硬币、座椅 |
| 判错（对象/类型/同指） | 0 | 判据 | 镂空雕刻→person.ruler |
| 未标（含人漏读） | 38 | 交人 | — |

### 3.1 表面污染

| 机器采纳 | 说明 |
|---|---|

### 3.2 纯句子碎片

- 无。

### 3.3 泛称／普通名词

| 机器采纳 | 说明 |
|---|---|

### 3.4 判错

| 机器采纳 | 机器判型 | 实际是什么 |
|---|---|---|

### 3.5 未标（须人补标签或补进阅读清单）

| 机器采纳 | 机器判型 | 行 |
|---|---|---|
| 泥条盘筑陶泥制壶 | work.vessel | L23 |
| 供奉城邦 | polity.city_state | L27 |
| 苏美尔印章 | work.seal | L56 |
| 硬币 | work.coin | L56 |
| 钱币 | work.coin | L56 |
| 软材料铜制作盾 | work.armor | L70 |
| 腓尼基三排桨座战船 | work.- | L80 |
| 雅典三排桨座战船 | work.- | L84 |
| 陶壶 | work.vessel | L90 |
| 第一王朝 | polity.dynasty_state | L105 |
| 流线型象形文字 | term.writing_system | L107 |
| 玻璃花瓶 | work.vessel | L113 |
| 玻璃壶 | work.vessel | L113 |
| 层社会才能委托工坊 | institution.workshop | L113 |
| 镂空雕刻 | person.ruler | L119 |
| 便椅 | work.furniture | L121 |
| 折叠椅 | work.furniture | L130 |
| 古希腊角状杯 | work.vessel | L138 |
| 水晶等硬石来制作印章 | work.seal | L138 |
| 匕首 | work.weapon | L140 |
| 宝剑工坊制造刀剑 | work.weapon | L140 |
| 线形文字 | term.writing_system | L142 |
| 音节文字 | term.writing_system | L142 |
| 皂石雕刻 | work.seal | L150 |
| 座椅 | work.furniture | L156 |
| 定居农耕文化 | culture.archaeological | L168 |
| 朴素红陶壶 | work.vessel | L168 |
| 浅碗 | work.vessel | L170 |
| 些碗 | work.vessel | L170 |
| 漆碗 | work.vessel | L176 |
| 工艺作坊 | institution.workshop | L180 |
| 陶器工坊 | institution.workshop | L180 |
| 径直向铁器铸造 | procedure.metalworking | L196 |
| 书法字体 | term.script | L204 |
| 中文印章 | work.seal | L204 |
| 公元前2世纪秦始皇统一文字 | term.writing_system | L212 |
| 苏美尔文字 | term.writing_system | L212 |
| 西欧大部分陶罐 | work.vessel | L228 |

## 四、判型分歧（两边都提到，类型不同）

| 对象 | 人判 | 机器判 | 行 |
|---|---|---|---|
| 印度河流域文明 | civilization.river_valley | place.region | L146 |

## 五、机器提到过、但被挂起的（要件缺失 ≠ 不是知识元）

| 对象 | 人判类型 | 机器挂起理由 |
|---|---|---|
| 美索不达米亚 | place.region | 命中信号但关键要件缺失：culture_named_site |
| 苏美尔 | civilization.river_valley | 名字形态更像别的类型，但本类型要件缺失：— |
| 乌鲁克文化 | culture.archaeological | 命中信号但关键要件缺失：culture_named_site、culture_assemblage |
| 腓尼基 | culture.- | 命中信号但关键要件缺失：culture_named_site |
| 米诺斯文明 | civilization.- | 命中信号但关键要件缺失：culture_named_site |
| 半坡文化 | culture.archaeological | 命中信号但关键要件缺失：culture_named_site |
| 商朝 | polity.dynasty_state | 命中信号但关键要件缺失：culture_named_site |
| 周朝 | polity.dynasty_state | 命中信号但关键要件缺失：polity_structure |
| 考工记 | publication.monograph | 命中信号但关键要件缺失：biblio_identity |
| 奥尔梅克文化 | culture.archaeological | 命中信号但关键要件缺失：culture_named_site |

## 六、近似但不同（脚本不判同指，交人）

| 人工清单 | 机器采纳 | 关系 |
|---|---|---|
| 苏美尔 | 苏美尔印章 | 包含 |
| 苏美尔 | 苏美尔圆柱印章 | 包含 |
| 苏美尔 | 苏美尔文字 | 包含 |
| 奥贝德文明 | 图 2.01: 奥贝德碗 | 包含 |
| 城邦 | 供奉城邦 | 包含 |
| 象形文字 | 流线型象形文字 | 包含 |
| 印章 | 苏美尔印章 | 包含 |
| 印章 | 苏美尔圆柱印章 | 包含 |
| 印章 | 水晶等硬石来制作印章 | 包含 |
| 印章 | 中文印章 | 包含 |
| 吕底亚钱币 | 钱币 | 被包含 |
| 腓尼基 | 腓尼基三排桨座战船 | 包含 |
| 腓尼基 | 腓尼基字母 | 包含 |
| 三排桨座战船 | 腓尼基三排桨座战船 | 包含 |
| 三排桨座战船 | 雅典三排桨座战船 | 包含 |
| 埃及象形文字 | 象形文字 | 被包含 |
| 克里特线形文字 | 线形文字 | 被包含 |
| 印度河流域印模 | 印度河流域 | 被包含 |
| 秦始皇统一文字 | 公元前2世纪秦始皇统一文字 | 包含 |
