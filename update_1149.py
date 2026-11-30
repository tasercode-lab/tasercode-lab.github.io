# -*- coding: utf-8 -*-
"""Hourly update 2026-11-29 11:49 PST. Pattern follows update_1049.py.
New material since 10:49:
- TRIGGER: Spain RTVE/Sigma Dos exit poll released as polls closed (20:00 CET,
  11:00 PT) - PP 131-136 seats, Vox 44-48, combined 175-184 vs 176 needed for
  majority, PSOE 119-124 second, Frente Amplio 10-11. TVE variant PP 129-134.
  Exit poll only - NOT a result; majority uncertain (range straddles 176).
  zarknews '97.6% counted, PP+Vox 191-197' and next-edition 'PP fell short'
  contradict each other and are both premature (provisional results from
  21:00 CET / 12:00 PT) - excluded as unverified. Provisional results from
  21:00 CET (PT 12:00), official from 23:00 UTC (PT 15:00).
- EUR/USD: Finnhub daily candle 2026-11-27 close 1.0935 re-confirmed.
  Weekend indicative 1.0932-1.0948 - swiftedge perp 1.0945 (17:19 UTC, range
  1.0932-1.0947); weekendmarkets perp 1.0944 (17:50 UTC, unchanged page).
  Weekend oil perp: WTI $83.42 (+0.21%, 19:05 UTC), Brent $90.76 (+0.07%,
  Feb) [343] (same URL, updated values).
- Fed odds unchanged ~94-99%: predictionmarketspicks 13:00 ET update same as
  09:00 ET (Kalshi 25bp 93.5%/total 96%, Polymarket 94.5%, futures 98.6% -
  already a ref, same URL); kurums ~99% / wsnext 95% already refs; Noodles
  12:54 UTC same. Odaily/bbx 88-90% still excluded (conflicts with CME Nov 27
  close 98.4%). gate.com profile still social - no ref.
- ECB: no new decision. OIS 94.4% unchanged; centralbank.watch 87.4%
  model-based - noted separately. HICP 12-01 pending.
- France: no new decision. weex [334] / Talay [340] already refs;
  finimize ~143bp is the already-recorded measurement-difference range.
- OPEC+ follow-ups (same concluded meeting, no new decision): boereport
  (Reuters) - capacity assessment delayed, post-March targets to be decided
  at June 2027 meeting or earlier; Iraq warned it may leave if quota not
  raised; Novak: ~4mb/d Gulf oil still not reaching market; 7 members
  continue via JMMC. ainvest analysis - IEA Oct output 32.07 vs target
  34.45, effective spare capacity 0.45mb/d. wtbx/dailyfoxnews/kelofm same
  Reuters story - excluded.
- Hormuz: no new independent confirmation; same IRGC 2-tanker claim spreading
  with detail (newsoneusa: supertanker 2mbbl+ hit mine north of Khasab, 2nd
  tanker fire east of strait - vessels unnamed, no independent verification).
  NEW unconfirmed claim: Houthis threatened Sunday to strike Jeddah port and
  all Saudi Red Sea ports (retaliation claim for Ras Isa terminal strike -
  threat, not an attack; political.org tracker). thefreedompress/hathalyoum/
  jfeed are the same IRGC statement - excluded. Sirik fishing-boat US drone
  claim still unconfirmed.
- Sodrak: browser.open first try success (11:52 PT, crawl 19:52 UTC) -
  SAME revision as 08:49, no change (avg 4.8, median 5.0, 30 articles,
  distribution 5pt 28 / 2pt 2 = 144/30 = 4.8 verified; refs shown 29).
  Final integrated score 4.0 unchanged.
New refs 344-348 (5 refs; swiftedge [135] and ainvest OPEC freeze [323] already refs).
Distribution: 2pt 34, 3pt 233, 4pt 45, 5pt 16, 6pt 7, 7pt 2 = 337 (refs 336,
+1 carryover). Sum 1083, 1083/337 = 3.2136 -> 3.2; median position 169 -> 3pt.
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
assert len(refs) == 331 and refs[-1]['reference_id'] == 343, (len(refs), refs[-1]['reference_id'])
urls = {r['url'] for r in refs}
new_refs = [
    (344, 'Exit poll puts Spain’s conservatives and far right within reach of majority (Antigua Tribune — RTVE/Sigma Dos 출구조사: PP 131–136석·Vox 44–48석, 합계 175–184석 vs 과반 176석, PSOE 119–124석, Frente Amplio 10–11석)',
     'https://antiguatribune.com/exit-poll-puts-spains-conservatives-and-far-right-within-reach-of-majority/', 3),
    (345, 'Amid Record Voter Turnout, Spanish Conservatives On Track To Win Election As Another EU Socialist Falls (ZeroHedge — RTVE 출구조사 14:00 ET 업데이트: 우파 블록 최대 184석, 투표율 18:00 기준 68.1%, 6개 은행 프리뷰는 Feijóo 정부를 기본 시나리오로)',
     'https://www.zerohedge.com/political/spains-far-right-one-vote-power-and-socialist-sanchez-betting-it-all-women', 3),
    (346, 'OPEC+ agrees to delay oil capacity assessment (BOE Report — Reuters: 용량 평가 연기, 3월 이후 목표는 2027년 6월 회의 또는 더 이른 시점에 결정; 이라크, 쿼터 상향 안 되면 탈퇴 경고; Novak: 걸프 원유 약 4mb/d 여전히 시장에 도달 못 함; 7개국은 JMMC 협의 지속)',
     'https://boereport.com/2026/11/29/opec-agrees-to-delay-oil-capacity-assessment/', 3),
    (347, 'Two Tankers Hit Naval Mines in Strait of Hormuz (News One USA — IRGC 해군 주장: 일요일 새벽 유조선 2척 기뢰 피격·화재, 200만 배럴 이상 적재 초대형 유조선 Khasab 북쪽 피격; 선박명·국적·선원 상태 미공개, 독립 확인 불가 명시 — 미확인 주장)',
     'https://newsoneusa.com/two-tankers-hit-naval-mines-in-strait-of-hormuz-as-iran-warns-shipping-to-stay-out/', 2),
    (348, 'Iran War: Strait of Hormuz Live Tracker (Political.org — 후티, 일요일 Jeddah 항구와 모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장 — 미확인 주장); 해협 사실상 폐쇄 상태, IMO 확인 해상 사건 141건)',
     'https://political.org/strait-of-hormuz-tracker/', 3),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 336

OLD_DIST_START = '분석된 기사 수: 331개'
assert m['score_distribution'].startswith(OLD_DIST_START), 'dist head mismatch'
assert '2점: 33개, 3점: 229개' in m['score_distribution'], 'dist counts mismatch'
NEW_DIST = ('분석된 기사 수: 336개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 34개, 3점: 233개, 4점: 45개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '11:49 갱신에서 antiguatribune 스페인 출구조사·zerohedge 스페인 출구조사·boereport OPEC+ 용량 평가 연기·newsoneusa 호르무즈 IRGC 2척 주장·political.org 호르무즈 트래커 5개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 (swiftedge 주말 EUR/USD perp·ainvest OPEC+ 동결 분석은 이미 참조 기사라 제외; zarknews·next-edition의 \'공식 결과\' 주장은 서로 모순되고 잠정 결과 발표(12:00 PT) 전이라 미확인으로 제외; briefly.co 출구조사 보도는 antiguatribune·zerohedge와 동일 RTVE/Sigma Dos 조사라 제외; Instagram 출구조사 게시물은 소셜 출처라 제외; predictionmarketspicks Fed 트래커 13:00 ET 업데이트는 이미 참조된 동일 URL이라 제외; kurums·wsnext Fed 확률은 이미 참조라 제외; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌해 제외 유지; gate.com 프로필 글은 소셜 프로필 출처라 제외; thefreedompress·hathalyoum·jfeed 호르무즈 보도는 newsoneusa와 동일 IRGC 성명이라 제외; eigof 유가 표기는 Reuters 정산가와 충돌하는 2월물 혼동으로 제외; finimize 프랑스 스프레드 ~143bp는 이미 기록된 측정 기준 차이 범위라 제외; '
    '주: 분포 합계는 337개로 참조 336개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
m['score_distribution'] = NEW_DIST
m['average_score'] = 3.2
m['median_score'] = 3.0
# check: 2*34+3*233+4*45+5*16+6*7+7*2 = 1083; 1083/337 = 3.2136 -> 3.2; median position 169 -> 3점

SUM_PARA = ("<p><strong>11:49 PST 트리거 — 스페인 출구조사: PP 1위, PP+Vox 과반 턱걸이 (확정 아님); Sodrak 동일 리비전 재확인, 최종 통합 점수 4.0 유지:</strong> 금요일 종가·정산가 변경 없음, 주말 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉 2026-11-27 종가 1.0935 재확인, 고가 1.09866·저가 1.09312, 전일 종가 1.09692, -0.31%; 주말 indicative 1.0932–1.0948 — swiftedge perp 1.0945 (17:19 UTC, 범위 1.0932–1.0947, +0.08%) "
    "<a href='https://swiftedge.uk/eurusd/today' target='_blank'>[135]</a>, weekendmarkets Hyperliquid perp 1.0944 (17:50 UTC, 갭 +0.06% vs 종가 1.0937) "
    "<a href='https://weekendmarkets.site/weekend-forex/' target='_blank'>[342]</a>, ucapital 1.0940 "
    "<a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>, economies.com 1.0933, arincen 1.09470 — 정산가 아님; weekendmarkets의 종가 표기 1.0937은 제공자 차이로 기준값 1.0935 유지). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53) 유지. "
    "Brent 1월물 정산 $95.44·WTI $83.08 유지 — 주말 WTI perp $83.42 (+0.21%, 19:05 UTC)·Brent perp $90.76 (+0.07%, 2월물) "
    "<a href='https://weekendmarkets.site/weekend-oil-price/' target='_blank'>[343]</a>, energyreader 주말 Brent $95.27 (09:45 UTC 스냅샷 — 정산가 아님); financefeeds 기준 레벨: 상단 $98.06·하단 $92.57 "
    "<a href='https://financefeeds.com/brent-crude-oil-price-95-44-sunday-opec-plus-set-to-hold-q1-2027-output-bull-98-bear-92-57/' target='_blank'>[322]</a>; eigof의 WTI $83.33·Brent $90.76 표기는 Reuters 정산가와 충돌하는 2월물 혼동으로 제외. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 13:00 ET 업데이트도 09:00 ET와 동일 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6% (이미 참조 [58]/[121]/[151]); kurums ~99%·wsnext 95%는 이미 참조; Noodles Research 12:54 UTC 업데이트: FedWatch 98.6%, 2027년 7월까지 누적 +71.5bp, 1월 27일까지 2차 인상 64.4%, HY OAS 377bp·IG OAS 99bp 모두 1년 최고 "
    "<a href='https://noodlesresearch.com/research/macro-snapshot' target='_blank'>[338]</a>; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지; gate.com 프로필 글의 CME 궤적은 소셜 프로필 출처라 참조 추가 안 함). "
    "ECB 12월 인상 91–94.4% (OIS 94.4%; centralbank.watch 모델 기반 추정치 87.4% "
    "<a href='https://centralbank.watch/european-central-bank/' target='_blank'>[339]</a> — 방법론 차이로 별도 표기). 프랑스: 새 결정 없음 — S&P A+ 유지·전망 negative 재확인 (강등 아님); weex [334]·Talay [340] 이미 참조; PLF 상원 표결 12-09 예정. "
    "<strong>스페인 출구조사 (트리거):</strong> 투표 종료(20:00 CET, PT 11:00) 직후 RTVE/Sigma Dos 출구조사 발표 — PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위, Frente Amplio 10–11석 "
    "<a href='https://antiguatribune.com/exit-poll-puts-spains-conservatives-and-far-right-within-reach-of-majority/' target='_blank'>[344]</a>; zerohedge 14:00 ET 업데이트: 우파 블록 최대 184석 "
    "<a href='https://www.zerohedge.com/political/spains-far-right-one-vote-power-and-socialist-sanchez-betting-it-all-women' target='_blank'>[344]</a>; TVE 표기는 PP 129–134석 — 조사 간 범위 차이로 과반 여부는 확정 아님. zarknews의 '97.6% 개표, PP+Vox 191–197석' 주장과 next-edition의 'PP 과반 미달' 주장은 서로 모순되고 잠정 결과 발표(21:00 CET, PT 12:00) 전이라 미확인으로 제외 — 개표 결과가 아님. 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 후속 보도 — boereport (Reuters): 용량 평가 연기, 3월 이후 목표는 2027년 6월 회의 또는 더 이른 시점에 결정; 이라크는 쿼터 상향이 안 되면 탈퇴 경고; Novak: 걸프 원유 약 4mb/d 여전히 시장에 도달 못 함; 7개국은 JMMC 협의 지속 "
    "<a href='https://boereport.com/2026/11/29/opec-agrees-to-delay-oil-capacity-assessment/' target='_blank'>[344]</a>; ainvest 분석: IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d "
    "<a href='https://www.ainvest.com/news/opec-agreed-freeze-quotas-barrel-count-matters-0-45-million-day-2611/' target='_blank'>[323]</a>; wtbx·dailyfoxnews·kelofm은 동일 Reuters 보도라 제외. 신규 결정 없음. "
    "호르무즈 신규 독립 확인 사건 없음 — IRGC 일요일 아침 2척 기뢰 피격 주장의 확산만 확인 (newsoneusa: 200만 배럴 이상 적재 초대형 유조선 Khasab 북쪽 피격, 두 번째 유조선은 해협 동쪽에서 화재 — 선박명·국적·선원 상태 미공개, 독립 확인 불가 명시) "
    "<a href='https://newsoneusa.com/two-tankers-hit-naval-mines-in-strait-of-hormuz-as-iran-warns-shipping-to-stay-out/' target='_blank'>[344]</a>; thefreedompress·hathalyoum·jfeed는 동일 IRGC 성명이라 제외; 후티, 일요일 Jeddah 항구와 모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장 — 미확인 주장) "
    "<a href='https://political.org/strait-of-hormuz-tracker/' target='_blank'>[348]</a>; Sirik 어선 미 드론 피격 주장도 독립 확인 없어 미확인 유지. "
    "Sodrak 동일 리비전 재확인 — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인 (144/30 = 4.8). 최종 통합 점수 4.0 유지. "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 331개 → 336개. 주: 분포 합계 337개는 참조 336개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 있음 — 스페인 출구조사 브리프 발행.</p>")

SUM_TAIL = ('평균 3.2 유지·중앙값 3.0 유지, 참조 328개 → 331개. 주: 분포 합계 332개는 참조 331개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>')
m['summary'] = rep(m['summary'], SUM_TAIL, SUM_TAIL + '\n' + SUM_PARA, name='json summary')

RMS_PARA = ("<p><strong>11:49 PST 트리거 — 스페인 출구조사:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0932–1.0948 (정산가 아님; swiftedge perp 1.0945, 17:19 UTC; weekendmarkets perp 1.0944, 17:50 UTC). "
    "스페인 RTVE/Sigma Dos 출구조사 — PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위 — 확정 아님, 잠정 결과는 21:00 CET(PT 12:00)부터. "
    "OPEC+ 후속 보도만 확인 (용량 평가 연기·이라크 탈퇴 경고·Novak 4mb/d, 신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인, 후티 Jeddah 위협은 신규 미확인 주장으로 기록. Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>")
m['recent_market_summary'] = rep(m['recent_market_summary'],
    '스페인 투표 종료 직전 — 10:49 PT 현재 출구조사·결과 아직 없음, 잠정 결과는 21:00 CET(PT 12:00)부터. OPEC+ 후속 보도만 확인 (DeGolyer 용량 감사 세부, 신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — 같은 주장 확산만 확인. Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>',
    '스페인 투표 종료 직전 — 10:49 PT 현재 출구조사·결과 아직 없음, 잠정 결과는 21:00 CET(PT 12:00)부터. OPEC+ 후속 보도만 확인 (DeGolyer 용량 감사 세부, 신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — 같은 주장 확산만 확인. Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>11:49 PST 트리거 — 스페인 출구조사: PP 1위, PP+Vox 과반 턱걸이 (확정 아님); Sodrak 동일 리비전 재확인, 최종 통합 점수 4.0 유지:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "주말 indicative 1.0932–1.0948 (swiftedge Hyperliquid perp 1.0945, 17:19 UTC, 범위 1.0932–1.0947 <a href='https://swiftedge.uk/eurusd/today' target='_blank'>[135]</a>; weekendmarkets perp 1.0944, 17:50 UTC, 갭 +0.06% vs 종가 1.0937 <a href='https://weekendmarkets.site/weekend-forex/' target='_blank'>[342]</a>; ucapital 1.0940 <a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>; economies.com 1.0933; arincen 1.09470 — 정산가 아님); Finnhub 일봉 2026-11-27 종가 1.0935·고가 1.09866·저가 1.09312·전일 종가 1.09692 재확인; weekendmarkets의 종가 표기 1.0937은 제공자 차이로 기준값 1.0935 유지. "
    "주말 WTI perp $83.42 (+0.21%, 19:05 UTC)·Brent perp $90.76 (+0.07%, 2월물) <a href='https://weekendmarkets.site/weekend-oil-price/' target='_blank'>[343]</a>; energyreader 주말 Brent $95.27 (09:45 UTC 스냅샷 — 정산가 아님); financefeeds 기준 레벨 상단 $98.06·하단 $92.57 <a href='https://financefeeds.com/brent-crude-oil-price-95-44-sunday-opec-plus-set-to-hold-q1-2027-output-bull-98-bear-92-57/' target='_blank'>[322]</a>; eigof의 WTI $83.33·Brent $90.76 표기는 Reuters 정산가와 충돌하는 2월물 혼동으로 제외. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 13:00 ET 업데이트도 09:00 ET와 동일 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6% (이미 참조 [58]/[121]/[151]); kurums ~99%·wsnext 95%는 이미 참조; Noodles Research 12:54 UTC 업데이트: FedWatch 98.6%, 2027년 7월까지 누적 +71.5bp, 1월 27일까지 2차 인상 64.4%, HY OAS 377bp·IG OAS 99bp 모두 1년 최고 <a href='https://noodlesresearch.com/research/macro-snapshot' target='_blank'>[338]</a>; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%; centralbank.watch 모델 기반 추정치 87.4%, 2027년 누적 긴축 ~54bp <a href='https://centralbank.watch/european-central-bank/' target='_blank'>[339]</a> — 방법론 차이로 별도 표기); 유로존 플래시 HICP 12-01 (컨센서스 3.9%). "
    "프랑스: 새 결정 없음 — S&P A+ 유지·전망 negative 재확인 (강등 아님); weex [334]·Talay [340] 이미 참조; PLF 상원 표결 12-09 예정. "
    "스페인 출구조사 (트리거) — RTVE/Sigma Dos: PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위, Frente Amplio 10–11석 <a href='https://antiguatribune.com/exit-poll-puts-spains-conservatives-and-far-right-within-reach-of-majority/' target='_blank'>[344]</a>; zerohedge 14:00 ET 업데이트: 우파 블록 최대 184석, 6개 은행 프리뷰는 Feijóo 정부를 기본 시나리오로 <a href='https://www.zerohedge.com/political/spains-far-right-one-vote-power-and-socialist-sanchez-betting-it-all-women' target='_blank'>[344]</a>; TVE 표기는 PP 129–134석 — 조사 간 범위 차이로 과반 여부는 확정 아님; zarknews·next-edition의 '공식 결과' 주장은 서로 모순되고 잠정 결과 발표 전이라 미확인으로 제외; 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 후속 보도 — boereport (Reuters): 용량 평가 연기, 3월 이후 목표는 2027년 6월 회의 또는 더 이른 시점에 결정; 이라크는 쿼터 상향이 안 되면 탈퇴 경고; Novak: 걸프 원유 약 4mb/d 여전히 시장에 도달 못 함; 7개국은 JMMC 협의 지속 <a href='https://boereport.com/2026/11/29/opec-agrees-to-delay-oil-capacity-assessment/' target='_blank'>[344]</a>; ainvest 분석: IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d <a href='https://www.ainvest.com/news/opec-agreed-freeze-quotas-barrel-count-matters-0-45-million-day-2611/' target='_blank'>[323]</a>; wtbx·dailyfoxnews·kelofm은 동일 Reuters 보도라 제외. 신규 결정 없음 — 트리거 없음 (OPEC+). "
    "호르무즈 신규 독립 확인 사건 없음 — IRGC 일요일 아침 2척 기뢰 피격 주장의 확산만 확인 (newsoneusa: 200만 배럴 이상 적재 초대형 유조선 Khasab 북쪽 피격, 두 번째 유조선은 해협 동쪽에서 화재 — 선박명·국적·선원 상태 미공개, 독립 확인 불가 명시) <a href='https://newsoneusa.com/two-tankers-hit-naval-mines-in-strait-of-hormuz-as-iran-warns-shipping-to-stay-out/' target='_blank'>[344]</a>; 후티, 일요일 Jeddah 항구와 모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장 — 미확인 주장) <a href='https://political.org/strait-of-hormuz-tracker/' target='_blank'>[348]</a>; Sirik 어선 미 드론 피격 주장도 독립 확인 없어 미확인 유지. 신규 미확인 주장: 후티의 Jeddah 항구 타격 위협 (주장 수준, 공격 확인 아님). "
    "Sodrak 동일 리비전 재확인 — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인 (144/30 = 4.8). 최종 통합 점수 4.0 유지. "
    "주: 분포 합계 337개는 참조 336개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 있음 — 스페인 출구조사 브리프 발행.")
assert c['other_key_points'][-1].startswith('<strong>10:49 PST 재확인'), c['other_key_points'][-1][:60]
c['other_key_points'].append(OTHER_PT)

HORMUZ_APPEND = (" 11:49 PT: 같은 IRGC 2척 주장의 확산만 확인 — newsoneusa: 200만 배럴 이상 적재 초대형 유조선 Khasab 북쪽 피격, 두 번째 유조선은 해협 동쪽에서 화재 — 선박명·국적·선원 상태 미공개, 독립 확인 불가 명시 — 미확인 주장 유지. 신규 미확인 주장: 후티의 Jeddah 항구·모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장 — 공격이 아니라 위협 주장). thefreedompress·hathalyoum·jfeed는 동일 IRGC 성명이라 제외. Sirik 어선 미 드론 피격 주장도 독립 확인 없어 미확인 유지.")
OPEC_APPEND = (" <strong>11:49 PT 후속 보도 — boereport (Reuters): 용량 평가 연기, 3월 이후 목표는 2027년 6월 회의 또는 더 이른 시점에 결정; 이라크는 쿼터 상향이 안 되면 탈퇴 경고; Novak: 걸프 원유 약 4mb/d 여전히 시장에 도달 못 함; 7개국은 JMMC 협의 지속</strong> "
    "<a href='https://boereport.com/2026/11/29/opec-agrees-to-delay-oil-capacity-assessment/' target='_blank'>[344]</a>; ainvest 분석: IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d "
    "<a href='https://www.ainvest.com/news/opec-agreed-freeze-quotas-barrel-count-matters-0-45-million-day-2611/' target='_blank'>[323]</a>; wtbx·dailyfoxnews·kelofm은 동일 Reuters 보도라 제외. 신규 결정 없음 — 트리거 없음.")
SPAIN_APPEND = (" <strong>11:49 PT 트리거 — 출구조사 발표 (확정 아님): RTVE/Sigma Dos — PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위, Frente Amplio 10–11석</strong> "
    "<a href='https://antiguatribune.com/exit-poll-puts-spains-conservatives-and-far-right-within-reach-of-majority/' target='_blank'>[344]</a>; zerohedge 14:00 ET 업데이트: 우파 블록 최대 184석 "
    "<a href='https://www.zerohedge.com/political/spains-far-right-one-vote-power-and-socialist-sanchez-betting-it-all-women' target='_blank'>[344]</a>; TVE 표기는 PP 129–134석 — 조사 간 범위 차이로 과반 여부는 확정 아님. zarknews의 '97.6% 개표, PP+Vox 191–197석' 주장과 next-edition의 'PP 과반 미달' 주장은 서로 모순되고 잠정 결과 발표(21:00 CET, PT 12:00) 전이라 미확인으로 제외 — 개표 결과가 아님. 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후.")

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
print('JSON done: refs 336, avg 3.2, median 3.0')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-29 10:49 PST', '2026-11-29 11:49 PST', cnt=1, name='report ts')
h = rep(h, SUM_TAIL, SUM_TAIL + '\n' + SUM_PARA, name='html summary')
di = h.find('분석된 기사 수: 331개')
assert di > 0, 'html dist not found'
dj = h.find('평균·중앙값에는 영향 없음)', di) + len('평균·중앙값에는 영향 없음)')
h = h[:di] + NEW_DIST + h[dj:]
h = rep(h, '참조 기사 331개', '참조 기사 336개', name='html ref count')
r343 = [r for r in refs if r['reference_id'] == 343][0]
anchor_343 = f"<li><a href='{r343['url']}' target='_blank' rel='noopener'>[343] {r343['title']}</a></li>"
assert h.count(anchor_343) == 1, 'ref 343 li not found'
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h.replace(anchor_343, anchor_343 + '\n' + new_lis.rstrip('\n'), 1)
def insert_li_after(h, marker, new_li, name):
    assert h.count(marker) == 1, f'{name}: marker count {h.count(marker)}'
    i = h.find(marker)
    j = h.find('</li>', i)
    assert j > 0, f'{name}: no </li>'
    return h[:j+5] + '\n' + new_li + h[j+5:]
h = insert_li_after(h, '<li><strong>10:49 PST 재확인 — 트리거 없음:</strong>',
    '<li>' + RMS_PARA[3:-4] + '</li>', 'html RMS card')
h = insert_li_after(h, '<li><strong>10:49 PST 재확인 — 트리거 없음; Sodrak 동일 리비전 재확인, 최종 통합 점수 4.0 유지:</strong>',
    '<li>' + OTHER_PT + '</li>', 'html other card')
HORMUZ_TAIL = "Sirik 어선 미 드론 피격 주장(03:30, 2명 부상·1명 실종, 선주 Mahmoud Alafteh)도 독립 확인 없어 미확인 유지 — 신규 독립 확인 사건 없음."
h = rep(h, HORMUZ_TAIL + '</li>', HORMUZ_TAIL + HORMUZ_APPEND + '</li>', name='html Hormuz factor')
h = rep(h, 'boereport도 동일 Reuters 보도라 제외. 신규 결정 없음 — 트리거 없음.</li>',
        'boereport도 동일 Reuters 보도라 제외. 신규 결정 없음 — 트리거 없음.' + OPEC_APPEND + '</li>', name='html OPEC event')
h = rep(h, "10:49 PT 현재 투표 종료 11분 전 — 아직 출구조사·결과 없음. 최종 투표율·출구조사는 투표 종료(20:00 CET, PT 11:00) 직후 발표 예정; aheadofprint의 'PP-Vox 연정 구성' 기사는 예측시장 기반 미발생 시나리오라 결과로 채택하지 않음.",
        "10:49 PT 현재 투표 종료 11분 전 — 아직 출구조사·결과 없음. 최종 투표율·출구조사는 투표 종료(20:00 CET, PT 11:00) 직후 발표 예정; aheadofprint의 'PP-Vox 연정 구성' 기사는 예측시장 기반 미발생 시나리오라 결과로 채택하지 않음." + SPAIN_APPEND, name='html Spain event')
bi = h.find('eurusd-compare.html')
assert bi > 0 and bi < h.find('<header'), 'compare link banner missing before header'
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-29 10:49 PST', '2026-11-29 11:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 10:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 11:49 PST 확인)', name='index h2')
BRIEF = ("<li><strong>11/29 11:49 트리거 브리프 — 스페인 총선 출구조사: PP 1위, PP+Vox 과반 턱걸이 (확정 아님)</strong> — 투표 종료 직후 RTVE/Sigma Dos 출구조사: PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위, Frente Amplio 10–11석 — 출구조사일 뿐 확정 아님, 과반 여부는 잠정 결과(21:00 CET, PT 12:00) 이후 확인 필요. TVE 표기는 PP 129–134석. zarknews·next-edition의 '공식 결과' 주장은 서로 모순되고 잠정 결과 발표 전이라 미확인으로 제외. 8년 만의 PSOE 정권 교체 가능성, Vox의 첫 전국 연정 진입 가능성 — 월요일 EUR 개장 첫 반응. 금요일 종가 EUR/USD 1.0935·정산 Brent $95.44·WTI $83.08 유지 (정산가 변경 없음). 주말 indicative EUR/USD 1.0932–1.0948 (정산가 아님). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승). "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 13:00 ET 업데이트 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%). ECB 12월 인상 91–94.4% 유지 (OIS 94.4%). "
    "프랑스: S&P A+ 유지·전망 negative (강등 아님); OAT-Bund 138bp 기준 유지. OPEC+ 후속 보도만 확인 (용량 평가 연기·이라크 탈퇴 경고·Novak 4mb/d, 신규 결정 없음). 호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인, 후티 Jeddah 위협은 신규 미확인 주장으로 기록. "
    "<strong>Sodrak 재확인 (11:52 PT, 크롤 2026-11-29 19:52 UTC) — 08:49 리비전과 동일, 변경 없음: 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 확인 (144/30 = 4.8), 최종 통합 점수 4.0 유지.</strong> 정보 제공일 뿐 매매 조언이 아닙니다. 실시간 시세는 직접 확인하세요.</li>")
idx = rep(idx, '<h2>브리프 (최신순)</h2>\n<ul>\n', '<h2>브리프 (최신순)</h2>\n<ul>\n' + BRIEF + '\n', name='index brief insert')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
assert feed.count('Sun, 29 Nov 2026 18:49:00 GMT') == 2, 'expected 2x 18:49 (channel + snapshot)'
feed = feed.replace('Sun, 29 Nov 2026 18:49:00 GMT', 'Sun, 29 Nov 2026 19:49:00 GMT', 2)
assert feed.count('Sun, 29 Nov 2026 19:49:00 GMT') == 2
assert 'currency-updates-2026-11-29-opec-full-meeting' in feed and 'Sun, 29 Nov 2026 16:49:00 GMT' in feed, '08:49 trigger item pubDate must stay 16:49'
assert 'currency-updates-2026-11-29-opec-q1-freeze' in feed and 'Sun, 29 Nov 2026 15:49:00 GMT' in feed, '07:49 trigger item pubDate must stay 15:49'
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '10:49 PST 재확인' in old_inner, 'snapshot desc anchor missing'
def repd(old, new, name):
    global old_inner
    assert old_inner.count(old) == 1, f'{name}: count {old_inner.count(old)} for {old[:60]!r}'
    old_inner = old_inner.replace(old, new)
repd('10:49 PST 재확인 — 트리거 없음:', '11:49 PST 트리거 — 스페인 출구조사 (PP 1위, PP+Vox 과반 턱걸이 — 확정 아님):', 'desc trigger head')
repd('주말 indicative 1.0933–1.0948 — weekendmarkets Hyperliquid perp 1.0944 (17:50 UTC, 갭 +0.06% vs 종가 1.0937), ucapital 1.0940, economies.com 1.0933 (11월 29일 10:30 UTC), arincen 1.09470 — 정산가 아님;',
     '주말 indicative 1.0932–1.0948 — swiftedge perp 1.0945 (17:19 UTC, 범위 1.0932–1.0947, +0.08%), weekendmarkets Hyperliquid perp 1.0944 (17:50 UTC, 갭 +0.06% vs 종가 1.0937), ucapital 1.0940, economies.com 1.0933 (11월 29일 10:30 UTC), arincen 1.09470 — 정산가 아님;', 'desc indicative')
repd('주말 Brent perp $90.33 (-0.39% vs 금요일 perp 종가 $90.69, 2월물)·WTI perp $83.08 (-0.20% vs 금요일 5시 NYMEX 종가)',
     '주말 WTI perp $83.42 (+0.21%, 19:05 UTC)·Brent perp $90.76 (+0.07%, 2월물)', 'desc oil perp')
repd('FrenzyCap 라이브 99% — 선물 내재, Kalshi 97%·Polymarket 96%;',
     'predictionmarketspicks 13:00 ET 업데이트 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; FrenzyCap 라이브 99% — 선물 내재;', 'desc Fed')
repd('<strong>스페인 투표 종료 직전 — 결과 아직 없음:</strong> 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00) — 10:49 PT 확인 시점에는 출구조사·결과 아직 없음;',
     '<strong>스페인 출구조사 발표 (트리거, 확정 아님):</strong> 투표 종료(20:00 CET, PT 11:00) 직후 RTVE/Sigma Dos 출구조사 — PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위, Frente Amplio 10–11석; TVE 표기는 PP 129–134석으로 조사 간 범위 차이 있어 과반 여부는 확정 아님; zarknews의 \'97.6% 개표, PP+Vox 191–197석\' 주장과 next-edition의 \'PP 과반 미달\' 주장은 서로 모순되고 잠정 결과 발표 전이라 미확인으로 제외; 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00);', 'desc Spain head')
repd('출구조사 투표 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후;',
     '잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후;', 'desc Spain results')
repd('Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상.',
     'Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상. 후속 보도 — boereport (Reuters): 용량 평가 연기, 3월 이후 목표는 2027년 6월 회의 또는 더 이른 시점에 결정; 이라크는 쿼터 상향이 안 되면 탈퇴 경고; Novak: 걸프 원유 약 4mb/d 여전히 시장에 도달 못 함; 7개국은 JMMC 협의 지속. ainvest 분석: IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d.', 'desc OPEC followup')
repd('IRGC 일요일 아침 2척 기뢰 피격 주장은 Sputnik·Tasnim 경유로 확산, apkwonders도 독립 확인 불가 명시 — 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지;',
     'IRGC 일요일 아침 2척 기뢰 피격 주장은 Sputnik·Tasnim·Xinhua 경유로 확산, newsoneusa도 독립 확인 불가 명시 — 200만 배럴 이상 적재 초대형 유조선 Khasab 북쪽 피격, 두 번째 유조선은 해협 동쪽에서 화재; 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지;', 'desc Hormuz IRGC')
repd('후티 Jeddah 항구 위협 보도도 독립 확인 없어 미확인 주장 유지;',
     '후티의 일요일 Jeddah 항구·모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장)도 독립 확인 없어 미확인 주장 유지;', 'desc Hormuz Houthi')
repd('<strong>Sodrak 동일 리비전 재확인 (10:51 PT, 크롤 2026-11-29 18:51 UTC)',
     '<strong>Sodrak 동일 리비전 재확인 (11:52 PT, 크롤 2026-11-29 19:52 UTC)', 'desc Sodrak')
repd('다음 촉매: 스페인 총선 결과 11-29 저녁 (잠정 21:00 CET), 독일 CPI 11-30,',
     '다음 촉매: 스페인 총선 잠정 결과 11-29 21:00 CET(PT 12:00)·공식 결과 23:00 UTC(PT 15:00), 독일 CPI 11-30,', 'desc catalysts')
feed = feed[:di+len('<description>')] + old_inner + feed[dj:]
NEW_ITEM = ("""    <item>
      <title>스페인 총선 출구조사 — PP 1위, PP+Vox 과반 턱걸이 (확정 아님)</title>
      <link>https://antiguatribune.com/exit-poll-puts-spains-conservatives-and-far-right-within-reach-of-majority/</link>
      <guid isPermaLink="false">currency-updates-2026-11-29-spain-exit-poll</guid>
      <pubDate>Sun, 29 Nov 2026 19:49:00 GMT</pubDate>
      <description>RTVE/Sigma Dos 출구조사 (투표 종료 직후 발표): PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위, Frente Amplio 10–11석 — 출구조사일 뿐 확정 아님, 과반 여부는 잠정 결과(21:00 CET, PT 12:00) 이후 확인 필요. TVE 표기는 PP 129–134석으로 조사 간 범위 차이 있음. zarknews·next-edition의 '공식 결과' 주장은 서로 모순되고 잠정 결과 발표 전이라 미확인으로 제외. 8년 만의 PSOE 정권 교체 가능성, Vox의 첫 전국 연정 진입 가능성 — 월요일 EUR 개장 첫 반응. 금요일 종가 EUR/USD 1.0935·정산 Brent $95.44·WTI $83.08 유지 (정산가 변경 없음). 정보 제공일 뿐 매매 조언이 아닙니다. 실시간 시세는 직접 확인하세요.</description>
    </item>
""")
anchor = "    <item>\n      <title>OPEC+ 7개국, 2027년 Q1 생산 동결 공식 성명 — 전체 회의는 진행 중</title>"
assert anchor in feed, 'OPEC Q1 anchor missing'
feed = feed.replace(anchor, NEW_ITEM + anchor, 1)
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-29 10:49 PST', '2026-11-29 11:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '최근 재확인:</strong> 2026-11-29 10:49–10:51 PT — Sodrak 08:49 리비전과 동일, 변경 없음 (평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인) · 트리거 없음 (자세한 기록은 맨 아래 변경 로그)',
    '최근 재확인:</strong> 2026-11-29 11:49–11:52 PT — Sodrak 08:49 리비전과 동일, 변경 없음 (평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인) · 트리거 있음: 스페인 출구조사 (PP 1위, PP+Vox 과반 턱걸이 — 확정 아님) (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
cmp_ = rep(cmp_, '2026-11-29 18:51 UTC 크롤 기준 동일 리비전 재확인', '2026-11-29 19:52 UTC 크롤 기준 동일 리비전 재확인', cnt=2, name='compare crawl')
cmp_ = rep(cmp_,
    '<td>2026-11-29 (본문 표시, 2026-11-29 18:51 UTC 크롤 재확인)</td><td><span class="warn">날짜 다름</span> — B는 08:49 리비전과 동일(10:49 재확인), A는 금요일 거래일 기준 유지</td>',
    '<td>2026-11-29 (본문 표시, 2026-11-29 19:52 UTC 크롤 재확인)</td><td><span class="warn">날짜 다름</span> — B는 08:49 리비전과 동일(11:49 재확인), A는 금요일 거래일 기준 유지</td>', name='compare date row')
old_a = ("기사 331개 (10:49 갱신: qncnews OPEC+ 용량 감사·weekendmarkets 주말 EUR/USD indicative·weekendmarkets 주말 유가 perp 3개 추가; theworldopinion 호르무즈 종합·financefeeds Brent 기준 레벨은 이미 참조라 제외; boereport는 qncnews와 동일 Reuters 보도라 제외; cryptonews.net은 weex와 동일 보도라 제외; aheadofprint 스페인 연정 기사는 예측시장 기반 미발생 시나리오라 제외; "
    "주: 분포 합계 332개는 참조 331개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
new_a = ("기사 336개 (11:49 갱신: antiguatribune 스페인 출구조사·zerohedge 스페인 출구조사·boereport OPEC+ 용량 평가 연기·newsoneusa 호르무즈 IRGC 2척 주장·political.org 호르무즈 트래커 5개 추가; swiftedge 주말 EUR/USD perp·ainvest OPEC+ 동결 분석은 이미 참조라 제외; briefly.co 출구조사 보도는 antiguatribune·zerohedge와 동일 RTVE/Sigma Dos 조사라 제외; Instagram 출구조사 게시물은 소셜 출처라 제외; predictionmarketspicks Fed 트래커 13:00 ET 업데이트는 이미 참조된 동일 URL이라 제외; kurums·wsnext Fed 확률은 이미 참조라 제외; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌해 제외 유지; gate.com 프로필 글은 소셜 프로필 출처라 제외; thefreedompress·hathalyoum·jfeed 호르무즈 보도는 newsoneusa와 동일 IRGC 성명이라 제외; eigof 유가 표기는 Reuters 정산가와 충돌하는 2월물 혼동으로 제외; "
    "주: 분포 합계 337개는 참조 336개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
cmp_ = rep(cmp_, old_a, new_a, name='compare A cell')
cmp_ = rep(cmp_,
    '10:49 재확인 — 동일 리비전, 변경 없음)',
    '10:49 재확인 — 동일 리비전, 변경 없음; 11:49 재확인 — 동일 리비전, 변경 없음)', name='compare B cell')
cmp_ = rep(cmp_,
    '분포 합계 332개 vs 표기 기사 수 331개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1069/332 = 3.22 → 3.2)',
    '분포 합계 337개 vs 표기 기사 수 336개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1083/337 = 3.21 → 3.2)', name='compare consistency A')
cmp_ = rep(cmp_,
    '<td>331개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>',
    '<td>336개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>', name='compare src A')
cmp_ = rep(cmp_,
    '09:49 재확인(크롤 17:50 UTC)과 10:49 재확인(크롤 18:51 UTC)에서 변경이 없었고',
    '10:49 재확인(크롤 18:51 UTC)과 11:49 재확인(크롤 19:52 UTC)에서 변경이 없었고', name='final conclusion')
cmp_ = rep(cmp_,
    '10:49 갱신에서 A 평균 3.2 유지, 참조 328개 → 331개)',
    '11:49 갱신에서 A 평균 3.2 유지, 참조 331개 → 336개)', name='final conclusion refs')
cmp_ = rep(cmp_,
    '스페인 투표 종료(20:00 CET, PT 11:00) 직전 — 10:49 PT 확인 시점에는 출구조사·결과 아직 없음; 2차 투표율 68.14% (1979년 이후 해당 시각 최고 기록) 유지, 잠정 결과는 21:00 CET(PT 12:00)부터.',
    '스페인 RTVE/Sigma Dos 출구조사 — PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위 — 확정 아님, 잠정 결과는 21:00 CET(PT 12:00)부터; 2차 투표율 68.14% (1979년 이후 해당 시각 최고 기록).', name='final trading')
cmp_ = rep(cmp_,
    '신규 독립 확인 사건 없음.</li>',
    '신규 독립 확인 사건 없음. 11:49 추가: 같은 IRGC 2척 주장의 확산만 확인 — newsoneusa: 200만 배럴 이상 적재 초대형 유조선 Khasab 북쪽 피격, 두 번째 유조선은 해협 동쪽에서 화재 — 선박명·국적·선원 상태 미공개, 독립 확인 불가 명시 — 미확인 주장 유지. 신규 미확인 주장: 후티의 Jeddah 항구·모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장 — 공격이 아니라 위협 주장).</li>', name='final down hormuz')
cmp_ = rep(cmp_,
    '<strong>10:49 PT 후속 보도 — QNC News: DeGolyer and MacNaughton 용량 감사(이라크 평가 ~4.9mb/d)를 2027년 생산 기준의 참고자료로 승인, 목표 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점)로 연기; boereport도 동일 Reuters 보도라 제외. 신규 결정 없음 — 트리거 없음.</strong></li>',
    '<strong>10:49 PT 후속 보도 — QNC News: DeGolyer and MacNaughton 용량 감사(이라크 평가 ~4.9mb/d)를 2027년 생산 기준의 참고자료로 승인, 목표 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점)로 연기; boereport도 동일 Reuters 보도라 제외. 신규 결정 없음 — 트리거 없음.</strong> <strong>11:49 PT 후속 보도 — boereport (Reuters): 용량 평가 연기, 3월 이후 목표는 2027년 6월 회의 또는 더 이른 시점에 결정; 이라크는 쿼터 상향이 안 되면 탈퇴 경고; Novak: 걸프 원유 약 4mb/d 여전히 시장에 도달 못 함; 7개국은 JMMC 협의 지속; ainvest 분석: IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d. 신규 결정 없음 — 트리거 없음.</strong></li>', name='compare events li')
LOG = ('<div class="alert"><strong>11:49 PST 트리거 — 스페인 출구조사 (2026-11-29, 크롤 19:52 UTC):</strong> Sodrak browser.open 첫 시도 성공, <strong>08:49 리비전과 동일, 변경 없음</strong> — 보고서 날짜 2026-11-29 본문 표시, 평균 4.8·중앙값 5.0 유지·범위 2–10·30개 기사, 점수 분포 표시 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 재확인). 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 유지. 최종 통합 점수 4.0 유지. 우리 보고서 변경 사항: 참조 331개 → <strong>336개</strong> (antiguatribune 스페인 출구조사·zerohedge 스페인 출구조사·boereport OPEC+ 용량 평가 연기·newsoneusa 호르무즈 IRGC 2척 주장·political.org 호르무즈 트래커 5개 추가; swiftedge 주말 EUR/USD perp·ainvest OPEC+ 동결 분석은 이미 참조라 제외), 평균 3.2·중앙값 3.0 유지. '
    '<strong>스페인 출구조사 (트리거):</strong> RTVE/Sigma Dos — PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위 — 출구조사일 뿐 확정 아님, 잠정 결과 21:00 CET(PT 12:00)부터. zarknews·next-edition의 \'공식 결과\' 주장은 서로 모순되고 잠정 결과 발표 전이라 미확인으로 제외. Sodrak의 08:49 리비전은 출구조사 발표 전 내용이라 스페인 출구조사 미반영 — 우리 보고서만 반영. OPEC+ 후속 보도만 확인 (용량 평가 연기·이라크 탈퇴 경고·Novak 4mb/d, 신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인, 후티 Jeddah 위협은 신규 미확인 주장으로 기록.</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
