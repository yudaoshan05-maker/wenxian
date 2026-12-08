# 类型扩到 15 类（1.3.0）的实录

日期：2026-12-07　对应手册 4.1

## 一、加了什么

| 新增 | 判定测试 | 子类 | 字段组 |
|---|---|---|---|
| `family` 家族 | 成员资格由血缘／婚姻／收养 | dynasty / clan / house | 5 |
| `civilization` 文明 | **已进入国家阶段的最大社会文化单位** | river_valley / classical / medieval | 7 |
| `building` 建筑 | 被建造、**不可移动、可进入** | 10 个 | 8 |
| `archive` 档案 | **未刊**、文献形态 | 6 个 | 6 |
| `concept` 观念 | 需**一个以上术语**才能说清的思想整体 | 5 个 | 6 |

## 二、同时拆掉三处错位

| 曾是子类 | 实为 | 处理 |
|---|---|---|
| `culture.urban_civilization` | `civilization` | 子类废除，独立成类 |
| `work.architecture` | `building` | 子类废除，独立成类 |
| `term.concept` | `concept` | 子类废除，独立成类 |

三处都是同一个错误：**把另一个类塞进子类，绕过了"新增类型"的正面审查**。
子类回答"这类里的哪一种"，类型回答"这是哪一类知识"。需要另一套判定测试才能确定的，是类型。

## 三、扩类是否触发重判

逐卡核过 42 张，**没有一张使用上述三个已废子类值**，所以扩类时不需要重判存量卡。

但有 2 张卡因为新边界而改判，这是扩类的**实质结果**，不是副作用：

| 卡 | 原类型 | 新类型 | 依据 |
|---|---|---|---|
| 印度河流域文明 | `culture` | `civilization` | 已进入国家阶段（规划城市、作坊分工、统一度量），是"最大社会文化单位"，不是弥散文化形态 |
| 苏美尔 | `polity` | `civilization` | 原文称"由大约 12 个城邦组成"，**没有统一王权**。它是城邦集合＝文明，不是单一政治主体 |

第二张尤其重要：旧判据把"有城邦、有王"就判 polity，但 polity 的定义是"**可立法／征税／司法／外交**"的单一统治实体。
十二个城邦并立，各自有神庙与王，恰好**没有**单一统治实体——它是文明。

## 四、顺带修正的旧数据错误

`predicates.yml` 收表时按 domain/range 强制表校验存量 52 条关系，抓出 3 处：

| 位置 | 原谓词 | 应为 | 原因 |
|---|---|---|---|
| 苏美尔 → 美索不达米亚 | `located_at` | `located_in` | polity 是"位于"，不是"在……处所" |
| 美索不达米亚 → 苏美尔 | `location_of` | `contains_place` | 后者是 `located_in` 的反向，前者是 `located_at` 的反向，之前混用了 |
| 南丁格尔卡 | `contributor_to` | `contributed_to` | 同一条边的第三种写法，收表时退役 |

## 五、代码侧

- `domain.yml`：`enums.type` 15 项、`type_dirs` 15 项
- `type-rules.yml`：5 组判据（name_forms / veto / requires / sub_types / fields）+ 5 个检测器
- 新建 5 个目录：`families/ civilizations/ buildings/ archives/ concepts/`
- `validate.py`：E018 子类、E019 目录、E032 civilization 三要件

## 六、没有被扩类解决的

`event` 仍然**有判据、无抽取入口**（`adapt.py` 的 `EXTRACT_RULES` 里没有 event）。
扩类不解决这件事：缺的是抽取器，不是类型表。第 3 章「公元 476 年罗马陷落」进不了候选池，
所以 event 采纳数为 0 是构造性的，不能算作"判对了"。
