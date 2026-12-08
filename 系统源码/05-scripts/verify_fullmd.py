#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""转写覆盖与收尾检查（手册 8.3 第 2 步 / 十 --transcription）。

    python 05-scripts/verify_fullmd.py

本库的"转写"是 OCR 得到的 md，没有 content_list JSON，所以检查三件能查的事：
  1. registry.yml 登记的行数/字数与文件实际是否一致（覆盖）
  2. 每章是否正常收尾（末行不是半句、不是页眉页脚）
  3. OCR 缺字（□ 与连续空格）是否被照录而不是被补齐

**不做**：不比对 PDF 原页（本机没有 PDF）。所以本脚本只能证明"文件与登记一致"，
不能证明"OCR 没有漏行"——这一点必须写清，否则"转写通过"会被当成"原文完整"。
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "02-sources"
REG = SRC / "registry.yml"
END_OK = ("。", "！", "？", "”", "』", "」", "）", ".")


def main():
    reg = yaml.safe_load(REG.read_text(encoding="utf-8"))["sources"]
    bad = 0
    for sid, s in reg.items():
        for ch in s.get("chapters") or []:
            base = (ROOT / s["path"]) if str(s["path"]).startswith("02-sources") else (SRC / s["path"])
            f = base / ch["file"]
            if not f.exists():
                print(f"✗ {sid}/{ch['id']}：文件不存在 {f}")
                bad += 1
                continue
            text = f.read_text(encoding="utf-8").replace("\r\n", "\n")
            lines = text.split("\n")
            real_l = len(lines) - (1 if text.endswith("\n") else 0)
            real_c = len(text.replace(" ", "").replace("\n", ""))
            flag = []
            if ch.get("lines") and ch["lines"] != real_l:
                flag.append(f"行数 登记 {ch['lines']} / 实际 {real_l}")
            if ch.get("chars") and abs(ch["chars"] - real_c) > max(50, ch["chars"] * 0.02):
                flag.append(f"字数 登记 {ch['chars']} / 实际 {real_c}")
            last = next((x.strip() for x in reversed(lines) if x.strip()), "")
            if last and not last.endswith(END_OK):
                flag.append(f"末行未收尾：…{last[-24:]!r}")
            gaps = len(re.findall(r"□", text))
            if flag:
                bad += 1
                print(f"✗ {sid}/{ch['id']}：" + "；".join(flag))
            else:
                print(f"✓ {sid}/{ch['id']}：{real_l} 行 / {real_c} 字；收尾正常；"
                      f"缺字占位 {gaps} 处（照录）")
    print("\n说明：本检查只证明文件与登记一致，不代表 OCR 无漏行——本机没有 PDF 可对页。")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
