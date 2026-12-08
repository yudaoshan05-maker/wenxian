# 系统源码 · 技术底座

这里是知识蒸馏系统的**原始工程目录**，按《知识蒸馏系统搭建手册》的编号契约组织；
上层 `01-章节报告/`、`02-质量审计/`、`知识元/` 是从这里派生的可浏览门面。
完整目录树与数据流见仓库根 `仓库结构说明.md`，每个子目录内也有各自的 `README.md`。

| 目录 | 内容 | 说明 |
|---|---|---|
| `01-rules/` | 15 类实体判定树、受控子类型/字段表、44 个谓词、边界与流程 | `README.md` |
| `02-sources/` | 来源登记 `registry.yml`；37 章语料目录占位与行数清单（正文不公开） | `README.md` |
| `03-knowledge/` | 4018 张卡片 `units/`、4019 份证据表（4013 含 10269 条证据行）、`relations.json`、`graph.json`、262 行关系表 `graph.html` | `README.md` |
| `04-processing/` | 分类账 `catalog/`、池 `pools/`、精读与核验报告 `reports/` + 历史留痕目录 | `README.md` |
| `05-scripts/` | 240 个脚本：38 核心工具 + 194 章级批次/返工脚本（后者仅历史留痕） | `README.md` |
| `06-ui-preview/` | 静态原型 | `README.md` |
| `AGENTS.md` | 项目代理约定 | — |

所有命令都**在本目录内执行**（脚本使用 `03-knowledge/...` 等相对路径）：

```bash
cd 系统源码
find 03-knowledge/units -name "*.md" | wc -l                 # 4018
grep -rh "^| evd-" 03-knowledge/evidence/ | wc -l            # 10269
PYTHONPATH=05-scripts python 05-scripts/graph.py             # 重建关系与图数据
PYTHONPATH=05-scripts python 05-scripts/validate.py          # 全库校验
python 05-scripts/build_site.py                              # 重建 ../docs/ 在线站点
python 05-scripts/build_graph_net.py                         # 重建根目录 ../知识图谱.html（不规则星图云）
```

> `verify_quotes.py` 等逐字门禁需要本地 `chNN/original.md`，放置方式见 `02-sources/README.md`。
