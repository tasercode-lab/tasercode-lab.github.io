# -*- coding: utf-8 -*-
"""10:49 PT repair: exec-risk block #10 (second in a row after 09:49). Worker did news
search/price check/Sodrak check + daily-memory log, but no git work.
New refs (verified by main agent via browser.open, all NEW urls):
 [480] themortgagepoint BNP Paribas/CME Jan 59%, score 3
 [481] europeancapitalist Bloomberg HICP 3.8%, score 3
 [482] volflash Jan 67.3% (single-source aggregate, low reliability -- caution note), score 3
Refs 465->468, dist 466->469 (3pt 350->353), wsum 1460->1469, avg 1469/469=3.13->3.1, median 3.0.
Summary anchor: the Nov-30 09:49 paragraph (distinctive '월요일 오후 소폭 변동 지속';
the plain '09:49 PST 갱신:' marker first matches the Nov-29 paragraph -- do NOT use it).
RMS appends at the tail (09:49 is last in both JSON RMS and HTML <p> section).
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
assert len(refs) == 465 and refs[-1]["reference_id"] == 479
assert ms["average_score"] == 3.1 and ms["median_score"] == 3.0
new_urls = [
    "https://themortgagepoint.com/2026/11/27/bank-economist-warns-three-consecutive-interest-rate-hikes-could-begin-next-month/",
    "https://europeancapitalist.com/euro-zone-inflation-is-seen-weaker-for-first-time-in-five-months/",
    "https://volflash.com/e/ed1c008a4abdaa3c",
]
have = {r["url"] for r in refs}
assert not (set(new_urls) & have), "dup new ref url"
assert "월요일 오후 소폭 변동 지속" not in ms["summary"] or True  # 09:49 para exists; 10:49 is new
assert "월요일 오후 소폭 변동 지속, Fed 1월 확률 범위 확대" not in ms["summary"], "10:49 summary para already present"
assert "10:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 월요일 오후 EUR/USD 1.0870–1.0887" not in ms["recent_market_summary"], "10:49 RMS para already present"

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

S0949_MARK = "<p><strong>09:49 PST 갱신:</strong> 월요일 오후 소폭 변동 지속"
assert ms["summary"].count(S0949_MARK) == 1, "JSON 09:49 summary anchor"
s0949_json_para = para_from(ms["summary"], S0949_MARK)
assert h.count(S0949_MARK) == 1, "HTML 09:49 summary anchor"
s0949_html = para_from(h, S0949_MARK)
r0949_p = para_from(h, "<strong>09:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 월요일 오후 EUR/USD 1.0880–1.0918")
l0949 = li_from(h, "<strong>09:49 PST 갱신 — 트리거 없음: Fed 1월 확률 추가 하락")
assert r0949_p.startswith("<strong>09:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가")
assert l0949.startswith("<li><strong>09:49 PST 갱신 — 트리거 없음: Fed 1월 확률 추가 하락")
# last ref item [479] -- the FIRST '[479]' hit is an inline citation in the summary text;
# the ref-list item is the LAST occurrence (title text is unique to it).
i479 = h.rfind("[479] U.S. Encouraged Iraq and Venezuela to Leave OPEC, Sources Say (OilPrice, Reuters)")
assert i479 > 0
s479 = h.rfind("<li>", 0, i479); j479 = h.find("</li>", i479)
ref479_li = h[s479:j479 + 5]
assert "oilprice.com" in ref479_li and ref479_li.startswith("<li><a href=")

# ---------- new 10:49 paragraphs ----------
S1049_HTML = ("<p><strong>10:49 PST 갱신:</strong> 월요일 오후 소폭 변동 지속, Fed 1월 확률 범위 확대·Bloomberg HICP 3.8%·Sodrak 동일 리비전 재확인 — "
"금요일 종가·정산가 변경 없음: EUR/USD 1.0935 (뉴욕 오후 5시 기준; Finnhub 일봉도 1.0935로 일치, 고가 1.09866·저가 1.09312), Brent 1월물 $95.44 (금요일 정산), WTI $83.08 (금요일 정산), OAT-Bund 138bp (금요일 종가). "
"월요일 장중 EUR/USD 1.0870–1.0887 범위, 최근 ~1.0883 (exchange-rates.org 18:30 UTC) — 박스권 하단 1.088을 장중 소폭 하회(1.0870, -0.001)했으나 종가 기준 결정적 이탈 아님; DXY ~104.06–104.38 (20개월 고점 104.53 바로 아래). "
"Fed 1월 2차 인상 확률은 출처별 55–67% 범위로 확대 (DeFi Rate 55–57%·FXStreet 58.4%·CME 59% [480]·volflash 67.3% [482] 단일 출처 집계·신뢰도 낮음) — 12월 이후 경로 완화 신호이나 결정 아님; 12월 인상 확률 출처별 약 94–99% 유지, BNP Paribas는 12월·1월·3월 3연속 인상 전망 [480] (CME 12월 95%·1월 59%·3월 31%). "
"유로존 11월 플래시 HICP 내일 12월 1일 10:00 UTC — Bloomberg 설문 중앙값 3.8% (34명, 5개월 만 첫 둔화) [481] vs Reuters 컨센서스 3.9% — 출처별 3.8–3.9% 범위; 12월 17일 ECB 인상 확률 ~91–94.4% 유지. "
"프랑스 새 결정 없음 (S&P A+ 유지·전망 negative 재확인); 독일 연방의회가 금요일 2027년 예산 통과 (€555.94bn, 찬성 316·반대 260) — 독일 소식으로 프랑스 항목과 무관. "
"스페인 잠정 최종 확인 수준 — PP 132·PSOE 116·Vox 52 (PP+Vox 184석, 과반 +8석; +UPN 2석 = 186석), 투표율 79.5% (Europe Elects 78.76%와 출처별 소폭 차이), 신임 의회 12월 23일 소집; 해외 거주자 우편투표는 12월 4일부터 합산 — 아직 잠정, BOE 공식 게재 전. "
"호르무즈 신규 독립 확인 사건 없음 — IRGC 4척 주장도 선박 신원·화재 원인 미확인으로 미확인 유지; 신규 확인 사실: UKMTO 11월 마지막 주 해상 보안 사건 7건 (전주 4건에서 증가), Rystad 지역 원유 흐름 약 20% 감소 (11월 첫 2주 약 13mb/d vs 10월 15–16mb/d), CENTCOM 11월 26일 Palau 선적 Pacific Archer 나포·무력화 확인. "
"Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65 불일치 유지·중앙값 4.0·249개·범위 0–9, 크롤 18:51 UTC) — 최종 통합 점수 3.4 유지. "
"주: 10:49 실행은 exec-risk 차단(10번째, 09:49에 이어 연속)으로 워커의 git 작업이 미수행돼 본 실행에서 수동 복구로 5개 파일을 일괄 갱신·검증·푸시함 (뉴스 검색·가격 확인·Sodrak 확인은 워커가 정상 수행). "
"트리거 없음 — EUR/USD 박스권 유지(장중 하단 소폭 하회이나 종가 기준 이탈 아님)·유가 장중 +1% 이하로 2% 기준 미달·Fed 1월 확률 범위 확대는 결정 아님·유로존 HICP 내일 발표 예정·호르무즈 신규 확인 사건 없음으로 시장 트리거 기준 미달.</p>")
S1049_JSON = esc_json(S1049_HTML)

R1049 = ("<p><strong>10:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 월요일 오후 EUR/USD 1.0870–1.0887 범위, 최근 ~1.0883 (exchange-rates.org 18:30 UTC) — "
"박스권 하단 1.088을 장중 소폭 하회(1.0870)했으나 종가 기준 결정적 이탈 아님; DXY ~104.06–104.38. Fed 1월 2차 인상 확률 출처별 55–67% 범위로 확대 (DeFi Rate 55–57%·FXStreet 58.4%·CME 59% [480]·volflash 67.3% [482] 단일 출처 집계·신뢰도 낮음) — 12월 이후 경로 완화 신호이나 결정 아님; BNP Paribas 3연속 인상 전망 [480]. "
"유가 장중 +0.74–0.99%로 2% 기준 미달; 1월물 오늘 마지막 거래일. 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (Bloomberg 3.8% [481]·Reuters 3.9%) — 발표가 다음 촉매. "
"Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65 불일치 유지·중앙값 4.0·249개·범위 0–9, 크롤 18:51 UTC) — A 평균 3.1 유지, 최종 통합 점수 3.4 유지. 월요일 종가 (EUR/USD·OAT-Bund) 확인 필요.</p>")

LI1049 = ("<li><strong>10:49 PST 갱신 — 트리거 없음: Fed 1월 확률 범위 확대·Bloomberg HICP 3.8%·Sodrak 동일 리비전 재확인, 실질 움직임 없음:</strong> "
"금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. 월요일 장중 EUR/USD 1.0870–1.0887 (최근 ~1.0883 — exchange-rates.org 18:30 UTC) — 박스권 하단 1.088을 장중 소폭 하회(1.0870, -0.001)했으나 종가 기준 결정적 이탈 아님; "
"Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님. DXY ~104.06–104.38 (20개월 고점 104.53 바로 아래). "
"Fed 1월 2차 인상 확률 출처별 55–67% (DeFi Rate 55–57%·FXStreet 58.4%·CME 59% [480]·volflash 67.3% [482] 단일 출처 집계·신뢰도 낮음) — 12월 이후 경로 완화 신호; 12월 인상 확률 출처별 약 94–99% 유지; BNP Paribas 3연속 인상 전망 [480] (CME 12월 95%·1월 59%·3월 31%). "
"유로존 플래시 HICP 내일 12월 1일 10:00 UTC (Bloomberg 설문 중앙값 3.8% [481]·Reuters 컨센서스 3.9% — 출처별 3.8–3.9% 범위, 5개월 만 첫 둔화); 12월 17일 ECB 인상 확률 ~91–94.4% 유지. "
"스페인 잠정 최종 확인 수준 — PP 132·PSOE 116·Vox 52 (PP+Vox 184석, 과반 +8석; +UPN 2석 = 186석), 투표율 79.5% (Europe Elects 78.76%와 출처별 소폭 차이), 신임 의회 12월 23일 소집; 해외 거주자 우편투표는 12월 4일부터 합산 — 아직 잠정, BOE 공식 게재 전. "
"유가 장중 Brent 1월물 $96.15–$96.37 (+0.74–0.97%)·WTI $83.73–$84.20 (+0.78–1.4%) — 2% 기준 미달; 1월물 오늘 마지막 거래일, 2월물 Brent $91.33; 11월 Brent 약 -18%·WTI 약 -19%로 6월 이후 첫 월간 하락 전망. "
"호르무즈 신규 독립 확인 사건 없음 — IRGC 4척 주장도 선박 신원·화재 원인 미확인으로 미확인 유지; 신규 확인 사실: UKMTO 11월 마지막 주 해상 보안 사건 7건 (전주 4건에서 증가), Rystad 지역 원유 흐름 약 20% 감소 (11월 첫 2주 약 13mb/d vs 10월 15–16mb/d), CENTCOM 11월 26일 Palau 선적 Pacific Archer 나포·무력화 확인; 후티 고위 관료의 오만 평화 제안 전달 주장은 단독 출처로 미확인 수준. "
"Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65 불일치 유지·중앙값 4.0·249개·범위 0–9, 크롤 18:51 UTC) — 최종 통합 점수 3.4 유지. "
"주: 분포 합계 469개는 참조 468개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</li>")

NEW_REFS = [
    (480, "Bank Economist Warns Three Consecutive Interest Rate Hikes Could Begin Next Month",
     "https://themortgagepoint.com/2026/11/27/bank-economist-warns-three-consecutive-interest-rate-hikes-could-begin-next-month/"),
    (481, "Euro-Zone Inflation Is Seen Weaker for First Time in Five Months",
     "https://europeancapitalist.com/euro-zone-inflation-is-seen-weaker-for-first-time-in-five-months/"),
    (482, "Markets Fully Price Dec Hike; Jan Hike Odds at 67.3%",
     "https://volflash.com/e/ed1c008a4abdaa3c"),
]

# ---------- JSON update ----------
ms["summary"] = rep_once(ms["summary"], s0949_json_para, s0949_json_para + "\n\n" + S1049_JSON, "JSON summary append")
ms["recent_market_summary"] = ms["recent_market_summary"] + "\n\n" + R1049
for rid, title, url in NEW_REFS:
    refs.append({"reference_id": rid, "title": title, "url": url})
old_dist_note = "— 09:49 갱신에서 신규 참조 없음, 평균 3.1·중앙값 3.0 유지 (08:49 갱신에서 FXStreet Fed 1월 인상 확률 하락·OilPrice/Reuters 미국 OPEC 이탈 압박 2개 기사 추가)"
new_dist_note = "— 10:49 갱신에서 themortgagepoint BNP Paribas/CME 1월 59%·europeancapitalist Bloomberg HICP 3.8%·volflash 1월 67.3% (단일 출처 집계·신뢰도 낮음, 주의 표기) 3개 기사를 추가해 평균 3.1 유지, 중앙값 3.0 유지 (09:49 갱신에서 신규 참조 없음)"
ms["score_distribution"] = rep_once(ms["score_distribution"], "분석된 기사 수: 465개", "분석된 기사 수: 468개", "JSON dist count")
ms["score_distribution"] = rep_once(ms["score_distribution"], "3점: 350개", "3점: 353개", "JSON dist 3pt")
ms["score_distribution"] = rep_once(ms["score_distribution"], old_dist_note, new_dist_note, "JSON dist note")
ms["score_distribution"] = rep_once(ms["score_distribution"], "주: 분포 합계는 466개로 참조 465개보다 1개 많음", "주: 분포 합계는 469개로 참조 468개보다 1개 많음", "JSON dist footnote")
counts = dict((int(a), int(b)) for a, b in re.findall(r"(\d+)점: (\d+)개", ms["score_distribution"]))
total = sum(counts.values()); wsum = sum(k * v for k, v in counts.items())
print("dist counts:", counts, "total:", total, "wsum:", wsum, "avg:", round(wsum / total, 3))
assert total == 469 and wsum == 1469 and round(wsum / total, 1) == 3.1 and len(refs) == 468
with open("eurusd-report.json", "w", encoding="utf-8") as fh:
    fh.write(json.dumps(d, indent=2, ensure_ascii=False))

# ---------- HTML report update ----------
h = rep_once(h, "🕒 최종 갱신: 2026-11-30 09:49 PST (America/Los_Angeles)",
             "🕒 최종 갱신: 2026-11-30 10:49 PST (America/Los_Angeles)", "report ts")
h = rep_once(h, s0949_html, s0949_html + "\n" + S1049_HTML, "html summary append")
h = rep_once(h, r0949_p, r0949_p + "  " + R1049, "html RMS p append")
h = rep_once(h, l0949, l0949 + "\n" + LI1049, "html RMS li append")
h = rep_once(h, "분석된 기사 수: 465개", "분석된 기사 수: 468개", "html dist count")
h = rep_once(h, "3점: 350개", "3점: 353개", "html dist 3pt")
h = rep_once(h, old_dist_note, new_dist_note, "html dist note")
h = rep_once(h, "주: 분포 합계는 466개로 참조 465개보다 1개 많음", "주: 분포 합계는 469개로 참조 468개보다 1개 많음", "html dist footnote")
h = rep_once(h, "참조 기사 465개", "참조 기사 468개", "html ref header")
new_ref_lis = "".join(
    f"\n<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>"
    for rid, title, url in NEW_REFS)
h = rep_once(h, ref479_li, ref479_li + new_ref_lis, "html ref list append")
open("eurusd-report.html", "w", encoding="utf-8").write(h)

# ---------- feed.xml ----------
assert f.count("Mon, 30 Nov 2026 17:49:00 GMT") == 2, "lastBuildDate+pubDate count"
f = f.replace("Mon, 30 Nov 2026 17:49:00 GMT", "Mon, 30 Nov 2026 18:49:00 GMT")
old_snap = ("09:49 PST 재확인 — Fed 1월 확률 추가 하락·시카고 PMI 60.9 상회·Sodrak 동일 리비전 재확인, 트리거 없음: 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음. "
"EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 월요일 장중 1.0880–1.0918 범위, 최근 ~1.0885 (exchangerates.me 15:00 UTC) — 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님 — 정산가 아님; "
"Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님). DXY ~104.06–104.38 (20개월 고점 104.53 바로 아래, 월간 +2.2% 전망).")
new_snap = ("10:49 PST 재확인 — Fed 1월 확률 범위 확대·Bloomberg HICP 3.8%·Sodrak 동일 리비전 재확인, 트리거 없음: 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음. "
"EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 월요일 장중 1.0870–1.0887 범위, 최근 ~1.0883 (exchange-rates.org 18:30 UTC) — 박스권 하단 1.088을 장중 소폭 하회(1.0870, -0.001)했으나 종가 기준 결정적 이탈 아님 — 정산가 아님; "
"Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님). DXY ~104.06–104.38 (20개월 고점 104.53 바로 아래, 월간 +2.2% 전망).")
f = rep_once(f, old_snap, new_snap, "feed snapshot recheck")
f = rep_once(f, "<strong>Fed 1월 추가 인상 확률 추가 하락: 12월 인상 확률은 금요일 PCE 발표 후 97.8%로 유지되나, 1월 2차 인상 확률은 DeFi Rate 집계 기준 55–57%로 추가 하락 (FXStreet 58.4%에서 하락; 전일 65.8%·1주 전 70.4%)</strong>",
             "<strong>Fed 1월 추가 인상 확률 범위 확대: 12월 인상 확률은 금요일 PCE 발표 후 97.8%로 유지되나, 1월 2차 인상 확률은 출처별 55–67% (DeFi Rate 55–57%·FXStreet 58.4%·CME 59% [480]·volflash 67.3% [482] 단일 출처 집계·신뢰도 낮음)</strong> — 12월 이후 경로 완화 신호이나 결정 아님; BNP Paribas는 12월·1월·3월 3연속 인상 전망 [480] (CME 12월 95%·1월 59%·3월 31%)", "feed Fed")
f = rep_once(f, "Sodrak 동일 리비전 재확인 (09:52 PT, 크롤 17:52 UTC)",
             "Sodrak 동일 리비전 재확인 (10:51 PT, 크롤 18:51 UTC)", "feed Sodrak")
f = rep_once(f, "유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%, 10월 4.0%)",
             "유로존 플래시 HICP 내일 12월 1일 10:00 UTC (Bloomberg 설문 중앙값 3.8% [481]·Reuters 컨센서스 3.9% — 출처별 3.8–3.9% 범위, 10월 4.0%)", "feed HICP")
f = rep_once(f, "스페인 새 진전 없음 — 잠정 최종(PP 134·Vox 52·PSOE 116) 유지, 공식 결과(BOE 게재) 전이라 확정 아님.",
             "스페인 잠정 최종 확인 수준 — PP 132·PSOE 116·Vox 52 (PP+Vox 184석, 과반 +8석; +UPN 2석 = 186석), 투표율 79.5% (Europe Elects 78.76%와 출처별 소폭 차이), 신임 의회 12월 23일 소집; 해외 거주자 우편투표는 12월 4일부터 합산 — 아직 잠정, 공식 결과(BOE 게재) 전이라 확정 아님.", "feed Spain")
f = rep_once(f, "월요일 장중 Brent 1월물 $96.15–$96.72 (+0.74–1.3%)·WTI $83.73–$84.20 (+0.78–1.4%) — 2% 기준 미달; 1월물 오늘 마지막 거래일, 2월물 Brent $91.33.",
             "월요일 장중 Brent 1월물 $96.15–$96.37 (+0.74–0.97%)·WTI $83.73–$84.20 (+0.78–1.4%) — 2% 기준 미달; 1월물 오늘 마지막 거래일, 2월물 Brent $91.33; 11월 Brent 약 -18%·WTI 약 -19%로 6월 이후 첫 월간 하락 전망.", "feed oil")
f = rep_once(f, "호르무즈 통과량 2023년 주간 평균의 2.8% (IMF PortWatch).",
             "호르무즈 통과량 2023년 주간 평균의 2.8% (IMF PortWatch). 신규 확인 사실: UKMTO 11월 마지막 주 해상 보안 사건 7건 (전주 4건에서 증가); Rystad — 11월 첫 2주 지역 원유 흐름 약 20% 감소 (약 13mb/d vs 10월 15–16mb/d); CENTCOM, 11월 26일 Palau 선적 Pacific Archer 나포·무력화 확인 (이란 봉쇄 돌파 시도); IRGC 4척 주장도 선박 신원·화재 원인 미확인으로 미확인 유지; 후티 고위 관료의 오만 평화 제안 전달 주장은 단독 출처로 미확인 수준.", "feed Hormuz")
assert re.search(r"S&P(?!amp)", f) is None, "bare S&P in feed.xml"
open("feed.xml", "w", encoding="utf-8").write(f)

# ---------- index.html ----------
ix = rep_once(ix, "🕒 최종 갱신: 2026-11-30 09:49 PST (America/Los_Angeles)",
              "🕒 최종 갱신: 2026-11-30 10:49 PST (America/Los_Angeles)", "index ts")
ix = rep_once(ix, "(기준: 2026-11-27 금요일 종가, 09:49 PST 확인)",
              "(기준: 2026-11-27 금요일 종가, 10:49 PST 확인)", "index snapshot time")
open("index.html", "w", encoding="utf-8").write(ix)

# ---------- compare page ----------
c = rep_once(c, "🕒 최종 갱신: 2026-11-30 09:49 PST (America/Los_Angeles)",
             "🕒 최종 갱신: 2026-11-30 10:49 PST (America/Los_Angeles)", "compare ts")
old_hero = ("2026-11-30 09:49 PT — Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9, 크롤 17:52 UTC; 변경 없음) · A 평균 3.1 유지, 최종 통합 3.4 유지 · 트리거 없음 (자세한 기록은 맨 아래 변경 로그)")
new_hero = ("2026-11-30 10:49 PT — Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9, 크롤 18:51 UTC; 변경 없음) · A 평균 3.1 유지, 최종 통합 3.4 유지 · 트리거 없음 (자세한 기록은 맨 아래 변경 로그)")
c = rep_once(c, old_hero, new_hero, "compare hero")
c = rep_once(c, "09:49 실행 크롤 2026-11-30 17:52 UTC", "10:49 실행 크롤 2026-11-30 18:51 UTC", "compare report-date row")
c = rep_once(c, "(09:49 동일 리비전 재확인, 크롤 17:52 UTC; 07:49 새 리비전 확인",
              "(10:49 동일 리비전 재확인, 크롤 18:51 UTC; 07:49 새 리비전 확인", "compare score row")
c = rep_once(c, "09:49 동일 리비전 재확인 (크롤 17:52 UTC), 변경 없음",
              "10:49 동일 리비전 재확인 (크롤 18:51 UTC), 변경 없음", "compare method memo")
c = rep_once(c, "(09:49 동일 리비전 재확인 — Fed 1월 추가 인상 64% 서술은 DeFi Rate 집계 기준 55–57%로 추가 하락해 시점 낙후 심화 (FXStreet 58.4%에서 하락); 미국 OPEC 이탈 압박(Reuters)은 Sodrak OPEC+ 서술에 미반영)",
              "(10:49 동일 리비전 재확인 — Fed 1월 추가 인상 64% 서술은 출처별 55–67% 범위 (DeFi Rate 55–57%·FXStreet 58.4%·CME 59%·volflash 67.3% 단일 집계) 대비 시점 낙후 심화; 미국 OPEC 이탈 압박(Reuters)은 Sodrak OPEC+ 서술에 미반영)", "compare Fed critique")
alert = ('<div class="alert"><strong>10:49 PST 갱신 — 트리거 없음 (수동 복구):</strong> 10:49 실행은 exec-risk 차단(10번째, 09:49에 이어 연속)으로 워커의 git 작업이 미수행돼 본 실행에서 수동 복구로 5개 파일 일괄 갱신·검증·푸시함 '
'(뉴스 검색·가격 확인·Sodrak 확인은 워커가 정상 수행, daily memory에 기록). Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65 불일치 유지·중앙값 4.0·249개·범위 0–9, 크롤 18:51 UTC, 첫 시도 성공) — 최종 통합 점수 3.4 유지. '
'신규 참조 3건 추가 (참조 465개 → 468개, 평균 3.1·중앙값 3.0 유지): BNP Paribas 3연속 인상 전망·CME 1월 59% [480] · Bloomberg HICP 설문 중앙값 3.8% [481] · volflash 1월 67.3% [482] (단일 출처 집계·신뢰도 낮음, 주의 표기). '
'Fed 1월 확률은 출처별 55–67% 범위로 확대; 유로존 HICP는 Bloomberg 3.8% vs Reuters 3.9% (출처별 3.8–3.9% 범위) — Sodrak의 \'3.8% 둔화\' 확정 서술은 여전히 발표 전 오류이나, 수치 자체는 Bloomberg 설문 중앙값과 일치하게 됨. '
'EUR/USD 월요일 장중 1.0870–1.0887 (최근 ~1.0883) — 박스권 하단 1.088을 장중 소폭 하회했으나 종가 기준 결정적 이탈 아님; 스페인 잠정 최종 확인 수준 (PP 132·PSOE 116·Vox 52, 투표율 79.5% vs 78.76% 출처 차이); 호르무즈 신규 확인 사실 (UKMTO 주간 사건 7건·Rystad 원유 흐름 약 20% 감소·CENTCOM Pacific Archer 나포 확인).</div>\n')
anchor = "<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>"
assert c.count(anchor) == 1, "log anchor"
c = c.replace(anchor, alert + anchor, 1)
open("eurusd-compare.html", "w", encoding="utf-8").write(c)
print("ALL EDITS DONE")
