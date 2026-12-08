# docs · GitHub Pages 在线站点

本目录是 GitHub Pages 的发布源，从 `main` 分支的 `/docs` 发布到 https://yudaoshan05-maker.github.io/world-design-history/ 。

**整个目录由 `build_site.py` 自动生成，不要手工编辑**；要改页面内容，先改 `系统源码/` 源数据或生成脚本，再重建。

## 重建

在 `系统源码/` 内执行：

```bash
python 05-scripts/build_site.py
```

一次生成 4026 个 HTML（约 32 MB），并联动重建根目录 `../知识图谱.html` 与 `../docs/knowledge-graph.html`（两者字节一致）。

## 目录内容

| 路径 | 内容 |
|---|---|
| `index.html` | 首页：规模看板、在线入口表、3 张统计图 |
| `knowledge-graph.html` | 在线交互图谱（单文件，数据与脚本全内联） |
| `charts.html` | 统计图表页 |
| `units/` | 4018 个知识元单元页，`units/<类型目录>/<slug>.html` |
| `knowledge/` | 知识元索引与层级总览 |
| `concept-table.html` `person-index.html` | 概念表 / 人物索引 |
| `report/` | 报告在线版 `index.html` + Word 下载副本 |
| `data/` | `graph-data.js` / `units-data.js`（已内联进图谱，保留供调试） |
| `assets/` | `site.css` / `graph-viewer.js` / `table.js` |
| `figures/` | 3 张统计图 |
| `.nojekyll` | 必需，禁用 Jekyll 避免拖慢/过滤 4000+ 静态页 |
| `README-early-state.md` | 项目早期（42 卡）状态存档，仅作建设留痕，数字勿作当前统计 |

## 注意

- GitHub 网页上直接点 `.html` 会显示**源代码**（GitHub 不渲染 HTML）；要用浏览器打开需访问上面的 Pages 地址，或下载后双击。
- 当前统计口径以仓库根 README 为准：4018 知识元 / 10269 证据行 / 262 关系边。
