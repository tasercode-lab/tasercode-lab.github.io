# -*- coding: utf-8 -*-
"""12:49 PT 2026-11-30 hourly update.
KEY ITEMS:
 (1) BACKFILL (sync gap found this run): the 11:49 manual repair left the HTML
     report missing the 11:49 appends (summary para, RMS <p>, RMS <li>, refs
     483-486, dist 468->472) while JSON/compare/feed/index got them. This script
     first backfills those 11:49 pieces into eurusd-report.html (content taken
     from JSON / update_1149_repair.py verbatim -- no value changes), then applies
     the 12:49 update to JSON + HTML + feed + index + compare.
 (2) Sodrak SAME revision rechecked (crawl 20:51 UTC, first attempt OK, no
     denied): stated avg 3.4/median 3.0/79/range 0-10; dist recalc 226/79=2.86
     (0.54 gap) and median recalc 2.0 vs stated 3.0 (both inconsistent, as at
     11:49); refs shown 5 vs 79 vs 'Full list 92'. Integrated score stays 3.0.
 (3) Compare table B-column fix: the score + internal-consistency rows still
     carried 07:49-revision numbers (249/3.65/integrated 3.4) contradicting the
     hero/KPI (3.0). Corrected to the current revision (79/2.86/3.0) + 12:49
     recheck notes; price row gets a 12:49 recheck parenthetical.
 (4) New ref [487] maritime-executive: CENTCOM Nov 29 strike on IRGC
     minelaying USV confirmed + Vanguard-confirmed strike on Saudi VLCC Dorra
     (317,458 dwt, Bahri). Rest of IRGC 3-tanker claim still unconfirmed.
 (5) No trigger: EUR/USD intraday low 1.0867 (2 pips below 11:49's 1.0869),
     no NY close yet; oil intraday +0.8% max, no Jan final settle yet; Fed Jan
     odds ~55% (prediction markets, DeFi Rate 15:15 ET) vs 53-57% at 11:49;
     HICP tomorrow; France no new decision (Mon close 131bp stands).
Refs 472->473, dist 473->474 (3pt 357->358), wsum 1481->1484, avg 3.13->3.1.
EXCLUDED: Morningstar France yields = [459] same values; financefeeds/
moneyweb/energynow/cruxinvestor oil = [458]/[486] same Reuters wire/Asian
prints; DeFi Rate = 2nd-party aggregator (numbers cited in text, no ref);
Threads/Facebook/Instagram = social posts; naif.ae/exchange-rates.me = live
quote pages; CTOL France 144bp = known methodology difference; activetraderdaily
S&P analysis = opinion/old context; htx/weex = same CryptoSlate original;
inshorts/stockbiz/accordmere/andmagazine Hormuz = [395]/[402]/[468] same
claims/events re-reported.
"""
import json, re

def rep_once(text, old, new, label):
    n = text.count(old)
    assert n == 1, f"{label}: expected 1 occurrence, found {n}: {old[:80]!r}"
    return text.replace(old, new)

def esc_json(s):
    out = s.replace("S&P", "S&amp;P")
    assert not re.findall(r"&(?!amp;|lt;|gt;|quot;|#)", out), f"bare & in JSON text: {out[:200]}"
    return out

# ---------- load ----------
d = json.loads(open("eurusd-report.json", encoding="utf-8").read())
cc = d[0]["report_content"]
ms = cc["market_sentiment_analysis"]
refs = cc["reference_articles"]
assert len(refs) == 472 and refs[-1]["reference_id"] == 486
assert ms["average_score"] == 3.1 and ms["median_score"] == 3.0

h = open("eurusd-report.html", encoding="utf-8").read()
c = open("eurusd-compare.html", encoding="utf-8").read()
f = open("feed.xml", encoding="utf-8").read()
ix = open("index.html", encoding="utf-8").read()

def para_from(text, marker):
    i = text.find(marker)
    assert i > 0, f"marker not found: {marker}"
    j = text.find("</p>", i)
    return text[i:j + 4]

def li_from(html, marker):
    i = html.find(marker)
    assert i > 0, f"li marker not found: {marker}"
    s = html.rfind("<li>", 0, i)
    j = html.find("</li>", i)
    return html[s:j + 5]

# ---------- Phase A: extract 11:49 content (backfill sources) ----------
S1149_MARK = "<p><strong>11:49 PST 갱신:</strong> 월요일 오후 소폭 변동 지속, Sodrak 새 리비전"
assert ms["summary"].count(S1149_MARK) == 1, "JSON 11:49 summary anchor"
s1149_json = para_from(ms["summary"], S1149_MARK)
# HTML version: JSON stores S&amp;P, HTML stores raw S&P
s1149_html = s1149_json.replace("S&amp;P", "S&P")
assert esc_json(s1149_html) == s1149_json, "S1149 JSON/HTML round-trip"
assert s1149_html.count("S&amp;P") == 0 and s1149_html.count("S&P") == 1
assert s1149_html not in h, "11:49 summary already in HTML (backfill not needed?)"
rms_paras = ms["recent_market_summary"].split("\n\n")
assert rms_paras[-1].startswith("<p><strong>11:49 PST 갱신 — 트리거 없음:</strong>"), "JSON RMS last para"
r1149 = rms_paras[-1]
assert r1149 not in h, "11:49 RMS p already in HTML"

LI1149 = ("<li><strong>11:49 PST 갱신 — 트리거 없음: Sodrak 새 리비전·시카고 PMI 정정·OAT-Bund 월요일 종가 131bp, 실질 움직임 없음:</strong> "
"금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. 월요일 장중 EUR/USD 저점 1.0869 (미국 세션, europesays [483] — 2025년 4월 이후 최저; 유럽 오후 저점 1.0877), ECB 기준율 1.0894 (금요일 1.0957 대비 -0.57%), 최근 ~1.08887 (Finnhub) — 박스권 하단 1.088 테스트 심화이나 뉴욕 종가 미확정으로 종가 기준 이탈 아님; DXY ~104.38 (20개월 고점 104.53 바로 아래). "
"<strong>정정 (당일 정정): 09:49·10:49 실행에서 기록한 시카고 PMI 60.9는 오류 — 실제 11월 시카고 PMI는 57.4 (MNI/ISM-Chicago, 11월 30일 09:45 ET 발표, 예상 55.0·전월 55.3; Seeking Alpha [484]·Sodrak 본문도 57.4로 일치).</strong> "
"Dallas Fed 제조업 지수 11월 6.8 (예상 10.2·전월 13.4, 생산 4.4·신규 주문 -1.0) — 지역 제조업 혼조 (시카고 강세 vs 텍사스 둔화). "
"Fed 1월 2차 인상 확률 예측시장 기준 ~53–57% (Polymarket 53.5%·Kalshi 54.5%·gov.house 54%·DeFi Rate 55–57%·volflash 67.3% [482] 단일 집계) — 10:49의 55–67% 범위와 실질 동일; 12월 인상 확률 출처별 약 94–99% 유지. "
"프랑스 월요일 OAT-Bund 종가 131bp (primederisque [485], TEC 10 4.651% − Bundesbank Bund 3.340%, 공식 출처 기준) — 금요일 종가 138bp (동일 기준) 대비 7bp 축소; 오전 Tradeweb 기준 약 139bp와 시점 차이; S&P 전망 하향 후에도 스프레드 확대 없음 (금요일 종가는 측정 기준별 차이 존재 — CTOL/CNBC 144bp vs 우리 기록 138bp, 기준은 BdF/Bundesbank로 유지). "
"유로존 11월 플래시 HICP 내일 12월 1일 10:00 UTC (Bloomberg 설문 중앙값 3.8% [481]·Reuters 컨센서스 3.9% — 출처별 3.8–3.9% 범위, 코어 ~2.6%); 12월 17일 ECB 인상 확률 ~91–93% 유지. "
"호르무즈: IRGC, 11월 30일 세 번째 유조선 기뢰 피격 주장 (Ghanam Island 인근 2km) — 선박명·선적·선주·화물·영상 없음, CENTCOM·UKMTO·오만·선주·보험사 확인 없음으로 미확인 주장 유지 [395]; CENTCOM은 11월 29일 기뢰 부설 시도 무인정 격침 확인; JMIC 72시간 109회 통항 (전전 평균 일 ~138회 대비 저조); OPEC+ 7개국, 운임+보험료가 화물 가치의 33% 초과 경고. "
"유가 장중 Brent $95.84 (+0.42%)·WTI $83.25 (+0.2%) (Reuters 오후 와이어 [486]) — 2% 기준 미달; 1월물 오늘 만기, 2월물 Brent $91.08; 11월 Brent 약 -18%·WTI 약 -19%로 6월 이후 첫 월간 하락 확정적; 이라크, OPEC 탈퇴 검토 보도 후 부인 [486]. "
"Sodrak 새 리비전 (평균 표기 3.4·중앙값 3.0·79개·범위 0–10, 크롤 19:52 UTC) — 분포 재계산 226/79 = 2.86으로 표기 평균과 0.54 불일치 (내부 정합 실패), 중앙값도 재계산 2.0으로 표기 3.0과 불일치; 참조 목록 화면 표시 5개 vs 분포 79개·'Full list 92' 표기와도 불일치 — 최종 통합 점수 3.4에서 3.0으로 변경 (분포 재계산값 기준, 표기 기준은 3.3). "
"주: 분포 합계 473개는 참조 472개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</li>")
assert LI1149 not in h, "11:49 RMS li already in HTML"

NEW_REFS_1149 = [
    (483, "EUR/USD Price Forecast — EURUSD (1.0869) 1.1000 Upside Target on Fed-ECB Policy Divergence",
     "https://www.europesays.com/europe/193849/"),
    (484, "Chicago PMI unexpectedly jumps in November, partly on strong order backlogs",
     "https://seekingalpha.com/news/4677346-chicago-pmi-unexpectedly-jumps-in-november"),
    (485, "Method and official publications",
     "https://www.primederisque.fr/en/methode"),
    (486, "Oil gains but heads for first monthly loss since June on Middle East exports",
     "https://www.lse.co.uk/news/oil-gains-but-heads-for-first-monthly-loss-since-june-on-middle-east-exports-vi5zaa4ci8ujfzm.html"),
]

# HTML 10:49 anchors (Nov 30, distinctive content)
S1049_MARK = "<p><strong>10:49 PST 갱신:</strong> 월요일 오후 소폭 변동 지속, Fed 1월 확률 범위 확대"
assert h.count(S1049_MARK) == 1, "HTML 10:49 summary anchor"
s1049_html = para_from(h, S1049_MARK)
r1049_p = para_from(h, "<strong>10:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 월요일 오후 EUR/USD 1.0870–1.0887")
l1049 = li_from(h, "<strong>10:49 PST 갱신 — 트리거 없음: Fed 1월 확률 범위 확대")
assert r1049_p.startswith("<strong>10:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가")
assert l1049.startswith("<li><strong>10:49 PST 갱신 — 트리거 없음: Fed 1월 확률 범위 확대")
i482 = h.rfind("[482] Markets Fully Price Dec Hike; Jan Hike Odds at 67.3%")
assert i482 > 0
s482 = h.rfind("<li>", 0, i482); j482 = h.find("</li>", i482)
ref482_li = h[s482:j482 + 5]
assert "volflash.com" in ref482_li and ref482_li.startswith("<li><a href=")

DIST_NOTE_1049 = "— 10:49 갱신에서 themortgagepoint BNP Paribas/CME 1월 59%·europeancapitalist Bloomberg HICP 3.8%·volflash 1월 67.3% (단일 출처 집계·신뢰도 낮음, 주의 표기) 3개 기사를 추가해 평균 3.1 유지, 중앙값 3.0 유지 (09:49 갱신에서 신규 참조 없음)"
DIST_NOTE_1149 = "— 11:49 갱신에서 europesays EUR/USD 저점 1.0869·Seeking Alpha 시카고 PMI 57.4·primederisque OAT-Bund 월요일 종가 131bp·LSE/Reuters 유가 오후 와이어 4개 기사를 추가해 평균 3.1 유지, 중앙값 3.0 유지 (10:49 갱신에서 themortgagepoint BNP Paribas/CME 1월 59%·europeancapitalist Bloomberg HICP 3.8%·volflash 1월 67.3% 3개 기사 추가; FXStreet 후보는 [465]와 동일 URL로 제외, discoveryalert 후보는 [395]와 동일 URL로 제외)"
assert DIST_NOTE_1149 in ms["score_distribution"], "JSON dist note 11:49"
assert DIST_NOTE_1049 in h, "HTML dist note 10:49"

# ---------- Phase A: backfill 11:49 into HTML report ----------
h = rep_once(h, s1049_html, s1049_html + "\n" + s1149_html, "backfill html summary")
h = rep_once(h, r1049_p, r1049_p + "  " + r1149, "backfill html RMS p")
h = rep_once(h, l1049, l1049 + "\n" + LI1149, "backfill html RMS li")
h = rep_once(h, "분석된 기사 수: 468개", "분석된 기사 수: 472개", "backfill html dist count")
h = rep_once(h, "3점: 353개", "3점: 357개", "backfill html dist 3pt")
h = rep_once(h, DIST_NOTE_1049, DIST_NOTE_1149, "backfill html dist note")
h = rep_once(h, "주: 분포 합계는 469개로 참조 468개보다 1개 많음", "주: 분포 합계는 473개로 참조 472개보다 1개 많음", "backfill html dist footnote")
h = rep_once(h, "참조 기사 468개", "참조 기사 472개", "backfill html ref header")
new_ref_lis_1149 = "".join(
    f"\n<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>"
    for rid, title, url in NEW_REFS_1149)
h = rep_once(h, ref482_li, ref482_li + new_ref_lis_1149, "backfill html ref list")
print("PHASE A (backfill 11:49 into HTML) DONE")

# ---------- Phase B: new 12:49 paragraphs ----------
S1249_HTML = ("<p><strong>12:49 PST 갱신:</strong> 월요일 오후 소폭 변동 지속, Sodrak 동일 리비전 재확인·호르무즈 Dorra 1척 피격 확인 — "
"금요일 종가·정산가 변경 없음: EUR/USD 1.0935 (뉴욕 오후 5시 기준; Finnhub 일봉도 1.0935로 일치, 고가 1.09866·저가 1.09312), Brent 1월물 $95.44 (금요일 정산), WTI $83.08 (금요일 정산), OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 기준). "
"월요일 장중 EUR/USD 저점 1.0867 (실시간 호가 페이지 기준 — 11:49의 1.0869 대비 2핍 낮아짐), 최근 ~1.0872–1.0876 (naif.ae·TipRanks, 장중) — 박스권 하단 1.088 테스트 지속이나 뉴욕 종가(17:00 ET) 아직 미확정으로 종가 기준 이탈 아님; DXY ~104.38–104.50 (20개월 고점 104.53 바로 아래). "
"Fed 1월 2차 인상 확률 예측시장 기준 ~55% (DeFi Rate 11월 30일 15:15 ET 갱신: 12월 95%·1월 55%·3월 55%; Kalshi 94.5¢·Polymarket 95.5¢) — 11:49의 53–57% 범위와 실질 동일; CME 기준 65.3%·volflash 67.3% [482] 단일 집계와는 집계 방식 차이; 12월 인상 확률 출처별 약 94–99% 유지. "
"프랑스 새 결정 없음 — 월요일 OAT-Bund 종가 131bp [485] 유지 (S&P A+ 유지·전망 negative); Morningstar/Dow Jones 월요일 채권 수치(OAT 4.665%·Bund 3.278%)는 [459]와 동일. "
"유로존 11월 플래시 HICP 내일 12월 1일 10:00 UTC (Bloomberg 설문 중앙값 3.8% [481]·Reuters 컨센서스 3.9% — 출처별 3.8–3.9% 범위; Pantheon 4.1% 전망도 존재); 12월 17일 ECB 인상 확률 ~91–93% 유지. "
"호르무즈: CENTCOM의 11월 29일 기뢰 부설 시도 IRGC 무인정 격침은 다수 보도로 확인됨 — IRGC의 3척 유조선 기뢰 피격 주장 자체는 여전히 미확인이나, maritime-executive [487] 경유 Vanguard 확인으로 사우디 국적 VLCC Dorra (317,458 dwt, Bahri 운항) 1척 피격이 확인됨 — 나머지 2척은 선박명·선적·선주 미공개로 미확인 유지; CENTCOM은 주요 항로는 기뢰가 없다고 밝힘. "
"유가 장중 Brent 1월물 $94.94–$96.25 (아시아 저점 $94.94·싱가포르 $96.25)·WTI $82.96–$84.07 — 2% 기준 미달; 1월물 최종 정산가 아직 미확인 (만기일), 2월물 Brent $90.46–$91.82; 11월 Brent 약 -18–20%·WTI 약 -19–20%로 6월 이후 첫 월간 하락 확정적. "
"Sodrak 동일 리비전 재확인 (평균 표기 3.4·중앙값 3.0·79개·범위 0–10, 크롤 20:51 UTC; 변경 없음) — 분포 재계산 226/79 = 2.86으로 표기 평균과 0.54 불일치 유지, 중앙값도 재계산 2.0으로 표기 3.0과 불일치 유지; 참조 목록 화면 표시 5개 vs 분포 79개·'Full list 92' 표기와도 불일치 유지 — 최종 통합 점수 3.0 유지. "
"주: 12:49 실행은 11:49 수동 복구 때 보고서 HTML에 누락됐던 11:49 갱신분(요약·RMS 문단·참조 483–486·분포)을 본 실행에서 백필해 JSON과 동기화 복원함 (수치 변경 없음, HTML 누락분 보완 — 정정 아님). "
"트리거 없음 — EUR/USD 박스권 하단 테스트 지속이나 뉴욕 종가 미확정·유가 장중 +0.8% 이하로 2% 기준 미달·Fed 1월 확률 범위 실질 동일·유로존 HICP 내일 발표·프랑스 새 결정 없음·호르무즈 Dorra 1척 확인은 기존 리스크 범위 내로 시장 트리거 기준 미달.</p>")
S1249_JSON = esc_json(S1249_HTML)

R1249 = ("<p><strong>12:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 월요일 오후 EUR/USD 장중 저점 1.0867 (실시간 호가 페이지 기준, 11:49의 1.0869 대비 2핍 낮아짐), 최근 ~1.0872–1.0876 — 박스권 하단 1.088 테스트 지속이나 뉴욕 종가 미확정으로 종가 기준 이탈 아님; DXY ~104.38–104.50. "
"Fed 1월 2차 인상 확률 예측시장 기준 ~55% (DeFi Rate 15:15 ET 갱신) — 11:49 범위와 실질 동일. 프랑스 월요일 OAT-Bund 종가 131bp [485] 유지, 새 결정 없음. "
"유가 장중 Brent $94.94–$96.25·WTI $82.96–$84.07로 2% 기준 미달; 1월물 최종 정산가 아직 미확인. 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (Bloomberg 3.8% [481]·Reuters 3.9%) — 발표가 다음 촉매. "
"호르무즈: VLCC Dorra 1척 피격 확인 [487] (Vanguard 경유) — 나머지 IRGC 2척 주장은 미확인 유지. "
"Sodrak 동일 리비전 재확인 (평균 표기 3.4·분포 재계산 2.86 불일치·중앙값 표기 3.0 vs 재계산 2.0 불일치·79개·범위 0–10, 크롤 20:51 UTC) — 최종 통합 점수 3.0 유지. 월요일 뉴욕 종가 (EUR/USD)·1월물 Brent 최종 정산가 확인 필요.</p>")

LI1249 = ("<li><strong>12:49 PST 갱신 — 트리거 없음: Sodrak 동일 리비전 재확인·호르무즈 Dorra 1척 피격 확인, 실질 움직임 없음:</strong> "
"금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. 월요일 장중 EUR/USD 저점 1.0867 (실시간 호가 페이지 기준 — 11:49의 1.0869 대비 2핍 낮아짐), 최근 ~1.0872–1.0876 (naif.ae·TipRanks, 장중) — 박스권 하단 1.088 테스트 지속이나 뉴욕 종가(17:00 ET) 아직 미확정으로 종가 기준 이탈 아님; DXY ~104.38–104.50 (20개월 고점 104.53 바로 아래). "
"Fed 1월 2차 인상 확률 예측시장 기준 ~55% (DeFi Rate 11월 30일 15:15 ET 갱신: 12월 95%·1월 55%·3월 55%; Kalshi 94.5¢·Polymarket 95.5¢) — 11:49의 53–57% 범위와 실질 동일; CME 기준 65.3%·volflash 67.3% [482] 단일 집계와는 집계 방식 차이; 12월 인상 확률 출처별 약 94–99% 유지. "
"프랑스 새 결정 없음 — 월요일 OAT-Bund 종가 131bp [485] 유지 (S&P A+ 유지·전망 negative); Morningstar/Dow Jones 월요일 채권 수치(OAT 4.665%·Bund 3.278%)는 [459]와 동일. "
"유로존 11월 플래시 HICP 내일 12월 1일 10:00 UTC (Bloomberg 설문 중앙값 3.8% [481]·Reuters 컨센서스 3.9% — 출처별 3.8–3.9% 범위; Pantheon 4.1% 전망도 존재); 12월 17일 ECB 인상 확률 ~91–93% 유지. "
"호르무즈: CENTCOM의 11월 29일 기뢰 부설 시도 IRGC 무인정 격침은 다수 보도로 확인됨 — IRGC의 3척 유조선 기뢰 피격 주장 자체는 여전히 미확인이나, maritime-executive [487] 경유 Vanguard 확인으로 사우디 국적 VLCC Dorra (317,458 dwt, Bahri 운항) 1척 피격이 확인됨 — 나머지 2척은 선박명·선적·선주 미공개로 미확인 유지; CENTCOM은 주요 항로는 기뢰가 없다고 밝힘. "
"유가 장중 Brent 1월물 $94.94–$96.25 (아시아 저점 $94.94·싱가포르 $96.25)·WTI $82.96–$84.07 — 2% 기준 미달; 1월물 최종 정산가 아직 미확인 (만기일), 2월물 Brent $90.46–$91.82; 11월 Brent 약 -18–20%·WTI 약 -19–20%로 6월 이후 첫 월간 하락 확정적. "
"Sodrak 동일 리비전 재확인 (평균 표기 3.4·중앙값 3.0·79개·범위 0–10, 크롤 20:51 UTC; 변경 없음) — 분포 재계산 226/79 = 2.86으로 표기 평균과 0.54 불일치 유지, 중앙값도 재계산 2.0으로 표기 3.0과 불일치 유지; 참조 목록 화면 표시 5개 vs 분포 79개·'Full list 92' 표기와도 불일치 유지 — 최종 통합 점수 3.0 유지. "
"주: 12:49 실행은 11:49 수동 복구 때 보고서 HTML에 누락됐던 11:49 갱신분을 백필해 JSON과 동기화 복원함 (수치 변경 없음). 트리거 없음.</li>")

NEW_REF_1249 = (487, "U.S. Strikes Unmanned Vessel Laying Mines in the Strait of Hormuz",
                 "https://maritime-executive.com/article/u-s-strikes-unmanned-vessel-laying-mines-in-the-strait-of-hormuz")
DIST_NOTE_1249 = ("— 12:49 갱신에서 maritime-executive CENTCOM 기뢰 부설 무인정 격침·VLCC Dorra 피격 확인 1개 기사를 추가해 평균 3.1 유지, 중앙값 3.0 유지 "
"(11:49 갱신에서 europesays EUR/USD 저점 1.0869·Seeking Alpha 시카고 PMI 57.4·primederisque OAT-Bund 월요일 종가 131bp·LSE/Reuters 유가 오후 와이어 4개 기사 추가; FXStreet 후보는 [465]와 동일 URL로 제외, discoveryalert 후보는 [395]와 동일 URL로 제외; "
"Morningstar 프랑스 채권 기사는 [459]와 동일 수치라 제외; financefeeds·moneyweb·energynow·cruxinvestor 유가 기사는 [458]/[486]과 동일 Reuters 와이어·아시아 프린트라 제외; DeFi Rate는 2차 집계라 참조 제외; Threads·Facebook·Instagram 게시물은 소셜 게시물이라 제외; naif.ae·exchange-rates.me는 실시간 호가 페이지라 제외; CTOL 프랑스 144bp는 측정 기준 차이로 이미 알려진 사안이라 제외; activetraderdaily S&P 분석은 의견성·구 맥락이라 제외; htx·weex는 동일 CryptoSlate 원문 재보도라 제외; inshorts·stockbiz·accordmere·andmagazine 호르무즈 기사는 [395]/[402]·[468]과 동일 주장·사건 재보도라 제외)")

# ---------- JSON update (12:49) ----------
ms["summary"] = rep_once(ms["summary"], s1149_json, s1149_json + "\n\n" + S1249_JSON, "JSON summary append 12:49")
ms["recent_market_summary"] = ms["recent_market_summary"] + "\n\n" + R1249
refs.append({"reference_id": NEW_REF_1249[0], "title": NEW_REF_1249[1], "url": NEW_REF_1249[2]})
ms["score_distribution"] = rep_once(ms["score_distribution"], "분석된 기사 수: 472개", "분석된 기사 수: 473개", "JSON dist count")
ms["score_distribution"] = rep_once(ms["score_distribution"], "3점: 357개", "3점: 358개", "JSON dist 3pt")
ms["score_distribution"] = rep_once(ms["score_distribution"], DIST_NOTE_1149, DIST_NOTE_1249, "JSON dist note")
ms["score_distribution"] = rep_once(ms["score_distribution"], "주: 분포 합계는 473개로 참조 472개보다 1개 많음", "주: 분포 합계는 474개로 참조 473개보다 1개 많음", "JSON dist footnote")
counts = dict((int(a), int(b)) for a, b in re.findall(r"(\d+)점: (\d+)개", ms["score_distribution"]))
total = sum(counts.values()); wsum = sum(k * v for k, v in counts.items())
print("dist counts:", counts, "total:", total, "wsum:", wsum, "avg:", round(wsum / total, 3))
assert total == 474 and wsum == 1484 and round(wsum / total, 1) == 3.1 and len(refs) == 473
assert not (set([NEW_REF_1249[2]]) & {r["url"] for r in refs[:-1]}), "dup new ref url"

# ---------- HTML report update (12:49) ----------
h = rep_once(h, "🕒 최종 갱신: 2026-11-30 12:15 PST (America/Los_Angeles)",
             "🕒 최종 갱신: 2026-11-30 12:49 PST (America/Los_Angeles)", "report ts")
h = rep_once(h, s1149_html, s1149_html + "\n" + S1249_HTML, "html summary append")
h = rep_once(h, r1149, r1149 + "  " + R1249, "html RMS p append")
h = rep_once(h, LI1149, LI1149 + "\n" + LI1249, "html RMS li append")
h = rep_once(h, "분석된 기사 수: 472개", "분석된 기사 수: 473개", "html dist count")
h = rep_once(h, "3점: 357개", "3점: 358개", "html dist 3pt")
h = rep_once(h, DIST_NOTE_1149, DIST_NOTE_1249, "html dist note")
h = rep_once(h, "주: 분포 합계는 473개로 참조 472개보다 1개 많음", "주: 분포 합계는 474개로 참조 473개보다 1개 많음", "html dist footnote")
h = rep_once(h, "참조 기사 472개", "참조 기사 473개", "html ref header")
i486 = h.rfind("[486] Oil gains but heads for first monthly loss since June on Middle East exports")
assert i486 > 0
s486 = h.rfind("<li>", 0, i486); j486 = h.find("</li>", i486)
ref486_li = h[s486:j486 + 5]
assert "lse.co.uk" in ref486_li
ref487_li = (f"\n<li><a href='{NEW_REF_1249[2]}' target='_blank' rel='noopener'>[{NEW_REF_1249[0]}] {NEW_REF_1249[1]}</a></li>")
h = rep_once(h, ref486_li, ref486_li + ref487_li, "html ref list append")
assert h.count("12:49 PST 갱신") >= 3, "12:49 paras in HTML"
assert h.count("[487]") >= 3, "ref 487 in HTML (summary+RMS+list)"
print("PHASE B (12:49 JSON+HTML report) DONE")

# ---------- feed.xml ----------
assert f.count("Mon, 30 Nov 2026 20:15:00 GMT") == 1, "lastBuildDate count"
f = f.replace("Mon, 30 Nov 2026 20:15:00 GMT", "Mon, 30 Nov 2026 20:49:00 GMT")
assert f.count("Mon, 30 Nov 2026 19:49:00 GMT") == 1, "snapshot pubDate count"
f = f.replace("Mon, 30 Nov 2026 19:49:00 GMT", "Mon, 30 Nov 2026 20:49:00 GMT")
old_snap = ("11:49 PST 재확인 — Sodrak 새 리비전·시카고 PMI 정정·OAT-Bund 월요일 종가 131bp, 트리거 없음: 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음. "
"EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 월요일 장중 저점 1.0869 (미국 세션, europesays [483] — 2025년 4월 이후 최저; 유럽 오후 저점 1.0877), ECB 기준율 1.0894 (금요일 1.0957 대비 -0.57%), 최근 ~1.08887 (Finnhub) — 박스권 하단 1.088 테스트 심화이나 뉴욕 종가 미확정으로 종가 기준 이탈 아님 — 정산가 아님; "
"Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님). DXY ~104.38 (20개월 고점 104.53 바로 아래, 월간 +2.2% 전망).")
new_snap = ("12:49 PST 재확인 — Sodrak 동일 리비전 재확인·호르무즈 Dorra 1척 피격 확인, 트리거 없음: 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음. "
"EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 월요일 장중 저점 1.0867 (실시간 호가 페이지 기준 — 11:49의 1.0869 대비 2핍 낮아짐; 유럽 오후 저점 1.0877), ECB 기준율 1.0894 (금요일 1.0957 대비 -0.57%), 최근 ~1.0872–1.0876 (naif.ae·TipRanks, 장중) — 박스권 하단 1.088 테스트 지속이나 뉴욕 종가 미확정으로 종가 기준 이탈 아님 — 정산가 아님; "
"Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님). DXY ~104.38–104.50 (20개월 고점 104.53 바로 아래, 월간 +2.2% 전망).")
f = rep_once(f, old_snap, new_snap, "feed snapshot recheck")
old_fed = ("Fed 1월 2차 인상 확률 예측시장 기준 ~53–57% (Polymarket 53.5%·Kalshi 54.5%·gov.house 54%·DeFi Rate 55–57%·volflash 67.3% [482] 단일 집계) — 10:49의 55–67% 범위와 실질 동일; 12월 인상 확률 출처별 약 94–99% 유지 (CME 99.6%·예측시장 95–96%·OIS 97% — 출처·시점별 차이로 범위 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 90–92K·실업률 4.1%)가 결정 전 마지막 주요 데이터.")
new_fed = ("Fed 1월 2차 인상 확률 예측시장 기준 ~55% (DeFi Rate 11월 30일 15:15 ET 갱신: 12월 95%·1월 55%·3월 55%; Kalshi 94.5¢·Polymarket 95.5¢) — 11:49의 53–57% 범위와 실질 동일; CME 기준 65.3%·volflash 67.3% [482] 단일 집계와는 집계 방식 차이; 12월 인상 확률 출처별 약 94–99% 유지 (CME 99.6%·예측시장 95–96%·OIS 97% — 출처·시점별 차이로 범위 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 90–92K·실업률 4.1%)가 결정 전 마지막 주요 데이터.")
f = rep_once(f, old_fed, new_fed, "feed Fed")
f = rep_once(f, "<strong>Sodrak 새 리비전 확인 (11:52 PT, 크롤 19:52 UTC) — 평균 표기 3.4·중앙값 3.0·79개·범위 0–10, 분포 표시로 재계산 226/79 = 2.86 → 표기 평균과 0.54 불일치 (내부 정합 실패), 중앙값도 재계산 2.0으로 표기 3.0과 불일치; 참조 목록 화면 표시 5개 vs 분포 79개·'Full list 92' 표기와도 불일치. 최종 통합 점수는 분포 재계산값 기준 (3.1+2.86)/2 = 2.98 → 3.0으로 변경 (표기 기준은 3.3).</strong>",
             "<strong>Sodrak 동일 리비전 재확인 (12:51 PT, 크롤 20:51 UTC) — 변경 없음: 평균 표기 3.4·중앙값 3.0·79개·범위 0–10, 분포 표시로 재계산 226/79 = 2.86 → 표기 평균과 0.54 불일치 (내부 정합 실패) 유지, 중앙값도 재계산 2.0으로 표기 3.0과 불일치 유지; 참조 목록 화면 표시 5개 vs 분포 79개·'Full list 92' 표기와도 불일치 유지. 최종 통합 점수는 분포 재계산값 기준 (3.1+2.86)/2 = 2.98 → 3.0 유지.</strong>", "feed Sodrak")
f = rep_once(f, "월요일 장중 Brent 1월물 $95.84–$96.72 (+0.42–1.3%)·WTI $83.25–$84.20 (+0.2–1.4%) — 2% 기준 미달; 1월물 오늘 만기, 2월물 Brent $91.08; 11월 Brent 약 -18%·WTI 약 -19%로 6월 이후 첫 월간 하락 확정적; 이라크, OPEC 탈퇴 검토 보도 후 부인 [486].",
             "월요일 장중 Brent 1월물 $94.94–$96.25 (아시아 저점 $94.94·싱가포르 $96.25)·WTI $82.96–$84.07 — 2% 기준 미달; 1월물 최종 정산가 아직 미확인 (만기일), 2월물 Brent $90.46–$91.82; 11월 Brent 약 -18–20%·WTI 약 -19–20%로 6월 이후 첫 월간 하락 확정적; 이라크, OPEC 탈퇴 검토 보도 후 부인 [486].", "feed oil")
f = rep_once(f, "IRGC, 11월 30일 세 번째 유조선 기뢰 피격 주장 (Ghanam Island 인근 2km) — 선박명·선적·선주·화물·영상 없음, CENTCOM·UKMTO·오만·선주·보험사 확인 없음으로 미확인 주장 유지 [395]; IRGC 4척 주장도 선박 신원·화재 원인 미확인으로 미확인 유지; 후티 고위 관료의 오만 평화 제안 전달 주장은 단독 출처로 미확인 수준.",
             "IRGC, 11월 30일 세 번째 유조선 기뢰 피격 주장 (Ghanam Island 인근 2km) — 선박명·선적·선주·화물·영상 없음, CENTCOM·UKMTO·오만·선주·보험사 확인 없음으로 미확인 주장 유지 [395]; 다만 maritime-executive [487] 경유 Vanguard 확인으로 사우디 국적 VLCC Dorra (317,458 dwt, Bahri 운항) 1척 피격이 확인됨 — 나머지 2척은 미확인 유지; IRGC 4척 주장도 선박 신원·화재 원인 미확인으로 미확인 유지; 후티 고위 관료의 오만 평화 제안 전달 주장은 단독 출처로 미확인 수준.", "feed Hormuz")
assert re.search(r"S&P(?!amp)", f) is None, "bare S&P in feed.xml"
assert f.count("<item>") == 16, "feed item count must stay 16 (no new item, no trigger)"

# ---------- index.html ----------
ix = rep_once(ix, "🕒 최종 갱신: 2026-11-30 12:15 PST (America/Los_Angeles)",
              "🕒 최종 갱신: 2026-11-30 12:49 PST (America/Los_Angeles)", "index ts")
ix = rep_once(ix, "(기준: 2026-11-27 금요일 종가, 11:49 PST 확인)",
              "(기준: 2026-11-27 금요일 종가, 12:49 PST 확인)", "index snapshot time")
assert "https://tasercode-lab.github.io/feed.xml" in ix and "https://tasercode-lab.github.io/eurusd-report.html" in ix
assert "https://tasercode-lab.github.io/eurusd-compare.html" in ix and "https://sodrak.com/view/2de6853b-c6a7-4ce4-a22e-b69d60c329fc" in ix

# ---------- compare page ----------
c = rep_once(c, "🕒 최종 갱신: 2026-11-30 12:15 PST (America/Los_Angeles)",
             "🕒 최종 갱신: 2026-11-30 12:49 PST (America/Los_Angeles)", "compare ts")
old_hero = ("2026-11-30 11:49 PT — Sodrak 새 리비전 확인 (평균 표기 3.4·분포 재계산 2.86 불일치·중앙값 3.0·79개·범위 0–10, 크롤 19:52 UTC) · A 평균 3.1 유지, 최종 통합 3.4 → 3.0 (분포 재계산값 기준) · 트리거 없음 (자세한 기록은 맨 아래 변경 로그)")
new_hero = ("2026-11-30 12:49 PT — Sodrak 동일 리비전 재확인 (평균 표기 3.4·분포 재계산 2.86 불일치·중앙값 3.0·79개·범위 0–10, 크롤 20:51 UTC; 변경 없음) · A 평균 3.1 유지, 최종 통합 3.0 유지 · 트리거 없음 (자세한 기록은 맨 아래 변경 로그)")
c = rep_once(c, old_hero, new_hero, "compare hero")
c = rep_once(c, "2026-11-30 (11:49 실행 크롤 2026-11-30 19:52 UTC 확인 — 새 리비전 (평균 표기 3.4·분포 재계산 2.86 불일치·중앙값 3.0·79개·범위 0–10); 독일 11월 CPI 실제 발표치 2.6%·Lagarde 청문회 실제 발언은 이벤트 행에 반영됨 — 시점 낙후 해소; 11월 30일~12월 4일 주간 전망·스페인 결과·OPEC+ 실패·프랑스 침체 반영)",
             "2026-11-30 (12:49 실행 크롤 2026-11-30 20:51 UTC 확인 — 동일 리비전 재확인, 변경 없음 (평균 표기 3.4·분포 재계산 2.86 불일치·중앙값 3.0·79개·범위 0–10); 독일 11월 CPI 실제 발표치 2.6%·Lagarde 청문회 실제 발언은 이벤트 행에 반영됨 — 시점 낙후 해소 유지; 11월 30일~12월 4일 주간 전망·스페인 결과·OPEC+ 실패·프랑스 침체 반영)", "compare report-date row")
# score row A cell: count + prepend 12:49 note; trailing stale footnote 466/465 -> 474/473
c = rep_once(c, "평균 3.1 · 중앙값 3.0 · 범위 2–7 · 기사 472개 (11:49 갱신: europesays EUR/USD 저점 1.0869·Seeking Alpha 시카고 PMI 57.4·primederisque OAT-Bund 월요일 종가 131bp·LSE/Reuters 유가 오후 와이어 4개 추가; FXStreet 후보는 [465]와 동일 URL로 제외; discoveryalert 후보는 [395]와 동일 URL로 제외; 08:49 갱신:",
             "평균 3.1 · 중앙값 3.0 · 범위 2–7 · 기사 473개 (12:49 갱신: maritime-executive CENTCOM 기뢰 부설 무인정 격침·VLCC Dorra 피격 확인 1개 추가; 11:49 갱신: europesays EUR/USD 저점 1.0869·Seeking Alpha 시카고 PMI 57.4·primederisque OAT-Bund 월요일 종가 131bp·LSE/Reuters 유가 오후 와이어 4개 추가; FXStreet 후보는 [465]와 동일 URL로 제외; discoveryalert 후보는 [395]와 동일 URL로 제외; 08:49 갱신:", "compare score row A head")
c = rep_once(c, "주: 분포 합계 466개는 참조 465개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)",
             "주: 분포 합계 474개는 참조 473개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)", "compare score row footnote")
# score row B cell (stale 07:49 revision) -> current revision
c = rep_once(c, "평균 표기 <strong>3.34</strong> · 중앙값 <strong>4.0</strong> · 범위 0–9 · 분석 기사 249개 · 점수 분포 표시 — 0점 1·1점 31·2점 42·3점 42·4점 32·5점 76·6점 19·7점 4·9점 2 = 249개, 합계 909/249 = 3.65 → <strong>표기 평균 3.34와 불일치 (0.31 차이)</strong>; 중앙값 4.0 정합 (11:49 새 리비전 확인, 크롤 19:52 UTC; 07:49 새 리비전 확인; 00:49 버전의 92개·평균 3.74에서 교체됨)",
             "평균 표기 <strong>3.4</strong> · 중앙값 표기 <strong>3.0</strong> · 범위 0–10 · 분석 기사 79개 · 점수 분포 표시 — 0점 5·1점 15·2점 20·3점 15·4점 10·5점 5·6점 5·7점 2·8점 1·9점 1 = 79개, 합계 226/79 = 2.86 → <strong>표기 평균 3.4와 불일치 (0.54 차이)</strong>; 중앙값도 재계산 2.0으로 표기 3.0과 불일치; 참조 목록 화면 표시 5개 vs 분포 79개·'Full list 92' 표기와도 불일치 (12:49 동일 리비전 재확인, 크롤 20:51 UTC; 11:49 새 리비전 확인; 07:49 버전의 249개·평균 3.65에서 교체됨)", "compare score row B cell")
c = rep_once(c, "<span class=\"warn\">B 평균 불일치</span> — 분포 재계산 3.65 vs 표기 3.34 (내부 모순); 중앙값 4.0 정합. 최종 대표값은 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → <strong>3.4</strong> (08:49 동일 리비전 재확인으로 유지; 표기 3.34 기준이면 3.2)",
             "<span class=\"warn\">B 평균 불일치</span> — 분포 재계산 2.86 vs 표기 3.4 (내부 모순, 0.54 차이); 중앙값도 재계산 2.0 vs 표기 3.0 불일치. 최종 대표값은 분포 재계산값 기준 (3.1+2.86)/2 = 2.98 → <strong>3.0</strong> (12:49 동일 리비전 재확인으로 유지; 표기 3.4 기준이면 3.3)", "compare score row verdict")
# internal consistency row
c = rep_once(c, "분포 합계 466개 vs 표기 기사 수 465개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.1·중앙값 3.0 재계산 정합 (1460/466 = 3.13 → 3.1)",
             "분포 합계 474개 vs 표기 기사 수 473개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.1·중앙값 3.0 재계산 정합 (1484/474 = 3.13 → 3.1)", "compare IC row A")
c = rep_once(c, "점수 분포 표시 — 0점 1·1점 31·2점 42·3점 42·4점 32·5점 76·6점 19·7점 4·9점 2 = 249개, 합계 909/249 = 3.65 → <strong>표기 평균 3.34와 불일치</strong>; 중앙값 4.0 정합. 참조 목록 화면 표시 80개 vs 분포 249개 — 목록 잘림으로 부분 확인.",
             "점수 분포 표시 — 0점 5·1점 15·2점 20·3점 15·4점 10·5점 5·6점 5·7점 2·8점 1·9점 1 = 79개, 합계 226/79 = 2.86 → <strong>표기 평균 3.4와 불일치 (0.54 차이)</strong>; 중앙값도 재계산 2.0으로 표기 3.0과 불일치. 참조 목록 화면 표시 5개 vs 분포 79개·'Full list 92' 표기와도 불일치 — 목록 잘림으로 부분 확인.", "compare IC row B")
c = rep_once(c, "<span class=\"warn\">A 정합 · B 평균 불일치</span> — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 평균 표기-분포 불일치 지적 (중앙값 정합). B의 기사 수 92개→249개 교체는 07:49 새 리비전으로 기록, 08:49 동일 리비전 재확인; 참조 목록 잘림은 확인 불가로 기록",
             "<span class=\"warn\">A 정합 · B 평균 불일치</span> — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 평균 표기-분포 불일치 지적 (중앙값도 불일치). B의 기사 수 249개→79개 교체는 11:49 새 리비전으로 기록, 12:49 동일 리비전 재확인; 참조 목록 잘림은 확인 불가로 기록", "compare IC row verdict")
# method memo: append 12:49 recheck note
c = rep_once(c, "11:49 새 리비전 확인 (크롤 19:52 UTC) — 249개→79개로 교체, 평균 표기 3.34→3.4·분포 재계산 3.65→2.86 (불일치 0.31→0.54 확대), 중앙값 4.0→3.0 (표기)·재계산 2.0 (불일치), 범위 0–9→0–10, 참조 목록 화면 표시 80개→5개·'Full list 92' 표기와도 불일치",
             "11:49 새 리비전 확인 (크롤 19:52 UTC) — 249개→79개로 교체, 평균 표기 3.34→3.4·분포 재계산 3.65→2.86 (불일치 0.31→0.54 확대), 중앙값 4.0→3.0 (표기)·재계산 2.0 (불일치), 범위 0–9→0–10, 참조 목록 화면 표시 80개→5개·'Full list 92' 표기와도 불일치; 12:49 동일 리비전 재확인 (크롤 20:51 UTC) — 변경 없음 (평균 표기 3.4·분포 재계산 2.86 불일치·중앙값 표기 3.0 vs 재계산 2.0 불일치 유지, 범위 0–10, 참조 목록 화면 표시 5개·'Full list 92' 표기와도 불일치 유지)", "compare method memo")
# price row: append 12:49 recheck parenthetical + verdict update
c = rep_once(c, "(08:49 동일 리비전 재확인 — 월요일 장중 1.0880–1.0894, 1.088 박스권 하단 접촉이나 종가 기준 결정적 이탈 없음; Finnhub 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님)",
             "(08:49 동일 리비전 재확인 — 월요일 장중 1.0880–1.0894, 1.088 박스권 하단 접촉이나 종가 기준 결정적 이탈 없음; Finnhub 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님) (12:49 동일 리비전 재확인 — EUR/USD 1.0873까지 하락(약 19개월 최저), 1.0881 지지선 붕괴, 다음 지지 1.0770·이탈 시 1.0700; 월요일 장중 저점 1.0867–1.0869로 Sodrak의 1.0873 서술과 정합; 1.0950 매도 목표는 현 리비전에서도 미등장)", "compare price row B append")
c = rep_once(c, "<span class=\"bad\">B stale 지속</span> — 1.0950 매도 목표는 새 리비전에서 미등장 (구 지적은 해당 버전 기준 유지); 1.0943/1.0972 저항은 월요일 장중 범위와 정합. 가격 기준은 A(종가 1.0935) 채택; 1.0932 마감 표기는 제공자 차이; 08:49 장중 1.0880은 박스권 하단 접촉이나 종가 기준 이탈 아님",
             "<span class=\"warn\">B 재확인됨</span> — 1.0950 매도 목표는 현 리비전에서도 미등장 (구 지적은 해당 버전 기준 유지); 1.0943/1.0972 저항은 월요일 장중 범위와 정합. 가격 기준은 A(종가 1.0935) 채택; 1.0932 마감 표기는 제공자 차이; 12:49 재확인 — 월요일 장중 저점 1.0867–1.0869 (Sodrak 1.0873과 정합), 박스권 하단 테스트 지속이나 뉴욕 종가 미확정으로 종가 기준 이탈 아님", "compare price row verdict")
# integrated sentence: change -> maintain
c = rep_once(c, "최종 통합 점수는 검증된 재계산값 2.86 기준으로 (3.1+2.86)/2 = 3.0으로 변경 (표기 3.4 기준이면 3.3; 이전 3.4는 07:49 리비전의 재계산값 3.65 기준 마지막 확인값)",
             "최종 통합 점수는 검증된 재계산값 2.86 기준으로 (3.1+2.86)/2 = 3.0으로 유지 (12:49 동일 리비전 재확인; 표기 3.4 기준이면 3.3; 이전 3.4는 07:49 리비전의 재계산값 3.65 기준 마지막 확인값)", "compare integrated sentence")
# 12:49 log alert at the end (before correction table header, inside change-log section)
alert = ('<div class="alert"><strong>12:49 PST 갱신 — 트리거 없음:</strong> Sodrak 동일 리비전 재확인 (평균 표기 3.4·분포 재계산 2.86 불일치·중앙값 3.0·79개·범위 0–10, 크롤 20:51 UTC; 변경 없음) — 최종 통합 점수 3.0 유지. '
'신규 참조 1건 추가 (참조 472개 → 473개, 평균 3.1·중앙값 3.0 유지): maritime-executive CENTCOM 기뢰 부설 무인정 격침·VLCC Dorra 피격 확인 [487]. '
'EUR/USD 월요일 장중 저점 1.0867 (실시간 호가 페이지 기준, 11:49의 1.0869 대비 2핍 낮아짐) — 박스권 하단 테스트 지속이나 뉴욕 종가 미확정으로 종가 기준 이탈 아님; 프랑스 월요일 OAT-Bund 종가 131bp 유지. '
'대조표 B열 정정: 심리 점수·내부 정합성 행이 07:49 리비전 수치(249개·3.65·통합 3.4)로 남아 있어 현 리비전(79개·2.86·통합 3.0)으로 바로잡음 (히어로·KPI와 모순 해소). 가격 기준 행에 12:49 재확인 메모 추가 (Sodrak 1.0873·1.0881 지지 붕괴·다음 지지 1.0770 서술과 월요일 장중 1.0867–1.0869 정합). '
'보고서 HTML 백필: 11:49 수동 복구 때 누락됐던 11:49 갱신분(요약·RMS 문단·참조 483–486·분포)을 본 실행에서 백필해 JSON과 동기화 복원 (수치 변경 없음).</div>\n')
anchor = "<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>"
assert c.count(anchor) == 1, "log anchor"
c = c.replace(anchor, alert + anchor, 1)

# ---------- final cross-checks before write ----------
assert "eurusd-compare.html" in h, "report must link compare page"
assert h.count("🕒 최종 갱신: 2026-11-30 12:49 PST") >= 1
assert "⚖️ 이 보고서의 비교·비판·최종 분석" in h, "compare banner present"
assert f.count("<item>") == 16
assert c.count("🕒 최종 갱신: 2026-11-30 12:49 PST") == 1
assert ix.count("🕒 최종 갱신: 2026-11-30 12:49 PST") == 1

# ---------- write all files at end ----------
with open("eurusd-report.json", "w", encoding="utf-8") as fh:
    fh.write(json.dumps(d, indent=2, ensure_ascii=False))
open("eurusd-report.html", "w", encoding="utf-8").write(h)
open("feed.xml", "w", encoding="utf-8").write(f)
open("index.html", "w", encoding="utf-8").write(ix)
open("eurusd-compare.html", "w", encoding="utf-8").write(c)
print("ALL EDITS DONE")
