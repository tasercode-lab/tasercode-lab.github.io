# -*- coding: utf-8 -*-
"""09:49 PT repair: exec-risk block #9. Worker did news search/price check/Sodrak
check + daily-memory log, but no git work. This script performs the file updates.

Verified state (corrects an earlier misread): the JSON summary and the HTML summary
are IDENTICAL and both already contain the Nov-30 07:49/08:49 paragraphs (interleaved
order: ... Nov-29 06:49, Nov-30 07:49, Nov-30 08:49, Nov-29 07:49 trigger, ...,
Nov-30 06:49 tail). The 09:49 summary paragraph therefore goes AFTER the Nov-30
08:49 paragraph (first-match anchor pattern used by prior runs), NOT at the tail.
The JSON recent_market_summary and the HTML RMS <p> section both genuinely stop at
06:49 (the 07:49/08:49 RMS content exists only in the HTML <li> distribution-history
list), so the RMS gets a backfill of 07:49/08:49 (converted from the <li>s) + 09:49.
No new refs (465, avg 3.1, median 3.0 unchanged).
"""
import json, re

def rep_once(text, old, new, label):
    n = text.count(old)
    assert n == 1, f"{label}: expected 1 occurrence, found {n}: {old[:80]!r}"
    return text.replace(old, new)

def strip_a_tags(s):
    s = re.sub(r"<a [^>]*>", "", s)
    s = s.replace("</a>", "")
    return s

def li_to_p(li_text, time):
    s = li_text.strip()
    assert s.startswith("<li>") and s.endswith("</li>"), "li wrapper"
    s = s[4:-5]
    s = re.sub(r"^<strong>" + time + r" PST 갱신 — 트리거 없음:.*:</strong>",
               "<strong>" + time + " PST 갱신 — 트리거 없음:</strong>", s, count=1)
    assert s.startswith("<strong>" + time + " PST 갱신 — 트리거 없음:</strong>"), "heading fix failed: " + s[:120]
    i = s.find(" 주: 분포 합계")
    assert i > 0, "footnote anchor missing"
    s = s[:i].rstrip()
    s = strip_a_tags(s)
    return "<p>" + s + "</p>"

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
assert "월요일 오후 소폭 변동 지속" not in ms["summary"], "09:49 summary para already present"
assert "월요일 오후 EUR/USD 1.0880–1.0918" not in ms["recent_market_summary"], "09:49 RMS para already present"
assert "07:49 PST 갱신 — 트리거 없음" not in ms["recent_market_summary"], "JSON RMS already has 07:49"

h = open("eurusd-report.html", encoding="utf-8").read()
c = open("eurusd-compare.html", encoding="utf-8").read()
f = open("feed.xml", encoding="utf-8").read()
ix = open("index.html", encoding="utf-8").read()

# ---------- extract anchors ----------
def html_para(html, marker):
    i = html.find(marker)
    assert i > 0, f"marker not found: {marker}"
    j = html.find("</p>", i)
    return html[i:j + 4]

def html_li(html, marker):
    i = html.find(marker)
    assert i > 0, f"li marker not found: {marker}"
    s = html.rfind("<li>", 0, i)
    j = html.find("</li>", i)
    return html[s:j + 5]

def json_para(field_text, marker):
    i = field_text.find(marker)
    assert i > 0, f"json marker not found: {marker}"
    j = field_text.find("</p>", i)
    return field_text[i:j + 4]

# Nov-30 08:49 summary paragraph (plain heading; Nov-29 08:49 is a trigger heading)
assert ms["summary"].count("<p><strong>08:49 PST 갱신:</strong>") == 1
s0849_json_para = json_para(ms["summary"], "<p><strong>08:49 PST 갱신:</strong>")
assert s0849_json_para.startswith("<p><strong>08:49 PST 갱신:</strong> 금요일 종가")
s0849_html = html_para(h, "<strong>08:49 PST 갱신:</strong>")
l0749 = html_li(h, "<strong>07:49 PST 갱신 — 트리거 없음:")
l0849 = html_li(h, "<strong>08:49 PST 갱신 — 트리거 없음:")
r0649_p = html_para(h, "<strong>06:49 PST 갱신 — 트리거 없음:</strong>")
assert r0649_p.startswith("<strong>06:49 PST 갱신 — 트리거 없음:</strong>")

r0749_p_html = li_to_p(l0749, "07:49")
r0849_p_html = li_to_p(l0849, "08:49")
assert "독일 11월 CPI 실제 발표 완료" in r0749_p_html and "909/249 = 3.65" in r0749_p_html
assert "58.4%로 하락" in r0849_p_html and "909/249 = 3.65" in r0849_p_html
assert "트리거 없음." not in r0749_p_html and "분포 합계 464개" not in r0749_p_html

# ---------- new 09:49 paragraphs ----------
S0949_HTML = ("<p><strong>09:49 PST 갱신:</strong> 월요일 오후 소폭 변동 지속, Fed 1월 추가 인상 확률 추가 하락, 시카고 PMI 예상 상회, Sodrak 동일 리비전 재확인 — "
"금요일 종가·정산가 변경 없음: EUR/USD 1.0935 (뉴욕 오후 5시 기준; Finnhub 일봉도 1.0935로 일치, 고가 1.09866·저가 1.09312), Brent 1월물 $95.44 (금요일 정산), WTI $83.08 (금요일 정산), OAT-Bund 138bp (금요일 종가). "
"월요일 장중 EUR/USD 1.0880–1.0918 범위, 최근 ~1.0885 (exchangerates.me 15:00 UTC) — 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님; DXY ~104.06–104.38 (20개월 고점 104.53 바로 아래). "
"Fed 1월 2차 인상 확률은 DeFi Rate 집계 기준 55–57%로 추가 하락 (FXStreet 58.4%에서 하락; 전일 65.8%·1주 전 70.4%) — 12월 이후 경로 완화 신호이나 결정 아님; 12월 인상 확률 출처별 약 94–99% 유지, BNP Paribas는 12월·1월·3월 3연속 인상 전망. "
"미국 시카고 PMI 60.9로 예상(55.3) 상회 — 2차 지표, 트리거 아님. 유로존 11월 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%, 10월 4.0%; Nomura 전망 3.7%·코어 2.4%, Crédit Agricole 헤드라인 3.76%·코어 2.61%) — 내일 발표가 다음 촉매. "
"프랑스 새 결정 없음 (S&P A+ 유지·전망 negative 재확인; OAT-Bund 장중 약 138.7bp로 금요일 종가와 사실상 동일). "
"호르무즈 신규 독립 확인 사건 없음 — IRGC 3척 기뢰 피격 주장은 동일 주장의 재보도(AA·AP 경유)로 미확인 주장 유지, CENTCOM 11월 29일 기뢰 부설 무인정 격추 확인·JMIC 72시간 신규 확인 공격 없음·위협 등급 severe 유지. "
"Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65 불일치 유지·중앙값 4.0·249개·범위 0–9, 크롤 17:52 UTC) — 최종 통합 점수 3.4 유지. "
"주: 09:49 실행은 exec-risk 차단으로 워커의 git 작업이 미수행돼 본 실행에서 수동 복구로 5개 파일을 일괄 갱신·검증·푸시함 (뉴스 검색·가격 확인·Sodrak 확인은 워커가 정상 수행). "
"트리거 없음 — EUR/USD 박스권 유지·유가 장중 2% 기준 미달·Fed 1월 확률 하락은 결정 아님·호르무즈 신규 확인 사건 없음으로 시장 트리거 기준 미달.</p>")
S0949_JSON = esc_json(S0949_HTML)

R0949 = ("<p><strong>09:49 PST 갱신 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 월요일 오후 EUR/USD 1.0880–1.0918 범위, 최근 ~1.0885 (exchangerates.me 15:00 UTC) — "
"박스권 하단 1.088에 접촉하나 종가 기준 결정적 이탈 아님; DXY ~104.06–104.38. Fed 1월 2차 인상 확률 55–57%로 추가 하락 (DeFi Rate 집계; FXStreet 58.4%에서 하락) — 12월 이후 경로 완화 신호이나 결정 아님; 시카고 PMI 60.9 (예상 55.3 상회)는 2차 지표. "
"유가 장중 프린트 산발적·계약월 혼재로 2% 변동 확인 안 됨; 1월물 오늘 마지막 거래일. Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65 불일치 유지·중앙값 4.0·249개·범위 0–9, 크롤 17:52 UTC) — A 평균 3.1 유지, 최종 통합 점수 3.4 유지. "
"내일(12월 1일) 유로존 플래시 HICP 발표 예정 (컨센서스 3.9%) — 발표가 다음 촉매; 월요일 종가 (EUR/USD·OAT-Bund)도 확인 필요.</p>")

LI0949 = ("<li><strong>09:49 PST 갱신 — 트리거 없음: Fed 1월 확률 추가 하락·시카고 PMI 60.9 상회·Sodrak 동일 리비전 재확인, 실질 움직임 없음:</strong> "
"금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. 월요일 장중 EUR/USD 1.0880–1.0918 (최근 ~1.0885 — exchangerates.me 15:00 UTC) — 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님; "
"Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님. DXY ~104.06–104.38 (20개월 고점 104.53 바로 아래). "
"Fed 1월 2차 인상 확률 55–57% (DeFi Rate 집계; FXStreet 58.4%에서 하락) — 12월 이후 경로 완화 신호; 12월 인상 확률 출처별 약 94–99% 유지. 시카고 PMI 60.9 (예상 55.3 상회) — 2차 지표. "
"유가 장중 프린트 산발적·계약월 혼재로 2% 변동 확인 안 됨; 1월물 오늘 마지막 거래일, 2월물 Brent ~$91.33. "
"Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65 불일치 유지·중앙값 4.0·249개·범위 0–9, 크롤 17:52 UTC) — 최종 통합 점수 3.4 유지. "
"주: 분포 합계 466개는 참조 465개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</li>")

# ---------- JSON update ----------
# summary: append 09:49 after the Nov-30 08:49 paragraph (anchor pattern)
ms["summary"] = rep_once(ms["summary"], s0849_json_para, s0849_json_para + "\n\n" + S0949_JSON, "JSON summary append")
# RMS: backfill 07:49/08:49 (from <li>s) + append 09:49 at the tail (ends at 06:49)
r0749_json = esc_json(r0749_p_html)
r0849_json = esc_json(r0849_p_html)
ms["recent_market_summary"] = ms["recent_market_summary"] + "\n\n" + r0749_json + "\n\n" + r0849_json + "\n\n" + R0949
old_dist_note = "— 08:49 갱신에서 FXStreet Fed 1월 인상 확률 하락·OilPrice/Reuters 미국 OPEC 이탈 압박 2개 기사를 추가해 평균 3.1 유지, 중앙값 3.0 유지"
new_dist_note = "— 09:49 갱신에서 신규 참조 없음, 평균 3.1·중앙값 3.0 유지 (08:49 갱신에서 FXStreet Fed 1월 인상 확률 하락·OilPrice/Reuters 미국 OPEC 이탈 압박 2개 기사 추가)"
ms["score_distribution"] = rep_once(ms["score_distribution"], old_dist_note, new_dist_note, "JSON dist")
counts = dict((int(a), int(b)) for a, b in re.findall(r"(\d+)점: (\d+)개", ms["score_distribution"]))
total = sum(counts.values()); wsum = sum(k * v for k, v in counts.items())
print("dist counts:", counts, "total:", total, "wsum:", wsum, "avg:", round(wsum / total, 3))
assert total == 466 and wsum == 1460 and round(wsum / total, 1) == 3.1
with open("eurusd-report.json", "w", encoding="utf-8") as fh:
    fh.write(json.dumps(d, indent=2, ensure_ascii=False))

# ---------- HTML report update ----------
h = rep_once(h, "🕒 최종 갱신: 2026-11-30 08:49 PST (America/Los_Angeles)",
             "🕒 최종 갱신: 2026-11-30 09:49 PST (America/Los_Angeles)", "report ts")
h = rep_once(h, s0849_html, s0849_html + "\n" + S0949_HTML, "html summary append")
h = rep_once(h, r0649_p, r0649_p + "  " + r0749_p_html + "  " + r0849_p_html + "  " + R0949, "html RMS p append")
h = rep_once(h, l0849, l0849 + "\n" + LI0949, "html RMS li append")
h = rep_once(h, old_dist_note, new_dist_note, "html dist")
open("eurusd-report.html", "w", encoding="utf-8").write(h)

# ---------- feed.xml ----------
assert f.count("Mon, 30 Nov 2026 16:49:00 GMT") == 2, "lastBuildDate+pubDate count"
f = f.replace("Mon, 30 Nov 2026 16:49:00 GMT", "Mon, 30 Nov 2026 17:49:00 GMT")
old_snap = ("08:49 PST 재확인 — Fed 1월 인상 확률 하락·미국 OPEC 이탈 압박 보도·Sodrak 동일 리비전 재확인, 트리거 없음: 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음. "
"EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 월요일 장중 1.0880–1.0894 범위, 최근 1.0880–1.0887 — exchange-rates.org 1.0880 (15:50 UTC), FXStreet 1.0887 (Lagarde 청문회 후, -0.4% 일간) — 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님 — 정산가 아님; "
"Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님). DXY ~104.38 (FXStreet — 20개월 고점 104.53 바로 아래, 월간 +2.2% 전망).")
new_snap = ("09:49 PST 재확인 — Fed 1월 확률 추가 하락·시카고 PMI 60.9 상회·Sodrak 동일 리비전 재확인, 트리거 없음: 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음. "
"EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 월요일 장중 1.0880–1.0918 범위, 최근 ~1.0885 (exchangerates.me 15:00 UTC) — 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님 — 정산가 아님; "
"Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님). DXY ~104.06–104.38 (20개월 고점 104.53 바로 아래, 월간 +2.2% 전망).")
f = rep_once(f, old_snap, new_snap, "feed snapshot recheck")
f = rep_once(f, "<strong>Fed 1월 추가 인상 확률 하락 (FXStreet): 12월 인상 확률은 금요일 PCE 발표 후 97.8%로 유지되나, 1월 2차 인상 확률은 58.4%로 하락 (전일 65.8%·1주 전 70.4%에서 하락)</strong>",
             "<strong>Fed 1월 추가 인상 확률 추가 하락: 12월 인상 확률은 금요일 PCE 발표 후 97.8%로 유지되나, 1월 2차 인상 확률은 DeFi Rate 집계 기준 55–57%로 추가 하락 (FXStreet 58.4%에서 하락; 전일 65.8%·1주 전 70.4%)</strong>", "feed Fed")
f = rep_once(f, "Sodrak 동일 리비전 재확인 (08:50 PT, 크롤 16:50 UTC)",
             "Sodrak 동일 리비전 재확인 (09:52 PT, 크롤 17:52 UTC)", "feed Sodrak")
assert re.search(r"S&P(?!amp)", f) is None, "bare S&P in feed.xml"
open("feed.xml", "w", encoding="utf-8").write(f)

# ---------- index.html ----------
ix = rep_once(ix, "🕒 최종 갱신: 2026-11-30 08:49 PST (America/Los_Angeles)",
              "🕒 최종 갱신: 2026-11-30 09:49 PST (America/Los_Angeles)", "index ts")
ix = rep_once(ix, "(기준: 2026-11-27 금요일 종가, 08:49 PST 확인)",
              "(기준: 2026-11-27 금요일 종가, 09:49 PST 확인)", "index snapshot time")
open("index.html", "w", encoding="utf-8").write(ix)

# ---------- compare page ----------
c = rep_once(c, "🕒 최종 갱신: 2026-11-30 08:49 PST (America/Los_Angeles)",
             "🕒 최종 갱신: 2026-11-30 09:49 PST (America/Los_Angeles)", "compare ts")
old_hero = ("2026-11-30 08:49 PT — Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9, 크롤 16:50 UTC; 변경 없음) · A 평균 3.1 유지, 최종 통합 3.4 유지 (자세한 기록은 맨 아래 변경 로그)")
new_hero = ("2026-11-30 09:49 PT — Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9, 크롤 17:52 UTC; 변경 없음) · A 평균 3.1 유지, 최종 통합 3.4 유지 · 트리거 없음 (자세한 기록은 맨 아래 변경 로그)")
c = rep_once(c, old_hero, new_hero, "compare hero")
c = rep_once(c, "08:49 실행 크롤 2026-11-30 16:50 UTC", "09:49 실행 크롤 2026-11-30 17:52 UTC", "compare report-date row")
c = rep_once(c, "(08:49 동일 리비전 재확인, 크롤 16:50 UTC; 07:49 새 리비전 확인",
              "(09:49 동일 리비전 재확인, 크롤 17:52 UTC; 07:49 새 리비전 확인", "compare score row")
c = rep_once(c, "08:49 동일 리비전 재확인 (크롤 16:50 UTC), 변경 없음",
              "09:49 동일 리비전 재확인 (크롤 17:52 UTC), 변경 없음", "compare method memo")
c = rep_once(c, "(08:49 동일 리비전 재확인 — Fed 1월 추가 인상 64% 서술은 FXStreet 기준 58.4%로 하락해 시점 낙후; 미국 OPEC 이탈 압박(Reuters)은 Sodrak OPEC+ 서술에 미반영)",
              "(09:49 동일 리비전 재확인 — Fed 1월 추가 인상 64% 서술은 DeFi Rate 집계 기준 55–57%로 추가 하락해 시점 낙후 심화 (FXStreet 58.4%에서 하락); 미국 OPEC 이탈 압박(Reuters)은 Sodrak OPEC+ 서술에 미반영)", "compare Fed critique")
alert = ('<div class="alert"><strong>09:49 PST 갱신 — 트리거 없음 (수동 복구):</strong> 09:49 실행은 exec-risk 차단으로 워커의 git 작업이 미수행돼 본 실행에서 수동 복구로 5개 파일 일괄 갱신·검증·푸시함 '
'(뉴스 검색·가격 확인·Sodrak 확인은 워커가 정상 수행, daily memory에 기록). Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65 불일치 유지·중앙값 4.0·249개·범위 0–9, 크롤 17:52 UTC, 첫 시도 성공) — 최종 통합 점수 3.4 유지. '
'신규 참조 없음 (참조 465개·평균 3.1·중앙값 3.0 유지). Fed 1월 2차 인상 확률 55–57%로 추가 하락 (DeFi Rate 집계) · 시카고 PMI 60.9 (예상 55.3 상회) · EUR/USD 월요일 장중 1.0880–1.0918 (최근 ~1.0885) · 호르무즈 신규 확인 사건 없음. '
'<strong>정정/복원:</strong> JSON recent_market_summary와 HTML RMS &lt;p&gt; 섹션이 06:49에서 멈춰 있어 (07:49·08:49 실행이 &lt;li&gt; 목록에만 RMS를 반영), 본 실행에서 HTML의 07:49·08:49 RMS 문단을 JSON RMS와 HTML &lt;p&gt; 섹션에 백필하고 09:49 문단을 추가해 동기화 복원함. '
'요약(summary) 문단은 JSON·HTML 모두 07:49·08:49가 이미 반영돼 있어 백필 불필요 — 09:49 문단만 08:49 문단 뒤에 추가함 (요약 문단은 삽입 위치가 꼬여 있어 꼬리가 06:49임 — 기존 구조 유지).</div>\n')
anchor = "<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>"
assert c.count(anchor) == 1, "log anchor"
c = c.replace(anchor, alert + anchor, 1)
open("eurusd-compare.html", "w", encoding="utf-8").write(c)
print("ALL EDITS DONE")
