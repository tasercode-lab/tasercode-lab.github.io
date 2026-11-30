# -*- coding: utf-8 -*-
"""11:49 PT repair: exec-risk block #11 (3rd in a row). Worker did news search/price
check/Sodrak check + daily-memory log, but no git work.
KEY ITEMS:
 (1) EXPLICIT SAME-DAY CORRECTION: Chicago PMI Nov actual is 57.4 (MNI/ISM-Chicago,
     released Nov 30 09:45 ET, expected 55.0, prior 55.3) -- the 60.9 recorded at
     09:49/10:49 is WRONG. Verified independently by main agent via Seeking Alpha
     (MNI/ISM-Chicago) + europesays + Sodrak's own 57.4. The old 09:49/10:49
     paragraphs are NOT silently rewritten; the correction is stated explicitly in
     the new 11:49 paragraphs + compare change log + correction table.
 (2) Sodrak NEW revision (crawl 19:52 UTC, personally verified): stated avg 3.4,
     median 3.0, 79 articles, range 0-10; distribution 0:5 1:15 2:20 3:15 4:10 5:5
     6:5 7:2 8:1 9:1 = 79, wsum 226/79 = 2.86 (0.54 gap vs stated); median
     recomputed 2.0 (40th of 79) vs stated 3.0 (ALSO inconsistent -- worker missed
     this); refs shown 5 vs 79 analyzed vs "Full list 92" (inconsistent).
     Integrated score: recomputed basis (3.1+2.86)/2 = 2.98 -> 3.0 (07:49 precedent);
     stated basis would be 3.3.
 (3) OAT-Bund Monday CLOSE 131bp (primederisque, TEC 10 4.651% - Bundesbank
     Bund 3.340%, official-source basis) vs Friday 138bp same basis (-7bp).
 (4) EUR/USD intraday low 1.0869 (US session, lowest since Apr 2025); no NY close yet.
New refs (verified, deduped by URL): [483] europesays, [484] Seeking Alpha,
[485] primederisque, [486] LSE/Reuters oil wire -- all score 3.
EXCLUDED: FXStreet candidate = dup of [465]; discoveryalert candidate = dup of [395].
Refs 468->472, dist 469->473 (3pt 353->357), wsum 1481, avg 1481/473=3.13->3.1.
Anchors use distinctive content (same-time paragraphs exist across days -- see
10:49 lesson). Ref-list items use rfind/title (first '[NNN]' hit is an inline cite).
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
assert len(refs) == 468 and refs[-1]["reference_id"] == 482
assert ms["average_score"] == 3.1 and ms["median_score"] == 3.0
new_urls = [
    "https://www.europesays.com/europe/193849/",
    "https://seekingalpha.com/news/4677346-chicago-pmi-unexpectedly-jumps-in-november",
    "https://www.primederisque.fr/en/methode",
    "https://www.lse.co.uk/news/oil-gains-but-heads-for-first-monthly-loss-since-june-on-middle-east-exports-vi5zaa4ci8ujfzm.html",
]
have = {r["url"] for r in refs}
assert not (set(new_urls) & have), "dup new ref url"
assert "월요일 오후 소폭 변동 지속, Sodrak 새 리비전" not in ms["summary"], "11:49 summary already present"
assert "11:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 월요일 오후 EUR/USD 저점 1.0869" not in ms["recent_market_summary"], "11:49 RMS already present"

h = open("eurusd-report.html", encoding="utf-8").read()
c = open("eurusd-compare.html", encoding="utf-8").read()
f = open("feed.xml", encoding="utf-8").read()
ix = open("index.html", encoding="utf-8").read()

# ---------- extract anchors (fail loudly before any write) ----------
def para_from(html, marker):
    i = html.find(marker)
    assert i > 0, f"marker not found: {marker}"
    j = html.find("</p>", i)
    return html[i:j + 4]

def li_from(html, marker):
    i = html.find(marker)
    assert i > 0, f"li marker not found: {marker}"
    s = html.rfind("<li>", 0, i)
    j = html.find("</li>", i)
    return html[s:j + 5]

S1049_MARK = "<p><strong>10:49 PST 갱신:</strong> 월요일 오후 소폭 변동 지속, Fed 1월 확률 범위 확대"
assert ms["summary"].count(S1049_MARK) == 1, "JSON 10:49 summary anchor"
s1049_json_para = para_from(ms["summary"], S1049_MARK)
assert h.count(S1049_MARK) == 1, "HTML 10:49 summary anchor"
s1049_html = para_from(h, S1049_MARK)
r1049_p = para_from(h, "<strong>10:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 월요일 오후 EUR/USD 1.0870–1.0887")
l1049 = li_from(h, "<strong>10:49 PST 갱신 — 트리거 없음: Fed 1월 확률 범위 확대")
assert r1049_p.startswith("<strong>10:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가")
assert l1049.startswith("<li><strong>10:49 PST 갱신 — 트리거 없음: Fed 1월 확률 범위 확대")
# last ref item [482] (rfind: first '[482]' hit is an inline cite in the summary)
i482 = h.rfind("[482] Markets Fully Price Dec Hike; Jan Hike Odds at 67.3%")
assert i482 > 0
s482 = h.rfind("<li>", 0, i482); j482 = h.find("</li>", i482)
ref482_li = h[s482:j482 + 5]
assert "volflash.com" in ref482_li and ref482_li.startswith("<li><a href=")

# ---------- new 11:49 paragraphs ----------
S1149_HTML = ("<p><strong>11:49 PST 갱신:</strong> 월요일 오후 소폭 변동 지속, Sodrak 새 리비전·시카고 PMI 정정·OAT-Bund 월요일 종가 131bp 확인 — "
"금요일 종가·정산가 변경 없음: EUR/USD 1.0935 (뉴욕 오후 5시 기준; Finnhub 일봉도 1.0935로 일치, 고가 1.09866·저가 1.09312), Brent 1월물 $95.44 (금요일 정산), WTI $83.08 (금요일 정산), OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 기준). "
"월요일 장중 EUR/USD 저점 1.0869 (미국 세션, europesays [483] — 2025년 4월 이후 최저; 유럽 오후 저점 1.0877), ECB 기준율 1.0894 (금요일 1.0957 대비 -0.57%), 최근 ~1.08887 (Finnhub) — 박스권 하단 1.088 테스트 심화이나 뉴욕 종가 미확정으로 종가 기준 이탈 아님; DXY ~104.38 (20개월 고점 104.53 바로 아래). "
"<strong>정정 (당일 정정): 09:49·10:49 실행에서 기록한 시카고 PMI 60.9는 오류 — 실제 11월 시카고 PMI는 57.4 (MNI/ISM-Chicago, 11월 30일 09:45 ET 발표, 예상 55.0·전월 55.3; Seeking Alpha [484]·Sodrak 본문도 57.4로 일치).</strong> "
"Dallas Fed 제조업 지수 11월 6.8 (예상 10.2·전월 13.4, 생산 4.4·신규 주문 -1.0) — 지역 제조업 혼조 (시카고 강세 vs 텍사스 둔화). "
"Fed 1월 2차 인상 확률 예측시장 기준 ~53–57% (Polymarket 53.5%·Kalshi 54.5%·gov.house 54%·DeFi Rate 55–57%·volflash 67.3% [482] 단일 집계) — 10:49의 55–67% 범위와 실질 동일; 12월 인상 확률 출처별 약 94–99% 유지. "
"<strong>프랑스 월요일 OAT-Bund 종가 131bp (primederisque [485], TEC 10 4.651% − Bundesbank Bund 3.340%, 공식 출처 기준) — 금요일 종가 138bp (동일 기준) 대비 7bp 축소; 오전 Tradeweb 기준 약 139bp와 시점 차이; S&P 전망 하향 후에도 스프레드 확대 없음.</strong> "
"유로존 11월 플래시 HICP 내일 12월 1일 10:00 UTC (Bloomberg 설문 중앙값 3.8% [481]·Reuters 컨센서스 3.9% — 출처별 3.8–3.9% 범위); 12월 17일 ECB 인상 확률 ~91–93% 유지. "
"호르무즈: IRGC, 11월 30일 세 번째 유조선 기뢰 피격 주장 (Ghanam Island 인근 2km) — 선박명·선적·선주·화물·영상 없음, CENTCOM·UKMTO·오만·선주·보험사 확인 없음으로 미확인 주장 유지 [395]; CENTCOM은 11월 29일 기뢰 부설 시도 무인정 격침 확인; JMIC 72시간 109회 통항 (전전 평균 일 ~138회 대비 저조). "
"유가 장중 Brent $95.84 (+0.42%)·WTI $83.25 (+0.2%) (Reuters 오후 와이어 [486]) — 2% 기준 미달; 1월물 오늘 만기, 2월물 Brent $91.08; 11월 Brent 약 -18%·WTI 약 -19%로 6월 이후 첫 월간 하락 확정적. "
"Sodrak 새 리비전 (평균 표기 3.4·중앙값 3.0·79개·범위 0–10, 크롤 19:52 UTC) — 분포 재계산 226/79 = 2.86으로 표기 평균과 0.54 불일치 (내부 정합 실패), 중앙값도 재계산 2.0으로 표기 3.0과 불일치; 참조 목록 화면 표시 5개 vs 분포 79개·'Full list 92' 표기와도 불일치 — 최종 통합 점수는 분포 재계산값 기준 (3.1+2.86)/2 = 2.98 → 3.0으로 변경 (표기 기준은 3.3). "
"주: 11:49 실행은 exec-risk 차단(11번째, 3번째 연속)으로 워커의 git 작업이 미수행돼 본 실행에서 수동 복구로 5개 파일을 일괄 갱신·검증·푸시함 (뉴스 검색·가격 확인·Sodrak 확인은 워커가 정상 수행). "
"트리거 없음 — EUR/USD 박스권 하단 테스트 심화이나 종가 이탈 미확정·유가 장중 +1.3% 이하로 2% 미달·Fed 1월 확률 범위 실질 동일·유로존 HICP 내일 발표·프랑스 스프레드 오히려 축소·호르무즈 IRGC 주장은 미확인으로 시장 트리거 기준 미달.</p>")
S1149_JSON = esc_json(S1149_HTML)

R1149 = ("<p><strong>11:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 월요일 오후 EUR/USD 저점 1.0869 (미국 세션, 2025년 4월 이후 최저) — 박스권 하단 1.088 테스트 심화이나 뉴욕 종가 미확정으로 종가 기준 이탈 아님; DXY ~104.38. "
"<strong>정정: 시카고 PMI 60.9 → 57.4 (09:49·10:49 기록 오류; 실제 11월 57.4, 예상 55.0·전월 55.3 [484]).</strong> Dallas Fed 제조업 지수 11월 6.8 (예상 10.2·전월 13.4) — 지역 제조업 혼조. "
"Fed 1월 2차 인상 확률 예측시장 기준 ~53–57% — 10:49 범위와 실질 동일. 프랑스 월요일 OAT-Bund 종가 131bp (TEC 10 4.651% − Bundesbank Bund 3.340% [485]) — 금요일 138bp 대비 7bp 축소. "
"유가 장중 +0.42–1.3%로 2% 기준 미달; 1월물 오늘 만기. 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (Bloomberg 3.8% [481]·Reuters 3.9%) — 발표가 다음 촉매. "
"Sodrak 새 리비전 (평균 표기 3.4·분포 재계산 2.86 불일치·중앙값 표기 3.0 vs 재계산 2.0 불일치·79개·범위 0–10, 크롤 19:52 UTC) — 최종 통합 점수 3.4에서 3.0으로 변경 (분포 재계산값 기준). 월요일 뉴욕 종가 (EUR/USD) 확인 필요.</p>")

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

NEW_REFS = [
    (483, "EUR/USD Price Forecast — EURUSD (1.0869) 1.1000 Upside Target on Fed-ECB Policy Divergence",
     "https://www.europesays.com/europe/193849/"),
    (484, "Chicago PMI unexpectedly jumps in November, partly on strong order backlogs",
     "https://seekingalpha.com/news/4677346-chicago-pmi-unexpectedly-jumps-in-november"),
    (485, "Method and official publications",
     "https://www.primederisque.fr/en/methode"),
    (486, "Oil gains but heads for first monthly loss since June on Middle East exports",
     "https://www.lse.co.uk/news/oil-gains-but-heads-for-first-monthly-loss-since-june-on-middle-east-exports-vi5zaa4ci8ujfzm.html"),
]

# ---------- JSON update ----------
ms["summary"] = rep_once(ms["summary"], s1049_json_para, s1049_json_para + "\n\n" + S1149_JSON, "JSON summary append")
ms["recent_market_summary"] = ms["recent_market_summary"] + "\n\n" + R1149
for rid, title, url in NEW_REFS:
    refs.append({"reference_id": rid, "title": title, "url": url})
old_dist_note = "— 10:49 갱신에서 themortgagepoint BNP Paribas/CME 1월 59%·europeancapitalist Bloomberg HICP 3.8%·volflash 1월 67.3% (단일 출처 집계·신뢰도 낮음, 주의 표기) 3개 기사를 추가해 평균 3.1 유지, 중앙값 3.0 유지 (09:49 갱신에서 신규 참조 없음)"
new_dist_note = "— 11:49 갱신에서 europesays EUR/USD 저점 1.0869·Seeking Alpha 시카고 PMI 57.4·primederisque OAT-Bund 월요일 종가 131bp·LSE/Reuters 유가 오후 와이어 4개 기사를 추가해 평균 3.1 유지, 중앙값 3.0 유지 (10:49 갱신에서 themortgagepoint BNP Paribas/CME 1월 59%·europeancapitalist Bloomberg HICP 3.8%·volflash 1월 67.3% 3개 기사 추가; FXStreet 후보는 [465]와 동일 URL로 제외, discoveryalert 후보는 [395]와 동일 URL로 제외)"
ms["score_distribution"] = rep_once(ms["score_distribution"], "분석된 기사 수: 468개", "분석된 기사 수: 472개", "JSON dist count")
ms["score_distribution"] = rep_once(ms["score_distribution"], "3점: 353개", "3점: 357개", "JSON dist 3pt")
ms["score_distribution"] = rep_once(ms["score_distribution"], old_dist_note, new_dist_note, "JSON dist note")
ms["score_distribution"] = rep_once(ms["score_distribution"], "주: 분포 합계는 469개로 참조 468개보다 1개 많음", "주: 분포 합계는 473개로 참조 472개보다 1개 많음", "JSON dist footnote")
counts = dict((int(a), int(b)) for a, b in re.findall(r"(\d+)점: (\d+)개", ms["score_distribution"]))
total = sum(counts.values()); wsum = sum(k * v for k, v in counts.items())
print("dist counts:", counts, "total:", total, "wsum:", wsum, "avg:", round(wsum / total, 3))
assert total == 473 and wsum == 1481 and round(wsum / total, 1) == 3.1 and len(refs) == 472
with open("eurusd-report.json", "w", encoding="utf-8") as fh:
    fh.write(json.dumps(d, indent=2, ensure_ascii=False))

# ---------- HTML report update ----------
h = rep_once(h, "🕒 최종 갱신: 2026-11-30 10:49 PST (America/Los_Angeles)",
             "🕒 최종 갱신: 2026-11-30 11:49 PST (America/Los_Angeles)", "report ts")
h = rep_once(h, s1049_html, s1049_html + "\n" + S1149_HTML, "html summary append")
h = rep_once(h, r1049_p, r1049_p + "  " + R1149, "html RMS p append")
h = rep_once(h, l1049, l1049 + "\n" + LI1149, "html RMS li append")
h = rep_once(h, "분석된 기사 수: 468개", "분석된 기사 수: 472개", "html dist count")
h = rep_once(h, "3점: 353개", "3점: 357개", "html dist 3pt")
h = rep_once(h, old_dist_note, new_dist_note, "html dist note")
h = rep_once(h, "주: 분포 합계는 469개로 참조 468개보다 1개 많음", "주: 분포 합계는 473개로 참조 472개보다 1개 많음", "html dist footnote")
h = rep_once(h, "참조 기사 468개", "참조 기사 472개", "html ref header")
new_ref_lis = "".join(
    f"\n<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>"
    for rid, title, url in NEW_REFS)
h = rep_once(h, ref482_li, ref482_li + new_ref_lis, "html ref list append")
open("eurusd-report.html", "w", encoding="utf-8").write(h)

# ---------- feed.xml ----------
assert f.count("Mon, 30 Nov 2026 18:49:00 GMT") == 2, "lastBuildDate+pubDate count"
f = f.replace("Mon, 30 Nov 2026 18:49:00 GMT", "Mon, 30 Nov 2026 19:49:00 GMT")
old_snap = ("10:49 PST 재확인 — Fed 1월 확률 범위 확대·Bloomberg HICP 3.8%·Sodrak 동일 리비전 재확인, 트리거 없음: 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음. "
"EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 월요일 장중 1.0870–1.0887 범위, 최근 ~1.0883 (exchange-rates.org 18:30 UTC) — 박스권 하단 1.088을 장중 소폭 하회(1.0870, -0.001)했으나 종가 기준 결정적 이탈 아님 — 정산가 아님; "
"Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님). DXY ~104.06–104.38 (20개월 고점 104.53 바로 아래, 월간 +2.2% 전망).")
new_snap = ("11:49 PST 재확인 — Sodrak 새 리비전·시카고 PMI 정정·OAT-Bund 월요일 종가 131bp, 트리거 없음: 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음. "
"EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 월요일 장중 저점 1.0869 (미국 세션, europesays [483] — 2025년 4월 이후 최저; 유럽 오후 저점 1.0877), ECB 기준율 1.0894 (금요일 1.0957 대비 -0.57%), 최근 ~1.08887 (Finnhub) — 박스권 하단 1.088 테스트 심화이나 뉴욕 종가 미확정으로 종가 기준 이탈 아님 — 정산가 아님; "
"Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님). DXY ~104.38 (20개월 고점 104.53 바로 아래, 월간 +2.2% 전망).")
f = rep_once(f, old_snap, new_snap, "feed snapshot recheck")
old_fed = ("<strong>Fed 1월 추가 인상 확률 범위 확대: 12월 인상 확률은 금요일 PCE 발표 후 97.8%로 유지되나, 1월 2차 인상 확률은 출처별 55–67% (DeFi Rate 55–57%·FXStreet 58.4%·CME 59% [480]·volflash 67.3% [482] 단일 출처 집계·신뢰도 낮음)</strong> — 12월 이후 경로 완화 신호이나 결정 아님; BNP Paribas는 12월·1월·3월 3연속 인상 전망 [480] (CME 12월 95%·1월 59%·3월 31%) — 12월 이후 경로 완화 신호; 12월 인상 확률 출처별 약 94–99% 유지 (CME 99.6%·예측시장 95–96%·OIS 97% — 출처·시점별 차이로 범위 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 90–92K·실업률 4.1%)가 결정 전 마지막 주요 데이터.")
new_fed = ("<strong>정정: 09:49·10:49 실행에서 기록한 시카고 PMI 60.9는 오류 — 실제 11월 시카고 PMI는 57.4 (MNI/ISM-Chicago, 11월 30일 09:45 ET 발표, 예상 55.0·전월 55.3; Seeking Alpha [484]·Sodrak 본문도 57.4로 일치).</strong> Fed 1월 2차 인상 확률 예측시장 기준 ~53–57% (Polymarket 53.5%·Kalshi 54.5%·gov.house 54%·DeFi Rate 55–57%·volflash 67.3% [482] 단일 집계) — 10:49의 55–67% 범위와 실질 동일; 12월 인상 확률 출처별 약 94–99% 유지 (CME 99.6%·예측시장 95–96%·OIS 97% — 출처·시점별 차이로 범위 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 90–92K·실업률 4.1%)가 결정 전 마지막 주요 데이터.")
f = rep_once(f, old_fed, new_fed, "feed Fed+correction")
f = rep_once(f, "<strong>Sodrak 동일 리비전 재확인 (10:51 PT, 크롤 18:51 UTC) — 평균 표기 3.34·중앙값 4.0·249개·범위 0–9, 분포 표시로 재계산 909/249 = 3.65 → 표기 평균과 0.31 불일치 (내부 모순) 유지; 중앙값 4.0 정합; 참조 목록 화면 표시 80개 vs 분포 249개로 부분 확인. 최종 통합 점수는 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → 3.4 유지.</strong>",
             "<strong>Sodrak 새 리비전 확인 (11:52 PT, 크롤 19:52 UTC) — 평균 표기 3.4·중앙값 3.0·79개·범위 0–10, 분포 표시로 재계산 226/79 = 2.86 → 표기 평균과 0.54 불일치 (내부 정합 실패), 중앙값도 재계산 2.0으로 표기 3.0과 불일치; 참조 목록 화면 표시 5개 vs 분포 79개·'Full list 92' 표기와도 불일치. 최종 통합 점수는 분포 재계산값 기준 (3.1+2.86)/2 = 2.98 → 3.0으로 변경 (표기 기준은 3.3).</strong>", "feed Sodrak")
f = rep_once(f, "프랑스 새 결정 없음 — S&amp;P 결정은 A+ 유지·전망 negative (강등 아님); OAT-Bund 장중 약 138.7bp (OAT 4.665%·Bund 3.278%)로 금요일 종가 138bp와 사실상 동일 (장중 수치라 월요일 종가에서 재확인 필요); PLF 상원 표결 12-09, 의회 헌법 기한 12-17.",
             "프랑스 새 결정 없음 — S&amp;P 결정은 A+ 유지·전망 negative (강등 아님); <strong>월요일 OAT-Bund 종가 131bp (primederisque [485], TEC 10 4.651% − Bundesbank Bund 3.340%, 공식 출처 기준) — 금요일 종가 138bp (동일 기준) 대비 7bp 축소; 오전 Tradeweb 기준 약 139bp와 시점 차이; S&amp;P 전망 하향 후에도 스프레드 확대 없음 (금요일 종가는 측정 기준별 차이 존재 — CTOL/CNBC 144bp vs 우리 기록 138bp, 기준은 BdF/Bundesbank로 유지)</strong>; PLF 상원 표결 12-09, 의회 헌법 기한 12-17.", "feed France")
f = rep_once(f, "월요일 장중 Brent 1월물 $96.15–$96.37 (+0.74–0.97%)·WTI $83.73–$84.20 (+0.78–1.4%) — 2% 기준 미달; 1월물 오늘 마지막 거래일, 2월물 Brent $91.33; 11월 Brent 약 -18%·WTI 약 -19%로 6월 이후 첫 월간 하락 전망.",
             "월요일 장중 Brent 1월물 $95.84–$96.72 (+0.42–1.3%)·WTI $83.25–$84.20 (+0.2–1.4%) — 2% 기준 미달; 1월물 오늘 만기, 2월물 Brent $91.08; 11월 Brent 약 -18%·WTI 약 -19%로 6월 이후 첫 월간 하락 확정적; 이라크, OPEC 탈퇴 검토 보도 후 부인 [486].", "feed oil")
f = rep_once(f, "IRGC 4척 주장도 선박 신원·화재 원인 미확인으로 미확인 유지; 후티 고위 관료의 오만 평화 제안 전달 주장은 단독 출처로 미확인 수준.",
             "IRGC, 11월 30일 세 번째 유조선 기뢰 피격 주장 (Ghanam Island 인근 2km) — 선박명·선적·선주·화물·영상 없음, CENTCOM·UKMTO·오만·선주·보험사 확인 없음으로 미확인 주장 유지 [395]; IRGC 4척 주장도 선박 신원·화재 원인 미확인으로 미확인 유지; 후티 고위 관료의 오만 평화 제안 전달 주장은 단독 출처로 미확인 수준.", "feed Hormuz")
assert re.search(r"S&P(?!amp)", f) is None, "bare S&P in feed.xml"
open("feed.xml", "w", encoding="utf-8").write(f)

# ---------- index.html ----------
ix = rep_once(ix, "🕒 최종 갱신: 2026-11-30 10:49 PST (America/Los_Angeles)",
              "🕒 최종 갱신: 2026-11-30 11:49 PST (America/Los_Angeles)", "index ts")
ix = rep_once(ix, "(기준: 2026-11-27 금요일 종가, 10:49 PST 확인)",
              "(기준: 2026-11-27 금요일 종가, 11:49 PST 확인)", "index snapshot time")
open("index.html", "w", encoding="utf-8").write(ix)

# ---------- compare page ----------
c = rep_once(c, "🕒 최종 갱신: 2026-11-30 10:49 PST (America/Los_Angeles)",
             "🕒 최종 갱신: 2026-11-30 11:49 PST (America/Los_Angeles)", "compare ts")
old_hero = ("2026-11-30 10:49 PT — Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9, 크롤 18:51 UTC; 변경 없음) · A 평균 3.1 유지, 최종 통합 3.4 유지 · 트리거 없음 (자세한 기록은 맨 아래 변경 로그)")
new_hero = ("2026-11-30 11:49 PT — Sodrak 새 리비전 확인 (평균 표기 3.4·분포 재계산 2.86 불일치·중앙값 3.0·79개·범위 0–10, 크롤 19:52 UTC) · A 평균 3.1 유지, 최종 통합 3.4 → 3.0 (분포 재계산값 기준) · 트리거 없음 (자세한 기록은 맨 아래 변경 로그)")
c = rep_once(c, old_hero, new_hero, "compare hero")
c = rep_once(c, '<div class="value">3.4 / 10</div><div class="label">A 3.1 · B 3.65(분포 재계산값; 표기 3.34와 불일치)의 평균 (3.1+3.65)/2 = 3.375 → 3.4 — 약세 우위이나 중립 근접</div>',
             '<div class="value">3.0 / 10</div><div class="label">A 3.1 · B 2.86(분포 재계산값; 표기 3.4와 불일치)의 평균 (3.1+2.86)/2 = 2.98 → 3.0 — 약세 우위이나 중립 근접</div>', "compare KPI score")
c = rep_once(c, '<div class="label">아래로 1.0864(B 추가 하락 목표)·1.0875–1.0900, 위로 1.0986(B 저항선)·1.1000–1.1010·1.1113 (B의 새 레벨 반영)</div>',
             '<div class="label">아래로 1.0770(B 다음 지지선; 이탈 시 1.0700)·1.0869–1.0873(당일 저점), 위로 1.0986(B 저항선)·1.1000–1.1010·1.1113 (B의 새 레벨 반영)</div>', "compare KPI levels")
c = rep_once(c, "10:49 실행 크롤 2026-11-30 18:51 UTC 확인 — 동일 리비전 재확인, 변경 없음 (평균 표기 3.34·분포 재계산 3.65·249개); 독일 11월 CPI 실제 발표치·Lagarde 청문회 실제 발언은 이벤트 행에 미반영 — 시점 낙후 유지",
              "11:49 실행 크롤 2026-11-30 19:52 UTC 확인 — 새 리비전 (평균 표기 3.4·분포 재계산 2.86 불일치·중앙값 3.0·79개·범위 0–10); 독일 11월 CPI 실제 발표치 2.6%·Lagarde 청문회 실제 발언은 이벤트 행에 반영됨 — 시점 낙후 해소", "compare report-date row")
c = rep_once(c, "기사 465개 (08:49 갱신:",
              "기사 472개 (11:49 갱신: europesays EUR/USD 저점 1.0869·Seeking Alpha 시카고 PMI 57.4·primederisque OAT-Bund 월요일 종가 131bp·LSE/Reuters 유가 오후 와이어 4개 추가; FXStreet 후보는 [465]와 동일 URL로 제외; discoveryalert 후보는 [395]와 동일 URL로 제외; 08:49 갱신:", "compare score row count")
c = rep_once(c, "(10:49 동일 리비전 재확인, 크롤 18:51 UTC; 07:49 새 리비전 확인",
              "(11:49 새 리비전 확인, 크롤 19:52 UTC; 07:49 새 리비전 확인", "compare score row recheck")
c = rep_once(c, "10:49 동일 리비전 재확인 (크롤 18:51 UTC), 변경 없음",
              "11:49 새 리비전 확인 (크롤 19:52 UTC) — 249개→79개로 교체, 평균 표기 3.34→3.4·분포 재계산 3.65→2.86 (불일치 0.31→0.54 확대), 중앙값 4.0→3.0 (표기)·재계산 2.0 (불일치), 범위 0–9→0–10, 참조 목록 화면 표시 80개→5개·'Full list 92' 표기와도 불일치", "compare method memo")
c = rep_once(c, "(10:49 동일 리비전 재확인 — Fed 1월 추가 인상 64% 서술은 출처별 55–67% 범위 (DeFi Rate 55–57%·FXStreet 58.4%·CME 59%·volflash 67.3% 단일 집계) 대비 시점 낙후 심화; 미국 OPEC 이탈 압박(Reuters)은 Sodrak OPEC+ 서술에 미반영)",
              "(11:49 새 리비전 확인 — Fed 1월 64% 서술 소멸 (1월까지 약 42bp·3월까지 약 58bp로 변경, 확률 단일 수치 해소); 독일 CPI 하회 → ECB 금리 인하 기대 강화 서술은 분류 오류 (ECB는 인상 사이클); 미국 OPEC 이탈 압박(Reuters)은 Sodrak OPEC+ 서술에 미반영)", "compare Fed critique")
c = rep_once(c, "Fed 12월 인상 확률은 이벤트 행에 99.9% 단일 수치로 표기 — 범위 표기 정정 유지",
              "Fed 12월 인상 확률 99.9% 단일 수치 표기는 11:49 새 리비전에서 소멸 (이벤트 행 '25bp 금리 인상 가시화'로 변경) — 정정 해소", "compare 99.9 note")
c = rep_once(c, "최종 통합 점수는 검증된 재계산값 3.65 기준으로 (3.1+3.65)/2 = 3.4 유지 (표기 3.34 기준이면 3.2)",
              "최종 통합 점수는 검증된 재계산값 2.86 기준으로 (3.1+2.86)/2 = 3.0으로 변경 (표기 3.4 기준이면 3.3; 이전 3.4는 07:49 리비전의 재계산값 3.65 기준 마지막 확인값)", "compare integrated sentence")
# correction table: add Chicago PMI row after the header row
ct_head = '<tr><th style="width:24%">항목</th><th style="width:34%">틀린/부정확한 표기</th><th>확정값과 근거</th></tr>'
ct_row = ('<tr><td>시카고 PMI 11월 (09:49·10:49 기록)</td><td>60.9 (예상 55.3 상회)</td>'
          '<td><strong>정정 (11:49, 당일 정정):</strong> 실제 11월 시카고 PMI는 57.4 (MNI/ISM-Chicago, 11월 30일 09:45 ET 발표, 예상 55.0·전월 55.3; Seeking Alpha [484]·Sodrak 본문도 57.4로 일치). 09:49·10:49 실행의 60.9는 오류 — 09:49·10:49 문단은 조용히 고쳐 쓰지 않고 본 정정으로 명시함.</td></tr>')
c = rep_once(c, ct_head, ct_head + "\n" + ct_row, "compare correction table")
alert = ('<div class="alert"><strong>11:49 PST 갱신 — 트리거 없음 (수동 복구):</strong> 11:49 실행은 exec-risk 차단(11번째, 3번째 연속)으로 워커의 git 작업이 미수행돼 본 실행에서 수동 복구로 5개 파일 일괄 갱신·검증·푸시함 '
'(뉴스 검색·가격 확인·Sodrak 확인은 워커가 정상 수행, daily memory에 기록). <strong>정정 (당일 정정): 09:49·10:49 실행에서 기록한 시카고 PMI 60.9는 오류 — 실제 11월 시카고 PMI는 57.4 (MNI/ISM-Chicago, 11월 30일 09:45 ET 발표, 예상 55.0·전월 55.3; Seeking Alpha [484]·Sodrak 본문도 57.4로 일치).</strong> '
'Sodrak 새 리비전 확인 (평균 표기 3.4·중앙값 3.0·79개·범위 0–10, 크롤 19:52 UTC) — 분포 재계산 226/79 = 2.86으로 표기 평균과 0.54 불일치 (내부 정합 실패), 중앙값도 재계산 2.0으로 표기 3.0과 불일치; 참조 목록 화면 표시 5개 vs 분포 79개·\'Full list 92\' 표기와도 불일치 — 최종 통합 점수 3.4에서 3.0으로 변경 (분포 재계산값 기준, 07:49 선례; 표기 기준은 3.3). '
'신규 참조 4건 추가 (참조 468개 → 472개, 평균 3.1·중앙값 3.0 유지): europesays EUR/USD 저점 1.0869 [483] · Seeking Alpha 시카고 PMI 57.4 [484] · primederisque OAT-Bund 월요일 종가 131bp [485] · LSE/Reuters 유가 오후 와이어 [486] (FXStreet 후보는 [465]와 동일 URL로 제외, discoveryalert 후보는 [395]와 동일 URL로 제외). '
'EUR/USD 월요일 장중 저점 1.0869 (2025년 4월 이후 최저) — 박스권 하단 테스트 심화이나 뉴욕 종가 미확정으로 종가 기준 이탈 아님; 프랑스 월요일 OAT-Bund 종가 131bp (금요일 138bp 대비 7bp 축소). '
'해소된 기존 비판 3건: 독일 CPI 이벤트 행 실제치 2.6% 반영·\'미국 팬(Fan) 청문회\' garbled 표현 소멸·Fed 99.9% 단일 수치 소멸 (유로존 3.8% 확정 서술도 소멸 — HICP는 \'발표 예정\'으로 표기). 신규 비판: 독일 CPI 하회 → ECB 금리 인하 기대 강화 분류 오류, 중앙값 불일치 (표기 3.0 vs 재계산 2.0), 79개 vs \'Full list 92\' 불일치, BigGo 오염 지속.</div>\n')
anchor = "<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>"
assert c.count(anchor) == 1, "log anchor"
c = c.replace(anchor, alert + anchor, 1)
open("eurusd-compare.html", "w", encoding="utf-8").write(c)
print("ALL EDITS DONE")
