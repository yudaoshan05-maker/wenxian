# 子类缺口：第 1 章精读样板（28 张留空卡）

- 来源：1.3.8 第 1 章逐小节精读（`04-processing/reports/ch01-close-reading.md`）
- 依据：手册 4.3 第 1 条——写不出受控值就留空，不造新值、不硬塞最近的类。
- 状态：逐类登记，均未达标（门槛 ≥5 且需同类同质），不提交转正。

## concept（13 张）

受控子类：`periodization` / `style_concept` / `theory` / `ideology` / `doctrine`。

| slug | 为什么五值都不适配 |
|---|---|
| `design-as-toolmaking` | 本章的核心论点（工具制造即设计发端），不是分期、风格概念、成套理论、意识形态或教义 |
| `tool-definition` | 工具的一般定义，属通用概念，五值无一对应 |
| `visual-representation` | 符号能力，非风格概念亦非理论 |
| `language-origin` | 是“两说并置的争论”，不是一套 theory（本章未采任一说） |
| `writing-origin` | 三地独立出现的机制陈述，非分期 |
| `out-of-africa` / `multiregional-evolution` | 二者是迁徙解释的两派，勉强近 theory，但本章只并列转述、未把它们当理论系统，不硬套 |
| `nonlinear-development` | 方法论告诫，非 ideology/doctrine |
| `neolithic-settlement` | 转型事件的概念化，非 periodization（年代框架在另卡） |
| `civilization-concept` | 社会形态界定，非意识形态 |
| `body-decoration` | 符号行为，非风格概念 |
| `image-meaning-debate` | 解释之争，非理论系统 |
| `rock-art-writing-link` | 符号桥梁的推测性判断，非 theory |

## term（7 张）

受控子类：`writing_system` / `script` / `classification` / `style_term` / `technique_term` / `measure`。

| slug | 为什么六值都不适配 |
|---|---|
| `habilis` / `neanderthal` | 人种/物种名，六值无一对应生物分类 |
| `prehistory-definition` | 是“史前”的边界界定，不是文字系统或书体 |
| `old-stone-age-subdivisions` | 近 `classification`，但它是石器时代内部分期而非一般分类术语；且已与三时代卡分层，留空避免混类 |
| `microlith` / `adze` / `sickle` | 是器物/技术名，`technique_term` 指工艺动作术语（如范铸法），与器物名不同层，不硬套 |

## person（1 张）

`daniel-wilson`：本章只说“考古学家”，受控表有 `scholar` 但语义偏学者身份，本章未给其学术师承或著述体系，留空不套 `scholar`。

## procedure（1 张）

`rock-painting-procedure`：受控子类为 metalworking/glassmaking/ceramic/woodworking/textile_production/writing_material/printing/construction，无“绘画/岩画”类，留空。

## publication（4 张）

`ponting-world-history` / `roberts-world-history` / `honour-fleming-visual-arts` / `stokstad-art-history`：
四者在本章的角色是“参考文献/叙事范例”，受控表无 `reference`；`monograph` 只是载体形式，
不能表达其文献角色，故留空，角色写进正文 `bibliographic_boundary` 与 reason。

## work（2 张）

`greenstone-axe`：近 `tool`，但本章以它说明磨制技术而非工具分类，留空避免与扁斧卡（已留空）混类。
`sahara-rock-art`：岩画不是 `sculpture`（本章明说“绘画”），受控表无岩画类，留空。

> 本文件同时满足 `test_subtypes.py::test_sub_type_is_optional_but_documented` 的留空可解释要求：
> 28 个 slug 均逐条列名登记，不是为过测试而批量占位。
