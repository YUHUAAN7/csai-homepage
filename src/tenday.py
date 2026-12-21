# -*- coding: utf-8 -*-
"""「열흘 노트」 목록. 한국 무역 통계가 나오는 날(매월 1일·11일·21일 무렵)마다 한 편.

- 새 호를 TENDAY 맨 위에 추가하고, NEXT_ISSUE(안내 상자의 '다음 호' 문구)를 고친 뒤
  `python3 src/build.py` 를 실행한다. 최신 호는 펼쳐서, 지난 호는 접어서 보인다.
- 열흘 노트는 무료 공개물이라 전문을 넣는다. 원장이 "올려 주세요"라고 승인한 원고만 넣는다.
- 글은 한국어(ko)·영어(en)·중국어(zh) 세 가지를 함께 넣는다. en·zh 를 비우면 그 언어 화면에 한국어가 나온다.
- 글자는 그대로 적는다(HTML 태그를 쓰지 않는다). 빌드할 때 자동으로 안전하게 바뀐다.
- 투자 권유로 읽힐 표현(종목·코인 매수·매도, 목표가)은 쓰지 않는다.

항목 형식 (ko/en/zh 가 있는 칸은 {"ko": …, "en": …, "zh": …}):
    {
        "id": "2026-11-20",        # 통계 대상 기간의 마지막 날. 1~10일 → -10, 1~20일 → -20, 월간 → 그달 말일.
                                   # 글 주소는 focus.html#note-2026-11-20
        "anchor": "…",             # 예전 주소를 지켜야 할 때만 쓴다. 보통은 넣지 않는다.
        "asof": "2026-11-23",      # 기준일(글을 쓴 날)
        "period": {…},             # "2026년 11월 1~20일 통계"
        "title": {…},              # 제목 한 줄
        "basis": {…},              # "기준일 2026년 11월 23일 · 관세청 11월 1~20일 수출입 현황(11월 23일 발표)"
        "points": {"ko": [..], …}, # 핵심 요지 (3개 안팎)
        "numbers": {…},            # 숫자 (4~5개. 직접 계산한 값은 "CSAI 계산"이라고 밝힌다)
        "reading": {…},            # 읽는 법 (2~3개)
        "korea": {…},              # 한국 시사점 (2개 안팎)
        "judgment": {"text": {…}, "invalid": {…}},   # 판단 한 문장과 무효화 조건. 원장이 확인한 것만. 없으면 생략
        "substack": "https://…",  # 영어판을 Substack에 올렸으면 그 글 주소 (없으면 넣지 않음)
        "example": {               # 연구원 소개·첫 화면 「우리가 서는 자리」 사례 상자. 최신 호의 것이 자동으로 쓰인다.
            "stats": [["+148%", {…}], ["49.7%", {…}]],   # 핵심 숫자 2개와 짧은 설명
            "verdict": {…},        # 판단을 한 구절로 (judgment 와 같은 뜻)
        },
        "exec_q": {…},             # 경영진 점검 질문 (2개 안팎). 한국 기업 경영진이 자기 회사에 던져 볼 질문. 아래에 '함께 점검하기' 문의 링크가 붙는다
        "next": {…},               # 다음에 확인할 것 (2~3개)
        "sources": [["출처 이름", "https://…"], …],
        "source_pre": {…},         # 출처 이름 앞에 붙일 말 (없으면 생략)
        "source_post": {…},        # 출처 이름 뒤에 붙일 말 (없으면 생략)
    }
"""

NEXT_ISSUE = {
    "ko": "2026년 12월 월간 통계가 발표되는 날(2027년 1월 1일 무렵)",
    "en": "The day the figures for December 2026 are released (around 1 January 2027)",
    "zh": "2026年12月全月统计发布之日（2027年1月1日前后）"
}

TENDAY = [
    {
        "id": "2026-12-20",
        "asof": "2026-12-21",
        "period": {
            "ko": "2026년 12월 1~20일 통계",
            "en": "1–20 December 2026",
            "zh": "2026年12月1至20日"
        },
        "title": {
            "ko": "대중 수출 129.2% 증가. 미국행과의 차이는 좁아졌고, 늘어난 수출의 77%는 반도체다",
            "en": "Exports to China rose 129.2%. The gap with the US narrowed, and 77% of the export gain is chips",
            "zh": "对华出口增长129.2%，与对美出口的差距收窄，出口增量的77%来自半导体"
        },
        "basis": {
            "ko": "기준일 2026년 12월 21일 · 관세청 12월 1~20일 수출입 현황(12월 21일 발표)",
            "en": "As of 21 December 2026 · Korea Customs Service release for 1–20 December (published 21 December)",
            "zh": "基准日：2026年12月21日 · 韩国关税厅12月1至20日进出口现况（12月21日发布）"
        },
        "points": {
            "ko": [
                "12월 1~20일 대중 수출은 196.5억 달러(+129.2%), 대미 수출은 164.5억 달러(+109.3%)입니다. 1~10일에 약 55%포인트였던 증가율 차이가 약 20%포인트로 좁아졌습니다. 11~20일만 떼면 미국행(약 133%)이 중국행(약 123%)보다 빨리 늘었습니다(CSAI 계산).",
                "전체 수출은 788.6억 달러(+83.5%)로 1~20일 기준 역대 최대입니다. 조업일수가 하루 적어 일평균으로는 95.4% 늘었습니다. 늘어난 약 359억 달러 가운데 약 276억 달러(약 77%)가 반도체입니다(CSAI 계산). 반도체 비중은 49.8%입니다.",
                "반도체를 뺀 수출은 약 26%(일평균 약 34%) 늘었지만(CSAI 계산), 그중 얼마가 중국으로 갔는지는 20일 통계로 알 수 없습니다. 중국의 11월 소매판매는 0.5% 느는 데 그쳤습니다. 대중 수출 증가를 중국 내수 회복으로 읽을 근거는 이번에도 없습니다."
            ],
            "en": [
                "In 1–20 December, Korea's exports to China were $19.65bn (+129.2%) and its exports to the US $16.45bn (+109.3%). The gap between the two growth rates was about 55 points in 1–10 December. It is now about 20 points. In 11–20 December alone, exports to the US (about 133%) grew faster than exports to China (about 123%) (CSAI arithmetic).",
                "Total exports were $78.86bn (+83.5%), a record for the first 20 days of a month. There was one working day fewer than last year, so the daily average rose 95.4%. Of the gain of about $35.9bn, about $27.6bn (about 77%) was chips (CSAI arithmetic). Chips made up 49.8% of exports.",
                "Exports excluding chips rose about 26% (about 34% on a daily-average basis; CSAI arithmetic), but the 20-day release does not show how much of that went to China. China's retail sales rose only 0.5% in November. This release again gives no evidence that the rise in exports to China is a recovery in Chinese domestic demand."
            ],
            "zh": [
                "12月1日至20日，韩国对华出口为196.5亿美元（+129.2%），对美出口为164.5亿美元（+109.3%）。两者增速之差在1日至10日约为55个百分点，现已收窄至约20个百分点。单看11日至20日，对美出口（约133%）的增速快于对华出口（约123%）（CSAI测算）。",
                "出口总额为788.6亿美元（+83.5%），创月度前20日历史新高。工作日比去年少一天，按日均计算增长95.4%。在约359亿美元的增量中，约276亿美元（约77%）来自半导体（CSAI测算）。半导体占比为49.8%。",
                "剔除半导体的出口增长约26%（按日均计算约34%，CSAI测算），但其中有多少流向中国，二十日统计无从得知。中国11月社会消费品零售总额仅增长0.5%。这一次同样没有出现可以把对华出口增长解读为中国内需回暖的依据。"
            ]
        },
        "numbers": {
            "ko": [
                "전체 수출 788.6억 달러(+83.5%). 1~20일 기준 역대 최대. 조업일수 15.5일(작년 16.5일), 일평균 50.9억 달러(+95.4%)",
                "반도체 392.8억 달러(+237.3%). 비중 49.8%, 1년 전보다 22.7%포인트 상승. 컴퓨터 주변기기 약 58억 달러(+382.2%), 승용차 +7.6%, 가전제품 -12.7%, 정밀기기 -11.3%",
                "대중 수출 196.5억 달러(+129.2%), 대미 수출 164.5억 달러(+109.3%). 대만 +161.2%, 베트남 +69.0%, 유럽연합 +60.2%",
                "수입 501.0억 달러(+27.8%), 무역수지 287.6억 달러 흑자. 반도체 수입 +70.3%, 에너지 수입 +70.7%. 올해 누계 수출 1조 1,307억 달러(+65.6%)",
                "CSAI 계산: 반도체를 뺀 수출 약 396억 달러, 약 26% 증가(일평균 약 34%). 컴퓨터 주변기기까지 빼면 약 12%(일평균 약 19%). 대중 비중 약 25%, 대미 약 21%(반올림된 공표치로 계산한 어림값)"
            ],
            "en": [
                "Total exports $78.86bn (+83.5%), a record for the first 20 days of a month. 15.5 working days (16.5 last year); daily average $5.09bn (+95.4%)",
                "Chips $39.28bn (+237.3%), 49.8% of exports, up 22.7 points from a year earlier. Computer peripherals about $5.8bn (+382.2%), cars +7.6%, home appliances -12.7%, precision instruments -11.3%",
                "To China $19.65bn (+129.2%); to the US $16.45bn (+109.3%). Taiwan +161.2%, Vietnam +69.0%, the EU +60.2%",
                "Imports $50.10bn (+27.8%), trade surplus $28.76bn. Chip imports +70.3%, energy imports +70.7%. Exports for the year to date $1,130.7bn (+65.6%)",
                "CSAI arithmetic: exports excluding chips about $39.6bn, up about 26% (about 34% on a daily-average basis); excluding computer peripherals as well, about 12% (about 19% daily). China about 25% of exports, the US about 21% (approximations from rounded published figures)"
            ],
            "zh": [
                "出口总额788.6亿美元（+83.5%），创月度前20日历史新高；工作日15.5天（去年16.5天），日均50.9亿美元（+95.4%）",
                "半导体392.8亿美元（+237.3%），占比49.8%，同比上升22.7个百分点；计算机周边设备约58亿美元（+382.2%），乘用车+7.6%，家电-12.7%，精密仪器-11.3%",
                "对华出口196.5亿美元（+129.2%），对美出口164.5亿美元（+109.3%）；对台湾地区+161.2%，对越南+69.0%，对欧盟+60.2%",
                "进口501.0亿美元（+27.8%），贸易顺差287.6亿美元；半导体进口+70.3%，能源进口+70.7%；今年累计出口11,307亿美元（+65.6%）",
                "CSAI测算：剔除半导体的出口约396亿美元，同比增长约26%（按日均计算约34%）；再剔除计算机周边设备则约12%（日均约19%）；对华占比约25%，对美约21%（依据四舍五入后的公布数据估算）"
            ]
        },
        "reading": {
            "ko": [
                "조업일수가 15.5일로 작년보다 하루 적어, 총액(+83.5%)보다 일평균(+95.4%)을 봐야 합니다. 일평균 증가율은 11월 1~20일(95.2%)과 같은 속도입니다. 일평균으로 고치면 대중 수출은 약 144%, 대미 수출은 약 123% 늘었습니다(CSAI 계산). 기저효과는 아닙니다. 작년 같은 기간 대중 수출은 6.5% 늘었고 대미 수출은 1.7% 줄었습니다.",
                "11~20일만 떼면 대미 수출은 약 100억 달러(약 133% 증가), 대중 수출은 약 97억 달러(약 123% 증가)이고, 반도체 비중은 51.4%로 1~10일(48.1%)보다 높습니다(CSAI 계산, 누계끼리 뺀 어림값). 12월 초 중국행의 큰 우위는 열흘 사이의 출렁임에 가까웠습니다. 다만 20일 통계에는 나라별 품목 내역이 없어 ‘반도체를 뺀 대중 수출’과 ‘반도체를 뺀 전체 수출’을 견주지 못했습니다. 1월 1일 월간 통계에서 합니다.",
                "반대 방향을 가리키는 숫자도 있습니다. 한국은행 통계에서 11월 수출물량지수는 45.0% 올라 역대 가장 큰 폭이었습니다. 반도체가 들어가는 컴퓨터·전자·광학기기는 금액이 221.4%, 물량이 57.4% 늘어 단가는 약 2배입니다(CSAI 계산). 가격 효과가 더 크지만 가격만의 효과는 아닙니다. 한편 D램 수출가격 상승률은 10월 199.4%에서 11월 166.1%로 낮아졌고, 낸드 고정거래가격은 11월에 8% 내려 23개월 만에 하락했습니다. 가격이 멈추면 금액 증가율은 물량 증가율 쪽으로 내려옵니다."
            ],
            "en": [
                "There were 15.5 working days, one fewer than last year, so read the daily average (+95.4%), not the total (+83.5%). Daily-average growth is the same pace as in 1–20 November (95.2%). On a daily-average basis, exports to China rose about 144% and exports to the US about 123% (CSAI arithmetic). This is not a base effect. In the same period last year, exports to China rose 6.5% and exports to the US fell 1.7%.",
                "In 11–20 December alone, exports to the US were about $10.0bn (up about 133%) and exports to China about $9.7bn (up about 123%). Chips made up 51.4% of exports, above the 48.1% of 1–10 December (CSAI arithmetic; approximations from subtracting one cumulative figure from another). China's large lead in early December looks like a ten-day swing. But the 20-day release has no product breakdown by country, so we could not compare exports to China excluding chips with total exports excluding chips. We will do so with the monthly data on 1 January.",
                "Some figures point the other way. In the Bank of Korea's data, the export volume index rose 45.0% in November, its largest rise on record. For computers, electronics and optical equipment, which include chips, value rose 221.4% and volume 57.4%, so unit prices roughly doubled (CSAI arithmetic). The price effect is the larger one, but it is not a price effect alone. Meanwhile the rise in the DRAM export price slowed from 199.4% in October to 166.1% in November, and the NAND contract price fell 8% in November, its first fall in 23 months. When prices stop rising, growth in value comes down towards growth in volume."
            ],
            "zh": [
                "工作日为15.5天，比去年少一天，因此应当看日均（+95.4%），而不是总额（+83.5%）。日均增速与11月1日至20日（95.2%）持平。按日均计算，对华出口增长约144%，对美出口增长约123%（CSAI测算）。这不是基数效应：去年同期对华出口增长6.5%，对美出口下降1.7%。",
                "单看11日至20日，对美出口约100亿美元（增长约133%），对华出口约97亿美元（增长约123%）；半导体占比为51.4%，高于1日至10日的48.1%（CSAI测算，为累计数相减所得的估算值）。12月上旬对华出口的大幅领先，更接近十天之内的波动。不过，二十日统计没有分国别的品类明细，无法比较“剔除半导体的对华出口”与“剔除半导体的整体出口”，将在1月1日的月度统计中进行。",
                "也有方向相反的数字。韩国银行统计显示，11月出口数量指数上升45.0%，升幅为历史最高。包含半导体在内的计算机、电子及光学设备，出口金额增长221.4%，数量增长57.4%，单价约为一年前的两倍（CSAI测算）。价格效应更大，但并不只是价格效应。另一方面，DRAM出口价格的同比涨幅由10月的199.4%降至11月的166.1%，NAND合约价11月下跌8%，为23个月来首次下跌。价格一旦停止上涨，金额增速就会向数量增速回落。"
            ]
        },
        "korea": {
            "ko": [
                "수출 총액과 대중 수출 총액은 반도체 경기의 숫자입니다. 반도체와 컴퓨터 주변기기를 빼면 증가율은 약 12%(일평균 약 19%)이고, 가전제품과 정밀기기는 일평균으로도 줄었습니다(CSAI 계산). 2018년 메모리 호황 이듬해인 2019년에 반도체 수출이 25.9% 줄자 대중 수출도 16.0% 줄었습니다. 미·중 무역분쟁이 겹친 해이기도 합니다. 그때 반도체 비중은 약 21%였고 지금은 약 50%입니다(CSAI 계산). 반도체 밖 기업은 내년 대중 매출·재고·채용 계획을 자기 품목의 주문 물량에 맞추고, 메모리 가격이 꺾이는 경우를 따로 계산해 둘 때입니다.",
                "제도 변수도 생겼습니다. 미국 상원은 12월 20일(현지 시간) 중국으로 가는 첨단 AI 반도체의 수출과 우회 반출을 막고, 동맹국에도 반도체 제조장비 수출통제를 미국 수준으로 요구하는 법안 묶음을 만장일치로 통과시켰습니다. 하원 표결이 남았습니다. 중국에 공장을 둔 메모리 기업과 중국에 장비·소재를 파는 기업은 허가가 필요한 품목과 일정을 확인해야 합니다. 중국은 내수 확대를 내년 첫 과제로 꼽았지만 인민은행은 12월 21일 대출우대금리를 19개월째 동결했습니다. 정책 기대만으로 중국 수요를 사업계획에 넣기는 이릅니다."
            ],
            "en": [
                "Total exports, and total exports to China, are numbers about the chip cycle. Excluding chips and computer peripherals, exports grew about 12% (about 19% on a daily-average basis), and exports of home appliances and precision instruments fell even on a daily-average basis (CSAI arithmetic). In 2019, the year after the 2018 memory boom, chip exports fell 25.9% and exports to China fell 16.0%. That was also a year of US–China trade conflict. Chips were then about 21% of exports; now they are about 50% (CSAI arithmetic). Companies outside chips should set next year's China sales, inventory and hiring plans by order volumes for their own products, and should work out separately the case in which memory prices turn.",
                "A policy variable has been added. On 20 December (local time) the US Senate unanimously passed a package of bills that blocks exports and diversion of advanced AI chips to China and asks allies to raise their export controls on chip-making equipment to the US level. A House vote remains. Memory makers with plants in China, and companies that sell equipment and materials to China, should check which items need a licence and when. China has put expanding domestic demand first among next year's tasks, but on 21 December the People's Bank of China left its loan prime rates unchanged for the 19th month. It is too early to put Chinese demand into a business plan on policy expectations alone."
            ],
            "zh": [
                "出口总额和对华出口总额，都是半导体景气的数字。剔除半导体和计算机周边设备后，出口增速约为12%（日均约19%）；家电和精密仪器按日均计算也在下降（CSAI测算）。2018年存储芯片景气之后的2019年，半导体出口下降25.9%，对华出口也下降16.0%。那一年还叠加了中美贸易摩擦。当时半导体约占出口的21%，如今约占50%（CSAI测算）。半导体以外的企业，明年的对华销售、库存和招聘计划应当依据本企业产品的订单数量，并单独测算存储价格回落的情形。",
                "制度层面也出现了新的变量。美国参议院于12月20日（当地时间）一致通过一揽子法案，禁止向中国出口和转运先进AI芯片，并要求盟国把半导体制造设备的出口管制提高到美国的水平。法案尚待众议院表决。在中国设有工厂的存储芯片企业，以及向中国销售设备和材料的企业，需要确认哪些品类须经许可及其时间表。中国把扩大内需列为明年任务之首，但中国人民银行12月21日公布的贷款市场报价利率已连续19个月保持不变。仅凭政策预期就把中国需求写进经营计划，为时尚早。"
            ]
        },
        # 2026-12-21 원장 확인("판단 그대로 올리세요"): 초안의 [판단 제안]을 고치지 않고 넣었다.
        "judgment": {
            "text": {
                "ko": "12월에도 대중 수출 증가는 중국 내수 회복이 아니라 반도체가 이끌고 있으며, 반도체를 뺀 대중 수출은 반도체를 뺀 전체 수출보다 느리게 는다.",
                "en": "In December, too, the rise in Korea's exports to China is led by chips, not by a recovery in Chinese domestic demand, and exports to China excluding chips are growing more slowly than total exports excluding chips.",
                "zh": "12月韩国对华出口的增长同样由半导体带动，而不是中国内需回暖；剔除半导体的对华出口增速低于剔除半导体的整体出口。"
            },
            "invalid": {
                "ko": "2027년 1월 1일 무렵 나오는 산업통상부 12월 수출입 동향에서, 나라별 품목 통계가 나오는 1~25일 기준으로 반도체를 뺀 대중 수출 증가율이 반도체를 뺀 전체 수출 증가율보다 높으면 이 판단을 거둔다.",
                "en": "We withdraw this judgment if the trade ministry's December figures, due around 1 January 2027, show exports to China excluding chips growing faster than total exports excluding chips over 1–25 December, the days for which product figures by country are published.",
                "zh": "若2027年1月1日前后公布的产业通商部12月进出口动向显示，按有分国别品类统计的1日至25日计算，剔除半导体的对华出口增速高于剔除半导体的整体出口，则撤回这一判断。"
            }
        },
        "example": {
            "stats": [
                [
                    "+129.2%",
                    {
                        "ko": "대중 수출 증가",
                        "en": "exports to China",
                        "zh": "对华出口增长"
                    }
                ],
                [
                    "49.8%",
                    {
                        "ko": "전체 수출 중 반도체 비중",
                        "en": "chips' share of all exports",
                        "zh": "半导体占出口比重"
                    }
                ]
            ],
            "verdict": {
                "ko": "중국 내수 회복이 아니라 반도체가 이끈 증가",
                "en": "led by chips, not a recovery in Chinese demand",
                "zh": "由半导体带动，而非中国内需回暖"
            }
        },
        "exec_q": {
            "ko": [
                "우리 회사의 중국 매출과 미국 매출은 같은 수요(AI 서버와 메모리 투자)에 묶여 있는가, 서로 다른 수요에 기대고 있는가?",
                "미국의 대중 수출통제가 강화되면, 우리가 중국 고객이나 중국 공장으로 보내는 품목과 장비 가운데 새로 허가가 필요해지는 것은 무엇인가?"
            ],
            "en": [
                "Do your sales to China and your sales to the US depend on the same demand (AI servers and memory investment), or on different demand?",
                "If US export controls on China are tightened, which of the products and equipment you ship to Chinese customers or to plants in China would newly need a licence?"
            ],
            "zh": [
                "贵公司对中国的销售和对美国的销售，是依赖同一种需求（AI服务器与存储投资），还是依赖不同的需求？",
                "如果美国加强对华出口管制，贵公司发往中国客户或在华工厂的产品和设备中，哪些将新增许可要求？"
            ]
        },
        "next": {
            "ko": [
                "2027년 1월 1일 무렵 산업통상부 12월 수출입 동향에서 반도체를 뺀 대중 수출이 반도체를 뺀 전체 수출보다 느리게 늘었는지(12월 1~25일 기준). 이번 판단의 무효화 조건입니다.",
                "12월 말 무렵 12월 메모리 고정거래가격에서 낸드가 두 달째 내리는지, D램 상승이 이어지는지",
                "미국 하원의 대중 반도체 수출통제 법안 표결과 대통령 서명, 적용 품목과 시행 시기"
            ],
            "en": [
                "Around 1 January 2027: whether exports to China excluding chips grew more slowly than total exports excluding chips in the trade ministry's December figures (for 1–25 December). This is the invalidation condition of this issue's judgment.",
                "Around the end of December: whether the NAND contract price falls for a second month, and whether the DRAM contract price keeps rising",
                "The US House vote on the China chip export-control bills, the president's signature, the items covered and the start date"
            ],
            "zh": [
                "2027年1月1日前后：产业通商部12月进出口动向中，剔除半导体的对华出口增速是否低于剔除半导体的整体出口（按12月1日至25日计算）。这是本期判断的失效条件。",
                "12月底前后：12月存储芯片合约价中，NAND是否连续第二个月下跌，DRAM是否继续上涨",
                "美国众议院对华半导体出口管制法案的表决、总统签署情况，以及适用品类和生效时间"
            ]
        },
        "sources": [
            [
                "이투데이",
                "https://www.etoday.co.kr/news/view/2663260"
            ],
            [
                "조세금융신문",
                "https://www.tfmedia.co.kr/news/article.html?no=209908"
            ],
            [
                "뉴데일리",
                "https://biz.newdaily.co.kr/site/data/html/2026/12/21/2026122150059.html"
            ],
            [
                "데일리안",
                "https://www.dailian.co.kr/news/view/1729722/12%EC%9B%94-120%EC%9D%BC-%EC%88%98%EC%B6%9C-789%EC%96%B5%EB%8B%AC%EB%9F%AC%EC%A0%84%EB%85%84-2026"
            ],
            [
                "아시아경제",
                "https://view.asiae.co.kr/article/2026122109441084799"
            ],
            [
                "Korea JoongAng Daily",
                "https://www.koreajoongangdaily.com/business/chip-boom-drives-record-december-exports/13032805"
            ],
            [
                "관세청 2025년 12월 1~20일 수출입 현황",
                "https://www.customs.go.kr/kcs/na/ntt/selectNttInfo.do?mi=2891&bbsId=1362&nttSn=10153345&nttSnUrl=3aa4e6fbe0ad62b42a9e4f876e01b6dc"
            ],
            [
                "The Korea Times(2025년 12월 1~20일)",
                "https://www.koreatimes.co.kr/economy/20251222/exports-log-68-year-on-year-gain-during-first-20-days-of-dececember"
            ],
            [
                "디지털데일리(한국은행 11월 무역지수)",
                "https://www.ddaily.co.kr/page/view/2026121513480145237"
            ],
            [
                "파워뉴스(한국은행 11월 수출입물가)",
                "https://www.thepowernews.co.kr/view.php?ud=202612151501069169de3f0aa1be_7"
            ],
            [
                "글로벌이코노믹(메모리 가격)",
                "https://www.g-enews.com/article/Economy/2026/12/202612161453443280139bf6e4b2_1"
            ],
            [
                "뉴데일리(메모리 가격)",
                "https://biz.newdaily.co.kr/site/data/html/2026/12/16/2026121650061.html"
            ],
            [
                "Reuters(중국 11월 지표, Investing.com 게재)",
                "https://www.investing.com/news/economy-news/chinas-factory-output-slows-in-november-retail-sales-pick-up-slightly-5086103"
            ],
            [
                "Global Times(중국 11월 지표)",
                "https://www.globaltimes.cn/page/202612/1376321.shtml"
            ],
            [
                "뉴스핌(중국 12월 대출우대금리)",
                "https://www.newspim.com/news/view/20261221000502"
            ],
            [
                "전자신문(미 상원 수출통제 법안)",
                "https://www.etnews.com/20261221000002"
            ],
            [
                "허프포스트코리아(미 상원 수출통제 법안)",
                "https://www.huffingtonpost.kr/article/263092"
            ],
            [
                "뉴시스(2019년 연간 수출입)",
                "https://www.newsis.com/view/NISX20200101_0000876574"
            ],
            [
                "Korea JoongAng Daily(2019년 연간 수출입)",
                "https://www.koreajoongangdaily.com/business/exports-down-103-percent-in-2019-on-weak-chip-market/11730078"
            ]
        ],
        "source_pre": {
            "ko": "관세청 발표(2026.12.21)를 전한 보도, 지난해 같은 기간 관세청 자료와 보도, 한국은행 11월 수출물가·무역지수(2026.12.15), 메모리 가격(12.16), 중국 국가통계국 11월 지표(12.15)와 인민은행 대출우대금리(12.21), 미국 상원 수출통제 법안(12.20), 2019년 연간 수출입 실적을 전한 보도: ",
            "en": "Reports of the Korea Customs Service release (21 Dec 2026), last year's customs release and reports for the same period, and reports of the Bank of Korea's November price and trade indexes (15 Dec 2026), memory prices (16 Dec), China's November activity data (15 Dec) and loan prime rates (21 Dec), the US Senate's export-control bills (20 Dec) and Korea's 2019 annual trade figures: ",
            "zh": "转引韩国关税厅数据（2026.12.21）的报道、关税厅去年同期资料及相关报道，以及转引韩国银行11月出口物价与贸易指数（2026.12.15）、存储芯片价格（12.16）、中国国家统计局11月数据（12.15）与中国人民银行贷款市场报价利率（12.21）、美国参议院出口管制法案（12.20）和韩国2019年全年贸易数据的报道："
        },
        "source_post": {
            "ko": ". 비중, 반도체 제외 수치, 증가분에서 반도체가 차지하는 몫, 일평균으로 고친 증가율, 11~20일 구간 수치, 단가와 2018년 반도체 비중은 CSAI 계산입니다.",
            "en": ". Shares, ex-chip figures, the chip share of the gain, daily-average growth by destination and product, the figures for 11–20 December, the unit-price estimate and the 2018 chip share are CSAI arithmetic.",
            "zh": "。占比、剔除半导体的数值、半导体在增量中的比重、按日均换算的增速、11日至20日的数值、单价估算及2018年半导体占比为CSAI测算。"
        }
    },
    {
        "id": "2026-12-10",
        "asof": "2026-12-11",
        "period": {
            "ko": "2026년 12월 1~10일 통계",
            "en": "1–10 December 2026",
            "zh": "2026年12月1至10日"
        },
        "title": {
            "ko": "대중 수출은 12월 초에도 135.7% 늘었다. 늘어난 수출의 4분의 3은 반도체다",
            "en": "Exports to China rose 135.7% in early December. Three-quarters of the export gain is chips",
            "zh": "12月上旬对华出口仍增长135.7%，出口增量的四分之三来自半导体"
        },
        "basis": {
            "ko": "기준일 2026년 12월 11일 · 관세청 12월 1~10일 수출입 현황(12월 11일 발표)",
            "en": "As of 11 December 2026 · Korea Customs Service release for 1–10 December (published 11 December)",
            "zh": "基准日：2026年12月11日 · 韩国关税厅12月1至10日进出口现况（12月11日发布）"
        },
        "points": {
            "ko": [
                "12월 1~10일 대중 수출은 99.6억 달러로 1년 전보다 135.7% 늘었습니다. 11월 1~10일(148%)보다 낮지만 대미(81.0%)와 전체(83.4%)를 크게 웃돕니다. 전체 수출에서 중국의 몫은 1년 전 약 21%에서 약 26%로 커졌습니다(CSAI 계산).",
                "전체 수출은 376.7억 달러로 1~10일 기준 역대 최대입니다. 늘어난 약 171억 달러 가운데 약 129억 달러(약 75%)가 반도체입니다(CSAI 계산). 반도체 비중은 48.1%로 11월 1~10일(49.7%)보다 조금 낮습니다.",
                "반도체를 뺀 수출은 약 28% 늘었습니다(CSAI 계산). 그중 얼마가 중국으로 갔는지는 열흘 통계로 알 수 없습니다. 중국의 11월 수입은 41.8% 늘었지만 소비자물가는 0.6% 오르는 데 그쳤습니다. 대중 수출 급증을 중국 내수 회복으로 읽기는 여전히 이릅니다."
            ],
            "en": [
                "Korea's exports to China in 1–10 December were $9.96bn, up 135.7% from a year earlier. That is below the 148% of 1–10 November but far above growth to the US (81.0%) and in total exports (83.4%). China's share of total exports rose from about 21% a year ago to about 26% (CSAI arithmetic).",
                "Total exports were $37.67bn, a record for the first ten days of a month. Of the gain of about $17.1bn, about $12.9bn (about 75%) was chips (CSAI arithmetic). Chips made up 48.1% of exports, a little below the 49.7% of 1–10 November.",
                "Exports excluding chips rose about 28% (CSAI arithmetic). The ten-day release does not show how much of that went to China. China's imports rose 41.8% in November, but its consumer prices rose only 0.6%. It is still too early to read the jump in exports to China as a recovery in Chinese domestic demand."
            ],
            "zh": [
                "12月1日至10日，韩国对华出口为99.6亿美元，同比增长135.7%。虽低于11月1日至10日的148%，但远高于对美出口（81.0%）和出口总额（83.4%）的增速。中国在出口总额中的占比由一年前的约21%升至约26%（CSAI测算）。",
                "出口总额为376.7亿美元，创月度前10日历史新高。在约171亿美元的增量中，约129亿美元（约75%）来自半导体（CSAI测算）。半导体占比为48.1%，略低于11月1日至10日的49.7%。",
                "剔除半导体的出口增长约28%（CSAI测算）。其中有多少流向中国，十日统计无从得知。中国11月进口增长41.8%，但居民消费价格仅上涨0.6%。把对华出口激增解读为中国内需回暖，仍为时尚早。"
            ]
        },
        "numbers": {
            "ko": [
                "전체 수출 376.7억 달러(+83.4%). 1~10일 기준 역대 최대. 조업일수 8.5일(작년과 같음), 일평균 44.3억 달러(+83.4%)",
                "반도체 181.2억 달러(+243.8%). 비중 48.1%, 1년 전보다 22.4%포인트 상승. 컴퓨터 주변기기 16.9억 달러(+251.7%), 승용차 16.3억 달러(+19.6%), 철강제품 14.2억 달러(+18.8%)",
                "대중 수출 99.6억 달러(+135.7%), 대미 수출 64.7억 달러(+81.0%). 대만 +200.3%, 유럽연합 +95.5%, 베트남 +55.3%",
                "수입 265.4억 달러(+28.7%), 무역수지 111.3억 달러 흑자. 반도체 수입 +71.3%, 에너지 수입 +79.0%. 올해 누계 수출 1조 895억 달러(+65.0%)",
                "CSAI 계산: 반도체를 뺀 수출 약 195억 달러, 약 28% 증가(일평균으로도 같음). 컴퓨터 주변기기까지 빼면 약 21%. 대중 비중 약 26%, 대미 약 17%(반올림된 공표치로 계산한 어림값)"
            ],
            "en": [
                "Total exports $37.67bn (+83.4%), a record for the first ten days of a month. 8.5 working days (the same as last year); daily average $4.43bn (+83.4%)",
                "Chips $18.12bn (+243.8%), 48.1% of exports, up 22.4 points from a year earlier. Computer peripherals $1.69bn (+251.7%), cars $1.63bn (+19.6%), steel products $1.42bn (+18.8%)",
                "To China $9.96bn (+135.7%); to the US $6.47bn (+81.0%). Taiwan +200.3%, the EU +95.5%, Vietnam +55.3%",
                "Imports $26.54bn (+28.7%), trade surplus $11.13bn. Chip imports +71.3%, energy imports +79.0%. Exports for the year to date $1,089.5bn (+65.0%)",
                "CSAI arithmetic: exports excluding chips about $19.5bn, up about 28% (the same on a daily-average basis); excluding computer peripherals as well, about 21%. China about 26% of exports, the US about 17% (approximations from rounded published figures)"
            ],
            "zh": [
                "出口总额376.7亿美元（+83.4%），创月度前10日历史新高；工作日8.5天（与去年相同），日均44.3亿美元（+83.4%）",
                "半导体181.2亿美元（+243.8%），占比48.1%，同比上升22.4个百分点；计算机周边设备16.9亿美元（+251.7%），乘用车16.3亿美元（+19.6%），钢铁制品14.2亿美元（+18.8%）",
                "对华出口99.6亿美元（+135.7%），对美出口64.7亿美元（+81.0%）；对台湾地区+200.3%，对欧盟+95.5%，对越南+55.3%",
                "进口265.4亿美元（+28.7%），贸易顺差111.3亿美元；半导体进口+71.3%，能源进口+79.0%；今年累计出口10,895亿美元（+65.0%）",
                "CSAI测算：剔除半导体的出口约195亿美元，同比增长约28%（按日均计算亦同）；再剔除计算机周边设备则约21%；对华占比约26%，对美约17%（依据四舍五入后的公布数据估算）"
            ]
        },
        "reading": {
            "ko": [
                "대중 증가율(135.7%)이 대미(81.0%)를 크게 앞섰습니다. 11월 1~10일에는 대미(163.6%)가 더 높았습니다. 기저효과는 아닙니다. 작년 같은 기간 대중 수출은 12.9% 늘었고 대미 수출은 3.2% 줄었습니다. 다만 열흘 통계에는 나라별 품목 내역이 없어 이 차이가 반도체 때문인지 가릴 수 없고, ‘반도체를 뺀 대중 수출’과 ‘반도체를 뺀 전체 수출’도 견주지 못했습니다. 11월 1~25일에는 각각 19.1%, 31.9% 늘었습니다(CSAI 계산).",
                "조업일수가 작년과 같아 조업일수 효과는 없습니다. 일평균 증가율은 11월의 95~96%에서 83.4%로 낮아졌습니다. 일평균 수출액 44.3억 달러는 11월 1~10일(약 44.7억 달러)과 비슷한데, 비교 대상인 작년 일평균이 약 22.6억 달러에서 24.2억 달러로 높아졌기 때문입니다(11월 값은 달력으로 센 조업일수로 한 CSAI 계산). 금액은 한 달 전 수준에서 더 늘지 않았습니다. 가격과 물량은 12월 15일 한국은행 11월 수출물가·무역지수에서 갈라 보겠습니다.",
                "반대 방향을 가리키는 숫자도 있습니다. 중국의 11월 수입은 달러 기준 41.8% 늘어 5년여 만에 가장 빠릅니다. 다만 소비자물가는 0.6% 오르는 데 그쳤고 소비재 출고가격은 0.4% 내렸습니다. 값이 크게 오른 것은 데이터 저장장치(+40.3%), 컴퓨터(+22.9%), 휴대전화(+18.3%)입니다. 신화통신은 이를 탄탄한 수요로 풀이했고, AP통신이 전한 민간 분석기관은 수입 급증이 내수 회복보다 수입 가격 상승을 반영한다고 봤습니다. 해석이 갈립니다."
            ],
            "en": [
                "Growth to China (135.7%) was far above growth to the US (81.0%). In 1–10 November the US figure (163.6%) was the higher one. This is not a base effect. In the same period last year, exports to China rose 12.9% and exports to the US fell 3.2%. But the ten-day release has no product breakdown by country, so we cannot tell whether the gap comes from chips, and we could not compare exports to China excluding chips with total exports excluding chips. In 1–25 November they rose 19.1% and 31.9% (CSAI arithmetic).",
                "Working days were the same as last year, so there is no working-day effect. Daily-average growth fell from 95–96% in November to 83.4%. The daily average of $4.43bn is close to that of 1–10 November (about $4.47bn); growth fell because last year's daily average, the base, rose from about $2.26bn to $2.42bn (the November values are CSAI arithmetic, using working days counted from the calendar). The value has not grown from a month ago. We will separate price and volume with the Bank of Korea's November export price and trade indexes on 15 December.",
                "Some figures point the other way. China's imports rose 41.8% in dollar terms in November, the fastest in more than five years. But consumer prices rose only 0.6%, and factory-gate prices of consumer goods fell 0.4%. The large price rises were in data storage devices (+40.3%), computers (+22.9%) and mobile phones (+18.3%). Xinhua read this as solid demand. A private research firm quoted by AP said the import jump reflects higher import prices more than a recovery in domestic demand. The readings differ."
            ],
            "zh": [
                "对华出口增速（135.7%）大幅高于对美（81.0%）。而在11月1日至10日，对美（163.6%）更高。这不是基数效应：去年同期对华出口增长12.9%，对美出口下降3.2%。不过，十日统计没有分国别的品类明细，无法判断这一差距是否来自半导体，也无法比较“剔除半导体的对华出口”与“剔除半导体的整体出口”。11月1日至25日，两者分别增长19.1%和31.9%（CSAI测算）。",
                "工作日与去年相同，不存在工作日效应。日均增速由11月的95%至96%降至83.4%。日均出口额44.3亿美元，与11月1日至10日（约44.7亿美元）相近；增速下降，是因为作为比较基数的去年日均出口额由约22.6亿美元升至24.2亿美元（11月的数值为CSAI测算，工作日按日历计）。出口金额与一个月前相比没有继续增加。价格与数量将在12月15日韩国银行11月出口物价与贸易指数中拆分。",
                "也有方向相反的数字。中国11月进口按美元计增长41.8%，为五年多来最快。但居民消费价格仅上涨0.6%，生活资料出厂价格下降0.4%。涨幅大的是数据存储设备（+40.3%）、计算机（+22.9%）和手机（+18.3%）。新华社将其解读为需求稳固；美联社援引的一家民间研究机构则认为，进口激增更多反映进口价格上涨，而不是内需回暖。两种解读并不一致。"
            ]
        },
        "korea": {
            "ko": [
                "대중 수출 총액은 여전히 반도체의 숫자입니다. 반도체와 컴퓨터 주변기기를 빼면 전체 수출 증가율은 약 21%이고, 가전제품(-8.1%)과 정밀기기(-5.9%)는 줄었습니다. 중국은 12월 9~10일 중앙경제공작회의에서 내수 확대를 내년 첫 과제로 꼽았지만 구체적인 규모는 아직 내놓지 않았습니다. 반도체 밖 기업은 내년 대중 매출 계획과 재고·채용을 수출 총액이나 정책 기대가 아니라 자기 품목의 주문 물량에 맞춰야 합니다.",
                "오른 값은 파는 쪽에는 매출이고 사는 쪽에는 원가입니다. 한국의 반도체 수입은 71.3%, 에너지 수입은 79.0% 늘었습니다. 중국에서도 컴퓨터와 휴대전화 값이 두 자릿수로 올랐습니다. 완제품 값이 오르면 판매 물량과 다른 부품의 발주가 흔들릴 수 있습니다. 반도체를 사서 쓰는 기업과 중국 완제품 업체에 부품·소재를 파는 기업은 조달 계약의 가격 조건과, 오른 원가를 판매가에 옮길 여지를 점검할 때입니다."
            ],
            "en": [
                "Total exports to China are still a chip number. Excluding chips and computer peripherals, total exports grew about 21%, and exports of home appliances (-8.1%) and precision instruments (-5.9%) fell. At the Central Economic Work Conference on 9–10 December, China put expanding domestic demand first among next year's tasks, but it has not yet given the size of any measures. Companies outside chips should set next year's China sales plan, inventory and hiring by order volumes for their own products, not by total exports or by policy expectations.",
                "A higher price is revenue for the seller and a cost for the buyer. Korea's chip imports rose 71.3% and its energy imports 79.0%. In China, too, prices of computers and mobile phones rose by double digits. When finished-product prices rise, sales volumes and orders for other parts can be shaken. Companies that buy chips, and companies that sell parts and materials to Chinese device makers, should check the price terms in their supply contracts and how much of the higher cost they can pass on to selling prices."
            ],
            "zh": [
                "对华出口总额仍然是半导体的数字。剔除半导体和计算机周边设备后，整体出口增速约为21%，家电（-8.1%）和精密仪器（-5.9%）出口下降。中国在12月9日至10日的中央经济工作会议上把扩大内需列为明年任务之首，但具体规模尚未公布。半导体以外的企业，明年的对华销售计划、库存和招聘，应当依据本企业产品的订单数量，而不是出口总额或政策预期。",
                "价格上涨对卖方是收入，对买方是成本。韩国半导体进口增长71.3%，能源进口增长79.0%。在中国，计算机和手机价格也出现两位数上涨。整机价格上涨时，销量和其他零部件的订单都可能受到影响。采购半导体的企业，以及向中国整机厂商供应零部件和材料的企业，现在应当检查采购合同的价格条款，以及上涨的成本能在多大程度上转嫁到售价。"
            ]
        },
        # 이번 호에는 "judgment" 를 넣지 않았다: 초안의 [판단 제안]에 대한 원장 확인이 없어 빼고 올렸다(2026-12-15).
        # "example" 의 verdict 는 판단이 아니라 이번 호 요지를 한 구절로 쓴 것이다.
        "example": {
            "stats": [
                [
                    "+135.7%",
                    {
                        "ko": "12월 초 대중 수출 증가",
                        "en": "exports to China in early December",
                        "zh": "12月上旬对华出口增长"
                    }
                ],
                [
                    "48.1%",
                    {
                        "ko": "전체 수출 중 반도체 비중",
                        "en": "chips' share of all exports",
                        "zh": "半导体占出口比重"
                    }
                ]
            ],
            "verdict": {
                "ko": "늘어난 수출의 약 4분의 3이 반도체",
                "en": "about three-quarters of the export gain is chips",
                "zh": "出口增量约四分之三来自半导体"
            }
        },
        "exec_q": {
            "ko": [
                "수출 통계에서는 중국행이 미국행보다 훨씬 빠르게 늘었다. 우리 회사의 중국·미국 매출도 같은 방향인가? 다르다면 무엇 때문인가?",
                "중국 고객이 오른 부품 값을 이유로 우리 품목의 단가 인하나 발주 조정을 요구하고 있는가?"
            ],
            "en": [
                "In the trade data, exports to China grew far faster than exports to the US. Are your own sales to China and to the US moving the same way? If not, why?",
                "Are your Chinese customers asking for lower prices or changing their orders for your products because their other parts now cost more?"
            ],
            "zh": [
                "在贸易统计中，对华出口的增速远高于对美出口。贵公司对中国和对美国的销售是否也是同一方向？如果不是，原因是什么？",
                "中国客户是否以其他零部件涨价为由，要求贵公司产品降价或调整订单？"
            ]
        },
        "next": {
            "ko": [
                "12월 15일 무렵 관세청 11월 확정 통계에서 반도체를 뺀 대중 수출이 반도체를 뺀 전체 수출보다 빠르게 늘었는지(지난 호 판단의 무효화 조건). 같은 날 한국은행 11월 수출물가·무역지수에서 D램 가격과 수출물량이 함께 오르는지",
                "12월 21일 무렵 관세청 12월 1~20일 통계에서 대중·대미 증가율의 차이가 이어지는지. 조업일수가 작년보다 하루 적으므로(달력 기준 15.5일, 작년 16.5일) 일평균으로 봅니다.",
                "2027년 1월 1일 무렵 산업통상부 12월 수출입 동향에서 반도체를 뺀 대중 수출이 반도체를 뺀 전체 수출보다 느리게 늘었는지"
            ],
            "en": [
                "Around 15 December: whether exports to China excluding chips grew faster than total exports excluding chips in the final customs data for November (the invalidation condition of our previous judgment). On the same day, whether DRAM prices and export volumes rise together in the Bank of Korea's November export price and trade indexes",
                "Around 21 December: whether the gap between growth to China and growth to the US holds in the customs release for 1–20 December. There is one working day fewer than last year (15.5 against 16.5 by the calendar), so we will read the daily average.",
                "Around 1 January 2027: whether exports to China excluding chips grew more slowly than total exports excluding chips in the trade ministry's December figures"
            ],
            "zh": [
                "12月15日前后：关税厅11月确定统计中，剔除半导体的对华出口增速是否快于剔除半导体的整体出口（上一期判断的失效条件）；以及同日韩国银行11月出口物价与贸易指数中，DRAM价格与出口数量是否同步上升",
                "12月21日前后：关税厅12月1至20日统计中，对华与对美出口增速的差距能否延续。工作日比去年少一天（按日历为15.5天，去年16.5天），因此看日均数。",
                "2027年1月1日前后：产业通商部12月进出口动向中，剔除半导体的对华出口增速是否低于剔除半导体的整体出口"
            ]
        },
        "sources": [
            [
                "이투데이",
                "https://www.etoday.co.kr/news/view/2659765"
            ],
            [
                "조세금융신문",
                "https://www.tfmedia.co.kr/news/article.html?no=209663"
            ],
            [
                "The Korea Times",
                "https://www.koreatimes.co.kr/economy/others/20261211/exports-up-83-in-first-10-days-of-dec"
            ],
            [
                "아시아경제",
                "https://view.asiae.co.kr/article/2026121109473609594"
            ],
            [
                "관세청 2025년 12월 1~10일 수출입 현황",
                "https://www.customs.go.kr/kcs/na/ntt/selectNttInfo.do?mi=2891&bbsId=1362&nttSn=10153154&nttSnUrl=f92b5ce36f116cd4e5f1e3b303821ab0"
            ],
            [
                "KDI 경제교육·정보센터",
                "https://eiec.kdi.re.kr/policy/materialView.do?num=274665"
            ],
            [
                "신화통신(중국 11월 물가)",
                "https://english.news.cn/20261209/8589264aebf84200af837b5d8dd1fc4f/c.html"
            ],
            [
                "AP(중국 11월 무역)",
                "https://www.ajc.com/news/2026/12/chinas-trade-surplus-is-on-track-for-a-record-year-as-november-exports-soar/"
            ],
            [
                "Global Times(중국 11월 무역)",
                "https://www.globaltimes.cn/page/202612/1375837.shtml"
            ],
            [
                "신화통신(중앙경제공작회의)",
                "https://english.news.cn/20261210/222d4ac877ca4e90a9715a1b0fd13659/c.html"
            ],
            [
                "뉴스핌(중앙경제공작회의)",
                "https://www.newspim.com/news/view/20261210001491"
            ],
            [
                "한국은행 통계 공표 일정",
                "https://www.bok.or.kr/portal/stats/statsPublictSchdul/listCldr.do?menuNo=200775"
            ]
        ],
        "source_pre": {
            "ko": "관세청 발표(2026.12.11)를 전한 보도, 지난해 같은 기간 관세청 자료, 중국 국가통계국·해관총서 발표(2026.12.8~9)와 중앙경제공작회의(12.9~10)를 전한 보도, 한국은행 공표 일정: ",
            "en": "Reports of the Korea Customs Service release (11 Dec 2026), last year's customs release for the same period, reports of the releases by China's statistics bureau and customs (8–9 Dec 2026) and of the Central Economic Work Conference (9–10 Dec), and the Bank of Korea's release calendar: ",
            "zh": "转引韩国关税厅数据（2026.12.11）的报道、关税厅去年同期资料、转引中国国家统计局和海关总署数据（2026.12.8—9）及中央经济工作会议（12.9—10）的报道、韩国银行统计发布日程："
        },
        "source_post": {
            "ko": ". 비중, 반도체 제외 수치, 증가분에서 반도체가 차지하는 몫, 11월 1~10일 일평균은 CSAI 계산입니다.",
            "en": ". Shares, ex-chip figures, the chip share of the gain and the daily averages for 1–10 November are CSAI arithmetic.",
            "zh": "。占比、剔除半导体的数值、半导体在增量中的比重及11月1日至10日的日均数为CSAI测算。"
        }
    },
    {
        "id": "2026-11-30",
        "asof": "2026-12-01",
        "period": {
            "ko": "2026년 11월 월간 통계",
            "en": "November 2026",
            "zh": "2026年11月全月"
        },
        "title": {
            "ko": "11월 대중 수출 첫 300억 달러. 적어도 약 60%는 반도체다",
            "en": "Exports to China passed $30bn for the first time in November. At least about 60% of that is chips",
            "zh": "11月对华出口首破300亿美元，其中至少约六成是半导体"
        },
        "basis": {
            "ko": "기준일 2026년 12월 1일 · 산업통상부 2026년 11월 수출입 동향(12월 1일 발표)",
            "en": "As of 1 December 2026 · Korea's trade ministry release for November 2026 (published 1 December)",
            "zh": "基准日：2026年12月1日 · 韩国产业通商部《2026年11月进出口动向》（12月1日发布）"
        },
        "points": {
            "ko": [
                "11월 대중 수출은 306.2억 달러로 1년 전보다 154.3% 늘어 처음으로 월 300억 달러를 넘었습니다. 그런데 1~25일 대중 반도체 수출만 183억 달러(+352%)입니다. 적어도 약 60%가 반도체입니다(CSAI 계산).",
                "전체 수출은 1,216.4억 달러(+100.2%)로 월간 역대 최대입니다. 반도체 비중은 51.8%로, 월간으로 처음 절반을 넘었습니다. 늘어난 수출의 약 75%가 반도체입니다(CSAI 계산).",
                "반도체를 뺀 전체 수출은 약 35% 늘었습니다. 반도체를 뺀 대중 수출은 이보다 느리게 는 것으로 보이지만(어림 약 24%, CSAI 계산), 나라별 품목 통계가 1~25일 기준이라 확정하지 못했습니다. 12월 15일 무렵 관세청 확정 통계로 확인하겠습니다."
            ],
            "en": [
                "Korea's exports to China in November were $30.62bn, up 154.3% from a year earlier and above $30bn in a month for the first time. But chip exports to China in 1–25 November alone were $18.3bn (+352%). At least about 60% is chips (CSAI arithmetic).",
                "Total exports were $121.64bn (+100.2%), a monthly record. Chips made up 51.8% of exports, above half for the first time in a month. About 75% of the export gain was chips (CSAI arithmetic).",
                "Total exports excluding chips rose about 35%. Exports to China excluding chips appear to have grown more slowly (roughly 24%, CSAI arithmetic), but product figures by country cover only 1–25 November, so we could not confirm this. We will check it against the final customs data due around 15 December."
            ],
            "zh": [
                "11月韩国对华出口为306.2亿美元，同比增长154.3%，单月首次突破300亿美元。但仅11月1日至25日的对华半导体出口就达183亿美元（+352%），至少约60%是半导体（CSAI测算）。",
                "出口总额为1,216.4亿美元（+100.2%），创单月历史新高。半导体占比为51.8%，单月首次超过一半。出口增量中约75%来自半导体（CSAI测算）。",
                "剔除半导体的整体出口增长约35%。剔除半导体的对华出口增速看来低于这一水平（估算约24%，CSAI测算），但分国别的品类统计只到25日，尚无法确认，将以12月15日前后公布的关税厅确定统计核实。"
            ]
        },
        "numbers": {
            "ko": [
                "전체 수출 1,216.4억 달러(+100.2%). 월간 역대 최대. 조업일수 23.0일(작년 22.5일), 일평균 52.9억 달러(+96%)",
                "반도체 629.8억 달러(+264.9%), 비중 51.8%. 컴퓨터 71.3억 달러(+410.3%), 석유화학 42.6억 달러(+36.8%), 자동차 62.3억 달러(-2.8%)",
                "대중 306.2억 달러(+154.3%), 대미 262.2억 달러(+153.3%), 아세안 223.5억 달러(+114.3%), 유럽연합 66.4억 달러(+24.4%). 1~25일 기준 대중 반도체 183억 달러(+352%), 대미 반도체 101억 달러(+795%)",
                "수입 730.3억 달러(+42.4%), 무역수지 486.1억 달러 흑자. 1~11월 누계 수출 1조 518억 달러(약 +64%), 무역수지 3,436억 달러 흑자",
                "CSAI 계산: 반도체를 뺀 수출 약 587억 달러, 약 35% 증가(일평균 약 32%). 반도체와 컴퓨터를 함께 빼면 약 22%. 대중 비중 약 25%, 대미 약 22%(반올림된 공표치로 계산한 어림값)"
            ],
            "en": [
                "Total exports $121.64bn (+100.2%), a monthly record. 23.0 working days (22.5 last year); daily average $5.29bn (+96%)",
                "Chips $62.98bn (+264.9%), 51.8% of exports. Computers $7.13bn (+410.3%), petrochemicals $4.26bn (+36.8%), cars $6.23bn (-2.8%)",
                "To China $30.62bn (+154.3%); to the US $26.22bn (+153.3%); to ASEAN $22.35bn (+114.3%); to the EU $6.64bn (+24.4%). In 1–25 November, chips to China $18.3bn (+352%) and chips to the US $10.1bn (+795%)",
                "Imports $73.03bn (+42.4%), trade surplus $48.61bn. Exports for January–November $1,051.8bn (up about 64%), trade surplus $343.6bn",
                "CSAI arithmetic: exports excluding chips about $58.7bn, up about 35% (about 32% on a daily-average basis); excluding chips and computers, about 22%. China about 25% of exports, the US about 22% (approximations from rounded published figures)"
            ],
            "zh": [
                "出口总额1,216.4亿美元（+100.2%），创单月历史新高；工作日23.0天（去年22.5天），日均52.9亿美元（+96%）",
                "半导体629.8亿美元（+264.9%），占比51.8%；计算机71.3亿美元（+410.3%），石化42.6亿美元（+36.8%），汽车62.3亿美元（-2.8%）",
                "对华306.2亿美元（+154.3%），对美262.2亿美元（+153.3%），对东盟223.5亿美元（+114.3%），对欧盟66.4亿美元（+24.4%）；1日至25日对华半导体183亿美元（+352%），对美半导体101亿美元（+795%）",
                "进口730.3亿美元（+42.4%），贸易顺差486.1亿美元；1至11月累计出口10,518亿美元（约+64%），贸易顺差3,436亿美元",
                "CSAI测算：剔除半导体的出口约587亿美元，同比增长约35%（按日均计算约32%）；同时剔除半导体和计算机则约22%；对华占比约25%，对美约22%（依据四舍五入后的公布数据估算）"
            ]
        },
        "reading": {
            "ko": [
                "산업통상부 월간 발표의 나라별 품목 숫자는 1~25일 기준이고 26~30일 실적이 빠져 있습니다. 그래서 ‘반도체를 뺀 대중 수출’은 범위로만 계산했습니다. 26~30일의 대중 반도체 증가율이 1~25일과 같다고 보면, 이 닷새 동안 약 22억 달러 넘게 나갔을 때 증가율은 반도체를 뺀 전체 수출(약 35%)보다 낮습니다. 조업일수에 비례해 어림하면 약 24%입니다(CSAI 계산, 어림값). 수출은 월말에 몰리는 편이라 실제는 더 낮을 가능성이 큽니다.",
                "통계는 금액입니다. 석유화학 수출액은 36.8% 늘었지만 물량은 3.7% 줄었고 단가가 42.1% 올랐습니다. 석유화학은 중국 비중이 큰 품목입니다. D램 고정거래가격(DDR5 16Gb)은 11월 51달러로 올해 중반보다 높고, 낸드(128Gb)는 10월 30.6달러에서 11월 28.2달러로 내렸습니다. 조업일수는 0.5일 많았지만 일평균으로도 96% 늘었고, 작년 11월 수출도 8.4% 늘었으니 기저효과도 아닙니다.",
                "반대 방향을 가리키는 내용도 있습니다. 산업통상부는 대중 수출이 는 요인으로 반도체·컴퓨터와 함께 농수산식품·화장품·생활용품 같은 소비재의 호조를 들었습니다. 다만 금액은 작습니다. 화장품 수출은 모든 나라를 합쳐 14.5억 달러, 농수산식품은 11.9억 달러입니다."
            ],
            "en": [
                "In the ministry's monthly release, product figures by country cover 1–25 November and leave out the last five days. So we could give only a range for exports to China excluding chips. Assume chip exports to China grew at the same rate in 26–30 November as in 1–25 November. Then, if more than about $2.2bn of chips went to China in those five days, growth was below that of total exports excluding chips (about 35%). Scaled by working days, it is about 24% (CSAI arithmetic, an approximation). Exports tend to bunch at the end of the month, so the real figure is probably lower.",
                "The figures are values. Petrochemical exports rose 36.8% in value, but volume fell 3.7% and unit prices rose 42.1%. China is a large market for petrochemicals. The DRAM contract price (DDR5 16Gb) was $51 in November, higher than in mid-year, while the NAND price (128Gb) fell from $30.6 in October to $28.2. There was half a working day more than last year, but the daily average still rose 96%, and exports last November rose 8.4%, so this is not a low base either.",
                "Some evidence points the other way. The ministry said consumer goods such as agri-food products, cosmetics and household goods also did well in China, alongside chips and computers. But the amounts are small. Cosmetics exports to all countries were $1.45bn, and agri-food exports $1.19bn."
            ],
            "zh": [
                "产业通商部月度发布中，分国别的品类数字只统计到25日，不含26日至30日。因此“剔除半导体的对华出口”只能算出区间。假设26日至30日对华半导体出口的增速与1日至25日相同，只要这五天的出口超过约22亿美元，其增速就低于剔除半导体的整体出口（约35%）。按工作日比例估算约为24%（CSAI测算，估算值）。出口往往集中在月末，实际数值很可能更低。",
                "统计的是金额。石化出口额增长36.8%，但数量下降3.7%，单价上涨42.1%。石化是对华占比较高的品类。DRAM合约价（DDR5 16Gb）11月为51美元，高于年中水平；NAND（128Gb）则由10月的30.6美元降至11月的28.2美元。工作日比去年多0.5天，但日均出口仍增长96%；去年11月出口也增长8.4%，因此也不是低基数效应。",
                "也有方向相反的迹象。产业通商部在说明对华出口增长时，除半导体和计算机外，还提到农水产食品、化妆品、生活用品等消费品表现良好。不过金额很小：化妆品对所有国家的出口合计14.5亿美元，农水产食品为11.9亿美元。"
            ]
        },
        "korea": {
            "ko": [
                "‘대중 수출 300억 달러’는 반도체의 기록입니다. 석유화학처럼 금액은 늘고 물량은 준 품목도 있습니다. 반도체 밖 기업이 내년 대중 매출 계획을 수출 총액에 맞춰 잡으면 실제 주문보다 앞서 갈 수 있습니다. 가동률, 재고, 채용은 자기 품목의 주문 물량으로 정해야 합니다. 산업통상부 장관도 반도체 밖 품목의 경쟁력 강화를 과제로 꼽았습니다.",
                "수출의 절반과 무역흑자 486억 달러가 반도체 한 품목에 기대고 있습니다. 한편 에너지 수입은 69.0% 늘었고, 원유는 물량이 0.4% 줄었는데 단가가 73.0% 올랐습니다. 메모리 가격이 꺾일 때 매출과 환율 가정이 어떻게 바뀌는지, 오른 원가를 판매가에 얼마나 옮길 수 있는지 따로 계산해 둘 때입니다."
            ],
            "en": [
                "The $30bn record in exports to China is a chip record. In some products, such as petrochemicals, value rose while volume fell. A company outside chips that sets next year's China sales plan by total exports may run ahead of its real orders. Operating rates, inventory and hiring should follow order volumes for its own products. The trade minister also named stronger competitiveness outside chips as a task ahead.",
                "Half of all exports and a $48.6bn trade surplus now rest on one product. Meanwhile energy imports rose 69.0%; crude oil volume fell 0.4% while its unit price rose 73.0%. This is the time to work out separately how sales and exchange-rate assumptions change if memory prices turn, and how much of the higher cost can be passed on to selling prices."
            ],
            "zh": [
                "“对华出口300亿美元”是半导体的纪录。像石化这样金额增加、数量减少的品类也存在。半导体以外的企业如果按出口总额来定明年的对华销售计划，可能会走在实际订单前面。开工率、库存和招聘应当依据本企业产品的订单数量来定。产业通商部长官也把提升半导体以外品类的竞争力列为今后的课题。",
                "一半的出口和486亿美元的贸易顺差，都靠半导体这一个品类。与此同时，能源进口增长69.0%；原油进口数量下降0.4%，单价却上涨73.0%。现在应当分别测算：存储价格回落时销售和汇率假设如何变化，以及上涨的成本能在多大程度上转嫁到售价。"
            ]
        },
        "judgment": {
            "text": {
                "ko": "11월 대중 수출이 처음 300억 달러를 넘은 것은 중국 내수 회복이 아니라 반도체 때문이며, 반도체를 뺀 대중 수출은 반도체를 뺀 전체 수출보다 느리게 늘었다.",
                "en": "Korea's exports to China passed $30bn for the first time in November because of chips, not because Chinese domestic demand recovered, and exports to China excluding chips grew more slowly than total exports excluding chips.",
                "zh": "11月韩国对华出口首次突破300亿美元，靠的是半导体，而不是中国内需回暖；剔除半导体的对华出口增速低于剔除半导体的整体出口。"
            },
            "invalid": {
                "ko": "12월 15일 무렵 나오는 관세청 11월 확정 통계에서 반도체를 뺀 대중 수출 증가율이 반도체를 뺀 전체 수출 증가율보다 높으면 이 판단을 거둔다.",
                "en": "We withdraw this judgment if the final customs data for November, due around 15 December, show exports to China excluding chips growing faster than total exports excluding chips.",
                "zh": "若12月15日前后公布的关税厅11月确定统计显示，剔除半导体的对华出口增速高于剔除半导体的整体出口，则撤回这一判断。"
            }
        },
        "example": {
            "stats": [
                [
                    "+154.3%",
                    {
                        "ko": "11월 대중 수출 증가",
                        "en": "exports to China in November",
                        "zh": "11月对华出口增长"
                    }
                ],
                [
                    "60%",
                    {
                        "ko": "대중 수출 중 반도체 비중(적어도)",
                        "en": "of exports to China are chips, at least",
                        "zh": "对华出口中半导体占比（至少）"
                    }
                ]
            ],
            "verdict": {
                "ko": "중국 내수 회복이 아니라 반도체가 만든 기록",
                "en": "a chip record, not a recovery in Chinese demand",
                "zh": "是半导体创造的纪录，而非中国内需回暖"
            }
        },
        "exec_q": {
            "ko": [
                "내년 사업계획의 대중 매출 목표는 ‘대중 수출 300억 달러’라는 총액을 보고 잡았는가, 우리 품목의 주문 물량을 보고 잡았는가?",
                "메모리 가격이 내려 수출과 무역흑자가 줄어드는 경우를 내년 환율·자금 계획에 넣어 두었는가?"
            ],
            "en": [
                "Is next year's China sales target based on the $30bn total for exports to China, or on order volumes for your own products?",
                "Does next year's exchange-rate and funding plan include a case in which memory prices fall and exports and the trade surplus shrink?"
            ],
            "zh": [
                "贵公司明年的对华销售目标，是依据“对华出口300亿美元”这一总额制定的，还是依据本公司产品的订单数量制定的？",
                "明年的汇率和资金计划中，是否考虑了存储价格回落、出口和贸易顺差随之减少的情形？"
            ]
        },
        "next": {
            "ko": [
                "12월 15일 무렵 관세청 11월 확정 통계에서 반도체를 뺀 대중 수출이 반도체를 뺀 전체 수출(약 35%)보다 빠르게 늘었는지. 이번 판단의 무효화 조건입니다.",
                "12월 중순 무렵 한국은행 11월 수출물가·무역지수에서 D램 가격과 수출물량이 함께 오르는지, 낸드 고정가격이 12월에도 내리는지",
                "12월 11일 무렵 관세청 12월 1~10일 통계에서 대중 수출 증가율과 반도체 비중이 이어지는지"
            ],
            "en": [
                "Whether exports to China excluding chips grew faster than total exports excluding chips (about 35%) in the final customs data for November, due around 15 December. This is the invalidation condition of this issue's judgment.",
                "Whether DRAM prices and export volumes rise together in the Bank of Korea's November export price and trade indexes, due around mid-December, and whether the NAND contract price falls again in December",
                "Whether growth in exports to China and the chip share hold in the customs release for 1–10 December, due around 11 December"
            ],
            "zh": [
                "12月15日前后公布的关税厅11月确定统计中，剔除半导体的对华出口增速是否快于剔除半导体的整体出口（约35%）。这是本期判断的失效条件。",
                "12月中旬前后韩国银行11月出口物价与贸易指数中，DRAM价格与出口数量是否同步上升，以及NAND合约价12月是否继续回落",
                "12月11日前后关税厅12月1至10日统计中，对华出口增速和半导体占比能否延续"
            ]
        },
        "sources": [
            [
                "The Korea Times",
                "https://www.koreatimes.co.kr/economy/20261201/koreas-monthly-exports-hit-1216-bil-in-november-on-record-chip-sales"
            ],
            [
                "글로벌이코노믹",
                "https://www.g-enews.com/article/Industry/2026/12/20261201105123674827fa31d75c_1"
            ],
            [
                "뉴시스(뉴스통 게재)",
                "https://www.newstong.co.kr/view3.aspx?seq=14852265"
            ],
            [
                "헤럴드경제",
                "https://biz.heraldcorp.com/article/10955002"
            ],
            [
                "아주프레스",
                "https://www.ajupress.com/view/20261201100229277"
            ],
            [
                "지디넷코리아",
                "https://zdnet.co.kr/view/?no=20261201113151"
            ],
            [
                "파이낸셜뉴스",
                "https://www.fnnews.com/news/202612010903219420"
            ],
            [
                "산업통상부 2026년 10월 수출입 동향",
                "https://www.motir.go.kr/attach/down/095a2dda9c864e1d90d751f7668a1117/4b9e478693e904949a18e5ab0b8307e4/9a9db098b587ee18b321c826f3707a49"
            ],
            [
                "산업통상부 2025년 11월 수출입 동향",
                "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/171276/view"
            ]
        ],
        "source_pre": {
            "ko": "산업통상부 2026년 11월 수출입 동향(2026.12.1)을 전한 보도와 산업통상부의 지난 발표 자료: ",
            "en": "Reports of the trade ministry's November 2026 release (1 Dec 2026), and earlier ministry releases: ",
            "zh": "转引韩国产业通商部2026年11月进出口动向（2026.12.1）的报道及该部此前发布的资料："
        },
        "source_post": {
            "ko": ". 비중, 반도체 제외 수치, 대중 수출 중 반도체 비중과 증가율 범위는 CSAI 계산입니다.",
            "en": ". Shares, ex-chip figures, the chip share of exports to China and the growth range are CSAI arithmetic.",
            "zh": "。占比、剔除半导体的数值、对华出口中半导体占比及增速区间为CSAI测算。"
        }
    },
    {
        "id": "2026-11-20",
        "asof": "2026-11-23",
        "period": {
            "ko": "2026년 11월 1~20일 통계",
            "en": "1–20 November 2026",
            "zh": "2026年11月1至20日"
        },
        "title": {
            "ko": "대중 수출 급증은 20일까지 이어졌다. 늘어난 수출의 약 4분의 3은 반도체다",
            "en": "The surge in exports to China held through day 20. About three-quarters of the export gain is chips",
            "zh": "对华出口激增延续至20日，出口增量约四分之三来自半导体"
        },
        "basis": {
            "ko": "기준일 2026년 11월 23일 · 관세청 11월 1~20일 수출입 현황(11월 23일 발표)",
            "en": "As of 23 November 2026 · Korea Customs Service release for 1–20 November (published 23 November)",
            "zh": "基准日：2026年11月23日 · 韩国关税厅11月1至20日进出口现况（11月23日发布）"
        },
        "points": {
            "ko": [
                "11월 1~20일 대중 수출은 200억 달러로 1년 전보다 145.6% 늘었습니다. 1~10일의 증가율(148%)이 거의 그대로 이어졌습니다.",
                "같은 기간 전체 수출은 약 390억 달러 늘었고, 그 가운데 약 287억 달러(약 74%)가 반도체입니다(CSAI 계산). 반도체 비중은 49.7%로 1~10일과 같습니다.",
                "반도체를 뺀 수출도 약 36% 늘었지만(CSAI 계산), 그중 얼마가 중국으로 갔는지는 20일 통계로 알 수 없습니다. 대중 수출 급증을 중국 내수 회복으로 읽을 근거는 이번에도 없습니다."
            ],
            "en": [
                "Korea's exports to China in 1–20 November were $20.0bn, up 145.6% from a year earlier. Growth was almost the same as in 1–10 November (148%).",
                "Total exports rose by about $39.0bn in the period, and about $28.7bn of that (about 74%) was chips (CSAI arithmetic). Chips made up 49.7% of exports, the same share as in 1–10 November.",
                "Exports excluding chips also rose about 36% (CSAI arithmetic), but the 20-day release does not show how much of that went to China. It again gives no evidence that the jump in exports to China is a recovery in Chinese domestic demand."
            ],
            "zh": [
                "11月1日至20日，韩国对华出口为200亿美元，同比增长145.6%，与1日至10日的增速（148%）几乎持平。",
                "同期出口总额增加约390亿美元，其中约287亿美元（约74%）来自半导体（CSAI测算）。半导体占比为49.7%，与1日至10日相同。",
                "剔除半导体的出口也增长约36%（CSAI测算）。但其中有多少流向中国，二十日统计无从得知。这一次同样没有出现可以把对华出口激增解读为中国内需回暖的依据。"
            ]
        },
        "numbers": {
            "ko": [
                "전체 수출 774억 달러(+101.5%). 1~20일 기준 역대 최대. 일평균 48.4억 달러(+95.2%)",
                "반도체 385억 달러(+294.4%). 비중 49.7%, 1년 전보다 24.3%포인트 상승",
                "대중 수출 200억 달러(+145.6%), 대미 수출 164억 달러(+142.7%). 대만 +149.7%, 베트남 +85.8%, 유럽연합 +25.7%",
                "수입 503억 달러(+39.4%), 무역수지 271억 달러 흑자. 올해 누계 수출 1조 76억 달러(+63.2%). 11월 19일 처음 1조 달러를 넘음",
                "CSAI 계산: 반도체를 뺀 수출 약 389억 달러, 약 36% 증가(일평균 약 32%). 대중 비중 약 26%, 대미 약 21%(반올림된 공표치로 계산한 어림값)"
            ],
            "en": [
                "Total exports $77.4bn (+101.5%), a record for the first 20 days of a month. Daily average $4.84bn (+95.2%)",
                "Chips $38.5bn (+294.4%), 49.7% of exports, up 24.3 points from a year earlier",
                "To China $20.0bn (+145.6%); to the US $16.4bn (+142.7%). Taiwan +149.7%, Vietnam +85.8%, the EU +25.7%",
                "Imports $50.3bn (+39.4%), trade surplus $27.1bn. Exports for the year to date $1,007.6bn (+63.2%); they passed $1 trillion for the first time on 19 November",
                "CSAI arithmetic: exports excluding chips about $38.9bn, up about 36% (about 32% on a daily-average basis). China about 26% of exports, the US about 21% (approximations from rounded published figures)"
            ],
            "zh": [
                "出口总额774亿美元（+101.5%），创月度前20日历史新高；日均48.4亿美元（+95.2%）",
                "半导体385亿美元（+294.4%），占比49.7%，同比上升24.3个百分点",
                "对华出口200亿美元（+145.6%），对美出口164亿美元（+142.7%）；对台湾地区+149.7%，对越南+85.8%，对欧盟+25.7%",
                "进口503亿美元（+39.4%），贸易顺差271亿美元；今年累计出口10,076亿美元（+63.2%），于11月19日首次突破1万亿美元",
                "CSAI测算：剔除半导体的出口约389亿美元，同比增长约36%（按日均计算约32%）；对华占比约26%，对美约21%（依据四舍五入后的公布数据估算）"
            ]
        },
        "reading": {
            "ko": [
                "관세청 통계는 금액입니다. 한국은행 10월 수출물가지수에서 D램은 1년 전보다 199.4% 올랐습니다. 같은 물량을 팔아도 금액이 약 세 배가 됩니다. 다만 10월 수출물량지수도 43.9% 올라 역대 가장 큰 폭이었습니다. 금액 증가가 모두 가격은 아닙니다.",
                "증가율이 높은 곳은 대만, 중국, 미국, 베트남이고 유럽연합은 25.7%에 그쳤습니다. 반도체가 많이 가는 시장과 그렇지 않은 시장의 차이로 보입니다. 다만 20일 통계에는 나라별 품목 내역이 없어 ‘반도체를 뺀 대중 수출’과 ‘반도체를 뺀 전체 수출’을 견주지 못했습니다. 12월 1일 월간 통계에서 합니다.",
                "조업일수가 작년보다 0.5일 많았지만 일평균으로도 95.2% 늘었습니다. 작년 같은 기간 수출도 8.2% 늘었으니 기저효과도 아닙니다. 반도체에 더해 컴퓨터 주변기기(+330.6%)와 석유제품(+91.9%)까지 빼면 증가율은 약 21%입니다(CSAI 계산). 컴퓨터 주변기기에는 SSD처럼 메모리가 들어간 제품이 많고, 석유제품은 유가를 따라 움직입니다."
            ],
            "en": [
                "Customs figures are values. In the Bank of Korea's export price index for October, DRAM prices were up 199.4% from a year earlier. The same volume now brings in about three times the value. But the export volume index also rose 43.9% in October, its largest rise on record. Not all of the gain in value is price.",
                "Growth was highest to Taiwan, China, the US and Vietnam. To the EU it was only 25.7%. This looks like the gap between markets that take many chips and markets that do not. But the 20-day release has no product breakdown by country, so we could not compare exports to China excluding chips with total exports excluding chips. We will do so with the monthly data on 1 December.",
                "There was half a working day more than last year, but the daily average still rose 95.2%. Exports in the same period last year rose 8.2%, so this is not a low base either. Take out computer peripherals (+330.6%) and petroleum products (+91.9%) as well as chips, and growth is about 21% (CSAI arithmetic). Many computer peripherals, such as SSDs, contain memory, and petroleum products follow oil prices."
            ],
            "zh": [
                "关税厅的统计是金额。韩国银行10月出口物价指数显示，DRAM价格同比上涨199.4%，也就是说，即使出口数量不变，金额也会变成约三倍。不过，10月出口数量指数也上升43.9%，升幅为历史最高。金额的增加不能全部归因于价格。",
                "增速高的是台湾地区、中国、美国和越南，对欧盟只增长25.7%。这看起来是半导体流向多的市场与流向少的市场之间的差别。不过，二十日统计没有分国别的品类明细，因此这次无法比较“剔除半导体的对华出口”与“剔除半导体的整体出口”，将在12月1日的月度统计中进行。",
                "工作日比去年多0.5天，但日均出口仍增长95.2%。去年同期出口也增长8.2%，因此也不是低基数效应。除半导体外，再剔除计算机周边设备（+330.6%）和石油制品（+91.9%），增速约为21%（CSAI测算）。计算机周边设备中有不少像固态硬盘（SSD）这样含有存储芯片的产品，石油制品则随油价波动。"
            ]
        },
        "korea": {
            "ko": [
                "수출 1조 달러, 일평균 48억 달러 같은 기록을 끌어올린 것은 반도체입니다. 반도체 밖 기업이 수출 총액이나 대중 수출 총액을 근거로 투자와 채용을 늘리면 실제 주문보다 앞서 갈 수 있습니다. 자기 품목의 주문 물량과 단가를 따로 봐야 합니다.",
                "수입도 39.4% 늘었고, 원유(+83.4%)와 가스(+93.9%)의 증가가 큽니다. 수출 호황과 원가 부담이 함께 커지고 있습니다. 에너지와 원재료 비중이 큰 기업은 원가 상승분을 판매가에 얼마나 옮길 수 있는지, 조달 계약의 가격 조건은 어떤지 점검할 때입니다."
            ],
            "en": [
                "Chips are what lifted records such as $1 trillion in exports and a $4.8bn daily average. A company outside chips that expands investment and hiring on the strength of total exports, or of total exports to China, may run ahead of its real orders. It should look at order volumes and prices for its own products.",
                "Imports also rose 39.4%, with large increases in crude oil (+83.4%) and gas (+93.9%). The export boom and cost pressure are growing together. Companies with large energy and raw-material costs should check how much of the cost increase they can pass on to selling prices, and what the price terms in their supply contracts are."
            ],
            "zh": [
                "把出口推上1万亿美元、日均48亿美元这些纪录的是半导体。半导体以外的企业如果以出口总额或对华出口总额为依据扩大投资和招聘，可能会走在实际订单前面，应当单独看本企业产品的订单数量和单价。",
                "进口也增长39.4%，其中原油（+83.4%）和天然气（+93.9%）增幅较大。出口繁荣与成本压力同时加大。能源和原材料占比高的企业，现在应当检查成本上涨能在多大程度上转嫁到售价，以及采购合同的价格条款。"
            ]
        },
        # 이번 호에는 새 판단이 없어 "judgment" 를 넣지 않았다.
        # "example" 도 넣지 않았다: 첫 화면 사례 상자의 마지막 칸에는 '판단' 표지가 자동으로 붙는데,
        # 판단이 없는 호를 어떻게 보일지 원장 확인 전이라 첫 화면은 지난 호(11월 1~10일) 상자를 그대로 쓴다.
        "exec_q": {
            "ko": [
                "중국 거래처로 가는 우리 제품은 중국 안에서 쓰이는가, 조립돼 다른 나라로 다시 나가는가?",
                "오른 에너지·원재료 값을 판매가에 얼마나 옮기고 있는가? 옮기지 못한 몫은 누가 지고 있는가?"
            ],
            "en": [
                "Are your products shipped to Chinese customers used inside China, or assembled and exported again to other countries?",
                "How much of the higher energy and raw-material cost are you passing on to selling prices? Who is bearing the part you cannot pass on?"
            ],
            "zh": [
                "发往中国客户的本公司产品，是在中国境内使用，还是经组装后再出口到其他国家？",
                "上涨的能源和原材料成本，有多少转嫁到了售价？无法转嫁的部分由谁承担？"
            ]
        },
        "next": {
            "ko": [
                "12월 1일 산업통상부 11월 수출입 동향에서 반도체를 뺀 대중 수출이 반도체를 뺀 전체 수출보다 빠르게 늘었는지. 지난 호 판단의 무효화 조건입니다.",
                "12월 중순 무렵 한국은행 11월 수출물가·무역지수에서 D램 가격과 수출물량이 함께 오르는지",
                "11월 월간 반도체 비중이 50%를 넘는지. 1조 달러를 넘은 시점의 누계 반도체 비중은 보도마다 달라 관세청 자료로 확인하겠습니다."
            ],
            "en": [
                "Whether exports to China excluding chips grew faster than total exports excluding chips in the trade ministry's November figures on 1 December. This is the invalidation condition of our previous judgment.",
                "Whether DRAM prices and export volumes rise together again in the Bank of Korea's November export price and trade indexes, due around mid-December",
                "Whether chips pass 50% of exports for November as a whole. Reports differ on the chip share of year-to-date exports when the $1 trillion mark was passed; we will confirm it from customs data."
            ],
            "zh": [
                "12月1日产业通商部11月进出口动向中，剔除半导体的对华出口增速是否快于剔除半导体的整体出口。这是上一期判断的失效条件。",
                "12月中旬前后韩国银行11月出口物价与贸易指数中，DRAM价格与出口数量是否继续同步上升",
                "11月全月半导体占比是否超过50%。突破1万亿美元时的累计半导体占比，各家报道不一，将以关税厅资料核实。"
            ]
        },
        "sources": [
            [
                "아주경제",
                "https://www.ajunews.com/view/20261123092143955"
            ],
            [
                "포인트경제",
                "https://www.pointe.co.kr/news/articleView.html?idxno=88212"
            ],
            [
                "The Korea Times",
                "https://www.koreatimes.co.kr/economy/others/20261123/exports-more-than-double-in-1st-20-days-of-november-with-chip-shipments-surging-to-new-high"
            ],
            [
                "메트로신문",
                "https://www.metroseoul.co.kr/article/20261112500417"
            ],
            [
                "EBN",
                "https://www.ebn.co.kr/news/articleView.html?idxno=1731501"
            ],
            [
                "KDI 경제교육·정보센터",
                "https://eiec.kdi.re.kr/policy/materialView.do?num=273703"
            ]
        ],
        "source_pre": {
            "ko": "관세청 발표(2026.11.23)와 한국은행 10월 수출물가·무역지수(2026.11.13)를 전한 보도, 그리고 지난해 같은 기간 통계: ",
            "en": "Reports of the Korea Customs Service release (23 Nov 2026) and the Bank of Korea's October price and trade indexes (13 Nov 2026), and last year's release for the same period: ",
            "zh": "转引韩国关税厅数据（2026.11.23）与韩国银行10月出口物价、贸易指数（2026.11.13）的报道及去年同期统计："
        },
        "source_post": {
            "ko": ". 비중, 반도체 제외 수치, 증가분에서 반도체가 차지하는 몫은 CSAI 계산입니다.",
            "en": ". Shares, ex-chip figures and the chip share of the gain are CSAI arithmetic.",
            "zh": "。占比、剔除半导体的数值及半导体在增量中的比重为CSAI测算。"
        }
    },
    {
        "id": "2026-11-10",
        "anchor": "flash-2026-11",
        "asof": "2026-11-15",
        "period": {
            "ko": "2026년 11월 1~10일 통계",
            "en": "1–10 November 2026",
            "zh": "2026年11月1至10日"
        },
        "title": {
            "ko": "반도체가 끌어올린 대중 수출, 중국 수요로 읽으면 안 되는 이유",
            "en": "Chips lifted exports to China. Why that is not Chinese demand",
            "zh": "半导体拉高了对华出口：为什么不能把它读成中国需求"
        },
        "basis": {
            "ko": "기준일 2026년 11월 15일 · 관세청 11월 1~10일 수출입 현황(11월 11일 발표)",
            "en": "As of 15 November 2026 · Korea Customs Service release for 1–10 November (published 11 November)",
            "zh": "基准日：2026年11月15日 · 韩国关税厅11月1至10日进出口现况（11月11日发布）"
        },
        "points": {
            "ko": [
                "11월 1~10일 대중 수출은 91.6억 달러로 1년 전보다 148% 늘었습니다.",
                "같은 기간 반도체 수출이 331.2% 늘어 전체 수출의 49.7%를 차지했습니다. 대중 수출 급증도 반도체가 끌었을 가능성이 큽니다.",
                "그래서 이 숫자를 ‘중국 내수가 살아났다’는 신호로 읽기는 이릅니다. 가격이 오른 것인지 물량이 늘어난 것인지를 갈라 봐야 합니다."
            ],
            "en": [
                "Korea's exports to China in 1–10 November were $9.16bn, up 148% from a year earlier.",
                "Chip exports rose 331.2% in the same period and made up 49.7% of all exports, so chips probably drove the jump in shipments to China as well.",
                "It is too early to read this as a recovery in Chinese domestic demand. Price and volume have to be separated first."
            ],
            "zh": [
                "11月1日至10日，韩国对华出口为91.6亿美元，同比增长148%。",
                "同期半导体出口增长331.2%，占全部出口的49.7%，对华出口的激增很可能同样由半导体带动。",
                "因此，把这一数字解读为“中国内需回暖”为时尚早，必须先区分价格与数量。"
            ]
        },
        "numbers": {
            "ko": [
                "전체 수출 335억 달러(+111.9%). 11월 1~10일 기준 역대 최대",
                "반도체 166억 달러(+331.2%). 비중 49.7%, 1년 전보다 25.3%포인트 상승",
                "대중 수출 91.6억 달러(+148%), 대미 수출 67.9억 달러(+163.6%)",
                "수입 247억 달러, 무역수지 88억 달러 흑자. 올해 누계 수출 9,636억 달러",
                "CSAI 계산: 대중 비중 약 27%, 대미 약 20%. 반도체를 뺀 수출은 약 169억 달러로 1년 전보다 40% 남짓 증가(반올림된 공표치로 계산한 어림값)"
            ],
            "en": [
                "Total exports $33.5bn (+111.9%), a record for 1–10 November",
                "Chips $16.6bn (+331.2%), 49.7% of exports, up 25.3 points from a year earlier",
                "To China $9.16bn (+148%); to the US $6.79bn (+163.6%)",
                "Imports $24.7bn, trade surplus $8.8bn; exports for the year to date $963.6bn",
                "CSAI arithmetic: China about 27% of exports, the US about 20%; exports excluding chips about $16.9bn, up a little over 40% (an approximation from rounded published figures)"
            ],
            "zh": [
                "出口总额335亿美元（+111.9%），创11月1至10日历史新高",
                "半导体166亿美元（+331.2%），占比49.7%，同比上升25.3个百分点",
                "对华出口91.6亿美元（+148%），对美出口67.9亿美元（+163.6%）",
                "进口247亿美元，贸易顺差88亿美元；今年累计出口9,636亿美元",
                "CSAI测算：对华占比约27%，对美约20%；剔除半导体的出口约169亿美元，同比增长40%出头（依据四舍五入后的公布数据估算）"
            ]
        },
        "reading": {
            "ko": [
                "대중 수출 증가율(148%)은 전체(111.9%)보다 높지만 반도체(331.2%)보다는 한참 낮습니다. 반도체를 빼면 전체 수출 증가율은 40% 안팎으로 내려옵니다. 대중 수출도 같은 구조일 가능성이 큽니다.",
                "메모리 가격이 오르면 같은 물량을 팔아도 수출액은 늘어납니다. 금액이 늘었다고 중국이 더 많이 사 갔다고 읽을 수는 없습니다.",
                "10일 통계에는 나라별 품목 내역과 물량이 없습니다. 조업일수 차이도 걸러지지 않았습니다. 가격 효과와 물량 효과는 월간 확정치에서 갈라 보겠습니다."
            ],
            "en": [
                "Growth to China (148%) is above the total (111.9%) but far below chips (331.2%). Excluding chips, total export growth falls to around 40%, and shipments to China probably have the same structure.",
                "When memory prices rise, export value rises even on the same volume. A higher value does not mean China bought more.",
                "The ten-day release has no product breakdown by country, no volumes and no working-day adjustment. We will separate price and volume effects in the monthly data."
            ],
            "zh": [
                "对华出口增速（148%）高于整体（111.9%），但远低于半导体（331.2%）。剔除半导体后，整体出口增速降至40%左右，对华出口很可能是同样的结构。",
                "存储芯片价格上涨时，即使数量不变，出口额也会增加。金额增加不等于中国买得更多。",
                "十日统计没有分国别的品类明细和数量，也未剔除工作日差异。价格效应与数量效应将在月度确定值中拆分。"
            ]
        },
        "korea": {
            "ko": [
                "대중 수출이 좋아 보이는 것은 ‘반도체가 좋다’는 뜻에 가깝습니다. 석유화학, 철강, 일반기계처럼 중국 수요에 기대는 업종은 이 숫자를 회복의 근거로 삼기 어렵습니다.",
                "수출의 절반이 한 품목에서 나옵니다. 메모리 가격이 꺾이면 대중 수출과 무역수지가 함께 흔들립니다. 가격·조달·투자 계획에서 반도체 경기와 중국 수요를 따로 놓고 봐야 합니다."
            ],
            "en": [
                "Strong exports to China mostly mean strong chips. Sectors that depend on Chinese demand, such as petrochemicals, steel and general machinery, cannot take this figure as evidence of recovery.",
                "Half of all exports now come from one product. If memory prices turn, exports to China and the trade balance move together. Plans for pricing, sourcing and investment should treat the chip cycle and Chinese demand separately."
            ],
            "zh": [
                "对华出口看起来强劲，更接近“半导体强劲”的意思。石化、钢铁、一般机械等依赖中国需求的行业，难以把这一数字当作回暖的依据。",
                "一半的出口来自单一品类。存储价格一旦回落，对华出口与贸易收支将同时波动。在定价、采购和投资计划中，应把半导体景气与中国需求分开看。"
            ]
        },
        "judgment": {
            "text": {
                "ko": "11월 초 대중 수출 급증은 중국 내수 회복이 아니라 반도체 가격 효과가 이끈 것이다.",
                "en": "The surge in Korea's exports to China in early November was driven by chip prices, not by a recovery in Chinese domestic demand.",
                "zh": "11月初韩国对华出口激增，是半导体价格效应带动的，而不是中国内需回暖。"
            },
            "invalid": {
                "ko": "12월 1일 월간 통계에서 반도체를 뺀 대중 수출이 반도체를 뺀 전체 수출보다 빠르게 늘면 이 판단을 거둔다.",
                "en": "We withdraw this judgment if the monthly data on 1 December show exports to China excluding chips growing faster than total exports excluding chips.",
                "zh": "若12月1日的月度统计显示剔除半导体的对华出口增速快于剔除半导体的整体出口，则撤回这一判断。"
            }
        },
        "substack": "https://csai2026.substack.com/p/chips-lifted-exports-to-china-why",
        "example": {
            "stats": [
                ["+148%", {"ko": "대중 수출 증가", "en": "exports to China", "zh": "对华出口增长"}],
                ["49.7%", {"ko": "전체 수출 중 반도체 비중", "en": "chips' share of all exports", "zh": "半导体占出口比重"}]
            ],
            "verdict": {"ko": "중국 수요 회복이 아니라 반도체 가격 효과", "en": "chip prices, not a recovery in Chinese demand", "zh": "是半导体价格效应，而非中国需求回暖"}
        },
        "exec_q": {
            "ko": [
                "우리 회사의 대중 매출 증가는 단가 상승 때문인가, 주문 물량 증가 때문인가?",
                "중국 고객의 주문이 반도체 밖 품목에서도 늘고 있는가?"
            ],
            "en": [
                "Is your company's growth in sales to China coming from higher prices or from larger order volumes?",
                "Are Chinese customers ordering more of products other than chips?"
            ],
            "zh": [
                "贵公司对华销售增长来自单价上涨，还是订单数量增加？",
                "中国客户在半导体以外的品类上是否也在增加订单？"
            ]
        },
        "next": {
            "ko": [
                "11월 1~20일 통계에서 대중 수출 증가율이 이어지는지",
                "12월 1일 월간 수출입 동향에서 반도체를 뺀 대중 수출이 얼마나 늘었는지. 이 숫자가 반도체를 뺀 전체 수출보다 빠르게 늘면 ‘중국 수요 회복’ 해석에 힘이 실립니다.",
                "연간 수출 1조 달러를 넘는 시점과 그때의 반도체 비중"
            ],
            "en": [
                "Whether growth to China holds in the 1–20 November release",
                "How much exports to China excluding chips grew in the monthly data due on 1 December. If they grow faster than total exports excluding chips, the case for a recovery in Chinese demand strengthens.",
                "When annual exports pass $1 trillion, and the chip share at that point"
            ],
            "zh": [
                "11月1至20日统计中对华出口增速能否延续",
                "12月1日月度进出口动向中，剔除半导体的对华出口增长多少。若其增速快于剔除半导体的整体出口，“中国需求回暖”的解读将更有说服力。",
                "年度出口突破1万亿美元的时点及届时的半导体占比"
            ]
        },
        "sources": [
            [
                "The Korea Times",
                "https://www.koreatimes.co.kr/economy/others/20261111/exports-more-than-double-in-1st-10-days-of-november"
            ],
            [
                "Korea JoongAng Daily",
                "https://www.koreajoongangdaily.com/business/exports-more-than-double-in-1st-10-days-of-november/12966595"
            ]
        ],
        "source_pre": {
            "ko": "관세청 발표를 전한 ",
            "en": "Korea Customs Service figures as reported by ",
            "zh": "转引韩国关税厅数据的"
        },
        "source_post": {
            "ko": " 보도(2026.11.11). 비중과 반도체 제외 수치는 CSAI 계산입니다.",
            "en": " (11 Nov 2026). Shares and ex-chip figures are CSAI arithmetic.",
            "zh": "报道（2026.11.11）。占比与剔除半导体的数值为CSAI测算。"
        }
    }
]
