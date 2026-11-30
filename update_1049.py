# -*- coding: utf-8 -*-
"""Hourly update 2026-11-29 10:49 PST. Pattern follows update_0949.py.
New material since 09:49:
- NO TRIGGER. Spain voting closes 20:00 CET (11:00 PT) - at 10:49 PT no exit
  poll or result yet; provisional results from 21:00 CET (12:00 PT). 2nd
  turnout 68.14% (18:00 CET, record since 1979) unchanged. aheadofprint
  'PP-Vox coalition formed' is prediction-market content (settles Dec 29),
  NOT a result - excluded. zarknews/medium/dailyfoxnews are pre-close
  background - no new refs.
- OPEC+ follow-ups (same concluded meeting, no new decision): qncnews -
  DeGolyer and MacNaughton capacity assessment (Iraq ~4.9mb/d) endorsed as
  reference for 2027 baselines, targets deferred to 43rd meeting Jun 6 2027
  (or earlier); boereport same Reuters story - excluded.
- EUR/USD: Finnhub daily candle 2026-11-27 close 1.0935 re-confirmed
  (open 1.09701, high 1.09866, low 1.09312, prev close 1.09692, -0.31%).
  Weekend indicative 1.0933-1.0948 - weekendmarkets Hyperliquid perp 1.0944
  (17:50 UTC, gap +0.06% vs its close ref 1.0937 - provider difference).
  Weekend oil perp: Brent $90.33 (-0.39%, Feb), WTI $83.08 (-0.20%).
  financefeeds reference levels $98.06/$92.57 (already ref [322]).
- Fed odds unchanged ~94-99%: FrenzyCap live 99% futures (Kalshi 97%,
  Poly 96% - already a ref); noodlesresearch 12:54 UTC update (same URL
  [338]): FedWatch 98.6%, +71.5bp thru Jul 2027, 64.4% second hike by
  Jan 27, HY OAS 377bp / IG OAS 99bp both 1-year highs. Odaily/bbx 88-90%
  still excluded (conflicts with CME Nov 27 close 98.4%). gate.com profile
  CME trajectory (Nov 22 91.4% -> Nov 26 98% -> Nov 27 97.4%) is social
  profile - no ref.
- ECB: no new decision. OIS 94.4% unchanged; centralbank.watch 87.4%
  model-based - noted separately.
- France: no new decision. weex [334] / Talay [340] already refs;
  cryptonews.net is the same weex story - excluded.
- Hormuz: no new independent confirmation; same claims spreading only.
  theworldopinion consolidation [301] (already a ref): Artesh 23:00 detail
  (3 tankers in, 1 hit, 2 returned; Irani 'strait stays closed until goals
  met') = [290] same event; Sirik fishing-boat US drone claim (03:30,
  2 injured, 1 missing, owner Mahmoud Alafteh) still unconfirmed.
- Sodrak: browser.open first try success (10:51 PT, crawl 18:51 UTC) -
  SAME revision as 08:49, no change (avg 4.8, median 5.0, 30 articles,
  distribution 5pt 28 / 2pt 2 = 144/30 = 4.8 verified; refs shown 29).
  Final integrated score 4.0 unchanged.
New refs 341-343, all score 3. Distribution: 2pt 33, 3pt 229, 4pt 45, 5pt 16,
6pt 7, 7pt 2 = 332 (refs 331, +1 carryover). Sum 1069, 1069/332 = 3.22 -> 3.2;
median position 166 -> 3pt. Avg 3.2, median 3.0 maintained."""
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
assert len(refs) == 328 and refs[-1]['reference_id'] == 340, (len(refs), refs[-1]['reference_id'])
urls = {r['url'] for r in refs}
new_refs = [
    (341, 'OPEC Plus Endorses Capacity Assessment and Defers Output Decision to June 2027 (QNC News — DeGolyer and MacNaughton 용량 감사, 이라크 평가 ~4.9mb/d, 목표 결정 2027년 6월 6일 43차 회의 또는 더 이른 시점)',
     'https://qncnews.com/2026/11/29/opec-plus-endorses-capacity-assessment-and-defers-output-decision-to-june-2027/', 3),
    (342, 'Weekend Forex Prices Live — EUR/USD, USD/JPY & GBP/USD (Weekend Markets — Hyperliquid perp indicative 1.0944, 17:50 UTC, 갭 +0.06%, 주말 범위 1.0925–1.0948)',
     'https://weekendmarkets.site/weekend-forex/', 3),
    (343, 'Weekend Oil Price (WTI & Brent) Live (Weekend Markets — WTI perp $83.08 -0.20%, Brent perp $90.33 -0.39%, 2월물 기준)',
     'https://weekendmarkets.site/weekend-oil-price/', 3),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 331

OLD_DIST = ('분석된 기사 수: 328개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 33개, 3점: 226개, 4점: 45개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '09:49 갱신에서 gerchik 주간 매크로·wncy Reuters OPEC+ 후속·theinsightinternational OPEC+ 용량 감사·noodlesresearch FedWatch 누적 경로·centralbank.watch ECB 모델 확률·talayinsight 프랑스 3대 기관 전망 6개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 '
    '(khodakhah 주간 스코어카드·ucapital 유럽 매크로 주간·arincen·naif.ae·economies.com 주말 indicative는 이미 참조 기사라 제외; okaynews·devdiscourse는 newscentraltv·wncy와 동일 Reuters 보도라 제외; seekingalpha OPEC+ 후속도 동일 Reuters 보도라 제외; '
    '주: 분포 합계는 329개로 참조 328개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
NEW_DIST = ('분석된 기사 수: 331개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 33개, 3점: 229개, 4점: 45개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '10:49 갱신에서 qncnews OPEC+ 용량 감사(DeGolyer)·weekendmarkets 주말 EUR/USD indicative·weekendmarkets 주말 유가 perp 3개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 '
    '(theworldopinion 호르무즈 종합·financefeeds Brent 기준 레벨은 이미 참조 기사라 제외; boereport는 qncnews와 동일 Reuters 보도라 제외; cryptonews.net은 weex와 동일 보도라 제외; aheadofprint 스페인 연정 기사는 예측시장 기반 미발생 시나리오라 제외; zarknews·medium·dailyfoxnews 스페인 기사는 투표 전 배경이라 제외; '
    '주: 분포 합계는 332개로 참조 331개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
assert m['score_distribution'] == OLD_DIST, 'dist mismatch'
m['score_distribution'] = NEW_DIST
m['average_score'] = 3.2
m['median_score'] = 3.0
# check: 2*33+3*229+4*45+5*16+6*7+7*2 = 1069; 1069/332 = 3.2199 -> 3.2; median position 166 -> 3점

SUM_PARA = ("<p><strong>10:49 PST 재확인 — 트리거 없음; Sodrak 동일 리비전 재확인, 최종 통합 점수 4.0 유지:</strong> 금요일 종가·정산가 변경 없음, 주말 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉 2026-11-27 종가 1.0935 재확인, 고가 1.09866·저가 1.09312, 전일 종가 1.09692, -0.31%; 주말 indicative 1.0933–1.0948 — weekendmarkets Hyperliquid perp 1.0944 (17:50 UTC, 갭 +0.06% vs 종가 1.0937) "
    "<a href='https://weekendmarkets.site/weekend-forex/' target='_blank'>[342]</a>, ucapital 1.0940 "
    "<a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>, economies.com 1.0933, arincen 1.09470 — 정산가 아님; weekendmarkets의 종가 표기 1.0937은 제공자 차이로 기준값 1.0935 유지). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53) 유지. "
    "Brent 1월물 정산 $95.44·WTI $83.08 유지 — 주말 Brent perp $90.33 (-0.39% vs 금요일 perp 종가 $90.69, 2월물)·WTI perp $83.08 (-0.20% vs 금요일 5시 NYMEX 종가) "
    "<a href='https://weekendmarkets.site/weekend-oil-price/' target='_blank'>[343]</a>, energyreader 주말 Brent $95.27 (09:45 UTC 스냅샷 — 정산가 아님); financefeeds 기준 레벨: 상단 $98.06·하단 $92.57 "
    "<a href='https://financefeeds.com/brent-crude-oil-price-95-44-sunday-opec-plus-set-to-hold-q1-2027-output-bull-98-bear-92-57/' target='_blank'>[322]</a>. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; FrenzyCap 라이브 99% — 선물 내재, Kalshi 97%·Polymarket 96%; Noodles Research 12:54 UTC 업데이트: FedWatch 98.6%, 2027년 7월까지 누적 +71.5bp, 1월 27일까지 2차 인상 64.4%, HY OAS 377bp·IG OAS 99bp 모두 1년 최고 "
    "<a href='https://noodlesresearch.com/research/macro-snapshot' target='_blank'>[338]</a>; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지; gate.com 프로필 글의 CME 궤적(11월 22일 91.4%→11월 26일 98%→11월 27일 97.4%)은 소셜 프로필 출처라 참조 추가 안 함). "
    "ECB 12월 인상 91–94.4% (OIS 94.4%; centralbank.watch 모델 기반 추정치 87.4% "
    "<a href='https://centralbank.watch/european-central-bank/' target='_blank'>[339]</a> — 방법론 차이로 별도 표기). 프랑스: 새 결정 없음 — S&P A+ 유지·전망 negative 재확인 (강등 아님); weex [334]·Talay [340] 이미 참조, cryptonews.net은 weex와 동일 보도라 제외; PLF 상원 표결 12-09 예정. "
    "<strong>스페인 투표 종료 직전 — 10:49 PT 현재 종료 11분 전, 출구조사·결과 아직 없음:</strong> 2차 투표율 68.14% (18:00 기준, 1979년 이후 최고) 유지; 투표 종료 20:00 CET(PT 11:00), 출구조사 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후. aheadofprint의 'PP-Vox 연정 구성' 기사는 예측시장 기반 미발생 시나리오(정산 12월 29일)라 결과로 채택하지 않음; zarknews·medium·dailyfoxnews는 투표 전 배경 기사라 신규 참조 추가 안 함. "
    "OPEC+ 후속 보도 — QNC News: DeGolyer and MacNaughton 용량 감사(이라크 평가 ~4.9mb/d)를 2027년 생산 기준의 참고자료로 승인, 목표 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점)로 연기 "
    "<a href='https://qncnews.com/2026/11/29/opec-plus-endorses-capacity-assessment-and-defers-output-decision-to-june-2027/' target='_blank'>[341]</a>; boereport도 동일 Reuters 보도라 제외; Reuters는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술 — 종전 '미확인 주장' 표기를 Reuters 보도 수준으로 변경 (09:49 유지). 신규 결정 없음 — 트리거 없음. "
    "호르무즈 신규 독립 확인 사건 없음 — theworldopinion 종합 [301]: Artesh 23:00 주장 세부(3척 진입·1척 피격·2척 회항, Irani '호르무즈는 목표 달성 전까지 폐쇄 유지' 발언)는 [290]과 동일 사건; Sirik 어선 미 드론 피격 주장(03:30, 2명 부상·1명 실종, 선주 Mahmoud Alafteh)도 독립 확인 없어 미확인 유지 — 신규 미확인 주장 없음. "
    "Sodrak 동일 리비전 재확인 — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인 (144/30 = 4.8). 최종 통합 점수 4.0 유지. "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 328개 → 331개. 주: 분포 합계 332개는 참조 331개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>")

SUM_TAIL = ('평균 3.2 유지·중앙값 3.0 유지, 참조 322개 → 328개. 주: 분포 합계 329개는 참조 328개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>')
m['summary'] = rep(m['summary'], SUM_TAIL, SUM_TAIL + '\n' + SUM_PARA, name='json summary')

RMS_PARA = ("<p><strong>10:49 PST 재확인 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0948 (정산가 아님; weekendmarkets perp 1.0944, 17:50 UTC). "
    "스페인 투표 종료 직전 — 10:49 PT 현재 출구조사·결과 아직 없음, 잠정 결과는 21:00 CET(PT 12:00)부터. "
    "OPEC+ 후속 보도만 확인 (DeGolyer 용량 감사 세부, 신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — 같은 주장 확산만 확인. Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>")
m['recent_market_summary'] = rep(m['recent_market_summary'],
    'Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>',
    'Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>10:49 PST 재확인 — 트리거 없음; Sodrak 동일 리비전 재확인, 최종 통합 점수 4.0 유지:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "주말 indicative 1.0933–1.0948 (weekendmarkets Hyperliquid perp 1.0944, 17:50 UTC, 갭 +0.06% vs 종가 1.0937 <a href='https://weekendmarkets.site/weekend-forex/' target='_blank'>[342]</a>; ucapital 1.0940 <a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>; economies.com 1.0933; arincen 1.09470 — 정산가 아님); Finnhub 일봉 2026-11-27 종가 1.0935·고가 1.09866·저가 1.09312·전일 종가 1.09692 재확인; weekendmarkets의 종가 표기 1.0937은 제공자 차이로 기준값 1.0935 유지. "
    "주말 Brent perp $90.33 (-0.39%, 2월물)·WTI perp $83.08 (-0.20%) <a href='https://weekendmarkets.site/weekend-oil-price/' target='_blank'>[343]</a>; energyreader 주말 Brent $95.27 (09:45 UTC 스냅샷 — 정산가 아님); financefeeds 기준 레벨 상단 $98.06·하단 $92.57 <a href='https://financefeeds.com/brent-crude-oil-price-95-44-sunday-opec-plus-set-to-hold-q1-2027-output-bull-98-bear-92-57/' target='_blank'>[322]</a>. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; FrenzyCap 라이브 99% — 선물 내재, Kalshi 97%·Polymarket 96%; Noodles Research 12:54 UTC 업데이트: FedWatch 98.6%, 2027년 7월까지 누적 +71.5bp, 1월 27일까지 2차 인상 64.4%, HY OAS 377bp·IG OAS 99bp 모두 1년 최고 <a href='https://noodlesresearch.com/research/macro-snapshot' target='_blank'>[338]</a>; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%; centralbank.watch 모델 기반 추정치 87.4%, 2027년 누적 긴축 ~54bp <a href='https://centralbank.watch/european-central-bank/' target='_blank'>[339]</a> — 방법론 차이로 별도 표기); 유로존 플래시 HICP 12-01 (컨센서스 3.9%). "
    "프랑스: 새 결정 없음 — S&P A+ 유지·전망 negative 재확인 (강등 아님); weex [334]·Talay [340] 이미 참조, cryptonews.net은 weex와 동일 보도라 제외; PLF 상원 표결 12-09 예정. "
    "스페인 투표 종료 직전 — 10:49 PT 현재 종료 11분 전, 출구조사·결과 아직 없음; 2차 투표율 68.14% (18:00 기준, 1979년 이후 최고) 유지; 투표 종료 20:00 CET(PT 11:00), 출구조사 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후; aheadofprint의 'PP-Vox 연정 구성' 기사는 예측시장 기반 미발생 시나리오라 결과로 채택하지 않음. "
    "OPEC+ 후속 보도 — QNC News: DeGolyer and MacNaughton 용량 감사(이라크 평가 ~4.9mb/d)를 2027년 생산 기준의 참고자료로 승인, 목표 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점)로 연기 <a href='https://qncnews.com/2026/11/29/opec-plus-endorses-capacity-assessment-and-defers-output-decision-to-june-2027/' target='_blank'>[341]</a>; boereport도 동일 Reuters 보도라 제외; Reuters는 UAE 탈퇴를 기정사실로 서술 — 종전 '미확인 주장' 표기를 Reuters 보도 수준으로 변경 (09:49 유지). 신규 결정 없음 — 트리거 없음. "
    "호르무즈 신규 독립 확인 사건 없음 — theworldopinion 종합 [301]: Artesh 23:00 주장 세부(3척 진입·1척 피격·2척 회항, Irani '호르무즈는 목표 달성 전까지 폐쇄 유지' 발언)는 [290]과 동일 사건; Sirik 어선 미 드론 피격 주장(03:30, 2명 부상·1명 실종, 선주 Mahmoud Alafteh)도 독립 확인 없어 미확인 유지 — 신규 미확인 주장 없음. "
    "Sodrak 동일 리비전 재확인 — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인 (144/30 = 4.8). 최종 통합 점수 4.0 유지. "
    "주: 분포 합계 332개는 참조 331개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.")
assert c['other_key_points'][-1].startswith('<strong>09:49 PST 재확인'), c['other_key_points'][-1][:60]
c['other_key_points'].append(OTHER_PT)

def find_factor(lst, prefix):
    for i, f in enumerate(lst):
        if f.startswith(prefix):
            return i
    raise AssertionError('not found: ' + prefix)
i = find_factor(c['eur_usd_down_factors'], '<strong>호르무즈 미확인 주장 확산')
c['eur_usd_down_factors'][i] += (" 10:49 PT: 같은 주장의 확산만 확인 — theworldopinion 종합 [301]: Artesh 23:00 주장 세부(3척 진입·1척 피격·2척 회항, Irani '호르무즈는 목표 달성 전까지 폐쇄 유지' 발언)는 [290]과 동일 사건; Sirik 어선 미 드론 피격 주장(03:30, 2명 부상·1명 실종, 선주 Mahmoud Alafteh)도 독립 확인 없어 미확인 유지 — 신규 독립 확인 사건 없음.")
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>스페인 총선 투표'):
        c['major_economic_events'][i] = e + (" 10:49 PT 현재 투표 종료 11분 전 — 아직 출구조사·결과 없음. 최종 투표율·출구조사는 투표 종료(20:00 CET, PT 11:00) 직후 발표 예정; aheadofprint의 'PP-Vox 연정 구성' 기사는 예측시장 기반 미발생 시나리오라 결과로 채택하지 않음.")
        break
else:
    raise AssertionError('Spain event not found')
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>OPEC+ 전체 회의'):
        c['major_economic_events'][i] = e + (" <strong>10:49 PT 후속 보도 — QNC News: DeGolyer and MacNaughton 용량 감사(이라크 평가 ~4.9mb/d)를 2027년 생산 기준의 참고자료로 승인, 목표 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점)로 연기</strong> "
            "<a href='https://qncnews.com/2026/11/29/opec-plus-endorses-capacity-assessment-and-defers-output-decision-to-june-2027/' target='_blank'>[341]</a>; boereport도 동일 Reuters 보도라 제외. 신규 결정 없음 — 트리거 없음.")
        break
else:
    raise AssertionError('OPEC event not found')

json.dump(d, open('eurusd-report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('JSON done: refs 331, avg 3.2, median 3.0')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-29 09:49 PST', '2026-11-29 10:49 PST', cnt=1, name='report ts')
h = rep(h, SUM_TAIL, SUM_TAIL + '\n' + SUM_PARA, name='html summary')
h = rep(h, OLD_DIST, NEW_DIST, name='html dist')
h = rep(h, '참조 기사 328개', '참조 기사 331개', name='html ref count')
r340 = [r for r in refs if r['reference_id'] == 340][0]
anchor_340 = f"<li><a href='{r340['url']}' target='_blank' rel='noopener'>[340] {r340['title']}</a></li>"
assert anchor_340 in h, 'ref 340 li not found'
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h.replace(anchor_340, anchor_340 + '\n' + new_lis.rstrip('\n'), 1)
RMS_PARA_0949 = ("<p><strong>09:49 PST 재확인 — 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0947 (정산가 아님). 스페인 2차 투표율 68.14%로 1979년 이후 최고 기록 — 잠정 결과는 21:00 CET(PT 12:00)부터. "
    "OPEC+ 후속 보도만 확인 (신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — 같은 주장 확산만 확인. Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>")
rms_li_0949 = '<li>' + RMS_PARA_0949[3:-4] + '</li>'
h = rep(h, rms_li_0949, rms_li_0949 + '\n' + '<li>' + RMS_PARA[3:-4] + '</li>', name='html RMS card')
other_tail = ('Sodrak 동일 리비전 재확인 — 평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인 (144/30 = 4.8). 최종 통합 점수 4.0 유지. '
    '주: 분포 합계 329개는 참조 328개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</li>')
h = rep(h, other_tail, other_tail + '\n<li>' + OTHER_PT + '</li>', name='html other card')
h = rep(h, "theworldopinion·jfeed·devdiscourse Tasnim [302] 모두 동일 사건 재보도 — 신규 미확인 주장 없음.</li>",
        "theworldopinion·jfeed·devdiscourse Tasnim [302] 모두 동일 사건 재보도 — 신규 미확인 주장 없음. 10:49 PT: 같은 주장의 확산만 확인 — theworldopinion 종합 [301]: Artesh 23:00 주장 세부(3척 진입·1척 피격·2척 회항, Irani '호르무즈는 목표 달성 전까지 폐쇄 유지' 발언)는 [290]과 동일 사건; Sirik 어선 미 드론 피격 주장(03:30, 2명 부상·1명 실종, 선주 Mahmoud Alafteh)도 독립 확인 없어 미확인 유지 — 신규 독립 확인 사건 없음.</li>", name='html Hormuz factor')
h = rep(h, "Rystad '시간 벌기' 평가 ([331] 기사 내). 신규 결정 없음 — 트리거 없음.</li>",
        "Rystad '시간 벌기' 평가 ([331] 기사 내). 신규 결정 없음 — 트리거 없음. <strong>10:49 PT 후속 보도 — QNC News: DeGolyer and MacNaughton 용량 감사(이라크 평가 ~4.9mb/d)를 2027년 생산 기준의 참고자료로 승인, 목표 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점)로 연기</strong> <a href='https://qncnews.com/2026/11/29/opec-plus-endorses-capacity-assessment-and-defers-output-decision-to-june-2027/' target='_blank'>[341]</a>; boereport도 동일 Reuters 보도라 제외. 신규 결정 없음 — 트리거 없음.</li>", name='html OPEC event')
h = rep(h, "일부 설명. 투표 종료 20:00 CET(PT 11:00), 출구조사 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터.",
        "일부 설명. 투표 종료 20:00 CET(PT 11:00), 출구조사 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터. 10:49 PT 현재 투표 종료 11분 전 — 아직 출구조사·결과 없음. 최종 투표율·출구조사는 투표 종료(20:00 CET, PT 11:00) 직후 발표 예정; aheadofprint의 'PP-Vox 연정 구성' 기사는 예측시장 기반 미발생 시나리오라 결과로 채택하지 않음.", name='html Spain event')
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-29 09:49 PST', '2026-11-29 10:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 09:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 10:49 PST 확인)', name='index h2')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
assert feed.count('Sun, 29 Nov 2026 17:49:00 GMT') == 2, 'expected 2x 17:49 (channel + snapshot)'
feed = feed.replace('Sun, 29 Nov 2026 17:49:00 GMT', 'Sun, 29 Nov 2026 18:49:00 GMT', 2)
assert feed.count('Sun, 29 Nov 2026 18:49:00 GMT') == 2
assert 'currency-updates-2026-11-29-opec-full-meeting' in feed and 'Sun, 29 Nov 2026 16:49:00 GMT' in feed, '08:49 trigger item pubDate must stay 16:49'
assert 'currency-updates-2026-11-29-opec-q1-freeze' in feed and 'Sun, 29 Nov 2026 15:49:00 GMT' in feed, '07:49 trigger item pubDate must stay 15:49'
NEW_DESC = ("EUR/USD 1.0935 (2026-11-27 금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉 종가도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주간 1.088–1.100 박스권). Brent 1월물 $95.44 (금요일 정산 기준, -1.2%, 주간 +3.1%, 11월 첫 주간 상승). WTI $83.08 (금요일 정산, -0.7%, 주간 -0.4%, 4주 연속 주간 하락 — WSJ). "
    "OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 일일 종가 기준; Boursorama/Reuters 종가 기준 약 144bp라는 별도 추정치는 측정 기준 차이; Finimize는 ~143bp로 보도). "
    "10:49 PST 재확인 — 트리거 없음: 금요일 종가·정산가 변경 없음, 주말 새 정산 없음. EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312, 전일 종가 1.09692, -0.31%; 주말 indicative 1.0933–1.0948 — weekendmarkets Hyperliquid perp 1.0944 (17:50 UTC, 갭 +0.06% vs 종가 1.0937), ucapital 1.0940, economies.com 1.0933 (11월 29일 10:30 UTC), arincen 1.09470 — 정산가 아님; weekendmarkets의 종가 표기 1.0937은 제공자 차이로 기준값 1.0935 유지). "
    "DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 주말 Brent perp $90.33 (-0.39% vs 금요일 perp 종가 $90.69, 2월물)·WTI perp $83.08 (-0.20% vs 금요일 5시 NYMEX 종가), energyreader 주말 Brent $95.27 (09:45 UTC 스냅샷 — 정산가 아님); financefeeds 기준 레벨: 상단 $98.06·하단 $92.57. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; FrenzyCap 라이브 99% — 선물 내재, Kalshi 97%·Polymarket 96%; Noodles Research 12:54 UTC 업데이트: FedWatch 98.6%, 2027년 7월까지 누적 +71.5bp, 1월 27일까지 2차 인상 64.4%, HY OAS 377bp·IG OAS 99bp 모두 1년 최고; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 17일 인상 확률 OIS 기준 94.4%, Reuters 설문 경제학자 71명 전원 25bp 인상 예상; centralbank.watch 모델 기반 추정치 87.4%, 2027년 누적 긴축 ~54bp — 방법론 차이로 별도 표기; De Cos 후계 '지명' 보도는 ECB 공식 발표 없어 '지지' 수준 유지. 유로존 11월 플래시 HICP 12-01 10:00 UTC(11:00 CET) 발표 예정 (컨센서스 3.9%, 10월 4.0%; Nomura 3.7%·코어 2.4%·Deutsche Bank 3.8%·Pantheon 4.1% 전망). "
    "주간 피벗(11월 29일–12월 6일): 중심 1.09407·R1 1.10001·S1 1.08755. 프랑스·스페인 11월 플래시 HICP 둔화 — 프랑스 국가 CPI 2.9% y/y (조화 HICP 3.2%, 예상 3.6%·10월 3.7%), 스페인 4.1% (예상 4.7%·10월 4.9%) — 유로 하락 요인으로 분류. "
    "프랑스 새 결정 없음 — S&P 결정은 A+ 유지·전망 negative (강등 아님), 2027년 적자 전망 5.3%(정부 목표 5% 미달); Talay Insight — 3대 기관 모두 전망 negative, 스프레드 143.7bp (Investing.com 기준), 10월 30일 165.5bp에서 축소, 10년물 10월 최고 5.14%; 국민의회 11월 4일 세입 부분 458대 0 부결; PLF 상원 표결 12-09, 의회 헌법 기한 12-17; Euronext 11월 27일 11시 기준 OAT 4.74%·Bund 3.29% = 145bp (Weex); Ideal Investisseur 주간 스프레드 153.1bp(11/23)→149.6→151.1→149.5→145.1bp(11/27) — 기준값 138bp는 BdF 기준; ING 11월 4일 노트는 OAT-Bund 150bp를 선거 불확실성 기간 하한으로 전망, Q3 적자 5.6% (Q2 5.3%에서 확대). "
    "OAT-Bund 금요일 종가 138bp (BdF/Bundesbank 일일 종가 기준; Reuters 종가 기준 OAT 4.6992%·Bund 3.2642% ≈143.5bp, Ideal Investisseur 145.1bp는 측정 기준 차이). "
    "<strong>스페인 투표 종료 직전 — 결과 아직 없음:</strong> 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00) — 10:49 PT 확인 시점에는 출구조사·결과 아직 없음; 2차 투표율: 18:00 기준 68.14% (El Mundo 잠정, europeacontrecourant 라이브), 2023년 동기 53.12% 대비 +15.02pp, 1979년 이후 해당 시각 최고 기록 (종전 1996년 63.45%); 우편투표는 59% 감소(100만 vs 250만)로 대면 투표 급증의 일부 설명; 1차 투표율: 내무부 공식 45.54% (14:00 CET 기준, 2023년 동기 40.48% 대비 +5.06pp, 우편투표 미포함 대면 기준), El País 잠정 집계 45.71% (+5.23pp)·ground.news 45.75% (+5.27pp)는 집계 기준 차이로 병기; 지역별 바스크 47.30% (+10.1pp)·카탈루냐 45.23% (+8.1pp)·발렌시아 50.92%·마드리드 47.1% (+6.3pp); 출구조사 투표 종료 직후, 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후; 유권자 38,728,356명(해외 270만 명 포함). 최종 여론조사(11월 23일) PP ~31–32%·PSOE ~27.8–31%·Vox ~17–19%, PP+Vox 187–190석 전망 — 참고 수준이며, Euronews의 4개 여론조사 분석(11월 22일)은 PP 127–133석·PSOE 98–119석·Vox 63–80석으로 전망 — 모두 투표 전 전망이지 개표 결과가 아님. 투표율 전망 74–80%(40년 만의 최고 수준 관측). aheadofprint의 'PP-Vox 연정 구성' 기사는 예측시장 기반 미발생 시나리오(정산 12월 29일)라 결과로 채택하지 않음. "
    "OPEC+ 오늘(11월 29일) 13:00 GMT(PT 05:00) 4개 화상 회의 종료 — 42차 각료회의에서 2027년 생산능력(MSC) 평가를 승인하고 신규 쿼터 결정을 2027년 6월 6일 43차 회의로 연기 (협의는 2027년 3월 말까지 마무리, Reuters); 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표 (Demócrata), 7개국 성명은 생산 수준·표·차기 회의 날짜를 담지 않았고 해상 경로 안전을 강조; 2027년 전체 쿼터는 6월까지 미정; QNC News: DeGolyer and MacNaughton 용량 감사(이라크 평가 ~4.9mb/d)를 2027년 생산 기준의 참고자료로 승인, 목표 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점)로 연기; 이라크가 정식 상향 요구(4.9mb/d 감사치 거부, 600만 b/d 인정 요구, 현행 목표 443.1만 b/d), 카자흐스탄도 상향 요구; 후속 보도 — Reuters(wncy): 이라크가 용량 감사 이의로 핵심 결정 진전 없음, 7개국은 JMMC 협의 지속, 새 회의 날짜 없음; Insight: 해운·보험 비용이 원자재 가치의 1/3 초과, 이라크 10월 생산 4.49mb/d vs 목표 4.43mb/d; Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상. Reuters 11월 29일 보도는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술 — 종전 '미확인 주장' 표기를 Reuters 보도 수준으로 변경. 금요일 정산 Brent $95.44 (-1.2%, 주간 +3.1%, 11월 첫 주간 상승), WTI $83.08 (-0.7%). 주말 Brent 선물 ~$95.27 (energyreader, 11월 29일 09:45 UTC 스냅샷 — 정산가 아님). 화면에 보이는 Brent ~$90.84는 2월물 가격으로, 1월물 정산 $95.44와 혼동 금지 — 1월물은 11-30(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — Artesh 11월 28일 23:00 기뢰 피격 주장은 Xinhua 경유로 확산 (이미 참조 [290], 동일 사건); IRGC 일요일 아침 2척 기뢰 피격 주장은 Sputnik·Tasnim 경유로 확산, apkwonders도 독립 확인 불가 명시 — 선박명·선주·CENTCOM 확인 없어 미확인 주장 유지; theworldopinion 종합 [301]: Artesh 23:00 주장 세부(3척 진입·1척 피격·2척 회항, Irani '호르무즈는 목표 달성 전까지 폐쇄 유지' 발언)는 [290]과 동일 사건; Sirik 어선 미 드론 피격 주장(03:30, 2명 부상·1명 실종, 선주 Mahmoud Alafteh)도 독립 확인 없어 미확인 유지; 이란 해군사령관은 호르무즈 해협이 조건 충족 전까지 폐쇄 상태라고 주장; 후티의 사우디 인프라 5건 공격 주장·사우디 26명 사망 집계·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습·후티 Jeddah 항구 위협 보도도 독립 확인 없어 미확인 주장 유지; CENTCOM은 유조선 탈환·링컨함 피격 주장을 날조로 일축; CENTCOM은 11월 26일 Pacific Archer 추진 동력을 무력화했고 봉쇄 단속으로 158척을 전환·6척을 무력화. RegionAlert — IMO 기준 300척·6,000명 지연, 유조선 일일 통과 8–15척(평시 35–40척). JMIC 집계 11월 1일 이후 호르무즈 유조선 17척 피격. "
    "<strong>미국 은행 파산 — United Fidelity Bank 압류를 AP·CNN·FDIC/OCC로 독립 확인:</strong> 금요일 OCC 압류, 2024년 4월 이후 최대 미국 은행 파산, 자산 $5.9bn·예금 $5.4bn, First Citizens 인수, FDIC 비용 $1.83bn, 2026년 7번째 은행 파산. Sodrak의 '단기 달러 약세 요인' 해석은 프레임으로 기록 (위험회피 시 달러 강세 가능성도 병기). "
    "<strong>Sodrak 동일 리비전 재확인 (10:51 PT, 크롤 2026-11-29 18:51 UTC) — 평균 4.8·중앙값 5.0·범위 2–10·30개 기사, 분포 표시 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 — 08:49 리비전과 동일, 변경 없음); 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 유지. 최종 통합 점수 4.0 유지.</strong>\n"
    "10월 PCE 헤드라인 3.8% y/y, 코어 3.3% y/y. 다음 촉매: 스페인 총선 결과 11-29 저녁 (잠정 21:00 CET), 독일 CPI 11-30, 유로존 플래시 HICP 12-01, 미국 NFP 12-04, Fed 12-09, ECB 12-17, 11월 PCE 12-23. 장중 가격과 정산 가격은 구분해 표기합니다.")
NEW_DESC = NEW_DESC.replace('&', '&amp;')
assert NEW_DESC.count('<strong>') == NEW_DESC.count('</strong>') == 3
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '09:49 PST 재확인' in old_inner, 'snapshot desc anchor missing'
feed = feed[:di+len('<description>')] + NEW_DESC + feed[dj:]
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')
print('PART 1 DONE')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-29 09:49 PST', '2026-11-29 10:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '최근 재확인:</strong> 2026-11-29 09:49–09:50 PT — Sodrak 08:49 리비전과 동일, 변경 없음 (평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인) · 트리거 없음 (자세한 기록은 맨 아래 변경 로그)',
    '최근 재확인:</strong> 2026-11-29 10:49–10:51 PT — Sodrak 08:49 리비전과 동일, 변경 없음 (평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인) · 트리거 없음 (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
cmp_ = rep(cmp_, '2026-11-29 17:50 UTC 크롤 기준 동일 리비전 재확인', '2026-11-29 18:51 UTC 크롤 기준 동일 리비전 재확인', cnt=2, name='compare crawl')
cmp_ = rep(cmp_,
    '<td>2026-11-29 (본문 표시, 2026-11-29 17:50 UTC 크롤 재확인)</td><td><span class="warn">날짜 다름</span> — B는 08:49 리비전과 동일(09:49 재확인), A는 금요일 거래일 기준 유지</td>',
    '<td>2026-11-29 (본문 표시, 2026-11-29 18:51 UTC 크롤 재확인)</td><td><span class="warn">날짜 다름</span> — B는 08:49 리비전과 동일(10:49 재확인), A는 금요일 거래일 기준 유지</td>', name='compare date row')
old_a = ("평균 3.2 · 중앙값 3.0 · 범위 2–7 · 기사 328개 (09:49 갱신: gerchik 주간 매크로·wncy Reuters OPEC+ 후속·theinsightinternational OPEC+ 용량 감사·noodlesresearch FedWatch 누적 경로·centralbank.watch ECB 모델 확률·talayinsight 프랑스 3대 기관 전망 6개 추가; khodakhah 주간 스코어카드·ucapital 유럽 매크로 주간·arincen·naif.ae·economies.com 주말 indicative는 이미 참조라 제외; okaynews·devdiscourse는 newscentraltv·wncy와 동일 Reuters 보도라 제외; seekingalpha OPEC+ 후속도 동일 Reuters 보도라 제외; "
    "주: 분포 합계 329개는 참조 328개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
new_a = ("평균 3.2 · 중앙값 3.0 · 범위 2–7 · 기사 331개 (10:49 갱신: qncnews OPEC+ 용량 감사·weekendmarkets 주말 EUR/USD indicative·weekendmarkets 주말 유가 perp 3개 추가; theworldopinion 호르무즈 종합·financefeeds Brent 기준 레벨은 이미 참조라 제외; boereport는 qncnews와 동일 Reuters 보도라 제외; cryptonews.net은 weex와 동일 보도라 제외; aheadofprint 스페인 연정 기사는 예측시장 기반 미발생 시나리오라 제외; "
    "주: 분포 합계 332개는 참조 331개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
cmp_ = rep(cmp_, old_a, new_a, name='compare A cell')
cmp_ = rep(cmp_,
    '09:49 재확인 — 동일 리비전, 변경 없음)',
    '09:49 재확인 — 동일 리비전, 변경 없음; 10:49 재확인 — 동일 리비전, 변경 없음)', name='compare B cell')
cmp_ = rep(cmp_,
    '분포 합계 329개 vs 표기 기사 수 328개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1060/329 = 3.22 → 3.2)',
    '분포 합계 332개 vs 표기 기사 수 331개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1069/332 = 3.22 → 3.2)', name='compare consistency A')
cmp_ = rep(cmp_,
    '<td>328개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>',
    '<td>331개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>', name='compare src A')
cmp_ = rep(cmp_,
    '09:49 재확인(크롤 17:50 UTC)에서 변경이 없었고',
    '09:49 재확인(크롤 17:50 UTC)과 10:49 재확인(크롤 18:51 UTC)에서 변경이 없었고', name='final conclusion')
cmp_ = rep(cmp_,
    '09:49 갱신에서 A 평균 3.2 유지, 참조 322개 → 328개)',
    '10:49 갱신에서 A 평균 3.2 유지, 참조 328개 → 331개)', name='final conclusion refs')
cmp_ = rep(cmp_,
    '스페인 2차 투표율은 68.14%로 1979년 이후 해당 시각 최고 기록 — 잠정 결과는 21:00 CET(PT 12:00)부터, 출구조사는 투표 종료(20:00 CET, PT 11:00) 직후.',
    '스페인 투표 종료(20:00 CET, PT 11:00) 직전 — 10:49 PT 확인 시점에는 출구조사·결과 아직 없음; 2차 투표율 68.14% (1979년 이후 해당 시각 최고 기록) 유지, 잠정 결과는 21:00 CET(PT 12:00)부터.', name='final trading')
cmp_ = rep(cmp_,
    'theworldopinion·jfeed·devdiscourse Tasnim [302] 모두 동일 사건 재보도 — 신규 미확인 주장 없음.</li>',
    'theworldopinion·jfeed·devdiscourse Tasnim [302] 모두 동일 사건 재보도 — 신규 미확인 주장 없음. 10:49 추가: 같은 주장의 확산만 확인 — theworldopinion 종합 [301]: Artesh 23:00 주장 세부(3척 진입·1척 피격·2척 회항, Irani \'호르무즈는 목표 달성 전까지 폐쇄 유지\' 발언)는 [290]과 동일 사건; Sirik 어선 미 드론 피격 주장(03:30, 2명 부상·1명 실종, 선주 Mahmoud Alafteh)도 독립 확인 없어 미확인 유지 — 신규 독립 확인 사건 없음.</li>', name='final down hormuz')
cmp_ = rep(cmp_,
    '<strong>09:49 PT 후속 보도 — Reuters(wncy): 이라크가 용량 감사 이의로 핵심 결정 진전 없음, 7개국은 JMMC 협의 지속, 새 회의 날짜 없음; Insight: 해운·보험 비용이 원자재 가치의 1/3 초과, 이라크 10월 생산 4.49mb/d vs 목표 4.43mb/d. 신규 결정 없음 — 트리거 없음.</strong></li>',
    '<strong>09:49 PT 후속 보도 — Reuters(wncy): 이라크가 용량 감사 이의로 핵심 결정 진전 없음, 7개국은 JMMC 협의 지속, 새 회의 날짜 없음; Insight: 해운·보험 비용이 원자재 가치의 1/3 초과, 이라크 10월 생산 4.49mb/d vs 목표 4.43mb/d. 신규 결정 없음 — 트리거 없음.</strong> <strong>10:49 PT 후속 보도 — QNC News: DeGolyer and MacNaughton 용량 감사(이라크 평가 ~4.9mb/d)를 2027년 생산 기준의 참고자료로 승인, 목표 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점)로 연기; boereport도 동일 Reuters 보도라 제외. 신규 결정 없음 — 트리거 없음.</strong></li>', name='compare events li')
LOG = ('<div class="alert"><strong>10:49 PST 재확인 (2026-11-29, 크롤 18:51 UTC) — 트리거 없음:</strong> Sodrak browser.open 첫 시도 성공, <strong>08:49 리비전과 동일, 변경 없음</strong> — 보고서 날짜 2026-11-29 본문 표시, 평균 4.8·중앙값 5.0 유지·범위 2–10·30개 기사, 점수 분포 표시 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 재확인). 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 유지. 최종 통합 점수 4.0 유지. 우리 보고서 변경 사항: 참조 328개 → <strong>331개</strong> (qncnews OPEC+ 용량 감사·weekendmarkets 주말 EUR/USD indicative·weekendmarkets 주말 유가 perp 3개 추가), 평균 3.2·중앙값 3.0 유지. '
    '<strong>스페인 투표 종료 직전:</strong> 10:49 PT 확인 시점에는 출구조사·결과 아직 없음 (투표 종료 20:00 CET, PT 11:00); 2차 투표율 68.14% 유지 (1979년 이후 최고); 잠정 결과 21:00 CET(PT 12:00)부터. aheadofprint의 PP-Vox 연정 기사는 예측시장 기반 미발생 시나리오라 결과로 채택하지 않음. OPEC+ 후속 보도만 확인 (DeGolyer 용량 감사 세부 — 이라크 평가 ~4.9mb/d, 신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — 같은 주장 확산만 확인.</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
