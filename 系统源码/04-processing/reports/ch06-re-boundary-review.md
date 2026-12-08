# 第 6 章重读·类型边界审查与发现（1.3.16 第四步产出）

**依据**：`ch06/original.md` 全文 + 本轮 205 卡 / 393 证据行 + `_review.yml` 判读结果。

## 一、类型边界：本轮遇到的 7 处灰色地带

1. **person vs concept（达·芬奇）**。旧卡 `leonardo-workshop-role` 是 person 卡却以「角色」为标题，把工坊与工程业务一并写入人物。本轮不另立人物卡，改立 `leonardo-milan-workshop`（concept）记工坊组织、`painter-and-engineer`（term）记宫廷头衔，把「人」与「角色制度」分开。**边界规则**：人物卡只记其身份、年序、师承与作品；制度性角色另立 term/concept。
2. **institution vs work（军械厂）**。威尼斯军械厂既可指厂区（机构）又可指生产线（工序）。本轮 institution 卡记 1104/1320 年建厂、专造单层甲板桨帆船；旧 procedure 卡记三步工序。**边界规则**：有厂址与雇工编制者为 institution，有工序顺序者为 procedure。
3. **publication vs work（《寻爱绮梦》/《死亡之舞》）**。旧卡把《寻爱绮梦》按 publication 收，本轮《死亡之舞》按 work 收（系列版画）。**边界规则**：装订成书、有书名页与印次者为 publication；单幅或系列版画以图像为单元者为 work。
4. **term vs concept（图格拉）**。图格拉既有「可命名的符号」（term）又有「形制演化」（concept）。本轮新增 `tughra-evolution` 专记演化，不重复 term 卡的定义。**边界规则**：定义归 term，分期与形变归 concept。
5. **place vs building（伊兹尼克）**。镇（place）与其瓷砖（procedure，旧卡）分开；清真寺（building）另立。**边界规则**：行政/地理单元为 place，单体构筑为 building，批量产品工艺为 procedure。
6. **event 极稀**。全章只有 1453 年攻陷君士坦丁堡可立 event；其余「1492 驱逐令」「1517 九十五条论纲」已被旧卡按 event / 政策句收，本轮不重复。**边界规则**：有日期、参与方与结果的单次事件才立 event；长期过程归 concept。
7. **family 空置**。梅蒂奇家族按 institution 收（商业与赞助身份），未用 family 字段（lineage / marriage_alliances 本章无材料）。**边界规则**：家族类字段需要世系或联姻证据，缺则退为 institution，不硬填。

## 二、原文疑误与 OCR 边界（照录不改，逐条登记）

| 位置 | 原文 | 问题 | 处理 |
|---|---|---|---|
| L617 | 穆罕默德二世（1453—1481年） | 1453 是攻陷之年，非生年 | 照录；HINTS 标注 |
| L159 | 1632 年穆罕默德去世 | 应为 632（属 ch05，非本章） | — |
| L583 | 康望（Juan Cromberger） | 译名与通译不合 | 照录；HINTS 标注 |
| L564 | Le Mort d'Arthur | 通作 Le Morte d'Arthur | 照录；HINTS 标注 |
| L645 | 刀柄由骨骼或象牙制造 | 「骨骼」当为骨料 | 照录；HINTS 标注 |
| L511 | `$10 \times 10$` 网格 | TeX 残留 | 读作 10×10；HINTS 标注 |
| L45 | 「期的艺术家们如何成功完成了诸多作品。」 | 图版页残句 | 排除取证；GAPS 登记 |
| L212—294、L318—358、L364—411、L429—509、L519—552、L567—571、L698—704 | 书影拉丁/法文 OCR | 非正文 | 一律排除取证 |

## 三、结构性发现（工作流第四步）

1. **旧卡占句导致「实体蒸发」**。旧 52 卡把亨利王子、穆迪哈尔人、亨利八世、无双宫、奥斯曼一世、奥斯曼行会、格朗让、加宗、克罗纳、艾哈迈德三世等 10 个实体各用一句「顺手带走」，本轮无法重复取证，只能登记 GAPS。**建议**：旧卡应按「一卡一实体」重构，把兼记的实体析出；本轮不擅自改动他章旧卡。
2. **「章内一卡」与「库内一卡」冲突**。卡斯隆、雅谷特、斯托克斯塔德三人已在 ch08 / ch04 / ch01 立卡。本轮按库内唯一原则不重复立卡，把本章证据改挂观念卡（`english-black-letter-conservatism`、`ottoman-calligraphy-lineage`）或登记 GAPS。**建议**：建立「跨章证据并入」流程，把新章证据追加到既有卡而非新建。
3. **单证据卡比例高（53/205）**。原因是本章大量实体只在一句并列中出现（印刷匠名单、字体名单、书目名单）。本轮一律按最低门槛收并判 partial，不为了凑 confirmed 去补第三字段。**建议**：对名单型段落设「集体卡」类型（如「普拉丁印坊雇用的刻模师群体」），减少薄卡。
4. **书目节的类型挤压**。文献综述 7 卡全为 publication，字段以 contents + bibliographic_boundary 两格为主；这与正文卡「书名 + 作者 + 年 + 出版者」的四格口径不同。**建议**：为 bibliographic_only 卡设独立字段剖面，避免 validate W006 反复报警（现有 5 张书目卡零证据）。

## 四、本轮未处理、待裁定

- 旧卡 `ottoman-empire` 是否把行会两句拆出为 `ottoman-guilds` 机构卡。
- 旧卡 `verrocchio-candlestick` 的 creator 字段是否应改为「韦罗基奥工坊」（现为工坊地位句，判读已 partial）。
- 旧卡 `jenson-roman-type` 的 term_original 字段是否为断行残句（判读已 partial）。
- 单证据 53 卡是否合并为集体卡。
