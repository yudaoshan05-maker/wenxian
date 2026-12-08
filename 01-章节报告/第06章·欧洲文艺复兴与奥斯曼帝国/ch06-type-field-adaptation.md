# 第 6 章 类型 / 内容 / 字段适配提案（1.3.12 · 四步工作流第 1 步）

> 手册 4.3 / 8.5。**本文件只出提案，不是裁定**。受控表以
> `01-rules/type-rules.yml`（v1.3.11）+ `01-rules/01-sub-types.md` 为准，
> 本轮不改一个受控值。台账 `triage.yml` 才是裁定。

## 一、本章带来的新边界：图版页 OCR 不是正文

ch06 原始 OCR 共 760 行，其中约 250 行是**插图页的书影文字**
（拉丁文《纽伦堡纪事》书影 L212–294、简森《福音护教论》书影 L318–358、
《寻爱绮梦》书影 L364–411、托里《鲜花遍野》书影 L429–509、
《OPPIANI DE VENATIONE》L519–552、卡克斯顿英译本 L567–571、
《ALPHABETVM ARABICVM》L698–704），另有图片链接行、图注行、版权行若干。

**适配结论**：
- 这些行照录在 `ch06/original.md`，不删、不补、不编造（手册「不删只标」）。
- **不取证**：不从中抽引文、不建卡、不据其辨认书名或年代。它们不是马格林的叙述，
  是印刷品的 OCR 残文，语义不可判。
- 图注（如「图6.14：伊兹尼克瓷碗，土耳其，16 世纪」）可作**图版指认**写入卡片
  `context`，但不得当作独立来源行计入证据表。
- 需在判断清单里逐节标出「本节可取证行段」，避免后续会话误取。

另有三处 OCR 残句（L45「期的艺术家们如何成功完成了诸多作品。」、
L72「是描绘新发明。」、L296「后由梅尔吉奥·鲁特（Melchior Lotter）出版。」），
与 ch01–ch05 里已标〔原文缺失〕的残句同类。**照录且排除取证**，不做拼接复原。

## 二、类型适配：本章主要落在 6 类

| 类型 | 本章典型对象 | 受控子类可用性 |
|---|---|---|
| `publication` | 古腾堡《圣经》、《纽伦堡纪事》、《寻爱绮梦》、《鲜花遍野》、穆特菲卡诸书、本章参考书目 | `monograph` / `translation` / `periodical` 均受控 ✓ |
| `person` | 古腾堡、达·芬奇、丢勒、阿尔都斯、托里、加拉蒙蒂、穆特菲卡、苏莱曼 | `inventor` / `artist` / `craftsman` / `scholar` / `ruler` / `reformer` 均受控 ✓；**财政官僚（科博特）无子类** |
| `institution` | 威尼斯军械厂、阿尔丁出版社、哥白林厂、克伯格公司、荷兰/英国东印度公司、Ehl-i-Hiref | `workshop` / `publisher` / `firm` / `school` / `academy` 均受控 ✓ |
| `term` | Textura、罗马字体、斜体字、迪瓦尼、图格拉、saz、布勒风格、皇家罗马字体 | `script` / `style_term` / `technique_term` 均受控 ✓ |
| `work` | 盐罐、卡索奈长箱、雕花立橱、抽屉柜、亚塔安弯刀、射石炮、**五种船**、铜质灯台 | `vessel` / `furniture` / `weapon` / `sculpture` 受控 ✓；**船与灯台无子类** |
| `concept` / `procedure` / `event` / `building` / `polity` / `family` | 劳动分工、国家制造体系、印刷三要素、宗教改革、托普卡皮宫、奥斯曼帝国、艾尔塞维尔家族 | 子类基本齐备；**造船工序无子类** |

### 留空子类缺口（按 8.5 进池，不造新值）

| 缺口 | 本章对象 | 处理 |
|---|---|---|
| `work.transport`（既有池，已 10 个） | 卡拉维尔、克拉克、快速平底船、地中海轻帆船 | 并入既有池 → 14 个，**已过 ≥5 门槛，提请下轮裁定是否转正** |
| `work.lighting`（新建池） | 韦罗基奥铜质灯台 | 1 个，未达标，`sub_type` 留空 |
| `procedure.shipbuilding`（新建池） | 威尼斯军械厂三步造船工序、奥斯曼军械厂 | 2 个，未达标，留空 |
| `person.official`（新建池） | 科博特（财政部长）、穆罕默德二世的经济官员（不建卡） | 1 个，未达标；**本轮改为不建人物卡，用 `concept` 记制度**，池仅登记现象 |

> 与 ch05 一样：留空必须能在某个池文件里查到 slug，`test_subtypes.py` 会查。

## 三、字段适配：本轮主动收敛上一轮的扩展键问题

1.3.11 边界审查查出 **23 个旧卡从未用过的描述性字段键**（`title` / `usage` /
`significance` / `steps` 等），其中 10 个出现 ≥5 次。原因是 ch04/ch05 落盘时按内容
拟键，未对齐 `type-rules.yml` 的受控字段组。

**本轮适配决定（不代裁定）**：
- 新卡**一律只用 `type-rules.yml` 的 core 字段 + `generic_fields`**（`evidence_basis`），
  不新增任何描述性键。例如 `publication` 用 `title_original / author / contents /
  bibliographic_boundary`，`person` 用 `birth_death / occupation / contribution_scope /
  representative_works`，`procedure` 用 `action_name / process_steps / outputs / constraints`。
- 因此本轮**预期零新增扩展字段键**，不会再扩大 `field_extended` 的分母。
- **不归并历史 10 个键**：证据表 field 列、402 条判读 note、卡片正文三处锚点绑定，
  且 1.3.10 已裁定 `title_original` 两种语义不可批量迁 `aliases`。归并方向仍待用户裁定。
- 本轮不改 `type-rules.yml` 的字段定义（版本号只在全库验证通过后统一升 1.3.12）。

## 四、准入四问在本章的具体尺度

- **assertion**：本章人物/书名极多，但多数只有**一处**集中描述。按门槛，
  「≥2 处独立可引句 + ≥3 字段能落证据」才建卡；只在一段里列名的（如弗罗本、
  塞邦、格兰荣、方丹）**不建人物卡**，改写入所属机构/出版物的 `context`。
- **endpoint**：「风格」「体系」「制度」若没有可指认的端点，归 `concept` 而非 `work`。
- **distinction**：本章的「东印度公司」有荷兰（1602）与英国（1600）两个不同实体，
  必须分卡，不得合并。罗马字体与卡洛林小草书体、Textura 与哥特体同理。
- **role_gate**：`publication` 类文献卡一律 `reference`（只承接二手转述），
  不因本章详述就升格为一手文献；全库一手文献仍为 0。

## 五、与第 5 章的接口

ch05 已建「中国印刷 / 日本 / 印度 / 非洲 / 美洲」等卡。本章 L168 明言
「活字印刷术起源于大约1045年的中国」，L9 说印刷术发明后古典文学复兴，
L683 起讲阿拉伯文印刷。这些是**跨章关系候选**，但按单源封顶规则
（全书同一 `independence_group`），只能记 `derived_from / transmitted_to` 的
**pending 边**，不能凭本章升 `supported`。本轮只在确有双向文本依据处立边，
且两端都写镜像。

## 六、本步产物

- `02-sources/registry.yml` 与主 `_meta.yml` 登记 ch06（760 行 / 60841 字，`verify_fullmd` 通过）
- 新建/追加 3 个候选池：`work.transport.md`（追加 4）、`work.lighting.md`、
  `procedure.shipbuilding.md`、`person.official.md`
- 本文件 + `ch06-close-reading.md`（第 2 步）互相挂链

> 下一步：逐小节精读 → 判断清单 → 数据文件 → 引文逐字核对 → 落盘。
