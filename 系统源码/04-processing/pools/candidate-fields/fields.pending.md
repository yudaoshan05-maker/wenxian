# 字段候选池：第 4、5 章一次性字段（1.3.11）

- 依据：`01-rules/08-quality.md` / 手册 8.5 —— 卡内超出核心字段组的键，出现 **1 次**的按一次性处理，进候选池；不直接登记为扩展字段。
- 受控表位置：`01-rules/type-rules.yml` → 各类型 `fields`（核心字段组为**下限**，不是上限）。
- 完整分档与「本轮用键 ↔ 受控 core」对照见 `04-processing/reports/ch04-ch05-field-adaptation.md`。

## 一、一次性字段（4 个，出现 1 次）

| 键 | 出现处 | 记的是什么 | 为什么不转正 |
|---|---|---|---|
| `religion` | `zapotec-culture`（ch05 L179） | 祖先崇拜是该文化的中心信仰 | 现有 `culture` core 无宗教字段；只有一例，且可由 `diagnostic_assemblage` / `context` 承载 |
| `governance` | `ghana-empire-trade`（ch05 L171） | 国王依靠穆斯林学者提供财务与文职技能 | 与 `polity.ruling_structure` 语义重叠，但句子粒度不同；单例不宜新增受控键 |
| `role_division` | `han-lacquer-workshop`（ch05 L27） | 漆器生产由监工监管、与青铜铸造分工相类 | 与 `procedure` core 的 `constraints` / `quality_checks` 邻近，单例 |
| `publication` | `lucas-industrial-milling`（ch04 L208） | 文章出自《科技和文化》2005 年 1 月刊 | 与 `publication.core` 的 `publisher` / `publication_year` 重叠，单例 |

## 二、观察档（2–4 次，9 个，累计到 5 次再定）

`technology`(4)、`materials`(4)、`historical_usage`(4)、`career`(3)、`distinction`(3)、
`type`(2)、`settlement`(2)、`nature`(2)、`membership`(2)

## 三、扩展档（≥5 次，10 个，应登记但本轮未改 `type-rules.yml`）

`title`(12)、`products`(11)、`significance`(8)、`usage`(7)、`artifact_assemblage`(6)、
`steps`(6)、`identity`(5)、`major_work`(5)、`contribution`(5)、`parameters`(5)

> 未并入 core 的理由见对照报告第四节：证据表 field 列、402 条判读 note 与卡片正文三处锚点绑在一起，
> 且 `title` / `title_original` 非严格同义。裁定前维持现状。

> 由第 4、5 章逐小节精读（2026-12-07，1.3.11）建立。不删除、可复活。
