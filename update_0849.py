# -*- coding: utf-8 -*-
"""Hourly update 2026-11-29 08:49 PST. Pattern follows update_0749.py.
New material since 07:49:
- TRIGGER #2: OPEC+ 42nd ministerial meeting CONCLUDED - endorsed MSC assessment
  for 2027 baselines, deferred new-output decision to 43rd meeting 6 June 2027
  (consultations to conclude by end of March 2027) - Reuters via newscentraltv.
  7-country Q1 freeze confirmed; 7-country statement carries no production level.
- Sodrak NEW revision (crawl 2026-11-29 16:50 UTC): avg 5.0->4.8, median 5.0,
  47->30 articles, distribution SHOWN (5pt 28 + 2pt 2 = 30, 144/30 = 4.8 verified).
  Refs shown 29 vs distribution 30 (1 diff). 'Eurozone inflation easing' as UP
  factor recurs. 1.0986/1.0950 stale. Morgan Stanley 1.08 + $332bn gone.
  Final integrated score (3.2+4.8)/2 = 4.0 (was 4.1).
- United Fidelity Bank failure INDEPENDENTLY VERIFIED (AP/CNN/FDIC/OCC): Friday
  OCC seizure, biggest US bank failure since Apr 2024, $5.9bn assets, First
  Citizens takeover, FDIC cost $1.83bn, 7th failure of 2026.
- Spain: voting in progress, 2nd turnout due 18:30 CET (09:30 PT) - NOT yet
  published at 08:49 PT. 1st turnout 45.54% official / 45.71% El Pais.
- Fed odds unchanged ~94-99% (Fool 100% is Nov 10 tweet-based; Odaily 88-90%
  excluded as before). France: Euronext 11am OAT 4.74%/Bund 3.29% = 145bp (weex).
- Hormuz: no new independent confirmation; Artesh 23:00 claim (Xinhua, already
  [290]) + IRGC Sunday 2-tanker claim (Sputnik/Tasnim) spreading only.
New refs 331-334, all score 3. Distribution: 2pt 33, 3pt 220, 4pt 45, 5pt 16,
6pt 7, 7pt 2 = 323 (refs 322, +1 carryover). Sum 1042, 1042/323 = 3.226 -> 3.2;
median position 162 -> 3pt. Avg 3.2, median 3.0 maintained."""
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
assert len(refs) == 318 and refs[-1]['reference_id'] == 330, (len(refs), refs[-1]['reference_id'])
urls = {r['url'] for r in refs}
new_refs = [
    (331, 'OPEC+ Puts Off Contested Oil Capacity Decision (News Central TV — Reuters 인용, 42차 각료회의: MSC 평가 승인·신규 쿼터 결정 2027년 6월 6일 43차 회의로 연기, 협의 2027년 3월 말까지 마무리)',
     'https://newscentraltv.com/opec-puts-off-contested-oil-capacity-decision/', 3),
    (332, 'Seven OPEC+ Countries Reaffirm Market Stability and Back Safe Shipping Routes (The Edge — 7개국 성명, 생산 수준·표·차기 회의 날짜 없음, 해상 경로 안전 강조)',
     'https://edgeconsultancykw.com/seven-opec-countries-reaffirm-market-stability-safe-shipping-routes/', 3),
    (333, 'Federal regulators shut $6 billion Indiana lender in biggest bank failure in over two years (LA Post — CNN, United Fidelity Bank 압류, 2024년 4월 이후 최대, FDIC 비용 $1.83bn)',
     'https://www.lapost.com/content/federal-regulators-shut-6-billion-indiana-lender-in-biggest-bank-failure-in-over-two-years', 3),
    (334, "S&P cuts France's credit outlook. What Bitcoin traders should watch Monday (Weex — Euronext 11시 OAT 4.74%·Bund 3.29% = 145bp)",
     'https://www.weex.com/news/detail/sp-cuts-frances-credit-outlook-what-bitcoin-traders-should-watch-monday-erne32qxnc32361tvysr7jjc', 3),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 322

m['score_distribution'] = ('분석된 기사 수: 322개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 33개, 3점: 220개, 4점: 45개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '08:49 갱신에서 newscentraltv OPEC+ 전체 회의 종료(2027년 쿼터 결정 2027년 6월로 연기)·edgeconsultancykw 7개국 성명·lapost United Fidelity Bank 파산·weex 프랑스 S&P/스프레드 4개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 '
    '(weekendmarkets DXY 프록시·ucapital 유럽 매크로 주간·vision-market 프랑스 주간 랩·chinaview Artesh 기뢰 주장·energyreader 주말 Brent는 이미 참조 기사라 제외; bworldonline·okaynews는 newscentraltv와 동일 Reuters 보도라 제외; eigof의 WTI $83.33·Brent $90.76 표기는 Reuters 정산가와 충돌해 제외; '
    '주: 분포 합계는 323개로 참조 322개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
m['average_score'] = 3.2
m['median_score'] = 3.0
# check: 2*33+3*220+4*45+5*16+6*7+7*2 = 1042; 1042/323 = 3.226 -> 3.2; median position 162 -> 3점

SUM_PARA = ("<p><strong>08:49 PST 갱신 — 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기; Sodrak 새 리비전 (평균 4.8·30개 기사), 최종 통합 점수 4.0으로 변경:</strong> 금요일 종가·정산가 변경 없음, 주말 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 주말 indicative 1.0933–1.0947 — weekendmarkets Hyperliquid perp 1.0943 (10:50 ET, 갭 +0.05%) "
    "<a href='https://weekendmarkets.site/weekend-dxy/' target='_blank'>[63]</a>, arincen 1.09470, ucapital 1.0940 "
    "<a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>, economies.com 1.0933, naif.ae 1.0939 — 정산가 아님; marketradar·khodakhah의 1.0933 표기는 제공자 차이로 기준값 1.0935 유지 "
    "<a href='https://marketradarpk.com/news/dollar-index-22-month-high-december-hike-priced/' target='_blank'>[284]</a>). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53) 유지. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 11월 29일 09:00 ET 업데이트도 동일 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; Fool의 100% 표기는 11월 10일 트윗 인용으로 새 CME 판독이 아니라 범위 유지; Odaily/TradingView의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지). "
    "ECB 12월 인상 91–94.4% (OIS 94.4%). 프랑스: S&P A+ 유지·전망 negative 재확인 (강등 아님); Euronext 11월 27일 11시 기준 OAT 4.74%·Bund 3.29% = 145bp "
    "<a href='https://www.weex.com/news/detail/sp-cuts-frances-credit-outlook-what-bitcoin-traders-should-watch-monday-erne32qxnc32361tvysr7jjc' target='_blank'>[334]</a>; Ideal Investisseur 주간 스프레드 153.1bp(11/23)→149.6→151.1→149.5→145.1bp(11/27) "
    "<a href='https://vision-market.com/en/news/next-french-presidential-election-d66126f8-ace6-49b1-85b8-89d21d33f3d7' target='_blank'>[164]</a> — 기준값 138bp는 BdF 기준 유지; PLF 상원 표결 12-09 예정. "
    "<strong>OPEC+ 트리거 — 42차 OPEC+ 각료회의 종료: 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리)</strong> "
    "<a href='https://newscentraltv.com/opec-puts-off-contested-oil-capacity-decision/' target='_blank'>[331]</a>; 7개국 성명은 생산 수준·표·차기 회의 날짜를 담지 않았고 해상 경로 안전을 강조 "
    "<a href='https://edgeconsultancykw.com/seven-opec-countries-reaffirm-market-stability-safe-shipping-routes/' target='_blank'>[332]</a>; 2027년 전체 쿼터는 6월까지 미정 — 월요일 아시아 개장이 첫 시장 반응. "
    "스페인 투표 진행 중 — 2차 투표율 발표는 18:30 CET(PT 09:30) 예정 (이번 실행 08:49 PT 기준 아직 미발표); 1차 투표율 내무부 공식 45.54%·El País 잠정 45.71% 병기 유지. "
    "<strong>미국 은행 파산 — United Fidelity Bank 압류를 AP·CNN·FDIC/OCC로 독립 확인:</strong> 금요일 OCC 압류, 2024년 4월 이후 최대 은행 파산, 자산 $5.9bn·예금 $5.4bn, First Citizens 인수, FDIC 비용 $1.83bn, 2026년 7번째 은행 파산 "
    "<a href='https://www.lapost.com/content/federal-regulators-shut-6-billion-indiana-lender-in-biggest-bank-failure-in-over-two-years' target='_blank'>[333]</a> — Sodrak의 '단기 달러 약세 요인' 해석은 프레임으로 기록 (위험회피 시 달러 강세 가능성도 병기). "
    "호르무즈 신규 독립 확인 사건 없음 — Artesh 23:00 주장(Xinhua, 이미 참조 [290])·IRGC 일요일 아침 2척 주장(Sputnik·Tasnim 경유, apkwonders도 독립 확인 불가 명시)은 동일 사건의 확산 — 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지. "
    "Sodrak 새 리비전 확인 — 평균 5.0→<strong>4.8</strong>·중앙값 5.0 유지·47개→<strong>30개</strong> 기사, 점수 분포 표시 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 — 02:49의 검증 불가는 해소됨; 단, 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이); '유로존 인플레이션 완화'를 상승 요인으로 분류한 오류가 새 리비전에서 다시 재발; 1.0986 저항·1.0950 매도 목표 시점 낙후 지속. 최종 통합 점수 (3.2+4.8)/2 = <strong>4.0</strong>으로 변경 (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값). "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 318개 → 322개. 주: 분포 합계 323개는 참조 322개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기 — 새 브리프 발행.</p>")

m['summary'] = rep(m['summary'],
    '주: 분포 합계 319개는 참조 318개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 7개국 Q1 동결 공식 성명 — 새 브리프 발행.</p>',
    '주: 분포 합계 319개는 참조 318개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 7개국 Q1 동결 공식 성명 — 새 브리프 발행.</p>\n' + SUM_PARA, name='json summary')

RMS_PARA_0749 = ("<p><strong>07:49 PST 재확인 — 트리거: OPEC+ 7개국 Q1 동결 공식 성명:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0940 (정산가 아님). 스페인 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30) 예정 (아직 미발표). "
    "OPEC+ 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표 — 전체 OPEC+ 회의는 별도 진행 중, 2027년 신규 목표 언급 없음. 호르무즈 신규 독립 확인 사건 없음 — 같은 주장 확산만 확인, 신규 미확인 주장 2건 (IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장). Sodrak 02:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.1 유지.</p>")
RMS_PARA = ("<p><strong>08:49 PST 재확인 — 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0947 (정산가 아님). 스페인 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30) 예정 (이번 실행 시점 기준 아직 미발표). "
    "OPEC+ 42차 각료회의 종료 — MSC 평가 승인, 신규 쿼터 결정 2027년 6월 6일로 연기, 7개국 Q1 동결 확정. United Fidelity Bank 파산은 AP·CNN·FDIC/OCC로 독립 확인 완료. 호르무즈 신규 독립 확인 사건 없음 — Artesh·IRGC 주장 모두 미확인 유지. Sodrak 새 리비전 — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 확인, 최종 통합 점수 4.0으로 변경.</p>")
m['recent_market_summary'] = rep(m['recent_market_summary'], RMS_PARA_0749, RMS_PARA_0749 + '\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>08:49 PST 재확인 — 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기; Sodrak 새 리비전, 최종 통합 점수 4.0으로 변경:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "주말 indicative 1.0933–1.0947 (weekendmarkets Hyperliquid perp 1.0943, 갭 +0.05% <a href='https://weekendmarkets.site/weekend-dxy/' target='_blank'>[63]</a>; arincen 1.09470; ucapital 1.0940 <a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>; economies.com 1.0933; naif.ae 1.0939 — 정산가 아님); Finnhub 일봉 2026-11-27 종가 1.0935·고가 1.09866·저가 1.09312 재확인; marketradar·khodakhah의 금요일 종가 표기 1.0933은 제공자 차이로 기준값 1.0935 유지 <a href='https://marketradarpk.com/news/dollar-index-22-month-high-december-hike-priced/' target='_blank'>[284]</a>. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 11월 29일 09:00 ET 업데이트 동일 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; Fool의 100% 표기는 11월 10일 트윗 인용으로 새 CME 판독이 아니라 범위 유지; Odaily/TradingView의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%); 유로존 플래시 HICP 12-01 (컨센서스 3.9%). "
    "프랑스: S&P A+ 유지·전망 negative 재확인 (강등 아님); Euronext 11월 27일 11시 기준 OAT 4.74%·Bund 3.29% = 145bp <a href='https://www.weex.com/news/detail/sp-cuts-frances-credit-outlook-what-bitcoin-traders-should-watch-monday-erne32qxnc32361tvysr7jjc' target='_blank'>[334]</a>; Ideal Investisseur 주간 스프레드 153.1bp(11/23)→149.6→151.1→149.5→145.1bp(11/27) <a href='https://vision-market.com/en/news/next-french-presidential-election-d66126f8-ace6-49b1-85b8-89d21d33f3d7' target='_blank'>[164]</a> — 기준값 138bp는 BdF 기준 유지; PLF 상원 표결 12-09 예정. "
    "스페인 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30) 예정 (이번 실행 08:49 PT 기준 아직 미발표); 1차 투표율 내무부 공식 45.54% (2023년 동기 40.48% 대비 +5.06pp), El País 잠정 45.71% (+5.23pp)·ground.news 45.75% (+5.27pp)는 집계 기준 차이로 병기 — 투표 종료 20:00 CET(PT 11:00), 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후. "
    "<strong>OPEC+ 트리거 — 42차 OPEC+ 각료회의 종료: 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리)</strong> <a href='https://newscentraltv.com/opec-puts-off-contested-oil-capacity-decision/' target='_blank'>[331]</a>; 7개국 성명은 생산 수준·표·차기 회의 날짜를 담지 않았고 해상 경로 안전을 강조 <a href='https://edgeconsultancykw.com/seven-opec-countries-reaffirm-market-stability-safe-shipping-routes/' target='_blank'>[332]</a>; 2027년 전체 쿼터는 6월까지 미정; IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d; 주말 Brent 선물 ~$95.27 (정산가 아님), 화면 Brent ~$90.84는 2월물 가격 — 1월물 정산 $95.44와 혼동 금지, 1월물은 11월 30일(월) 만기. "
    "<strong>미국 은행 파산 — United Fidelity Bank 압류를 AP·CNN·FDIC/OCC로 독립 확인:</strong> 금요일 OCC 압류, 2024년 4월 이후 최대 은행 파산, 자산 $5.9bn·예금 $5.4bn, First Citizens 인수, FDIC 비용 $1.83bn, 2026년 7번째 은행 파산 <a href='https://www.lapost.com/content/federal-regulators-shut-6-billion-indiana-lender-in-biggest-bank-failure-in-over-two-years' target='_blank'>[333]</a> — Sodrak의 '단기 달러 약세 요인' 해석은 프레임으로 기록 (위험회피 시 달러 강세 가능성도 병기). "
    "호르무즈 신규 독립 확인 사건 없음 — Artesh 23:00 주장(Xinhua, 이미 참조 [290])·IRGC 일요일 아침 2척 주장(Sputnik·Tasnim 경유, apkwonders도 독립 확인 불가 명시)은 동일 사건의 확산 — 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지; 신규 미확인 주장 없음 (07:49의 IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장은 확산 중). "
    "Sodrak 새 리비전 확인 — 평균 5.0→4.8·중앙값 5.0 유지·47개→30개 기사, 점수 분포 표시 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 — 02:49의 검증 불가는 해소됨; 단, 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이); '유로존 인플레이션 완화'를 상승 요인으로 분류한 오류가 새 리비전에서 다시 재발; 1.0986 저항·1.0950 매도 목표 시점 낙후 지속; Morgan Stanley 1.08·$332bn 언급은 새 리비전에서 소멸. 최종 통합 점수 (3.2+4.8)/2 = 4.0으로 변경 (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값). "
    "주: 분포 합계 323개는 참조 322개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기 — 새 브리프 발행.")
assert c['other_key_points'][-1].startswith('<strong>07:49 PST 재확인'), c['other_key_points'][-1][:60]
c['other_key_points'].append(OTHER_PT)

def find_factor(lst, prefix):
    for i, f in enumerate(lst):
        if f.startswith(prefix):
            return i
    raise AssertionError('not found: ' + prefix)
i = find_factor(c['eur_usd_down_factors'], '<strong>호르무즈 미확인 주장 확산')
c['eur_usd_down_factors'][i] += (" 08:49 PT 현재 같은 주장의 확산만 확인 — Artesh 23:00 주장(Xinhua 경유, 이미 참조 [290])·IRGC 일요일 아침 2척 주장(Sputnik·Tasnim 경유, apkwonders도 독립 확인 불가 명시)은 동일 사건의 확산 — 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지; 신규 미확인 주장 없음 (07:49의 IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장은 확산 중).")
i = find_factor(c['eur_usd_down_factors'], '<strong>S&amp;P 전망 negative')
c['eur_usd_down_factors'][i] += (" 08:49 PT: Euronext 11월 27일 11시 기준 OAT 4.74%·Bund 3.29% = 145bp "
    "<a href='https://www.weex.com/news/detail/sp-cuts-frances-credit-outlook-what-bitcoin-traders-should-watch-monday-erne32qxnc32361tvysr7jjc' target='_blank'>[334]</a>; Ideal Investisseur 주간 스프레드 153.1bp(11/23)→149.6→151.1→149.5→145.1bp(11/27) "
    "<a href='https://vision-market.com/en/news/next-french-presidential-election-d66126f8-ace6-49b1-85b8-89d21d33f3d7' target='_blank'>[164]</a> — 기준값 138bp는 BdF 기준 유지.")
c['eur_usd_down_factors'].append(
    "<strong>미국 은행 파산 — 금융 안정성 우려 (08:49 추가):</strong> 미 규제당국이 금요일 United Fidelity Bank(자산 $5.9bn·예금 $5.4bn)를 압류해 First Citizens가 인수 — 2024년 4월 이후 최대 미국 은행 파산, FDIC 비용 $1.83bn, 2026년 7번째 은행 파산 (AP·CNN·FDIC/OCC 확인). Sodrak은 단기 달러 약세 요인으로 제시하나, 위험회피 심리는 달러 강세로 작용할 수도 있어 양면으로 기록 "
    "<a href='https://www.lapost.com/content/federal-regulators-shut-6-billion-indiana-lender-in-biggest-bank-failure-in-over-two-years' target='_blank'>[333]</a>.")
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>스페인 총선 투표'):
        c['major_economic_events'][i] = e + (" 08:49 PT 현재 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30)는 이번 실행 시점 기준 아직 미발표 (발표 41분 전).")
        break
else:
    raise AssertionError('Spain event not found')
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>OPEC+ 전체 회의'):
        c['major_economic_events'][i] = e + (" <strong>08:49 PT 트리거 — 42차 OPEC+ 각료회의 종료: 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리)</strong> "
            "<a href='https://newscentraltv.com/opec-puts-off-contested-oil-capacity-decision/' target='_blank'>[331]</a>; 7개국 성명은 생산 수준·표·차기 회의 날짜를 담지 않았고 해상 경로 안전을 강조 "
            "<a href='https://edgeconsultancykw.com/seven-opec-countries-reaffirm-market-stability-safe-shipping-routes/' target='_blank'>[332]</a>; 2027년 전체 쿼터는 6월까지 미정 — 월요일 아시아 개장이 첫 시장 반응.")
        break
else:
    raise AssertionError('OPEC event not found')

json.dump(d, open('eurusd-report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('JSON done: refs 322, avg 3.2, median 3.0')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-29 07:49 PST', '2026-11-29 08:49 PST', cnt=1, name='report ts')
h = rep(h, '주: 분포 합계 319개는 참조 318개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 7개국 Q1 동결 공식 성명 — 새 브리프 발행.</p>',
        '주: 분포 합계 319개는 참조 318개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 7개국 Q1 동결 공식 성명 — 새 브리프 발행.</p>\n' + SUM_PARA, name='html summary')
old_dist = ('분석된 기사 수: 318개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) 2점: 33개, 3점: 216개, 4점: 45개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '07:49 갱신에서 democrata OPEC+ 7개국 Q1 동결 공식 성명·wtbx Reuters OPEC+·ainvest 프랑스-이탈리아 금리 역전·updatefoxnews 호르무즈 신규 주장 종합·jfeed 호르무즈 주장 종합 5개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 (worldbyflow CME 98.9% 11월 27일 스냅샷은 애그리게이터 스레드라 제외; globalmarketreport247은 블로그라 제외; kurums Fed ~99%·admiralmarkets ECB 프리뷰·marketpandai NFP 프리뷰는 이미 참조 기사라 제외; '
    '주: 분포 합계는 319개로 참조 318개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
h = rep(h, old_dist, m['score_distribution'], name='html dist')
h = rep(h, '참조 기사 318개', '참조 기사 322개', name='html ref count')
r330 = [r for r in refs if r['reference_id'] == 330][0]
anchor_330 = f"<li><a href='{r330['url']}' target='_blank' rel='noopener'>[330] {r330['title']}</a></li>"
assert anchor_330 in h, 'ref 330 li not found'
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h.replace(anchor_330, anchor_330 + '\n' + new_lis.rstrip('\n'), 1)
rms_li = '<li>' + RMS_PARA_0749[3:-4] + '</li>'
h = rep(h, rms_li, rms_li + '\n' + '<li>' + RMS_PARA[3:-4] + '</li>', name='html RMS card')
other_tail = ('주: 분포 합계 319개는 참조 318개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 7개국 Q1 동결 공식 성명 — 새 브리프 발행.</li>')
h = rep(h, other_tail, other_tail + '\n<li>' + OTHER_PT + '</li>', name='html other card')
h = rep(h, "신규 미확인 주장 2건 — IRGC 대변인의 미군 아프리카의 뿔·케냐 신규 기지 건설 주장, 해군사령관 Irani의 봉쇄 돌파 주장 <a href='https://updatefoxnews.com/news/574/iran-claims-hormuz-blockade-broken-as-tankers-hit-mines-and-us-rethinks-gulf' target='_blank'>[329]</a> — 모두 독립 확인 없음, 미확인 주장 유지.</li>",
        "신규 미확인 주장 2건 — IRGC 대변인의 미군 아프리카의 뿔·케냐 신규 기지 건설 주장, 해군사령관 Irani의 봉쇄 돌파 주장 <a href='https://updatefoxnews.com/news/574/iran-claims-hormuz-blockade-broken-as-tankers-hit-mines-and-us-rethinks-gulf' target='_blank'>[329]</a> — 모두 독립 확인 없음, 미확인 주장 유지. 08:49 PT 현재 같은 주장의 확산만 확인 — Artesh 23:00 주장(Xinhua 경유, 이미 참조 [290])·IRGC 일요일 아침 2척 주장(Sputnik·Tasnim 경유, apkwonders도 독립 확인 불가 명시)은 동일 사건의 확산 — 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지; 신규 미확인 주장 없음 (07:49의 IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장은 확산 중).</li>", name='html Hormuz factor')
h = rep(h, "등급 유지에도 불구하고 전망 하향은 OAT-Bund 스프레드(금요일 종가 138bp로 정정됨)와 프랑스 재정 경로를 계속 유로의 할인 요인으로 남깁니다 <a href='https://www.reuters.com/markets/currencies/sp-revises-france-outlook-negative-mounting-budget-pressures-weak-growth-2026-11-27/' target='_blank'>[5]</a></li>",
        "등급 유지에도 불구하고 전망 하향은 OAT-Bund 스프레드(금요일 종가 138bp로 정정됨)와 프랑스 재정 경로를 계속 유로의 할인 요인으로 남깁니다 <a href='https://www.reuters.com/markets/currencies/sp-revises-france-outlook-negative-mounting-budget-pressures-weak-growth-2026-11-27/' target='_blank'>[5]</a> 08:49 PT: Euronext 11월 27일 11시 기준 OAT 4.74%·Bund 3.29% = 145bp <a href='https://www.weex.com/news/detail/sp-cuts-frances-credit-outlook-what-bitcoin-traders-should-watch-monday-erne32qxnc32361tvysr7jjc' target='_blank'>[334]</a>; Ideal Investisseur 주간 스프레드 153.1bp(11/23)→149.6→151.1→149.5→145.1bp(11/27) <a href='https://vision-market.com/en/news/next-french-presidential-election-d66126f8-ace6-49b1-85b8-89d21d33f3d7' target='_blank'>[164]</a> — 기준값 138bp는 BdF 기준 유지.</li>", name='html S&P factor')
bank_li = ("<li><strong>미국 은행 파산 — 금융 안정성 우려 (08:49 추가):</strong> 미 규제당국이 금요일 United Fidelity Bank(자산 $5.9bn·예금 $5.4bn)를 압류해 First Citizens가 인수 — 2024년 이후 최대 미국 은행 파산, FDIC 비용 $1.83bn, 2026년 7번째 은행 파산 (AP·CNN·FDIC/OCC 확인). Sodrak은 단기 달러 약세 요인으로 제시하나, 위험회피 심리는 달러 강세로 작용할 수도 있어 양면으로 기록 "
    "<a href='https://www.lapost.com/content/federal-regulators-shut-6-billion-indiana-lender-in-biggest-bank-failure-in-over-two-years' target='_blank'>[333]</a>.</li>")
hormuz_tail_new = "신규 미확인 주장 없음 (07:49의 IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장은 확산 중).</li></ul></section>"
h = rep(h, hormuz_tail_new, "신규 미확인 주장 없음 (07:49의 IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장은 확산 중).</li>\n" + bank_li + "</ul></section>", name='html bank factor insert')
h = rep(h, "2027년 전체 쿼터는 용량 감사 미해결로 미정 — 월요일 아시아 개장이 첫 시장 반응.</li>",
        "2027년 전체 쿼터는 용량 감사 미해결로 미정 — 월요일 아시아 개장이 첫 시장 반응. <strong>08:49 PT 트리거 — 42차 OPEC+ 각료회의 종료: 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리)</strong> <a href='https://newscentraltv.com/opec-puts-off-contested-oil-capacity-decision/' target='_blank'>[331]</a>; 7개국 성명은 생산 수준·표·차기 회의 날짜를 담지 않았고 해상 경로 안전을 강조 <a href='https://edgeconsultancykw.com/seven-opec-countries-reaffirm-market-stability-safe-shipping-routes/' target='_blank'>[332]</a>; 2027년 전체 쿼터는 6월까지 미정 — 월요일 아시아 개장이 첫 시장 반응.</li>", name='html OPEC event')
h = rep(h, "마드리드 47.1% (+6.3pp). 07:49 PT 현재 투표 진행 중 — 2차 투표율 발표는 18:30 CET(PT 09:30) 예정 (아직 미발표).",
        "마드리드 47.1% (+6.3pp). 07:49 PT 현재 투표 진행 중 — 2차 투표율 발표는 18:30 CET(PT 09:30) 예정 (아직 미발표). 08:49 PT 현재 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30)는 이번 실행 시점 기준 아직 미발표 (발표 41분 전).", name='html Spain event')
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-29 07:49 PST', '2026-11-29 08:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 07:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 08:49 PST 확인)', name='index h2')
BRIEF = ("<li><strong>11/29 08:49 트리거 브리프 — OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기 (Q1 동결은 확정)</strong> — 42차 OPEC+ 각료회의가 종료돼 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리, Reuters). 7개국 Q1 동결은 확정. 2027년 전체 쿼터는 6월까지 미정 — 월요일 아시아 개장이 첫 시장 반응. 금요일 정산 Brent $95.44·WTI $83.08 유지 (정산가 변경 없음). "
    "EUR/USD 금요일 종가 1.0935 유지 (Finnhub 일봉도 1.0935 일치; 주말 indicative 1.0933–1.0947 — 정산가 아님). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승). "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%). ECB 12월 인상 91–94.4% 유지 (OIS 94.4%). "
    "프랑스: S&P A+ 유지·전망 negative (강등 아님); Euronext 11월 27일 11시 기준 OAT 4.74%·Bund 3.29% = 145bp (기준값 138bp는 BdF 기준). "
    "스페인 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30) 예정 (이번 실행 시점 기준 아직 미발표); 1차 투표율 내무부 공식 45.54%·El País 잠정 45.71% 병기. "
    "호르무즈 신규 독립 확인 사건 없음 — Artesh 23:00 주장·IRGC 일요일 아침 2척 주장 모두 미확인. United Fidelity Bank 파산은 AP·CNN·FDIC/OCC로 독립 확인 (금요일 OCC 압류, 2024년 4월 이후 최대). "
    "<strong>Sodrak 새 리비전 확인 (08:50 PT, 크롤 2026-11-29 16:50 UTC) — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 확인 (144/30 = 4.8), 최종 통합 점수 4.0으로 변경 (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값).</strong> 정보 제공일 뿐 매매 조언이 아닙니다. 실시간 시세는 직접 확인하세요.</li>")
idx = rep(idx, '<h2>브리프 (최신순)</h2>\n<ul>\n', '<h2>브리프 (최신순)</h2>\n<ul>\n' + BRIEF + '\n', name='index brief insert')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
assert feed.count('Sun, 29 Nov 2026 15:49:00 GMT') == 3, 'expected 3x 15:49 (channel + snapshot + 07:49 trigger item)'
feed = feed.replace('Sun, 29 Nov 2026 15:49:00 GMT', 'Sun, 29 Nov 2026 16:49:00 GMT', 2)
assert feed.count('Sun, 29 Nov 2026 16:49:00 GMT') == 2
assert 'currency-updates-2026-11-29-opec-q1-freeze' in feed and 'Sun, 29 Nov 2026 15:49:00 GMT' in feed, '07:49 trigger item pubDate must stay 15:49'
NEW_DESC = ("EUR/USD 1.0935 (2026-11-27 금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉 종가도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주간 1.088–1.100 박스권). Brent 1월물 $95.44 (금요일 정산 기준, -1.2%, 주간 +3.1%, 11월 첫 주간 상승). WTI $83.08 (금요일 정산, -0.7%, 주간 -0.4%, 4주 연속 주간 하락 — WSJ). "
    "OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 일일 종가 기준; Boursorama/Reuters 종가 기준 약 144bp라는 별도 추정치는 측정 기준 차이; Finimize는 ~143bp로 보도). "
    "08:49 PST 트리거 — OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기, 새 브리프 발행: 42차 OPEC+ 각료회의가 종료돼 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리, Reuters); 7개국 자발적 감산 그룹의 2027년 Q1 현 수준 유지는 확정 (Demócrata, 공식 성명); 2027년 전체 쿼터는 6월까지 미정 — 월요일 아시아 개장이 첫 시장 반응; IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d. "
    "금요일 종가·정산가 변경 없음, 주말 새 정산 없음. EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 주말 indicative 1.0933–1.0947 — weekendmarkets Hyperliquid perp 1.0943 (10:50 ET, 갭 +0.05%), arincen 1.09470, ucapital 1.0940, economies.com 1.0933 (11월 29일 10:30 UTC), naif.ae 1.0939 — 정산가 아님; marketradar·khodakhah의 1.0933 표기는 제공자 차이로 기준값 1.0935 유지). "
    "DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 금 주말 indicative $3,668.50 (+2.91%, marketpandai 13:28 UTC — 참고 수준), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%, 1월 누적 50bp 65.5%; predictionmarketspicks 11월 29일 09:00 ET 업데이트 동일 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; Fool의 100% 표기는 11월 10일 트윗 인용으로 새 CME 판독이 아니라 범위 유지; Odaily/TradingView의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 17일 인상 확률 OIS 기준 94.4%, Reuters 설문 경제학자 71명 전원 25bp 인상 예상; Admiral Markets 12월 17일 프리뷰는 25bp 인상 시 예금금리 2.50%→2.75%, Nordea '거의 완전히 가격 반영'; De Cos 후계 '지명' 보도는 ECB 공식 발표 없어 '지지' 수준 유지. 유로존 11월 플래시 HICP 12-01 10:00 UTC(11:00 CET) 발표 예정 (컨센서스 3.9%, 10월 4.0%; Nomura 3.7%·코어 2.4%·Deutsche Bank 3.8%·Pantheon 4.1% 전망). "
    "주간 피벗(11월 29일–12월 6일): 중심 1.09407·R1 1.10001·S1 1.08755. 프랑스·스페인 11월 플래시 HICP 둔화 — 프랑스 국가 CPI 2.9% y/y (조화 HICP 3.2%, 예상 3.6%·10월 3.7%), 스페인 4.1% (예상 4.7%·10월 4.9%) — 유로 하락 요인으로 분류. "
    "프랑스 새 결정 없음 — S&P 결정은 A+ 유지·전망 negative (강등 아님), 2027년 적자 전망 5.3%(정부 목표 5% 미달); 국민의회 11월 4일 세입 부분 458대 0 부결; PLF 상원 표결 12-09, 의회 헌법 기한 12-17; Euronext 11월 27일 11시 기준 OAT 4.74%·Bund 3.29% = 145bp (Weex); Ideal Investisseur 주간 스프레드 153.1bp(11/23)→149.6→151.1→149.5→145.1bp(11/27) — 기준값 138bp는 BdF 기준; ING 11월 4일 노트는 OAT-Bund 150bp를 선거 불확실성 기간 하한으로 전망, Q3 적자 5.6% (Q2 5.3%에서 확대). "
    "OAT-Bund 금요일 종가 138bp (BdF/Bundesbank 일일 종가 기준; Reuters 종가 기준 OAT 4.6992%·Bund 3.2642% ≈143.5bp, Ideal Investisseur 145.1bp는 측정 기준 차이). "
    "<strong>스페인 총선 투표 진행 중:</strong> 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00), 1차 투표율: 내무부 공식 45.54% (14:00 CET 기준, 2023년 동기 40.48% 대비 +5.06pp, 우편투표 미포함 대면 기준), El País 잠정 집계 45.71% (+5.23pp)·ground.news 45.75% (+5.27pp)는 집계 기준 차이로 병기; 지역별 바스크 47.30% (+10.1pp)·카탈루냐 45.23% (+8.1pp)·발렌시아 50.92%·마드리드 47.1% (+6.3pp); 2차 투표율 발표 18:30 CET(PT 09:30) 예정 (이번 실행 08:49 PT 기준 아직 미발표), 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후; 유권자 38,728,356명(해외 270만 명 포함). 최종 여론조사(11월 23일) PP ~31–32%·PSOE ~27.8–31%·Vox ~17–19%, PP+Vox 187–190석 전망 — 참고 수준이며, Euronews의 4개 여론조사 분석(11월 22일)은 PP 127–133석·PSOE 98–119석·Vox 63–80석으로 전망 — 모두 투표 전 전망이지 개표 결과가 아님. 투표율 전망 74–80%(40년 만의 최고 수준 관측). "
    "OPEC+ 오늘(11월 29일) 13:00 GMT(PT 05:00) 4개 화상 회의 종료 — 42차 각료회의에서 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리, Reuters); 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표 (Demócrata), 7개국 성명은 생산 수준·표·차기 회의 날짜를 담지 않았고 해상 경로 안전을 강조; 2027년 전체 쿼터는 6월까지 미정; 이라크가 정식 상향 요구(4.9mb/d 감사치 거부, 600만 b/d 인정 요구, 현행 목표 443.1만 b/d), 카자흐스탄도 상향 요구; Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상. Reuters 11월 29일 보도는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술 — 종전 '미확인 주장' 표기를 Reuters 보도 수준으로 변경. 금요일 정산 Brent $95.44 (-1.2%, 주간 +3.1%, 11월 첫 주간 상승), WTI $83.08 (-0.7%). 주말 Brent 선물 ~$95.27 (energyreader, 11월 29일 09:45 UTC 스냅샷 — 정산가 아님). 화면에 보이는 Brent ~$90.84는 2월물 가격으로, 1월물 정산 $95.44와 혼동 금지 — 1월물은 11-30(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — Artesh 11월 28일 23:00 기뢰 피격 주장은 Xinhua 경유로 확산 (이미 참조 [290], 동일 사건); IRGC 일요일 아침 2척 기뢰 피격 주장은 Sputnik·Tasnim 경유로 확산, apkwonders도 독립 확인 불가 명시 — 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지; 이란 해군사령관은 호르무즈 해협이 조건 충족 전까지 폐쇄 상태라고 주장; 후티의 사우디 인프라 5건 공격 주장·사우디 26명 사망 집계·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습·후티 Jeddah 항구 위협 보도도 독립 확인 없어 미확인 주장 유지; CENTCOM은 유조선 탈환·링컨함 피격 주장을 날조로 일축; CENTCOM은 11월 26일 Pacific Archer 추진 동력을 무력화했고 봉쇄 단속으로 158척을 전환·6척을 무력화. RegionAlert — IMO 기준 300척·6,000명 지연, 유조선 일일 통과 8–15척(평시 35–40척). JMIC 집계 11월 1일 이후 호르무즈 유조선 17척 피격. "
    "<strong>미국 은행 파산 — United Fidelity Bank 압류를 AP·CNN·FDIC/OCC로 독립 확인:</strong> 금요일 OCC 압류, 2024년 4월 이후 최대 미국 은행 파산, 자산 $5.9bn·예금 $5.4bn, First Citizens 인수, FDIC 비용 $1.83bn, 2026년 7번째 은행 파산. Sodrak의 '단기 달러 약세 요인' 해석은 프레임으로 기록 (위험회피 시 달러 강세 가능성도 병기). "
    "<strong>Sodrak 새 리비전 확인 (08:50 PT, 크롤 2026-11-29 16:50 UTC) — 평균 5.0→4.8·중앙값 5.0 유지·범위 2–10·47개→30개 기사, 점수 분포 표시 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 — 02:49의 검증 불가는 해소됨; 단, 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이); '유로존 인플레이션 완화'를 상승 요인으로 분류한 오류가 새 리비전에서 다시 재발; 1.0986 저항·1.0950 매도 목표 시점 낙후 지속; Morgan Stanley 1.08·$332bn 언급은 새 리비전에서 소멸. 최종 통합 점수 (3.2+4.8)/2 = 4.0으로 변경 (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값).</strong>\n"
    "10월 PCE 헤드라인 3.8% y/y, 코어 3.3% y/y. 다음 촉매: OPEC+ 2026-11-29 (42차 각료회의 종료, 2027년 쿼터 결정 2027년 6월로 연기), 독일 CPI 11-30, 유로존 플래시 HICP 12-01, 미국 NFP 12-04, Fed 12-09, ECB 12-17, 11월 PCE 12-23. 장중 가격과 정산 가격은 구분해 표기합니다.")
NEW_DESC = NEW_DESC.replace('&', '&amp;')
assert NEW_DESC.count('<strong>') == NEW_DESC.count('</strong>') == 3
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '07:49 PST 트리거' in old_inner, 'snapshot desc anchor missing'
feed = feed[:di+len('<description>')] + NEW_DESC + feed[dj:]
NEW_ITEM = ("""    <item>
      <title>OPEC+ 전체 회의 종료 — 2027년 쿼터 결정, 2027년 6월로 연기 (Q1 동결은 확정)</title>
      <link>https://newscentraltv.com/opec-puts-off-contested-oil-capacity-decision/</link>
      <guid isPermaLink="false">currency-updates-2026-11-29-opec-full-meeting</guid>
      <pubDate>Sun, 29 Nov 2026 16:49:00 GMT</pubDate>
      <description>42차 OPEC+ 각료회의가 11월 29일(일) 종료돼 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기했다 (협의는 2027년 3월 말까지 마무리, Reuters). 7개국 자발적 감산 그룹의 2027년 Q1 현 수준 유지는 확정. 2027년 전체 쿼터는 6월까지 미정 — 월요일 아시아 개장이 첫 시장 반응. 금요일 정산 Brent $95.44·WTI $83.08 유지 (정산가 변경 없음). 정보 제공일 뿐 매매 조언이 아닙니다. 실시간 시세는 직접 확인하세요.</description>
    </item>
""")
anchor = "    <item>\n      <title>주간 마감 — Brent 금요일 정산 $95.44, OPEC+ 일요일 회의 대기</title>"
assert anchor in feed, 'week-wrap anchor missing'
feed = feed.replace(anchor, NEW_ITEM + anchor, 1)
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')
print('PART 1 DONE')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-29 07:49 PST', '2026-11-29 08:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '최근 재확인:</strong> 2026-11-29 07:49–07:51 PT — Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사) · 트리거: OPEC+ 7개국 Q1 동결 공식 성명 (자세한 기록은 맨 아래 변경 로그)',
    '최근 재확인:</strong> 2026-11-29 08:49–08:50 PT — Sodrak 새 리비전: 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 확인 (144/30 = 4.8) · 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기 (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
cmp_ = rep(cmp_,
    '(보고서 날짜 본문 미표시 — 2026-11-29 10:50 UTC 크롤 기준 신규 리비전; 갱신 시각·리비전 수는 이번 가져오기 화면에 표시되지 않음)',
    '(보고서 날짜 2026-11-29 본문 표시 — 2026-11-29 16:50 UTC 크롤 기준 신규 리비전; 갱신 시각·리비전 수는 이번 가져오기 화면에 표시되지 않음)', name='compare hero2')
# --- table: report date ---
cmp_ = rep(cmp_,
    '<td>2026-11-29(신규 리비전 — 본문 날짜 미표시, 2026-11-29 10:50 UTC 크롤 확인)</td><td><span class="warn">날짜 다름</span> — B가 새 리비전으로 갱신됐으나 본문에 날짜 미표시, A는 금요일 거래일 기준 유지</td>',
    '<td>2026-11-29 (본문 표시, 2026-11-29 16:50 UTC 크롤 확인)</td><td><span class="warn">날짜 다름</span> — B가 새 리비전으로 갱신됐고 본문에 날짜 표시됨, A는 금요일 거래일 기준 유지</td>', name='compare date row')
# --- table: sentiment score ---
old_a = ("평균 3.2 · 중앙값 3.0 · 범위 2–7 · 기사 318개 (07:49 갱신: democrata OPEC+ 7개국 Q1 동결 공식 성명·wtbx Reuters OPEC+·ainvest 프랑스-이탈리아 금리 역전·updatefoxnews 호르무즈 신규 주장 종합·jfeed 호르무즈 주장 종합 5개 추가; worldbyflow CME 98.9% 11월 27일 스냅샷은 애그리게이터 스레드라 제외; globalmarketreport247은 블로그라 제외; kurums Fed ~99%·admiralmarkets ECB 프리뷰·marketpandai NFP 프리뷰는 이미 참조라 제외; "
    "주: 분포 합계 319개는 참조 318개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
new_a = ("평균 3.2 · 중앙값 3.0 · 범위 2–7 · 기사 322개 (08:49 갱신: newscentraltv OPEC+ 전체 회의 종료·edgeconsultancykw 7개국 성명·lapost United Fidelity Bank 파산·weex 프랑스 S&P/스프레드 4개 추가; weekendmarkets DXY 프록시·ucapital 유럽 매크로 주간·vision-market 프랑스 주간 랩·chinaview Artesh 기뢰 주장·energyreader 주말 Brent는 이미 참조라 제외; bworldonline·okaynews는 newscentraltv와 동일 Reuters 보도라 제외; eigof의 WTI $83.33·Brent $90.76 표기는 Reuters 정산가와 충돌해 제외; "
    "주: 분포 합계 323개는 참조 322개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
cmp_ = rep(cmp_, old_a, new_a, name='compare A cell')
cmp_ = rep(cmp_,
    '평균 <strong>5.0</strong> · 중앙값 <strong>5.0</strong> · 범위 0–10 · 분석 기사 47개 · 점수 분포 본문 미표시 — 합계·평균 검증 불가 (02:49 재확인 — 새 리비전)',
    '평균 <strong>4.8</strong> · 중앙값 <strong>5.0</strong> · 범위 2–10 · 분석 기사 30개 · 점수 분포 표시 (5점 28개·2점 2개) — 합계 30 = 표기 30, 평균 재계산 144/30 = 4.8 정합 (08:49 재확인 — 새 리비전)', name='compare B cell')
cmp_ = rep(cmp_,
    '<span class="warn">B 검증 불가</span> — 점수 분포 미표시로 평균 5.0의 내부 정합성을 확인할 수 없음 (22:49 버전의 분포 정합 31=31은 구 버전 기준 유지). 최종 대표값은 양 평균의 평균 (3.2+5.0)/2 = <strong>4.1</strong>',
    '<span class="ok">B 정합 확인</span> — 점수 분포 표시로 평균 4.8의 내부 정합성을 확인 (144/30 = 4.8). 최종 대표값은 양 평균의 평균 (3.2+4.8)/2 = <strong>4.0</strong> (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값)', name='compare score verdict')
# --- table: internal consistency ---
cmp_ = rep(cmp_,
    '분포 합계 319개 vs 표기 기사 수 318개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1030/319 = 3.23 → 3.2)',
    '분포 합계 323개 vs 표기 기사 수 322개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1042/323 = 3.23 → 3.2)', name='compare consistency A')
cmp_ = rep(cmp_,
    '점수 분포 본문 미표시 — 합계·평균 검증 불가 (평균 5.0·중앙값 5.0·47개 표기만 확인)',
    '점수 분포 표시됨 — 합계 30개 = 표기 30개, 평균 4.8 재계산 정합 (144/30 = 4.8). 단, 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 (목록 잘림 가능성)', name='compare consistency B')
cmp_ = rep(cmp_,
    '<span class="warn">A만 정합, B 검증 불가</span> — B의 22:49 분포 정합(31=31)은 구 버전 기준 유지. 새 리비전은 분포 미표시로 평균 5.0의 정합성을 확인할 수 없음 (평균 +0.75)',
    '<span class="ok">양쪽 정합</span> — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 분포 정합 확인 (02:49의 B 검증 불가는 해소됨). 참조 목록 29개 vs 분포 30개 차이는 확인 불가로 기록', name='compare consistency verdict')
# --- table: methodology ---
cmp_ = rep(cmp_,
    '22:49→02:49 PT 사이 31개→47개로 교체, 평균 4.25→5.0 (+0.75) — 분포 미표시로 교체 내역 검증 불가',
    '02:49→08:49 PT 사이 47개→30개로 교체, 평균 5.0→4.8 (−0.2) — 분포 표시로 교체 내역 부분 검증 가능 (5점 28·2점 2)', name='compare method B')
cmp_ = rep(cmp_,
    '<span class="warn">교체 주의</span> — 평균 상승은 분포 교체 효과로 보이나, 분포 미표시로 내역 검증 불가',
    '<span class="warn">교체 확인</span> — 47개→30개 축소는 기사 교체, 분포 표시로 평균 검증 가능해짐 (02:49의 검증 불가는 해소됨)', name='compare method verdict')
# --- table: price basis ---
cmp_ = rep(cmp_,
    '1.0950을 매도 목표·저항선으로 제시 — 금요일 종가 1.0935가 이미 목표 아래로, 목표 시점 낙후',
    '1.0950을 매도 목표·저항선으로 제시 — 금요일 종가 1.0935가 이미 목표 아래로, 목표 시점 낙후 (08:49 새 리비전에도 1.0986 저항·1.0950 매도 목표 유지)', name='compare price B')
# --- table: macro ---
cmp_ = rep(cmp_,
    '코어 PCE 3.3% (예상 상회), Q3 GDP 4.3%, Shinyoung Fed 12월 +25bp·1분기 추가 1회 → 4.25–4.50% 전망, Morgan Stanley EUR/USD 2027년 말 1.08 전망, Q3 연방 부채 이자 $332bn (Seeking Alpha 인용 — 독립 확인 없음)',
    '코어 PCE 3.3% (예상 상회), Q3 GDP 4.3%, Shinyoung Fed 12월 +25bp·1분기 추가 1회 → 4.25–4.50% 전망, United Fidelity Bank 파산(2024년 이후 최대, AP·CNN·FDIC 확인 — 사건 자체 확인됨), 이란 리알 달러당 ~3백만 리알 급락 (Investing.com 인용), S&P 500 10월 고점 대비 11.6% 하락 조정 국면 (Sodrak 인용, 독립 확인 없음)', name='compare macro B')
cmp_ = rep(cmp_,
    '<span class="ok">대체로 일치</span> — Q3 GDP 4.3%는 BEA 2차 추정치와 일치. $332bn·Morgan Stanley 1.08은 Sodrak 인용 수준으로만 기록, 실업수당 189k는 새 리비전 본문에 미등장',
    '<span class="ok">대체로 일치</span> — Q3 GDP 4.3%는 BEA 2차 추정치와 일치. United Fidelity 파산은 우리 보고서가 AP·CNN·FDIC로 독립 확인해 참조 [333] 추가. 이란 리알·S&P 500 조정은 Sodrak 인용 수준으로만 기록, Morgan Stanley 1.08·$332bn은 새 리비전에서 소멸', name='compare macro verdict')
# --- table: Spain/France inflation ---
cmp_ = rep(cmp_,
    '하락 요인으로 분류 (물가 둔화 → ECB 긴축 명분 약화) — 22:49 리비전의 상승 요인 분류 오류를 새 리비전에서 수정',
    '상승 요인으로 재분류 (물가 둔화가 ECB 인상 압박 완화) — 02:49 리비전에서 하락 요인으로 수정됐던 오류가 새 리비전에서 다시 상승 요인으로 재발', name='compare infl B')
cmp_ = rep(cmp_,
    '<span class="ok">일치 (수정됨)</span> — B가 구 버전 오류를 수정, A 분류(하락 요인)와 일치',
    '<span class="bad">불일치 (재발)</span> — B가 다시 상승 요인으로 분류, A는 하락 요인(ECB 긴축 명분 약화) 유지', name='compare infl verdict')
# --- table: technical ---
cmp_ = rep(cmp_,
    '지지 1.0875–1.0900, 이후 1.0780–1.0825; 저항 1.0950–1.0975, 이후 1.1000–1.1010·1.1050–1.1070; 1.0950 아래 유지 시 매도 유효, 목표 1.0950·추가 하락 1.0864; 200일선 아래; 1.1000 돌파 가능성도 언급',
    '대칭 삼각형 패턴: 저항 1.0986, 1.0980 아래 하락 시 1.0864까지, 1.10 위 안착 시 1.1113까지; 1.0950 매도 목표 유지', name='compare tech B')
# --- table: source quality ---
cmp_ = rep(cmp_,
    '<td>280개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>',
    '<td>322개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>', name='compare src A')
cmp_ = rep(cmp_,
    '참조 목록이 화면에서 잘려 47개 중 일부만 확인 ("... (and others)"). 확인된 참조에 YouTube·news.google.com·theglobeandmail·advisorperspectives·mynews13·mbiz.heraldcorp·vocal.media·podcast(Apple) 포함 — 약한 출처 비판 유지. 구 버전(v2 기준) 각주 38개 중 [1] X 게시물·[15] BigGo 쇼핑 페이지 혼입·[13] “ECB 금리 인하” 충돌은 구 버전 지적',
    '참조 목록 화면 표시 29개 (분포 표기 30개와 1개 차이 — 목록 잘림 가능성). 확인된 참조에 YouTube·X·news.google.com·podcast(Apple)·vocal.media 포함 — 약한 출처 비판 유지. 구 버전(v2 기준) 각주 38개 중 [1] X 게시물·[15] BigGo 쇼핑 페이지 혼입·[13] “ECB 금리 인하” 충돌은 구 버전 지적', name='compare src B')
cmp_ = rep(cmp_,
    '<span class="warn">부분 확인</span> — 목록 잘림으로 전체 검증 불가, 확인된 참조에 약한 출처 포함. 구 버전 오염 지적은 해당 버전 기준 유지',
    '<span class="warn">부분 확인</span> — 목록 표시 29개 vs 분포 30개, 1개 차이. 확인된 참조에 약한 출처 포함. 구 버전 오염 지적은 해당 버전 기준 유지', name='compare src verdict')
# --- table: revision history ---
cmp_ = rep(cmp_,
    '리비전 수·갱신 시각·보고서 날짜 이번 화면 미표시 (2026-11-29 10:50 UTC 크롤 기준 신규 리비전 확인)',
    '보고서 날짜 2026-11-29 본문 표시, 리비전 수·갱신 시각 미표시 (2026-11-29 16:50 UTC 크롤 기준 신규 리비전 확인)', name='compare rev B')

# --- criticism section: appends to existing items ---
cmp_ = rep(cmp_,
    '해당 비판은 해소됐습니다.</li>',
    '해당 비판은 해소됐습니다. (08:49 재확인: 새 리비전에서 다시 상승 요인으로 재등장 — 재발.)</li>', name='crit fix-resolved')
cmp_ = rep(cmp_,
    '금리차 논리상 ECB 인상 명분 약화는 유로 하락 요인으로, 우리 보고서 분류(하락 요인)를 유지합니다. <strong>(02:49 정정: 새 리비전에서 하락 요인으로 재분류돼 해소됐습니다.)</strong></li>',
    '금리차 논리상 ECB 인상 명분 약화는 유로 하락 요인으로, 우리 보고서 분류(하락 요인)를 유지합니다. <strong>(02:49 정정: 새 리비전에서 하락 요인으로 재분류돼 해소됐습니다.)</strong> (08:49 재확인: 새 리비전에서 다시 상승 요인으로 재등장 — 재발, 해소되지 않음.)</li>', name='crit fix-recur')
cmp_ = rep(cmp_,
    'United Fidelity Bank 압류(2024년 이후 최대 규모)를 단기 달러 약세 요인으로 제시 — mynews13 인용으로, 1차 확인은 없습니다.</li>',
    'United Fidelity Bank 압류(2024년 이후 최대 규모)를 단기 달러 약세 요인으로 제시 — mynews13 인용으로, 1차 확인은 없습니다. (08:49 정정: AP·CNN·FDIC/OCC로 사건 자체 독립 확인 완료 — 금요일 OCC 압류, 2024년 4월 이후 최대, 자산 $5.9bn, First Citizens 인수, FDIC 비용 $1.83bn. \'단기 달러 약세 요인\' 해석은 Sodrak 프레임.)</li>', name='crit bank')
cmp_ = rep(cmp_,
    '유로 투기 매도 76,600계약(Substack 인용), 대중 최대 40% 관세 계획(VT Markets 인용)은 새 리비전 본문에 미등장으로, Sodrak 인용 수준으로만 기록하고 우리 독립 확인은 없습니다.</li>',
    '유로 투기 매도 76,600계약(Substack 인용), 대중 최대 40% 관세 계획(VT Markets 인용)은 새 리비전 본문에 미등장으로, Sodrak 인용 수준으로만 기록하고 우리 독립 확인은 없습니다. (08:49 재확인: 새 리비전 본문·참조 목록에서 $332bn·76,600계약·40% 관세 언급 미확인 — 구 버전 지적은 해당 버전 기준 유지.)</li>', name='crit unverified')
cmp_ = rep(cmp_,
    '고득점 기사 비중이 얼마나 늘었는지 알 수 없어, 평균 상승이 기사 교체 효과인지 신규 고득점 추가인지 판정 불가합니다.</li>',
    '고득점 기사 비중이 얼마나 늘었는지 알 수 없어, 평균 상승이 기사 교체 효과인지 신규 고득점 추가인지 판정 불가합니다. (08:49 정정: 새 리비전은 분포를 표시해 평균 4.8 검증 가능 — 5점 28·2점 2 = 30개, 144/30 = 4.8 정합. 02:49의 검증 불가는 해소됨.)</li>', name='crit jump')
cmp_ = rep(cmp_,
    '범위 0–10 — 0점 기사가 무엇인지 분포·참조 목록 미표시로 확인 불가합니다.</li>',
    '범위 0–10 — 0점 기사가 무엇인지 분포·참조 목록 미표시로 확인 불가합니다. (08:49 정정: 새 리비전 범위 2–10으로 0점 기사 없음.)</li>', name='crit zero')
cmp_ = rep(cmp_,
    '1.0950을 매도 목표·저항선으로 제시하나, 금요일 종가 1.0935가 이미 목표 아래입니다 — 목표가 이미 달성된 상태로 제시돼 시점이 낙후됐습니다.</li>',
    '1.0950을 매도 목표·저항선으로 제시하나, 금요일 종가 1.0935가 이미 목표 아래입니다 — 목표가 이미 달성된 상태로 제시돼 시점이 낙후됐습니다. (08:49 재확인: 새 리비전에도 1.0986 저항·1.0950 매도 목표 유지 — 시점 낙후 지속.)</li>', name='crit target')
cmp_ = rep(cmp_,
    '목록은 “... (and others)”로 잘려 47개 전체 검증은 여전히 불가합니다. 약한 출처 비판은 유지합니다.</li>',
    '목록은 “... (and others)”로 잘려 47개 전체 검증은 여전히 불가합니다. 약한 출처 비판은 유지합니다. (08:49 재확인: 새 리비전 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이, 목록 잘림 가능성. 확인된 참조에 YouTube·X·podcast(Apple)·vocal.media·news.google.com 포함 — 약한 출처 비판 유지.)</li>', name='crit refs')
cmp_ = rep(cmp_,
    '2027년 말 EUR/USD 1.08 전망을 인용 — 단일 기관 전망으로, 우리 보고서의 1.0881·1.0800 지지선과는 방향이 일치하나 수치의 근거는 Sodrak 인용 수준입니다.</li>',
    '2027년 말 EUR/USD 1.08 전망을 인용 — 단일 기관 전망으로, 우리 보고서의 1.0881·1.0800 지지선과는 방향이 일치하나 수치의 근거는 Sodrak 인용 수준입니다. (08:49 재확인: 새 리비전 본문·참조 목록에서 미등장 — 구 버전 지적은 해당 버전 기준 유지.)</li>', name='crit ms')
cmp_ = rep(cmp_,
    '새 리비전에도 동일 수치가 재등장 — 여전히 Seeking Alpha 단일 인용으로, 독립 확인은 없습니다.</li>',
    '새 리비전에도 동일 수치가 재등장 — 여전히 Seeking Alpha 단일 인용으로, 독립 확인은 없습니다. (08:49 재확인: 새 리비전 본문·참조 목록에서 미등장 — 구 버전 지적은 해당 버전 기준 유지.)</li>', name='crit 332')
cmp_ = rep(cmp_,
    '참조 목록이 화면에서 잘려 [1] X 게시물·[15] BigGo 쇼핑 페이지 혼입 여부를 최신본에서 확인할 수 없습니다. 구 버전 지적은 해당 버전 기준 유지합니다.</li>',
    '참조 목록이 화면에서 잘려 [1] X 게시물·[15] BigGo 쇼핑 페이지 혼입 여부를 최신본에서 확인할 수 없습니다. 구 버전 지적은 해당 버전 기준 유지합니다. (08:49 재확인: 새 리비전 참조 목록에 X 게시물[24]·YouTube[3][5][25] 확인, BigGo 쇼핑 페이지는 미등장.)</li>', name='crit contam')
# new criticism items after the $332bn li
NEW_CRIT = (
    '<li><strong>요인 분류 오류 재발(신규, 08:49):</strong> 새 리비전 상승 요인에 "유로존 인플레이션 압력 완화"가 재등장 — 02:49 리비전에서 하락 요인으로 수정됐던 오류가 다시 상승 요인으로 돌아왔습니다. 금리차 논리상 ECB 인상 명분 약화는 유로 하락 요인으로, 우리 보고서 분류(하락 요인)를 유지합니다.</li>\n'
    '<li><strong>분포 정합 확인(신규, 08:49):</strong> 새 리비전은 점수 분포를 표시합니다 — 5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8로 평균 정합 확인. 02:49의 검증 불가(분포 미표시)는 해소됐습니다. 단, 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 (목록 잘림 가능성, 확인 불가).</li>\n'
    '<li><strong>점수 하락·기사 교체(신규, 08:49):</strong> 평균 5.0→4.8·중앙값 5.0 유지·47개→30개 기사로 교체 — 5점 기사 28개가 대부분, 2점 2개. 기사 수 -17개는 교체 효과이며, 분포 표시로 내역 부분 검증이 가능합니다.</li>\n'
    '<li><strong>Trading Implications 내부 긴장(신규, 08:49):</strong> 요약은 Fed 12월 +25bp·1분기 추가 인상으로 4.25–4.50% 매파 경로를 강조하나, Trading Implications는 "2027년까지 금리 인상 기대 하향 조정"으로 달러 강세 압력 약화 가능성을 언급합니다 — 같은 보고서 내 방향 긴장입니다.</li>\n'
    '<li><strong>United Fidelity Bank 인용 — 사건 자체 독립 확인 완료(정정, 08:49):</strong> 02:49 비판의 "mynews13 인용, 1차 확인 없음"은 이번 실행에서 AP·CNN·FDIC/OCC로 확인됐습니다 — 금요일 OCC 압류, 2024년 4월 이후 최대 은행 파산, 자산 $5.9bn·예금 $5.4bn, First Citizens 인수, FDIC 비용 $1.83bn, 2026년 7번째 은행 파산. \'단기 달러 약세 요인\' 해석은 Sodrak 프레임으로 기록합니다 (위험회피 시 달러 강세로 작용할 수도 있음).</li>\n'
    '<li><strong>Morgan Stanley 1.08·$332bn 소멸(신규, 08:49):</strong> 새 리비전 본문·참조 목록에서 Morgan Stanley 2027년 말 1.08 전망과 Q3 연방 부채 이자 $332bn 언급이 사라졌습니다 — 구 버전 지적은 해당 버전 기준 유지합니다.</li>\n'
    '<li><strong>S&P 500 조정 11.6% 인용(신규, 08:49):</strong> 새 리비전 기타 포인트에 S&P 500이 10월 최고점 대비 11.6% 하락해 조정 국면이라는 인용 (limapagi·Seeking Alpha 경유) — 우리 독립 확인 없음, Sodrak 인용 수준으로 기록합니다.</li>\n'
    '<li><strong>이란 리알 급락 인용(신규, 08:49):</strong> 이란 리알이 달러당 약 3백만 리알까지 급락했다는 인용 (Investing.com 경유) — Sodrak 인용 수준으로 기록합니다.</li>\n'
    '<li><strong>1.0950 매도 목표 시점 낙후 지속(갱신, 08:49):</strong> 새 리비전에도 1.0986 저항·1.0950 매도 목표 유지 — 금요일 종가 1.0935가 이미 목표 아래입니다.</li>')
cmp_ = rep(cmp_,
    '새 리비전에도 동일 수치가 재등장 — 여전히 Seeking Alpha 단일 인용으로, 독립 확인은 없습니다. (08:49 재확인: 새 리비전 본문·참조 목록에서 미등장 — 구 버전 지적은 해당 버전 기준 유지.)</li>',
    '새 리비전에도 동일 수치가 재등장 — 여전히 Seeking Alpha 단일 인용으로, 독립 확인은 없습니다. (08:49 재확인: 새 리비전 본문·참조 목록에서 미등장 — 구 버전 지적은 해당 버전 기준 유지.)</li>\n' + NEW_CRIT, name='crit new items')
# self-criticism append
cmp_ = rep(cmp_,
    '결과는 23:00 UTC 이후 1차 매체로 재확인합니다.</li>',
    '결과는 23:00 UTC 이후 1차 매체로 재확인합니다.</li>\n<li><strong>United Fidelity Bank 파산 — 08:49 추가, Sodrak 인용을 1차 확인해 우리 보고서에 반영:</strong> Sodrak이 인용한 United Fidelity Bank 압류를 AP·CNN·FDIC/OCC로 독립 확인해 우리 보고서 참조 [333]으로 추가했습니다. \'단기 달러 약세 요인\'이라는 Sodrak의 해석은 프레임으로 기록하고, 위험회피 시 달러 강세 가능성도 하락 요인에 병기했습니다.</li>', name='selfcrit bank')

# --- final analysis ---
cmp_ = rep(cmp_,
    '<div class="value">4.1 / 10</div><div class="label">A 3.2 · B 5.0의 평균 (3.2+5.0)/2 = 4.1 — 약세 우위이나 중립 근접</div>',
    '<div class="value">4.0 / 10</div><div class="label">A 3.2 · B 4.8의 평균 (3.2+4.8)/2 = 4.0 — 약세 우위이나 중립 근접</div>', name='final kpi')
cmp_ = rep(cmp_,
    '아래로 1.0875–1.0900·1.0780–1.0825, 위로 1.0950–1.0975·1.1000–1.1010·1.1050–1.1070 (B의 새 레벨 반영)',
    '아래로 1.0864(B 추가 하락 목표)·1.0875–1.0900, 위로 1.0986(B 저항선)·1.1000–1.1010·1.1113 (B의 새 레벨 반영)', name='final levels')
cmp_ = rep(cmp_,
    '<p><strong>결론:</strong> 두 보고서의 방향은 같습니다 — Fed 매파 기조와 코어 PCE 3.3%가 만드는 달러 우위, 그 아래에서 유로가 박스권 하단을 시험하는 구도입니다. Sodrak이 새 리비전(평균 5.0·중앙값 5.0·47개 기사)으로 갱신됐으나, 점수 분포가 본문에 표시되지 않아 평균 5.0의 내부 정합성은 검증할 수 없습니다. 차이는 가격 시점(1.0950 매도 목표는 금요일 종가 1.0935에 이미 하회됨)에서 났고, 22:49 리비전의 물가 둔화 상승 요인 분류 오류는 새 리비전에서 하락 요인으로 수정돼 해소됐습니다. 최종 점수는 (3.2+5.0)/2 = <strong>4.1</strong>로 확정합니다 (이전 3.7은 Sodrak 4.25 반영 시 마지막 확인값으로, 현재 검증된 값이 아닙니다. 02:49 갱신에서 A 평균 3.2 유지, 참조 271개 → 280개).</p>',
    '<p><strong>결론:</strong> 두 보고서의 방향은 같습니다 — Fed 매파 기조와 코어 PCE 3.3%가 만드는 달러 우위, 그 아래에서 유로가 박스권 하단을 시험하는 구도입니다. Sodrak이 새 리비전(평균 4.8·중앙값 5.0·30개 기사, 분포 표시로 평균 정합 확인 144/30 = 4.8)으로 갱신됐고, 참조 목록 화면 표시 29개 vs 분포 표기 30개의 1개 차이는 확인 불가로 기록합니다. 차이는 가격 시점(1.0950 매도 목표는 금요일 종가 1.0935에 이미 하회됨)에서 났고, 22:49 리비전의 물가 둔화 상승 요인 분류 오류는 02:49 리비전에서 하락 요인으로 수정됐다가 새 리비전에서 다시 상승 요인으로 재발했습니다. 최종 점수는 (3.2+4.8)/2 = <strong>4.0</strong>으로 확정합니다 (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값으로, 현재 검증된 값이 아닙니다. 08:49 갱신에서 A 평균 3.2 유지, 참조 318개 → 322개).</p>', name='final conclusion')
cmp_ = rep(cmp_,
    '오늘 OPEC+ 7개국 공식 성명(2027년 Q1 동결)으로 7개국분 결정은 확정됐고, 전체 OPEC+ 회의 결과와 스페인 총선 결과(23:00 UTC), 월요일 독일 11월 CPI와 OAT-Bund 개장이 주말 리스크입니다.',
    '오늘 OPEC+ 전체 회의가 종료돼 42차 각료회의에서 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기했으며(협의는 2027년 3월 말까지 마무리), 7개국 Q1 동결은 확정됐습니다. 스페인 총선 결과(23:00 UTC), 월요일 독일 11월 CPI와 OAT-Bund 개장이 주말 리스크입니다.', name='final trading')
cmp_ = rep(cmp_,
    '반등은 1.0950–1.0975(B 저항선) → 1.1000–1.1010·1.1050–1.1070(B 저항대) 순으로 저항을 확인해야 합니다.',
    '반등은 1.0986(B 저항선) → 1.1000–1.1010·1.1113(B 저항대) 순으로 저항을 확인해야 합니다.', name='final trading2')
cmp_ = rep(cmp_,
    '1.0875–1.0900(B 지지선)과 1.0864(B 추가 하락 목표)가 다음 확인선이고, 아래로는 B가 제시한 1.0780–1.0825 지지대도 봅니다.',
    '1.0864(B 추가 하락 목표)와 1.0875–1.0900(B 지지선)이 다음 확인선입니다.', name='final trading3')
# --- final up/down factors ---
cmp_ = rep(cmp_,
    'United Fidelity Bank 압류(2024년 이후 최대 규모) 소식이 단기 달러 약세 요인으로 제시됨 — B 인용(mynews13), 1차 확인 없음.</li>',
    'United Fidelity Bank 압류(2024년 이후 최대 규모) 소식이 단기 달러 약세 요인으로 제시됨 — B 인용(mynews13), 1차 확인 없음. (08:49 정정: AP·CNN·FDIC/OCC로 사건 자체 독립 확인 완료 — 우리 보고서 참조 [333] 추가. \'단기 달러 약세\' 해석은 B 프레임; 위험회피 시 달러 강세로 작용할 수도 있음.)</li>', name='final up bank')
cmp_ = rep(cmp_,
    '후티 5건 공격 주장·사우디 26명 사망 집계도 미확인)</li>',
    '후티 5건 공격 주장·사우디 26명 사망 집계도 미확인) 08:49 추가: 이란 정규군 해군(Artesh)이 토요일 23:00(현지시간) 별개 주장 — 3척 진입·1척 기뢰 피격·2척 회항 (Xinhua) — 선박명·국적·UKMTO 확인 없어 미확인 주장 유지; IRGC 일요일 아침 2척 주장(Sputnik·Tasnim 경유, 200만 배럴 이상 적재 유조선 Khasab 북쪽 피격)도 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지 (apkwonders도 독립 확인 불가 명시).</li>', name='final down hormuz')
# --- events calendar ---
cmp_ = rep(cmp_,
    '(11-29 02:49 갱신: 회의는 13:00 GMT(PT 05:00) 개최 — 결정은 일요일 늦은 시각 발표 예상, 월요일 아시아 개장이 첫 반응) <strong>07:49 PT 트리거 — 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표 (Demócrata); Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도; 2027년 전체 쿼터는 용량 감사 미해결로 미정.</strong></li>',
    '(11-29 02:49 갱신: 회의는 13:00 GMT(PT 05:00) 개최 — 결정은 일요일 늦은 시각 발표 예상, 월요일 아시아 개장이 첫 반응) <strong>07:49 PT 트리거 — 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표 (Demócrata); Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도; 2027년 전체 쿼터는 용량 감사 미해결로 미정.</strong> <strong>08:49 PT 트리거 — 42차 OPEC+ 각료회의 종료: 2027년 생산능력(MSC) 평가 승인, 신규 쿼터 결정은 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리), 7개국 Q1 동결 확정 (Reuters).</strong></li>', name='compare events li')
# --- log (append at end of log section, before correction table) ---
LOG = ('<div class="alert"><strong>08:49 PST 재확인 (2026-11-29, 크롤 16:50 UTC) — 트리거: OPEC+ 전체 회의 종료, 2027년 쿼터 결정 2027년 6월로 연기:</strong> Sodrak browser.open 첫 시도 성공, <strong>새 리비전</strong> 확인 — 보고서 날짜 2026-11-29 본문 표시, 평균 5.0→<strong>4.8</strong>·중앙값 5.0 유지·범위 2–10·47개→<strong>30개</strong> 기사. '
    '점수 분포가 이번에는 표시됨 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 — 02:49의 검증 불가는 해소됨). 단, 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 (목록 잘림 가능성, 확인 불가). 최종 통합 점수 (3.2+4.8)/2 = <strong>4.0</strong>으로 변경 (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값). 우리 보고서 변경 사항: 참조 318개 → <strong>322개</strong> (newscentraltv OPEC+ 전체 회의 종료·edgeconsultancykw 7개국 성명·lapost United Fidelity Bank 파산·weex 프랑스 S&P/스프레드 4개 추가), 평균 3.2·중앙값 3.0 유지. '
    '<strong>트리거 브리프 발행:</strong> 42차 OPEC+ 각료회의 종료 — 2027년 생산능력(MSC) 평가 승인, 신규 쿼터 결정은 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리). 스페인 2차 투표율 발표는 18:30 CET(PT 09:30) 예정 (이번 실행 08:49 PT 기준 아직 미발표). United Fidelity Bank 파산은 AP·CNN·FDIC/OCC로 독립 확인 완료 (02:49의 "1차 확인 없음" 비판 정정). 호르무즈 신규 독립 확인 사건 없음 — Artesh 23:00 주장(Xinhua)·IRGC 일요일 아침 2척 주장(Sputnik·Tasnim 경유) 모두 미확인 주장 유지.</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
# --- correction table rows ---
cmp_ = rep(cmp_,
    '<strong>정정:</strong> INSEE 확정치는 Q1 -0.2%·Q2 0.0%(보합)·Q3 -0.2% — 연속 위축이 아니며 기술적 침체도 아님. Q4가 음수여야 기술적 침체 성립 (03:49 갱신, INSEE)',
    '<strong>정정 (13:49, 03:49 정정 철회):</strong> INSEE 수정 국민계정 기준 Q2 미반올림 -0.02%로, Q1 -0.2%·Q2 -0.02%·Q3 -0.2% 3분기 연속 위축 — 기술적 침체 해당 (Reuters 보도). 03:49의 \'Q2 보합·침체 아님\' 정정은 철회됨', name='corr gdp')
cmp_ = rep(cmp_,
    '<strong>4.1</strong> (Sodrak 평균 4.25→5.0 변경 반영, (3.2+5.0)/2 = 4.1)',
    '<strong>4.0</strong> (Sodrak 평균 5.0→4.8 변경 반영, (3.2+4.8)/2 = 4.0)', name='corr score')
cmp_ = rep(cmp_,
    '<strong>정정 (22:49):</strong> 신규 버전은 분포 합계 31개 = 표기 31개로 일치 (재계산 132/31 = 4.258 → 4.25 정합) — 21:49 불일치 지적은 구 버전 기준으로 해소됨',
    '<strong>정정 (22:49):</strong> 신규 버전은 분포 합계 31개 = 표기 31개로 일치 (재계산 132/31 = 4.258 → 4.25 정합) — 21:49 불일치 지적은 구 버전 기준으로 해소됨 (08:49 추가: 새 리비전도 분포 합계 30개 = 표기 30개로 일치, 재계산 144/30 = 4.8 정합. 단, 참조 목록 화면 표시 29개와는 1개 차이.)', name='corr dist')
cmp_ = rep(cmp_,
    '새 리비전은 평균 5.0·중앙값 5.0·범위 0–10·47개 기사 — 최종 통합 점수 (3.2+5.0)/2 = <strong>4.1</strong>로 변경 (이전 3.7은 Sodrak 4.25 반영 시 마지막 확인값). 단, 점수 분포가 본문에 표시되지 않아 평균 5.0의 내부 정합성은 검증 불가',
    '새 리비전은 평균 5.0·중앙값 5.0·범위 0–10·47개 기사 — 최종 통합 점수 (3.2+5.0)/2 = <strong>4.1</strong>로 변경 (이전 3.7은 Sodrak 4.25 반영 시 마지막 확인값). 단, 점수 분포가 본문에 표시되지 않아 평균 5.0의 내부 정합성은 검증 불가 (08:49 정정: 새 리비전은 분포를 표시해 평균 4.8의 내부 정합성을 검증할 수 있음 — 5점 28·2점 2 = 30개, 144/30 = 4.8.)', name='corr sodrak0249')
NEW_ROW = ('<tr><td>Sodrak 새 리비전 (08:49)</td><td>평균 5.0·중앙값 5.0·범위 0–10·47개 기사 (02:49 리비전)</td>'
    '<td><strong>정정:</strong> 새 리비전은 평균 4.8·중앙값 5.0·범위 2–10·30개 기사 — 분포 표시(5점 28·2점 2)로 평균 정합 확인 (144/30 = 4.8). 최종 통합 점수 (3.2+4.8)/2 = <strong>4.0</strong>으로 변경 (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값). 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이</td></tr>')
cmp_ = rep(cmp_,
    '단, 점수 분포가 본문에 표시되지 않아 평균 5.0의 내부 정합성은 검증 불가 (08:49 정정: 새 리비전은 분포를 표시해 평균 4.8의 내부 정합성을 검증할 수 있음 — 5점 28·2점 2 = 30개, 144/30 = 4.8.)</td></tr>',
    '단, 점수 분포가 본문에 표시되지 않아 평균 5.0의 내부 정합성은 검증 불가 (08:49 정정: 새 리비전은 분포를 표시해 평균 4.8의 내부 정합성을 검증할 수 있음 — 5점 28·2점 2 = 30개, 144/30 = 4.8.)</td></tr>\n' + NEW_ROW, name='corr sodrak0849 row')
cmp_ = rep(cmp_,
    '<strong>정정:</strong> 금요일 종가 1.0935가 이미 목표 아래 — 목표 시점 낙후, 가격 기준은 A 종가 1.0935 채택',
    '<strong>정정:</strong> 금요일 종가 1.0935가 이미 목표 아래 — 목표 시점 낙후, 가격 기준은 A 종가 1.0935 채택 (08:49 재확인: 새 리비전에도 1.0986 저항·1.0950 매도 목표 유지 — 시점 낙후 지속.)', name='corr target')
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
