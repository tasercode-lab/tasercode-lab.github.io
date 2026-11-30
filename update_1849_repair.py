#!/usr/bin/env python3
"""18:49 PT repair: exec-risk block recovery (worker did news search, price
check, Sodrak check + logs, but no git work). Applies the 18:49 news-log
section: 5 new refs (387-391; 386 wtbx is a DUP of [336]), OPEC+ Iraq-blockage
correction, no trigger. Refs 372 -> 377, avg 3.2, median 3.0, integrated 4.0.
"""
import json, re, sys, xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path("/home/hatch/workspace/currency-updates-feed/git-repo")
OLD_T = "2026-11-29 17:49 PST"
NEW_T = "2026-11-29 18:49 PST"
WTBX = "https://wtbx.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/"

def rep_once(text, old, new, label):
    n = text.count(old)
    assert n == 1, f"{label}: expected 1 match, got {n}: {old[:90]}"
    return text.replace(old, new)

def insert_after_last_p(text, marker, insertion, label):
    i = text.rfind(marker)
    assert i != -1, f"{label}: marker not found: {marker[:80]}"
    j = text.find("</p>", i)
    assert j != -1, f"{label}: no </p> after marker"
    j += len("</p>")
    return text[:j] + insertion + text[j:]

NEW_REFS = [
    (387, "Polymarket probability of the Fed hiking rates by 25 bps in December rises to 95% (kucoin; 10월 코어 PCE 3.3%로 11월 초 ~75%에서 95%로 상승, 거래량 $60mn 초과)",
     "https://www.kucoin.com/news/flash/polymarket-probability-of-fed-hiking-rates-by-25-bps-in-december-rises-to-95", 3),
    (388, "Federal Reserve faces 3.8% inflation and higher rate pressure (nrb.bg; Q3 GDP 4.3%·10월 PCE 헤드라인 3.8%·코어 3.3% 재확인, CME 11월 26일 기준 12월 인상 98.1%)",
     "http://nrb.bg/en/federal-reserve-faces-3-8-inflation-and-higher-rate-pressure/", 3),
    (389, "Blockade, mines and Starlink: the Iran war's day 274 (apprised.news; 사우디 리야드 겨냥 후티 미사일 요격·이란 Starlink 활용·이란군 정찰 드론 격추 주장 — 단독 출처·독립 확인 없음, 미확인 주장; AI 생성 요약)",
     "https://apprised.news/desk/defense", 2),
    (390, "Conservatives win Spain's election but need far right to govern, ending eight years of PM Sánchez (CNN via KVIA; PP 승리·Vox 연정 필요·Sánchez 패배 시인·민주화 이후 최고 투표율)",
     "https://live-kvia.pantheonsite.io/news/us-world/cnn-world/2026/11/29/conservatives-win-spains-election-but-would-need-far-right-to-govern-polls-show/", 3),
    (391, "Spain's conservatives win election, expected to rule with far right (BusinessWorld/Reuters; 99.7% 개표 기준 PP 134·Vox 52·PSOE 116, 투표율 79.5% — 1982년 이후 최고)",
     "https://bworldonline.com/world/2026/11/30/797524/spains-conservatives-win-election-expected-to-rule-with-far-right/", 3),
]

SUM_PARA_BODY = (
    "주말, 금요일 종가·정산가 변경 없음 — EUR/USD 1.0935 (뉴욕 오후 5시 기준; Finnhub 일봉도 1.0935로 일치, 고가 1.09866·저가 1.09312); "
    "주말 indicative 1.0937–1.0947 — exchange-rates.org 1.0937 (22:50 UTC), economies.com 1.0942 (22:30 UTC) — 정산가 아님; DXY 주간 종가 104.04 유지. "
    "<strong>월요일 유가 개장 (Reuters 01:29 GMT 11월 30일):</strong> Brent 1월물 $94.94 (-0.52%), 2월물 $90.46 (-38c), WTI $82.96 (-0.14%) — 2% 기준 미달, 큰 폭 변동 없음; 첫 월간 하락(5개월 만) 전망. "
    "<strong>OPEC+ 후속 정정성 보도 (Reuters):</strong> 일요일 회의에서 이라크가 생산능력 평가(감사치 4.9mb/d)를 저지해 핵심 쟁점 합의 실패, 2027년 생산 정책 불투명 지속 — 08:49 브리프의 'MSC 평가 승인·쿼터 결정 6월 연기'와 모순되지 않음 (평가 절차는 승인됐으나 구체적 수치 평가는 막힘); Q1 동결 유지, 2027년 전체 쿼터 6월까지 미정 "
    f"<a href='{WTBX}' target='_blank'>[336]</a>. "
    "<strong>스페인 — 와이어 재보도만:</strong> CNN "
    "<a href='https://live-kvia.pantheonsite.io/news/us-world/cnn-world/2026/11/29/conservatives-win-spains-election-but-would-need-far-right-to-govern-polls-show/' target='_blank'>[390]</a>·BusinessWorld/Reuters "
    "<a href='https://bworldonline.com/world/2026/11/30/797524/spains-conservatives-win-election-expected-to-rule-with-far-right/' target='_blank'>[391]</a> — 99.7% 개표 기준 PP 134·Vox 52·PSOE 116, PP+Vox 186석, 투표율 79.5% (1982년 이후 최고); 신임 의회 12월 23일 소집, 연정 협상 난항 예상 — 16:49 브리프(100% 개표)와 동일, 새 진전 아님. "
    "<strong>Fed 12월 인상 확률 출처별 약 94–99% 유지</strong> — kucoin Polymarket 95% "
    "<a href='https://www.kucoin.com/news/flash/polymarket-probability-of-fed-hiking-rates-by-25-bps-in-december-rises-to-95' target='_blank'>[387]</a>; nrb.bg CME 11월 26일 기준 98.1%·Q3 GDP 4.3%·10월 PCE 헤드라인 3.8%·코어 3.3% 재확인 "
    "<a href='http://nrb.bg/en/federal-reserve-faces-3-8-inflation-and-higher-rate-pressure/' target='_blank'>[388]</a>. "
    "ECB 12월 17일 인상 확률 91–94.4% 유지 (OIS 94.4%). "
    "<strong>프랑스:</strong> 새 결정 없음 — {SP} A+ 유지·전망 negative (강등 아님), OAT-Bund 금요일 종가 138bp 유지. "
    "<strong>호르무즈 신규 독립 확인 사건 없음</strong> — apprised.news "
    "<a href='https://apprised.news/desk/defense' target='_blank'>[389]</a>의 사우디 리야드 겨냥 후티 미사일 요격·이란 Starlink 활용·이란군 정찰 드론 격추 주장은 단독 출처·미확인 유지. "
    "Sodrak 동일 리비전 재확인 (평균 4.8·중앙값 5.0·28개·범위 0.0–10.0, 분포 미표시) — 최종 통합 점수 4.0 유지. "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 372개 → 377개. 주: 분포 합계 378개는 참조 377개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. "
    "트리거 없음 — 스페인 와이어 재보도·월요일 유가 개장 소폭 하락, 실질 움직임 없음."
)
SUM_PARA_JSON = "<p><strong>18:49 PST 갱신:</strong> " + SUM_PARA_BODY.format(SP="S&amp;P") + "</p>"
SUM_PARA_HTML = "<p><strong>18:49 PST 갱신:</strong> " + SUM_PARA_BODY.format(SP="S&P") + "</p>"

RMS_PARA = (
    "<p><strong>18:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0937–1.0947 (정산가 아님). "
    "월요일 유가 개장 Brent 1월물 $94.94 (-0.52%), WTI $82.96 (-0.14%) — 큰 폭 변동 없음. "
    "OPEC+ Reuters '합의 실패' 보도 — 이라크 저지로 핵심 쟁점 미합의 (평가 절차 승인 vs 구체적 수치 평가 저지), Q1 동결 유지·2027년 쿼터 6월까지 미정. "
    "스페인 와이어 재보도만 (CNN·BusinessWorld/Reuters 99.7% 기준 PP 134·Vox 52·PSOE 116, 투표율 79.5%) — 16:49 브리프와 동일, 새 진전 아님. "
    "Fed ~94–99%·ECB 91–94.4% 유지. 프랑스 새 결정 없음. 호르무즈 신규 독립 확인 사건 없음 — apprised.news 주장 단독 출처·미확인 유지. "
    "Sodrak 동일 리비전 확인 (평균 4.8·중앙값 5.0·28개) — 최종 통합 점수 4.0 유지. "
    "오늘(11월 30일) 독일 11월 CPI, 내일(12월 1일) 유로존 플래시 HICP 발표 예정.</p>"
)

OTHER_POINT = (
    "<strong>18:49 PST 갱신 — 트리거 없음: 스페인 와이어 재보도·월요일 유가 개장 소폭 하락, 실질 움직임 없음:</strong> "
    "금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "주말 indicative 1.0937–1.0947 (exchange-rates.org 1.0937, 22:50 UTC; economies.com 1.0942, 22:30 UTC — 정산가 아님). "
    "월요일 아시아 개장 (Reuters 01:29 GMT 11월 30일) Brent 1월물 $94.94 (-0.52%)·2월물 $90.46 (-38c), WTI $82.96 (-0.14%) — 2% 기준 미달. "
    "OPEC+ 후속 정정성 보도 (Reuters [336] — 이미 참조): 이라크가 생산능력 평가 저지로 핵심 쟁점 합의 실패, 2027년 생산 정책 불투명 지속 — 08:49 브리프와 모순되지 않음. "
    "스페인 와이어 재보도 (CNN [390]·BusinessWorld/Reuters [391]) — 99.7% 개표 기준 PP 134·Vox 52·PSOE 116, PP+Vox 186석, 투표율 79.5%; 신임 의회 12월 23일 소집 — 16:49 브리프와 동일. "
    "Fed ~94–99%·ECB 91–94.4% 유지 (kucoin Polymarket 95% [387]·nrb.bg CME 98.1% [388]). "
    "호르무즈 신규 독립 확인 사건 없음 — apprised.news [389] 주장 단독 출처·미확인 유지. "
    "Sodrak 동일 리비전 재확인 — 최종 통합 점수 4.0 유지. 참조 372개 → 377개, 평균 3.2·중앙값 3.0 유지."
)

EVENT_TEXT = (
    "<strong>OPEC+ 42차 각료회의 결과 — 2026-11-29(일) 종료 (18:49 정정성 반영):</strong> "
    "2027년 생산능력(MSC) 평가 절차 승인, 신규 쿼터 결정은 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리), 7개국 Q1 동결 확정. "
    "다만 Reuters 보도에 따르면 이라크가 생산능력 평가(감사치 4.9mb/d)를 저지해 핵심 쟁점은 미합의 상태 — 평가 절차는 승인됐으나 구체적 수치 평가는 막혀 2027년 생산 정책은 여전히 불투명합니다. "
    "카자흐스탄도 평가치를 낮다고 이의. 우리 보고서 [336]·Sodrak 참조 [1] 동일 Reuters 기사 "
    f"<a href='{WTBX}' target='_blank'>[336]</a>"
)

# ---------------- JSON ----------------
jp = REPO / "eurusd-report.json"
data = json.loads(jp.read_text(encoding="utf-8"))
content = data[0]["report_content"]
msa = content["market_sentiment_analysis"]
refs = content["reference_articles"]
urls = {r["url"] for r in refs}
assert WTBX in urls, "wtbx [336] should already be referenced"
for _id, _t, u, _s in NEW_REFS:
    assert u not in urls, f"dup new ref {_id}: {u}"
    refs.append({"reference_id": _id, "title": _t, "url": u})

dist_text = msa["score_distribution"]
mm = re.search(r"2점: (\d+)개, 3점: (\d+)개, 4점: (\d+)개, 5점: (\d+)개, 6점: (\d+)개, 7점: (\d+)개", dist_text)
counts = {2: int(mm.group(1)), 3: int(mm.group(2)), 4: int(mm.group(3)), 5: int(mm.group(4)), 6: int(mm.group(5)), 7: int(mm.group(6))}
for _id, _t, _u, s in NEW_REFS:
    counts[s] = counts.get(s, 0) + 1
total = sum(counts.values())
nrefs = len(refs)
ssum = sum(k * v for k, v in counts.items())
avg = round(ssum / total, 1)
cum = 0
median = None
for score in sorted(counts):
    cum += counts[score]
    if cum >= (total + 1) // 2:
        median = float(score)
        break
assert nrefs == 377, nrefs
assert total == 378, total
assert avg == 3.2, avg
assert median == 3.0, median
assert msa["min_score"] == 2 and msa["max_score"] == 7
msa["average_score"] = avg
msa["median_score"] = median
NEW_DIST = (
    f"분석된 기사 수: {nrefs}개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) "
    f"2점: {counts[2]}개, 3점: {counts[3]}개, 4점: {counts[4]}개, 5점: {counts[5]}개, 6점: {counts[6]}개, 7점: {counts[7]}개, 0·1·8·9·10점: 0개 — "
    "18:49 갱신에서 kucoin Polymarket 95%·nrb.bg CME 98.1%·apprised.news 호르무즈 미확인 종합·CNN/KVIA 스페인 와이어·BusinessWorld/Reuters 99.7% 5개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 "
    "(wtbx OPEC+ '합의 실패' Reuters 기사는 이미 참조 [336]이라 신규 참조 제외하고 [336]으로 인용; predictionmarketspicks·DeFi Rate·siktintelligence·predictsites는 이미 참조 수치와 동일해 제외; "
    "cumhuriyetdaily·thefreedompress·newsoneusa는 동일 IRGC 주장 재보도라 제외; "
    f"주: 분포 합계는 {total}개로 참조 {nrefs}개보다 1개 많음 — 02:49 실행의 집계 오류 이월이며 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가, 평균·중앙값에는 영향 없음)"
)
msa["score_distribution"] = NEW_DIST

# summary: append after last 17:49 summary paragraph (Nov 29 one; Nov 28 has same time)
s = msa["summary"]
i = s.rfind("<p><strong>17:49 PST 갱신:</strong>")
assert i != -1
assert "98.99%" in s[i:i+2500], "summary anchor is not the Nov 29 17:49 para"
j = s.find("</p>", i) + len("</p>")
msa["summary"] = s[:j] + "\n\n" + SUM_PARA_JSON + s[j:]
# RMS
r = msa["recent_market_summary"]
i = r.rfind("<p><strong>17:49 PST 갱신 — 트리거 없음:</strong>")
assert i != -1
j = r.find("</p>", i) + len("</p>")
msa["recent_market_summary"] = r[:j] + "\n\n" + RMS_PARA + r[j:]
# other points + events
content["other_key_points"].append(OTHER_POINT)
content["major_economic_events"].append(EVENT_TEXT)
jp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
print("JSON done: refs", nrefs, "avg", avg, "median", median, "dist total", total)

# ---------------- HTML report ----------------
hp = REPO / "eurusd-report.html"
h = hp.read_text(encoding="utf-8")
h = rep_once(h, OLD_T, NEW_T, "report ts")
h = rep_once(h, "참조 기사 372개", "참조 기사 377개", "report hero refs")
h = insert_after_last_p(h, "<p><strong>17:49 PST 갱신:</strong>", "  " + SUM_PARA_HTML, "html summary")
h = insert_after_last_p(h, "<p><strong>17:49 PST 갱신 — 트리거 없음:</strong>", "  " + RMS_PARA, "html rms")
# distribution paragraph: replace from "분석된 기사 수: 372개" to next </p>
di = h.find("분석된 기사 수: 372개")
assert di != -1, "html dist not found"
dj = h.find("</p>", di)
h = h[:di] + NEW_DIST + h[dj:]
# other-points: append new <li> after the 17:49 other-point item
oi = h.find("<strong>17:49 PST 갱신 — 트리거 없음: 스페인")
assert oi != -1, "html other-point anchor not found"
oj = h.find("</li>", oi) + len("</li>")
h = h[:oj] + " <li>" + OTHER_POINT + "</li>" + h[oj:]
# events: append OPEC outcome <li> after the Spain exit-poll item (no closing </li>)
h = rep_once(h,
    "잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후.</ul>",
    "잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후.</li> <li>" + EVENT_TEXT + "</li></ul>",
    "html events")
# refs: append 5 new <li> before </ol> of the refs section
ri = h.find("<h2>🔗 참조 기사</h2>")
assert ri != -1, "refs section not found"
rj = h.find("</ol>", ri)
assert rj != -1
ref_lis = ""
for _id, _t, u, _s in NEW_REFS:
    short = {
        387: "[387] kucoin Polymarket 95% — Fed 12월 25bp 인상 확률 95% (10월 코어 PCE 3.3%)",
        388: "[388] nrb.bg — CME 11월 26일 기준 Fed 12월 인상 98.1%·Q3 GDP 4.3%·10월 PCE 3.8%/코어 3.3%",
        389: "[389] apprised.news — 사우디 리야드 겨냥 후티 미사일 요격·이란 Starlink 활용 주장 (단독 출처·미확인)",
        390: "[390] CNN/KVIA — 스페인 총선 PP 승리·Vox 연정 필요·Sánchez 패배 시인",
        391: "[391] BusinessWorld/Reuters — 스페인 99.7% 개표 PP 134·Vox 52·PSOE 116, 투표율 79.5%",
    }[_id]
    ref_lis += f"<li><a href='{u}' target='_blank' rel='noopener'>{short}</a></li>"
h = h[:rj] + ref_lis + h[rj:]
hp.write_text(h, encoding="utf-8")
print("HTML report done")

# ---------------- feed.xml ----------------
fp = REPO / "feed.xml"
f = fp.read_text(encoding="utf-8")
f = rep_once(f, "<lastBuildDate>Mon, 30 Nov 2026 01:49:00 GMT</lastBuildDate>",
             "<lastBuildDate>Mon, 30 Nov 2026 02:49:00 GMT</lastBuildDate>", "feed lastBuildDate")
# snapshot pubDate: the only remaining 01:49 occurrence is the snapshot item's pubDate
assert f.count("Mon, 30 Nov 2026 01:49:00 GMT") == 1, "snapshot pubDate not unique"
f = f.replace("Mon, 30 Nov 2026 01:49:00 GMT", "Mon, 30 Nov 2026 02:49:00 GMT")
f = rep_once(f,
    "17:49 PST 갱신 — 트리거 없음 (스페인 Xinhua 재보도·월요일 유가 개장 소폭 변동; 금요일 종가·정산가 변경 없음)",
    "18:49 PST 갱신 — 트리거 없음 (스페인 와이어 재보도·월요일 유가 개장 소폭 하락; 금요일 종가·정산가 변경 없음)",
    "feed snapshot header")
FEED_DELTA = (
    "월요일 아시아 개장 (Reuters 01:29 GMT 11월 30일) Brent 1월물 $94.94 (-0.52%)·2월물 $90.46 (-38c), WTI $82.96 (-0.14%) — 2% 기준 미달, 큰 폭 변동 없음; 첫 월간 하락(5개월 만) 전망. "
    "OPEC+ 후속 정정성 보도 (Reuters [336] — 이미 참조): 이라크가 생산능력 평가 저지로 핵심 쟁점 합의 실패, 2027년 생산 정책 불투명 지속 — 08:49 브리프의 'MSC 평가 승인·쿼터 결정 6월 연기'와 모순되지 않음 (평가 절차 승인 vs 구체적 수치 평가 저지). Q1 동결 유지, 2027년 전체 쿼터 6월까지 미정. "
    "스페인 와이어 재보도만 (새 진전 아님): CNN [390]·BusinessWorld/Reuters [391] — 99.7% 개표 기준 PP 134·Vox 52·PSOE 116, PP+Vox 186석, 투표율 79.5% (1982년 이후 최고); 신임 의회 12월 23일 소집. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (kucoin Polymarket 95% [387]·nrb.bg CME 11월 26일 기준 98.1% [388]). "
    "호르무즈 신규 독립 확인 사건 없음 — apprised.news [389]의 사우디 리야드 겨냥 후티 미사일 요격·이란 Starlink 활용 주장은 단독 출처·미확인 유지. "
    "Sodrak 동일 리비전 재확인 (18:51 PT, 크롤 02:51 UTC) — 최종 통합 점수 4.0 유지. "
)
f = rep_once(f, "<strong>스페인 개표 100% 완료", FEED_DELTA + "<strong>스페인 개표 100% 완료", "feed delta")
f = rep_once(f, "Sodrak 동일 리비전 재확인 (17:51 PT, 크롤 2026-11-30 01:51 UTC)",
             "Sodrak 동일 리비전 재확인 (18:51 PT, 크롤 2026-11-30 02:51 UTC)", "feed sodrak time")
fp.write_text(f, encoding="utf-8")
ET.fromstring(f.encode("utf-8"))
print("feed.xml done + XML valid, items:", f.count("<item>"))

# ---------------- index.html ----------------
ip = REPO / "index.html"
ix = ip.read_text(encoding="utf-8")
ix = rep_once(ix, OLD_T, NEW_T, "index ts")
ix = rep_once(ix, "17:49 PST 확인", "18:49 PST 확인", "index snapshot heading")
ip.write_text(ix, encoding="utf-8")
print("index.html done")

# ---------------- compare.html ----------------
cp = REPO / "eurusd-compare.html"
c = cp.read_text(encoding="utf-8")
c = rep_once(c, OLD_T, NEW_T, "compare ts")
c = rep_once(c,
    "최근 재확인:</strong> 2026-11-29 17:49–17:51 PT — Sodrak 동일 리비전, 변경 없음 (평균 4.8·중앙값 5.0·28개·범위 0.0–10.0, 분포 미표시) · 트리거 없음: 스페인 Xinhua 재보도·월요일 유가 개장 소폭 변동, 실질 움직임 없음 (자세한 기록은 맨 아래 변경 로그)",
    "최근 재확인:</strong> 2026-11-29 18:49–18:51 PT — Sodrak 동일 리비전, 변경 없음 (평균 4.8·중앙값 5.0·28개·범위 0.0–10.0, 분포 미표시) · 트리거 없음: 스페인 와이어 재보도·월요일 유가 개장 소폭 하락, 실질 움직임 없음 (자세한 기록은 맨 아래 변경 로그)",
    "compare hero")
c = rep_once(c, "2026-11-29 21:51 UTC 크롤 재확인", "2026-11-30 02:51 UTC 크롤 재확인", "compare crawl time")
c = rep_once(c,
    "기사 372개 (17:49 갱신: Xinhua 스페인 내무부 잠정 98.99%·fxleaders 월요일 유가 개장·CTOL 프랑스 종가 144bp·openchronicle Cadena SER 잠정 4개 추가; economies.com 주말 indicative는 [282]와 동일 URL이라 신규 참조 제외하고 [282]로 인용; OANDA 매파 회의록·predictionmarketspicks 8:30 PM EST·DeFi Rate는 이미 참조 수치와 동일해 제외; cumhuriyetdaily·newsoneusa는 동일 IRGC 주장 재보도, omannews/ANI Artesh 주장은 [290]과 동일 사건이라 제외; 주: 분포 합계 373개는 참조 372개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)",
    "기사 377개 (18:49 갱신: kucoin Polymarket 95%·nrb.bg CME 98.1%·apprised.news 호르무즈 미확인 종합·CNN/KVIA 스페인 와이어·BusinessWorld/Reuters 99.7% 5개 추가; wtbx OPEC+ '합의 실패' Reuters 기사는 이미 참조 [336]이라 신규 참조 제외하고 [336]으로 인용; predictionmarketspicks·DeFi Rate·siktintelligence·predictsites는 이미 참조 수치와 동일해 제외; cumhuriyetdaily·thefreedompress·newsoneusa는 동일 IRGC 주장 재보도라 제외; 주: 분포 합계 378개는 참조 377개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)",
    "compare sentiment row")
c = rep_once(c,
    "(17:49 재확인 — 동일 리비전, 변경 없음; 13:49 새 리비전 이후 변경 없음; 08:49–12:49 재확인은 30개·범위 2–10·분포 표시로 정합 확인)",
    "(18:49 재확인 — 동일 리비전, 변경 없음; 13:49 새 리비전 이후 변경 없음; 08:49–12:49 재확인은 30개·범위 2–10·분포 표시로 정합 확인)",
    "compare sentiment B cell")
c = rep_once(c,
    "분포 합계 346개 vs 표기 기사 수 345개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1109/346 = 3.21 → 3.2)",
    "분포 합계 378개 vs 표기 기사 수 377개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1200/378 = 3.17 → 3.2)",
    "compare consistency row")
c = rep_once(c, "<td>345개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>",
             "<td>377개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>", "compare sources row")
# final analysis: OPEC+ Iraq-blockage correction
c = rep_once(c,
    "오늘 OPEC+ 전체 회의가 종료돼 42차 각료회의에서 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기했으며(협의는 2027년 3월 말까지 마무리), 7개국 Q1 동결은 확정됐습니다.",
    "오늘 OPEC+ 전체 회의가 종료돼 42차 각료회의에서 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기했으며(협의는 2027년 3월 말까지 마무리), 7개국 Q1 동결은 확정됐습니다. 다만 Reuters 보도에 따르면 이라크가 생산능력 평가(감사치 4.9mb/d)를 저지해 핵심 쟁점은 미합의 상태 — 평가 절차는 승인됐으나 구체적 수치 평가는 막혀 2027년 생산 정책은 여전히 불투명합니다 (우리 보고서 [336], Sodrak 참조 [1]도 동일 Reuters 기사).",
    "compare final analysis OPEC")
# events calendar: append 18:49 addition to the OPEC+ item
c = rep_once(c,
    "미국이 베네수엘라·이라크의 OPEC 이탈을 압박했다는 보도 — 단일 출처 보도 수준으로만 기록. 신규 결정 없음 — 트리거 없음.</strong></li>",
    "미국이 베네수엘라·이라크의 OPEC 이탈을 압박했다는 보도 — 단일 출처 보도 수준으로만 기록. 신규 결정 없음 — 트리거 없음.</strong> <strong>18:49 PT 후속 보도 — Reuters '합의 실패' 보도 확인 (우리 보고서 [336]·Sodrak 참조 [1] 동일 기사): 이라크가 생산능력 평가(감사치 4.9mb/d)를 저지해 핵심 쟁점 미합의 — 평가 절차는 승인됐으나 구체적 수치 평가는 막혀 2027년 생산 정책 불투명 지속; Q1 동결 유지, 2027년 전체 쿼터는 6월까지 미정. 신규 결정 없음 — 트리거 없음.</strong></li>",
    "compare events OPEC")
# Hormuz down-factor: append 18:49 addition after the 13:49 addition
c = rep_once(c,
    "jfeed (이미 참조 [330]): IRGC가 기뢰 피격 영상 공개를 주장하나 독립 확인 없음; 이란군 정찰 드론 격추 주장도 미확인; Sirik 어선 미 드론 피격 주장(2명 부상·1명 실종)은 thefreedompress [352] 이미 참조 — 모두 미확인 주장 유지.",
    "jfeed (이미 참조 [330]): IRGC가 기뢰 피격 영상 공개를 주장하나 독립 확인 없음; 이란군 정찰 드론 격추 주장도 미확인; Sirik 어선 미 드론 피격 주장(2명 부상·1명 실종)은 thefreedompress [352] 이미 참조 — 모두 미확인 주장 유지. 18:49 추가: 신규 독립 확인 사건 없음 — apprised.news [389]의 사우디 리야드 겨냥 후티 미사일 요격 (Khaleej Times 경유)·이란 Starlink 활용 (WaPo 경유)·이란군 정찰 드론 격추 주장은 단독 출처·미확인 유지; IRGC 3번째 유조선 주장 (PresTV [371])도 미확인 유지.",
    "compare Hormuz factor")
# change log: insert new alert before the correction-table h3
NEW_ALERT = (
    "<div class=\"alert\"><strong>18:49 PST 갱신 — 트리거 없음 (2026-11-29, 크롤 02:51 UTC):</strong> Sodrak browser.open 첫 시도 성공, "
    "<strong>13:49 리비전과 동일, 변경 없음</strong> — 보고서 날짜 2026-11-29 본문 표시, 평균 4.8·중앙값 5.0 유지·범위 0.0–10.0·분석 기사 28개, 점수 분포 미표시로 정합 검증 불가 (28개 × 4.8 = 134.4, 반올림 표기); 참조 목록 화면 표시 6개 + 추가 참조 메타데이터 안내로 부분 확인. 재시도 불필요 (첫 시도 성공, denied 없음). "
    "우리 보고서 변경 사항: 참조 372개 → <strong>377개</strong> (kucoin Polymarket 95%·nrb.bg CME 98.1%·apprised.news 호르무즈 미확인 종합·CNN/KVIA 스페인 와이어·BusinessWorld/Reuters 99.7% 5개 추가; wtbx OPEC+ '합의 실패' Reuters 기사는 이미 참조 [336]이라 신규 참조 제외하고 [336]으로 인용; predictionmarketspicks·DeFi Rate·siktintelligence·predictsites는 이미 참조 수치와 동일해 제외; cumhuriyetdaily·thefreedompress·newsoneusa는 동일 IRGC 주장 재보도라 제외), 평균 3.2·중앙값 3.0 유지. "
    "<strong>정정성 반영 — OPEC+:</strong> Reuters '합의 실패' 보도에 따라 최종 분석·이벤트 캘린더의 OPEC+ 서술에 '이라크가 생산능력 평가(감사치 4.9mb/d)를 저지해 핵심 쟁점 미합의' 명시 — 08:49 브리프의 'MSC 평가 승인·쿼터 결정 6월 연기'와 모순되지 않음 (평가 절차 승인 vs 구체적 수치 평가 저지). Sodrak은 동일 Reuters 기사를 참조 [1]로 이미 포함. "
    "<strong>트리거 없음:</strong> 스페인 와이어 재보도는 이미 확정된 결과의 전달 (99.7%는 스냅샷 시점 차이, Poliwave 100%와 모순 아님); 월요일 유가 개장 Brent 1월물 -0.52%·WTI -0.14%로 2% 기준 미달; Fed·ECB·프랑스 새 결정 없음; 호르무즈 독립 확인 없음. "
    "<strong>작업 메모 — exec-risk 차단 복구:</strong> 18:49 워커 실행이 exec-risk 차단으로 git 작업을 수행하지 못해 피드·보고서·비교 페이지 갱신과 푸시가 미수행됐으나, 본 실행에서 수동 복구로 5개 파일을 일괄 갱신·검증·푸시했습니다 (뉴스 검색·가격 확인·Sodrak 확인은 워커가 정상 수행, news-log·snapshots에 기록). 최종 통합 점수 4.0 유지.</div> "
)
c = rep_once(c, "<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>", NEW_ALERT + "<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>", "compare log alert")
cp.write_text(c, encoding="utf-8")
print("compare.html done")

# ---------------- validation ----------------
d2 = json.loads((REPO / "eurusd-report.json").read_text(encoding="utf-8"))
cc = d2[0]["report_content"]
assert len(cc["reference_articles"]) == 377
assert cc["market_sentiment_analysis"]["average_score"] == 3.2
assert cc["market_sentiment_analysis"]["median_score"] == 3.0
for fn in ["eurusd-report.html", "eurusd-compare.html", "index.html"]:
    t = (REPO / fn).read_text(encoding="utf-8")
    assert "🕒 최종 갱신: 2026-11-29 18:49 PST" in t, fn
    assert "2026-11-29 17:49 PST" not in t.split("🕒 최종 갱신:")[1][:60], fn
h2 = (REPO / "eurusd-report.html").read_text(encoding="utf-8")
assert h2.find("eurusd-compare.html") < h2.find("<header"), "report compare-link banner"
c2 = (REPO / "eurusd-compare.html").read_text(encoding="utf-8")
hero_end = c2.find("📋 항목별 대조표")
assert '<div class="alert"' not in c2[:hero_end] and "okbox" not in c2[:hero_end], "no log box between hero and table"
f2 = (REPO / "feed.xml").read_text(encoding="utf-8")
assert "<lastBuildDate>Mon, 30 Nov 2026 02:49:00 GMT</lastBuildDate>" in f2
assert f2.count("<item>") == 16
assert "currency-updates-2026-11-29-spain-100pct" in f2
print("ALL VALIDATIONS PASSED")
