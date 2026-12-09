# 03-knowledge · 数据层

本目录是知识库**唯一的数据源**，卡片、证据、关系、图都只在这里落一次盘；上层的 `01-章节报告/`、`知识元/`、`docs/` 都是从这里派生的只读视图。

## 目录内容

| 路径 | 内容 | 数量 |
|---|---|---:|
| `units/` | 知识元卡片，按 16 个类型子目录组织（`persons/` `concepts/` `works/` …） | 7452 张卡片（7453 文件，含索引） |
| `evidence/` | 逐字证据表，每条证据 9 列、附 `chNN L行号` 与短引 | 7453 份 md（7447 含证据行，共 14511 条） |
| `relations.json` | 262 条知识关系（supported 3 / pending 259），含正反归一与门禁标记 | — |
| `graph.json` | 图数据：7452 节点、384 有边节点、130 连通分量 | — |
| `graph.html` | 262 行**关系表**（静态表格视图，不是图形化图谱） | — |
| `structure/` | 五层结构索引（`axes/` `dimensions/` `domains/` `themes/` `topics/`）与 `_index.json` | 21 文件 |
| `external/` | 外部关联占位 | 1 文件 |

## 两处容易混淆

- **`graph.html` 不是图谱**：它是 `graph.py` 生成的关系表。真正的可交互图谱是仓库根目录的 `知识图谱.html` 与 `docs/knowledge-graph.html`（见根 README 第四节）。
- **卡片数 vs 唯一 slug**：7452 个卡片文件对应 7372 个唯一 slug，差 1 是第 17 章 `beggarstaff-brothers` 的历史撞名（已登记欠账，见根 README 第七节）。

## 重建方式

在本目录的上级 `系统源码/` 内执行：

```bash
PYTHONPATH=05-scripts python 05-scripts/graph.py    # 由 relations 重建 graph.json / graph.html
PYTHONPATH=05-scripts python 05-scripts/index.py    # 重建 units/_index.json
PYTHONPATH=05-scripts python 05-scripts/validate.py # 全库校验（错误 3 / 警告 5）
```

> 原始逐字证据来自 `02-sources/` 的语料；门禁链见 `01-rules/07-pipeline.md` 与根 README 第五节。
