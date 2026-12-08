# 第 10 章类型与字段适配（1.3.18）

- 对象：175 张知识元（新建 173 + 合并 2）
- 规则源：`01-rules/type-rules.yml`（generic_fields + types[].fields）
- 结果：**字段越界 0**；子类型越界 0（台账 C1300 的 `person.designer` 已改 `craftsman`）；`validate.py` 错误 0

## 一、类型分布

| 类型 | 卡数 | 主要承担的内容 |
|---|---|---|
| person | 60 | 设计师、建筑师、印刷商、商人、改革者；本章人物密度全书最高 |
| publication | 28 | 拉斯金与莫里斯的著作、期刊、私人印刷所书目 |
| institution | 27 | 商行、行会、学校、印刷所、协会 |
| concept | 25 | 道德论、机器观、美学主张、分期判断 |
| work | 18 | 壁纸、家具、挂毯、书籍插图本、首饰系列 |
| building | 5 | 红屋、绿色餐厅、白屋、孔雀屋、佩里克罗夫特屋 |
| event | 5 | 1862 展、达姆施塔特委托、迁奇平·坎普登、1888 立、1891 布鲁塞尔 |
| term | 4 | 「玩具书」、三种字体 |
| procedure | 2 | 彩绘玻璃分工、铅釉恢复 |
| place | 1 | 莫顿修道院工场 |

## 二、字段使用（前 20）

`contribution_scope` 52 · `birth_death` 49 · `title_original` 46 · `occupation` 29 · `official_name` 27 · `thesis` 25 · `contents` 25 · `institution_type` 20 · `active_period` 18 · `context` 17 · `visual_features` 16 · `associated_institutions` 15 · `representative_works` 14 · `constitutive_terms` 13 · `publishing_roles` 13 · `creator` 12 · `critique` 9 · `collections` 8 · `publication_year` 7 · `bibliographic_boundary` 7

全部落在受控组内；未出现 v1.3.12 之前常见的 `visual_features` 误用于建筑、`critique` 误用于人物贡献等问题（见下节）。

## 三、本章的四处适配难点

### 1. 印刷所：institution 还是 work？

`kelmscott-press`、`ashendene-press`、`vale-press`、`eragny-press`、`chiswick-press` 一律记 **institution.publisher**，因为它们是有持续运营、有雇工、有产出的组织；其出版物另立 work/publication 卡（`chaucer-works-kelmscott`、`story-of-glittering-plain`）。不用 work 类型，避免把「厂」与「书」混为一谈。

### 2. 「艺术运动」：periodization 还是 style_concept？

`aesthetic-movement` 记 **concept.style_concept**（L138「这一风格在19世纪60至70年代很流行」），而「紫色的十年」记 **concept.periodization**（L166「这个时期有时被称作」）。两者一个指风格、一个指时段，故不合并。

### 3. 争议性学术判断：谁的主张？

`pevsner-mackmurdo-art-nouveau-claim` 记 **concept.theory**，thesis 字段写「很多学者赞成…论断」，critique 字段写本章的反驳（L122「仅仅只是建立在形式类比之上」）。字段里明确区分「佩夫斯纳说」与「本章判」，不把两者写成一句。

### 4. 家具分级：本章自设的类别

`morris-furniture-two-classes` 用 **concept.theory**，「必不可少的普通家具」/「上层家具」是 L88 的原文用语，写入 `constitutive_terms`；不升级为 term 类型，因为本章未把它当作可流通的术语使用，只作一次分类描述。

## 四、易误用处的处理

| 易误用 | 本章是否犯 | 处理 |
|---|---|---|
| 用 `visual_features` 写建筑的空间关系 | 未犯 | 红屋、孔雀屋的形制写 `structure`/`plan`/`material` |
| 用 `critique` 写人物贡献 | 未犯 | 人物贡献统一 `contribution_scope`；`critique` 只给本章的评价性判断 |
| 用 `publisher` 字段写期刊主编 | 未犯 | 主编入 `editor`（`cornhill-magazine`、`the-studio-magazine`、`hobby-horse`） |
| 用 `author` 写「所绘插图」 | 未犯 | `morte-darthur-beardsley-edition` 记 work.`creator`，不记 publication.`author` |
| 非受控字段（如 `scripture`、`style`） | 未犯 | 全表字段名可由 type-rules 反查通过 |

## 五、一处妥协

`eragny-press` 只有 2 个字段（`official_name`、`active_period`），因 L313 一句同时给出两家印刷厂，同卡内无法再切出不重叠的第三片段。该卡判 partial/pending，登记在判读 note 中，不硬凑字段。
