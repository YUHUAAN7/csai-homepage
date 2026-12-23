# -*- coding: utf-8 -*-
"""심층보고 전문 페이지. 원고는 src/deepdive/<id>.md, 출처 목록은 <id>-sources.md 에 둔다.

전문은 한국어로 싣고, 영어·중국어 화면에는 제목과 핵심 요지를 번역해 싣는다.
원장이 공개를 승인한 원고만 넣는다. 지난 호는 지우거나 덮어쓰지 않는다.
"""
import os
import re

from core import C, L, P, btn, e, page, page_hero, reg

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "deepdive")

DEEP = {
    "deepdive-02": {
        "docno": "CSAI-RES-2026-002 · v1.1",
        "title": ("반도체 호황을 걷어낸 한국 수출의 진짜 모습", "What Korea's exports look like once the chip boom is stripped out", "剔除半导体热潮后韩国出口的真实面貌"),
        "date": ("2026년 12월 심층보고 · 거시경제연구소 · 2026년 12월 23일", "Deep Dive No. 2 · Macroeconomic Institute · 23 December 2026", "深度报告第2号 · 宏观经济研究所 · 2026年12月23日"),
        "lede": ("11월 수출은 두 배가 됐고 늘어난 금액의 4분의 3이 반도체입니다. 반도체와 자동차를 걷어낸 뒤 남는 수출, 중국과의 경쟁, 공급망과 지정학 위험을 차례로 살폈습니다.",
                 "Korea's exports doubled in November, and three-quarters of the gain was chips. This report looks at what is left without chips and cars, at competition with China, and at supply-chain and geopolitical exposure.",
                 "11月韩国出口翻了一番，增量的四分之三来自半导体。本报告依次考察剔除半导体与汽车后的出口、与中国的竞争，以及供应链和地缘政治风险。"),
        "points": {
            "en": [
                ("Three-quarters of the gain in exports is chips.", "November exports were $121.64bn (+100.2% on a year earlier), of which chips were $62.98bn (+264.9%, a 51.8% share). Of the $60.89bn increase, $45.72bn came from chips (CSAI arithmetic)."),
                ("Chips made the surge in exports to China.", "Exports to China were $30.62bn (+154.3%). In 1–25 November, the days for which product figures are published, exports to China excluding chips rose 19.1%, more slowly than total exports excluding chips over the same days (+31.9%; CSAI arithmetic)."),
                ("Chinese households and property are still declining.", "Retail sales rose 0.5% in November, property investment fell 22.1% in January–November, and household loans shrank by a net 1.8 trillion yuan. Services retail sales (+4.9%) and electronics profits (+100.9%), both January–October, point the other way."),
                ("Without chips and cars, exports still grow, but on prices and AI.", "November exports excluding chips and cars rose 41.4%; also excluding computers (SSDs) and petroleum products, 20.9% (CSAI arithmetic). The Korea Institute for Industrial Economics and Trade sees growth in exports excluding chips falling from 19.7% in 2026 to 1.5% in 2027."),
                ("The risks are concentrated in one place.", "Products (chips 51.8%), companies (top ten 60.9%), markets (China 25.2%, US 21.6%) and dates overlap. The US–China truce ends on 10 January 2027; China said on 17 December that it would be extended, without giving a period. On 21 December the US Congress passed a bill on chip export controls against China, which awaits the president's signature."),
            ],
            "zh": [
                ("出口增量的75%来自半导体。", "11月出口1,216.4亿美元（同比+100.2%），其中半导体629.8亿美元（+264.9%，占51.8%）。608.9亿美元的增量中，457.2亿美元来自半导体（CSAI测算）。"),
                ("对华出口的激增由半导体造就。", "11月对华出口306.2亿美元（+154.3%）。按有分品类统计的11月1日至25日计算，剔除半导体的对华出口增长19.1%，低于同期剔除半导体的整体出口（+31.9%，CSAI测算）。"),
                ("中国的居民部门与房地产仍在下行。", "11月社会消费品零售总额增长0.5%，1至11月房地产开发投资下降22.1%，1至11月居民贷款净减少1.8万亿元。1至10月服务零售额（+4.9%）与电子行业利润（+100.9%）则方向相反。"),
                ("剔除半导体和汽车后金额仍在增长，但推动力是价格与AI。", "11月剔除半导体和汽车的出口增长41.4%，再剔除计算机（SSD）和石油制品则为20.9%（CSAI测算）。韩国产业研究院预计，剔除半导体的出口增速将从2026年的19.7%降至2027年的1.5%。"),
                ("风险集中在一处。", "品类（半导体51.8%）、企业（前十大企业60.9%）、市场（中国25.2%、美国21.6%）与日期相互重叠。中美休战将于2027年1月10日到期，中方12月17日表示将再次延长，但未公布期限。美国国会12月21日通过对华半导体出口管制法案，仅待总统签署。"),
            ],
        },
    },
}


def parse(path):
    """원고(md)를 블록 목록으로 읽는다: h · p · q · cap · src · ul · ol · box · table."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    out, i = [], 0

    def cells(s):
        return [c.strip() for c in s.strip().strip("|").split("|")]

    while i < len(lines):
        ln, s = lines[i], lines[i].strip()
        if not s:
            i += 1
            continue
        m = re.match(r"(#+) \**(.*?)\**$", s)
        if m:
            out.append(("h", len(m[1]), m[2]))
            i += 1
            continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                r = lines[i].strip()
                if r.replace("|", "").strip() and not re.fullmatch(r"[|\s:\-]+", r):
                    rows.append(cells(r))
                i += 1
            if len(rows[0]) == 1:
                out += [("box", r[0]) for r in rows]
            else:
                out.append(("table", rows[0], rows[1:]))
            continue
        if s.startswith(">"):
            out.append(("q", s.lstrip("> ")))
            i += 1
            continue
        for kind, rx in (("ul", r"\s*- (.*)"), ("ol", r"\s*\d+\.\s+(.*)")):
            if re.match(rx, ln):
                items = []
                while i < len(lines) and re.match(rx, lines[i]):
                    items.append(re.match(rx, lines[i])[1].strip())
                    i += 1
                out.append((kind, items))
                break
        else:
            kind = "cap" if re.match(r"표 \d+\. ", s) else "src" if re.match(r"(출처|주|근거): ", s) else "p"
            out.append((kind, s))
            i += 1
    return out


def inline(s):
    """안전하게 바꾼 뒤 **굵게** 만 살린다."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", e(s)).replace("&quot;", '"').replace("&#x27;", "'")


NUM = re.compile(r"^[+\-−약 ]*[\d,.]+ ?(%|배|조|억)?( ?\([^)]{0,12}\))?$|^[-–]?$")


def table(head, rows):
    num = [i > 0 and all(NUM.match(r[i]) for r in rows) for i in range(len(head))]
    def row(cs, tag):
        return "<tr>" + "".join(f'<{tag}{" class=n" if num[i] else ""}>{inline(c)}</{tag}>' for i, c in enumerate(cs)) + "</tr>"
    return (f'<div class="rp-tbl" tabindex="0"><table class="c{min(len(head), 6)}"><thead>{row(head, "th")}</thead><tbody>'
            + "".join(row(r, "td") for r in rows) + "</tbody></table></div>")


def sources(path):
    items = []
    with open(path, encoding="utf-8") as f:
        for ln in f:
            m = re.match(r"(\d+)\. \[(.*)\]\((https?://\S+)\)\s*$", ln)
            if m:
                items.append(f'<li><a href="{e(m[3])}" target="_blank" rel="noopener">{e(m[2])}</a></li>')
    return (f'<details class="rp-src"><summary>출처 목록 {len(items)}건 펼치기</summary><ol>' + "".join(items) + "</ol></details>")


def body_ko(did, title):
    out, toc, n = [], [], 0
    blocks = parse(os.path.join(HERE, did + ".md"))
    for b in blocks:
        k = b[0]
        if k == "h" and b[1] == 2:
            n += 1
            toc.append((f"s{n}", b[2]))
            reg(f"{title}: {b[2]}", "", P(did, f"s{n}"), "Deep Dive")
            out.append(f'<h2 id="s{n}">{inline(b[2])}</h2>')
        elif k == "h":
            out.append(f"<h3>{inline(b[2])}</h3>")
        elif k == "p":
            out.append(f"<p>{inline(b[1])}</p>")
        elif k == "q":
            out.append(f'<blockquote class="rp-q">{inline(b[1])}</blockquote>')
        elif k == "box":
            out.append(f'<aside class="{"rp-q" if "견해" in b[1][:20] else "rp-box"}">{inline(b[1])}</aside>')
        elif k in ("cap", "src"):
            out.append(f'<p class="rp-{k}">{inline(b[1])}</p>')
        elif k in ("ul", "ol"):
            out.append(f"<{k}>" + "".join(f"<li>{inline(x)}</li>" for x in b[1]) + f"</{k}>")
        elif k == "table":
            out.append(table(b[1], b[2]))
    nav = '<nav class="rp-toc" aria-label="차례"><b>차례</b><ol>' + "".join(f'<li><a href="#{a}">{inline(t)}</a></li>' for a, t in toc) + "</ol></nav>"
    return nav + '<article class="report">' + "".join(out) + sources(os.path.join(HERE, did + "-sources.md"))


def body_tr(d):
    pts = "".join(f"<li><b>{e(h)}</b> {e(t)}</li>" for h, t in d["points"][C.lang])
    note = L("", "The full report is in Korean. The five key points below are a translation.", "报告全文为韩文。以下为五点摘要的译文。")
    return (f'<article class="report"><p class="note">{note}</p><h2>{L("", "Five key points", "五点摘要")}</h2><ol>{pts}</ol>'
            f'<div class="sec-foot"><a class="btn btn-navy" href="../{C.slug}.html">{L("", "Read the full report in Korean", "阅读韩文全文")}</a></div>')


def deepdive_page(did):
    def render():
        C.slug = did
        d = DEEP[did]
        title, lede = L(*d["title"]), L(*d["lede"])
        b = page_hero(did, "DEEP DIVE", e(title), e(lede), subs=[])
        meta = f'<p class="rp-meta">{e(L(*d["date"]))}<span>{e(d["docno"])}</span></p>'
        main = body_ko(did, title) if C.lang == "ko" else body_tr(d)
        legal = L("이 문서는 정보 제공용이며, 금융투자상품의 매매 권유나 투자 자문이 아닙니다. 서면 동의 없이 복제·배포할 수 없습니다.",
                  "This document is prepared by China Securities Administration Institute Co., Ltd. (CSAI) for information only. It is not investment advice or a solicitation to buy or sell any financial product. Not for redistribution.",
                  "本文件仅供参考，不构成金融投资产品的买卖建议或投资咨询。未经书面同意，不得复制或传播。")
        b += (f'<section class="sec"><div class="wrap rp-wrap">{meta}{main}<p class="note rp-legal">{legal}</p></article>'
              f'<div class="sec-foot">{btn(L("심층보고 목록", "All deep dives", "深度报告目录"), P("focus", "deepdive"), "navy")}</div></div></section>')
        return page(did, title, lede, b, "focus")
    return render
