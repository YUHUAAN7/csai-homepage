# -*- coding: utf-8 -*-
"""메뉴별 누적 자료(아카이브). 새 항목은 목록에 **추가만** 하고, 지난 항목은 지우거나 덮어쓰지 않는다.

- 목록 안의 순서는 상관없다. 빌드할 때 날짜(date)가 늦은 것부터 자동으로 정렬된다.
- 날짜는 "2026-11-15"(일까지) 또는 "2026-11"(월까지)로 적는다. 화면에는 2026.11.15 / 2026.11 로 나온다.
  기간처럼 날짜로 적기 어려우면 date 에 정렬용 날짜를 넣고 label 에 보일 글자를 넣는다.
- 글은 {"ko": …, "en": …, "zh": …} 로 적는다. en·zh 를 비우면 한국어가 그대로 나온다.
- 글자는 그대로 적는다(HTML 태그를 쓰지 않는다). 빌드할 때 자동으로 안전하게 바뀐다.
- 링크 "link" 는 사이트 안이면 ["페이지", "앵커"] (예: ["focus", "flash-2026-11"]), 밖이면 "https://…".
- 모든 항목은 각 메뉴 화면과 뉴스·자료 > 전체 아카이브(archive.html)에 함께 쌓인다.
- 열흘 노트는 src/tenday.py, 영상 해설은 src/episodes.py 에 따로 있고, 아카이브에도 자동으로 들어간다.

    python3 src/build.py
"""

# ── 월간 「중국경제포커스」 (거시경제연구소) ─────────────────────────
# 매월 발행 후 한 항목 추가. date 는 실제 발행일(일까지)로 적는다 — 목록에 "발행일"로 나온다. pdf 를 비우면 고정 규칙 https://chinamacro.kr/issues/YYYY-MM.pdf 를 쓴다.
#   {"id": "2026-12", "no": 3, "date": "2026-12-08", "title": {…}, "points": {"ko": [..]}, "pdf": "", "web": ""}
#   title·points 는 없으면 생략(제목 대신 '2026년 12월호'로 나온다). 가장 최근 호가 '최신호' 카드에 나온다.
MONTHLY = [
    {"id": "2026-11", "no": 2, "date": "2026-11-24"},
    {"id": "2026-10", "no": 1, "date": "2026-10-06", "label_note": {"ko": "창간호", "en": "First issue", "zh": "创刊号"}},
]

# ── 심층보고 (거시경제연구소, 분기) ──────────────────────────────────
DEEPDIVE = [
    {
        # 전문 페이지: src/deepdive_page.py (원고 src/deepdive/deepdive-02.md)
        "id": "deepdive-02", "no": 2, "date": "2026-12-23", "link": ["deepdive-02", ""],
        "title": {"ko": "반도체 호황을 걷어낸 한국 수출의 진짜 모습", "en": "What Korea's exports look like once the chip boom is stripped out", "zh": "剔除半导体热潮后韩国出口的真实面貌"},
        "note": {"ko": "11월 수출 증가액의 4분의 3이 반도체입니다. 반도체와 자동차를 걷어낸 산업별 모습, 중국과의 경쟁, 공급망, 지정학 위험을 살폈습니다. 전문을 무료로 공개합니다.", "en": "Three-quarters of November's export gain was chips. What is left without chips and cars, competition with China, supply chains and geopolitical exposure. Full text open to all in Korean, with key points in English.", "zh": "11月出口增量的四分之三来自半导体。本报告考察剔除半导体与汽车后的各产业、与中国的竞争、供应链与地缘政治风险。韩文全文免费公开，附中文要点。"},
    },
    {
        "id": "deepdive-01", "no": 1, "date": "2026-11",
        "title": {"ko": "반도체·DRAM 공급망", "en": "Semiconductor and DRAM supply chain", "zh": "半导体与DRAM供应链"},
        "note": {"ko": "전문은 문의로 제공합니다.", "en": "Full report available on inquiry.", "zh": "全文可通过咨询获取。"},
        "inquiry": True,
    },
]

# 다음 심층보고 안내(발행되면 DEEPDIVE 에 항목을 추가하고 이 문구를 다음 호로 바꾼다. 비우면 안내 상자를 숨긴다)
DEEPDIVE_NEXT = {
    "ko": "미래 금융(디지털 위안화·토큰증권·탄소시장)도 심층보고 주제로 다룹니다.",
    "en": "Future finance (the digital yuan, tokenised securities and carbon markets) is also among our in-depth topics.",
    "zh": "未来金融（数字人民币、代币化证券、碳市场）也是深度报告的主题。",
}

# ── CSAI 연구보고서 (연구·분석 > 연구보고서) ─────────────────────────
REPORTS = [
    {
        "id": "report-supply-chain-01", "date": "2026-11-03",
        "series": "CSAI GLOBAL SUPPLY CHAIN FOCUS · No. 01",
        "title": {"ko": "반도체 공급망 대전환 2026", "en": "The Great Semiconductor Supply-chain Shift 2026", "zh": "半导体供应链大转变 2026"},
        "subtitle": {"ko": "미중 갈등이 다시 그리는 반도체 지도와 한국의 선택", "en": "The chip map redrawn by US–China rivalry, and Korea's choices", "zh": "美中博弈重绘的半导体版图与韩国的选择"},
        "summary": {
            "ko": "반도체 공급망은 하나의 세계 사슬에서 관리된 두 개의 사슬로 갈라지고 있습니다. 한국은 가장 대체하기 어려운 메모리를 쥐고 있지만 설계 소프트웨어, 장비, 소재는 남에게 기대고 있습니다. 누가 병목을 쥐고 누가 밀려나는지, 한국은 무엇을 해야 하는지를 공개 자료 16건으로 정리했습니다.",
            "en": "The semiconductor supply chain is splitting from one global chain into two managed chains. Korea holds memory, the hardest link to replace, but relies on others for design software, equipment and materials. Drawing on 16 public sources, the report sets out who holds the chokepoints, who is pushed aside, and what Korea should do.",
            "zh": "半导体供应链正从一条全球链条分裂为两条受管理的链条。韩国握有最难替代的存储芯片，但在设计软件、设备和材料上依赖他人。报告依据16份公开资料，梳理谁掌握瓶颈、谁被挤出，以及韩国该怎么做。",
        },
        "toc": {
            "ko": "차례: 공급망 지도 · 병목과 집중도 · 단계별 경쟁력 · 미중 갈등이 바꾸는 사슬 · 승자와 패자 · 2027~2030 시나리오 · 한국의 위기와 기회 · 지켜볼 신호",
            "en": "Contents: supply-chain map · chokepoints and concentration · competitiveness by stage · how US–China rivalry changes the chain · winners and losers · 2027–2030 scenarios · risks and opportunities for Korea · signals to watch",
            "zh": "目录：供应链地图 · 瓶颈与集中度 · 各环节竞争力 · 美中博弈如何改变链条 · 赢家与输家 · 2027~2030情景 · 韩国的危机与机遇 · 值得关注的信号",
        },
        "meta": {"ko": "작성 기준일 2026년 11월 3일 · 15쪽", "en": "As of 3 November 2026 · 15 pages", "zh": "编写基准日：2026年11月3日 · 15页"},
        "inquiry": True,
    },
]

# ── 칼럼·기고·외부 보고서 (연구·분석 > 연구보고서·기고) ───────────────
# kind: "col"(칼럼) · "rep"(연구보고서) · "pub"(정기간행물). title 은 {"ko": 원문, "en": 번역, "zh": 번역}. 한국어 원문 글이므로 en·zh 화면에는 '· 韩文/in Korean'이 붙는다.
# featured: 1, 2, 3 … 을 붙인 글은 신뢰를 가장 잘 보여 주는 대표 업적으로 맨 위에 그 순서대로 놓이고 「대표」 표시가 붙는다.
# 그다음 '연재 중' 줄, 나머지는 최신순.
WRITINGS_ONGOING = {  # 맨 위에 고정되는 '연재 중' 줄
    "kind": "col", "link": "NAEIL_SEARCH", "title": {"ko": "내일신문 「금요논단」", "en": "Naeil Shinmun, Friday column", "zh": "《明日新闻》周五专栏"},
    "source": {"ko": "현재 연재하고 있는 칼럼입니다. 제목을 누르면 최근 글을 모아 볼 수 있습니다.", "en": "The column currently running. The title opens a search of the latest pieces.", "zh": "目前正在连载的专栏，点击标题可查看最新文章。"},
}
_NAEIL = {"ko": "내일신문 「금요논단」", "en": "Naeil Shinmun, Friday column", "zh": "《明日新闻》周五专栏"}
_AJU = {"ko": "아주경제 「안유화 칼럼」", "en": "Aju Business Daily", "zh": "亚洲经济"}
WRITINGS = [
    {"kind": "col", "date": "2024-09", "link": "https://m.naeil.com/news/read/522358", "title": {"ko": "중국이 대만문제에 그토록 민감해하는 이유", "en": "Why China is so sensitive about Taiwan", "zh": "中国为何对台湾问题如此敏感"}, "source": _NAEIL},
    {"kind": "col", "date": "2024-05", "link": "https://m.naeil.com/news/read/511341", "title": {"ko": "미국이 금리를 내리지 않는 진짜 이유", "en": "The real reason the US is not cutting rates", "zh": "美国不降息的真正原因"}, "source": _NAEIL},
    {"kind": "col", "date": "2020-09", "link": "https://www.ajunews.com/view/20200923095335019", "title": {"ko": "미·중 충돌 격화 속에 속도 내는 위안화 국제화", "en": "RMB internationalisation speeds up as US–China conflict intensifies", "zh": "美中冲突加剧之下加速推进的人民币国际化"}, "source": _AJU},
    {"kind": "col", "date": "2020-02", "link": "https://www.ajunews.com/view/20200213143112344", "title": {"ko": "코로나19 확산 사태가 세계경제에 미치는 영향", "en": "How the spread of COVID-19 affects the world economy", "zh": "新冠疫情扩散对世界经济的影响"}, "source": _AJU},
    {"kind": "col", "date": "2019-12", "link": "https://www.ajunews.com/view/20191210100650279", "title": {"ko": "中 인민은행이 금융안정보고서를 통해 시장에 경보를 울린 이유", "en": "Why the PBoC sounded an alarm in its Financial Stability Report", "zh": "中国人民银行为何通过《金融稳定报告》向市场发出警报"}, "source": _AJU},
    {"kind": "col", "date": "2016-04", "link": "https://m.seoul.co.kr/news/2016/04/28/20160428030007", "title": {"ko": "중국 부채위기를 어떻게 봐야 하나", "en": "How to read China's debt crisis", "zh": "如何看待中国债务危机"}, "source": {"ko": "서울신문 「열린세상」", "en": "Seoul Shinmun", "zh": "首尔新闻"}},
    {"kind": "rep", "date": "2012-11", "featured": 2, "link": "https://www.kcmi.re.kr/report/report_view?report_no=259", "title": {"ko": "위안화의 역외 사용 확대와 한국의 대응", "en": "The growing offshore use of the RMB and how Korea should respond", "zh": "人民币境外使用的扩大与韩国的应对"},
     "source": {"ko": "자본시장연구원 이슈&정책 12-05", "en": "Korea Capital Market Institute, Issue & Policy 12-05", "zh": "韩国资本市场研究院 Issue & Policy 12-05"}},
    {"kind": "rep", "date": "2011-12", "featured": 3, "link": "https://www.kcmi.re.kr/report/report_view?report_no=248", "title": {"ko": "중국 주식시장 특성과 외국기업의 활용방안", "en": "Features of China's stock market and how foreign firms can use it", "zh": "中国股票市场的特点与外国企业的利用方案"},
     "source": {"ko": "자본시장연구원 연구보고서", "en": "Korea Capital Market Institute research report", "zh": "韩国资本市场研究院研究报告"}},
    {"kind": "pub", "date": "2015-12", "featured": 1, "label": "2008–2015", "link": "https://www.kcmi.re.kr/publications/pub_end2_view?syear=2013&zcd=002001006&zno=860&cno=2845", "title": {"ko": "중국금융시장포커스", "en": "China Financial Market Focus", "zh": "《中国金融市场聚焦》"},
     "source": {"ko": "자본시장연구원 정기간행물 · 창간 및 책임편집 · 예: 2013 여름호 「중국의 그림자금융에 따른 위기와 기회」",
                "en": "Korea Capital Market Institute periodical · founder and editor · e.g. Summer 2013, on the risks and opportunities of China's shadow banking",
                "zh": "韩国资本市场研究院期刊 · 创办并任责任编辑 · 例：2013年夏季号《中国影子银行带来的危机与机遇》"},
     "more": ["https://www.kcmi.re.kr/community/search_basic?topkey=%EC%95%88%EC%9C%A0%ED%99%94",
              {"ko": "자본시장연구원에서 안유화 발간물 전체 보기", "en": "All of An Yuhua's KCMI publications", "zh": "查看安玉花在该研究院的全部出版物"}]},
]

# ── 판단 기록 · 공개 성적표 (연구소장's Insight) ──────────────────────
# 판단을 낸 날 한 항목 추가. 점검일이 지나 결과가 나오면 그 항목의 status 와 result 만 채운다(판단 문장은 고치지 않는다).
# status: "open"(점검 대기) · "hit"(맞음) · "miss"(빗나감) · "withdrawn"(거둠) · "partial"(일부 맞음)
JUDGMENTS = [
    {
        "id": "j-2026-12-21", "date": "2026-12-21",
        # 2026-12-21 원장 승인("넣어주세요"): 열흘 노트 12월 1~20일 호에 실은 판단을 고치지 않고 옮겼다.
        "text": {"ko": "12월에도 대중 수출 증가는 중국 내수 회복이 아니라 반도체가 이끌고 있으며, 반도체를 뺀 대중 수출은 반도체를 뺀 전체 수출보다 느리게 는다.", "en": "In December, too, the rise in Korea's exports to China is led by chips, not by a recovery in Chinese domestic demand, and exports to China excluding chips are growing more slowly than total exports excluding chips.", "zh": "12月韩国对华出口的增长同样由半导体带动，而不是中国内需回暖；剔除半导体的对华出口增速低于剔除半导体的整体出口。"},
        "evidence": {"ko": "12월 1~20일에 늘어난 수출 약 359억 달러 가운데 약 77%가 반도체다. 11~20일에는 대미 수출(약 133%)이 대중 수출(약 123%)보다 빨리 늘었다. 11월 1~25일에는 반도체를 뺀 대중 수출이 19.1% 늘어 반도체를 뺀 전체 수출(31.9%)보다 느렸다(모두 CSAI 계산). 20일 통계에는 나라별 품목 내역이 없어 12월분은 아직 직접 재지 못했다.", "en": "Of the gain of about $35.9bn in exports in 1–20 December, about 77% was chips. In 11–20 December, exports to the US (about 133%) grew faster than exports to China (about 123%). In 1–25 November, exports to China excluding chips rose 19.1%, more slowly than total exports excluding chips (31.9%) (all CSAI arithmetic). The 20-day release has no product breakdown by country, so December has not yet been measured directly.", "zh": "12月1日至20日约359亿美元的出口增量中，约77%来自半导体。11日至20日，对美出口（约133%）的增速快于对华出口（约123%）。11月1日至25日，剔除半导体的对华出口增长19.1%，低于剔除半导体的整体出口（31.9%）（均为CSAI测算）。二十日统计没有分国别的品类明细，12月的数据尚未直接测算。"},
        "invalid": {"ko": "2027년 1월 1일 무렵 나오는 산업통상부 12월 수출입 동향에서, 나라별 품목 통계가 나오는 1~25일 기준으로 반도체를 뺀 대중 수출 증가율이 반도체를 뺀 전체 수출 증가율보다 높으면 이 판단을 거둔다.", "en": "We withdraw this judgment if the trade ministry's December figures, due around 1 January 2027, show exports to China excluding chips growing faster than total exports excluding chips over 1–25 December, the days for which product figures by country are published.", "zh": "若2027年1月1日前后公布的产业通商部12月进出口动向显示，按有分国别品类统计的1日至25日计算，剔除半导体的对华出口增速高于剔除半导体的整体出口，则撤回这一判断。"},
        "review": {"ko": "2027년 1월 1일 무렵 산업통상부 12월 수출입 동향 발표 뒤", "en": "After the trade ministry's December figures, due around 1 January 2027", "zh": "2027年1月1日前后产业通商部12月进出口动向发布之后"},
        "link": ["focus", "note-2026-12-20"],
        "status": "open",
    },
    {
        "id": "j-2026-12-01", "date": "2026-12-01",
        "text": {"ko": "11월 대중 수출이 처음 300억 달러를 넘은 것은 중국 내수 회복이 아니라 반도체 때문이며, 반도체를 뺀 대중 수출은 반도체를 뺀 전체 수출보다 느리게 늘었다.", "en": "Korea's exports to China passed $30bn for the first time in November because of chips, not because Chinese domestic demand recovered, and exports to China excluding chips grew more slowly than total exports excluding chips.", "zh": "11月韩国对华出口首次突破300亿美元，靠的是半导体，而不是中国内需回暖；剔除半导体的对华出口增速低于剔除半导体的整体出口。"},
        "evidence": {"ko": "11월 대중 수출 306.2억 달러(+154.3%) 가운데 1~25일 대중 반도체 수출만 183억 달러(+352%)로, 적어도 약 60%가 반도체다(CSAI 계산). 반도체를 뺀 전체 수출은 약 35% 늘었고, 반도체를 뺀 대중 수출은 어림 약 24%다(CSAI 계산, 확정 전).", "en": "Of November's $30.62bn in exports to China (+154.3%), chip exports in 1–25 November alone were $18.3bn (+352%), so at least about 60% is chips (CSAI arithmetic). Total exports excluding chips rose about 35%; exports to China excluding chips rose roughly 24% (CSAI arithmetic, not yet confirmed).", "zh": "11月对华出口306.2亿美元（+154.3%）中，仅1日至25日的对华半导体出口就达183亿美元（+352%），至少约60%是半导体（CSAI测算）。剔除半导体的整体出口增长约35%，剔除半导体的对华出口估算约24%（CSAI测算，尚未确认）。"},
        "invalid": {"ko": "12월 15일 무렵 나오는 관세청 11월 확정 통계에서 반도체를 뺀 대중 수출 증가율이 반도체를 뺀 전체 수출 증가율보다 높으면 이 판단을 거둔다.", "en": "We withdraw this judgment if the final customs data for November, due around 15 December, show exports to China excluding chips growing faster than total exports excluding chips.", "zh": "若12月15日前后公布的关税厅11月确定统计显示，剔除半导体的对华出口增速高于剔除半导体的整体出口，则撤回这一判断。"},
        "review": {"ko": "2026년 12월 15일 무렵 관세청 11월 확정 통계 발표 뒤", "en": "After the final customs data for November, due around 15 December 2026", "zh": "2026年12月15日前后关税厅11月确定统计发布之后"},
        "link": ["focus", "note-2026-11-30"],
        "status": "hit",
        # 2026-12-18 원장 확정("두 판단 모두 확정"): 11월 1~25일 실측 기준. 판단 문장은 고치지 않았다.
        "result": {
            "ko": "확정: 맞음. 관세청 확정 통계(12월 15일)에서 11월 대중 수출은 154.2%, 전체 수출은 100.3%, 반도체 수출은 262.2% 늘었습니다. 산업통상부 발표 원문으로 잰 11월 1~25일에는 대중 수출 증가액의 92.5%가 반도체였고, 반도체를 뺀 대중 수출은 19.1% 늘어 같은 기간 반도체를 뺀 전체 수출(31.9%)보다 느렸습니다(CSAI 계산). 확정 통계의 공개 자료에는 나라별 품목 금액이 없어 월 전체의 품목별 확정값은 확인하지 못했고, 1~25일 실측을 기준으로 확정했습니다.",
            "en": "Confirmed: correct. In the final customs data (15 December), November exports to China rose 154.2%, total exports 100.3% and chip exports 262.2%. Measured from the trade ministry's release for 1–25 November, chips made up 92.5% of the increase in exports to China, and exports to China excluding chips rose 19.1%, more slowly than total exports excluding chips over the same days (31.9%; CSAI arithmetic). The public release of the final data gives no product figures by country, so we could not check the final full-month figure by product; the judgment is confirmed on the 1–25 November measurement.",
            "zh": "确定：判断成立。关税厅确定统计（12月15日）显示，11月对华出口增长154.2%，出口总额增长100.3%，半导体出口增长262.2%。依据产业通商部发布的原始数据测算，11月1日至25日对华出口增量的92.5%来自半导体，剔除半导体的对华出口增长19.1%，低于同期剔除半导体的整体出口（31.9%，CSAI测算）。确定统计的公开资料没有分国别的品类金额，未能核实全月分品类的确定值，本次以1日至25日的实测为准确定。",
        },
        "reviewed": "2026-12-18",
    },
    {
        "id": "j-2026-11-15", "date": "2026-11-15",
        "text": {"ko": "11월 초 대중 수출 급증은 중국 내수 회복이 아니라 반도체 가격 효과가 이끈 것이다.", "en": "The surge in Korea's exports to China in early November was driven by chip prices, not by a recovery in Chinese domestic demand.", "zh": "11月初韩国对华出口激增，是半导体价格效应带动的，而不是中国内需回暖。"},
        "evidence": {"ko": "11월 1~10일 반도체 수출 증가율(331.2%)이 대중 수출 증가율(148%)을 크게 웃돈다.", "en": "In 1–10 November, chip export growth (331.2%) far exceeded growth in exports to China (148%).", "zh": "11月1至10日，半导体出口增速（331.2%）远高于对华出口增速（148%）。"},
        "invalid": {"ko": "12월 1일 월간 통계에서 반도체를 뺀 대중 수출이 반도체를 뺀 전체 수출보다 빠르게 늘면 이 판단을 거둔다.", "en": "We withdraw this judgment if the monthly data on 1 December show exports to China excluding chips growing faster than total exports excluding chips.", "zh": "若12月1日的月度统计显示剔除半导体的对华出口增速快于剔除半导体的整体出口，则撤回这一判断。"},
        "review": {"ko": "2026년 12월 1일 통계 발표 뒤", "en": "After the data release on 1 December 2026", "zh": "2026年12月1日统计发布之后"},
        "link": ["focus", "flash-2026-11"],
        "status": "hit",
        # 2026-12-04 원장 결정: 관세청 11월 확정 통계(12월 15일 무렵)를 본 뒤 확정한다.
        # 2026-12-18 원장 확정("두 판단 모두 확정"): 11월 1~25일 실측 기준. 판단 문장은 고치지 않았다.
        "result": {
            "ko": "확정: 맞음. 무효화 조건에 해당하지 않았습니다. 산업통상부 발표 원문으로 잰 11월 1~25일에 반도체를 뺀 대중 수출은 19.1% 늘어, 같은 기간 반도체를 뺀 전체 수출(31.9%)보다 느렸습니다(CSAI 계산). 중국의 11월 소매판매는 0.5% 느는 데 그쳤습니다. 다만 가격만의 효과는 아니었습니다. 한국은행 통계로 11월 수출물량도 45.0% 늘었습니다. 관세청 확정 통계(12월 15일)의 공개 자료에는 나라별 품목 금액이 없어, 월 전체의 품목별 확정값은 확인하지 못했습니다.",
            "en": "Confirmed: correct. The invalidation condition was not met. Measured from the trade ministry's release for 1–25 November, exports to China excluding chips rose 19.1%, more slowly than total exports excluding chips over the same days (31.9%; CSAI arithmetic). China's retail sales rose only 0.5% in November. It was not a price effect alone, however: the Bank of Korea's export volume index also rose 45.0% in November. The public release of the final customs data (15 December) gives no product figures by country, so we could not check the final full-month figure by product.",
            "zh": "确定：判断成立。失效条件未被触发。依据产业通商部发布的原始数据测算，11月1日至25日剔除半导体的对华出口增长19.1%，低于同期剔除半导体的整体出口（31.9%，CSAI测算）。中国11月社会消费品零售总额仅增长0.5%。不过这并非单纯的价格效应：韩国银行统计显示，11月出口数量指数也上升45.0%。关税厅确定统计（12月15日）的公开资料没有分国别的品类金额，因此未能核实全月分品类的确定值。",
        },
        "reviewed": "2026-12-18",
    },
]

# ── 연구원 소식 (뉴스·자료) ───────────────────────────────────────────
NOTICES = [
    {"date": "2026-12-23", "title": {"ko": "심층보고 No.2 「반도체 호황을 걷어낸 한국 수출의 진짜 모습」 발행", "en": "Deep Dive No. 2 published: What Korea's Exports Look Like Once the Chip Boom Is Stripped Out", "zh": "深度报告第2号《剔除半导体热潮后韩国出口的真实面貌》发布"}, "link": ["deepdive-02", ""]},
    {"date": "2026-11-18", "title": {"ko": "「부의 곡선」 출간 기념 무료 강연 & 저자 사인회 (11월 22일, 건국대)", "en": "Free talk and book signing for The Curve of Wealth (22 Nov, Konkuk University)", "zh": "《财富曲线》出版纪念免费讲座与签售会（11月22日，建国大学）"}},
    {"date": "2026-12-04", "title": {"ko": "「더 플로 2027 세계경제 전망」 세미나 참석 신청 안내 (12월 31일, 일지아트홀 · 유튜브 생중계)", "en": "Registration open: The Flow 2027 World Economic Outlook seminar (31 Dec, Ilji Art Hall and YouTube live)", "zh": "The Flow 2027 世界经济展望研讨会开始报名（12月31日，Ilji Art Hall · YouTube直播）"}, "link": ["news", "event-2026-12-31"]},
    {"date": "2026-12-18", "title": {"ko": "연례 중국 전망 포럼은 2027년부터 엽니다. 올해 전망은 12월 31일 「더 플로 2027」 세미나에서 다룹니다", "en": "The annual China outlook forum will be held from 2027; this year's outlook is covered at The Flow 2027 seminar on 31 December", "zh": "年度中国展望论坛自2027年起举办；今年的展望并入12月31日的 The Flow 2027 研讨会"}, "link": ["news", "event-2026-12-31"]},
    {"date": "2026-11-15", "title": {"ko": "홈페이지 개편, 원장 인사말과 조직도 공개", "en": "Website relaunched; President's greeting and organisation chart published", "zh": "网站改版，发布院长致辞与组织架构图"}, "link": ["about", "greeting"]},
    {"date": "2026-11-15", "title": {"ko": "「열흘 노트」 첫 호 발행 (한국 수출로 읽는 중국)", "en": "First Ten-Day Note published: China through Korean Exports", "zh": "《旬报》首期发布（从韩国出口看中国）"}, "link": ["focus", "flash-2026-11"]},
    {"date": "2026-11", "title": {"ko": "연구보고서 「반도체 공급망 대전환 2026」 발간", "en": "Research report published: The Great Semiconductor Supply-chain Shift 2026", "zh": "研究报告《半导体供应链大转变 2026》发布"}, "link": ["research", "report-supply-chain-01"]},
]

# ── 행사 일정 (글로벌 협력 > 포럼·행사) ─────────────────────────────
# 날짜가 지난 행사는 지우지 않아도 빌드할 때 자동으로 '지난 행사'로 옮겨진다.
# 끝난 뒤 후기·자료가 있으면 "result": {…}, "link": … 를 채운다. home=True 는 첫 화면에도 보일 행사.
EVENTS = [
    {"date": "2026-11-22", "home": True, "title": {"ko": "「부의 곡선」 출간 기념 무료 강연 & 저자 사인회 (서울 건국대)", "en": "Free talk and book signing: The Curve of Wealth (Konkuk University, Seoul)", "zh": "《财富曲线》出版纪念免费讲座与签售会（首尔建国大学）"}},
    {"date": "2026-12-31", "home": True, "title": {"ko": "「더 플로 2027 세계경제 전망」 세미나 (서울 일지아트홀 · 유튜브 생중계, 19:45)", "en": "The Flow 2027: World Economic Outlook seminar (Ilji Art Hall, Seoul, and YouTube live, 19:45)", "zh": "The Flow 2027 世界经济展望研讨会（首尔 Ilji Art Hall · YouTube直播，19:45）"}, "link": ["news", "event-2026-12-31"]},
    {"date": "2026-12-31", "label": "2026.12", "title": {"ko": "영문 분기 노트 「Korea Sensor」 첫 호", "en": "First issue of the English quarterly note Korea Sensor", "zh": "英文季度简报 Korea Sensor 首期"}},
    {"date": "2027-12-31", "label": "2027", "title": {"ko": "연례 중국 전망 포럼 (2027년부터 개최)", "en": "Annual China outlook forum (to be held from 2027)", "zh": "年度中国展望论坛（自2027年起举办）"}},
    {"date": "2027-01-15", "home": True, "title": {"ko": "CEO China Roundtable 첫 회 (분기 1회, 초청형)", "en": "CEO China Roundtable: first session (quarterly, by invitation)", "zh": "CEO China Roundtable 首期（每季度一次，邀请制）"}},
    {"date": "2027-03-31", "label": "2027 1Q", "title": {"ko": "중국 학자 특별기고 첫 편", "en": "First special contribution from a Chinese scholar", "zh": "中国学者特约稿首篇"}},
]
