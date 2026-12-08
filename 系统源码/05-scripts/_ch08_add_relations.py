# -*- coding: utf-8 -*-
"""一次性补录：第 8 章 8 组双向镜像关系（只写原文明确给出的创作/发明/著述）。"""
import re
from pathlib import Path

REL = {
    "isambard-brunel": '("creator_of", "works/great-britain-ship", "L43「他设计的另一艘船只」；本章明记该船为布鲁内尔设计。")',
    "great-britain-ship": '("created_by", "persons/isambard-brunel", "L43「他设计的另一艘船只」；反向镜像见布鲁内尔卡。")',
    "josiah-wedgwood": '("creator_of", "works/queens-ware", "L89「威治伍德…改进了他最成功的产品之一——纯米色陶器」；王后资助后得名。")',
    "queens-ware": '("created_by", "persons/josiah-wedgwood", "L89「其米色陶器…称之为『王后御用陶器』」；反向镜像见威治伍德卡。")',
    "john-flaxman": '("creator_of", "works/dancing-hours", "L95「《舞蹈时刻》…弗拉克斯曼的浮雕品」；本章以该作为其浮雕例证。")',
    "dancing-hours": '("created_by", "persons/john-flaxman", "L95「如在其《舞蹈时刻》…弗拉克斯曼的浮雕品」；反向镜像见弗拉克斯曼卡。")',
    "william-playfair": '("author_of", "publications/commercial-and-political-atlas", "L476「他在1786年出版的里程碑式作品《商业与政治图解》」。")',
    "commercial-and-political-atlas": '("authored_by", "persons/william-playfair", "L476「他在1786年出版的里程碑式作品」；反向镜像见普莱费尔卡。")',
    "eli-whitney": '("inventor_of", "works/cotton-gin", "L625「惠特尼轧棉机发明于1793年」；本章明记发明人为惠特尼。")',
    "cotton-gin": '("invented_by", "persons/eli-whitney", "L625「惠特尼轧棉机发明于1793年」；反向镜像见惠特尼卡。")',
    "cyrus-mccormick": '("inventor_of", "works/mccormick-reaper", "L643「麦克尔米克于次年为自己的收割机型号申请了专利」。")',
    "mccormick-reaper": '("invented_by", "persons/cyrus-mccormick", "L643「麦克尔米克于次年为自己的收割机型号申请了专利」；反向镜像见麦克尔米克卡。")',
    "robert-fulton": '("creator_of", "works/clermont", "L657「富尔顿的『克莱蒙特号』」；同段记其成功设计第一艘商用蒸汽轮船。")',
    "clermont": '("created_by", "persons/robert-fulton", "L657「富尔顿的『克莱蒙特号』」；反向镜像见富尔顿卡。")',
}

root = Path(__file__).resolve().parent
for p in sorted(root.glob("_ch08_w*.py")):
    text = p.read_text(encoding="utf-8")
    parts = re.split(r"(?=^    card\()", text, flags=re.M)
    changed = 0
    for i, part in enumerate(parts):
        m = re.match(r'\s*card\("C\d+", "([a-z0-9-]+)"', part)
        if not m or m.group(1) not in REL:
            continue
        if "rel=" in part:
            continue
        part, n = re.subn(r'(section="[^"]*",)', r'\1\n         rel=[' + REL[m.group(1)] + r'],', part, count=1)
        if n:
            parts[i] = part
            changed += 1
    if changed:
        p.write_text("".join(parts), encoding="utf-8", newline="\n")
        print(p.name, changed)
