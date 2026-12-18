# -*- coding: utf-8 -*-
"""하위 페이지: 연구원 소개, 연구·분석, 거시경제연구소, 기업 자문, 아카데미, 글로벌 협력, 뉴스·자료,
연구소장's Insight, 문의, 정책."""
from core import *
from content import *
import archive_view
from archive import DEEPDIVE_NEXT








# ── 연구원 소개 ────────────────────────────────────────────────






def speaking_record():
    """강연·자문 이력: 분야별 대표 기관 + 연도별 목록. 원장이 2026-11-18 전부 '맞음'으로 확인한 것만."""
    groups = [
        (L("언론 기고", "Newspaper columns", "媒体专栏"),
         [L("조선일보", "Chosun Ilbo", "朝鲜日报"), L("매일경제", "Maeil Business Newspaper", "每日经济新闻"), L("한국경제", "Korea Economic Daily", "韩国经济新闻"),
          L("서울신문 「열린세상」", "Seoul Shinmun", "首尔新闻"), L("아주경제 「안유화 칼럼」", "Aju Business Daily", "亚洲经济"), L("내일신문 「금요논단」", "Naeil Shinmun", "明日新闻")]),
        (L("기업 초청 강연", "Corporate talks", "企业邀请演讲"), ["삼성전자" if C.lang == "ko" else "Samsung Electronics", "POSCO" if C.lang != "ko" else "포스코", "LG", "SK"]),
        (L("금융·국책·공공기관", "Financial and public institutions", "金融与公共机构"),
         [L("신한은행", "Shinhan Bank", "新韩银行"), L("한국금융연구원", "Korea Institute of Finance", "韩国金融研究院"), L("국회 의원 경제세미나", "National Assembly economic seminar", "国会议员经济研讨会")]),
        (L("지방정부·경제단체", "Local governments and business associations", "地方政府与经济团体"),
         [L("장성군 장성아카데미", "Jangseong County", "长城郡"), L("의정부시", "Uijeongbu City", "议政府市"), L("양산상공회의소", "Yangsan Chamber of Commerce", "梁山商工会议所"), L("각 지역 상공회의소", "Regional chambers of commerce", "各地商工会议所")]),
        (L("포럼·교육기관", "Forums and schools", "论坛与教育机构"),
         [L("조선비즈 글로벌경제·투자포럼", "ChosunBiz Global Economy & Investment Forum", "朝鲜Biz全球经济投资论坛"), L("뉴스핌·인민망 한중 공동포럼", "Newspim–People's Daily Korea–China Forum", "Newspim·人民网韩中论坛"),
          L("동북아 CEO 경제협력 포럼", "Northeast Asia CEO Economic Cooperation Forum", "东北亚CEO经济合作论坛"), L("한국일보 한국아카데미", "Hankook Ilbo Korea Academy", "韩国日报韩国学院"), L("서울과학종합대학원(aSSIST)", "aSSIST", "aSSIST")]),
        (L("방송", "Broadcast", "广播电视"), [L("tvN 「미래수업」", "tvN Future Class", "tvN《未来课堂》"), L("KBS 「홍사훈의 경제쇼」", "KBS radio economy show", "KBS广播经济节目"), L("연합인포맥스 「안유화 쇼」", "Yonhap Infomax An Yuhua Show", "联合Infomax《安玉花秀》")]),
        (L("자문·위원", "Advisory roles", "顾问与委员"),
         [L("현대자동차연구소 중국경제포럼", "Hyundai Motor Research Institute China forum", "现代汽车研究所中国经济论坛"), L("현대제철 스틸포럼", "Hyundai Steel forum", "现代制铁钢铁论坛"),
          L("청도시·부산시 금융자문관", "Financial adviser to Qingdao and Busan", "青岛市·釜山市金融顾问"), L("법무법인 율촌 중국팀 고문", "Adviser, Yulchon LLC China team", "律村律师事务所中国团队顾问"), L("한국예탁결제원 객원연구위원", "Visiting fellow, Korea Securities Depository", "韩国预托结算院客座研究员")]),
    ]
    rows = "".join(f'<div class="sp-row"><b>{g}</b><div class="chips">{"".join(f"<span>{x}</span>" for x in xs)}</div></div>' for g, xs in groups)
    dated = [
        ("2013.10", L("뉴스핌·인민망 한중 공동포럼 주제발표 ‘중국 금융시장 개방, 어떻게 잡을 것인가’", "Newspim–People's Daily Korea–China Forum: opening of China's financial markets", "Newspim·人民网韩中论坛主题发言"), "https://newspim.com/news/view/20131029000886"),
        ("2016.04", L("서울신문 「열린세상」 ‘중국 부채위기를 어떻게 봐야 하나’", "Seoul Shinmun column on China's debt", "首尔新闻专栏：如何看待中国债务危机"), "https://m.seoul.co.kr/news/2016/04/28/20160428030007"),
        ("2017", L("서울과학종합대학원(aSSIST) ‘일대일로 전략’ 강연", "aSSIST lecture on the Belt and Road", "aSSIST“一带一路战略”演讲"), "https://m.sedaily.com/NewsVIew/1OJRFLFA7F"),
        ("2019–2021", L("아주경제 「안유화 칼럼」 연재", "Aju Business Daily column series", "亚洲经济专栏连载"), "https://www.ajunews.com/view/20210426141616737"),
        ("2020", L("조선비즈 「2020 글로벌경제·투자포럼」 연사", "Speaker, ChosunBiz Global Economy & Investment Forum 2020", "朝鲜Biz 2020全球经济投资论坛演讲嘉宾"), "https://sites.google.com/chosunbiz.com/weekly/%EC%97%B0%EC%82%AC%EC%86%8C%EA%B0%9C/%EC%95%88%EC%9C%A0%ED%99%94"),
        ("2021.01", L("tvN 「미래수업」 ‘Made in China의 반격’", "tvN Future Class: Made in China strikes back", "tvN《未来课堂》"), "https://www.youtube.com/watch?v=dyoY26jaFZA"),
        ("2023.09", L("국회 제10차 국회의원 경제세미나 ‘중국 경제의 흐름과 한국의 미래’", "National Assembly economic seminar: China's economy and Korea's future", "国会第10次议员经济研讨会演讲"), "https://news.nate.com/view/20230907n04642"),
        ("2023.11", L("재일조선족경영자협회 초청 도쿄 특강", "Invited lecture in Tokyo", "东京邀请讲座"), "https://www.dbanews.com/news/articleView.html?idxno=46123"),
        ("2024.03", L("양산상공회의소 CEO세미나 ‘글로벌 공급망 변화와 한국기업의 대응’", "Yangsan Chamber of Commerce CEO seminar on global supply chains", "梁山商工会议所CEO研讨会：全球供应链变化"), "http://www.gndomin.com/news/articleView.html?idxno=387783"),
        ("2025.06", L("제10회 동북아 CEO 경제협력 포럼 기조연설", "Keynote, 10th Northeast Asia CEO Economic Cooperation Forum", "第十届东北亚CEO经济合作论坛主旨演讲"), "https://www.tokenpost.kr/news/insights/267484"),
        ("2026.06", L("장성군 제1234회 장성아카데미 ‘AI 시대 부자되는 법’", "Jangseong Academy lecture on wealth in the AI era", "长城学院讲座：AI时代如何致富"), "https://www.newsis.com/view/NISX20260619_0003676467"),
    ]
    lst = "".join(f'<li><span>{y}</span><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for y, t, u in dated)
    return (f'<h3 style="font-size:20px;margin:36px 0 6px">{L("강연·자문 이력", "Talks and advisory record", "演讲与顾问经历")}</h3>'
            f'<p style="font-size:14.500px;color:var(--ink-2);margin:0 0 6px">{L("2008년부터 언론 기고와 기업·금융기관·국책기관·지방정부 초청 강연을 이어 왔습니다.", "Since 2008 she has written for newspapers and spoken at the invitation of companies, financial institutions, public bodies and local governments.", "自2008年起，持续为媒体撰稿，并应企业、金融机构、公共机构与地方政府之邀演讲。")}</p>'
            f'<div class="sp">{rows}</div>'
            f'<details class="sp-more"><summary>{L("연도별 주요 기록 보기", "Selected record by year", "按年份查看主要记录")}</summary><ul class="hist wide">{lst}</ul></details>'
            f'<p class="note" style="margin-top:10px">{L("기관 이름은 강연·기고·초청 이력이며, 해당 기관이 연구원을 보증한다는 뜻이 아닙니다.", "Names show where she has spoken or written; they do not imply endorsement.", "机构名称仅表示演讲、撰稿或受邀经历，并不代表该机构为本院背书。")}</p>')


def org_chart(names=False):
    """조직도. names=False(홈페이지): 본부와 하는 일만. names=True(사내 교육용): 구성원 이름까지."""
    HEAD = ("본부장", "Head", "本部长")
    org = [
        (L("교육본부", "Education Division", "教育本部"), L("본부장", "Heads", "本部长"), [("김장호",) + HEAD, ("문정진",) + HEAD], [("문지은", "과장", "Manager", "科长"), ("홍명기", "PD", "PD", "PD"), ("이영현", "PD", "PD", "PD")],
         [L("최고위과정", "Executive programme", "高层课程"), L("강좌·독서모임", "Courses and reading group", "讲座·读书会"), L("중국 탐방", "China study tours", "中国考察")]),
        (L("산업전략본부", "Industry Strategy Division", "产业战略本部"), L("본부장", "Head", "本部长"), [("김장호",) + HEAD], [("이영현", "PD", "PD", "PD")],
         [L("한·중 기업 투자, 상장·M&amp;A", "Korea–China corporate investment, listings and M&amp;A", "韩中企业投资、上市与并购"), L("유튜브 영상 제작", "YouTube video production", "YouTube视频制作"), L("방송·인터뷰", "Broadcast and interviews", "广播与采访")]),
        (L("리서치&amp;컨설팅본부", "Research &amp; Consulting Division", "研究与咨询本部"), L("본부장", "Head", "本部长"), [("문정진",) + HEAD], [("홍명기", "PD", "PD", "PD")],
         [L("뉴스레터 구독 상품", "Newsletter subscriptions", "订阅通讯产品"), L("기업 회원·컨설팅", "Corporate membership and consulting", "企业会员·咨询"), L("국제협력, 외부 강연", "International cooperation and outside lectures", "国际合作、对外演讲"),
          L("기획·운영관리", "Planning and operations", "企划·运营管理"), L("홈페이지·홍보", "Website and communications", "网站·宣传")]),
        (L("세무&amp;재무본부", "Tax &amp; Finance Division", "税务与财务本部"), L("담당", "Lead", "负责人"), [("문지은", "과장", "Manager", "科长")], [("김광용", "대표", "CEO", "代表")],
         [L("세금계산서 발행·수취", "Tax invoices issued and received", "税务发票开具与收取"), L("비용 처리와 증빙", "Expenses and supporting records", "费用处理与凭证"), L("투자 집행 예산", "Investment execution budget", "投资执行预算")]),
        (L("거시경제연구소", "Macroeconomic Institute", "宏观经济研究所"), L("연구소장", "Director", "所长"), [("안유화", "원장 겸임", "also President", "院长兼任")], [],
         [L("월간 「중국경제포커스」 발행", "Monthly China Economy Focus", "出版月刊《中国经济聚焦》"), L("열흘 노트·심층보고", "Ten-Day Note and deep dives", "旬报·深度报告"),
          L("영상 해설·뉴스레터", "Video notes and newsletter", "视频解读·通讯"), L("판단 기록 관리", "Judgment record", "判断记录管理")]),
    ]
    ppl = lambda ps, tag: "<br>".join(f"<{tag}>{n}</{tag}> {L(ko, en, zh)}" for n, ko, en, zh in ps)
    ocols = "".join(
        f'<div class="org-col"><div class="org-card"><h3>{t}</h3><div class="org-in">'
        + ((f'<div class="org-k">{hl}</div><div class="org-v">{ppl(hs, "b")}</div>'
            + (f'<div class="org-k">{L("구성원", "Members", "成员")}</div><div class="org-v">{ppl(ms, "span")}</div>' if ms else "")) if names else "")
        + f'<div class="org-k">{L("수행 업무", "Work", "职能")}</div><div class="org-w">{"<br>".join(ws)}</div></div></div></div>'
        for t, hl, hs, ms, ws in org)
    adv_roles = L(["연구 방향과 고유 지표의 방법론 검토", "판단 기록의 채점 검증", "국내외 연구기관·학계 협력 연결"],
                  ["Reviews research direction and the methods behind our indicators", "Checks the scoring of our judgment record", "Connects us with research institutes and scholars at home and abroad"],
                  ["审议研究方向与自有指标的方法", "核验判断记录的评分", "对接国内外研究机构与学界合作"])
    adv_box = ('<div class="org-adv"><h3>' + L("외부 전문가 자문위원회", "External Advisory Board", "外部专家咨询委员会") + '</h3><div class="org-in">'
               + '<div class="org-k">' + L("하는 일", "Role", "职责") + '</div>' + "".join('<div class="org-w">· ' + r + '</div>' for r in adv_roles)
               + '</div></div>')
    return (f'<div class="org"><div class="org-head"><div></div><div class="org-top"><small>{L("원장", "President", "院长")}</small><b>{L("안유화", "An Yuhua", "安玉花")}</b></div><div class="org-advw">{adv_box}</div></div>'
                f'<div class="org-stem"></div><div class="org-cols org5">{ocols}</div></div>')


def about():
    C.slug = "about"
    lede = L("CSAI는 중국의 거시경제와 정책을 분석해 한국 기업·기관의 의사결정으로 연결하는 연구기관입니다.",
             "CSAI is a research institute that analyses China's macro economy and policy and connects that analysis to the decisions of Korean companies and institutions.",
             "CSAI是一家分析中国宏观经济与政策，并将其转化为韩国企业和机构决策依据的研究机构。")
    title = L("연구원 소개", "About CSAI", "关于CSAI")
    b = page_hero("about", "ABOUT CSAI", title, lede)

    H = [
        ("2015.07", L("주식회사 중국증권행정연구원 설립", "China Securities Administration Institute Co., Ltd. founded", "中国证券行政研究院株式会社成立"), ""),
        ("2016.09", L("연합뉴스, 안유화 박사를 ‘중국 금융 스페셜리스트’로 소개", "Yonhap News profiles Dr An Yuhua as a “China finance specialist”", "韩联社以“中国金融专家”介绍安玉花博士"), "https://www.yna.co.kr/view/AKR20160913157700371"),
        ("2024.08", L("전기신문 보도: 중국의 친환경 기술 선점과 한·중 협력", "Electimes: China's lead in green technology and Korea–China cooperation", "《电气新闻》报道：中国抢占绿色技术与韩中合作"), "https://www.electimes.com/news/articleView.html?idxno=341779"),
        ("2025.04", L("전기신문 보도: 미·중 패권 경쟁과 한국의 ‘삼중 트랙’ 대응", "Electimes: US–China rivalry and Korea's “three-track” response", "《电气新闻》报道：美中霸权竞争与韩国的“三轨”应对"), "https://www.electimes.com/news/articleView.html?idxno=353203"),
        ("2025.06", L("의정부시 인공지능 포럼 기조강연", "Keynote at the Uijeongbu City AI Forum", "在议政府市人工智能论坛作主旨演讲"), "https://www.wikitree.co.kr/articles/1060824"),
        ("2025.09", L("아시아투데이 보도: AI·디지털자산과 한국 기업의 기회", "Asia Today: AI, digital assets and the opportunity for Korean companies", "《今日亚洲》报道：AI·数字资产与韩国企业的机会"), "https://www.asiatoday.co.kr/kn/view.php?key=20250907002221015"),
        ("2025.09", L("한국일보 한국아카데미 14기 강의", "Lecture at the Hankook Ilbo Korea Academy, 14th class", "在《韩国日报》韩国学院第14期授课"), "https://www.hankookilbo.com/news/article/A2025091710450002426"),
        ("2026.03", L("매일경제와 「디지털자산·AI 융합 최고위과정」 공동 주관 (1·2기 운영, 3기 2027년 3월 개강)", "Co-organising the “Digital Assets and AI” executive programme with Maeil Business Newspaper (1st and 2nd classes run; 3rd opens March 2027)", "与《每日经济》共同主办“数字资产·AI融合高层课程”（已办第1、2期，第3期2027年3月开课）"), "https://m.mk.co.kr/amp/11979976"),
        ("2026.09", L("뉴시스·매일경제 보도: “한국의 골든타임은 3~5년”", "Newsis and Maeil Business: “Korea's golden time is three to five years”", "纽西斯·《每日经济》报道：“韩国的黄金时间是3至5年”"), "https://www.newsis.com/view/NISX20260910_0003783819"),
    ]
    hist = ('<h3 style="font-size:20px;margin:30px 0 4px">' + L("연혁", "History", "沿革") + '</h3><ul class="hist">'
            + "".join("<li><b>" + d + "</b><span>" + (('<a href="' + u + '" target="_blank" rel="noopener">' + t + "</a>") if u else t) + "</span></li>" for d, t, u in H) + "</ul>")
    b += sec("overview", "OVERVIEW", L("연구원 개요", "Overview", "研究院概况"), "", f'''<div class="split">
  <div class="bio"><p>{L("중국증권행정연구원(CSAI)은 중국의 정책과 시장을 원문과 데이터로 읽어, 한국의 기업과 기관이 더 나은 결정을 내리도록 돕는 독립 거시경제 싱크탱크입니다. 연구·분석, 월간 「중국경제포커스」, 기업 자문, 교육, 국제협력을 한 흐름으로 운영합니다.",
        "The China Securities Administration Institute (CSAI) is an independent macroeconomic think tank that reads China's policies and markets through original documents and data, helping companies and institutions in Korea make better decisions. Research and analysis, the monthly China Economy Focus, business advisory, education and international cooperation run as one flow.",
        "中国证券行政研究院（CSAI）是一家独立的宏观经济智库，以原始文件和数据解读中国的政策与市场，帮助韩国的企业和机构做出更好的决策。研究分析、月刊《中国经济聚焦》、企业咨询、教育与国际合作作为一个整体运行。")}</p>
    <p>{L("쌓인 기록으로 판단을 검증하고, 검증된 판단으로 한국 기업과 기관의 결정을 돕습니다.",
          "We test our judgments against the record we accumulate, and use the tested judgments to support the decisions of Korean companies and institutions.",
          "我们用积累的记录检验判断，再以经过检验的判断支持韩国企业和机构的决策。")}</p>
    {hist}</div>
  <div>{kv([
        (L("대외 표기", "Name", "对外名称"), "CSAI"),
        (L("하는 일", "What we do", "业务范围"), L("중국 거시·정책·산업 연구, 콘텐츠 발행, 기업 자문, 교육, 국제협력", "China macro, policy and industry research; publishing; business advisory; education; international cooperation", "中国宏观、政策与产业研究，内容发行，企业咨询，教育，国际合作")),
        (L("콘텐츠 채널", "Content channel", "内容频道"), L("거시경제연구소 · 월간 「중국경제포커스」", "China Economy Focus (Macroeconomic Institute) · monthly issue", "宏观经济研究所 · 月刊《中国经济聚焦》")),
        (L("언어", "Languages", "语言"), L("한국어 · 영어 · 중국어", "Korean · English · Chinese", "韩语 · 英语 · 中文")),
        (L("슬로건", "Slogan", "口号"), "Insight without Borders"),
    ])}</div>
</div>''')

    do = [L("거시경제·산업·정책·공급망 분석과 기업의 전략적 의사결정 지원", "Macro, industry, policy and supply-chain analysis, and support for companies' strategic decisions", "宏观、产业、政策与供应链分析，以及对企业战略决策的支持"),
          L("공개 자료와 적법한 조사 범위 안에서의 연구", "Research within public sources and lawful inquiry", "在公开资料与合法调研范围内开展研究"),
          L("숫자는 출처와 함께, 추정은 추정이라고 밝히기", "Numbers with their sources; estimates labelled as estimates", "数字注明出处，估算明确标示"),
          L("구독과 자문을 핵심 수입으로 하는 독립 운영", "Independent operation, with subscriptions and advisory as core income", "以订阅与咨询为核心收入的独立运营")]
    dont = [L("유료 종목 추천, 목표가, 매매 전략 제시", "Paid stock picks, price targets or trading strategies", "付费荐股、目标价或交易策略"),
            L("고객 자산 운용, 투자일임, 투자중개·주선", "Managing client assets, discretionary investment, or investment brokerage", "客户资产管理、全权委托投资或投资中介"),
            L("비공개 정보 접근을 내세운 홍보", "Promoting access to non-public information", "以获取非公开信息作为宣传"),
            L("실사·전문가 네트워크형 조사, 비공개 데이터 수집", "Due-diligence or expert-network style investigation, or collecting non-public data", "尽职调查或专家网络式调查，以及收集非公开数据"),
            L("정책 모니터링만 하는 상품 — 판단·데이터·접근이 없는 상품은 내지 않습니다", "Products that only monitor policy — nothing without judgment, data or access", "只做政策监测的产品——没有判断、数据或渠道的产品不推出"),
            L("단독 후원이나 정부 과제에만 기대는 운영", "Relying on a single sponsor or on government projects alone", "仅依赖单一赞助方或政府课题的运营")]
    b += sec("position", "POSITION", boundary_title(), "", boundary_block(), "alt")
    b += sec("vision", "VISION & MISSION", L("비전·미션", "Vision & Mission", "愿景与使命"), "", f'''<div class="vision-box">
  <p class="yr">VISION 2036</p>
  <p class="big">{L("중국의 정책을 한국의 결정으로 번역한다.", "Translating China into Korean decisions.", "把中国的政策，翻译成韩国的决策。")}</p>
  <p class="en">{L("Translating China into Korean decisions · 중국과 세계를 잇는 아시아의 독립 거시경제 싱크탱크", "An independent Asian macroeconomic think tank connecting China and the world", "Translating China into Korean decisions · 连接中国与世界的亚洲独立宏观经济智库")}</p></div>
<div class="g2" style="margin-top:36px">
  <div class="card"><div class="num">MISSION</div><h3>{L("미션", "Mission", "使命")}</h3><p>{L("중국을 가장 깊이 읽는 거시경제 통찰로, 한국과 세계의 기업·기관이 더 나은 결정을 내리도록 돕는다.", "With the deepest macroeconomic reading of China, we help companies and institutions in Korea and the world make better decisions.", "以对中国最深入的宏观经济洞察，帮助韩国与世界的企业和机构做出更好的决策。")}</p></div>
  <div class="card"><div class="num">SLOGAN</div><h3>Insight without Borders</h3><p>{L("국경을 넘어 통하는 통찰을 지향합니다.", "Insight that travels across borders.", "追求跨越国界的洞察。")}</p></div>
</div>
<h3 style="margin:44px 0 18px;font-size:24px">{L("핵심가치", "Core values", "核心价值")}</h3>{core_values_cards()}
<h3 style="margin:44px 0 8px;font-size:24px">{L("차별화 자산: 판단 · 데이터 · 접근", "What sets us apart: judgment, data, access", "差异化资产：判断 · 数据 · 渠道")}</h3><p class="sub-p">{assets_lede()}</p>{asset_cards(detail=True)}
<h3 style="margin:44px 0 18px;font-size:24px">{L("운영 원칙", "How we work", "运营原则")}</h3>
<div class="g2"><div class="card"><h3>{L("하는 일", "What we do", "我们做什么")}</h3>{ticks(do)}</div>
<div class="card"><h3>{L("하지 않는 일", "What we do not do", "我们不做什么")}</h3>{ticks(dont, "ticks xs")}</div></div>''')
    b += sec("strategy", "STRATEGY", L("4대 전략 방향", "Four strategic directions", "四大战略方向"), strategy_lede(), strategy_cards(), "alt")

    bio = "".join(f"<p>{p}</p>" for p in bio_paragraphs())
    b += sec("leadership", "LEADERSHIP", L("리더십", "Leadership", "领导层"), "", f'''<div class="leader">
  <figure class="portrait"><img src="{A("profile.jpg")}" alt="{L("안유화 원장 프로필 사진", "Portrait of Professor An Yuhua", "安玉花院长照片")}" width="720" height="900"></figure>
  <div class="bio"><h3>{message()["name"]}</h3><p class="role">{L("중국증권행정연구원(CSAI) 원장 · 중국 경제·금융 전문가 · 경영학 박사", "President, CSAI · China economy & finance · Ph.D. in Business", "CSAI院长 · 中国经济与金融专家 · 管理学博士")}</p>
    <div class="greeting" id="greeting">
      <div class="g-label">{L("원장 인사말", "FROM THE PRESIDENT", "院长致辞")}</div>
      <p class="g-title">{L("중국을 묻는 것은 결국 한국을 묻는 일입니다", "To ask about China is, in the end, to ask about Korea.", "问中国，归根结底是问韩国。")}</p>
      <p>{L("“중국은 어떻게 됩니까?”라는 질문 뒤에는 늘 “그러면 우리는 어떻게 해야 합니까?”가 있습니다. 저희 연구는 그 두 번째 질문에 답하려고 있습니다.", "Behind the question “What will happen to China?” there is always another: “Then what should we do?” Our research exists to answer that second question.", "“中国会怎样？”这个问题背后，总有另一个问题：“那么我们该怎么办？”我们的研究，正是为了回答这第二个问题。")}</p>
      <p>{L("중국을 정확히 읽는 것이 세계 경제를 읽는 일이고, 그 끝은 언제나 한국의 결정이어야 합니다.", "Reading China accurately is reading the world economy, and where it ends must always be a decision for Korea.", "准确读懂中国，就是读懂世界经济；而它的终点，始终应当是韩国的决策。")}</p>
      <p class="g-sign">{L("중국증권행정연구원 원장 <strong>안유화</strong>", "<strong>An Yuhua</strong>, President, China Securities Administration Institute", "中国证券行政研究院 院长 <strong>安玉花</strong>")}</p>
    </div>
    {bio}{channels()}
    <h3 style="font-size:20px;margin:36px 0 14px">{L("약력", "Career", "履历")}</h3>{timeline()}{speaking_record()}</div>
</div>''')

    fn = [("chart", L("연구·분석", "Research", "研究分析"), P("research")), ("news", L("거시경제연구소", "China Economy Focus", "宏观经济研究所"), P("focus")),
          ("users", L("기업 자문", "Business Advisory", "企业咨询"), P("advisory")), ("cap", L("교육·아카데미", "Academy", "教育学院"), P("academy")),
          ("globe", L("글로벌 협력", "Global Network", "全球合作"), P("global"))]
    fcards = "".join(f'<a class="type" href="{h}"><h3>{icon(ic, 20)}{t}</h3></a>' for ic, t, h in fn)
    orgchart = org_chart(names=False)
    b += sec("organization", "ORGANIZATION", L("조직", "Organization", "组织架构"), "",
             orgchart
             + f'<h3 style="font-size:20px;margin:36px 0 16px">{L("주요 기능", "Main functions", "主要职能")}</h3><div class="g3">{fcards}</div>', "alt")

    b += sec("standards", "STANDARDS & INDEPENDENCE", L("연구 원칙과 독립성", "Research standards and independence", "研究准则与独立性"),
             L("CSAI의 판단을 믿을 수 있는 이유를 밝힙니다.", "Why CSAI's judgments can be trusted.", "说明CSAI的判断为何值得信赖。"),
             standards_grid())
    b += sec("contact", "CONTACT", L("연락처", "Contact", "联系方式"), "", kv([
        (L("이메일", "Email", "邮箱"), f'<a class="mailto" href="mailto:{MAIL}">{MAIL}</a>'),
        (L("문의 접수", "Inquiries", "咨询受理"), L("기업 자문 · 교육 · 국제협력 · 일반 문의를 목적별로 받습니다.", "Business advisory, education, international cooperation and general inquiries, each with its own form.", "企业咨询、教育、国际合作与一般咨询，按类别受理。")),
        (L("대표 전화", "Phone", "电话"), '<a href="tel:+8225170866">02-517-0866</a>'),
    ]) + f'<div class="sec-foot">{btn(L("문의하기", "Contact CSAI", "联系我们"), P("contact"), "navy")}</div>')
    return page("about", title, lede, b, "about")


# ── 연구·분석 ──────────────────────────────────────────────────




def research():
    C.slug = "research"
    title = L("연구·분석", "Research", "研究分析")
    lede = L("중국의 거시경제·정책·산업을 데이터와 원칙으로 읽고, 한국 기업·기관의 결정에 필요한 시사점으로 정리합니다.",
             "We read China's macro economy, policy and industry through data and principles, and distil what Korean companies and institutions need for their decisions.",
             "以数据和原则解读中国的宏观经济、政策与产业，并提炼出韩国企业和机构决策所需的启示。")
    b = page_hero("research", "RESEARCH", title, lede)
    b += sec("framework", "FRAMEWORK", L("중국 경제는 어떻게 작동하는가", "How China's economy works", "中国经济如何运行"), machine_lede(), machine_block())

    cards = "".join(
        f'<div class="card" id="{a}"><div class="badge-ico">{icon(ic, 26)}</div><h3>{t}</h3><p>{d}</p><div class="tags">{"".join(f"<span>{x}</span>" for x in tg)}</div></div>'
        for a, ic, t, d, tg in research_areas())
    for a, ic, t, d, tg in research_areas():
        reg(t, d, P("research", a), "Research")
    b += sec("areas", "RESEARCH AREAS", L("연구 분야", "Research areas", "研究领域"),
             L("세 분야를 따로 보지 않고 서로의 원인과 결과로 함께 읽습니다.", "We read the three areas together, as each other's causes and effects.", "三个领域不分开看，而是作为彼此的因果一并解读。"),
             f'<div class="g3">{cards}</div>{future_finance()}', "alt")

    IND = [
        (L("정책 문장 강도 지수", "Policy Language Index", "政策措辞强度指数"),
         L("정치국 회의, 중앙경제공작회의, 인민은행 통화정책 보고서의 수식어 변화를 회의마다 비교해 완화와 긴축의 방향과 세기를 점수로 매깁니다.", "Compares the modifiers in Politburo, Central Economic Work Conference and PBOC policy texts from one meeting to the next, and scores the direction and strength of easing or tightening.", "逐次比较政治局会议、中央经济工作会议和央行货币政策报告中的措辞变化，为宽松或收紧的方向与力度打分。"),
         L("자료: 회의 발표문·보고서 원문 · 주기: 회의마다", "Source: original meeting statements and reports · Each meeting", "资料：会议公报与报告原文 · 周期：每次会议")),
        (L("부채 위치 지도", "Debt Location Map", "债务位置图"),
         L("중국 부채를 중앙정부, 지방정부, 기업, 가계로 나눠 어디에서 늘고 줄었는지를 봅니다. 총량보다 위치를 봅니다.", "Splits China's debt among central government, local governments, companies and households to see where it rises and falls. Location before totals.", "把中国债务分为中央政府、地方政府、企业和家庭，观察增减发生在哪里。看位置，而不只看总量。"),
         L("자료: 인민은행, 재정부, 국제결제은행(BIS) · 주기: 분기", "Source: PBOC, Ministry of Finance, BIS · Quarterly", "资料：中国人民银行、财政部、国际清算银行 · 周期：季度")),
        (L("한국 수출로 읽는 중국", "China through Korean Exports", "从韩国出口看中国"),
         L("한국의 대중 수출을 품목별로 가격 효과와 물량 효과로 나눠, 중국 수요의 실제 변화를 읽습니다.", "Breaks Korea's exports to China into price and volume effects by product, to read the real change in Chinese demand.", "按品类把韩国对华出口分解为价格效应与数量效应，读出中国需求的实际变化。"),
         L("자료: 관세청·산업부 통계 · 주기: 열흘마다 「열흘 노트」, 가격·물량 분해는 월", "Source: Korea Customs Service and trade ministry statistics · Ten-Day Note every ten days; price and volume split monthly", "资料：韩国关税厅与产业部统计 · 周期：每十天发布《旬报》，价格与数量分解按月")),
        (L("성(省)별 체력 지표", "Provincial Strength Indicators", "省级实力指标"),
         L("31개 성의 재정 자립도, 토지 수입 의존도, 부채 부담을 묶어 지역 사이의 격차를 봅니다.", "Combines fiscal self-sufficiency, reliance on land revenue and debt burden across 31 provinces to see the gaps between regions.", "综合31个省份的财政自给率、土地收入依赖度与债务负担，观察地区之间的差距。"),
         L("자료: 각 성 재정청, 국가통계국 · 주기: 반기", "Source: provincial finance departments, NBS · Half-yearly", "资料：各省财政厅、国家统计局 · 周期：半年")),
        (L("순풍·역풍 지수", "Tailwind–Headwind Index", "顺风·逆风指数"),
         L("매주 쌓는 정책 신호를 한국 산업별(반도체, 배터리, 자동차, 해운 등)로 순풍과 역풍으로 나눠 세고 그 차이를 봅니다.", "Counts each week's policy signals as tailwinds or headwinds for Korean industries such as semiconductors, batteries, autos and shipping, and tracks the difference.", "把每周积累的政策信号按韩国产业（半导体、电池、汽车、航运等）分为顺风与逆风并统计其差值。"),
         L("자료: CSAI 정책 신호 기록 · 주기: 주", "Source: CSAI policy signal log · Weekly", "资料：CSAI政策信号记录 · 周期：周")),
        (L("CSAI 판단 기록", "CSAI Judgment Record", "CSAI判断记录"),
         L("기준일과 무효화 조건을 붙여 공개한 판단이 맞았는지 빗나갔는지를 기록하고 공개합니다.", "Records and publishes whether each judgment we issued, with its as-of date and invalidation condition, proved right or wrong.", "记录并公布每一项附有基准日与失效条件的判断是否应验。"),
         L("자료: CSAI 판단 기록 · 주기: 판단의 점검일마다", "Source: CSAI judgment log · At each review date", "资料：CSAI判断记录 · 周期：每个检验日")),
        (L("공급망 의존 지도", "Supply-chain Dependence Map", "供应链依存图"),
         L("한국이 중국에서 들여오는 핵심 품목(희토류, 흑연, 요소, 배터리 소재 등)의 대중 수입 의존도와 중국의 수출통제 조치를 품목별로 함께 봅니다.", "Tracks, item by item, Korea's import dependence on China for key inputs such as rare earths, graphite, urea and battery materials, alongside China's export controls.", "逐项观察韩国对中国关键品类（稀土、石墨、尿素、电池材料等）的进口依存度以及中国的出口管制措施。"),
         L("자료: 관세청 수출입 통계, 중국 상무부·해관총서 공고 · 주기: 월", "Source: Korea Customs Service trade data, MOFCOM and GACC notices · Monthly", "资料：韩国关税厅进出口统计、中国商务部与海关总署公告 · 周期：月")),
        (L("첨단산업 선두 지표", "Frontier Industry Leadership", "尖端产业领先指标"),
         L("전기차, 배터리, 태양광, 조선, AI, 로봇처럼 중국이 세계 선두권에 있는 산업의 세계 점유율과 한국과의 격차를 봅니다.", "Tracks global shares in industries where China is among the world leaders, such as EVs, batteries, solar, shipbuilding, AI and robots, and the gap with Korea.", "观察电动车、电池、光伏、造船、AI、机器人等中国处于世界前列的产业的全球份额及其与韩国的差距。"),
         L("자료: 해관총서, 산업별 협회, 국제기구 통계 · 주기: 분기", "Source: GACC, industry associations, international agencies · Quarterly", "资料：海关总署、各行业协会、国际机构统计 · 周期：季度")),
    ]
    ind_lede = L("CSAI는 ‘중국을 읽는 원칙’에서 나온 여덟 가지 고유 지표를 쌓아 갑니다. 아래에 지표마다 무엇을 보는지, 자료와 주기를 적었습니다. 수치는 쌓이는 대로 이곳에 공개합니다.",
                 "CSAI builds eight indicators of its own, each derived from our principles for reading China. Below is what each one looks at, with its sources and frequency. Figures will be published here as they accumulate.",
                 "CSAI持续积累源自“读懂中国的原则”的八项自有指标。下面列出每项指标观察什么、资料来源与周期。数据将随积累在此公布。")
    ind_cards = ('<h3 style="font-size:20px;margin:40px 0 16px">' + L("CSAI 고유 지표", "CSAI indicators", "CSAI自有指标") + '</h3><div class="g2">'
                 + "".join('<div class="card"><div class="num">' + ("%02d" % (k + 1)) + "</div><h3>" + t + "</h3><p>" + d + '</p><p style="font-size:13.500px;color:var(--muted)">' + m + "</p></div>" for k, (t, d, m) in enumerate(IND)) + "</div>")
    b += sec("data", "RESEARCH DATA", L("고유 데이터", "Our data", "自有数据"),
             L("공개 통계를 바탕으로 직접 가공한 지표를 시계열로 쌓아 갑니다.", "Indicators we build from public statistics, accumulated as time series.", "基于公开统计自行加工的指标，以时间序列持续积累。"),
             f'<div class="split"><div>{signal_box()}</div><div class="bio"><p>{ind_lede}</p></div></div>' + data_items() + ind_cards)

    b += sec("reports", "RESEARCH REPORTS", L("연구보고서·기고", "Research reports & commentary", "研究报告与评论"),
             L("원장의 자본시장연구원 시절 보고서부터 언론 기고까지, 중국 금융을 기록해 온 글입니다. CSAI의 새 보고서는 발간되는 대로 이곳에 올립니다.",
               "From the President's reports at the Korea Capital Market Institute to her newspaper columns: a record of writing on Chinese finance. New CSAI reports will be posted here as they are published.",
               "从院长在韩国资本市场研究院时期的报告到媒体专栏，这里汇集了记录中国金融的文字。CSAI的新报告将在发布后陆续上线。"),
             f'<h3 style="font-size:20px;margin:0 0 16px">{L("CSAI 연구보고서", "CSAI reports", "CSAI研究报告")}</h3>' + archive_view.reports_block() + f'<h3 style="font-size:20px;margin:36px 0 16px">{L("칼럼·기고·외부 보고서", "Columns, commentary and earlier reports", "专栏、评论与过往报告")}</h3>' + articles()
             + columns_note() + cta_band(L("이 분석이 우리 회사에는 어떤 뜻일까요?", "What does this mean for your company?", "这些分析对贵公司意味着什么？"),
                                         L("업종과 관심 분야를 알려 주시면 관련 연구를 바탕으로 상담해 드립니다.", "Tell us your industry and area of interest, and we will discuss it with you based on our research.", "请告诉我们贵公司的行业和关注领域，我们将基于相关研究为您提供咨询。"),
                                         L("관련 분야 문의", "Ask about your field", "相关领域咨询"), P("contact", "advisory")), "alt")
    return page("research", title, lede, b, "research")


def _lt(d):
    """{"ko": …, "en": …, "zh": …} 에서 현재 언어의 값을 고른다. 비어 있으면 한국어를 쓴다."""
    if not isinstance(d, dict):
        return d
    return d.get(C.lang) or d.get("ko")


def tenday_notes():
    """「열흘 노트」 카드 묶음. 최신 호는 펼쳐서, 지난 호는 접어서 보여 준다. 글은 src/tenday.py 에 있다."""
    from tenday import TENDAY
    fh = lambda t: '<h4 style="font-size:15px;margin:14px 0 2px;color:var(--gold-600);letter-spacing:.04em">' + t + "</h4>"
    series = L("열흘 노트", "TEN-DAY NOTE", "旬报") + " · " + L("한국 수출로 읽는 중국", "China through Korean Exports", "从韩国出口看中国")
    parts = [("points", L("핵심 요지", "Key points", "核心要点")), ("numbers", L("숫자", "The numbers", "数字")),
             ("reading", L("읽는 법", "How to read it", "如何解读")), ("korea", L("한국 시사점", "Implications for Korea", "对韩国的启示"))]
    out = []
    for i, n in enumerate(TENDAY):
        aid = n.get("anchor") or "note-" + n["id"]
        title, period = e(_lt(n["title"])), e(_lt(n["period"]))
        body = '<p style="font-size:13.500px;color:var(--muted)">' + e(_lt(n["basis"])) + "</p>"
        for key, label in parts:
            if n.get(key):
                body += fh(label) + ticks([e(x) for x in _lt(n[key])])
        j = n.get("judgment")
        if j:
            body += (fh(L("판단", "Judgment", "判断")) + '<p class="note-j">' + e(_lt(j["text"])) + "</p>"
                     + '<p class="note"><b>' + L("무효화 조건", "Invalidation condition", "失效条件") + "</b> " + e(_lt(j["invalid"])) + "</p>")
        if n.get("exec_q"):
            body += (fh(L("경영진 점검 질문", "Questions for your leadership team", "管理层自查问题")) + ticks([e(x) for x in _lt(n["exec_q"])])
                     + '<p style="font-size:14px;margin-top:6px"><a href="' + P("contact", "advisory") + '" style="font-weight:700">' + L("우리 회사에 맞춰 함께 점검하기 →", "Review this with us for your company →", "结合贵公司情况一起检查 →") + "</a></p>")
        if n.get("substack"):
            body += ('<p style="font-size:14px;margin-top:10px"><a href="' + e(n["substack"]) + '" target="_blank" rel="noopener" style="font-weight:700">'
                     + L("영어판 읽기 (Substack) →", "Read this note in English on Substack →", "阅读英文版（Substack）→") + "</a></p>")
        if n.get("next"):
            body += fh(L("다음에 확인할 것", "What we will check next", "接下来要验证的")) + ticks([e(x) for x in _lt(n["next"])])
        links = ", ".join('<a href="' + e(u) + '" target="_blank" rel="noopener">' + e(t) + "</a>" for t, u in n.get("sources", []))
        body += ('<p style="font-size:13px;color:var(--muted);margin-top:12px">' + L("출처: ", "Sources: ", "来源：") + e(_lt(n.get("source_pre", "")) or "") + links
                 + e(_lt(n.get("source_post", "")) or "") + L(" ", " ", "") + L("이 글은 투자 권유가 아닙니다.", "This note is not investment advice.", "本文不构成投资建议。") + "</p>")
        reg(_lt(n["title"]), " ".join(_lt(n.get("points", {"ko": []}))), P("focus", aid), L("열흘 노트", "Ten-Day Note", "旬报"))
        if i == 0:
            out.append('<article class="card" id="' + aid + '"><div class="num">' + series + " · " + period + "</div><h3>" + title + "</h3>" + body + "</article>")
        else:
            if i == 1:
                out.append('<h3 class="note-past">' + L("지난 호", "Earlier notes", "往期") + "</h3>")
            out.append('<details class="card note-old" id="' + aid + '"><summary><span class="num">' + period + "</span><b>" + title + "</b></summary>" + body + "</details>")
    return "".join(out)


# ── 거시경제연구소 ─────────────────────────────────────────────
def focus():
    C.slug = "focus"
    title = L("거시경제연구소", "China Economy Focus", "宏观经济研究所")
    lede = L("거시경제연구소는 CSAI의 콘텐츠 채널입니다. 월간 「중국경제포커스」와 영상으로 중국 경제의 흐름을 전하고, 한국 무역 통계가 나오는 매월 1일·11일·21일에는 「열흘 노트」를 냅니다. 심층보고는 준비하고 있습니다.",
             "China Economy Focus is the content channel of CSAI's Macroeconomic Institute (거시경제연구소). It covers China's economy through a monthly issue and video, and publishes the Ten-Day Note on the 1st, 11th and 21st of each month, when Korea's trade data come out. Deep dives are in preparation.",
             "宏观经济研究所是CSAI的内容频道，通过月刊《中国经济聚焦》与视频传递中国经济动向，并在每月1日、11日、21日韩国贸易统计发布之际推出《旬报》。深度报告正在筹备中。")
    b = page_hero("focus", "CHINA ECONOMY FOCUS", title, lede)
    pillars = [(L("거시", "Macro", "宏观"), L("성장률, 물가, 사회융자총량, 통화·재정 정책", "Growth, prices, total social financing, monetary and fiscal policy", "增长、物价、社会融资规模、货币与财政政策")),
               (L("산업분석", "Industry", "产业分析"), L("신에너지, 반도체, 플랫폼, 부동산", "New energy, semiconductors, platforms, property", "新能源、半导体、平台经济、房地产")),
               (L("공급망", "Supply chains", "供应链"), L("한중 교역, 핵심 소재, 수출통제", "Korea–China trade, critical materials, export controls", "韩中贸易、关键材料、出口管制"))]
    pc = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in pillars)
    b += sec("intro-video", "IN 60 SECONDS", L("60초로 보는 거시경제연구소", "China Macro Research in 60 seconds", "60秒了解宏观经济研究所"), "",
             f'<div class="intro-vid"><video controls playsinline preload="none" poster="{A("assets/cmr-intro.jpg")}" '
             f'aria-label="{L("거시경제연구소 소개 영상 (60초)", "China Macro Research introduction video (60 seconds)", "宏观经济研究所介绍视频（60秒）")}">'
             f'<source src="{A("assets/cmr-intro.mp4")}" type="video/mp4">{vtrack("cmr")}</video></div>')
    b += sec("latest", "LATEST", L("최신", "Latest", "最新"), "",
             f'<div class="split"><div>{issue_card()}</div><div>{content_types()}<p class="note" style="margin-top:16px">{L("모든 콘텐츠는 ‘한국 시사점’으로 끝맺습니다. 중국의 변화가 한국 기업·기관의 가격·조달·투자·고용 결정에 주는 영향을 정리합니다.", "Every piece closes with “implications for Korea”: what the change in China means for pricing, sourcing, investment and hiring decisions.", "所有内容都以“对韩国的启示”收尾：中国的变化对韩国企业和机构在定价、采购、投资与用工决策上的影响。")}</p></div></div>')
    from tenday import NEXT_ISSUE
    tenday_box = ('<div class="card" id="ten-day-note" style="margin-bottom:18px"><h3>' + L("「열흘 노트」 안내", "About the Ten-Day Note", "关于《旬报》") + "</h3>" + kv([
        (L("발행", "Schedule", "发布"), L("매월 1일·11일·21일. 통계 발표가 밀리면 발표일에 냅니다.", "The 1st, 11th and 21st of each month. If a data release moves, we publish on the release day.", "每月1日、11日、21日。统计发布顺延时，在发布当日推出。")),
        (L("자료", "Data", "资料"), L("11일 관세청 1~10일 수출입 현황<br>21일 관세청 1~20일 수출입 현황<br>1일 산업통상부 월간 수출입 동향", "11th: Korea Customs Service, trade for days 1–10<br>21st: Korea Customs Service, trade for days 1–20<br>1st: the trade ministry's monthly trade figures", "11日：韩国关税厅1至10日进出口现况<br>21日：韩国关税厅1至20日进出口现况<br>1日：产业通商部月度进出口动向")),
        (L("담는 것", "What is in it", "内容"), L("숫자 세 개(전체 수출, 반도체를 뺀 수출, 대중 수출), 한 줄 판단, 무효화 조건, 다음에 볼 것", "Three numbers (total exports, exports excluding chips, exports to China), a one-line judgment, its invalidation condition and what to watch next", "三个数字（出口总额、剔除半导体的出口、对华出口）、一句话判断、失效条件及接下来的看点")),
        (L("읽는 법", "How to read it", "如何解读"), L("열흘 통계에는 나라별 품목 내역이 없습니다. 가격 효과와 물량 효과는 월간 확정치에서 가릅니다.", "The ten-day releases have no product breakdown by country. Price and volume effects are separated in the monthly data.", "十日统计没有分国别的品类明细，价格效应与数量效应在月度确定值中拆分。")),
        (L("분량", "Length", "篇幅"), L("한 쪽 · 무료 공개", "One page · open to all", "一页 · 免费公开")),
        (L("다음 호", "Next issue", "下一期"), e(_lt(NEXT_ISSUE))),
    ]) + "</div>")
    b += sec("flash", "FLASH", L("Flash · 열흘 노트", "Flash · Ten-Day Note", "Flash · 旬报"),
             L("정책·통계·산업 변화에 대한 짧은 시의성 분석입니다. 정기 간행물은 「열흘 노트」로, 한국 무역 통계가 나오는 매월 1일·11일·21일에 한 쪽으로 냅니다. 무료 공개를 원칙으로 합니다.",
               "Short, timely notes on policy, data and industry shifts. The regular series is the Ten-Day Note, one page on the 1st, 11th and 21st of each month, when Korea's trade data come out. Open to all.",
               "针对政策、数据与产业变化的简短时评。定期刊物为《旬报》，在每月1日、11日、21日韩国贸易统计发布之际推出，每期一页。以免费公开为原则。"),
             tenday_box + tenday_notes(), "alt")
    b += sec("monthly", "MONTHLY", L("월간 「중국경제포커스」", "Monthly China Economy Focus", "月刊《中国经济聚焦》"),
             L("매월 둘째 주 화요일 아침, 중국 거시·산업·공급망의 한 달을 한 권으로 정리해 보내드립니다. 기사마다 한국 시사점을 붙입니다.",
               "Every second Tuesday morning: a month of China's macro economy, industries and supply chains in one issue, each article ending with what it means for Korea.",
               "每月第二个星期二早晨，将中国宏观、产业与供应链的一个月整理成一期发送，每篇文章都附上对韩国的启示。"),
             f'<div class="g3">{pc}</div><div class="split" style="margin-top:28px"><div>' + kv([
                 (L("발행", "Schedule", "发行"), L("매월 둘째 주 화요일 아침", "Second Tuesday of each month, morning", "每月第二个星期二早晨")),
                 (L("구성", "Sections", "栏目"), "OPINION · HOT ISSUE · MACRO · INDUSTRY · SUPPLY · Q&amp;A"),
                 (L("받아 보기", "How to get it", "获取方式"), f'<a href="{sub_url()}" target="_blank" rel="noopener">{L("이메일 무료 구독", "English notes on Substack", "邮件免费订阅（韩文）")}</a>'),
                 (L("지난 호", "Past issues", "往期"), f'<a href="#monthly-archive">{L("아래 발행 목록", "Issue list below", "见下方目录")}</a> · <a href="{ARCHIVE}" target="_blank" rel="noopener">chinamacro.kr</a>'),
                 (L("발행 주체", "Publisher", "发行方"), L("거시경제연구소", "Macroeconomic Institute (거시경제연구소), CSAI", "宏观经济研究所")),
             ]) + f'</div><div>{signal_box()}</div></div><div class="sec-foot">{btn(L("무료 구독하기", "Subscribe free", "免费订阅"), sub_url(), "navy", ext=True)}{btn(L("chinamacro.kr에서 보기", "View on chinamacro.kr", "在 chinamacro.kr 查看"), ARCHIVE, "ghost", ext=True)}</div>'
             + f'<h3 id="monthly-archive" style="font-size:20px;margin:40px 0 16px;scroll-margin-top:140px">{L("발행 목록", "All issues", "往期目录")}</h3>' + archive_view.monthly_list())
    b += sec("deepdive", "DEEP DIVE", L("심층보고", "Deep Dive", "深度报告"), L("특정 산업·정책·공급망을 깊이 다루는 보고서입니다. 분기마다 냅니다.", "In-depth reports on a single industry, policy or supply chain, published quarterly.", "针对单一产业、政策或供应链的深度报告，每季度发布。"),
             archive_view.deepdive_list() + (f'<div style="margin-top:20px">{soon(e(archive_view.T(DEEPDIVE_NEXT)))}</div>' if DEEPDIVE_NEXT else ""), "alt")
    b += sec("video", "VIDEO & NEWSLETTER", L("영상·뉴스레터", "Video & Newsletter", "视频与通讯"),
             L("유튜브 채널 「안유화의 경제투자론」의 최신 영상을 바로 볼 수 있습니다. 매주 화요일 새 영상이 올라옵니다.", "Watch the latest from the YouTube channel right here. A new video goes up every Tuesday.", "可在此直接观看YouTube频道的最新视频，每周二更新。"),
             f'''<div class="player"><a href="{YOUTUBE}/videos" target="_blank" rel="noopener">{L("안유화의 경제투자론 최신 영상", "Latest videos on YouTube", "YouTube 最新视频")}<span>YOUTUBE</span></a>
<iframe src="https://www.youtube-nocookie.com/embed/videoseries?list=UUThwDMeuhkjOONCAIUiu4xg" title="{L("안유화의 경제투자론 최신 영상", "Latest videos", "最新视频")}" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>{media_cards()}'''
             + f'<div class="sec-foot">{btn(L("영상 해설 읽기", "Read the video notes", "阅读视频解读"), P("videos"), "navy")}</div>'
             + cta_band(L("뉴스레터로 받아 보기", "Get it by email", "通过邮件接收"), L("월간 「중국경제포커스」를 이메일로 보내드립니다. 무료입니다.", "Our English notes — the Ten-Day Note and Korea Sensor — free by email on Substack.", "月刊《中国经济聚焦》通过邮件免费发送。"), L("무료 구독하기", "Subscribe free", "免费订阅"), sub_url(), ext=True))
    b += f'<section class="sec tight"><div class="wrap"><p class="note">{L("본 채널의 자료는 정보 제공을 위한 것이며, 특정 종목·상품의 매수·매도 권유가 아닙니다.", "Material on this channel is for information only and is not a recommendation to buy or sell any security or product.", "本频道资料仅供参考，不构成任何证券或产品的买卖建议。")}</p></div></section>'
    return page("focus", title, lede, b, "focus")


# ── 기업 자문 ──────────────────────────────────────────────────
def advisory():
    C.slug = "advisory"
    title = L("기업 자문·컨설팅", "Business Advisory & Consulting", "企业咨询与顾问")
    lede = L("중국의 정책·시장·공급망 변화 앞에서 기업이 내려야 하는 전략적 결정을, 거시·산업·정책 분석으로 뒷받침합니다.",
             "We back the strategic decisions companies face amid shifts in China's policy, markets and supply chains with macro, industry and policy analysis.",
             "面对中国政策、市场与供应链的变化，以宏观、产业与政策分析支持企业的战略决策。")
    b = page_hero("advisory", "BUSINESS ADVISORY", title, lede)

    # ── CEO China Brief (대표 프로그램, 월 2회) ──
    brief_topics = L(["중국 거시경제와 경기 흐름: 우리 사업에 미치는 영향은?", "산업정책과 제조업 변화: 경쟁 구도는 어떻게 바뀌는가?", "중국 공급망 재편: 조달·생산에서 점검할 위험은?",
                      "금융·디지털 금융 환경: 금융환경 변화에 어떻게 대비할까?", "시장·정책 리스크: 우선 관리할 리스크는 무엇인가?", "차년도 중국 경제·산업 전망: 다음 사업연도에 무엇을 준비할까?"],
                     ["China's macro economy and cycle: what it means for your business", "Industrial policy and manufacturing: how competition is shifting", "Supply-chain realignment in China: risks to check in sourcing and production",
                      "Finance and digital finance: preparing for a changing financial environment", "Market and policy risk: which risks to manage first", "Next year's outlook for China's economy and industries: what to prepare"],
                     ["中国宏观经济与景气：对业务的影响", "产业政策与制造业变化：竞争格局如何演变", "中国供应链重构：采购与生产需检查的风险",
                      "金融与数字金融环境：如何应对金融环境变化", "市场与政策风险：应优先管理哪些风险", "明年中国经济与产业展望：下一个经营年度要准备什么"])
    brief_steps = [(L("경영진 요약자료", "Executive summary", "管理层摘要"), L("회차 전에 받아 보는 한 장 요약", "A one-page brief sent before each session", "会前送达的一页摘要")),
                   (L("CSAI 분석 발표", "CSAI analysis", "CSAI分析报告"), L("원장이 판단과 근거를 직접 설명", "The President presents her judgments and the evidence", "院长亲自说明判断与依据")),
                   (L("질의·토론", "Q&A and discussion", "问答与讨论"), L("참석 경영진의 질문을 중심으로", "Built around participants' questions", "以与会高管的问题为中心")),
                   (L("기업별 후속 상담", "Follow-up by company", "按企业后续咨询"), L("필요한 기업은 따로 이어서 상담", "One-to-one follow-up for companies that want it", "有需要的企业可单独跟进"))]
    brief_html = ('<div class="split"><div class="card"><h3>' + L("다루는 주제", "Topics", "主题") + "</h3>" + ticks(brief_topics) + "</div><div>"
                  + kv([(L("주기", "Frequency", "频率"), L("월 2회", "Twice a month", "每月两次")),
                        (L("대상", "For", "对象"), L("CEO·임원 (초청형)", "CEOs and senior executives (by invitation)", "CEO及高管（邀请制）")),
                        (L("진행", "Led by", "主讲"), L("안유화 원장", "Professor An Yuhua, President", "安玉花院长")),
                        (L("일정", "Schedule", "日程"), L("첫 회 일정은 확정되는 대로 연구원 소식에 알립니다.", "The first session will be announced in our news once confirmed.", "首期日程确定后将在机构动态中公布。"))])
                  + "</div></div>"
                  + '<h3 style="font-size:20px;margin:36px 0 16px">' + L("회차 구성", "How each session runs", "每期流程") + "</h3>"
                  + '<ol class="steps">' + "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in brief_steps) + "</ol>"
                  + cta_band(L("CEO China Brief 참가 문의", "Ask about CEO China Brief", "咨询参加CEO China Brief"),
                             L("회사명과 직책, 관심 주제를 알려 주시면 초청 일정을 안내해 드립니다.", "Tell us your company, title and topics of interest, and we will send you the schedule.", "请告知公司名称、职务与关注主题，我们将寄送邀请日程。"),
                             L("참가 문의", "Ask to join", "咨询参加"), P("contact", "advisory")))
    reg("CEO China Brief", L("경영진이 한 달에 두 번 CSAI의 중국 판단을 직접 듣는 초청형 브리핑", "An invitation-only briefing, twice a month, where executives hear CSAI's China judgments first-hand", "高管每月两次直接聆听CSAI对华判断的邀请制简报"), P("advisory", "brief"), "Advisory")
    b += sec("brief", "FLAGSHIP PROGRAM", "CEO China Brief",
             L("CSAI의 대표 프로그램입니다. 경영진이 한 달에 두 번, 중국의 변화가 우리 회사에 무엇을 뜻하는지 원장에게 직접 듣고 묻는 초청형 브리핑입니다.",
               "Our flagship programme. Twice a month, executives hear directly from the President what changes in China mean for their company, and put their own questions to her. By invitation.",
               "CSAI的旗舰项目。高管每月两次直接聆听院长解读中国变化对本企业的意义并当面提问的邀请制简报。"),
             brief_html)
    sv = "".join(f'<div class="card"><div class="badge-ico">{icon(ic, 26)}</div><h3>{t}</h3><p>{d}</p></div>' for ic, t, d in services())
    for ic, t, d in services():
        reg(t, d, P("advisory", "services"), "Advisory")
    do = [L("거시경제·산업·정책·공급망 분석", "Macro, industry, policy and supply-chain analysis", "宏观、产业、政策与供应链分析"),
          L("기업의 전략적 의사결정 지원", "Support for companies' strategic decisions", "支持企业的战略决策"),
          L("공개 자료와 적법한 조사에 기반한 자문", "Advice based on public sources and lawful research", "基于公开资料与合法调研的咨询")]
    dont = [L("종목 추천, 목표가, 매매 전략", "Stock picks, price targets, trading strategies", "荐股、目标价、交易策略"),
            L("자산 운용, 투자일임, 투자중개·주선", "Asset management, discretionary investment, brokerage", "资产管理、全权委托投资、投资中介"),
            L("M&A 중개·주선", "Brokering or arranging M&A transactions", "并购中介或撮合"),
            L("실사·전문가 네트워크형 조사, 비공개 데이터 수집", "Due-diligence or expert-network style investigation, or collecting non-public data", "尽职调查或专家网络式调查，以及收集非公开数据")]
    b += sec("services", "BUSINESS ADVISORY", L("기업 자문", "Business advisory", "企业咨询"), scope_note(),
             f'<div class="g3">{sv}</div><div class="g2" style="margin-top:24px"><div class="card"><h3>{L("자문 범위", "In scope", "服务范围")}</h3>{ticks(do)}</div>'
             f'<div class="card"><h3>{L("하지 않는 일", "Out of scope", "不提供的服务")}</h3>{ticks(dont, "ticks xs")}</div></div>')
    b += sec("process", "ADVISORY PROCESS", L("자문 수행 방식", "How advisory works", "咨询流程"), process_lede(), process_steps(), "alt")
    # ── 기업 컨설팅 (자문과 분리: 실행 지원·성과 관리까지) ──
    cons_areas = [("compass", L("중국 시장 진출·성장 전략", "China market entry and growth", "中国市场进入与增长战略"),
                   L("시장 구조, 정책 환경, 경쟁 구도와 진출 여건을 분석합니다.", "Market structure, policy environment, competition and entry conditions.", "分析市场结构、政策环境、竞争格局与进入条件。"),
                   L("시장 기회 평가 · 진출 시나리오 · 성장 과제", "Opportunity assessment · entry scenarios · growth agenda", "市场机会评估 · 进入情景 · 增长课题")),
                  ("link", L("공급망·생산 전략", "Supply chain and production", "供应链与生产战略"),
                   L("조달선, 생산거점, 중국 의존도와 공급망 취약성을 진단합니다.", "Suppliers, production sites, dependence on China and supply-chain weak points.", "诊断采购来源、生产基地、对华依赖度与供应链脆弱环节。"),
                   L("공급망 대안 · 조달 다변화 · 전환 로드맵", "Supply-chain options · diversified sourcing · transition roadmap", "供应链替代方案 · 采购多元化 · 转型路线图")),
                  ("shield", L("정책·사업 리스크 대응", "Policy and business risk", "政策与经营风险应对"),
                   L("중국의 정책, 규제, 통상, 산업 변화가 기업에 주는 영향을 분석합니다.", "How changes in China's policy, regulation, trade and industry affect the company.", "分析中国政策、监管、通商与产业变化对企业的影响。"),
                   L("리스크 맵 · 시나리오 · 대응 체계", "Risk map · scenarios · response plan", "风险地图 · 情景 · 应对体系")),
                  ("factory", L("산업·경쟁 전략", "Industry and competitive strategy", "产业与竞争战略"),
                   L("산업 생태계, 중국 기업, 기술과 경쟁 환경을 분석합니다.", "Industry ecosystems, Chinese competitors, technology and the competitive landscape.", "分析产业生态、中国企业、技术与竞争环境。"),
                   L("경쟁 포지셔닝 · 전략 대안 · 우선 과제", "Competitive positioning · strategic options · priorities", "竞争定位 · 战略选项 · 优先课题"))]
    cons_cards = "".join(f'<div class="card"><div class="badge-ico">{icon(ic, 26)}</div><h3>{t}</h3><p>{d}</p><p style="font-size:13.500px;color:var(--gold-600);font-weight:700">{o}</p></div>' for ic, t, d, o in cons_areas)
    for ic, t, d, o in cons_areas:
        reg(t, d, P("advisory", "consulting"), "Consulting")
    cons_steps = [(L("착수·범위 확정", "Kick-off and scope", "启动与范围确定"), L("경영 현안과 목표, 범위·일정·자료를 합의합니다. 산출물: 프로젝트 계획", "Agree the issue, goals, scope, timetable and data. Output: project plan", "确定经营课题与目标、范围、日程与资料。成果：项目计划")),
                  (L("현황·환경 분석", "Diagnosis", "现状与环境分析"), L("기업 현황과 시장·정책·산업·경쟁 데이터를 분석합니다. 산출물: 현황 진단 보고서", "Company situation plus market, policy, industry and competitor data. Output: diagnostic report", "分析企业现状及市场、政策、产业、竞争数据。成果：现状诊断报告")),
                  (L("전략 대안 설계", "Strategic options", "战略方案设计"), L("핵심 이슈와 시나리오, 대안별 영향과 우선순위를 비교합니다. 산출물: 시나리오·대안 비교", "Key issues, scenarios, and the impact and priority of each option. Output: options paper", "比较核心议题、情景及各方案的影响与优先次序。成果：情景与方案比较")),
                  (L("실행 로드맵", "Implementation roadmap", "实施路线图"), L("과제, 일정, 조직과 책임, 핵심 지표(KPI)를 정합니다. 산출물: 실행 계획·관리 체계", "Tasks, timetable, owners and KPIs. Output: implementation plan and management system", "确定课题、日程、组织与责任、关键指标。成果：实施计划与管理体系")),
                  (L("이행 지원·성과 점검", "Implementation support and review", "实施支持与成效检查"), L("실행 진척과 지표를 함께 점검하고 보완 과제를 냅니다. 산출물: 성과 리뷰", "Track progress and KPIs together and set follow-up tasks. Output: performance review", "共同检查实施进度与指标，提出改进课题。成果：成效评估"))]
    perf = L(["핵심 과제 이행률", "일정·예산 편차", "목표 지표 변화", "후속 개선 과제"],
             ["Completion rate of key tasks", "Schedule and budget variance", "Movement in target indicators", "Follow-up improvements"],
             ["核心课题完成率", "日程与预算偏差", "目标指标变化", "后续改进课题"])
    vs = ('<div class="g2" style="margin-top:24px"><div class="card"><h3>' + L("기업 자문 (Advisory)", "Advisory", "企业咨询（Advisory）") + "</h3><p>"
          + L("전문 분석과 판단, 선택지를 드려 경영진의 의사결정을 돕습니다. 결정 한 건 단위로 진행합니다.", "We give expert analysis, judgment and options to support management's decisions, one decision at a time.", "提供专业分析、判断与选项，支持管理层决策，以单项决策为单位进行。")
          + '</p></div><div class="card"><h3>' + L("기업 컨설팅 (Consulting)", "Consulting", "企业顾问项目（Consulting）") + "</h3><p>"
          + L("현황 진단부터 대안 설계, 실행 로드맵, 이행 지원과 성과 점검까지 프로젝트 단위로 함께합니다.", "From diagnosis to options, roadmap, implementation support and performance review, delivered as a project.", "从现状诊断到方案设计、实施路线图、实施支持与成效检查，以项目为单位全程参与。")
          + "</p></div></div>")
    cons_html = (vs + '<h3 style="font-size:20px;margin:36px 0 16px">' + L("컨설팅 분야", "Areas", "顾问领域") + '</h3><div class="g2">' + cons_cards + "</div>"
                 + '<h3 style="font-size:20px;margin:36px 0 16px">' + L("수행 단계와 산출물", "Stages and deliverables", "实施阶段与成果") + "</h3>"
                 + '<ol class="steps steps5">' + "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in cons_steps) + "</ol>"
                 + '<div class="g2" style="margin-top:24px"><div class="card"><h3>' + L("성과 관리", "Performance management", "成效管理") + "</h3>" + ticks(perf) + "</div>"
                 + '<div class="card"><h3>' + L("프로젝트 형태", "Project types", "项目形式") + "</h3>"
                 + ticks(L(["진단형: 현황과 리스크를 진단", "전략수립형: 대안과 실행 로드맵까지", "실행지원형: 이행 지원과 성과 점검까지"],
                           ["Diagnostic: assessing the situation and risks", "Strategy: through to options and a roadmap", "Implementation support: through to execution and performance review"],
                           ["诊断型：诊断现状与风险", "战略制定型：直至方案与路线图", "实施支持型：直至实施支持与成效检查"]))
                 + '<p style="font-size:13.500px;color:var(--muted)">' + L("과업 범위, 기간, 투입 인력, 비용은 계약마다 따로 정합니다. 「하지 않는 일」은 컨설팅에도 똑같이 적용됩니다.", "Scope, duration, staffing and fees are agreed for each contract. Everything listed under 'Out of scope' applies to consulting too.", "工作范围、期限、投入人员与费用按合同另行约定。“不提供的服务”同样适用于顾问项目。") + "</p></div></div>")
    b += sec("consulting", "BUSINESS CONSULTING", L("기업 컨설팅", "Business consulting", "企业顾问项目"),
             L("자문이 판단을 드린다면, 컨설팅은 기업의 현안을 진단하고 실행할 수 있는 과제로 설계해 이행과 성과 점검까지 함께합니다.",
               "Advisory gives you a judgment. Consulting diagnoses the issue, turns it into tasks you can carry out, and stays with you through implementation and review.",
               "咨询提供判断；顾问项目则诊断企业课题，设计可执行的任务，并全程参与实施与成效检查。"),
             cons_html)

    themes = [L("중국의 정책 변화가 우리 산업에 주는 영향", "What a change in China's policy means for our industry", "中国政策变化对本行业的影响"),
              L("공급망에서 중국 의존이 큰 품목과 대안", "Items in our supply chain that depend heavily on China, and the alternatives", "供应链中高度依赖中国的品类及替代方案"),
              L("중국 시장의 리스크와 기회", "Risks and opportunities in the China market", "中国市场的风险与机遇")]
    adv_cases = ('<div class="card"><h3>' + L("수행한 자문", "Advisory work we have done", "已开展的咨询") + "</h3>"
                 + ticks(L(["한국 최대 식품그룹의 중국 투자 자문", "중국 1등 기업의 한국 투자와 자금조달 자문", "한국 해운회사의 글로벌 시장 분석", "한국 대기업의 중국 법인 정리 컨설팅"],
                           ["Advising Korea's largest food group on its investment in China", "Advising an industry-leading Chinese company on investing and raising capital in Korea", "Global market analysis for a Korean shipping company", "Consulting for a major Korean conglomerate on winding down its China subsidiary"],
                           ["为韩国最大的食品集团提供对华投资咨询", "为中国行业龙头企业提供在韩投资与融资咨询", "为韩国航运公司提供全球市场分析", "为韩国大企业提供在华法人清理咨询"]))
                 + '<p style="font-size:13.500px;color:var(--muted)">' + L("고객사 이름은 공개하지 않습니다.", "Client names are not disclosed.", "不公开客户名称。") + "</p></div>")
    b += sec("themes", "CASE THEMES", L("자문 주제", "Case themes", "咨询主题"),
             L("기업이 자주 마주하는 질문과 실제로 수행한 자문을 정리했습니다.", "The questions companies most often face, and advisory work we have carried out.", "这里整理了企业最常面对的问题以及我们实际开展的咨询。"),
             f'<div class="g2"><div class="card"><h3>{L("자주 받는 질문의 유형", "Typical questions", "常见问题类型")}</h3>{ticks(themes)}</div><div>{adv_cases}</div></div>')
    b += f'<section class="sec alt" id="inquiry"><div class="wrap"><div class="sec-head"><div class="eyebrow">INQUIRY</div><h2>{L("기업 문의", "Business inquiry", "企业咨询联系")}</h2><p>{L("회사명, 담당자, 관심 분야와 문의 내용을 알려 주세요.", "Tell us your company, contact person, area of interest and what you need.", "请告知公司名称、联系人、关注领域与咨询内容。")}</p></div>{cta_band(L("중국 관련 의사결정, 함께 검토합니다", "Let's review your China-related decision together", "涉华决策，我们一同研判"), L("기업 자문 문의 양식으로 연결됩니다.", "Opens the business advisory inquiry form.", "将进入企业咨询表单。"), L("기업 문의하기", "Business Inquiry", "提交企业咨询"), P("contact", "advisory"), flush=True)}</div></section>'
    return page("advisory", title, lede, b, "advisory")


# ── 교육·아카데미 ──────────────────────────────────────────────
def academy():
    C.slug = "academy"
    title = L("교육·아카데미", "Academy", "教育学院")
    lede = L("중국 경제와 정책, 디지털 금융을 주제로 한 교육 프로그램을 운영합니다.", "We run education programmes on China's economy and policy and on digital finance.", "我们开设以中国经济与政策、数字金融为主题的教育课程。")
    b = page_hero("academy", "ACADEMY", title, lede)
    progs = [("users", L("CEO 중국경제 전략 과정", "CEO programme on China's economy and strategy", "CEO中国经济战略课程"), L("경영진을 위한 중국 경제·정책 이해와 전략 과정", "Understanding China's economy and policy, and what it means for strategy, for CEOs and executives", "面向企业高管的中国经济、政策与战略课程"), "executive"),
             ("link", L("공급망 리스크 과정", "Supply-chain risk programme", "供应链风险课程"), L("조달·생산 임원을 위한 중국 공급망 재편과 리스크 점검 과정", "China's supply-chain realignment and risk checks, for sourcing and production executives", "面向采购与生产高管的中国供应链重构与风险检查课程"), "executive"),
             ("factory", L("기업 맞춤 교육", "Corporate training", "企业定制培训"), L("기업의 산업과 과제에 맞춰 구성하는 교육", "Training tailored to a company's industry and agenda", "根据企业所在行业与课题定制的培训"), "corporate"),
             ("scale", L("금융기관 중국 리스크 과정", "China-risk programme for financial institutions", "金融机构中国风险课程"), L("금융기관을 위한 중국 리스크 이해 과정", "Understanding China risk, for financial institutions", "面向金融机构的中国风险课程"), "programs"),
             ("layers", L("디지털 금융 교육", "Digital finance training", "数字金融培训"), L("AI·디지털 금융 전문 교육", "Specialist training in AI and digital finance", "AI与数字金融专业培训"), "programs")]
    run_progs = [
        ("cap", L("디지털자산·AI 융합 최고위과정", "Digital Assets and AI Executive Programme", "数字资产·AI融合高层课程"),
         "<p>" + L("매일경제와 공동 주관합니다. 1·2기를 운영했고, 3기는 2027년 3월에 개강합니다.", "Co-organised with Maeil Business Newspaper. The 1st and 2nd classes have run; the 3rd opens in March 2027.", "与《每日经济》共同主办。已举办第1、2期，第3期将于2027年3月开课。") + "</p>", ""),
        ("users", L("강좌", "Courses", "讲座"),
         ticks(L(["알트코인 미래 설계반", "비트코인 30일 완전정복반", "안유화 LEP 100일 챌린지 모임반", "부의 곡선 AI에이전트 스쿨"],
                 ["Altcoin Future Design class", "Bitcoin 30-Day Mastery class", "An Yuhua LEP 100-Day Challenge group", "Wealth Curve AI Agent School"],
                 ["山寨币未来设计班", "比特币30天完全掌握班", "安玉花LEP 100天挑战班", "《财富曲线》AI智能体学院"]))
         + '<p style="font-size:13px;color:var(--muted)">' + L("강좌는 교육을 위한 것이며 투자 권유가 아닙니다.", "Courses are for education and are not investment advice.", "课程以教育为目的，不构成投资建议。") + "</p>", ""),
        ("globe", L("중국 탐방", "China study tours", "中国考察"),
         "<p>" + L("상해·항주, 심천·베이징, 북경 등 지역의 1등 기업을 탐방합니다.", "Visits to leading companies in Shanghai and Hangzhou, Shenzhen and Beijing, and other regions.", "走访上海·杭州、深圳·北京等地区的龙头企业。") + "</p>", ""),
    ]
    pc_run = "".join(f'<div class="card"><div class="badge-ico">{icon(ic, 26)}</div><h3>{t}</h3>{d}</div>' for ic, t, d, a in run_progs)
    pc = "".join(f'<div class="card"><div class="badge-ico">{icon(ic, 26)}</div><h3>{t}</h3><p>{d}</p></div>' for ic, t, d, a in progs)
    for ic, t, d, a in progs:
        reg(t, d, P("academy", a), "Academy")
    wait = (L("신청과 문의는 ", "To apply or ask a question, use the ", "报名与咨询请通过") + '<a href="' + P("contact") + '">' + L("문의 페이지", "contact page", "咨询页面") + "</a>"
            + L(" 또는 대표 전화 ", " or call ", "或致电") + '<a href="tel:+8225170866">02-517-0866</a>'
            + L("으로 받습니다. 대상과 인원, 희망 주제와 시기를 알려 주시면 과정 구성을 상담해 드립니다.", ". Tell us the audience, headcount, topics and timing you have in mind and we will discuss the format.", "。请告知对象、人数、希望的主题与时间，我们将就课程方案进行沟通。"))
    wait_box = '<p class="note" style="font-size:15px">' + wait + "</p>"
    b += sec("programs", "PROGRAMS", L("프로그램", "Programs", "课程项目"), "", f'<h3 style="font-size:20px;margin:0 0 16px">{L("운영 중인 과정", "Programmes now running", "正在开设的课程")}</h3><div class="g3">{pc_run}</div><h3 style="font-size:20px;margin:40px 0 16px">{L("기업·기관 맞춤 과정", "Tailored programmes for companies and institutions", "面向企业与机构的定制课程")}</h3><div class="g4">{pc}</div><div style="margin-top:24px">{wait_box}</div>'
             f'<p class="note" style="margin-top:14px">{L("안유화독서투자클럽, 유튜브 채널과 연결해 운영합니다.", "Run in connection with the An Yuhua Reading & Investment Club and the YouTube channel.", "与安玉花读书投资俱乐部及YouTube频道联动运营。")}</p>')
    b += sec("executive", "EXECUTIVE EDUCATION", L("임원 과정", "Executive education", "高管课程"),
             L("「CEO 중국경제 전략 과정」과 「공급망 리스크 과정」으로, 경영진이 중국의 정책과 시장을 읽는 기준을 갖추도록 돕습니다.", "The CEO programme on China's economy and strategy and the supply-chain risk programme give executives a framework for reading China's policy and markets.", "通过“CEO中国经济战略课程”和“供应链风险课程”，帮助企业高管建立解读中国政策与市场的框架。"), wait_box, "alt")
    b += sec("corporate", "CORPORATE TRAINING", L("기업 맞춤 교육", "Corporate training", "企业定制培训"),
             L("교육 대상과 인원, 희망 주제와 시기를 알려 주시면 맞춤 구성을 상담합니다.", "Tell us the audience and headcount, the topics and the timing you have in mind, and we will discuss a tailored format.", "请告知培训对象与人数、希望的主题与时间，我们将就定制方案进行沟通。"), wait_box)
    b += f'<section class="sec alt" id="inquiry"><div class="wrap"><div class="sec-head"><div class="eyebrow">INQUIRY</div><h2>{L("교육 문의", "Training inquiry", "培训咨询")}</h2></div>{cta_band(L("교육 상담을 신청하세요", "Ask about training", "预约培训咨询"), L("교육 문의 양식으로 연결됩니다.", "Opens the training inquiry form.", "将进入培训咨询表单。"), L("교육 문의하기", "Training Inquiry", "提交培训咨询"), P("contact", "academy"), flush=True)}</div></section>'
    return page("academy", title, lede, b, "academy")


# ── 글로벌 협력 ────────────────────────────────────────────────
def global_():
    C.slug = "global"
    title = L("글로벌 협력", "Global Network", "全球合作")
    lede = L("해외 연구기관·전문가와의 공동연구, 포럼, 특별기고 등 협력의 창구를 엽니다.", "A window for cooperation with overseas institutes and experts: joint research, forums and contributed articles.", "面向海外研究机构与专家，开放联合研究、论坛与特约撰稿等合作渠道。")
    b = page_hero("global", "GLOBAL NETWORK", title, lede)
    kinds = [("doc", L("공동연구", "Joint research", "联合研究"), L("연구 주제를 함께 정하고 결과를 공동으로 발간합니다.", "Agreeing a research topic together and publishing the results jointly.", "共同确定研究课题并联合发布成果。")),
             ("users", L("전문가 교류·기고", "Expert exchange & contributions", "专家交流与撰稿"), L("중국 학자 특별기고 등 전문가의 글과 대담을 싣습니다.", "Contributed articles and conversations with experts, including special contributions from Chinese scholars.", "刊载中国学者特约撰稿等专家文章与对谈。")),
             ("cal", L("포럼·세미나", "Forums & seminars", "论坛与研讨会"), L("공동 포럼과 세미나를 기획합니다.", "Planning joint forums and seminars.", "策划联合论坛与研讨会。"))]
    kc = "".join(f'<div class="card"><div class="badge-ico">{icon(ic, 26)}</div><h3>{t}</h3><p>{d}</p></div>' for ic, t, d in kinds)
    coop_types = ('<div class="card"><h3>' + L("협력의 유형", "Types of cooperation", "合作类型") + "</h3>"
                  + ticks(L(["언론사와 교육과정 공동 주관", "중국 1등 기업 현지 탐방", "지방자치단체·언론사가 여는 포럼과 아카데미 강연", "한국과 중국 기업의 상호 투자 자문"],
                            ["Co-organising education programmes with media companies", "On-site visits to leading Chinese companies", "Lectures at forums and academies hosted by local governments and media", "Advisory on cross-border investment between Korean and Chinese companies"],
                            ["与媒体共同主办教育课程", "实地走访中国龙头企业", "在地方政府与媒体主办的论坛和学院演讲", "为韩中企业的相互投资提供咨询"]))
                  + '<p style="font-size:13.500px;color:var(--muted)">' + L("협력기관의 이름은 해당 기관의 동의를 받은 경우에만 공개합니다.", "Partner names are published only with the partner's consent.", "合作机构名称仅在获得对方同意后公开。") + "</p></div>")
    ks_to = MAIL + "?subject=Subscribe%20to%20Korea%20Sensor"
    ks_sub = ('<p style="font-size:14px;color:var(--ink-2);margin-top:10px">'
              + L("분기 노트와 판단 기록은 무료로 공개합니다. 월간 업데이트와 지표 자료, 기관 브리핑은 2027년 하반기에 유료로 시작합니다.",
                  "The quarterly note and our judgment record are free. Monthly updates, indicator data and institutional briefings will start as paid services in the second half of 2027.",
                  "季度简报与判断记录免费公开。月度更新、指标数据和机构简报将于2027年下半年作为付费服务推出。") + "</p>"
              + '<p style="margin-top:14px">' + btn(L("Substack에서 무료 구독 (영어 발행)", "Subscribe free on Substack", "在 Substack 免费订阅（英文发行）"), SUBSTACK, "navy", ext=True) + "</p>"
              + '<p style="font-size:13.500px;color:var(--muted);margin-top:8px">' + L("기관 구독·브리핑 문의는 메일로 연락 주세요: ", "For institutional subscriptions and briefings, email us: ", "机构订阅与简报咨询，请发邮件至：")
              + '<a href="mailto:' + MAIL + '?subject=Korea%20Sensor%20institutional%20inquiry">' + MAIL + "</a></p>")
    b += sec("partners", "PARTNERS", L("협력기관", "Partners", "合作机构"), "",
             coop_types
             + f'<h3 style="font-size:20px;margin:36px 0 16px">{L("협력 유형", "Ways to cooperate", "合作形式")}</h3><div class="g3">{kc}</div>'
             + f'<div class="card" id="korea-sensor" style="margin-top:24px;scroll-margin-top:140px"><div class="type-h"><h3>{L("영문 분기 노트 「Korea Sensor」", "Korea Sensor — English quarterly note", "英文季度简报 Korea Sensor")}</h3>{tag_date("2026년 12월 첫 호", "First issue December 2026", "2026年12月首期")}</div><p>{L("중국 정책의 신호가 한국의 숫자에 먼저 나타나는 지점을, 해외 독자를 위해 영문으로 정리하는 분기 노트입니다. 해외 리서치 기관과의 파트너 유통을 준비합니다.", "A quarterly note in English, for overseas readers, on where the signal of China policy shows up first in Korean numbers. Distribution through overseas research partners is in preparation.", "面向海外读者的英文季度简报，梳理中国政策信号最先体现在韩国数字上的环节。正在筹备通过海外研究机构合作发行。")}</p>{ks_sub}</div>')
    b += sec("experts", "EXPERTS", L("전문가", "Experts", "专家"), "", ('<p class="note" style="font-size:15px">' + L("중국 학자 특별기고를 2027년 1분기부터 분기에 1편씩 싣습니다(공개 분석만).", "From the first quarter of 2027 we will carry one special contribution a quarter from Chinese scholars (public analysis only).", "自2027年第一季度起，每季度刊登一篇中国学者特约稿（仅限公开分析）。") + "</p>"), "alt")
    b += sec("events", "EVENTS & FORUMS", L("포럼·행사", "Events & forums", "论坛与活动"), "", f'''<div class="types"><div class="type"><div class="type-h"><h3>{icon("cal", 20)}{L("연례 중국 전망 포럼", "Annual China outlook forum", "年度中国展望论坛")}</h3>{tag_date("2027년부터", "From 2027", "自2027年起")}</div><p>{L("한 해의 중국 전망을 나누는 연례 포럼입니다. 2027년부터 엽니다. 올해 전망은 12월 31일 「더 플로 2027 세계경제 전망」 세미나에서 다룹니다.", "An annual forum on the year's outlook for China, to be held from 2027. This year's outlook is covered at The Flow 2027 seminar on 31 December.", "分享年度中国展望的年度论坛，自2027年起举办。今年的展望并入12月31日的 The Flow 2027 世界经济展望研讨会。")} <a href="{P("news", "event-2026-12-31")}" style="font-weight:700">{L("세미나 안내 →", "Seminar details →", "研讨会介绍 →")}</a></p></div>
<div class="type" id="roundtable"><div class="type-h"><h3>{icon("users", 20)}CEO China Roundtable</h3>{tag_date("2027년 1월 15일 첫 회", "First session 15 Jan 2027", "2027年1月15日首期")}</div><p>{L("소수 경영진을 초청하는 라운드테이블입니다. 산업별·직무별로 참석자를 꾸려 CSAI 연구를 발표하고 현안을 함께 토론하며, 끝난 뒤에는 관련 자료와 상담으로 이어 갑니다. 분기에 한 번 열고, 첫 회는 2027년 1월 15일입니다.", "A small, invitation-only roundtable for executives, grouped by industry or role. CSAI presents its research, participants discuss current issues, and follow-up material and consultation come afterwards. Held once a quarter; the first session is on 15 January 2027.", "邀请少数高管参加的圆桌会议。按产业或职能组织与会者，由CSAI发布研究并共同讨论当前议题，会后提供相关资料与咨询。每季度举办一次，首期为2027年1月15日。")} <a href="{P("contact", "advisory")}" style="font-weight:700">{L("참가 문의 →", "Ask to join →", "咨询参加 →")}</a></p></div></div>
<div style="margin-top:14px">''' + events_list() + "</div>")
    b += f'<section class="sec alt" id="inquiry"><div class="wrap"><div class="sec-head"><div class="eyebrow">COOPERATION</div><h2>{L("협력 문의", "Cooperation inquiry", "合作咨询")}</h2><p>{L("영어·중국어 문의도 받습니다.", "Inquiries in English and Chinese are welcome.", "欢迎以英文或中文联系。")}</p></div>{cta_band(L("협력을 제안해 주세요", "Propose a partnership", "欢迎提出合作意向"), L("국제협력 문의 양식으로 연결됩니다.", "Opens the cooperation inquiry form.", "将进入合作咨询表单。"), L("협력 제안하기", "Partnership", "提交合作意向"), P("contact", "global"), flush=True)}</div></section>'
    return page("global", title, lede, b, "global")


# ── 뉴스·자료 ──────────────────────────────────────────────────


def news():
    C.slug = "news"
    title = L("뉴스·자료", "News & Insights", "新闻与资料")
    lede = L("연구원 소식, 언론·영상, 연구소장의 판단과 자료를 한곳에 모읍니다.", "Institute news, media, the Director's judgments and publications in one place.", "研究院动态、媒体与视频、所长观点及资料汇集于此。")
    b = page_hero("news", "NEWS & INSIGHTS", title, lede)
    # 「더 플로 2027 세계경제 전망」 세미나 공지 (2026-12-04 원장 지시로 게시. 포스터·안내장·후원 제안서는 원장이 준 자료, 시간은 포스터 기준 19:45)
    ev_form, ev_guide, ev_sponsor = "https://docs.google.com/forms/d/e/1FAIpQLSdGC6IxKSpWdXeqaxat7f6v2upW--D0TTLGImxyss-4jN4xYA/viewform", "https://drive.google.com/file/d/1Lmzt43i0BmTRXWZkUXe4kYAyyK2T96h_/view", "https://drive.google.com/file/d/1mLlSx3CxD486_xMG5HoTRuDKdCd21iA2/view"
    ev_prog = L(["1부 흐름 시계: 지금은 몇 시인가?", "2부 세계경제의 5대 흐름: 기술·산업·자본·지정학·디지털 자산", "3부 국가 ROE 랭킹: 누가 돈을 버는가", "4부 미·중 기술 패권 경쟁, 그리고 한국", "5부 2027 키워드 10 · 예측 10", "자정 카운트다운 세레모니"],
                ["Part 1 — The Flow clock: what time is it now?", "Part 2 — Five flows of the world economy: technology, industry, capital, geopolitics, digital assets", "Part 3 — Country ROE ranking: who is making money?", "Part 4 — US–China technology rivalry, and Korea", "Part 5 — Ten keywords and ten forecasts for 2027", "Midnight countdown ceremony"],
                ["第一部分 大势时钟：现在是几点？", "第二部分 世界经济的五大趋势：技术、产业、资本、地缘政治、数字资产", "第三部分 国家ROE排名：谁在赚钱", "第四部分 美中技术霸权竞争与韩国", "第五部分 2027年十大关键词与十项预测", "零点倒计时仪式"])
    ev_poster = ('<a href="' + A("assets/flow2027-poster.pdf") + '" target="_blank" rel="noopener" style="flex:0 1 340px;min-width:240px"><img src="' + A("assets/flow2027-poster.jpg") + '" width="1100" height="1556" loading="lazy" '
                 + 'style="width:100%;height:auto;border-radius:10px;display:block" alt="' + L("더 플로 2027 세계경제 전망 세미나 포스터", "Poster: The Flow 2027 World Economic Outlook seminar", "The Flow 2027 世界经济展望研讨会海报") + '"></a>')
    ev_card = ('<article class="card" id="event-2026-12-31" style="margin-top:28px"><div class="num">' + L("공지 · 2026년 12월 31일(목)", "NOTICE · Thursday 31 December 2026", "公告 · 2026年12月31日（周四）") + "</div>"
               + "<h3>" + L("안유화 교수와 함께하는 「더 플로 2027 세계경제 전망」 세미나", "The Flow 2027: World Economic Outlook — a New Year's Eve seminar with Professor An Yuhua", "与安玉花教授同行：The Flow（大势）2027 世界经济展望研讨会") + "</h3>"
               + '<div style="display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start">' + ev_poster + '<div style="flex:1 1 320px;min-width:0">'
               + "<p>" + L("시대인! 제야의 종소리, 세계경제의 5대 흐름을 읽다. 한 해의 마지막 밤에 2027년 돈과 기회가 어디로 흐르는지를 다섯 개의 장으로 짚고, 자정을 함께 맞습니다. 현장에 오시기 어려운 분은 유튜브 생중계로 함께하실 수 있습니다.",
                           "On the last night of the year, Professor An reads where money and opportunity will flow in 2027, in five parts, and the audience sees in the new year together. Those who cannot attend in person can join by YouTube live stream. The seminar is in Korean.",
                           "在一年的最后一夜，安玉花教授分五个部分解读2027年资金与机会的流向，并与听众一同迎接新年。无法到场者可通过YouTube直播参加。研讨会以韩语进行。") + "</p>"
               + kv([(L("일시", "Date", "日期"), L("2026년 12월 31일(목) 19:45~24:00 · 입장 19:00부터", "Thursday 31 December 2026, 19:45–24:00 · doors open 19:00", "2026年12月31日（周四）19:45–24:00 · 19:00开始入场")),
                     (L("장소", "Venue", "地点"), L("일지아트홀 (서울 강남구 선릉로 806 킹콩빌딩 B2 · 수인분당선 압구정로데오역 4번 출구 도보 5분) · 유튜브 생중계", "Ilji Art Hall, B2 Kingkong Building, 806 Seolleung-ro, Gangnam-gu, Seoul (5 minutes on foot from Apgujeong Rodeo station, exit 4) · YouTube live stream", "Ilji Art Hall（首尔江南区宣陵路806号 Kingkong大厦地下2层，水仁盆唐线狎鸥亭罗德奥站4号出口步行5分钟）· YouTube直播")),
                     (L("참가비", "Fee", "费用"), L("현장·온라인 100,000원", "KRW 100,000 on site or online", "现场与线上均为100,000韩元")),
                     (L("신청", "How to register", "报名方式"), L("신청서 작성 뒤 참가비 입금 · 온라인 시청 방법은 입금 확인 뒤 안내", "Fill in the form, then pay the fee · viewing details for the live stream are sent once payment is confirmed", "填写报名表后缴纳费用 · 线上观看方式在确认到账后通知"))])
               + '<h4 style="font-size:15px;margin:16px 0 2px;color:var(--gold-600)">' + L("다섯 개의 장, 그리고 자정", "Five parts, then midnight", "五个部分，直到零点") + "</h4>" + ticks(ev_prog)
               + "</div></div>"
               + '<div class="row-btns" style="margin-top:16px">' + btn(L("참석 신청하기", "Register", "立即报名"), ev_form, ext=True)
               + btn(L("세미나 안내장 보기", "Seminar guide (PDF, Korean)", "研讨会介绍（PDF，韩文）"), ev_guide, "ghost", ext=True)
               + btn(L("기업 후원 제안서 보기", "Sponsorship proposal (PDF, Korean)", "企业赞助方案（PDF，韩文）"), ev_sponsor, "ghost", ext=True) + "</div>"
               + '<p class="note">' + L("신청은 구글 신청서로 받습니다. 세미나는 교육과 정보 제공을 위한 것이며 투자 권유가 아닙니다.", "Registration is by Google Form (in Korean). The seminar is for education and information and is not investment advice.", "通过谷歌表单报名（韩文）。研讨会仅用于教育与信息分享，不构成投资建议。") + "</p></article>")
    reg(L("「더 플로 2027 세계경제 전망」 세미나", "The Flow 2027: World Economic Outlook seminar", "The Flow 2027 世界经济展望研讨会"), L("2026년 12월 31일(목) 19:45~24:00, 일지아트홀 · 유튜브 생중계", "31 December 2026, 19:45–24:00, Ilji Art Hall, Seoul · YouTube live", "2026年12月31日19:45–24:00，首尔 Ilji Art Hall · YouTube直播"), P("news", "event-2026-12-31"), "News")
    b += sec("news", "NEWS", L("연구원 소식", "News", "研究院动态"), "", notices() + ev_card)
    b += sec("media", "MEDIA", L("언론·미디어", "Media", "媒体"), L("방송과 영상, 팟캐스트로 중국과 세계 경제를 설명합니다.", "Explaining China and the world economy on air, on video and in podcast.", "通过电视节目、视频与播客解读中国与世界经济。"), media_cards() + channels()
             + f'<p class="note" style="margin-top:18px">{L("칼럼은 내일신문 「금요논단」에 연재하고 있습니다.", "Her current newspaper column runs in Naeil Shinmun on Fridays.", "目前在《明日新闻》周五专栏连载。")} <a href="{NAEIL_SEARCH}" target="_blank" rel="noopener">{L("최근 글 보기", "Latest pieces", "查看最新文章")}</a> · <a href="{P("research", "reports")}">{L("연구·칼럼 목록", "Research & commentary", "研究与评论")}</a></p>', "alt")
    reg(L("연구소장's Insight", "Director's Insight", "所长观点"), L("중국을 읽는 원칙과 판단 기록", "Principles for reading China and the judgment record", "解读中国的原则与判断记录"), P("insight"), "Insight")
    b += f'''<section class="sec dark" id="insight"><div class="wrap"><div class="sec-head"><div class="eyebrow">{L("연구소장's Insight", "Director's Insight", "所长观点")}</div>
<h2>{L("판단의 기준과 기록", "Standards and record of judgment", "判断的标准与记录")}</h2><p>{L("중국을 읽는 원칙, 판단 기록, 대표저서를 모았습니다.", "Principles for reading China, the judgment record, and selected books.", "汇集解读中国的原则、判断记录与代表著作。")}</p></div>
{record_box()}<div class="sec-foot">{btn(L("Insight 읽기", "Read Insight", "阅读观点"), P("insight"))}</div></div></section>'''
    pubs = [("doc", L("연구보고서·기고", "Research reports & commentary", "研究报告与评论"), L("보고서와 언론 기고 목록", "Reports and newspaper columns", "报告与媒体专栏"), P("research", "reports"), False),
            ("cal", L("월간 「중국경제포커스」 지난 호", "China Economy Focus — past issues", "月刊《中国经济聚焦》往期"), L("발행 목록과 PDF", "Issue list and PDFs", "往期目录与PDF"), P("focus", "monthly-archive"), False),
            ("news", L("전체 아카이브", "Full archive", "全部档案"), L("모든 메뉴의 글과 자료를 날짜순으로", "Everything we have published, by date", "按日期查看全部内容"), P("archive"), False),
            ("layers", L("대표저서", "Selected books", "代表著作"), L("『부의 곡선』, 『더 플로』", "Two books in Korean", "两部韩文著作"), P("insight", "books"), False)]
    pc = "".join(f'<a class="card" href="{h}"{" target=\"_blank\" rel=\"noopener\"" if x else ""}><div class="badge-ico">{icon(ic, 26)}</div><h3>{t}</h3><p>{d}</p></a>' for ic, t, d, h, x in pubs)
    b += sec("publications", "PUBLICATIONS", L("자료실", "Publications", "资料室"), "", f'<div class="g2">{pc}</div>')
    return page("news", title, lede, b, "news")


# ── 전체 아카이브 ───────────────────────────────────────────────
def archive_page():
    C.slug = "archive"
    title = L("전체 아카이브", "Archive", "全部档案")
    lede = L("CSAI가 낸 모든 글과 자료를 메뉴와 관계없이 날짜순으로 모았습니다. 새 글이 나와도 지난 글은 지우지 않고 이곳에 쌓입니다.",
             "Everything CSAI has published, across all sections, in date order. New pieces are added; nothing earlier is removed.",
             "按日期汇集CSAI发布的全部文章与资料，不分栏目。新内容不断累积，往期内容不会删除。")
    b = page_hero("news", "ARCHIVE", title, lede, [])
    b += sec("all", "ARCHIVE", L("날짜순 목록", "By date", "按日期"), L("종류를 눌러 골라 볼 수 있습니다.", "Choose a type to filter.", "可按类型筛选。"), archive_view.archive_page_body())
    return page("archive", title, lede, b, "news")


# ── 연구소장's Insight ─────────────────────────────────────────
def insight():
    C.slug = "insight"
    title = L("연구소장's Insight", "Director's Insight", "所长观点")
    lede = L("안유화 원장이 중국을 읽는 기준과 판단을 기록하는 공간입니다.", "Where Professor An Yuhua records the standards and judgments she uses to read China.", "安玉花院长记录其解读中国的标准与判断的栏目。")
    subs = [("insight", L("메시지", "Message", "寄语")), ("principles", L("중국을 읽는 원칙", "Principles", "解读中国的原则")), ("record", L("판단 기록", "Judgment record", "判断记录")), ("books", L("대표저서", "Selected books", "代表著作"))]
    b = page_hero("insight", "DIRECTOR'S INSIGHT", title, lede, subs)
    b += message_section("#principles", sub_url(), focus_ext=True)
    b += sec("principles", "PRINCIPLES", L("중국을 읽는 원칙", "Principles for reading China", "解读中国的原则"), principles_lede(),
             principles_grid() + f'<div class="sec-foot">{more(L("분석 프레임: 중국 경제는 어떻게 작동하는가", "Framework: how China\'s economy works", "分析框架：中国经济如何运行"), P("research", "framework"))}</div>', "alt")
    b += sec("record", "JUDGMENT", L("판단·한마디", "Judgments", "判断与短评"),
             L("판단은 기록될 때 검증할 수 있습니다. 기준일과 근거, 무효화 조건을 함께 남기고 결과를 공개 성적표로 쌓아 갑니다.", "A judgment can be tested only if it is recorded. Each is logged with its date, evidence and invalidation conditions, and the results build into a public scorecard.", "判断只有被记录下来才能被检验。每一次判断都记录基准日、依据与失效条件，并将结果累积为公开成绩单。"),
             record_box(light=True, show_all=True) + cta_band(L("경영진 브리핑", "Executive briefing", "高管简报"),
                 L("원장이 경영진에게 중국 판단과 그 근거를 직접 설명합니다. 회사와 관심 주제를 알려 주세요.", "The President briefs your leadership team directly on her China judgments and the evidence behind them. Tell us your company and topics.", "院长将直接向贵公司管理层说明对中国的判断及其依据。请告知公司与关注主题。"),
                 L("경영진 브리핑 문의", "Request a briefing", "咨询高管简报"), P("contact", "advisory")))
    b += sec("books", "BOOKS", L("대표저서", "Selected books", "代表著作"), books_lede(), books_html(), "alt")
    return page("insight", title, lede, b, "news")


# ── 영상 해설(요약 무료 · 전문 유료) ────────────────────────────
def paid_box():
    return f'''<div class="lock"><div><h4>{icon("shield", 18)}{L("대본 전문 · 근거 자료 묶음", "Full script and evidence pack", "完整文稿与资料包")} <span class="tag-soon">{L("유료", "Paid", "付费")}</span></h4>
<p>{L("요약은 누구나 볼 수 있습니다. 대본 전문과 원문 근거·숫자 출처를 묶은 자료는 유료로 제공합니다.", "The summary is open to all. The full script, with the source documents and data behind it, is a paid service.", "摘要面向所有人开放；完整文稿及其背后的原文依据与数据来源为付费内容。")}</p></div>
{btn(L("유료 구독 문의", "Ask about paid access", "咨询付费订阅"), P("contact", "general"), "navy")}</div>'''


def episode_html(ep):
    import re as _re
    m = _re.search(r"(?:v=|youtu\.be/|embed/)([\w-]{6,})", ep.get("youtube", ""))
    vid = m.group(1) if m else ""
    thumb = (f'<a class="ep-thumb" href="{e(ep["youtube"])}" target="_blank" rel="noopener"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" onerror="this.remove()">'
             f'<span>{icon("play", 30)}{L("영상 보기", "Watch", "观看视频")}</span></a>') if ep.get("youtube") else ""
    pts = "".join(f"<li>{e(x)}</li>" for x in ep.get("points", []))
    paras = "".join(f"<p>{e(x.strip())}</p>" for x in ep.get("summary", "").split("\n\n") if x.strip())
    imp = f'<div class="ep-box"><b>{L("한국 시사점", "Implications for Korea", "对韩国的启示")}</b><p>{e(ep["implication"])}</p></div>' if ep.get("implication") else ""
    j = ep.get("judgment")
    jud = (f'<div class="ep-box gold"><b>{L("판단", "Judgment", "判断")} · {L("기준일", "as of", "基准日")} {e(j["asof"])}</b><p>{e(j["text"])}</p>'
           f'<p class="note">{L("무효화 조건", "Invalidation conditions", "失效条件")}: {e(j["invalid"])}</p></div>') if j else ""
    src = ""
    if ep.get("sources"):
        src = f'<p class="note">{L("출처", "Sources", "来源")}: ' + " · ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' if u else e(t) for t, u in ep["sources"]) + "</p>"
    reg(ep["title"], " ".join(ep.get("points", [])), P("videos", "ep-" + ep["date"]), L("영상 해설", "Video notes", "视频解读"))
    return f'''<article class="ep card" id="ep-{e(ep["date"])}" lang="ko"><div class="ep-head"><div><time>{e(ep["date"])}</time><h3>{e(ep["title"])}</h3></div>{thumb}</div>
<ul class="ticks">{pts}</ul><div class="ep-sum">{paras}</div>{imp}{jud}{src}{paid_box()}</article>'''


def videos():
    from episodes import EPISODES
    C.slug = "videos"
    title = L("영상 해설", "Video notes", "视频解读")
    lede = L("유튜브 「안유화경제투자론」의 매주 영상을 글로 정리합니다. 핵심 요지와 요약, 한국 시사점, 판단을 무료로 싣습니다.",
             "Each week's video from the YouTube channel, written up: key points, a summary, implications for Korea and the judgment — free to read.",
             "将YouTube频道每周的视频整理成文：核心要点、摘要、对韩国的启示与判断，均可免费阅读。")
    b = page_hero("videos", "VIDEO NOTES", title, lede, [])
    how = [(L("핵심 요지 3줄", "Three key points", "三条核心要点"), L("영상을 보지 않아도 결론을 알 수 있게", "The conclusion, even without watching", "不看视频也能了解结论")),
           (L("대본 요약", "Script summary", "文稿摘要"), L("주장과 근거의 흐름을 글로", "The line of argument and evidence, in writing", "以文字呈现论点与依据的脉络")),
           (L("한국 시사점", "Implications for Korea", "对韩国的启示"), L("한국 기업·기관의 결정에 주는 뜻", "What it means for decisions in Korea", "对韩国企业与机构决策的意义")),
           (L("판단과 무효화 조건", "Judgment and invalidation", "判断与失效条件"), L("기준일과 함께 남기고 나중에 채점", "Logged with a date and graded later", "连同基准日记录，日后评分"))]
    how_html = '<ol class="steps">' + "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in how) + "</ol>"
    if EPISODES:
        note = "" if C.lang == "ko" else f'<p class="note" style="margin-bottom:18px">{L("", "Episode notes are in Korean.", "各期内容为韩文。")}</p>'
        body = note + '<div class="eps">' + "".join(episode_html(x) for x in EPISODES) + "</div>"
    else:
        body = soon(L("첫 영상 해설을 준비하고 있습니다. 매주 영상이 공개되면 이곳에 한 편씩 쌓입니다.", "The first video note is in preparation. One will be added here each week as the video is published.", "首期视频解读正在准备中，此后每周随视频发布在此更新一篇。")) + f'<div style="margin-top:20px">{paid_box()}</div>'
    b += sec("list", "EPISODES", L("회차별 해설", "Notes by episode", "各期解读"), "", body)
    b += sec("how", "FORMAT", L("한 편에 담는 것", "What each note contains", "每期包含的内容"), "", how_html
             + f'<div class="sec-foot">{btn(L("유튜브 채널 보기", "YouTube channel", "YouTube 频道"), YOUTUBE, "ghost", ext=True)}{more(L("판단 기록 보기", "Judgment record", "查看判断记录"), P("insight", "record"))}</div>', "alt")
    b += f'<section class="sec tight"><div class="wrap"><p class="note">{L("영상과 해설은 정보 제공을 위한 것이며, 특정 종목·상품의 매수·매도 권유가 아닙니다.", "Videos and notes are for information only and are not a recommendation to buy or sell any security or product.", "视频与解读仅供参考，不构成任何证券或产品的买卖建议。")}</p></div></section>'
    return page("videos", title, lede, b, "focus")


# ── 문의 ───────────────────────────────────────────────────────
def field(name, label, kind="text", req=False, opt=False, full=False, options=None, ph=""):
    r = " required" if req else ""
    tail = f'<i>({L("선택", "optional", "选填")})</i>' if opt else ("<i>*</i>" if req else "")
    idn = f"f-{C.form}-{name}"
    common = f'id="{idn}" name="{name}" data-label="{e(label)}"{r}'
    if kind == "select":
        ctl = f'<select {common}>' + "".join(f"<option>{o}</option>" for o in options) + "</select>"
    elif kind == "textarea":
        ctl = f'<textarea {common} placeholder="{e(ph)}"></textarea>'
    else:
        ac = {"email": ' autocomplete="email"', "tel": ' autocomplete="tel"'}.get(kind, "")
        ctl = f'<input type="{kind}" {common}{ac} placeholder="{e(ph)}">'
    return f'<div class="field{" full" if full else ""}"><label for="{idn}">{label}{tail}</label>{ctl}</div>'


def form(fid, subject, fields, hidden=True):
    C.form = fid
    consent = L("문의 응대를 위한 개인정보(이름·이메일 등) 수집·이용에 동의합니다.", "I agree to the collection and use of my personal information (name, email, etc.) for the purpose of responding to this inquiry.", "我同意为回复本次咨询而收集和使用我的个人信息（姓名、邮箱等）。")
    return f'''<form class="form" data-form="{fid}" data-subject="{e(subject)}" data-to="{MAIL}"{" hidden" if hidden else ""} novalidate>
  {"".join(field(*f[0], **f[1]) for f in fields)}
  <label class="consent"><input type="checkbox" required><span>{consent} <a href="{P("policy", "privacy")}">{L("개인정보 안내", "Privacy notice", "隐私说明")}</a></span></label>
  <div class="form-act"><button class="btn btn-navy" type="submit">{L("문의 내용 정리하기", "Prepare my inquiry", "整理咨询内容")} {icon("arrow", 16)}</button>
    <span class="note">{L("이 사이트는 문의 내용을 저장하지 않습니다. 정리된 내용을 메일로 보내 주세요.", "This site does not store your inquiry. Please send the prepared text by email.", "本网站不保存咨询内容，请将整理后的内容通过邮件发送。")}</span></div>
  <div class="form-out" hidden><strong>{L("아직 전송되지 않았습니다.", "Not sent yet.", "尚未发送。")}</strong> {L("아래 버튼으로 메일 앱을 열어 보내시거나, 내용을 복사해", "Open your mail app with the button below, or copy the text and send it to", "请点击下方按钮打开邮件应用发送，或复制内容发送至")} <span class="mailto">{MAIL}</span>{L("로 보내 주세요.", ".", "。")}
    <pre id="out-{fid}"></pre>
    <div class="row-btns"><a class="btn btn-gold mail-open" href="mailto:{MAIL}">{L("메일 앱으로 보내기", "Open in mail app", "用邮件应用发送")} {icon("mail", 16)}</a>
    <button type="button" class="copy dk" data-copy="#out-{fid}" data-done="{L("복사됨", "Copied", "已复制")}">{L("내용 복사", "Copy text", "复制内容")}</button></div></div>
</form>'''


def contact():
    C.slug = "contact"
    title = L("문의", "Contact", "联系我们")
    lede = L("기업 자문, 교육, 국제협력, 일반 문의를 목적별로 받습니다. 필요한 최소한의 정보만 여쭙니다.", "Business advisory, training, international cooperation and general inquiries, each with its own form. We ask only for the minimum we need.", "企业咨询、培训、国际合作与一般咨询，按类别受理。我们只收集必要的最少信息。")
    b = page_hero("contact", "CONTACT", title, lede)
    F = lambda *a, **k: (a, k)
    msg = L("문의 내용", "Your inquiry", "咨询内容")
    email = L("이메일", "Email", "邮箱")
    person = L("담당자", "Contact person", "联系人")
    HOW = L("CSAI를 알게 된 경로", "How did you hear about CSAI?", "您如何了解到CSAI")
    HOW_OPTS = ["-", L("검색", "Search", "搜索"), L("유튜브·방송", "YouTube / TV", "YouTube·电视"), L("뉴스레터·보고서", "Newsletter / report", "通讯·报告"),
                L("강연·행사", "Talk / event", "演讲·活动"), L("지인 소개", "Referral", "熟人介绍"), L("기타", "Other", "其他")]
    forms = {
        "advisory": (L("기업 자문", "Business advisory", "企业咨询"), L("CSAI 기업 자문 문의", "CSAI business advisory inquiry", "CSAI 企业咨询"), [
            F("org", L("회사명", "Company", "公司名称"), req=True), F("industry", L("업종", "Industry", "行业")), F("dept", L("부서·직책", "Department / title", "部门·职务")),
            F("name", person, req=True), F("email", email, "email", req=True), F("tel", L("연락처", "Phone", "电话"), "tel", opt=True),
            F("area", L("관심 분야", "Area of interest", "关注领域"), "select", options=[s[1] for s in services()] + ["CEO China Brief", "CEO China Roundtable", L("컨설팅 프로젝트", "Consulting project", "顾问项目"), L("기타", "Other", "其他")]),
            F("src", HOW, "select", opt=True, options=HOW_OPTS),
            F("msg", msg, "textarea", req=True, full=True)]),
        "academy": (L("교육", "Training", "培训"), L("CSAI 교육 문의", "CSAI training inquiry", "CSAI 培训咨询"), [
            F("org", L("기관·회사명", "Organisation", "机构·公司名称"), req=True), F("name", person, req=True), F("email", email, "email", req=True),
            F("who", L("교육 대상·인원", "Audience / headcount", "培训对象·人数"), opt=True), F("topic", L("희망 주제", "Preferred topic", "希望的主题")),
            F("when", L("희망 시기", "Preferred timing", "希望的时间")), F("src", HOW, "select", opt=True, options=HOW_OPTS), F("msg", msg, "textarea", req=True, full=True)]),
        "global": (L("국제협력", "Cooperation", "国际合作"), L("CSAI 국제협력 문의", "CSAI cooperation inquiry", "CSAI 国际合作咨询"), [
            F("org", L("기관명", "Institution", "机构名称"), req=True), F("country", L("국가·지역", "Country / region", "国家·地区")),
            F("name", person, req=True), F("email", email, "email", req=True), F("area", L("협력 희망 분야", "Field of cooperation", "希望合作的领域")),
            F("msg", L("제안 내용", "Your proposal", "合作提案"), "textarea", req=True, full=True)]),
        "general": (L("일반 문의", "General", "一般咨询"), L("CSAI 일반 문의", "CSAI general inquiry", "CSAI 一般咨询"), [
            F("kind", L("문의 유형", "Type of inquiry", "咨询类型"), "select", options=[L("강연·인터뷰 요청", "Speaking / interview request", "演讲·采访邀请"), L("영상 해설 유료 구독", "Paid access to video notes", "视频解读付费订阅"), L("콘텐츠·구독", "Content / subscription", "内容·订阅"), L("사이트 이용", "Using this site", "网站使用"), L("기타", "Other", "其他")]),
            F("name", L("이름 또는 담당자", "Name", "姓名或联系人"), req=True), F("email", email, "email", req=True),
            F("subject", L("제목", "Subject", "标题"), req=True), F("msg", L("내용", "Message", "内容"), "textarea", req=True, full=True)]),
    }
    tabs = "".join(f'<button type="button" role="tab" data-tab="{k}" id="{k}" aria-selected="{str(i == 0).lower()}">{v[0]}</button>' for i, (k, v) in enumerate(forms.items()))
    fhtml = "".join(form(k, v[1], v[2], hidden=(i > 0)) for i, (k, v) in enumerate(forms.items()))
    side = f'''<div class="contact-side">
  <div class="card"><h3>{icon("mail", 20)}{L("이메일", "Email", "邮箱")}</h3><p><a class="mailto" href="mailto:{MAIL}">{MAIL}</a></p><p>{L("양식 없이 직접 메일을 보내셔도 됩니다.", "You can also email us directly without the form.", "也可不填表单，直接发送邮件。")}</p></div>
  <div class="card"><h3>{icon("shield", 20)}{L("개인정보 원칙", "Privacy", "隐私原则")}</h3><p>{L("문의 단계에서는 필요한 최소 정보만 받습니다. 입력한 내용은 이 사이트에 저장되지 않고, 보내시는 메일로만 전달됩니다.", "At the inquiry stage we ask only for the minimum. What you type is not stored on this site; it travels only in the email you send.", "咨询阶段仅收集必要的最少信息。您填写的内容不会保存在本网站，只会通过您发送的邮件传达。")}</p>{more(L("자세히", "Details", "详情"), P("policy", "privacy"))}</div>
  <div class="card"><h3>{icon("pin", 20)}{L("대표 전화", "Phone", "电话")}</h3><p><a href="tel:+8225170866">02-517-0866</a></p></div>
</div>'''
    b += sec("form", "INQUIRY", L("문의 양식", "Inquiry form", "咨询表单"), L("문의 유형을 고른 뒤 내용을 적어 주세요.", "Choose the type of inquiry, then fill in the details.", "请先选择咨询类型，再填写内容。"),
             f'<div class="contact-grid"><div><div class="tabs" role="tablist">{tabs}</div>{fhtml}</div>{side}</div>')
    return page("contact", title, lede, b, "")


# ── 정책 ───────────────────────────────────────────────────────
def policy():
    C.slug = "policy"
    title = L("개인정보·이용 안내", "Privacy & Terms", "隐私与使用说明")
    lede = L("개인정보 처리방침과 이용약관은 법률 검토를 거쳐 정식 게시합니다. 아래는 현재 적용되는 원칙입니다.", "The formal privacy policy and terms of use will be posted after legal review. The principles below apply for now.", "正式的隐私政策与使用条款将在法律审核后发布。以下为目前适用的原则。")
    subs = [("privacy", L("개인정보", "Privacy", "隐私")), ("terms", L("이용약관", "Terms", "使用条款")), ("disclaimer", L("면책·저작권", "Disclaimer & copyright", "免责与版权"))]
    b = page_hero("policy", "POLICY", title, lede, subs)
    li = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    eff = '<p style="font-size:13.500px;color:var(--muted)">' + L("시행일: 2026년 11월 15일 · 문의: 중국증권행정연구원, ", "Effective 15 November 2026 · Contact: China Securities Administration Institute, ", "生效日期：2026年11月15日 · 联系：中国证券行政研究院，") + '<a href="mailto:' + MAIL + '">' + MAIL + '</a>, <a href="tel:+8225170866">02-517-0866</a></p>'
    privacy_full = ticks(L(
        ["수집하는 정보: 문의하실 때 직접 적어 보내시는 이름, 소속, 이메일, 문의 내용입니다. 문의 양식은 방문자의 메일 프로그램으로 연결되며, 홈페이지 서버에는 저장하지 않습니다.",
         "이용 목적: 문의에 답하고 상담하며, 요청하신 자료와 일정을 안내하는 데에만 씁니다.",
         "보유 기간: 문의 처리를 마친 뒤 3년 동안 보관하고, 기간이 지나면 지체 없이 삭제합니다.",
         "제3자 제공: 법령이 정한 경우를 빼고는 다른 곳에 제공하지 않습니다.",
         "외부 서비스: 뉴스레터 구독은 스티비(Stibee)에서 신청하고 관리하며, 그 과정의 개인정보는 스티비의 처리방침을 따릅니다. 홈페이지에 넣은 유튜브 영상과 외부 링크에는 해당 서비스의 정책이 적용됩니다.",
         "쿠키: 연구원이 직접 설치하는 광고·분석용 쿠키는 없습니다." + (" 방문 통계는 쿠키를 쓰지 않는 Cloudflare Web Analytics로 방문 수와 많이 본 페이지만 집계하며, 방문자를 식별하지 않습니다." if ANALYTICS_TOKEN else ""),
         "이용자의 권리: 본인 정보의 열람, 정정, 삭제, 처리 정지를 언제든 요청하실 수 있습니다. 아래 대표 연락처로 알려 주시면 지체 없이 처리합니다."],
        ["What we collect: the name, organisation, email address and message you choose to send when you contact us. The inquiry form opens your own mail program; nothing is stored on the website's server.",
         "Why: only to answer your inquiry and to send the materials or schedules you asked for.",
         "How long: three years after the inquiry is closed, then deleted without delay.",
         "Sharing: we do not provide your information to others except where the law requires it.",
         "Outside services: newsletter subscriptions are handled by Stibee under its own privacy policy. Embedded YouTube videos and outside links follow those services' policies.",
         "Cookies: the institute sets no advertising or analytics cookies of its own." + (" Visit statistics are counted with Cloudflare Web Analytics, which uses no cookies and does not identify visitors." if ANALYTICS_TOKEN else ""),
         "Your rights: you may ask at any time to see, correct, delete or stop the use of your information through the contact below."],
        ["收集的信息：您联系我们时自行填写并发送的姓名、单位、电子邮箱和咨询内容。咨询表单会打开您自己的邮件程序，网站服务器不保存任何内容。",
         "使用目的：仅用于回复咨询，以及发送您索取的资料和日程。",
         "保存期限：咨询处理完毕后保存3年，期满后立即删除。",
         "向第三方提供：除法律规定的情形外，不向他人提供。",
         "外部服务：通讯订阅由Stibee办理并适用其隐私政策。嵌入的YouTube视频和外部链接适用相应服务的政策。",
         "Cookie：研究院自身不设置广告或分析类Cookie。" + ("访问统计使用不设Cookie的Cloudflare Web Analytics，仅统计访问量与热门页面，不识别访客。" if ANALYTICS_TOKEN else ""),
         "您的权利：您可随时通过下方联系方式要求查阅、更正、删除或停止处理本人信息。"])) + eff
    terms_full = ticks(L(
        ["이 약관은 중국증권행정연구원이 운영하는 홈페이지(csai.re.kr)의 이용 조건을 정합니다.",
         "콘텐츠의 성격: 홈페이지의 글, 자료, 지표는 정보 제공과 교육을 위한 것이며 투자 권유나 법률·세무 자문이 아닙니다. 이를 바탕으로 한 판단과 그 결과는 이용자의 책임입니다.",
         "저작권: 콘텐츠의 저작권은 연구원 또는 원저작자에게 있습니다. 출처를 밝힌 인용은 할 수 있고, 전재하거나 상업적으로 쓰려면 미리 동의를 받아야 합니다.",
         "유료 자료: 유료로 제공하는 전문과 자료의 이용 조건은 신청하실 때 따로 안내합니다.",
         "외부 링크: 연결된 외부 사이트의 내용은 연구원이 책임지지 않습니다.",
         "변경: 약관과 홈페이지의 내용은 바뀔 수 있으며, 바뀐 약관은 이 페이지에 게시합니다."],
        ["These terms set the conditions for using the website (csai.re.kr) run by the China Securities Administration Institute.",
         "Nature of the content: articles, materials and indicators are for information and education. They are not investment advice or legal or tax advice. Decisions based on them are the user's responsibility.",
         "Copyright: content belongs to the institute or the original authors. Quotation with attribution is allowed; reproduction or commercial use needs prior consent.",
         "Paid materials: conditions for paid full texts and materials are given separately when you apply.",
         "Outside links: the institute is not responsible for the content of linked sites.",
         "Changes: these terms and the site's content may change; revised terms are posted on this page."],
        ["本条款规定由中国证券行政研究院运营的网站（csai.re.kr）的使用条件。",
         "内容性质：网站上的文章、资料和指标仅用于提供信息与教育，不构成投资建议或法律、税务意见。据此作出的判断及其结果由用户自行负责。",
         "著作权：内容的著作权归研究院或原作者所有。注明出处的引用是允许的，转载或商业使用须事先征得同意。",
         "付费资料：付费提供的全文与资料的使用条件，在申请时另行说明。",
         "外部链接：研究院不对所链接外部网站的内容负责。",
         "变更：本条款及网站内容可能变更，变更后的条款将在本页公布。"])) + eff
    b += sec("privacy", "PRIVACY", L("개인정보 안내", "Privacy notice", "隐私说明"), "", '<div class="prose">' + privacy_full + f'<h3>{L("현재 적용되는 원칙", "Principles that apply now", "目前适用的原则")}</h3>' + li([
        L("문의 단계에서는 응대에 필요한 최소한의 정보만 받습니다.", "At the inquiry stage we collect only the minimum needed to respond.", "咨询阶段仅收集回复所需的最少信息。"),
        L("문의 양식에 입력한 내용은 이 사이트에 저장되지 않습니다. 방문자가 직접 보내는 이메일로만 전달됩니다.", "What you type in the inquiry form is not stored on this site. It is delivered only in the email you send yourself.", "咨询表单中填写的内容不会保存在本网站，只会通过您亲自发送的邮件传达。"),
        L("뉴스레터 구독은 외부 구독 페이지(스티비)에서 이루어집니다.", "Newsletter subscription takes place on an external subscription page (Stibee).", "通讯订阅在外部订阅页面（Stibee）进行。"),
        f'{L("개인정보 관련 문의:", "Privacy questions:", "隐私相关咨询：")} <span class="mailto">{MAIL}</span>']) + "</div>")
    b += sec("terms", "TERMS", L("이용약관", "Terms of use", "使用条款"), "", '<div class="prose">' + terms_full + "</div>", "alt")
    b += sec("disclaimer", "DISCLAIMER", L("면책·저작권", "Disclaimer & copyright", "免责与版权"), "", '<div class="prose">' + li([
        L("본 사이트의 내용은 정보 제공을 위한 것이며, 특정 종목·상품의 매수·매도 권유나 투자 자문이 아닙니다.", "Content on this site is for information only. It is not investment advice or a recommendation to buy or sell any security or product.", "本网站内容仅供参考，不构成任何证券或产品的买卖建议或投资咨询。"),
        L("CSAI는 거시경제·산업·정책·공급망 분석과 기업의 전략적 의사결정 지원을 하며, 자산 운용·투자일임·투자중개를 하지 않습니다.", "CSAI provides macro, industry, policy and supply-chain analysis and supports companies' strategic decisions. It does not manage assets, exercise investment discretion or broker investments.", "CSAI提供宏观、产业、政策与供应链分析，并支持企业的战略决策；不从事资产管理、全权委托投资或投资中介。"),
        L("사이트에 실린 글·도표·영상의 저작권은 CSAI 또는 원저작자에게 있습니다. 인용할 때는 출처를 밝혀 주세요.", "Copyright in the text, charts and video on this site belongs to CSAI or the original authors. Please cite the source when quoting.", "本网站所载文字、图表与视频的版权归CSAI或原作者所有。引用时请注明出处。")]) + "</div>")
    return page("policy", title, lede, b, "")
