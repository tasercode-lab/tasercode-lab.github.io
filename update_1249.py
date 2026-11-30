# -*- coding: utf-8 -*-
"""Hourly update 2026-11-29 12:49 PST. Pattern follows update_1149.py.
New material since 11:49:
- TRIGGER: Spain PROVISIONAL results (not exit poll anymore) - 43% counted
  (21:47 CET, elconstitucional, Interior Ministry provisional): PP 133, PSOE 119,
  Vox 49 -> PP+Vox 182 vs 176 majority, PP+Vox+UPN 184. Poliwave 26.3% counted
  (21:32 CET): PP 133, PSOE 115, Vox 48 -> 181. Confirms exit-poll direction
  (RTVE/Sigma Dos PP 131-136, Vox 44-48, total 175-184; TVE PP 129-134).
  zarknews '97.6% counted, PP+Vox 191-197' now REFUTED by the actual count
  (182 at 43%) - judged false, exclusion maintained. next-edition 'PP fell
  short of majority, Vox kingmaker' - CORRECT for PP alone (133 < 176); the
  11:49 'contradiction' note conflated PP-alone with the PP+Vox bloc - CORRECTED
  (compare correction table + log). depor 20.26% snapshot (PP 128/PSOE 113/Vox 47)
  superseded by 43% - excluded. Official results from 23:00 UTC (PT 15:00).
  Turnout 68.1% at 18:00 (record).
- EUR/USD: Finnhub daily candle 2026-11-27 close 1.0935 re-confirmed.
  Weekend indicative 1.0932-1.0948 - swiftedge perp 1.0945 (17:19 UTC, range
  1.0932-1.0947); weekendmarkets perp 1.0944 (17:50 UTC); ucapital 1.0940;
  economies.com 1.0933 (10:30 UTC); arincen 1.09470; ccvia 1.093 (17:17 UTC);
  naif 1.0939. Not settlement.
- Fed: blackout Nov 28-Dec 10 confirmed. Dec hike ~94-99% maintained (CME Nov 27
  close 98.4%; ceoeconomy: futures fully priced for ~2 weeks, Jan +50bp 64%,
  ~71bp by mid-2027, third 2027 hike odds down to 1 in 3; CME FedWatch 97.4%
  Nov 27, 98% Nov 26; Webull/meridian futures-implied 100% noted separately).
  Odaily 88-90% still excluded. NFP Dec 4 last major data before decision.
- ECB: no new decision. OIS 94.4% unchanged; risingstarstocks: French HICP 3.2%,
  OAT/Bund ~150bp (Nov 26), ECB hike expectations not lifting the euro.
  Flash HICP Dec 1 (consensus 3.9%).
- France: no new decision. S&P A+ maintained, outlook negative (not a downgrade);
  weex [334]/Talay [340] already refs. PLF Senate vote 12-09.
- OPEC+ follow-ups (same concluded meeting, no new decision): tradersagency
  (official OPEC communique) - MSC assessment endorsed as reference for 2027
  baselines, further consultations by end-March 2027, quota decision at 43rd
  meeting June 6, 2027 (or earlier); Q1 freeze confirmed by delegates.
  kivorent/forexrev/bworldonline same communique - excluded. ainvest [323]/
  financefeeds [322] already refs.
- Hormuz: no new independent confirmation; same IRGC 2-tanker claim spreading.
  Already refs cover the core: devdiscourse Tasnim/Reuters [302], jfeed [330],
  newsoneusa [347], thenewswire [292] (Houthi 5 attacks + coalition response +
  26 killed), apprised.news [279] (Starlink report + Riyadh intercept claim).
  NEW ref this hour: thefreedompress (IANS/Xinhua wire version of the IRGC
  statement - Irani 'Strait will remain closed' quote + Sirik fishing-boat
  US drone claim, 2 injured 1 missing). thefreedompress/hathalyoum/cumhuriyet/
  auranews same statement - excluded (auranews already [272]); apprised.news
  aggregator and hit.tv (AI author) excluded as new refs.
- Sodrak: browser.open first try success (12:52 PT, crawl 20:52 UTC) -
  SAME revision as 08:49, no change (avg 4.8, median 5.0, 30 articles,
  distribution 5pt 28 / 2pt 2 = 144/30 = 4.8 verified; refs shown 29).
  NEW finding: header says max 10 but distribution has 10pt 0 (6-10pt all 0,
  max is 5pt) - internal contradiction, recorded in critique + log.
  Final integrated score 4.0 unchanged.
New refs 349-354 (6 refs; devdiscourse/jfeed/thenewswire/apprised already refs).
Distribution: 2pt 35, 3pt 238, 4pt 45, 5pt 16, 6pt 7, 7pt 2 = 343 (refs 342,
+1 carryover). Sum 1100, 1100/343 = 3.2064 -> 3.2; median position 172 -> 3pt.
Avg 3.2, median 3.0 maintained."""
import json
def rep(s, old, new, cnt=1, name=''):
    n = s.count(old)
    assert n == cnt, f'{name}: expected {cnt} of {old[:70]!r}, got {n}'
    return s.replace(old, new)

# ---------- JSON ----------
d = json.load(open('eurusd-report.json', encoding='utf-8'))
c = d[0]['report_content']
m = c['market_sentiment_analysis']
refs = c['reference_articles']
assert len(refs) == 336 and refs[-1]['reference_id'] == 348, (len(refs), refs[-1]['reference_id'])
urls = {r['url'] for r in refs}
new_refs = [
    (349, 'Spain election results LIVE: PP holds 133 seats with 43% counted, PP and Vox total 182 (elconstitucional — 내무부 잠정 집계 43% 개표: PP 133석·PSOE 119석·Vox 49석, PP+Vox 182석으로 과반 176석 확보, PP+Vox+UPN 184석; 36.15% 기준 PP 133·PSOE 119·Vox 49, 합계 182석)',
     'https://www.elconstitucional.es/en/spain-general-election-2026-results-live-29n-vote-count-today_98_126.html', 3),
    (350, 'Spain Election Results 2026: PP 133, PSOE 115, VOX 48 (Poliwave — 26.3% 개표 기준 잠정 결과: PP 133석·PSOE 115석·Vox 48석, PP+Vox 181석으로 과반 176석 확보; 득표율 PP 31.3%·PSOE 30.1%·Vox 14.9%)',
     'https://www.poliwave.com/es/live/general-election-2026', 3),
    (351, 'OPEC+ Defers 2027 Oil Quota Decision to June After Reports Signaled Unchanged Targets (Traders Agency — OPEC 공식 성명: MSC 평가를 2027년 생산 기준 참고자료로 승인, 추가 협의를 2027년 3월 말까지 마무리, 신규 쿼터 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점); Q1 목표 동결은 대의원 확인)',
     'https://tradersagency.com/blog/opec-defers-2027-oil-quota-decision-to-june-after-reports-signaled-unchanged-targets', 3),
    (352, "Iran's IRGC says two 'violating' oil tankers exploded after hitting mines in Hormuz Strait (The Freedom Press — IANS/Xinhua: IRGC 해군 성명 — 일요일 새벽 유조선 2척 기뢰 피격·화재, 200만 배럴 이상 적재 초대형 유조선 Khasab 북쪽 피격, 두 번째 유조선은 해협 동쪽에서 화재; Irani 해군사령관 '호르무즈는 조건 충족 전까지 폐쇄 유지' 발언; 미 드론의 Sirik 어선 피격 주장 (2명 부상·1명 실종) 포함 — 모두 미확인 주장)",
     'https://thefreedompress.in/irans-irgc-says-two-violating-oil-tankers-exploded-after-hitting-mines-in-hormuz-strait/', 2),
    (353, 'Treasury yields climb ahead of jobs report as markets fully price December Fed rate increase (CEO Economy — 선물은 12월 인상을 사실상 완전 반영 (약 2주간 지속), 1월 27일까지 누적 +50bp 확률 64%, 2027년 중반까지 약 71bp 인상 반영, 2027년 3번째 인상 확률은 3분의 1로 후퇴; FOMC 블랙아웃 11월 28일–12월 10일)',
     'https://ceoeconomy.com/article/treasury-yields-fed-december-hike-priced-blackout-williams', 3),
    (354, 'The ECB Is About to Hike, and the Euro Is Not Listening (Rising Star Stocks — 프랑스 플래시 HICP 3.2% 둔화, OAT/Bund 약 150bp (11월 26일 기준, OAT ~4.75%·Bund ~3.25%), ECB 인상 기대에도 유로 상승 못 함 — 유로 약세)',
     'https://www.risingstarstocks.com/2026/11/29/the-ecb-is-about-to-hike-and-the-euro-is-not-listening/', 3),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 342

OLD_DIST_START = '분석된 기사 수: 336개'
assert m['score_distribution'].startswith(OLD_DIST_START), 'dist head mismatch'
assert '2점: 34개, 3점: 233개' in m['score_distribution'], 'dist counts mismatch'
NEW_DIST = ('분석된 기사 수: 342개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 35개, 3점: 238개, 4점: 45개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '12:49 갱신에서 elconstitucional 스페인 잠정 결과(43% 개표)·poliwave 스페인 잠정 결과(26.3% 개표)·tradersagency OPEC+ 공식 성명·thefreedompress 호르무즈 IRGC 성명(IANS/Xinhua)·ceoeconomy Fed 완전 반영·risingstarstocks ECB 인상과 유로 약세 6개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 (depor 20.26% 개표 스냅샷은 43% 기준에 superseded돼 제외; next-edition PP 과반 미달은 PP 단독 기준으로는 정확 — elconstitucional·poliwave가 개표 수치 커버; devdiscourse 호르무즈 Tasnim [302]·jfeed [330]·thenewswire 후티 5건 주장 [292]·apprised.news [279]는 이미 참조라 제외; thefreedompress·hathalyoum·cumhuriyet·auranews 호르무즈 보도는 동일 IRGC 성명이라 제외 (auranews 이미 [272]); kivorent·forexrev·bworldonline OPEC+ 보도는 tradersagency와 동일 공식 성명이라 제외; webull·meridian의 선물 내재 100% 판독은 ceoeconomy와 동일 가격 반영이라 제외; weex 프랑스 스프레드는 이미 참조 [334]; ucapital·economies.com·arincen·ccvia·naif 주말 indicative는 swiftedge [135]가 이미 참조라 제외; '
    '주: 분포 합계는 343개로 참조 342개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
m['score_distribution'] = NEW_DIST
m['average_score'] = 3.2
m['median_score'] = 3.0
# check: 2*35+3*238+4*45+5*16+6*7+7*2 = 1100; 1100/343 = 3.2064 -> 3.2; median position 172 -> 3점

SUM_PARA = ("<p><strong>12:49 PST 트리거 — 스페인 잠정 결과: PP+Vox 181–182석 과반 (잠정, 확정 아님); Sodrak 동일 리비전 재확인, 최종 통합 점수 4.0 유지:</strong> 금요일 종가·정산가 변경 없음, 주말 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉 2026-11-27 종가 1.0935 재확인, 고가 1.09866·저가 1.09312, 전일 종가 1.09692, -0.31%; 주말 indicative 1.0932–1.0948 — swiftedge perp 1.0945 (17:19 UTC, 범위 1.0932–1.0947, +0.08%) "
    "<a href='https://swiftedge.uk/eurusd/today' target='_blank'>[135]</a>, weekendmarkets Hyperliquid perp 1.0944 (17:50 UTC, 갭 +0.06% vs 종가 1.0937) "
    "<a href='https://weekendmarkets.site/weekend-forex/' target='_blank'>[342]</a>, ucapital 1.0940 "
    "<a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>, economies.com 1.0933 (11월 29일 10:30 UTC), arincen 1.09470, ccvia 1.093 (17:17 UTC), naif 1.0939 — 정산가 아님; weekendmarkets의 종가 표기 1.0937은 제공자 차이로 기준값 1.0935 유지). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53) 유지. "
    "Brent 1월물 정산 $95.44·WTI $83.08 유지 — 주말 WTI perp $83.42 (+0.21%, 19:05 UTC)·Brent perp $90.76 (+0.07%, 2월물) "
    "<a href='https://weekendmarkets.site/weekend-oil-price/' target='_blank'>[343]</a>, energyreader 주말 Brent $95.27 (09:45 UTC 스냅샷 — 정산가 아님); financefeeds 기준 레벨: 상단 $98.06·하단 $92.57 "
    "<a href='https://financefeeds.com/brent-crude-oil-price-95-44-sunday-opec-plus-set-to-hold-q1-2027-output-bull-98-bear-92-57/' target='_blank'>[322]</a>. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; ceoeconomy: 선물은 12월 인상을 사실상 완전 반영(약 2주간 지속), 1월 27일까지 누적 +50bp 확률 64%, 2027년 중반까지 약 71bp 인상 반영, 2027년 3번째 인상 확률은 3분의 1로 후퇴 "
    "<a href='https://ceoeconomy.com/article/treasury-yields-fed-december-hike-priced-blackout-williams' target='_blank'>[353]</a>; CME FedWatch 11월 27일 97.4%·11월 26일 98%; Webull·meridian의 선물 내재 100% 판독은 단일 방법론으로 별도 표기; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌해 제외 유지), FOMC 블랙아웃 11월 28일–12월 10일 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%; risingstarstocks: 프랑스 HICP 3.2% 둔화에도 ECB 인상 기대가 유로를 끌어올리지 못함, OAT/Bund 약 150bp (11월 26일 기준) "
    "<a href='https://www.risingstarstocks.com/2026/11/29/the-ecb-is-about-to-hike-and-the-euro-is-not-listening/' target='_blank'>[354]</a>). 프랑스: 새 결정 없음 — S&P A+ 유지·전망 negative 재확인 (강등 아님); weex [334]·Talay [340] 이미 참조; PLF 상원 표결 12-09 예정. "
    "<strong>스페인 잠정 결과 (트리거):</strong> 43% 개표(21:47 CET, 내무부 잠정 집계) — PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위, PP+Vox+UPN 184석 "
    "<a href='https://www.elconstitucional.es/en/spain-general-election-2026-results-live-29n-vote-count-today_98_126.html' target='_blank'>[349]</a>; Poliwave 26.3% 개표(21:32 CET) 기준 PP 133·PSOE 115·Vox 48, 합계 181석 "
    "<a href='https://www.poliwave.com/es/live/general-election-2026' target='_blank'>[350]</a> — 출구조사(RTVE/Sigma Dos PP 131–136·Vox 44–48·합계 175–184, TVE PP 129–134) 방향과 일치하나 잠정 결과로 확정 아님. zarknews의 '97.6% 개표, PP+Vox 191–197석' 주장은 잠정 개표(43% 기준 182석)와 충돌해 오보로 판정 — 제외 유지. next-edition의 'PP 과반 미달·Vox 킹메이커'는 PP 단독(133석) 기준으로는 정확 — 11:49의 '모순' 판정은 PP 단독과 PP+Vox 블록을 혼동한 것으로 정정. depor 20.26% 개표 스냅샷(PP 128·PSOE 113·Vox 47)은 43% 기준에 superseded돼 제외. 공식 결과 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 후속 보도 — tradersagency (OPEC 공식 성명): MSC 평가를 2027년 생산 기준의 참고자료로 승인, 일부 국가의 추가 협의를 2027년 3월 말까지 마무리, 신규 쿼터 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점) "
    "<a href='https://tradersagency.com/blog/opec-defers-2027-oil-quota-decision-to-june-after-reports-signaled-unchanged-targets' target='_blank'>[351]</a>; Q1 목표 동결은 대의원 확인; kivorent·forexrev·bworldonline은 동일 공식 성명이라 제외; ainvest [323]·financefeeds [322]는 이미 참조. 신규 결정 없음. "
    "호르무즈 신규 독립 확인 사건 없음 — IRGC 일요일 아침 2척 기뢰 피격 주장의 확산만 확인 (devdiscourse Tasnim/Reuters [302]·jfeed [330]는 이미 참조; thefreedompress, IANS/Xinhua: IRGC 성명 전문, Irani '호르무즈는 조건 충족 전까지 폐쇄 유지' 발언, Sirik 어선 미 드론 피격 주장 (2명 부상·1명 실종) 포함 — 모두 미확인 주장 "
    "<a href='https://thefreedompress.in/irans-irgc-says-two-violating-oil-tankers-exploded-after-hitting-mines-in-hormuz-strait/' target='_blank'>[352]</a>; hathalyoum·cumhuriyet·auranews는 동일 IRGC 성명이라 제외; newsoneusa는 이미 참조 [347]); 후티, 사우디 인프라 5건 공격 주장 (과거 48시간) + 사우디 주도 연합군 후티 자산 공습 — thenewswire [292]는 이미 참조; 사우디 당국 집계 9월 23일 이후 26명 사망 (23명은 공항 공격) — 사우디 당국 발표 인용 수준; IndiGo, 리야드·담맘 운항 중단 12월 7일까지 연장; 사우디 리야드향 후티 미사일 요격 주장 (Khaleej Times 경유, apprised [279]는 이미 참조) — 단일 출처, 미확인; 이란군 정찰 드론 격추 주장도 미확인; WP의 이란 Starlink 드론 지휘 보도는 단일 매체 보도, 미확인. "
    "Sodrak 동일 리비전 재확인 — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인 (144/30 = 4.8); 신규 지적: 헤더 '최고: 10'은 분포(10점 0개, 최고 5점)와 모순 — 내부 불일치. 최종 통합 점수 4.0 유지. "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 336개 → 342개. 주: 분포 합계 343개는 참조 342개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 있음 — 스페인 잠정 결과 브리프 발행.</p>")

SUM_TAIL = ('평균 3.2 유지·중앙값 3.0 유지, 참조 331개 → 336개. 주: 분포 합계 337개는 참조 336개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 있음 — 스페인 출구조사 브리프 발행.</p>')
m['summary'] = rep(m['summary'], SUM_TAIL, SUM_TAIL + '\n' + SUM_PARA, name='json summary')

RMS_PARA = ("<p><strong>12:49 PST 트리거 — 스페인 잠정 결과:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0932–1.0948 (정산가 아님; swiftedge perp 1.0945, 17:19 UTC; weekendmarkets perp 1.0944, 17:50 UTC; ccvia 1.093, naif 1.0939). "
    "스페인 잠정 결과 (43% 개표) — PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위 — 출구조사 방향과 일치하나 확정 아님, 공식 결과는 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 후속 보도만 확인 (공식 성명 — MSC 평가 승인, 쿼터 결정 2027년 6월 6일로 연기, 신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인, 후티 5건 공격 주장도 미확인. Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>")
m['recent_market_summary'] = rep(m['recent_market_summary'],
    '후티 Jeddah 위협은 신규 미확인 주장으로 기록. Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>',
    '후티 Jeddah 위협은 신규 미확인 주장으로 기록. Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>12:49 PST 트리거 — 스페인 잠정 결과: PP+Vox 181–182석 과반 (잠정, 확정 아님); Sodrak 동일 리비전 재확인, 최종 통합 점수 4.0 유지:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "주말 indicative 1.0932–1.0948 (swiftedge Hyperliquid perp 1.0945, 17:19 UTC, 범위 1.0932–1.0947 <a href='https://swiftedge.uk/eurusd/today' target='_blank'>[135]</a>; weekendmarkets perp 1.0944, 17:50 UTC, 갭 +0.06% vs 종가 1.0937 <a href='https://weekendmarkets.site/weekend-forex/' target='_blank'>[342]</a>; ucapital 1.0940 <a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>; economies.com 1.0933 (11월 29일 10:30 UTC); arincen 1.09470; ccvia 1.093 (17:17 UTC); naif 1.0939 — 정산가 아님); Finnhub 일봉 2026-11-27 종가 1.0935·고가 1.09866·저가 1.09312·전일 종가 1.09692 재확인; weekendmarkets의 종가 표기 1.0937은 제공자 차이로 기준값 1.0935 유지. "
    "주말 WTI perp $83.42 (+0.21%, 19:05 UTC)·Brent perp $90.76 (+0.07%, 2월물) <a href='https://weekendmarkets.site/weekend-oil-price/' target='_blank'>[343]</a>; energyreader 주말 Brent $95.27 (09:45 UTC 스냅샷 — 정산가 아님); financefeeds 기준 레벨 상단 $98.06·하단 $92.57 <a href='https://financefeeds.com/brent-crude-oil-price-95-44-sunday-opec-plus-set-to-hold-q1-2027-output-bull-98-bear-92-57/' target='_blank'>[322]</a>. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; ceoeconomy: 선물 사실상 완전 반영, 1월 27일까지 누적 +50bp 64%, 2027년 중반까지 약 71bp, 2027년 3번째 인상 확률 3분의 1로 후퇴 <a href='https://ceoeconomy.com/article/treasury-yields-fed-december-hike-priced-blackout-williams' target='_blank'>[353]</a>; CME FedWatch 11월 27일 97.4%·11월 26일 98%; Webull·meridian의 선물 내재 100% 판독은 단일 방법론으로 별도 표기; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌해 제외 유지), FOMC 블랙아웃 11월 28일–12월 10일 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%; risingstarstocks: 프랑스 HICP 3.2% 둔화에도 ECB 인상 기대가 유로를 끌어올리지 못함, OAT/Bund 약 150bp (11월 26일 기준) <a href='https://www.risingstarstocks.com/2026/11/29/the-ecb-is-about-to-hike-and-the-euro-is-not-listening/' target='_blank'>[354]</a>); 유로존 플래시 HICP 12-01 (컨센서스 3.9%). "
    "프랑스: 새 결정 없음 — S&P A+ 유지·전망 negative 재확인 (강등 아님); weex [334]·Talay [340] 이미 참조; PLF 상원 표결 12-09 예정. "
    "스페인 잠정 결과 (트리거) — 43% 개표(21:47 CET, 내무부 잠정 집계): PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위, PP+Vox+UPN 184석 <a href='https://www.elconstitucional.es/en/spain-general-election-2026-results-live-29n-vote-count-today_98_126.html' target='_blank'>[349]</a>; Poliwave 26.3% 개표(21:32 CET) 기준 PP 133·PSOE 115·Vox 48, 합계 181석 <a href='https://www.poliwave.com/es/live/general-election-2026' target='_blank'>[350]</a> — 출구조사(RTVE/Sigma Dos PP 131–136·Vox 44–48·합계 175–184, TVE PP 129–134) 방향과 일치하나 잠정 결과로 확정 아님; zarknews의 '97.6% 개표, PP+Vox 191–197석' 주장은 잠정 개표와 충돌해 오보로 판정 — 제외 유지; next-edition의 'PP 과반 미달·Vox 킹메이커'는 PP 단독(133석) 기준으로는 정확 — 11:49의 '모순' 판정은 PP 단독과 PP+Vox 블록을 혼동한 것으로 정정; depor 20.26% 개표 스냅샷(PP 128·PSOE 113·Vox 47)은 43% 기준에 superseded돼 제외; 공식 결과 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 후속 보도 — tradersagency (OPEC 공식 성명): MSC 평가를 2027년 생산 기준의 참고자료로 승인, 일부 국가의 추가 협의를 2027년 3월 말까지 마무리, 신규 쿼터 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점) <a href='https://tradersagency.com/blog/opec-defers-2027-oil-quota-decision-to-june-after-reports-signaled-unchanged-targets' target='_blank'>[351]</a>; Q1 목표 동결은 대의원 확인; kivorent·forexrev·bworldonline은 동일 공식 성명이라 제외; ainvest [323]·financefeeds [322]는 이미 참조. 신규 결정 없음 — 트리거 없음 (OPEC+). "
    "호르무즈 신규 독립 확인 사건 없음 — IRGC 일요일 아침 2척 기뢰 피격 주장의 확산만 확인 (devdiscourse Tasnim/Reuters [302]·jfeed [330]는 이미 참조; thefreedompress, IANS/Xinhua: IRGC 성명 전문, Irani '호르무즈는 조건 충족 전까지 폐쇄 유지' 발언, Sirik 어선 미 드론 피격 주장 (2명 부상·1명 실종) 포함 — 모두 미확인 주장 <a href='https://thefreedompress.in/irans-irgc-says-two-violating-oil-tankers-exploded-after-hitting-mines-in-hormuz-strait/' target='_blank'>[352]</a>; hathalyoum·cumhuriyet·auranews는 동일 IRGC 성명이라 제외; newsoneusa는 이미 참조 [347]); 후티, 사우디 인프라 5건 공격 주장 (과거 48시간) + 사우디 주도 연합군 후티 자산 공습 — thenewswire [292]는 이미 참조; 사우디 당국 집계 9월 23일 이후 26명 사망 (23명은 공항 공격) — 사우디 당국 발표 인용 수준; IndiGo 리야드·담맘 운항 중단 12월 7일까지 연장; 사우디 리야드향 후티 미사일 요격 주장 (Khaleej Times 경유, apprised [279]는 이미 참조) — 단일 출처, 미확인; 이란군 정찰 드론 격추 주장도 미확인; WP의 이란 Starlink 드론 지휘 보도는 단일 매체 보도, 미확인. "
    "Sodrak 동일 리비전 재확인 — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인 (144/30 = 4.8); 신규 지적: 헤더 '최고: 10'은 분포(10점 0개, 최고 5점)와 모순 — 내부 불일치. 최종 통합 점수 4.0 유지. "
    "주: 분포 합계 343개는 참조 342개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 있음 — 스페인 잠정 결과 브리프 발행.")
assert c['other_key_points'][-1].startswith('<strong>11:49 PST 트리거'), c['other_key_points'][-1][:60]
c['other_key_points'].append(OTHER_PT)

HORMUZ_APPEND = (" 12:49 PT: 같은 IRGC 2척 주장의 확산 계속 — devdiscourse Tasnim/Reuters [302]·jfeed [330]는 이미 참조; thefreedompress (IANS/Xinhua [352]): IRGC 성명 전문, Irani '호르무즈는 조건 충족 전까지 폐쇄 유지' 발언, Sirik 어선 미 드론 피격 주장 (2명 부상·1명 실종) 포함 — 모두 미확인 주장 유지. hathalyoum·cumhuriyet·auranews는 동일 IRGC 성명이라 제외 (auranews 이미 [272]). 신규 미확인 주장: 후티의 사우디 인프라 5건 공격 주장 (과거 48시간) + 사우디 주도 연합군 후티 자산 공습 — thenewswire [292]는 이미 참조; 사우디 당국 집계 9월 23일 이후 26명 사망 (23명은 공항 공격) — 사우디 당국 발표 인용 수준; IndiGo 리야드·담맘 운항 중단 12월 7일까지 연장. 사우디 리야드향 후티 미사일 요격 주장 (Khaleej Times 경유, apprised [279]는 이미 참조) — 단일 출처, 미확인. 이란군 정찰 드론 격추 주장도 미확인. WP의 이란 Starlink 드론 지휘 보도는 단일 매체 보도, 미확인.")
OPEC_APPEND = (" <strong>12:49 PT 후속 보도 — tradersagency (OPEC 공식 성명): MSC 평가를 2027년 생산 기준의 참고자료로 승인, 일부 국가의 추가 협의를 2027년 3월 말까지 마무리, 신규 쿼터 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점)</strong> "
    "<a href='https://tradersagency.com/blog/opec-defers-2027-oil-quota-decision-to-june-after-reports-signaled-unchanged-targets' target='_blank'>[351]</a>; Q1 목표 동결은 대의원 확인; kivorent·forexrev·bworldonline은 동일 공식 성명이라 제외; ainvest [323]·financefeeds [322]는 이미 참조. 신규 결정 없음 — 트리거 없음.")
SPAIN_APPEND = (" <strong>12:49 PT 트리거 — 잠정 결과 발표 (확정 아님): 43% 개표(21:47 CET, 내무부 잠정 집계) — PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위, PP+Vox+UPN 184석</strong> "
    "<a href='https://www.elconstitucional.es/en/spain-general-election-2026-results-live-29n-vote-count-today_98_126.html' target='_blank'>[349]</a>; Poliwave 26.3% 개표(21:32 CET) 기준 PP 133·PSOE 115·Vox 48, 합계 181석 "
    "<a href='https://www.poliwave.com/es/live/general-election-2026' target='_blank'>[350]</a> — 출구조사(RTVE/Sigma Dos PP 131–136·Vox 44–48·합계 175–184, TVE PP 129–134) 방향과 일치하나 잠정 결과로 확정 아님. zarknews의 '97.6% 개표, PP+Vox 191–197석' 주장은 잠정 개표(43% 기준 182석)와 충돌해 오보로 판정 — 제외 유지. next-edition의 'PP 과반 미달·Vox 킹메이커'는 PP 단독(133석) 기준으로는 정확 — 11:49의 '모순' 판정은 PP 단독과 PP+Vox 블록을 혼동한 것으로 정정. depor 20.26% 개표 스냅샷(PP 128·PSOE 113·Vox 47)은 43% 기준에 superseded돼 제외. 공식 결과 23:00 UTC(PT 15:00) 이후.")

def find_factor(lst, prefix):
    for i, f in enumerate(lst):
        if f.startswith(prefix):
            return i
    raise AssertionError('not found: ' + prefix)
i = find_factor(c['eur_usd_down_factors'], '<strong>호르무즈 미확인 주장 확산')
c['eur_usd_down_factors'][i] += HORMUZ_APPEND
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>스페인 총선 투표'):
        c['major_economic_events'][i] = e + SPAIN_APPEND
        break
else:
    raise AssertionError('Spain event not found')
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>OPEC+ 전체 회의'):
        c['major_economic_events'][i] = e + OPEC_APPEND
        break
else:
    raise AssertionError('OPEC event not found')

json.dump(d, open('eurusd-report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('JSON done: refs 342, avg 3.2, median 3.0')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-29 11:49 PST', '2026-11-29 12:49 PST', cnt=1, name='report ts')
h = rep(h, SUM_TAIL, SUM_TAIL + '\n' + SUM_PARA, name='html summary')
di = h.find('분석된 기사 수: 336개')
assert di > 0, 'html dist not found'
dj = h.find('평균·중앙값에는 영향 없음)', di) + len('평균·중앙값에는 영향 없음)')
h = h[:di] + NEW_DIST + h[dj:]
h = rep(h, '참조 기사 336개', '참조 기사 342개', name='html ref count')
r348 = [r for r in refs if r['reference_id'] == 348][0]
anchor_348 = f"<li><a href='{r348['url']}' target='_blank' rel='noopener'>[348] {r348['title']}</a></li>"
assert h.count(anchor_348) == 1, 'ref 348 li not found'
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h.replace(anchor_348, anchor_348 + '\n' + new_lis.rstrip('\n'), 1)
def insert_li_after(h, marker, new_li, name):
    assert h.count(marker) == 1, f'{name}: marker count {h.count(marker)}'
    i = h.find(marker)
    j = h.find('</li>', i)
    assert j > 0, f'{name}: no </li>'
    return h[:j+5] + '\n' + new_li + h[j+5:]
h = insert_li_after(h, '<li><strong>11:49 PST 트리거 — 스페인 출구조사:</strong>',
    '<li>' + RMS_PARA[3:-4] + '</li>', 'html RMS card')
h = insert_li_after(h, '<li><strong>11:49 PST 트리거 — 스페인 출구조사: PP 1위, PP+Vox 과반 턱걸이 (확정 아님); Sodrak 동일 리비전 재확인, 최종 통합 점수 4.0 유지:</strong>',
    '<li>' + OTHER_PT + '</li>', 'html other card')
h = insert_li_after(h, '<li><strong>호르무즈 미확인 주장 확산', '<li>' + HORMUZ_APPEND.strip() + '</li>', 'html Hormuz factor')
h = insert_li_after(h, '<li><strong>OPEC+ 전체 회의', '<li>' + OPEC_APPEND.strip() + '</li>', 'html OPEC event')
h = insert_li_after(h, '<li><strong>스페인 총선 투표', '<li>' + SPAIN_APPEND.strip() + '</li>', 'html Spain event')
bi = h.find('eurusd-compare.html')
assert bi > 0 and bi < h.find('<header'), 'compare link banner missing before header'
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-29 11:49 PST', '2026-11-29 12:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 11:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 12:49 PST 확인)', name='index h2')
BRIEF = ("<li><strong>11/29 12:49 트리거 브리프 — 스페인 총선 잠정 결과: PP+Vox 181–182석 과반 (잠정, 확정 아님)</strong> — 43% 개표(21:47 CET, 내무부 잠정 집계): PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위, PP+Vox+UPN 184석; Poliwave 26.3% 개표 기준 PP 133·Vox 48, 합계 181석 — 출구조사(RTVE/Sigma Dos PP 131–136·Vox 44–48) 방향과 일치, 확정 아님. 공식 결과는 23:00 UTC(PT 15:00) 이후. zarknews의 'PP+Vox 191–197석' 주장은 잠정 개표와 충돌해 오보로 판정; next-edition의 'PP 과반 미달'은 PP 단독 기준으로는 정확 — 11:49 메모의 '모순' 판정을 정정. Vox의 첫 전국 연정 진입 가능성 — 월요일 EUR 개장 첫 반응. 금요일 종가 EUR/USD 1.0935·정산 Brent $95.44·WTI $83.08 유지 (정산가 변경 없음). 주말 indicative EUR/USD 1.0932–1.0948 (정산가 아님). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승). Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; ceoeconomy — 선물 사실상 완전 반영, 1월 누적 +50bp 64%). ECB 12월 인상 91–94.4% 유지 (OIS 94.4%). 프랑스: S&P A+ 유지·전망 negative (강등 아님); OAT-Bund 138bp 기준 유지. OPEC+ 후속 보도만 확인 (공식 성명 — MSC 평가 승인, 쿼터 결정 2027년 6월 6일로 연기, 신규 결정 없음). 호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인 (미확인 주장 유지), 후티 사우디 인프라 5건 공격 주장도 미확인. "
    "<strong>Sodrak 재확인 (12:52 PT, 크롤 2026-11-29 20:52 UTC) — 08:49 리비전과 동일, 변경 없음: 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 확인 (144/30 = 4.8); 신규 지적: 헤더 '최고: 10'은 분포(10점 0개, 최고 5점)와 모순 — 내부 불일치. 최종 통합 점수 4.0 유지.</strong> 정보 제공일 뿐 매매 조언이 아닙니다. 실시간 시세는 직접 확인하세요.</li>")
idx = rep(idx, '<h2>브리프 (최신순)</h2>\n<ul>\n', '<h2>브리프 (최신순)</h2>\n<ul>\n' + BRIEF + '\n', name='index brief insert')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
assert feed.count('Sun, 29 Nov 2026 19:49:00 GMT') == 3, 'expected 3x 19:49 (channel + snapshot + exit-poll item)'
feed = feed.replace('Sun, 29 Nov 2026 19:49:00 GMT', 'Sun, 29 Nov 2026 20:49:00 GMT', 2)
assert feed.count('Sun, 29 Nov 2026 20:49:00 GMT') == 2
assert 'currency-updates-2026-11-29-spain-exit-poll' in feed and 'Sun, 29 Nov 2026 19:49:00 GMT' in feed, 'exit-poll item pubDate must stay 19:49'
assert 'currency-updates-2026-11-29-opec-full-meeting' in feed and 'Sun, 29 Nov 2026 16:49:00 GMT' in feed, '08:49 trigger item pubDate must stay 16:49'
assert 'currency-updates-2026-11-29-opec-q1-freeze' in feed and 'Sun, 29 Nov 2026 15:49:00 GMT' in feed, '07:49 trigger item pubDate must stay 15:49'
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '11:49 PST 트리거' in old_inner, 'snapshot desc anchor missing'
def repd(old, new, name):
    global old_inner
    assert old_inner.count(old) == 1, f'{name}: count {old_inner.count(old)} for {old[:60]!r}'
    old_inner = old_inner.replace(old, new)
repd('11:49 PST 트리거 — 스페인 출구조사 (PP 1위, PP+Vox 과반 턱걸이 — 확정 아님):', '12:49 PST 트리거 — 스페인 잠정 결과 (PP+Vox 181–182석 과반 — 잠정, 확정 아님):', 'desc trigger head')
repd('주말 indicative 1.0932–1.0948 — swiftedge perp 1.0945 (17:19 UTC, 범위 1.0932–1.0947, +0.08%), weekendmarkets Hyperliquid perp 1.0944 (17:50 UTC, 갭 +0.06% vs 종가 1.0937), ucapital 1.0940, economies.com 1.0933 (11월 29일 10:30 UTC), arincen 1.09470 — 정산가 아님;',
     '주말 indicative 1.0932–1.0948 — swiftedge perp 1.0945 (17:19 UTC, 범위 1.0932–1.0947, +0.08%), weekendmarkets Hyperliquid perp 1.0944 (17:50 UTC, 갭 +0.06% vs 종가 1.0937), ucapital 1.0940, economies.com 1.0933 (11월 29일 10:30 UTC), arincen 1.09470, ccvia 1.093 (17:17 UTC), naif 1.0939 — 정산가 아님;', 'desc indicative')
repd('HY OAS 377bp·IG OAS 99bp 모두 1년 최고;',
     'HY OAS 377bp·IG OAS 99bp 모두 1년 최고; ceoeconomy: 선물은 12월 인상을 사실상 완전 반영(약 2주간 지속), 1월 27일까지 누적 +50bp 확률 64%, 2027년 중반까지 약 71bp 인상 반영, 2027년 3번째 인상 확률은 3분의 1로 후퇴 (CME FedWatch 11월 27일 97.4%·11월 26일 98% — 범위 ~94–99% 유지; Webull·meridian의 선물 내재 100% 판독은 단일 방법론으로 별도 표기);', 'desc Fed')
repd('FOMC 블랙아웃 진행 중 — 12월 4일 NFP',
     'FOMC 블랙아웃 진행 중 (11월 28일–12월 10일) — 12월 4일 NFP', 'desc blackout')
repd('유로존 11월 플래시 HICP 12-01 10:00 UTC(11:00 CET) 발표 예정 (컨센서스 3.9%, 10월 4.0%; Nomura 3.7%·코어 2.4%·Deutsche Bank 3.8%·Pantheon 4.1% 전망).',
     '유로존 11월 플래시 HICP 12-01 10:00 UTC(11:00 CET) 발표 예정 (컨센서스 3.9%, 10월 4.0%; Nomura 3.7%·코어 2.4%·Deutsche Bank 3.8%·Pantheon 4.1% 전망). risingstarstocks: 프랑스 HICP 3.2% 둔화에도 ECB 인상 기대가 유로를 끌어올리지 못함 — OAT/Bund 약 150bp (11월 26일 기준).', 'desc ECB')
repd('<strong>스페인 출구조사 발표 (트리거, 확정 아님):</strong> 투표 종료(20:00 CET, PT 11:00) 직후 RTVE/Sigma Dos 출구조사 — PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위, Frente Amplio 10–11석; TVE 표기는 PP 129–134석으로 조사 간 범위 차이 있어 과반 여부는 확정 아님; zarknews의 \'97.6% 개표, PP+Vox 191–197석\' 주장과 next-edition의 \'PP 과반 미달\' 주장은 서로 모순되고 잠정 결과 발표 전이라 미확인으로 제외; 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00);',
     '<strong>스페인 잠정 결과 발표 (트리거, 확정 아님):</strong> 43% 개표(21:47 CET, 내무부 잠정 집계) — PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위, PP+Vox+UPN 184석 (elconstitucional); Poliwave 26.3% 개표(21:32 CET) 기준 PP 133·PSOE 115·Vox 48, 합계 181석; 출구조사(RTVE/Sigma Dos PP 131–136·Vox 44–48·합계 175–184, TVE PP 129–134) 방향과 일치; zarknews의 \'97.6% 개표, PP+Vox 191–197석\' 주장은 잠정 개표와 충돌해 오보로 판정; next-edition의 \'PP 과반 미달\'은 PP 단독(133석) 기준으로는 정확 — 11:49의 \'모순\' 판정은 PP 단독과 블록 혼동으로 정정; 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00);', 'desc Spain head')
repd('잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후;',
     '잠정 결과 진행 중(43% 개표 기준 PP+Vox 182석), 공식 결과 23:00 UTC(PT 15:00) 이후;', 'desc Spain results')
repd('Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상. 후속 보도 — boereport (Reuters): 용량 평가 연기, 3월 이후 목표는 2027년 6월 회의 또는 더 이른 시점에 결정; 이라크는 쿼터 상향이 안 되면 탈퇴 경고; Novak: 걸프 원유 약 4mb/d 여전히 시장에 도달 못 함; 7개국은 JMMC 협의 지속. ainvest 분석: IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d.',
     'Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상. 후속 보도 — boereport (Reuters): 용량 평가 연기, 3월 이후 목표는 2027년 6월 회의 또는 더 이른 시점에 결정; 이라크는 쿼터 상향이 안 되면 탈퇴 경고; Novak: 걸프 원유 약 4mb/d 여전히 시장에 도달 못 함; 7개국은 JMMC 협의 지속. ainvest 분석: IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d. 후속 보도 — tradersagency (OPEC 공식 성명): MSC 평가를 2027년 생산 기준의 참고자료로 승인, 일부 국가의 추가 협의를 2027년 3월 말까지 마무리, 신규 쿼터 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점); Q1 목표 동결은 대의원 확인. kivorent·forexrev·bworldonline은 동일 공식 성명이라 제외.', 'desc OPEC followup')
repd('IRGC 일요일 아침 2척 기뢰 피격 주장은 Sputnik·Tasnim·Xinhua 경유로 확산, newsoneusa도 독립 확인 불가 명시 — 200만 배럴 이상 적재 초대형 유조선 Khasab 북쪽 피격, 두 번째 유조선은 해협 동쪽에서 화재; 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지;',
     'IRGC 일요일 아침 2척 기뢰 피격 주장은 Sputnik·Tasnim·Xinhua 경유로 확산, devdiscourse (Tasnim/Reuters)·jfeed도 독립 확인 불가 명시 (이미 참조 [302]·[330]) — 200만 배럴 이상 적재 초대형 유조선 Khasab 북쪽 피격·폭발, 두 번째 유조선은 해협 동쪽에서 화재; 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지; thefreedompress (IANS/Xinhua)도 동일 성명 — Irani "호르무즈 폐쇄 유지" 발언 포함; JFeed: 11월 19일에도 동일 주장 — 반복 패턴; hathalyoum·cumhuriyet·auranews는 동일 성명이라 제외;', 'desc Hormuz IRGC')
repd('후티의 사우디 인프라 5건 공격 주장·사우디 26명 사망 집계·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습·후티의 일요일 Jeddah 항구·모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장)도 독립 확인 없어 미확인 주장 유지;',
     '후티의 사우디 인프라 5건 공격 주장·사우디 26명 사망 집계·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습·후티의 일요일 Jeddah 항구·모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장)도 독립 확인 없어 미확인 주장 유지; 후티 5건 공격 주장의 확산 — thenewswire (이미 참조 [292]): 사우디 주도 연합군이 후티 자산 공습으로 대응; 사우디 당국 집계 9월 23일 이후 26명 사망 (23명은 공항 공격) — 사우디 당국 발표 인용 수준; IndiGo 리야드·담맘 운항 중단 12월 7일까지 연장; 사우디 리야드향 후티 미사일 요격 주장 (Khaleej Times 경유, apprised [279]는 이미 참조) — 단일 출처, 미확인; 이란군 정찰 드론 격추 주장도 미확인; WP의 이란 Starlink 드론 지휘 보도 (apprised [279]는 이미 참조) — 단일 매체 보도, 미확인;', 'desc Hormuz Houthi')
repd('<strong>Sodrak 동일 리비전 재확인 (11:52 PT, 크롤 2026-11-29 19:52 UTC)',
     '<strong>Sodrak 동일 리비전 재확인 (12:52 PT, 크롤 2026-11-29 20:52 UTC)', 'desc Sodrak')
repd('참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 유지. 최종 통합 점수 4.0 유지.</strong>',
     '참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 유지; 신규 지적: 헤더 "최고: 10"은 분포(10점 0개, 최고 5점)와 모순 — 내부 불일치. 최종 통합 점수 4.0 유지.</strong>', 'desc Sodrak tail')
repd('다음 촉매: 스페인 총선 잠정 결과 11-29 21:00 CET(PT 12:00)·공식 결과 23:00 UTC(PT 15:00), 독일 CPI 11-30,',
     '다음 촉매: 스페인 총선 잠정 결과 진행 중(43% 개표, PP+Vox 182석)·공식 결과 23:00 UTC(PT 15:00), 독일 CPI 11-30,', 'desc catalysts')
feed = feed[:di+len('<description>')] + old_inner + feed[dj:]
NEW_ITEM = ("""    <item>
      <title>스페인 총선 잠정 결과 — PP+Vox 181–182석 과반 (잠정, 확정 아님)</title>
      <link>https://www.elconstitucional.es/en/spain-general-election-2026-results-live-29n-vote-count-today_98_126.html</link>
      <guid isPermaLink="false">currency-updates-2026-11-29-spain-provisional</guid>
      <pubDate>Sun, 29 Nov 2026 20:49:00 GMT</pubDate>
      <description>스페인 총선 잠정 결과 (43% 개표, 21:47 CET, 내무부 잠정 집계): PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위, PP+Vox+UPN 184석 — 출구조사(RTVE/Sigma Dos PP 131–136·Vox 44–48) 방향과 일치하나 잠정 결과로 확정 아님. Poliwave 26.3% 개표 기준 PP 133·Vox 48, 합계 181석. 공식 결과는 23:00 UTC(PT 15:00) 이후. zarknews의 'PP+Vox 191–197석' 주장은 잠정 개표와 충돌해 오보로 판정; next-edition의 'PP 과반 미달'은 PP 단독 기준으로는 정확. Vox의 첫 전국 연정 진입 가능성 — 월요일 EUR 개장 첫 반응. 금요일 종가 EUR/USD 1.0935·정산 Brent $95.44·WTI $83.08 유지. 정보 제공일 뿐 매매 조언이 아닙니다. 실시간 시세는 직접 확인하세요.</description>
    </item>
""")
anchor = "    <item>\n      <title>스페인 총선 출구조사 — PP 1위, PP+Vox 과반 턱걸이 (확정 아님)</title>"
assert anchor in feed, 'exit-poll item anchor missing'
feed = feed.replace(anchor, NEW_ITEM + anchor, 1)
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-29 11:49 PST', '2026-11-29 12:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '최근 재확인:</strong> 2026-11-29 11:49–11:52 PT — Sodrak 08:49 리비전과 동일, 변경 없음 (평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인) · 트리거 있음: 스페인 출구조사 (PP 1위, PP+Vox 과반 턱걸이 — 확정 아님) (자세한 기록은 맨 아래 변경 로그)',
    '최근 재확인:</strong> 2026-11-29 12:49–12:52 PT — Sodrak 08:49 리비전과 동일, 변경 없음 (평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인) · 트리거 있음: 스페인 잠정 결과 (PP+Vox 181–182석 과반 — 잠정, 확정 아님) (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
cmp_ = rep(cmp_, '2026-11-29 19:52 UTC 크롤 기준 동일 리비전 재확인', '2026-11-29 20:52 UTC 크롤 기준 동일 리비전 재확인', cnt=2, name='compare crawl')
cmp_ = rep(cmp_,
    '<td>2026-11-29 (본문 표시, 2026-11-29 19:52 UTC 크롤 재확인)</td><td><span class="warn">날짜 다름</span> — B는 08:49 리비전과 동일(11:49 재확인), A는 금요일 거래일 기준 유지</td>',
    '<td>2026-11-29 (본문 표시, 2026-11-29 20:52 UTC 크롤 재확인)</td><td><span class="warn">날짜 다름</span> — B는 08:49 리비전과 동일(12:49 재확인), A는 금요일 거래일 기준 유지</td>', name='compare date row')
old_a = ("기사 336개 (11:49 갱신: antiguatribune 스페인 출구조사·zerohedge 스페인 출구조사·boereport OPEC+ 용량 평가 연기·newsoneusa 호르무즈 IRGC 2척 주장·political.org 호르무즈 트래커 5개 추가; swiftedge 주말 EUR/USD perp·ainvest OPEC+ 동결 분석은 이미 참조라 제외; briefly.co 출구조사 보도는 antiguatribune·zerohedge와 동일 RTVE/Sigma Dos 조사라 제외; Instagram 출구조사 게시물은 소셜 출처라 제외; predictionmarketspicks Fed 트래커 13:00 ET 업데이트는 이미 참조된 동일 URL이라 제외; kurums·wsnext Fed 확률은 이미 참조라 제외; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌해 제외 유지; gate.com 프로필 글은 소셜 프로필 출처라 제외; thefreedompress·hathalyoum·jfeed 호르무즈 보도는 newsoneusa와 동일 IRGC 성명이라 제외; eigof 유가 표기는 Reuters 정산가와 충돌하는 2월물 혼동으로 제외; "
    "주: 분포 합계 337개는 참조 336개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
new_a = ("기사 342개 (12:49 갱신: elconstitucional 스페인 잠정 결과(43% 개표)·poliwave 스페인 잠정 결과(26.3% 개표)·tradersagency OPEC+ 공식 성명·thefreedompress 호르무즈 IRGC 성명(IANS/Xinhua)·ceoeconomy Fed 완전 반영·risingstarstocks ECB 인상과 유로 약세 6개 추가; depor 20.26% 개표 스냅샷은 43% 기준에 superseded돼 제외; next-edition PP 과반 미달은 PP 단독 기준으로는 정확 — elconstitucional·poliwave가 개표 수치 커버; devdiscourse 호르무즈 Tasnim [302]·jfeed [330]·thenewswire 후티 5건 주장 [292]·apprised.news [279]는 이미 참조라 제외; hathalyoum·cumhuriyet·auranews 호르무즈 보도는 동일 IRGC 성명이라 제외; kivorent·forexrev·bworldonline OPEC+ 보도는 tradersagency와 동일 공식 성명이라 제외; webull·meridian의 선물 내재 100% 판독은 ceoeconomy와 동일 가격 반영이라 제외; weex 프랑스 스프레드는 이미 참조 [334]; ucapital·economies.com·arincen·ccvia·naif 주말 indicative는 swiftedge [135]가 이미 참조라 제외; "
    "주: 분포 합계 343개는 참조 342개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
cmp_ = rep(cmp_, old_a, new_a, name='compare A cell')
cmp_ = rep(cmp_,
    '10:49 재확인 — 동일 리비전, 변경 없음; 11:49 재확인 — 동일 리비전, 변경 없음)',
    '10:49 재확인 — 동일 리비전, 변경 없음; 11:49 재확인 — 동일 리비전, 변경 없음; 12:49 재확인 — 동일 리비전, 변경 없음)', name='compare B cell')
cmp_ = rep(cmp_,
    '분포 합계 337개 vs 표기 기사 수 336개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1083/337 = 3.21 → 3.2)',
    '분포 합계 343개 vs 표기 기사 수 342개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1100/343 = 3.21 → 3.2)', name='compare consistency A')
cmp_ = rep(cmp_,
    '점수 분포 표시됨 — 합계 30개 = 표기 30개, 평균 4.8 재계산 정합 (144/30 = 4.8). 단, 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 (목록 잘림 가능성)',
    '점수 분포 표시됨 — 합계 30개 = 표기 30개, 평균 4.8 재계산 정합 (144/30 = 4.8). 단, 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 (목록 잘림 가능성); 단, 헤더 "최고: 10"은 분포(10점 0개, 최고 5점)와 모순 — 내부 불일치 (12:49 신규 지적)', name='compare consistency B')
cmp_ = rep(cmp_,
    '양쪽 정합 — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 분포 정합 확인 (02:49의 B 검증 불가는 해소됨). 참조 목록 29개 vs 분포 30개 차이는 확인 불가로 기록',
    '양쪽 정합 — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 분포 합계·평균 정합 확인 (02:49의 B 검증 불가는 해소됨). 단, B의 헤더 "최고: 10"은 분포와 모순되는 내부 불일치, 참조 목록 29개 vs 분포 30개 차이는 확인 불가로 기록', name='compare consistency verdict')
cmp_ = rep(cmp_,
    '<td>336개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>',
    '<td>342개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>', name='compare src A')
cmp_ = rep(cmp_,
    'Sodrak은 08:49 새 리비전(평균 4.8·중앙값 5.0·30개 기사, 분포 표시로 평균 정합 확인 144/30 = 4.8)과 동일하며 10:49 재확인(크롤 18:51 UTC)과 11:49 재확인(크롤 19:52 UTC)에서 변경이 없었고, 참조 목록 화면 표시 29개 vs 분포 표기 30개의 1개 차이는 확인 불가로 기록합니다.',
    'Sodrak은 08:49 새 리비전(평균 4.8·중앙값 5.0·30개 기사, 분포 표시로 평균 정합 확인 144/30 = 4.8)과 동일하며 11:49 재확인(크롤 19:52 UTC)과 12:49 재확인(크롤 20:52 UTC)에서 변경이 없었고, 참조 목록 화면 표시 29개 vs 분포 표기 30개의 1개 차이는 확인 불가로 기록합니다. 헤더 "최고: 10"은 분포(10점 0개, 최고 5점)와 모순 — 내부 불일치로 기록합니다.', name='final conclusion')
cmp_ = rep(cmp_,
    '11:49 갱신에서 A 평균 3.2 유지, 참조 331개 → 336개)',
    '12:49 갱신에서 A 평균 3.2 유지, 참조 336개 → 342개)', name='final conclusion refs')
cmp_ = rep(cmp_,
    '스페인 RTVE/Sigma Dos 출구조사 — PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위 — 확정 아님, 잠정 결과는 21:00 CET(PT 12:00)부터; 2차 투표율 68.14% (1979년 이후 해당 시각 최고 기록).',
    '스페인 잠정 결과 (43% 개표, 21:47 CET) — PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위 — 출구조사(PP 131–136·Vox 44–48) 방향과 일치하나 잠정 결과로 확정 아님, 공식 결과는 23:00 UTC(PT 15:00) 이후; 2차 투표율 68.14% (1979년 이후 해당 시각 최고 기록).', name='final trading')
cmp_ = rep(cmp_,
    '신규 미확인 주장: 후티의 Jeddah 항구·모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장 — 공격이 아니라 위협 주장).</li>',
    '신규 미확인 주장: 후티의 Jeddah 항구·모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장 — 공격이 아니라 위협 주장). 12:49 추가: 같은 IRGC 2척 주장의 확산 계속 — devdiscourse Tasnim/Reuters [302]·jfeed [330]는 이미 참조; thefreedompress (IANS/Xinhua [352]): IRGC 성명 전문, Irani "호르무즈는 조건 충족 전까지 폐쇄 유지" 발언, Sirik 어선 미 드론 피격 주장 (2명 부상·1명 실종) 포함 — 모두 미확인 주장 유지. hathalyoum·cumhuriyet·auranews는 동일 IRGC 성명이라 제외 (auranews 이미 [272]). 신규 미확인 주장: 후티의 사우디 인프라 5건 공격 주장 (과거 48시간) + 사우디 주도 연합군 후티 자산 공습 — thenewswire [292]는 이미 참조; 사우디 당국 집계 9월 23일 이후 26명 사망 (23명은 공항 공격) — 사우디 당국 발표 인용 수준; IndiGo 리야드·담맘 운항 중단 12월 7일까지 연장. 사우디 리야드향 후티 미사일 요격 주장 (Khaleej Times 경유, apprised [279]는 이미 참조) — 단일 출처, 미확인. 이란군 정찰 드론 격추 주장도 미확인. WP의 이란 Starlink 드론 지휘 보도는 단일 매체 보도, 미확인.</li>', name='final down hormuz')
cmp_ = rep(cmp_,
    'ainvest 분석: IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d. 신규 결정 없음 — 트리거 없음.</strong></li>',
    'ainvest 분석: IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d. 신규 결정 없음 — 트리거 없음.</strong> <strong>12:49 PT 후속 보도 — tradersagency (OPEC 공식 성명): MSC 평가를 2027년 생산 기준의 참고자료로 승인, 일부 국가의 추가 협의를 2027년 3월 말까지 마무리, 신규 쿼터 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점); Q1 목표 동결은 대의원 확인; kivorent·forexrev·bworldonline은 동일 공식 성명이라 제외. 신규 결정 없음 — 트리거 없음.</strong></li>', name='compare events li')
cmp_ = rep(cmp_,
    '2026-11-30(월) 독일 11월 CPI + 스페인 총선 결과(오늘 23:00 UTC 발표)에 따른 월요일 갭 리스크</strong> — Poliwave 전망 PP 137석·최다 의석 확률 62%, 과반 사실상 불가',
    '2026-11-30(월) 독일 11월 CPI + 스페인 총선 공식 결과(오늘 23:00 UTC 발표)에 따른 월요일 갭 리스크</strong> — 잠정 결과(43% 개표) PP 133석·Vox 49석, PP+Vox 182석으로 과반 확보 (Poliwave 26.3% 개표 기준 PP 133·Vox 48, 합계 181석); Vox 연정 진입 여부가 관전 포인트', name='compare events spain')
cmp_ = rep(cmp_,
    '<li><strong>분포 합계 불일치 해소(정정):</strong> 21:49 버전의 "26개 vs 36개" 불일치는 새 리비전에서 분포 합계 31개 = 표기 31개로 해소됐습니다. 평균 4.25·중앙값 4.0은 31개 분포로 재계산해 정합 확인했습니다. 단, 2점 기사 5개가 빠지고 고득점 기사 10개가 추가되는 교체라 단순 추가가 아닙니다.</li>',
    '<li><strong>분포 합계 불일치 해소(정정):</strong> 21:49 버전의 "26개 vs 36개" 불일치는 새 리비전에서 분포 합계 31개 = 표기 31개로 해소됐습니다. 평균 4.25·중앙값 4.0은 31개 분포로 재계산해 정합 확인했습니다. 단, 2점 기사 5개가 빠지고 고득점 기사 10개가 추가되는 교체라 단순 추가가 아닙니다.</li><li><strong>최고 점수 표기 모순(신규, 12:49):</strong> 헤더에 "최저: 2 | 최고: 10"으로 표기했으나 점수 분포에는 10점 0개(6–10점 모두 0개, 최고는 5점 28개) — 분포와 헤더가 모순됩니다. 평균 4.8·중앙값 5.0은 분포로 재계산해 정합하나, 최고 점수 표기는 오류로 기록합니다.</li>', name='compare critique max10')
cmp_ = rep(cmp_,
    '<tr><td>1월 추가 인상 확률 (최종 상승 요인 항목)</td><td>"58%까지 후퇴" (01:49 추가)</td><td><strong>정정:</strong> CME 11월 27일 종가 기준 65.5%로 반등 — 되돌림 재료 약화로 항목 문구 수정</td></tr>',
    '<tr><td>1월 추가 인상 확률 (최종 상승 요인 항목)</td><td>"58%까지 후퇴" (01:49 추가)</td><td><strong>정정:</strong> CME 11월 27일 종가 기준 65.5%로 반등 — 되돌림 재료 약화로 항목 문구 수정</td></tr><tr><td>스페인 총선 next-edition·zarknews 판정 (11:49)</td><td>11:49 실행이 next-edition의 "PP 과반 미달"과 zarknews의 "97.6% 개표, PP+Vox 191–197석"을 "서로 모순"으로 묶어 함께 미확인으로 제외</td><td><strong>정정 (12:49):</strong> 잠정 개표(43% 기준 PP+Vox 182석) 확인 — next-edition은 PP 단독(133석) 기준 과반 미달로 정확했고, zarknews의 191–197석은 개표와 충돌해 오보로 판정. 11:49 메모는 PP 단독과 PP+Vox 블록을 혼동한 것 — 정정합니다.</td></tr>', name='compare correction table')
LOG = ('<div class="alert"><strong>12:49 PST 트리거 — 스페인 잠정 결과 (2026-11-29, 크롤 20:52 UTC):</strong> Sodrak browser.open 첫 시도 성공, <strong>08:49 리비전과 동일, 변경 없음</strong> — 보고서 날짜 2026-11-29 본문 표시, 평균 4.8·중앙값 5.0 유지·범위 2–10·30개 기사, 점수 분포 표시 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 재확인). 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 유지. <strong>신규 지적: 헤더 "최고: 10"은 분포(10점 0개, 6–10점 모두 0개, 최고 5점)와 모순 — 내부 불일치.</strong> 최종 통합 점수 4.0 유지. 우리 보고서 변경 사항: 참조 336개 → <strong>342개</strong> (elconstitucional 스페인 잠정 결과 43% 개표·poliwave 스페인 잠정 결과 26.3% 개표·tradersagency OPEC+ 공식 성명·thefreedompress 호르무즈 IRGC 성명(IANS/Xinhua)·ceoeconomy Fed 완전 반영·risingstarstocks ECB 인상과 유로 약세 6개 추가; devdiscourse [302]·jfeed [330]·thenewswire [292]·apprised [279]는 이미 참조라 제외), 평균 3.2·중앙값 3.0 유지. '
    '<strong>스페인 잠정 결과 (트리거):</strong> 43% 개표(21:47 CET) — PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위 — 출구조사 방향과 일치하나 잠정 결과로 확정 아님, 공식 결과 23:00 UTC(PT 15:00) 이후. zarknews의 "97.6% 개표, PP+Vox 191–197석" 주장은 잠정 개표와 충돌해 오보로 판정; next-edition의 "PP 과반 미달"은 PP 단독(133석) 기준으로는 정확 — 11:49의 "모순" 판정은 PP 단독과 PP+Vox 블록을 혼동한 것으로 정정. Sodrak의 08:49 리비전은 출구조사·잠정 결과 발표 전 내용이라 스페인 결과 미반영 — 우리 보고서만 반영. OPEC+ 후속 보도만 확인 (공식 성명 — MSC 평가 승인, 쿼터 결정 2027년 6월 6일로 연기, 신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인, 후티 5건 공격 주장도 미확인.</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
