# 02-sources · 来源登记与语料说明

本目录是知识库「来源层」：唯一事实源为 `registry.yml`（9 条来源登记，含 1 条 `ingested` 主来源与 8 条 `bibliographic_only`），另附主来源的 `_meta.yml` 与 37 章语料目录。

## 关于 `chNN/original.md` 未随仓库公开

主来源是马格林（Victor Margolin）《世界设计史》中译本的 37 章 OCR 文本，本地文件为 `margolin-world-design-history/chNN/original.md`（合计 22506 行）。`registry.yml` 的 `rights_note` 已声明：**仅作研究引用与内部知识组织，不重新发布原文**。因此本公开仓库不上传原书正文，只公开：

- 来源登记与书目状态（`registry.yml`、`_meta.yml`）；
- 37 章的目录结构与行数清单（`SOURCE-MANIFEST.md`、各章 `README.md`）；
- 知识元卡片、逐字**短引**证据行、关系与图谱、全量规则与脚本、核验台账与建设报告。

证据表中的 `original_quote` 均为支撑单条字段陈述所需的行内短引，附 `chNN L行号`，属研究性引用；不 reconstructed 原文，也不提供连续正文。

## 本地完整复跑

若持有合法来源文本，把 37 个 `original.md` 放回对应 `chNN/` 目录即可恢复全链路：

```bash
PYTHONPATH=05-scripts python 05-scripts/verify_quotes.py 05-scripts/_ch23_w1.py   # 逐字门禁
PYTHONPATH=05-scripts python 05-scripts/validate.py                              # 全库校验
PYTHONPATH=05-scripts python 05-scripts/graph.py                                # 关系与图谱重建
```

不含原文的命令（卡片/证据行统计、`validate.py`、`graph.py`、证据共现检索）在克隆本仓库后即可直接运行，无需补语料。

## 已登记的欠账（不隐去）

- `registry.yml` / `_meta.yml` 的 `chapters` 字段目前只登记 ch01—ch09，与实际 37 个语料目录不一致；
- 主来源 `bibliographic_status: incomplete`：中译本译者、出版社、出版年均为 `unknown`，待补版权页；
- ch24—ch37 为待处理语料，未产出知识元，不计入报告统计。

详见 `report/知识库建设报告.md` 第 1.2、4.4、4.6 节。
