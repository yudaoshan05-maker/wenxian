# 子类缺口：civilization.aegean（爱琴海青铜时代文明）

- 受控表位置：`01-rules/01-sub-types.md` → civilization
- 需求：爱琴海青铜时代文明（克里特 / 希腊大陆）的子类值
- 为什么不转正：civilization 受控表只有 `river_valley` / `classical` / `medieval` 三值。
  爱琴海两支不以大河灌溉立国，年代又早于「古典」，三值无一适配。
  按手册 4.3 第 1 条：写不出受控值就留空，不造新值、不硬塞最近的类。
- 现有对象（2 个，门槛 ≥5，未达标）：
  1. `minoan-civilization`（米诺斯文明，克里特，约公元前 3000—前 1400 年）— ch02 L128 起
  2. `mycenaean-civilization`（迈锡尼文明，约公元前 1400—前 1100 年）— ch02 L128 起
- 留空卡片：`minoan-civilization`、`mycenaean-civilization`（`sub_type` 留空，非漏填）
- 状态：候选，未达标。攒够 5 个同类才提交转正（手册 8.5）；转正需同步改
  `01-sub-types.md`、`type-rules.yml` 的 `sub_types`，并过 `test_subtypes.py` 的 md↔yml 比对。
- 边界说明：`egypt-civilization`、`harappa-civilization`、`sumer`、`ubaid-civilization`
  等河谷文明仍用 `river_valley`，不受本缺口影响；爱琴海两支不强行并入。

> 由第 2 章边界审查（2026-12-07）提出，1.3.7 扩容建卡时补登为独立池条目。
> 此前仅在 `work.transport.md` 附表以中文名提及，未落 slug，故 `test_subtypes.py` 无法解释这两张留空卡。
