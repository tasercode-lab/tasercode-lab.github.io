# -*- coding: utf-8 -*-
"""Hourly update 2026-11-29 09:49 PST. Pattern follows update_0849.py.
New material since 08:49:
- NO TRIGGER. OPEC+ concluded (08:49 briefed); only follow-up analyses since.
- Spain 2nd turnout PUBLISHED: 18:00 CET 68.14% (El Mundo prelim via
  europeacontrecourant live blog [320], already a ref), vs 53.12% in 2023
  (+15.02pp), record at that hour since 1979 (prev 63.45% in 1996). Postal
  voting down 59% (1.0m vs 2.5m) partly explains in-person surge. Voting
  closes 20:00 CET (11:00 PT), exit poll at close, first provisional results
  21:00 CET (12:00 PT), official after 23:00 UTC (15:00 PT). No results yet.
- OPEC+ follow-ups (same concluded meeting, no new decision): wncy Reuters -
  Iraq held up capacity assessment, 7 members continue via JMMC, no new
  meeting date for the seven; theinsightinternational - shipping/insurance
  costs >1/3 of commodity value, Iraq Oct output 4.49mb/d vs target 4.43mb/d;
  Rystad 'bought time' quote (in [331]).
- Fed odds unchanged ~94-99% (predictionmarketspicks 09:00 ET Nov 29 same;
  kurums ~99%); noodlesresearch adds cumulative path: FedWatch 98.6%,
  +71.5bp through Jul 2027, 64.4% second hike by Jan 27.
- ECB OIS 94.4% unchanged; centralbank.watch model-based 87.4% (EUR STIR
  curve), ~54bp total tightening - noted separately, methodology differs.
- France: talayinsight - all three agencies now negative outlook, spread
  143.7bp (Investing.com), 165.5bp Oct 30, 10Y topped 5.14% in Oct.
- EUR/USD: Finnhub daily candle 2026-11-27 close 1.0935 re-confirmed
  (open 1.09701, high 1.09866, low 1.09312, prev close 1.09692, -0.31%).
  Weekend indicative 1.0933-1.0947 unchanged. Gerchik weekly macro added.
- Hormuz: no new independent confirmation; same claims spreading only
  (omannews ANI Artesh 23:00 detail = [290] same event; theworldopinion,
  jfeed, devdiscourse Tasnim [302] same event). No new refs.
- Sodrak: browser.open first try success (09:50 PT, crawl 17:50 UTC) -
  SAME revision as 08:49, no change (avg 4.8, median 5.0, 30 articles,
  distribution 5pt 28 / 2pt 2 = 144/30 = 4.8 verified; refs shown 29).
  Final integrated score 4.0 unchanged.
New refs 335-340, all score 3. Distribution: 2pt 33, 3pt 226, 4pt 45, 5pt 16,
6pt 7, 7pt 2 = 329 (refs 328, +1 carryover). Sum 1060, 1060/329 = 3.22 -> 3.2;
median position 165 -> 3pt. Avg 3.2, median 3.0 maintained."""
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
assert len(refs) == 322 and refs[-1]['reference_id'] == 334, (len(refs), refs[-1]['reference_id'])
urls = {r['url'] for r in refs}
new_refs = [
    (335, 'Gerchik & Co Weekly Macroeconomic Highlights Nov 23–27 2026 (DXY ~103.7 부근, EUR/USD $1.10 아래 압박, 프랑스 Q3 GDP -0.2%·독일 실업 상승, OPEC+ 일요일 회의)',
     'https://gerchik-trade.com/en/analytics/fundamental-analysis/weekly-macroeconomic-highlights-november-23-november-27-2026', 3),
    (336, 'OPEC+ fails to make progress on key 2027 decisions as rifts emerge (Reuters via WNCY — 이라크 용량 감사 이의, 7개국 JMMC 협의 지속·새 회의 날짜 없음)',
     'https://wncy.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/', 3),
    (337, 'OPEC+ delays capacity review after Iraq objects and puts off 2027 output decision until June (The Insight International — 해운·보험 비용 원자재 가치의 1/3 초과, 이라크 10월 생산 4.49mb/d vs 목표 4.43mb/d)',
     'https://theinsightinternational.com/opec-plus-delays-capacity-review-2027-output-decision-june-november-29/', 3),
    (338, 'Macro Snapshot (Noodles Research — FedWatch 12월 +25bp 98.6%, 2027년 7월까지 누적 +71.5bp, 1월 27일까지 2차 인상 64.4%)',
     'https://noodlesresearch.com/research/macro-snapshot', 3),
    (339, 'ECB Watch Tool (Central Bank Watch — 12월 17일 인상 87.4% 모델 기반 추정, 2027년 누적 긴축 ~54bp)',
     'https://centralbank.watch/european-central-bank/', 3),
    (340, "S&P turns France's outlook negative as the economy slips into recession (Talay Insight — 3대 기관 모두 전망 negative, 스프레드 143.7bp, 10월 30일 165.5bp, 10년물 10월 최고 5.14%)",
     'https://www.talayinsight.com/en/olay/sp-fransanin-gorunumunu-negatife-cevirdi-ekonomi-teknik-resesyona-girdi/', 3),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 328

m['score_distribution'] = ('분석된 기사 수: 328개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 33개, 3점: 226개, 4점: 45개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '09:49 갱신에서 gerchik 주간 매크로·wncy Reuters OPEC+ 후속·theinsightinternational OPEC+ 용량 감사·noodlesresearch FedWatch 누적 경로·centralbank.watch ECB 모델 확률·talayinsight 프랑스 3대 기관 전망 6개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 '
    '(khodakhah 주간 스코어카드·ucapital 유럽 매크로 주간·arincen·naif.ae·economies.com 주말 indicative는 이미 참조 기사라 제외; okaynews·devdiscourse는 newscentraltv·wncy와 동일 Reuters 보도라 제외; seekingalpha OPEC+ 후속도 동일 Reuters 보도라 제외; '
    '주: 분포 합계는 329개로 참조 328개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
m['average_score'] = 3.2
m['median_score'] = 3.0
# check: 2*33+3*226+4*45+5*16+6*7+7*2 = 1060; 1060/329 = 3.222 -> 3.2; median position 165 -> 3점

SUM_PARA = ("<p><strong>09:49 PST 재확인 — 트리거 없음; Sodrak 동일 리비전 재확인, 최종 통합 점수 4.0 유지:</strong> 금요일 종가·정산가 변경 없음, 주말 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉 2026-11-27 종가 1.0935 재확인, 고가 1.09866·저가 1.09312, 전일 종가 1.09692, -0.31%; 주말 indicative 1.0933–1.0947 — weekendmarkets Hyperliquid perp 1.0943 (10:50 ET, 갭 +0.05%) "
    "<a href='https://weekendmarkets.site/weekend-dxy/' target='_blank'>[63]</a>, arincen 1.09470, ucapital 1.0940 "
    "<a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>, economies.com 1.0933, naif.ae 1.0939 — 정산가 아님; khodakhah 주간 스코어카드의 1.0933 표기는 제공자 차이로 기준값 1.0935 유지). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53) 유지. Gerchik 주간 매크로: DXY ~103.7 부근, EUR/USD $1.10 아래 압박, 프랑스 Q3 GDP -0.2%·독일 실업 상승 "
    "<a href='https://gerchik-trade.com/en/analytics/fundamental-analysis/weekly-macroeconomic-highlights-november-23-november-27-2026' target='_blank'>[335]</a>. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 11월 29일 09:00 ET 업데이트 동일 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; Noodles Research: FedWatch 98.6%, 2027년 7월까지 누적 +71.5bp, 1월 27일까지 2차 인상 64.4% "
    "<a href='https://noodlesresearch.com/research/macro-snapshot' target='_blank'>[338]</a>; Odaily/TradingView의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지). "
    "ECB 12월 인상 91–94.4% (OIS 94.4%; centralbank.watch 모델 기반 추정치 87.4%, 2027년 누적 긴축 ~54bp "
    "<a href='https://centralbank.watch/european-central-bank/' target='_blank'>[339]</a> — 방법론 차이로 별도 표기). 프랑스: S&P A+ 유지·전망 negative 재확인 (강등 아님); Talay Insight — 3대 기관 모두 전망 negative, 스프레드 143.7bp (Investing.com 기준), 10월 30일 165.5bp에서 축소, 10년물 10월 최고 5.14% "
    "<a href='https://www.talayinsight.com/en/olay/sp-fransanin-gorunumunu-negatife-cevirdi-ekonomi-teknik-resesyona-girdi/' target='_blank'>[340]</a> — 기준값 138bp는 BdF 기준 유지; PLF 상원 표결 12-09 예정. "
    "<strong>스페인 2차 투표율 발표 완료 — 18:00 기준 68.14% (El Mundo 잠정, europeacontrecourant 라이브 <a href='https://europeacontrecourant.eu/en/spanish-elections-2026-live/' target='_blank'>[320]</a>), 2023년 동기 53.12% 대비 +15.02pp, 1979년 이후 해당 시각 최고 기록 (종전 1996년 63.45%); 우편투표는 59% 감소(100만 vs 250만)로 대면 투표 급증의 일부 설명. 투표 종료 20:00 CET(PT 11:00), 출구조사 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터 — 결과 없음, 트리거 아님.</strong> "
    "OPEC+ 후속 보도 — Reuters(wncy): 이라크가 용량 감사 이의로 핵심 결정 진전 없음, 7개국은 JMMC 협의 지속, 새 회의 날짜 없음 "
    "<a href='https://wncy.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/' target='_blank'>[336]</a>; Insight: 해운·보험 비용이 원자재 가치의 1/3 초과, 이라크 10월 생산 4.49mb/d vs 목표 4.43mb/d "
    "<a href='https://theinsightinternational.com/opec-plus-delays-capacity-review-2027-output-decision-june-november-29/' target='_blank'>[337]</a>; Rystad '시간 벌기' 평가 ([331] 기사 내). 신규 결정 없음 — 트리거 없음. "
    "호르무즈 신규 독립 확인 사건 없음 — omannews(ANI)의 Artesh 23:00 주장 세부(3척 진입·1척 피격)도 [290]과 동일 사건; theworldopinion·jfeed·devdiscourse Tasnim [302] 모두 동일 사건 재보도 — 신규 미확인 주장 없음. "
    "Sodrak 동일 리비전 재확인 — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인 (144/30 = 4.8). 최종 통합 점수 4.0 유지. "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 322개 → 328개. 주: 분포 합계 329개는 참조 328개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>")

m['summary'] = rep(m['summary'],
    '주: 분포 합계 323개는 참조 322개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기 — 새 브리프 발행.</p>',
    '주: 분포 합계 323개는 참조 322개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기 — 새 브리프 발행.</p>\n' + SUM_PARA, name='json summary')

RMS_PARA_0849 = ("<p><strong>08:49 PST 재확인 — 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0947 (정산가 아님). 스페인 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30) 예정 (이번 실행 시점 기준 아직 미발표). "
    "OPEC+ 42차 각료회의 종료 — MSC 평가 승인, 신규 쿼터 결정 2027년 6월 6일로 연기, 7개국 Q1 동결 확정. United Fidelity Bank 파산은 AP·CNN·FDIC/OCC로 독립 확인 완료. 호르무즈 신규 독립 확인 사건 없음 — Artesh·IRGC 주장 모두 미확인 유지. Sodrak 새 리비전 — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 확인, 최종 통합 점수 4.0으로 변경.</p>")
RMS_PARA = ("<p><strong>09:49 PST 재확인 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0947 (정산가 아님). 스페인 2차 투표율 68.14%로 1979년 이후 최고 기록 — 잠정 결과는 21:00 CET(PT 12:00)부터. "
    "OPEC+ 후속 보도만 확인 (신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — 같은 주장 확산만 확인. Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>")
m['recent_market_summary'] = rep(m['recent_market_summary'], RMS_PARA_0849, RMS_PARA_0849 + '\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>09:49 PST 재확인 — 트리거 없음; Sodrak 동일 리비전 재확인, 최종 통합 점수 4.0 유지:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "주말 indicative 1.0933–1.0947 (weekendmarkets Hyperliquid perp 1.0943, 갭 +0.05% <a href='https://weekendmarkets.site/weekend-dxy/' target='_blank'>[63]</a>; arincen 1.09470; ucapital 1.0940 <a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>; economies.com 1.0933; naif.ae 1.0939 — 정산가 아님); Finnhub 일봉 2026-11-27 종가 1.0935·고가 1.09866·저가 1.09312·전일 종가 1.09692 재확인; khodakhah 주간 스코어카드의 금요일 종가 표기 1.0933은 제공자 차이로 기준값 1.0935 유지. "
    "Gerchik 주간 매크로: DXY ~103.7 부근, EUR/USD $1.10 아래 압박 <a href='https://gerchik-trade.com/en/analytics/fundamental-analysis/weekly-macroeconomic-highlights-november-23-november-27-2026' target='_blank'>[335]</a>. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 11월 29일 09:00 ET 업데이트 동일 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; Noodles Research: FedWatch 98.6%, 2027년 7월까지 누적 +71.5bp, 1월 27일까지 2차 인상 64.4% <a href='https://noodlesresearch.com/research/macro-snapshot' target='_blank'>[338]</a>; Odaily/TradingView의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%; centralbank.watch 모델 기반 추정치 87.4%, 2027년 누적 긴축 ~54bp <a href='https://centralbank.watch/european-central-bank/' target='_blank'>[339]</a> — 방법론 차이로 별도 표기); 유로존 플래시 HICP 12-01 (컨센서스 3.9%). "
    "프랑스: S&P A+ 유지·전망 negative 재확인 (강등 아님); Talay Insight — 3대 기관 모두 전망 negative, 스프레드 143.7bp (Investing.com 기준), 10월 30일 165.5bp에서 축소, 10년물 10월 최고 5.14% <a href='https://www.talayinsight.com/en/olay/sp-fransanin-gorunumunu-negatife-cevirdi-ekonomi-teknik-resesyona-girdi/' target='_blank'>[340]</a> — 기준값 138bp는 BdF 기준 유지; PLF 상원 표결 12-09 예정. "
    "스페인 투표 진행 중 — 2차 투표율 발표 완료: 18:00 기준 68.14% (El Mundo 잠정, europeacontrecourant 라이브 <a href='https://europeacontrecourant.eu/en/spanish-elections-2026-live/' target='_blank'>[320]</a>), 2023년 동기 53.12% 대비 +15.02pp, 1979년 이후 해당 시각 최고 기록 (종전 1996년 63.45%); 우편투표는 59% 감소(100만 vs 250만)로 대면 투표 급증의 일부 설명 — 투표 종료 20:00 CET(PT 11:00), 출구조사 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 후속 보도 — Reuters(wncy): 이라크가 용량 감사 이의로 핵심 결정 진전 없음, 7개국은 JMMC 협의 지속, 새 회의 날짜 없음 <a href='https://wncy.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/' target='_blank'>[336]</a>; Insight: 해운·보험 비용이 원자재 가치의 1/3 초과, 이라크 10월 생산 4.49mb/d vs 목표 4.43mb/d <a href='https://theinsightinternational.com/opec-plus-delays-capacity-review-2027-output-decision-june-november-29/' target='_blank'>[337]</a>; Rystad '시간 벌기' 평가 ([331] 기사 내); 2027년 전체 쿼터는 6월까지 미정; IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d; 주말 Brent 선물 ~$95.27 (정산가 아님), 화면 Brent ~$90.84는 2월물 가격 — 1월물 정산 $95.44와 혼동 금지, 1월물은 11월 30일(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — omannews(ANI)의 Artesh 23:00 주장 세부(3척 진입·1척 피격)도 [290]과 동일 사건; theworldopinion·jfeed·devdiscourse Tasnim [302] 모두 동일 사건 재보도 — 신규 미확인 주장 없음. "
    "Sodrak 동일 리비전 재확인 — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인 (144/30 = 4.8). 최종 통합 점수 4.0 유지. "
    "주: 분포 합계 329개는 참조 328개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.")
assert c['other_key_points'][-1].startswith('<strong>08:49 PST 재확인'), c['other_key_points'][-1][:60]
c['other_key_points'].append(OTHER_PT)

def find_factor(lst, prefix):
    for i, f in enumerate(lst):
        if f.startswith(prefix):
            return i
    raise AssertionError('not found: ' + prefix)
i = find_factor(c['eur_usd_down_factors'], '<strong>호르무즈 미확인 주장 확산')
c['eur_usd_down_factors'][i] += (" 09:49 PT 현재 같은 주장의 확산만 확인 — omannews(ANI)의 Artesh 23:00 주장 세부(3척 진입·1척 피격)도 [290]과 동일 사건; theworldopinion·jfeed·devdiscourse Tasnim [302] 모두 동일 사건 재보도 — 신규 미확인 주장 없음.")
i = find_factor(c['eur_usd_down_factors'], '<strong>S&amp;P 전망 negative')
c['eur_usd_down_factors'][i] += (" 09:49 PT: Talay Insight — 3대 기관 모두 전망 negative, 스프레드 143.7bp (Investing.com 기준), 10월 30일 165.5bp에서 축소, 10년물 10월 최고 5.14% "
    "<a href='https://www.talayinsight.com/en/olay/sp-fransanin-gorunumunu-negatife-cevirdi-ekonomi-teknik-resesyona-girdi/' target='_blank'>[340]</a> — 기준값 138bp는 BdF 기준 유지.")
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>스페인 총선 투표'):
        c['major_economic_events'][i] = e + (" 09:49 PT 현재 투표 진행 중 — 2차 투표율 발표 완료: 18:00 기준 68.14% (El Mundo 잠정, europeacontrecourant 라이브 "
            "<a href='https://europeacontrecourant.eu/en/spanish-elections-2026-live/' target='_blank'>[320]</a>), 2023년 동기 53.12% 대비 +15.02pp, 1979년 이후 해당 시각 최고 기록 (종전 1996년 63.45%); 우편투표는 59% 감소(100만 vs 250만)로 대면 투표 급증의 일부 설명. 투표 종료 20:00 CET(PT 11:00), 출구조사 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터.")
        break
else:
    raise AssertionError('Spain event not found')
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>OPEC+ 전체 회의'):
        c['major_economic_events'][i] = e + (" <strong>09:49 PT 후속 보도 — Reuters(wncy): 이라크가 용량 감사 이의로 핵심 결정 진전 없음, 7개국은 JMMC 협의 지속, 새 회의 날짜 없음</strong> "
            "<a href='https://wncy.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/' target='_blank'>[336]</a>; <strong>Insight: 해운·보험 비용이 원자재 가치의 1/3 초과, 이라크 10월 생산 4.49mb/d vs 목표 4.43mb/d</strong> "
            "<a href='https://theinsightinternational.com/opec-plus-delays-capacity-review-2027-output-decision-june-november-29/' target='_blank'>[337]</a>; Rystad '시간 벌기' 평가 ([331] 기사 내). 신규 결정 없음 — 트리거 없음.")
        break
else:
    raise AssertionError('OPEC event not found')

json.dump(d, open('eurusd-report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('JSON done: refs 328, avg 3.2, median 3.0')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-29 08:49 PST', '2026-11-29 09:49 PST', cnt=1, name='report ts')
h = rep(h, '주: 분포 합계 323개는 참조 322개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기 — 새 브리프 발행.</p>',
        '주: 분포 합계 323개는 참조 322개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기 — 새 브리프 발행.</p>\n' + SUM_PARA, name='html summary')
old_dist = ('분석된 기사 수: 322개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) 2점: 33개, 3점: 220개, 4점: 45개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '08:49 갱신에서 newscentraltv OPEC+ 전체 회의 종료(2027년 쿼터 결정 2027년 6월로 연기)·edgeconsultancykw 7개국 성명·lapost United Fidelity Bank 파산·weex 프랑스 S&P/스프레드 4개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 (weekendmarkets DXY 프록시·ucapital 유럽 매크로 주간·vision-market 프랑스 주간 랩·chinaview Artesh 기뢰 주장·energyreader 주말 Brent는 이미 참조 기사라 제외; bworldonline·okaynews는 newscentraltv와 동일 Reuters 보도라 제외; eigof의 WTI $83.33·Brent $90.76 표기는 Reuters 정산가와 충돌해 제외; '
    '주: 분포 합계는 323개로 참조 322개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
h = rep(h, old_dist, m['score_distribution'], name='html dist')
h = rep(h, '참조 기사 322개', '참조 기사 328개', name='html ref count')
r334 = [r for r in refs if r['reference_id'] == 334][0]
anchor_334 = f"<li><a href='{r334['url']}' target='_blank' rel='noopener'>[334] {r334['title']}</a></li>"
assert anchor_334 in h, 'ref 334 li not found'
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h.replace(anchor_334, anchor_334 + '\n' + new_lis.rstrip('\n'), 1)
rms_li = '<li>' + RMS_PARA_0849[3:-4] + '</li>'
h = rep(h, rms_li, rms_li + '\n' + '<li>' + RMS_PARA[3:-4] + '</li>', name='html RMS card')
other_tail = ('주: 분포 합계 323개는 참조 322개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기 — 새 브리프 발행.</li>')
h = rep(h, other_tail, other_tail + '\n<li>' + OTHER_PT + '</li>', name='html other card')
h = rep(h, "신규 미확인 주장 없음 (07:49의 IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장은 확산 중).</li>",
        "신규 미확인 주장 없음 (07:49의 IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장은 확산 중). 09:49 PT 현재 같은 주장의 확산만 확인 — omannews(ANI)의 Artesh 23:00 주장 세부(3척 진입·1척 피격)도 [290]과 동일 사건; theworldopinion·jfeed·devdiscourse Tasnim [302] 모두 동일 사건 재보도 — 신규 미확인 주장 없음.</li>", name='html Hormuz factor')
h = rep(h, "— 기준값 138bp는 BdF 기준 유지.</li>",
        "— 기준값 138bp는 BdF 기준 유지. 09:49 PT: Talay Insight — 3대 기관 모두 전망 negative, 스프레드 143.7bp (Investing.com 기준), 10월 30일 165.5bp에서 축소, 10년물 10월 최고 5.14% <a href='https://www.talayinsight.com/en/olay/sp-fransanin-gorunumunu-negatife-cevirdi-ekonomi-teknik-resesyona-girdi/' target='_blank'>[340]</a> — 기준값 138bp는 BdF 기준 유지.</li>", name='html S&P factor')
h = rep(h, "2027년 전체 쿼터는 6월까지 미정 — 월요일 아시아 개장이 첫 시장 반응.</li>",
        "2027년 전체 쿼터는 6월까지 미정 — 월요일 아시아 개장이 첫 시장 반응. <strong>09:49 PT 후속 보도 — Reuters(wncy): 이라크가 용량 감사 이의로 핵심 결정 진전 없음, 7개국은 JMMC 협의 지속, 새 회의 날짜 없음</strong> <a href='https://wncy.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/' target='_blank'>[336]</a>; <strong>Insight: 해운·보험 비용이 원자재 가치의 1/3 초과, 이라크 10월 생산 4.49mb/d vs 목표 4.43mb/d</strong> <a href='https://theinsightinternational.com/opec-plus-delays-capacity-review-2027-output-decision-june-november-29/' target='_blank'>[337]</a>; Rystad '시간 벌기' 평가 ([331] 기사 내). 신규 결정 없음 — 트리거 없음.</li>", name='html OPEC event')
h = rep(h, "마드리드 47.1% (+6.3pp). 07:49 PT 현재 투표 진행 중 — 2차 투표율 발표는 18:30 CET(PT 09:30) 예정 (아직 미발표). 08:49 PT 현재 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30)는 이번 실행 시점 기준 아직 미발표 (발표 41분 전).",
        "마드리드 47.1% (+6.3pp). 07:49 PT 현재 투표 진행 중 — 2차 투표율 발표는 18:30 CET(PT 09:30) 예정 (아직 미발표). 08:49 PT 현재 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30)는 이번 실행 시점 기준 아직 미발표 (발표 41분 전). 09:49 PT 현재 투표 진행 중 — 2차 투표율 발표 완료: 18:00 기준 68.14% (El Mundo 잠정, europeacontrecourant 라이브 [320]), 2023년 동기 53.12% 대비 +15.02pp, 1979년 이후 해당 시각 최고 기록 (종전 1996년 63.45%); 우편투표는 59% 감소(100만 vs 250만)로 대면 투표 급증의 일부 설명. 투표 종료 20:00 CET(PT 11:00), 출구조사 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터.", name='html Spain event')
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-29 08:49 PST', '2026-11-29 09:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 08:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 09:49 PST 확인)', name='index h2')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
assert feed.count('Sun, 29 Nov 2026 16:49:00 GMT') == 3, 'expected 3x 16:49 (channel + snapshot + 08:49 trigger item)'
feed = feed.replace('Sun, 29 Nov 2026 16:49:00 GMT', 'Sun, 29 Nov 2026 17:49:00 GMT', 2)
assert feed.count('Sun, 29 Nov 2026 17:49:00 GMT') == 2
assert 'currency-updates-2026-11-29-opec-full-meeting' in feed and 'Sun, 29 Nov 2026 16:49:00 GMT' in feed, '08:49 trigger item pubDate must stay 16:49'
NEW_DESC = ("EUR/USD 1.0935 (2026-11-27 금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉 종가도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주간 1.088–1.100 박스권). Brent 1월물 $95.44 (금요일 정산 기준, -1.2%, 주간 +3.1%, 11월 첫 주간 상승). WTI $83.08 (금요일 정산, -0.7%, 주간 -0.4%, 4주 연속 주간 하락 — WSJ). "
    "OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 일일 종가 기준; Boursorama/Reuters 종가 기준 약 144bp라는 별도 추정치는 측정 기준 차이; Finimize는 ~143bp로 보도). "
    "09:49 PST 재확인 — 트리거 없음: 금요일 종가·정산가 변경 없음, 주말 새 정산 없음. EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312, 전일 종가 1.09692, -0.31%; 주말 indicative 1.0933–1.0947 — weekendmarkets Hyperliquid perp 1.0943 (10:50 ET, 갭 +0.05%), arincen 1.09470, ucapital 1.0940, economies.com 1.0933 (11월 29일 10:30 UTC), naif.ae 1.0939 — 정산가 아님; khodakhah 주간 스코어카드의 1.0933 표기는 제공자 차이로 기준값 1.0935 유지). "
    "DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 금 주말 indicative $3,668.50 (+2.91%, marketpandai 13:28 UTC — 참고 수준), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%, 1월 누적 50bp 65.5%; predictionmarketspicks 11월 29일 09:00 ET 업데이트 동일 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; Noodles Research: FedWatch 98.6%, 2027년 7월까지 누적 +71.5bp, 1월 27일까지 2차 인상 64.4%; Odaily/TradingView의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 17일 인상 확률 OIS 기준 94.4%, Reuters 설문 경제학자 71명 전원 25bp 인상 예상; centralbank.watch 모델 기반 추정치 87.4%, 2027년 누적 긴축 ~54bp — 방법론 차이로 별도 표기; Admiral Markets 12월 17일 프리뷰는 25bp 인상 시 예금금리 2.50%→2.75%, Nordea '거의 완전히 가격 반영'; De Cos 후계 '지명' 보도는 ECB 공식 발표 없어 '지지' 수준 유지. 유로존 11월 플래시 HICP 12-01 10:00 UTC(11:00 CET) 발표 예정 (컨센서스 3.9%, 10월 4.0%; Nomura 3.7%·코어 2.4%·Deutsche Bank 3.8%·Pantheon 4.1% 전망). "
    "주간 피벗(11월 29일–12월 6일): 중심 1.09407·R1 1.10001·S1 1.08755. 프랑스·스페인 11월 플래시 HICP 둔화 — 프랑스 국가 CPI 2.9% y/y (조화 HICP 3.2%, 예상 3.6%·10월 3.7%), 스페인 4.1% (예상 4.7%·10월 4.9%) — 유로 하락 요인으로 분류. "
    "프랑스 새 결정 없음 — S&P 결정은 A+ 유지·전망 negative (강등 아님), 2027년 적자 전망 5.3%(정부 목표 5% 미달); Talay Insight — 3대 기관 모두 전망 negative, 스프레드 143.7bp (Investing.com 기준), 10월 30일 165.5bp에서 축소, 10년물 10월 최고 5.14%; 국민의회 11월 4일 세입 부분 458대 0 부결; PLF 상원 표결 12-09, 의회 헌법 기한 12-17; Euronext 11월 27일 11시 기준 OAT 4.74%·Bund 3.29% = 145bp (Weex); Ideal Investisseur 주간 스프레드 153.1bp(11/23)→149.6→151.1→149.5→145.1bp(11/27) — 기준값 138bp는 BdF 기준; ING 11월 4일 노트는 OAT-Bund 150bp를 선거 불확실성 기간 하한으로 전망, Q3 적자 5.6% (Q2 5.3%에서 확대). "
    "OAT-Bund 금요일 종가 138bp (BdF/Bundesbank 일일 종가 기준; Reuters 종가 기준 OAT 4.6992%·Bund 3.2642% ≈143.5bp, Ideal Investisseur 145.1bp는 측정 기준 차이). "
    "<strong>스페인 총선 2차 투표율 발표 — 18:00 기준 68.14% 기록:</strong> 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00), 2차 투표율: 18:00 기준 68.14% (El Mundo 잠정, europeacontrecourant 라이브), 2023년 동기 53.12% 대비 +15.02pp, 1979년 이후 해당 시각 최고 기록 (종전 1996년 63.45%); 우편투표는 59% 감소(100만 vs 250만)로 대면 투표 급증의 일부 설명; 1차 투표율: 내무부 공식 45.54% (14:00 CET 기준, 2023년 동기 40.48% 대비 +5.06pp, 우편투표 미포함 대면 기준), El País 잠정 집계 45.71% (+5.23pp)·ground.news 45.75% (+5.27pp)는 집계 기준 차이로 병기; 지역별 바스크 47.30% (+10.1pp)·카탈루냐 45.23% (+8.1pp)·발렌시아 50.92%·마드리드 47.1% (+6.3pp); 출구조사 투표 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후; 유권자 38,728,356명(해외 270만 명 포함). 최종 여론조사(11월 23일) PP ~31–32%·PSOE ~27.8–31%·Vox ~17–19%, PP+Vox 187–190석 전망 — 참고 수준이며, Euronews의 4개 여론조사 분석(11월 22일)은 PP 127–133석·PSOE 98–119석·Vox 63–80석으로 전망 — 모두 투표 전 전망이지 개표 결과가 아님. 투표율 전망 74–80%(40년 만의 최고 수준 관측). "
    "OPEC+ 오늘(11월 29일) 13:00 GMT(PT 05:00) 4개 화상 회의 종료 — 42차 각료회의에서 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리, Reuters); 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표 (Demócrata), 7개국 성명은 생산 수준·표·차기 회의 날짜를 담지 않았고 해상 경로 안전을 강조; 2027년 전체 쿼터는 6월까지 미정; 이라크가 정식 상향 요구(4.9mb/d 감사치 거부, 600만 b/d 인정 요구, 현행 목표 443.1만 b/d), 카자흐스탄도 상향 요구; 후속 보도 — Reuters(wncy): 이라크가 용량 감사 이의로 핵심 결정 진전 없음, 7개국은 JMMC 협의 지속, 새 회의 날짜 없음; Insight: 해운·보험 비용이 원자재 가치의 1/3 초과, 이라크 10월 생산 4.49mb/d vs 목표 4.43mb/d; Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상. Reuters 11월 29일 보도는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술 — 종전 '미확인 주장' 표기를 Reuters 보도 수준으로 변경. 금요일 정산 Brent $95.44 (-1.2%, 주간 +3.1%, 11월 첫 주간 상승), WTI $83.08 (-0.7%). 주말 Brent 선물 ~$95.27 (energyreader, 11월 29일 09:45 UTC 스냅샷 — 정산가 아님). 화면에 보이는 Brent ~$90.84는 2월물 가격으로, 1월물 정산 $95.44와 혼동 금지 — 1월물은 11-30(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — Artesh 11월 28일 23:00 기뢰 피격 주장은 Xinhua 경유로 확산 (이미 참조 [290], 동일 사건); IRGC 일요일 아침 2척 기뢰 피격 주장은 Sputnik·Tasnim 경유로 확산, apkwonders도 독립 확인 불가 명시 — 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지; omannews(ANI)의 Artesh 23:00 주장 세부(3척 진입·1척 피격)도 동일 사건; 이란 해군사령관은 호르무즈 해협이 조건 충족 전까지 폐쇄 상태라고 주장; 후티의 사우디 인프라 5건 공격 주장·사우디 26명 사망 집계·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습·후티 Jeddah 항구 위협 보도도 독립 확인 없어 미확인 주장 유지; CENTCOM은 유조선 탈환·링컨함 피격 주장을 날조로 일축; CENTCOM은 11월 26일 Pacific Archer 추진 동력을 무력화했고 봉쇄 단속으로 158척을 전환·6척을 무력화. RegionAlert — IMO 기준 300척·6,000명 지연, 유조선 일일 통과 8–15척(평시 35–40척). JMIC 집계 11월 1일 이후 호르무즈 유조선 17척 피격. "
    "<strong>미국 은행 파산 — United Fidelity Bank 압류를 AP·CNN·FDIC/OCC로 독립 확인:</strong> 금요일 OCC 압류, 2024년 4월 이후 최대 미국 은행 파산, 자산 $5.9bn·예금 $5.4bn, First Citizens 인수, FDIC 비용 $1.83bn, 2026년 7번째 은행 파산. Sodrak의 '단기 달러 약세 요인' 해석은 프레임으로 기록 (위험회피 시 달러 강세 가능성도 병기). "
    "<strong>Sodrak 동일 리비전 재확인 (09:50 PT, 크롤 2026-11-29 17:50 UTC) — 평균 4.8·중앙값 5.0·범위 2–10·30개 기사, 분포 표시 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 — 08:49 리비전과 동일, 변경 없음); 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 유지. 최종 통합 점수 4.0 유지.</strong>\n"
    "10월 PCE 헤드라인 3.8% y/y, 코어 3.3% y/y. 다음 촉매: 스페인 총선 결과 11-29 저녁 (잠정 21:00 CET), 독일 CPI 11-30, 유로존 플래시 HICP 12-01, 미국 NFP 12-04, Fed 12-09, ECB 12-17, 11월 PCE 12-23. 장중 가격과 정산 가격은 구분해 표기합니다.")
NEW_DESC = NEW_DESC.replace('&', '&amp;')
assert NEW_DESC.count('<strong>') == NEW_DESC.count('</strong>') == 3
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '08:49 PST 트리거' in old_inner, 'snapshot desc anchor missing'
feed = feed[:di+len('<description>')] + NEW_DESC + feed[dj:]
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')
print('PART 1 DONE')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-29 08:49 PST', '2026-11-29 09:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '최근 재확인:</strong> 2026-11-29 08:49–08:50 PT — Sodrak 새 리비전: 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 확인 (144/30 = 4.8) · 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기 (자세한 기록은 맨 아래 변경 로그)',
    '최근 재확인:</strong> 2026-11-29 09:49–09:50 PT — Sodrak 08:49 리비전과 동일, 변경 없음 (평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인) · 트리거 없음 (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
cmp_ = rep(cmp_,
    '(보고서 날짜 2026-11-29 본문 표시 — 2026-11-29 16:50 UTC 크롤 기준 신규 리비전; 갱신 시각·리비전 수는 이번 가져오기 화면에 표시되지 않음)',
    '(보고서 날짜 2026-11-29 본문 표시 — 2026-11-29 17:50 UTC 크롤 기준 동일 리비전 재확인; 갱신 시각·리비전 수는 이번 가져오기 화면에 표시되지 않음)', name='compare hero2')
# --- table: report date ---
cmp_ = rep(cmp_,
    '<td>2026-11-29 (본문 표시, 2026-11-29 16:50 UTC 크롤 확인)</td><td><span class="warn">날짜 다름</span> — B가 새 리비전으로 갱신됐고 본문에 날짜 표시됨, A는 금요일 거래일 기준 유지</td>',
    '<td>2026-11-29 (본문 표시, 2026-11-29 17:50 UTC 크롤 재확인)</td><td><span class="warn">날짜 다름</span> — B는 08:49 리비전과 동일(09:49 재확인), A는 금요일 거래일 기준 유지</td>', name='compare date row')
# --- table: sentiment score ---
old_a = ("평균 3.2 · 중앙값 3.0 · 범위 2–7 · 기사 322개 (08:49 갱신: newscentraltv OPEC+ 전체 회의 종료·edgeconsultancykw 7개국 성명·lapost United Fidelity Bank 파산·weex 프랑스 S&P/스프레드 4개 추가; weekendmarkets DXY 프록시·ucapital 유럽 매크로 주간·vision-market 프랑스 주간 랩·chinaview Artesh 기뢰 주장·energyreader 주말 Brent는 이미 참조라 제외; bworldonline·okaynews는 newscentraltv와 동일 Reuters 보도라 제외; eigof의 WTI $83.33·Brent $90.76 표기는 Reuters 정산가와 충돌해 제외; "
    "주: 분포 합계 323개는 참조 322개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
new_a = ("평균 3.2 · 중앙값 3.0 · 범위 2–7 · 기사 328개 (09:49 갱신: gerchik 주간 매크로·wncy Reuters OPEC+ 후속·theinsightinternational OPEC+ 용량 감사·noodlesresearch FedWatch 누적 경로·centralbank.watch ECB 모델 확률·talayinsight 프랑스 3대 기관 전망 6개 추가; khodakhah 주간 스코어카드·ucapital 유럽 매크로 주간·arincen·naif.ae·economies.com 주말 indicative는 이미 참조라 제외; okaynews·devdiscourse는 newscentraltv·wncy와 동일 Reuters 보도라 제외; seekingalpha OPEC+ 후속도 동일 Reuters 보도라 제외; "
    "주: 분포 합계 329개는 참조 328개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
cmp_ = rep(cmp_, old_a, new_a, name='compare A cell')
cmp_ = rep(cmp_,
    '평균 <strong>4.8</strong> · 중앙값 <strong>5.0</strong> · 범위 2–10 · 분석 기사 30개 · 점수 분포 표시 (5점 28개·2점 2개) — 합계 30 = 표기 30, 평균 재계산 144/30 = 4.8 정합 (08:49 재확인 — 새 리비전)',
    '평균 <strong>4.8</strong> · 중앙값 <strong>5.0</strong> · 범위 2–10 · 분석 기사 30개 · 점수 분포 표시 (5점 28개·2점 2개) — 합계 30 = 표기 30, 평균 재계산 144/30 = 4.8 정합 (08:49 재확인 — 새 리비전; 09:49 재확인 — 동일 리비전, 변경 없음)', name='compare B cell')
# --- table: internal consistency ---
cmp_ = rep(cmp_,
    '분포 합계 323개 vs 표기 기사 수 322개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1042/323 = 3.23 → 3.2)',
    '분포 합계 329개 vs 표기 기사 수 328개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1060/329 = 3.22 → 3.2)', name='compare consistency A')
# --- table: source quality ---
cmp_ = rep(cmp_,
    '<td>322개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>',
    '<td>328개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>', name='compare src A')
# --- table: revision history ---
cmp_ = rep(cmp_,
    '보고서 날짜 2026-11-29 본문 표시, 리비전 수·갱신 시각 미표시 (2026-11-29 16:50 UTC 크롤 기준 신규 리비전 확인)',
    '보고서 날짜 2026-11-29 본문 표시, 리비전 수·갱신 시각 미표시 (2026-11-29 17:50 UTC 크롤 기준 동일 리비전 재확인)', name='compare rev B')
# --- final analysis ---
cmp_ = rep(cmp_,
    '<p><strong>결론:</strong> 두 보고서의 방향은 같습니다 — Fed 매파 기조와 코어 PCE 3.3%가 만드는 달러 우위, 그 아래에서 유로가 박스권 하단을 시험하는 구도입니다. Sodrak이 새 리비전(평균 4.8·중앙값 5.0·30개 기사, 분포 표시로 평균 정합 확인 144/30 = 4.8)으로 갱신됐고, 참조 목록 화면 표시 29개 vs 분포 표기 30개의 1개 차이는 확인 불가로 기록합니다. 차이는 가격 시점(1.0950 매도 목표는 금요일 종가 1.0935에 이미 하회됨)에서 났고, 22:49 리비전의 물가 둔화 상승 요인 분류 오류는 02:49 리비전에서 하락 요인으로 수정됐다가 새 리비전에서 다시 상승 요인으로 재발했습니다. 최종 점수는 (3.2+4.8)/2 = <strong>4.0</strong>으로 확정합니다 (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값으로, 현재 검증된 값이 아닙니다. 08:49 갱신에서 A 평균 3.2 유지, 참조 318개 → 322개).</p>',
    '<p><strong>결론:</strong> 두 보고서의 방향은 같습니다 — Fed 매파 기조와 코어 PCE 3.3%가 만드는 달러 우위, 그 아래에서 유로가 박스권 하단을 시험하는 구도입니다. Sodrak은 08:49 새 리비전(평균 4.8·중앙값 5.0·30개 기사, 분포 표시로 평균 정합 확인 144/30 = 4.8)과 동일하며 09:49 재확인(크롤 17:50 UTC)에서 변경이 없었고, 참조 목록 화면 표시 29개 vs 분포 표기 30개의 1개 차이는 확인 불가로 기록합니다. 차이는 가격 시점(1.0950 매도 목표는 금요일 종가 1.0935에 이미 하회됨)에서 났고, 22:49 리비전의 물가 둔화 상승 요인 분류 오류는 02:49 리비전에서 하락 요인으로 수정됐다가 새 리비전에서 다시 상승 요인으로 재발했습니다. 최종 점수는 (3.2+4.8)/2 = <strong>4.0</strong>으로 확정합니다 (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값으로, 현재 검증된 값이 아닙니다. 09:49 갱신에서 A 평균 3.2 유지, 참조 322개 → 328개).</p>', name='final conclusion')
cmp_ = rep(cmp_,
    '오늘 OPEC+ 전체 회의가 종료돼 42차 각료회의에서 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기했으며(협의는 2027년 3월 말까지 마무리), 7개국 Q1 동결은 확정됐습니다. 스페인 총선 결과(23:00 UTC), 월요일 독일 11월 CPI와 OAT-Bund 개장이 주말 리스크입니다.',
    '오늘 OPEC+ 전체 회의가 종료돼 42차 각료회의에서 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기했으며(협의는 2027년 3월 말까지 마무리), 7개국 Q1 동결은 확정됐습니다. 스페인 2차 투표율은 68.14%로 1979년 이후 해당 시각 최고 기록 — 잠정 결과는 21:00 CET(PT 12:00)부터, 출구조사는 투표 종료(20:00 CET, PT 11:00) 직후. 월요일 독일 11월 CPI와 OAT-Bund 개장이 주말 리스크입니다.', name='final trading')
# --- final up/down factors ---
cmp_ = rep(cmp_,
    'IRGC 일요일 아침 2척 주장(Sputnik·Tasnim 경유, 200만 배럴 이상 적재 유조선 Khasab 북쪽 피격)도 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지 (apkwonders도 독립 확인 불가 명시).</li>',
    'IRGC 일요일 아침 2척 주장(Sputnik·Tasnim 경유, 200만 배럴 이상 적재 유조선 Khasab 북쪽 피격)도 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지 (apkwonders도 독립 확인 불가 명시). 09:49 추가: 같은 주장의 확산만 확인 — omannews(ANI)의 Artesh 23:00 주장 세부(3척 진입·1척 피격)도 [290]과 동일 사건; theworldopinion·jfeed·devdiscourse Tasnim [302] 모두 동일 사건 재보도 — 신규 미확인 주장 없음.</li>', name='final down hormuz')
# --- events calendar ---
cmp_ = rep(cmp_,
    '(11-29 02:49 갱신: 회의는 13:00 GMT(PT 05:00) 개최 — 결정은 일요일 늦은 시각 발표 예상, 월요일 아시아 개장이 첫 반응) <strong>07:49 PT 트리거 — 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표 (Demócrata); Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도; 2027년 전체 쿼터는 용량 감사 미해결로 미정.</strong> <strong>08:49 PT 트리거 — 42차 OPEC+ 각료회의 종료: 2027년 생산능력(MSC) 평가 승인, 신규 쿼터 결정은 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리), 7개국 Q1 동결 확정 (Reuters).</strong></li>',
    '(11-29 02:49 갱신: 회의는 13:00 GMT(PT 05:00) 개최 — 결정은 일요일 늦은 시각 발표 예상, 월요일 아시아 개장이 첫 반응) <strong>07:49 PT 트리거 — 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표 (Demócrata); Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도; 2027년 전체 쿼터는 용량 감사 미해결로 미정.</strong> <strong>08:49 PT 트리거 — 42차 OPEC+ 각료회의 종료: 2027년 생산능력(MSC) 평가 승인, 신규 쿼터 결정은 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리), 7개국 Q1 동결 확정 (Reuters).</strong> <strong>09:49 PT 후속 보도 — Reuters(wncy): 이라크가 용량 감사 이의로 핵심 결정 진전 없음, 7개국은 JMMC 협의 지속, 새 회의 날짜 없음; Insight: 해운·보험 비용이 원자재 가치의 1/3 초과, 이라크 10월 생산 4.49mb/d vs 목표 4.43mb/d. 신규 결정 없음 — 트리거 없음.</strong></li>', name='compare events li')
# --- log (append at end of log section, before correction table) ---
LOG = ('<div class="alert"><strong>09:49 PST 재확인 (2026-11-29, 크롤 17:50 UTC) — 트리거 없음:</strong> Sodrak browser.open 첫 시도 성공, <strong>08:49 리비전과 동일, 변경 없음</strong> — 보고서 날짜 2026-11-29 본문 표시, 평균 4.8·중앙값 5.0 유지·범위 2–10·30개 기사, 점수 분포 표시 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 재확인). 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 유지. 최종 통합 점수 4.0 유지. 우리 보고서 변경 사항: 참조 322개 → <strong>328개</strong> (gerchik 주간 매크로·wncy Reuters OPEC+ 후속·theinsightinternational OPEC+ 용량 감사·noodlesresearch FedWatch 누적 경로·centralbank.watch ECB 모델 확률·talayinsight 프랑스 3대 기관 전망 6개 추가), 평균 3.2·중앙값 3.0 유지. '
    '<strong>스페인 2차 투표율 발표 완료:</strong> 18:00 기준 68.14% (El Mundo 잠정, europeacontrecourant 라이브 [320]), 2023년 동기 53.12% 대비 +15.02pp, 1979년 이후 해당 시각 최고 기록 (종전 1996년 63.45%); 우편투표는 59% 감소(100만 vs 250만)로 대면 투표 급증의 일부 설명. 투표 종료 20:00 CET(PT 11:00), 출구조사 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후 — 결과 없음, 트리거 아님. OPEC+ 후속 보도만 확인 (신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — 같은 주장 확산만 확인.</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
