#!/usr/bin/env python3
"""19:49 PT hourly update (2026-11-29). Follows update_1849_repair.py.

SODRAK NEW REVISION (first-try browser.open success, 19:51 PT, crawl
2026-11-30 03:51 UTC): average 4.8 -> 4.0, median 5.0 -> 4.5, 28 -> 30
articles, range 0.0-10.0 -> 1-7, distribution now SHOWN and internally
consistent (1:3, 2:4, 3:3, 4:5, 5:10, 6:4, 7:1 = 30, sum 121,
121/30 = 4.03 -> 4.0; median (4+5)/2 = 4.5). Integrated score
(3.2+4.0)/2 = 3.6 (was 4.0 with Sodrak 4.8). No retry needed.

NEWS: Monday Asia open quiet. EUR/USD 1.0911-1.0930 (box 1.088-1.100 held),
DXY 104.08-104.11 near 20-month high. Oil Brent Jan $94.94 (-0.52%),
WTI $82.96 (-0.14%) - under 2% threshold; November ~20% fall, first
monthly loss in five. Fed ~94-99% unchanged (DeFi Rate 10:19 PM ET,
predictsites 00:20 UTC, cryptoslate 02:22 UTC - same values as refs
[150]/[378], no new ref). German CPI due 13:00 GMT today (fcast 2.8%),
eurozone flash HICP tomorrow 12-01 10:00 UTC (cons. 3.9%), Lagarde at
ECON committee 14:30 GMT today. France: no new decision; EC 2027 deficit
5.4% vs gov 5.0% (already ref [53]). Hormuz: no independent confirmation
- discoveryalert analysis of IRGC 3rd-tanker claim (same event as
PresTV [371]); 'six tankers sunk' claim is Mehr single-source, unconfirmed,
log only. Spain: no new development. No trigger.

NEW REFS 392-397 (6): FXStreet France recession, Vantage DXY, indianwitness
oil monthly loss, discoveryalert IRGC 3rd claim, 1trader German CPI preview,
Edge week ahead. Dedup: talayinsight EC budget = [53], financefeeds
Brent $95.44 = [322]; predictsites/DeFi Rate/cryptoslate same values;
metapress/straits.live/tokenpost/thechronicle = same IRGC 3rd-claim re-reports.
Refs 377 -> 383, avg 3.2, median 3.0, integrated 3.6.
"""
import json, re, xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path("/home/hatch/workspace/currency-updates-feed/git-repo")
OLD_T = "2026-11-29 18:49 PST"
NEW_T = "2026-11-29 19:49 PST"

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

def regex_once(text, pattern, new, label, flags=0):
    m = list(re.finditer(pattern, text, flags))
    assert len(m) == 1, f"{label}: expected 1 match, got {len(m)}: {pattern[:80]}"
    return text[:m[0].start()] + new + text[m[0].end():]

NEW_REFS = [
    (392, "Euro softens below 1.0950 as France enters technical recession, German data looms (FXStreet; 월요일 아시아 초반 EUR/USD ~1.0930, 프랑스 Q3 -0.2% 기술적 침체·독일 11월 CPI 대기, RSI ~32 과매도권·지지 1.0835)",
     "https://www.fxstreet.com/news/euro-softens-below-10950-as-france-enters-technical-recession-german-data-looms-202611300031", 3),
    (393, "US Dollar Index climbs to highest since early 2025 on rate bets (Vantage; DXY 104.113, +0.14%, 11월 30일 02:30 UTC, 20개월 고점권, CME FedWatch 12월 9일 인상 사실상 확실시)",
     "https://www.vantagemarkets.co/market-news/us-dollar-index-climbs-to-highest-level-since-early-2025-ai-rally-fed-hike-bets-november-30-2026/", 3),
    (394, "Oil market faces sharp November correction as Brent approaches $95 (indianwitness; 11월 약 20% 하락으로 5개월 만 첫 월간 하락 전망, Brent ~$95·WTI ~$83, OPEC+ 용량 분쟁으로 2027년 목표 연기 — 이라크 4.9mb/d 이의)",
     "https://www.indianwitness.com/news/commodities/oil-market-faces-sharp-november-correction-as-brent-approaches-95-per-barrel/", 3),
    (395, "Strait of Hormuz shipping risk jumps on IRGC mine claim (discoveryalert; IRGC 3번째 유조선 기뢰 피격 주장 분석 — CENTCOM·UKMTO·오만·선주·보험사 모두 확인/부인 없음, 선박명·국적·선원 상태 미공개, 미확인 주장; 사우디 주도 연합군 순항미사일 3기·드론 1기 요격)",
     "https://discoveryalert.com/news/strait-hormuz-shipping-risk-irgc-mine-claim-november-2026/", 2),
    (396, "Germany CPI Nov 2026 preview: forecast 2.8%, prev 2.8% (1trader; 독일 11월 예비 CPI 11월 30일 13:00 GMT 발표 예정, 프랑스·스페인 물가 둔화 후 독일이 유로존 12월 1일 플래시 HICP의 선행 신호)",
     "https://1trader.com/en/de-cpi-2026-11-30/", 3),
    (397, "The week ahead 29 November to 5 December: OPEC+ meetings, euro area inflation and US jobs (Edge Consultancy; Lagarde 유럽의회 ECON 위원회 월요일 14:30 GMT 출석, ECB 결정 12월 16–17일, 유로존 플래시 HICP 12월 1일·NFP 12월 4일·OECD 전망 12월 4일)",
     "https://edgeconsultancykw.com/week-ahead-29-november-5-december-2026/", 3),
]

SUM_PARA_BODY = (
    "주말에서 월요일 아시아로 — 금요일 종가·정산가 변경 없음: EUR/USD 1.0935 (뉴욕 오후 5시 기준; Finnhub 일봉도 1.0935로 일치, 고가 1.09866·저가 1.09312). "
    "<strong>월요일 아시아 개장:</strong> EUR/USD 1.0911–1.0930 (marketpandai 1.0911, 01:50 UTC, -0.26%; FXStreet ~1.0930, 아시아 초반) — 주간 박스권 1.088–1.100 유지, 이탈 없음; "
    "DXY 104.08–104.11로 20개월 고점권 (+0.14%, Vantage) "
    f"<a href='https://www.vantagemarkets.co/market-news/us-dollar-index-climbs-to-highest-level-since-early-2025-ai-rally-fed-hike-bets-november-30-2026/' target='_blank'>[393]</a>. "
    "프랑스 기술적 침체(Q3 -0.2%)가 유로 약세 요인으로 재확인됨 "
    f"<a href='https://www.fxstreet.com/news/euro-softens-below-10950-as-france-enters-technical-recession-german-data-looms-202611300031' target='_blank'>[392]</a>. "
    "<strong>유가:</strong> 월요일 아시아 개장 Brent 1월물 $94.94 (-0.52%)·WTI $82.96 (-0.14%) — 2% 기준 미달, 큰 폭 변동 없음; 11월 약 20% 하락으로 5개월 만 첫 월간 하락 전망 "
    f"<a href='https://www.indianwitness.com/news/commodities/oil-market-faces-sharp-november-correction-as-brent-approaches-95-per-barrel/' target='_blank'>[394]</a>; "
    "1월물 Brent 오늘(11월 30일) 마지막 거래일, 2월물 정산 $90.84 — 화면 가격 혼동 금지. OPEC+는 2027년 쿼터 6월 연기·Q1 동결 유지, 이라크 저지로 핵심 쟁점 미합의 (우리 보고서 [336]·Sodrak 참조 [1] 동일 Reuters 기사). "
    "<strong>Fed 12월 인상 확률 출처별 약 94–99% 유지</strong> — DeFi Rate 11월 29일 10:19 PM ET 스냅샷 Kalshi 93.5%·Polymarket 94.5% (이미 참조 [150]과 동일), predictsites 00:20 UTC Kalshi 94%·Polymarket 95% (이미 참조 [378]과 동일), cryptoslate Polymarket 94.5% (02:22 UTC 동기화, 동일 수치라 신규 참조 제외). "
    "<strong>ECB:</strong> 독일 11월 CPI 오늘 13:00 GMT 발표 예정 (예상 2.8%·10월 2.8%) "
    f"<a href='https://1trader.com/en/de-cpi-2026-11-30/' target='_blank'>[396]</a>; "
    "유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%); Lagarde는 오늘 14:30 GMT 유럽의회 ECON 위원회 출석 "
    f"<a href='https://edgeconsultancykw.com/week-ahead-29-november-5-december-2026/' target='_blank'>[397]</a>. "
    "<strong>프랑스:</strong> 새 결정 없음 — {SP} A+ 유지·전망 negative (강등 아님), OAT-Bund 금요일 종가 138bp 유지; EC는 11월 24일 2027년 초안 예산을 부합 판정했으나 적자 5.4% 전망 (정부 목표 5.0%) — 이미 참조 [53]. "
    "<strong>호르무즈 신규 독립 확인 사건 없음</strong> — discoveryalert "
    f"<a href='https://discoveryalert.com/news/strait-hormuz-shipping-risk-irgc-mine-claim-november-2026/' target='_blank'>[395]</a> 분석: IRGC 3번째 유조선 주장(Tasnim 경유)은 CENTCOM·UKMTO·오만·선주·보험사 모두 확인/부인 없음, 선박명·국적·선원 상태 미공개 — PresTV [371]과 동일 사건, 미확인 유지; "
    "pan.parallax.kr의 '유조선 6척 침몰' IRGC 주장은 Mehr 경유 단독 출처·미확인 (참조 미추가, 로그에만 기록). "
    "<strong>스페인:</strong> 새 진전 없음 (와이어 추가 보도 없음). "
    "<strong>Sodrak 새 리비전 확인 (19:51 PT, 크롤 03:51 UTC) — 평균 4.8→4.0·중앙값 5.0→4.5·28개→30개·범위 0.0–10.0→1–7, 분포 표시로 정합 확인 (121/30 = 4.03 → 4.0; 중앙값 (4+5)/2 = 4.5) — 최종 통합 점수 (3.2+4.0)/2 = 3.6으로 변경 (이전 4.0은 Sodrak 4.8 반영 시 마지막 확인값).</strong> "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 377개 → 383개. 트리거 없음 — 월요일 아시아 EUR/USD·유가 소폭 변동, 실질 움직임 없음."
)
SUM_PARA_JSON = "<p><strong>19:49 PST 갱신:</strong> " + SUM_PARA_BODY.format(SP="S&amp;P") + "</p>"
SUM_PARA_HTML = "<p><strong>19:49 PST 갱신:</strong> " + SUM_PARA_BODY.format(SP="S&P") + "</p>"

RMS_PARA = (
    "<p><strong>19:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 월요일 아시아 EUR/USD 1.0911–1.0930 (박스권 1.088–1.100 유지, 이탈 없음), DXY 104.08–104.11 (20개월 고점권). "
    "유가 Brent 1월물 $94.94 (-0.52%)·WTI $82.96 (-0.14%) — 큰 폭 변동 없음; 11월 약 20% 하락으로 5개월 만 첫 월간 하락 전망. "
    "Fed ~94–99%·ECB 91–94.4% 유지. 독일 11월 CPI 오늘 13:00 GMT (예상 2.8%), 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%). "
    "프랑스 새 결정 없음. 호르무즈 신규 독립 확인 사건 없음 — IRGC 3번째 유조선 주장 미확인 유지 (discoveryalert [395]). 스페인 새 진전 없음. "
    "Sodrak 새 리비전 확인 (평균 4.0·중앙값 4.5·30개) — 최종 통합 점수 3.6으로 변경. "
    "오늘(11월 30일) 독일 11월 CPI·Brent 1월물 마지막 거래일, 내일(12월 1일) 유로존 플래시 HICP 발표 예정.</p>"
)

OTHER_POINT = (
    "<strong>19:49 PST 갱신 — 트리거 없음: Sodrak 새 리비전·월요일 아시아 소폭 변동, 실질 움직임 없음:</strong> "
    "금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "월요일 아시아 EUR/USD 1.0911–1.0930 (marketpandai 1.0911, 01:50 UTC, -0.26%; FXStreet ~1.0930, 아시아 초반 — 정산가 아님; Finnhub OANDA 11월 29일 일봉 1.09161, -0.17%, 고가 1.09425·저가 1.0904 — 정산가 아님), DXY 104.08–104.11 (20개월 고점권, Vantage [393]). "
    "유가 월요일 아시아 개장 Brent 1월물 $94.94 (-0.52%)·WTI $82.96 (-0.14%) — 2% 기준 미달; 11월 약 20% 하락으로 5개월 만 첫 월간 하락 전망 [394]. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (DeFi Rate 10:19 PM ET·predictsites 00:20 UTC·cryptoslate 02:22 UTC 모두 이미 참조 수치와 동일해 신규 참조 제외). "
    "ECB 12월 17일 인상 확률 91–94.4% 유지; 독일 11월 CPI 오늘 13:00 GMT (예상 2.8%) [396], 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%), Lagarde 오늘 14:30 GMT ECON 위원회 출석 [397]. "
    "프랑스 새 결정 없음 — EC 2027년 적자 5.4% 전망 (정부 목표 5.0%), 이미 참조 [53]. "
    "호르무즈 신규 독립 확인 사건 없음 — discoveryalert [395]의 IRGC 3번째 유조선 주장 분석 (CENTCOM·UKMTO·오만 확인/부인 없음, 미확인 유지); '유조선 6척 침몰' 주장은 Mehr 경유 단독 출처·미확인 (참조 미추가). "
    "스페인 새 진전 없음. Sodrak 새 리비전 확인 — 평균 4.0·중앙값 4.5·30개, 분포 정합 확인, 최종 통합 점수 3.6으로 변경 (이전 4.0은 Sodrak 4.8 반영 시 마지막 확인값)."
)

EVENT_TEXT = (
    "<strong>독일 11월 CPI·유로존 플래시 HICP — 2026-11-30/12-01 (19:49 추가):</strong> "
    "독일 11월 예비 CPI 오늘 11월 30일 13:00 GMT 발표 예정 (예상 2.8% y/y·10월 2.8% — 1trader [396]); "
    "유로존 11월 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%·10월 4.0%·코어 2.6%); 프랑스 조화 HICP 3.2%·스페인 4.1% 모두 전망 하회로 유로존 수치 하회 가능성; "
    "Lagarde 오늘 14:30 GMT 유럽의회 ECON 위원회 출석 [397]. ECB 결정 12월 17일 (인상 확률 91–94.4%)."
)

# ---------------- JSON ----------------
jp = REPO / "eurusd-report.json"
data = json.loads(jp.read_text(encoding="utf-8"))
content = data[0]["report_content"]
msa = content["market_sentiment_analysis"]
refs = content["reference_articles"]
urls = {r["url"] for r in refs}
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
assert nrefs == 383, nrefs
assert total == 384, total
assert avg == 3.2, avg
assert median == 3.0, median
assert msa["min_score"] == 2 and msa["max_score"] == 7
msa["average_score"] = avg
msa["median_score"] = median
NEW_DIST = (
    f"분석된 기사 수: {nrefs}개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) "
    f"2점: {counts[2]}개, 3점: {counts[3]}개, 4점: {counts[4]}개, 5점: {counts[5]}개, 6점: {counts[6]}개, 7점: {counts[7]}개, 0·1·8·9·10점: 0개 — "
    "19:49 갱신에서 FXStreet 프랑스 침체·Vantage DXY 20개월 고점·indianwitness 유가 월간 하락·discoveryalert IRGC 3번째 주장 분석·1trader 독일 CPI 프리뷰·Edge 주간 전망 6개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 "
    "(talayinsight EC 프랑스 예산·financefeeds Brent $95.44는 이미 참조 [53]·[322]라 신규 참조 제외하고 해당 번호로 인용; predictionmarketspicks·DeFi Rate·predictsites·cryptoslate는 이미 참조 수치와 동일해 제외; "
    "metapress·straits.live·tokenpost·thechronicle은 동일 IRGC 3번째 주장 재보도라 제외; "
    f"주: 분포 합계는 {total}개로 참조 {nrefs}개보다 1개 많음 — 02:49 실행의 집계 오류 이월이며 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가, 평균·중앙값에는 영향 없음)"
)
msa["score_distribution"] = NEW_DIST

# summary: append after LAST 18:49 summary paragraph (Nov 29 one; Nov 28 has same time)
s = msa["summary"]
i = s.rfind("<p><strong>18:49 PST 갱신:</strong>")
assert i != -1
assert "Sodrak 동일 리비전" in s[i:i+4000], "summary anchor is not the Nov 29 18:49 para"
j = s.find("</p>", i) + len("</p>")
msa["summary"] = s[:j] + "\n\n" + SUM_PARA_JSON + s[j:]
# RMS
r = msa["recent_market_summary"]
i = r.rfind("<p><strong>18:49 PST 갱신 — 트리거 없음:</strong>")
assert i != -1
assert "Sodrak 동일 리비전" in r[i:i+3000], "rms anchor is not the Nov 29 18:49 para"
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
h = rep_once(h, "🕒 최종 갱신: " + OLD_T, "🕒 최종 갱신: " + NEW_T, "report ts")
h = rep_once(h, "참조 기사 377개", "참조 기사 383개", "report hero refs")
h = insert_after_last_p(h, "<p><strong>18:49 PST 갱신:</strong>", "  " + SUM_PARA_HTML, "html summary")
h = insert_after_last_p(h, "<p><strong>18:49 PST 갱신 — 트리거 없음:</strong>", "  " + RMS_PARA, "html rms")
# distribution paragraph: replace from "분석된 기사 수: 377개" to next </p>
di = h.find("분석된 기사 수: 377개")
assert di != -1, "html dist not found"
dj = h.find("</p>", di)
h = h[:di] + NEW_DIST + h[dj:]
# other-points: append new <li> after the 18:49 other-point item
oi = h.find("<strong>18:49 PST 갱신 — 트리거 없음: 스페인 와이어 재보도")
assert oi != -1, "html other-point anchor not found"
oj = h.find("</li>", oi) + len("</li>")
h = h[:oj] + " <li>" + OTHER_POINT + "</li>" + h[oj:]
# events: append new <li> after the OPEC 42nd-meeting item (end of events list)
h = rep_once(h,
    "Sodrak 참조 [1] 동일 Reuters 기사 <a href='https://wtbx.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/' target='_blank'>[336]</a></li></ul>",
    "Sodrak 참조 [1] 동일 Reuters 기사 <a href='https://wtbx.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/' target='_blank'>[336]</a></li> <li>" + EVENT_TEXT + "</li></ul>",
    "html events")
# refs: append 6 new <li> before </ol> of the refs section
ri = h.find("<h2>🔗 참조 기사</h2>")
assert ri != -1, "refs section not found"
rj = h.find("</ol>", ri)
assert rj != -1
short = {
    392: "[392] FXStreet — EUR/USD, 프랑스 기술적 침체로 1.0950 하회·월요일 아시아 ~1.0930 (RSI ~32·지지 1.0835)",
    393: "[393] Vantage — DXY 104.113, 20개월 고점권 (+0.14%, 11월 30일 02:30 UTC)",
    394: "[394] indianwitness — 유가 11월 약 20% 하락, 5개월 만 첫 월간 하락 전망",
    395: "[395] discoveryalert — IRGC 3번째 유조선 주장 분석 (CENTCOM·UKMTO·오만 확인/부인 없음, 미확인)",
    396: "[396] 1trader — 독일 11월 CPI 프리뷰 (예상 2.8%·10월 2.8%, 11월 30일 13:00 GMT)",
    397: "[397] Edge Consultancy — 주간 전망 (Lagarde ECON 14:30 GMT·ECB 12월 16–17일·HICP 12월 1일·NFP 12월 4일)",
}
ref_lis = ""
for _id, _t, u, _s in NEW_REFS:
    ref_lis += f"<li><a href='{u}' target='_blank' rel='noopener'>{short[_id]}</a></li>"
h = h[:rj] + ref_lis + h[rj:]
hp.write_text(h, encoding="utf-8")
print("HTML report done")

# ---------------- feed.xml ----------------
fp = REPO / "feed.xml"
f = fp.read_text(encoding="utf-8")
f = rep_once(f, "<lastBuildDate>Mon, 30 Nov 2026 02:49:00 GMT</lastBuildDate>",
             "<lastBuildDate>Mon, 30 Nov 2026 03:49:00 GMT</lastBuildDate>", "feed lastBuildDate")
# snapshot pubDate: the only remaining 02:49 occurrence is the snapshot item's pubDate
assert f.count("Mon, 30 Nov 2026 02:49:00 GMT") == 1, "snapshot pubDate not unique"
f = f.replace("Mon, 30 Nov 2026 02:49:00 GMT", "Mon, 30 Nov 2026 03:49:00 GMT")
f = rep_once(f,
    "18:49 PST 갱신 — 트리거 없음 (스페인 와이어 재보도·월요일 유가 개장 소폭 하락; 금요일 종가·정산가 변경 없음)",
    "19:49 PST 갱신 — 트리거 없음 (Sodrak 새 리비전·월요일 아시아 EUR/USD 1.0911–1.0930, 박스권 유지; 금요일 종가·정산가 변경 없음)",
    "feed snapshot header")
FEED_DELTA = (
    "월요일 아시아 개장: EUR/USD 1.0911–1.0930 (marketpandai 1.0911, 01:50 UTC, -0.26%; FXStreet ~1.0930, 아시아 초반 — 정산가 아님; Finnhub OANDA 11월 29일 일봉 1.09161, -0.17%) — 주간 박스권 1.088–1.100 유지, 이탈 없음; DXY 104.08–104.11 (20개월 고점권). "
    "유가 Brent 1월물 $94.94 (-0.52%)·WTI $82.96 (-0.14%) — 2% 기준 미달; 11월 약 20% 하락으로 5개월 만 첫 월간 하락 전망 [394]. "
    "독일 11월 CPI 오늘 13:00 GMT 발표 예정 (예상 2.8%) [396]; 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%). "
    "프랑스 새 결정 없음 — EC 2027년 적자 5.4% 전망 (정부 목표 5.0%), 이미 참조 [53]. "
    "호르무즈 신규 독립 확인 사건 없음 — discoveryalert [395]의 IRGC 3번째 유조선 주장 분석 (CENTCOM·UKMTO·오만 확인/부인 없음, 미확인 유지). "
    "스페인 새 진전 없음. Sodrak 새 리비전 확인 (19:51 PT, 크롤 03:51 UTC) — 평균 4.0·중앙값 4.5·30개, 분포 정합 확인, 최종 통합 점수 3.6으로 변경 (이전 4.0은 Sodrak 4.8 반영 시 마지막 확인값). "
)
f = rep_once(f, "<strong>스페인 개표 100% 완료", FEED_DELTA + "<strong>스페인 개표 100% 완료", "feed delta")
f = rep_once(f, "Sodrak 동일 리비전 재확인 (18:51 PT, 크롤 2026-11-30 02:51 UTC)",
             "Sodrak 새 리비전 확인 (19:51 PT, 크롤 2026-11-30 03:51 UTC)", "feed sodrak time")
fp.write_text(f, encoding="utf-8")
ET.fromstring(f.encode("utf-8"))
print("feed.xml done + XML valid, items:", f.count("<item>"))

# ---------------- index.html ----------------
ip = REPO / "index.html"
ix = ip.read_text(encoding="utf-8")
ix = rep_once(ix, "🕒 최종 갱신: " + OLD_T, "🕒 최종 갱신: " + NEW_T, "index ts")
ix = rep_once(ix, "18:49 PST 확인", "19:49 PST 확인", "index snapshot heading")
ip.write_text(ix, encoding="utf-8")
print("index.html done")

# ---------------- compare.html ----------------
cp = REPO / "eurusd-compare.html"
lines = cp.read_text(encoding="utf-8").split("\n")

def line_idx(marker, label):
    hits = [i for i, ln in enumerate(lines) if marker in ln]
    assert len(hits) == 1, f"{label}: expected 1 line, got {len(hits)}: {marker[:70]}"
    return hits[0]

def rep_in_line(marker, old, new, label):
    i = line_idx(marker, label)
    assert lines[i].count(old) == 1, f"{label}: expected 1 match in line, got {lines[i].count(old)}: {old[:80]}"
    lines[i] = lines[i].replace(old, new)

def regex_in_line(marker, pattern, new, label):
    i = line_idx(marker, label)
    ms = list(re.finditer(pattern, lines[i]))
    assert len(ms) == 1, f"{label}: expected 1 regex match in line, got {len(ms)}: {pattern[:80]}"
    m = ms[0]
    lines[i] = lines[i][:m.start()] + new + lines[i][m.end():]

c = "\n".join(lines)
c = rep_once(c, "🕒 최종 갱신: " + OLD_T, "🕒 최종 갱신: " + NEW_T, "compare ts")
lines = c.split("\n")

# hero line (concise: date + latest recheck only)
rep_in_line("최근 재확인:</strong> 2026-11-29 18:49",
    "최근 재확인:</strong> 2026-11-29 18:49–18:51 PT — Sodrak 동일 리비전, 변경 없음 (평균 4.8·중앙값 5.0·28개·범위 0.0–10.0, 분포 미표시) · 트리거 없음: 스페인 와이어 재보도·월요일 유가 개장 소폭 하락, 실질 움직임 없음 (자세한 기록은 맨 아래 변경 로그)",
    "최근 재확인:</strong> 2026-11-29 19:49–19:51 PT — Sodrak 새 리비전, 변경 있음 (평균 4.0·중앙값 4.5·30개·범위 1–7, 분포 표시로 정합 확인) · 트리거 없음: 월요일 아시아 EUR/USD 1.0911–1.0930·유가 소폭 하락, 실질 움직임 없음 (자세한 기록은 맨 아래 변경 로그)",
    "compare hero")
# header sub-line (report date note)
rep_in_line("보고서 날짜 2026-11-29 본문 표시 — 2026-11-29 21:51 UTC",
    "(보고서 날짜 2026-11-29 본문 표시 — 2026-11-29 21:51 UTC 크롤 기준 새 리비전 확인; 갱신 시각·리비전 수는 이번 가져오기 화면에 표시되지 않음)",
    "(보고서 날짜 표기는 가져오기 화면에 미표시 — 내용 기준 2026-11-30 (주간 전망 11월 30일–12월 4일), 2026-11-30 03:51 UTC 크롤 기준 새 리비전 확인; 갱신 시각·리비전 수는 이번 가져오기 화면에 표시되지 않음)",
    "compare header note")
# date row
rep_in_line("<td>보고서 날짜</td>",
    "2026-11-29 (본문 표시, 2026-11-30 02:51 UTC 크롤 재확인)",
    "2026-11-30 (내용 기준 — 11월 30일~12월 4일 주간 전망·스페인 결과·OPEC+ 실패 반영, 2026-11-30 03:51 UTC 크롤 재확인; 본문 날짜 표기는 가져오기 화면에 미표시)",
    "compare date row B")
rep_in_line("<td>보고서 날짜</td>",
    "B는 새 리비전(13:49 확인), A는 금요일 거래일 기준 유지",
    "B는 새 리비전(19:49 확인), A는 금요일 거래일 기준 유지",
    "compare date row verdict")
# sentiment row (line also holds consistency row; scope by splitting)
si = line_idx("<td>심리 점수</td>", "sentiment row")
sent_seg, cons_seg = lines[si].split("<tr><td>내부 정합성</td>", 1)
cons_seg = "<tr><td>내부 정합성</td>" + cons_seg
assert sent_seg.count("기사 377개 (") == 1
sent_seg = re.sub(r"기사 377개 \(.*?평균·중앙값에는 영향 없음\)",
    "기사 383개 (19:49 갱신: FXStreet 프랑스 침체·Vantage DXY 20개월 고점·indianwitness 유가 월간 하락·discoveryalert IRGC 3번째 주장 분석·1trader 독일 CPI 프리뷰·Edge 주간 전망 6개 추가; "
    "talayinsight EC 프랑스 예산·financefeeds Brent $95.44는 이미 참조 [53]·[322]라 신규 참조 제외하고 해당 번호로 인용; "
    "predictionmarketspicks·DeFi Rate·predictsites·cryptoslate는 이미 참조 수치와 동일해 제외; "
    "metapress·straits.live·tokenpost·thechronicle은 동일 IRGC 3번째 주장 재보도라 제외; "
    "주: 분포 합계 384개는 참조 383개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)",
    sent_seg, count=1)
assert sent_seg.count("평균 <strong>4.8</strong>") == 1
sent_seg = re.sub(r"평균 <strong>4\.8</strong>.*?정합 확인\)",
    "평균 <strong>4.0</strong> · 중앙값 <strong>4.5</strong> · 범위 1–7 · 분석 기사 30개 · 점수 분포 표시 — 1점 3·2점 4·3점 3·4점 5·5점 10·6점 4·7점 1 = 30개, 합계 121/30 = 4.03 → 평균 4.0 정합; 중앙값 (4+5)/2 = 4.5 정합 (19:49 새 리비전 확인; 13:49 버전의 분포 미표시 검증 불가는 해소됨)",
    sent_seg, count=1)
assert sent_seg.count("(3.2+4.8)/2 = <strong>4.0</strong>") == 1
sent_seg = sent_seg.replace("(3.2+4.8)/2 = <strong>4.0</strong> (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값)",
                            "(3.2+4.0)/2 = <strong>3.6</strong> (이전 4.0은 Sodrak 4.8 반영 시 마지막 확인값)")
# consistency row
assert cons_seg.count("분포 합계 378개") == 1
cons_seg = re.sub(r"분포 합계 378개.*?3\.2\)",
    "분포 합계 384개 vs 표기 기사 수 383개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1217/384 = 3.17 → 3.2)",
    cons_seg, count=1)
assert cons_seg.count("점수 분포 미표시 — 합계 검증 불가") == 1
cons_seg = re.sub(r"점수 분포 미표시 — 합계 검증 불가.*?이번에는 검증 보류\.",
    "점수 분포 표시 — 1점 3·2점 4·3점 3·4점 5·5점 10·6점 4·7점 1 = 30개, 합계 121/30 = 4.03 → 평균 4.0 정합; 중앙값 (4+5)/2 = 4.5 정합. "
    "참조 목록 화면 표시 8개 + '...remaining entries mapped...' 안내 — 목록 잘림으로 부분 확인. 범위 표기 1–7로 변경 (이전 0.0–10.0). "
    "13:49 버전의 분포 미표시 검증 불가는 해소됨; 헤더 “최고: 10” 모순 지적(12:49)은 해당 버전 기준 유지.",
    cons_seg, count=1)
assert cons_seg.count("A 정합 · B 부분 검증") == 1
cons_seg = re.sub(r"A 정합 · B 부분 검증.*?확인 불가로 기록",
    "A 정합 · B 정합</span> — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 분포 표시로 평균·중앙값 정합 확인. B의 범위·기사 수 변경은 새 리비전으로 기록, 참조 목록 잘림은 확인 불가로 기록",
    cons_seg, count=1)
lines[si] = sent_seg + cons_seg
# methodology memo row
regex_in_line("<td>방법론 메모</td>", r"08:49→13:49 PT 사이.*?검증 불가",
    "13:49→19:49 PT 사이 28개→30개로 교체, 평균 4.8→4.0·중앙값 5.0→4.5·범위 0.0–10.0→1–7 — 분포 표시로 정합 확인 (121/30 = 4.03 → 4.0)",
    "compare methodology B")
regex_in_line("<td>방법론 메모</td>", r"교체 확인</span> — 30개→28개.*?기준 유지\)",
    "교체 확인</span> — 28개→30개로 교체, 평균 4.8→4.0·중앙값 5.0→4.5 하락; 분포 표시로 정합 확인 가능 (13:49 버전의 분포 미표시 검증 불가는 해소됨)",
    "compare methodology verdict")
# core macro row
mi = line_idx("<td>핵심 거시 (PCE·Fed)</td>", "macro row")
b0 = lines[mi].find("<td>코어 PCE 3.3% (예상 상회)")
assert b0 != -1
b1 = lines[mi].find("</td>", b0)
lines[mi] = lines[mi][:b0] + ("<td>코어 PCE 3.3% (예상 상회), Q3 GDP 4.3%, Shinyoung Fed 12월 +25bp·1분기 추가 1회 → 4.25–4.50% 전망 (단일 기관 전망의 단정적 서술), "
    "United Fidelity Bank 파산(2024년 이후 최대, AP·CNN·FDIC 확인 — 사건 자체 확인됨), 이란 리알 급락 (Investing.com 인용), "
    "프랑스 Q3 -0.2% 기술적 침체, 스페인 총선 PP+Vox 과반 (정치 불확실성), OPEC+ 2027년 합의 실패, S&P 500 조정 국면이나 '일시적 조정' 평가") + lines[mi][b1:]
regex_in_line("<td>핵심 거시 (PCE·Fed)</td>", r"Q3 GDP 4\.3%는 BEA 2차 추정치와 일치.*?새 리비전에서 소멸",
    "Q3 GDP 4.3%는 BEA 2차 추정치와 일치; 프랑스 침체·스페인 결과·OPEC+ 실패는 양쪽 모두 반영. United Fidelity 파산은 우리 보고서가 AP·CNN·FDIC로 독립 확인해 참조 [333]. "
    "이란 리알 주장은 Sodrak 인용 수준으로만 기록; DXY '10년 만의 최강 월간 상승률'·S&P 500 11.6% 하락 수치는 새 리비전에서 미등장 (구 버전 지적은 해당 버전 기준 유지); "
    "Morgan Stanley 1.08·$332bn은 새 리비전에서도 소멸",
    "compare macro verdict")
# sources row
rep_in_line("<td>출처 품질</td>",
    "<td>377개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>",
    "<td>383개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>",
    "compare sources A")
regex_in_line("<td>출처 품질</td>", r"참조 목록 화면 표시 6개 \+ 추가 참조 메타데이터 안내.*?구 버전 지적",
    "참조 목록 화면 표시 8개 + '...remaining entries mapped...' 안내 (분포 표기 30개 — 목록 잘림으로 부분 확인). 본문 인용에 YouTube Shorts 2건·news.google.com·인도네시아 지역 매체(suaragarut·demokratis·limapagi) 포함 — 약한 출처 비판 유지. "
    "구 버전(v2 기준) 각주 38개 중 [1] X 게시물·[15] BigGo 쇼핑 페이지 혼입·[13] “ECB 금리 인하” 충돌은 구 버전 지적",
    "compare sources B")
regex_in_line("<td>출처 품질</td>", r"목록 표시 6개 vs 분포 28개.*?기준 유지",
    "목록 표시 8개 vs 분포 30개, 목록 잘림으로 부분 확인. 본문 인용에 약한 출처 포함. 구 버전 오염 지적은 해당 버전 기준 유지",
    "compare sources verdict")
# revision history row
regex_in_line("<td>수정 이력</td>", r"보고서 날짜 2026-11-29 본문 표시.*?범위 2–10→0\.0–10\.0\)",
    "보고서 날짜 표기는 가져오기 화면에 미표시, 내용 기준 2026-11-30 (주간 전망 11월 30일–12월 4일), 리비전 수·갱신 시각 미표시 (2026-11-30 03:51 UTC 크롤 기준 새 리비전 확인 — 기사 28개→30개, 범위 0.0–10.0→1–7, 분포 표시로 정합 확인)",
    "compare revhist B")

c = "\n".join(lines)
# criticism: append 4 new items after the 13:49 revision item
NEW_CRIT = (
    "<li><strong>Sodrak 새 리비전 — 평균 4.8→4.0·중앙값 5.0→4.5·28개→30개, 분포 표시로 정합 확인 (신규, 19:49):</strong> "
    "분포 1점 3·2점 4·3점 3·4점 5·5점 10·6점 4·7점 1 = 30개, 합계 121/30 = 4.03 → 평균 4.0 정합; 중앙값 (4+5)/2 = 4.5 정합. "
    "13:49 버전의 분포 미표시 검증 불가는 해소됨. 참조 목록은 화면 표시 8개 + '...remaining entries mapped...'로 잘려 부분 확인만 가능. "
    "새 리비전은 스페인 총선 결과(PP+Vox 과반)·OPEC+ 2027년 합의 실패·프랑스 기술적 침체를 모두 반영 — 우리 보고서와 방향 일치.</li>"
    "<li><strong>12월 4일 이벤트에 미국 CPI 병기 (신규, 19:49 — 확인 필요):</strong> "
    "새 리비전의 12월 4일 이벤트 카드에 '미국 11월 고용보고서 (NFP), 영국 건설업 PMI, 미국 소비자물가지수(CPI) 발표'로 병기했으나, 미국 11월 CPI 발표일이 12월 4일인지는 이번 실행에서 독립 확인하지 못했습니다 — "
    "NFP 12월 4일은 확정, CPI 날짜는 확인 필요로 기록합니다 (오류로 단정하지 않음).</li>"
    "<li><strong>YouTube Shorts·약한 출처 인용 지속 (신규, 19:49):</strong> "
    "새 리비전도 YouTube Shorts 2건([23][24])과 인도네시아 지역 매체(limapagi·suara garut·demokratis)를 본문 인용에 포함 — 출처 품질 비판 유지. "
    "'2024년 이후 최대 규모의 미국 은행 파산'이라는 서술도 모호합니다 (United Fidelity 파산은 2024년 4월 이후 최대 — 우리 보고서 참조 [333]으로 AP·CNN·FDIC 확인).</li>"
    "<li><strong>Fed 경로 전망 단정적 서술 (신규, 19:49):</strong> "
    "'연준은 다음 달 25bp 인상과 내년 1분기 추가 인상을 통해 기준금리를 4.25%에서 4.50%까지 인상할 것으로 예상' — Shinyoung 단일 기관 전망을 사실처럼 서술합니다. "
    "우리 보고서는 출처별 확률 범위(94–99%)로 표기합니다.</li>"
)
c = rep_once(c,
    "새 리비전의 주간 마감 표기 1.0932는 Capital Street FX 계열 프린트로, 우리 기준 종가 1.0935와 제공자 차이입니다.</li>",
    "새 리비전의 주간 마감 표기 1.0932는 Capital Street FX 계열 프린트로, 우리 기준 종가 1.0935와 제공자 차이입니다.</li>" + NEW_CRIT,
    "compare criticism")
# final analysis conclusion
c = regex_once(c,
    r"Sodrak은 13:49에 새 리비전으로 변경됐습니다.*?372개\)\.</p>",
    "Sodrak은 19:49에 새 리비전으로 변경됐습니다 — 평균 4.8→<strong>4.0</strong>·중앙값 5.0→<strong>4.5</strong>, 분석 기사 28개 → <strong>30개</strong>, 범위 0.0–10.0 → <strong>1–7</strong>, "
    "점수 분포 표시로 평균·중앙값 정합 확인 (1점 3·2점 4·3점 3·4점 5·5점 10·6점 4·7점 1 = 30개, 합계 121/30 = 4.03 → 4.0; 중앙값 (4+5)/2 = 4.5). "
    "참조 목록은 화면 잘림으로 부분 확인 (표시 8개 + '...remaining entries mapped...' 안내). 헤더 “최고: 10” 모순 지적(12:49)은 해당 버전 기준 유지. "
    "새 리비전은 스페인 결과·OPEC+ 실패·프랑스 침체를 반영해 우리 보고서와 방향이 일치합니다. "
    "차이는 가격 시점(1.0950 매도 목표는 금요일 종가 1.0935에 이미 하회됨)에서 났고, 22:49 리비전의 물가 둔화 상승 요인 분류 오류는 02:49 리비전에서 하락 요인으로 수정됐고 새 리비전에서는 냉각 시 ECB 인상 종료→하방 압력으로 올바르게 서술됐습니다. "
    "최종 점수는 (3.2+4.0)/2 = <strong>3.6</strong>으로 확정합니다 (이전 4.0은 Sodrak 4.8 반영 시 마지막 확인값으로, 현재 검증된 값이 아닙니다. 19:49 갱신에서 A 평균 3.2 유지, 참조 377개 → 383개).</p>",
    "compare conclusion", flags=re.S)
# trading view: new B levels + Monday Asia open outcome
c = rep_once(c,
    "1.0864(B 추가 하락 목표)와 1.0875–1.0900(B 지지선)이 다음 확인선입니다. 반등은 1.0986(B 저항선) → 1.1000–1.1010·1.1113(B 저항대) 순으로 저항을 확인해야 합니다.",
    "1.0835(B 지지선)가 다음 확인선이고, 이탈 시 1.0645 → 1.0235(B 추가 하락 목표)로 열립니다. 반등은 1.1000(B 주요 저항선) → 일일 종가 1.1050 상회 시 매수 유지 → 1.106(CPI 상회 시 B 상승 목표)·1.1275(1.0835 지지 성공 시 B 반등 목표) 순으로 저항을 확인해야 합니다.",
    "compare trading levels")
c = rep_once(c,
    "주말 테헤란 보복 여부가 월요일 유가 갭 리스크로 남아 있습니다.",
    "월요일 아시아 개장은 Brent -0.52%·WTI -0.14%로 조용해 유가 갭 리스크는 일단 소멸했습니다.",
    "compare trading oil")
# events calendar: append 19:49 addition to the OPEC+ item
c = rep_once(c,
    "2027년 전체 쿼터는 6월까지 미정. 신규 결정 없음 — 트리거 없음.</strong></li>",
    "2027년 전체 쿼터는 6월까지 미정. <strong>19:49 PT 후속 — Sodrak 새 리비전도 OPEC+ 2027년 합의 실패를 하락 요인으로 반영 (우리 보고서 [336]·Sodrak 참조 [1] 동일 Reuters 기사). 독일 11월 CPI 오늘 13:00 GMT 발표 예정 (예상 2.8%·10월 2.8%) [396], 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%). 신규 결정 없음 — 트리거 없음.</strong></li>",
    "compare events OPEC")
# Hormuz down-factor: append 19:49 addition
c = rep_once(c,
    "IRGC 3번째 유조선 주장 (PresTV [371])도 미확인 유지.",
    "IRGC 3번째 유조선 주장 (PresTV [371])도 미확인 유지. 19:49 추가: 신규 독립 확인 사건 없음 — discoveryalert [395] 분석: IRGC 3번째 유조선 주장(Tasnim 경유, PresTV [371]과 동일 사건)은 CENTCOM·UKMTO·오만·선주·보험사 모두 확인/부인 없음, 선박명·국적·선원 상태 미공개 — 미확인 유지; pan.parallax.kr의 '유조선 6척 침몰' 주장은 Mehr 경유 단독 출처·미확인 (참조 미추가).",
    "compare Hormuz factor")
# change log: insert new alert before the correction-table h3 (log section only)
NEW_ALERT = (
    "<div class=\"alert\"><strong>19:49 PST 갱신 — 트리거 없음 (2026-11-29, 크롤 03:51 UTC):</strong> Sodrak browser.open 첫 시도 성공, "
    "<strong>새 리비전 확인 — 평균 4.8→4.0·중앙값 5.0→4.5·28개→30개·범위 0.0–10.0→1–7</strong>, 점수 분포 표시로 정합 확인 "
    "(1점 3·2점 4·3점 3·4점 5·5점 10·6점 4·7점 1 = 30개, 합계 121/30 = 4.03 → 4.0; 중앙값 (4+5)/2 = 4.5); "
    "참조 목록 화면 표시 8개 + '...remaining entries mapped...' 안내로 부분 확인. 재시도 불필요 (첫 시도 성공, denied 없음). "
    "우리 보고서 변경 사항: 참조 377개 → <strong>383개</strong> (FXStreet 프랑스 침체·Vantage DXY 20개월 고점·indianwitness 유가 월간 하락·discoveryalert IRGC 3번째 주장 분석·1trader 독일 CPI 프리뷰·Edge 주간 전망 6개 추가; "
    "talayinsight EC 프랑스 예산·financefeeds Brent $95.44는 이미 참조 [53]·[322]라 신규 참조 제외하고 해당 번호로 인용; predictionmarketspicks·DeFi Rate·predictsites·cryptoslate는 이미 참조 수치와 동일해 제외; "
    "metapress·straits.live·tokenpost·thechronicle은 동일 IRGC 3번째 주장 재보도라 제외), 평균 3.2·중앙값 3.0 유지. "
    "<strong>최종 통합 점수 (3.2+4.0)/2 = 3.6으로 변경</strong> (이전 4.0은 Sodrak 4.8 반영 시 마지막 확인값). "
    "새 리비전 비판 추가: 12월 4일 이벤트에 미국 CPI 병기는 확인 필요 (NFP 12월 4일은 확정, CPI 날짜는 미확인), YouTube Shorts·인도네시아 지역 매체 인용 지속, Fed 경로(4.25–4.50%) 단정적 서술. "
    "<strong>트리거 없음:</strong> 월요일 아시아 EUR/USD 1.0911–1.0930·유가 Brent -0.52%·WTI -0.14%로 2% 기준 미달; Fed·ECB·프랑스 새 결정 없음; 스페인 새 진전 없음; 호르무즈 독립 확인 없음.</div> "
)
c = rep_once(c, "<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>", NEW_ALERT + "<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>", "compare log alert")
cp.write_text(c, encoding="utf-8")
print("compare.html done")

# ---------------- validation ----------------
d2 = json.loads((REPO / "eurusd-report.json").read_text(encoding="utf-8"))
cc = d2[0]["report_content"]
assert len(cc["reference_articles"]) == 383
assert cc["market_sentiment_analysis"]["average_score"] == 3.2
assert cc["market_sentiment_analysis"]["median_score"] == 3.0
for fn in ["eurusd-report.html", "eurusd-compare.html", "index.html"]:
    t = (REPO / fn).read_text(encoding="utf-8")
    assert "🕒 최종 갱신: 2026-11-29 19:49 PST" in t, fn
    assert "2026-11-29 18:49 PST" not in t.split("🕒 최종 갱신:")[1][:60], fn
h2 = (REPO / "eurusd-report.html").read_text(encoding="utf-8")
assert h2.find("eurusd-compare.html") < h2.find("<header"), "report compare-link banner"
c2 = (REPO / "eurusd-compare.html").read_text(encoding="utf-8")
hero_end = c2.find("📋 항목별 대조표")
body_after_hero = c2[c2.find("</header>"):hero_end]
assert '<div class="alert"' not in body_after_hero and '<div class="okbox"' not in body_after_hero, "no log box between hero and table"
assert "최종 점수는 (3.2+4.0)/2 = <strong>3.6</strong>" in c2, "integrated score 3.6"
assert "평균 <strong>4.0</strong> · 중앙값 <strong>4.5</strong>" in c2, "sodrak new values"
f2 = (REPO / "feed.xml").read_text(encoding="utf-8")
assert "<lastBuildDate>Mon, 30 Nov 2026 03:49:00 GMT</lastBuildDate>" in f2
assert f2.count("<item>") == 16
assert "currency-updates-2026-11-29-spain-100pct" in f2
print("ALL VALIDATIONS PASSED")
