# 第 11 章证据判读：裁定与边界发现

> 2026-12-07 · 1.3.18 · 逐小节精读第 11 章后的行级语义判读。
> 判读对象：`ch11-re-review-sheet.txt`（208 卡 / 715 证据行）。
> 引文真实性由 `verify_quotes.py` 在落盘时逐字比对原文（ch11 十一批共 715 条引文逐字比对，715 匹配 / 0 不匹配）；
> 本轮判的是**语义对位**：引文是否真的支撑该字段那句陈述。

## 一、裁定分布

- 共 715 行；`supports / confirmed` **697** 行，`partial / pending` **18** 行。
- 有证面边界提示（引文复用、转述、译名、残句、归纳、缺口）的行：**16** 行。
- 落盘文件：`03-knowledge/evidence/_review.yml`（原有 3509 条保留不动）。
- **不做的三件事**：不伪造证据行、不改卡片字段、不把 partial 抬成 confirmed 去凑绿。

## 二、18 条 partial / pending（真实错配，不是数量不足）

| 证据 ID | 问题类型 | 说明 |
|---|---|---|
| `evd-south-kensington-museum-exemplar-001` | 单句证面 | 单句证面。本卡 2 条证据行同出 L7，按最低门槛收，判 partial、留 pending；本章未给接受范例的具体国家清单与年份；馆本体另有旧卡，本卡只记「作为范例」这一层。… |
| `evd-south-kensington-museum-exemplar-002` | 单句证面 | 单句证面。本卡 2 条证据行同出 L7，按最低门槛收，判 partial、留 pending；本章未给接受范例的具体国家清单与年份；馆本体另有旧卡，本卡只记「作为范例」这一层。… |
| `evd-second-empire-industrial-policy-001` | 单句证面 | 单句证面。本卡 2 条证据行同出 L13，按最低门槛收，判 partial、留 pending；本章未给预算、法律与机构名录；「同情心」为本章叙事的评价语。… |
| `evd-second-empire-industrial-policy-002` | 单句证面 | 单句证面。本卡 2 条证据行同出 L13，按最低门槛收，判 partial、留 pending；本章未给预算、法律与机构名录；「同情心」为本章叙事的评价语。… |
| `evd-department-store-001` | 单句证面 | 单句证面。本卡 2 条证据行同出 L28，按最低门槛收，判 partial、留 pending；本章未给各店营业额与顾客构成；以巴黎三家为实例。… |
| `evd-department-store-002` | 单句证面 | 单句证面。本卡 2 条证据行同出 L28，按最低门槛收，判 partial、留 pending；本章未给各店营业额与顾客构成；以巴黎三家为实例。… |
| `evd-louis-charles-boileau-001` | 单句证面 | 单句证面。本卡 2 条证据行同出 L28，按最低门槛收，判 partial、留 pending；本章未给其独立作品；与埃菲尔的分工未细分。… |
| `evd-louis-charles-boileau-002` | 单句证面 | 单句证面。本卡 2 条证据行同出 L28，按最低门槛收，判 partial、留 pending；本章未给其独立作品；与埃菲尔的分工未细分。… |
| `evd-galerie-des-machines-1878-001` | 单句证面 | 单句证面。本卡 2 条证据行同出 L34，按最低门槛收，判 partial、留 pending；本章未给跨度、设计师与存续；1889 年另有「机械馆」（Galerie des Machines），两者同名不同届，本卡只记 1878。… |
| `evd-galerie-des-machines-1878-002` | 单句证面 | 单句证面。本卡 2 条证据行同出 L34，按最低门槛收，判 partial、留 pending；本章未给跨度、设计师与存续；1889 年另有「机械馆」（Galerie des Machines），两者同名不同届，本卡只记 1878。… |
| `evd-ferdinand-dutert-001` | 单句证面 | 单句证面。本卡 2 条证据行同出 L36，按最低门槛收，判 partial、留 pending；本章未给该馆跨度与用钢量；与其合作的康泰明见同句。… |
| `evd-ferdinand-dutert-002` | 单句证面 | 单句证面。本卡 2 条证据行同出 L36，按最低门槛收，判 partial、留 pending；本章未给该馆跨度与用钢量；与其合作的康泰明见同句。… |
| `evd-victor-contamin-001` | 单句证面 | 单句证面。本卡 2 条证据行同出 L36，按最低门槛收，判 partial、留 pending；本章未给其结构计算细节；只作合作者一端。… |
| `evd-victor-contamin-002` | 单句证面 | 单句证面。本卡 2 条证据行同出 L36，按最低门槛收，判 partial、留 pending；本章未给其结构计算细节；只作合作者一端。… |
| `evd-schneider-laboratory-001` | 单句证面 | 单句证面。本卡 2 条证据行同出 L48，按最低门槛收，判 partial、留 pending；本章未给实验室规模与人员；「约」为原文约数。… |
| `evd-schneider-laboratory-002` | 单句证面 | 单句证面。本卡 2 条证据行同出 L48，按最低门槛收，判 partial、留 pending；本章未给实验室规模与人员；「约」为原文约数。… |
| `evd-german-industrial-transition-001` | 单句证面 | 单句证面。本卡 2 条证据行同出 L101，按最低门槛收，判 partial、留 pending；本章未给增长率、铁路里程与城市人口数据；「相当大」为本章措辞。… |
| `evd-german-industrial-transition-002` | 单句证面 | 单句证面。本卡 2 条证据行同出 L101，按最低门槛收，判 partial、留 pending；本章未给增长率、铁路里程与城市人口数据；「相当大」为本章措辞。… |

这 18 张卡因「整卡取最低」仍判 `unverified`，是正确的拦截，不是脚本故障。

## 三、字段—证据缺口（只报不改）


### 3A 整字段无证据行（0 处，机械检出 + 逐卡自查）



| 章节 | 卡片 | 无证据行的字段 |
|---|---|---|

### 3B 全集：字段内未覆盖的论断（0 条）

本章字段值一律由证据行铺出，字段名与证据行字段名一一对应，故「整字段无行」为 0；下表 3B 只登记**引文证不到字段全部措辞**的条目，已在卡内 limits 逐条写明。

| 卡片 | 字段 | 缺证据行覆盖的论断 | 原文位置 |
|---|---|---|---|

## 四、判读后的状态口径

- `status.py` 只消费 `_review.yml`；`_claim_reviews.jsonl` 当前为空、不参与派生。
- 派生规则：一张卡**所有**证据行都 `reviewed + confirmed + supports` 才升 `source_backed`；
  任一行 pending 即整卡 `unverified`（`low`）。
- 全库 Margolin 中译本属同一 `independence_group`，上限为 `source_backed`，不外推独立多源。
- 本章 208 卡 / 715 证据行全部逐行判读：多句证面卡判 supports+confirmed；9 张单句证面卡（同一行 ≤2 条）判 partial，留 pending。历史章节约 900 行未判读的欠账仍存，`--semantic` 门禁因此仍会红。
