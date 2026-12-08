# 知识结构（KU 之上的五层）

手册第九节：`structure/` 装 Topic / Theme / Dimension / Domain 四层节点与派生索引。
本库另设 `axes/` 装**建库时的分类轴**，与 Theme 严格分开。

## 五层与门槛

| 层 | 目录 | 门槛 | 现状 |
|---|---|---|---|
| Topic | `topics/` | ≥2 个 KU 且能说清一个可研究问题 | **0** |
| Theme | `themes/` | 多个 Topic 反复共现 | 0 |
| Dimension | `dimensions/` | 多个 Theme 共享 | 0 |
| Domain | `domains/` | 多个 Dimension 围绕 | 0 |
| 分类轴 | `axes/` | 建库时预设，**不是涌现** | 17 |

## 为什么 Topic 是 0

手册 8.1 的触发条件是「新增或修改 KU 攒够 20 个」。本库**主库 16 张**（示范稿 6 + 第 1 章 10），
隔离 26 张不计入，**没到线**。

所以空着是未达门槛，不是漏做。此前 README 写"42 张早过 20 张攒批线"是错的：
把隔离区算进了主库。1.3.0 更正。

不许为凑数建卡或建 Topic —— 凑出来的 Topic 是预设，不是涌现。

## axes 是什么

`axes/*.md` 是 42 张卡原先挂在 `primary_theme` 上的分类轴（W3.2、A.3 等），
1.3.0 从卡片迁到这里，每个节点记 `kind: preset_axis`、成员列表与原本写在卡上的
`hierarchy_scope_note`（现为 `member_notes`）。

它们**不是 Theme**。Theme 必须由多个 Topic 共现得出；分类轴是建库时画的格子。
把格子叫主题，等于把预设冒充成发现。

## 派生

`_index.json` 由 `05-scripts/structure_build.py` 生成，五个层都记 `count` 与
`status_breakdown`。空层也要出现在索引里——否则「没有节点」与「没生成索引」看起来一样。
