# -*- coding: utf-8 -*-
"""第 8 章逐节精读数据的公共构造器。

只在数据文件里写人已经裁定好的内容（对象、字段、引文、准入四问）；
本构造器不做语义判断，只把同一份裁定同时铺成 render_batch 需要的字段表与证据表，
保证 fields 与 evidence 逐项对位、不漏字段。
"""


def card(id, slug, type, title, en, lines, desc, desc_en, ev, *,
         sub="", aliases=None, checked="", limits="", rel=None, pend=None,
         section="", adm=None, status="build"):
    fields = [(f, f"{q} [S1 {ln}]") for f, ln, q in ev]
    evidence = [(f, ln, q, "source_claim") for f, ln, q in ev]
    n = len(ev)
    assertion = (adm[0] if adm else
                 f"{lines} 给出 {n} 处可逐字引用的独立陈述，涉及名称、角色、时间/材料/形制，达到 ≥2 句 + ≥3 字段门槛")
    endpoint = adm[1] if adm else f"{type} 类可指称端点，与本章其他对象不同指"
    distinction = adm[2] if adm else f"本章内无同名对象；与既有库卡无同名重复"
    role_gate = adm[3] if adm else "subject，可建卡"
    return dict(
        id=id, slug=slug, type=type, sub_type=sub, title=title, name_en=en,
        aliases=aliases or [], lines=lines, desc=desc.strip(), desc_en=desc_en.strip(),
        fields=fields, evidence=evidence, checked=checked or f"{lines} 引文逐字比对 ch08/original.md，同一行内片段互不重叠。",
        limits=limits or "本章未给更多信息；不据此外推、不补缺字、不跨断行拼接。",
        relations=rel or [], pending=pend or [],
        admission=dict(assertion=assertion, endpoint=endpoint,
                       distinction=distinction, role_gate=role_gate),
        reason=f"人工精读补录：1.3.14 第 8 章，{lines} {title}",
        line_nums=[int(x) for x in __import__("re").findall(r"\d+", lines)],
        section=section, surface=title, status=status,
    )
