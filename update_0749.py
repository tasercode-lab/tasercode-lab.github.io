# -*- coding: utf-8 -*-
"""Hourly update 2026-11-29 07:49 PST. Pattern follows update_0649.py.
New material since 06:49: TRIGGER - OPEC+ 7 voluntary-cut members issued official
statement after their meeting: Q1 2027 output unchanged (democrata.es; Reuters
via wtbx: full OPEC+ meeting still taking place, 7-member statement made no
mention of new 2027 targets). Spain: no new turnout (2nd due 18:30 CET/09:30 PT).
Fed odds unchanged (predictionmarketspicks 09:00 ET same). France: ainvest notes
France now pays more than Italy (OAT 4.71% vs Italy 4.32%). ECB: admiralmarkets
preview (Dec 17, De Cos succession reported picked - unconfirmed, keep 'support' level).
Hormuz: same claims spreading only; NEW unconfirmed claims - IRGC spokesperson
US bases in Horn of Africa/Kenya; navy chief Irani claims blockade broken.
Sodrak same revision as 02:49 (avg 5.0, 47 articles)."""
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
assert len(refs) == 313 and refs[-1]['reference_id'] == 325, (len(refs), refs[-1]['reference_id'])
urls = {r['url'] for r in refs}
new_refs = [
    (326, 'Seven OPEC countries will keep their oil production unchanged in the first quarter of 2027 (Demócrata — 7개국 자발적 감산 그룹 공식 성명)',
     'https://www.democrata.es/en/international/seven-opec-countries-will-keep-their-oil-production-unchanged-in-the-first-quarter-of-2027/', 5),
    (327, 'OPEC+ set to keep oil output unchanged as Iran war, capacity rifts persist (Reuters via WTBX — 전체 회의 진행 중, 7개국 성명은 2027년 신규 목표 언급 없음)',
     'https://wtbx.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/', 3),
    (328, 'France Now Pays More Than Italy to Borrow. That Is the Real Downgrade. (AInvest — OAT 4.71%·Bund 3.27%·스프레드 ~144bp, 이탈리아 4.32%)',
     'https://www.ainvest.com/news/france-pays-italy-borrow-real-downgrade-2611/', 3),
    (329, 'Iran Claims Hormuz Blockade Broken as Tankers Hit Mines and US Rethinks Gulf Bases (UpdateFoxNews — IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장, 미확인)',
     'https://updatefoxnews.com/news/574/iran-claims-hormuz-blockade-broken-as-tankers-hit-mines-and-us-rethinks-gulf', 3),
    (330, 'Hormuz Strait Tanker Incidents: Iran\'s Mine Claims (JFeed — IRGC 2척 주장·Sirik 어선 주장, "not independently verified" 명시; 동일 사건 재보도)',
     'https://www.jfeed.com/news-world/hormuz-strait-tanker-incidents', 3),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 318

m['score_distribution'] = ('분석된 기사 수: 318개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 33개, 3점: 216개, 4점: 45개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '07:49 갱신에서 democrata OPEC+ 7개국 Q1 동결 공식 성명·wtbx Reuters OPEC+·ainvest 프랑스-이탈리아 금리 역전·updatefoxnews 호르무즈 신규 주장 종합·jfeed 호르무즈 주장 종합 5개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 '
    '(worldbyflow CME 98.9% 11월 27일 스냅샷은 애그리게이터 스레드라 제외; globalmarketreport247은 블로그라 제외; kurums Fed ~99%·admiralmarkets ECB 프리뷰·marketpandai NFP 프리뷰는 이미 참조 기사라 제외; '
    '주: 분포 합계는 319개로 참조 318개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
m['average_score'] = 3.2
m['median_score'] = 3.0
# check: 2*33+3*216+4*45+5*16+6*7+7*2 = 1030; 1030/319 = 3.229 -> 3.2; median position 160 -> 3점

SUM_PARA = ("<p><strong>07:49 PST 갱신 — 트리거: OPEC+ 7개국 Q1 동결 공식 성명, 새 브리프 발행:</strong> 금요일 종가·정산가 변경 없음, 주말 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 주말 indicative 1.0933–1.0940 — weekendmarkets Hyperliquid perp 1.0937 (06:35 ET, 갭 -0.03%), marketpandai 1.0939 (13:28 UTC), ucapital 1.0940, economies.com 1.0933 — 정산가 아님; marketradar의 1.0933 표기는 제공자 차이로 기준값 1.0935 유지 "
    "<a href='https://marketradarpk.com/news/dollar-index-22-month-high-december-hike-priced/' target='_blank'>[284]</a>). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53) 유지 — JAFX AI 마켓 펄스는 DXY 103.70–103.80 부근 횡보, EUR/USD ~1.0951, ING 1.09–1.11 박스권 전망 "
    "<a href='https://jafx.com/market-pulse/' target='_blank'>[325]</a>. 금 주말 indicative $3,668.50(+2.91%, marketpandai 13:28 UTC — 참고 수준), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 11월 29일 09:00 ET 업데이트도 동일 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; worldbyflow의 CME 98.9%는 11월 27일 스냅샷으로 애그리게이터 스레드라 참조 제외). "
    "ECB 12월 인상 91–94.4% (OIS 94.4%); Admiral Markets 12월 17일 프리뷰는 25bp 인상 시 예금금리 2.50%→2.75%, Nordea '거의 완전히 가격 반영', Reuters 설문 71명 전원 인상 예상 — De Cos 후계 '지명' 보도는 ECB 공식 발표 없어 '지지' 수준 유지 "
    "<a href='https://admiralmarkets.com/analytics/traders-blog/ecb-rate-decision-december-2026-preview' target='_blank'>[94]</a>. 프랑스: S&P A+ 유지·전망 negative 재확인 (강등 아님); AInvest는 프랑스 10년물 4.71%가 이탈리아 4.32%를 웃돌아 프랑스가 이탈리아보다 비싸게 빌린다고 지적 — OAT-Bund 스프레드 ~144bp (Reuters 종가 기준; 기준값 138bp는 BdF 기준) "
    "<a href='https://www.ainvest.com/news/france-pays-italy-borrow-real-downgrade-2611/' target='_blank'>[328]</a>. "
    "<strong>OPEC+ 트리거 — 자발적 감산 7개국(사우디·러시아·이라크·쿠웨이트·카자흐스탄·알제리·오만)이 회의 후 공식 성명으로 2027년 Q1 현 수준 유지를 발표</strong> "
    "<a href='https://www.democrata.es/en/international/seven-opec-countries-will-keep-their-oil-production-unchanged-in-the-first-quarter-of-2027/' target='_blank'>[326]</a> — Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며, 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도 "
    "<a href='https://wtbx.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/' target='_blank'>[327]</a>; 2027년 전체 쿼터는 용량 감사(이라크 4.9mb/d 거부·600만 b/d 요구, 카자흐스탄 이의) 미해결로 미정 — 월요일 아시아 개장이 첫 시장 반응. "
    "스페인 투표 진행 중 — 2차 투표율 발표는 18:30 CET(PT 09:30) 예정 (아직 미발표); 1차 투표율 내무부 공식 45.54%·El País 잠정 45.71% 병기 유지. "
    "호르무즈 신규 독립 확인 사건 없음 — 같은 주장의 확산만 확인 (jfeed는 IRGC 2척 주장·Sirik 어선 주장을 '독립 확인 없음'으로 명시해 종합) "
    "<a href='https://www.jfeed.com/news-world/hormuz-strait-tanker-incidents' target='_blank'>[330]</a>; 신규 미확인 주장 2건 — IRGC 대변인의 미군 아프리카의 뿔·케냐 신규 기지 건설 주장, 해군사령관 Irani의 봉쇄 돌파 주장 — 모두 독립 확인 없음, 미확인 주장 유지. "
    "Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사 — 분포 미표시로 검증 불가; 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지). "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 313개 → 318개. 주: 분포 합계 319개는 참조 318개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 7개국 Q1 동결 공식 성명 — 새 브리프 발행.</p>")

m['summary'] = rep(m['summary'],
    '주: 분포 합계 314개는 참조 313개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>',
    '주: 분포 합계 314개는 참조 313개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>\n' + SUM_PARA, name='json summary')

RMS_PARA = ("<p><strong>07:49 PST 재확인 — 트리거: OPEC+ 7개국 Q1 동결 공식 성명:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0940 (정산가 아님). 스페인 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30) 예정 (아직 미발표). "
    "OPEC+ 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표 — 전체 OPEC+ 회의는 별도 진행 중, 2027년 신규 목표 언급 없음. 호르무즈 신규 독립 확인 사건 없음 — 같은 주장 확산만 확인, 신규 미확인 주장 2건 (IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장). Sodrak 02:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.1 유지.</p>")
RMS_ANCHOR = ("<p><strong>06:49 PST 재확인:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0940 (정산가 아님). 스페인 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30) 예정, El País 잠정 45.71%는 내무부 공식 45.54%와 집계 기준 차이로 병기. "
    "OPEC+ 회의 진행 중 (13:00 GMT 개시) — 공식 성명 아직 없음. 호르무즈 신규 독립 확인 사건 없음 — 같은 주장 확산만 확인. Sodrak 02:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.1 유지.</p>")
m['recent_market_summary'] = rep(m['recent_market_summary'], RMS_ANCHOR, RMS_ANCHOR + '\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>07:49 PST 재확인 — 트리거: OPEC+ 7개국 Q1 동결 공식 성명, 새 브리프 발행:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "주말 indicative 1.0933–1.0940 (정산가 아님); Finnhub 일봉 2026-11-27 종가 1.0935·고가 1.09866·저가 1.09312 재확인; marketradar의 금요일 종가 표기 1.0933은 제공자 차이로 기준값 1.0935 유지 <a href='https://marketradarpk.com/news/dollar-index-22-month-high-december-hike-priced/' target='_blank'>[284]</a>; JAFX AI 마켓 펄스는 DXY 103.70–103.80 부근 횡보, EUR/USD ~1.0951, ING 1.09–1.11 박스권 전망 <a href='https://jafx.com/market-pulse/' target='_blank'>[325]</a>; 금 주말 indicative $3,668.50(+2.91%, marketpandai 13:28 UTC), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 11월 29일 09:00 ET 업데이트 동일 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; worldbyflow의 CME 98.9%는 11월 27일 스냅샷으로 애그리게이터 스레드라 참조 제외), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%); Admiral Markets 12월 17일 프리뷰는 25bp 인상 시 예금금리 2.50%→2.75%, Nordea '거의 완전히 가격 반영', Reuters 설문 71명 전원 인상 예상 <a href='https://admiralmarkets.com/analytics/traders-blog/ecb-rate-decision-december-2026-preview' target='_blank'>[94]</a>; De Cos 후계 '지명' 보도는 ECB 공식 발표 없어 '지지' 수준 유지; 유로존 플래시 HICP 12-01 (컨센서스 3.9%). "
    "프랑스: S&P A+ 유지·전망 negative 재확인 (강등 아님); AInvest는 프랑스 10년물 4.71%가 이탈리아 4.32%를 웃돈다고 지적 — OAT-Bund 스프레드 ~144bp (Reuters 종가 기준; 기준값 138bp는 BdF 기준) <a href='https://www.ainvest.com/news/france-pays-italy-borrow-real-downgrade-2611/' target='_blank'>[328]</a>; PLF 상원 표결 12-09 예정. "
    "스페인 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30) 예정 (아직 미발표); 1차 투표율 내무부 공식 45.54% (2023년 동기 40.48% 대비 +5.06pp), El País 잠정 45.71% (+5.23pp)·ground.news 45.75% (+5.27pp)는 집계 기준 차이로 병기 — 투표 종료 20:00 CET(PT 11:00), 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후. "
    "<strong>OPEC+ 트리거 — 자발적 감산 7개국(사우디·러시아·이라크·쿠웨이트·카자흐스탄·알제리·오만)이 회의 후 공식 성명으로 2027년 Q1 현 수준 유지를 발표</strong> <a href='https://www.democrata.es/en/international/seven-opec-countries-will-keep-their-oil-production-unchanged-in-the-first-quarter-of-2027/' target='_blank'>[326]</a>; Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도 <a href='https://wtbx.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/' target='_blank'>[327]</a>; 2027년 전체 쿼터는 용량 감사(이라크 4.9mb/d 거부·600만 b/d 요구, 카자흐스탄 이의) 미해결로 미정; IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d; 주말 Brent 선물 ~$95.27 (정산가 아님), 화면 Brent ~$90.84는 2월물 가격 — 1월물 정산 $95.44와 혼동 금지, 1월물은 11월 30일(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — 같은 주장의 확산만 확인 (jfeed는 IRGC 2척 주장·Sirik 어선 주장을 '독립 확인 없음'으로 명시해 종합 — 동일 사건 재보도) <a href='https://www.jfeed.com/news-world/hormuz-strait-tanker-incidents' target='_blank'>[330]</a>; 신규 미확인 주장 2건 — IRGC 대변인 Hussein Mohebi의 미군 아프리카의 뿔·케냐 신규 기지 건설 주장, 해군사령관 Irani의 봉쇄 돌파 주장 — 모두 독립 확인 없음, 미확인 주장 유지. "
    "Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사 — 분포 미표시로 검증 불가; 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지). "
    "주: 분포 합계 319개는 참조 318개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거: OPEC+ 7개국 Q1 동결 공식 성명 — 새 브리프 발행.")
assert c['other_key_points'][-1].startswith('<strong>06:49 PST 재확인'), c['other_key_points'][-1][:60]
c['other_key_points'].append(OTHER_PT)

def find_factor(lst, prefix):
    for i, f in enumerate(lst):
        if f.startswith(prefix):
            return i
    raise AssertionError('not found: ' + prefix)
i = find_factor(c['eur_usd_down_factors'], '<strong>호르무즈 미확인 주장 확산')
c['eur_usd_down_factors'][i] += (" 07:49 PT 현재 같은 주장의 확산만 확인 (jfeed는 IRGC 2척 주장·Sirik 어선 주장을 '독립 확인 없음'으로 명시해 종합 — 동일 사건 재보도) "
    "<a href='https://www.jfeed.com/news-world/hormuz-strait-tanker-incidents' target='_blank'>[330]</a>; 신규 미확인 주장 2건 — IRGC 대변인의 미군 아프리카의 뿔·케냐 신규 기지 건설 주장, 해군사령관 Irani의 봉쇄 돌파 주장 <a href='https://updatefoxnews.com/news/574/iran-claims-hormuz-blockade-broken-as-tankers-hit-mines-and-us-rethinks-gulf' target='_blank'>[329]</a> — 모두 독립 확인 없음, 미확인 주장 유지.")
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>스페인 총선 투표'):
        c['major_economic_events'][i] = e + (" 07:49 PT 현재 투표 진행 중 — 2차 투표율 발표는 18:30 CET(PT 09:30) 예정 (아직 미발표).")
        break
else:
    raise AssertionError('Spain event not found')
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>OPEC+ 전체 회의'):
        c['major_economic_events'][i] = e + (" <strong>07:49 PT 트리거 — 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표</strong> "
            "<a href='https://www.democrata.es/en/international/seven-opec-countries-will-keep-their-oil-production-unchanged-in-the-first-quarter-of-2027/' target='_blank'>[326]</a>; Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도 "
            "<a href='https://wtbx.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/' target='_blank'>[327]</a>; 2027년 전체 쿼터는 용량 감사 미해결로 미정 — 월요일 아시아 개장이 첫 시장 반응.")
        break
else:
    raise AssertionError('OPEC event not found')

json.dump(d, open('eurusd-report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('JSON done: refs 318, avg 3.2, median 3.0')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-29 06:49 PST', '2026-11-29 07:49 PST', cnt=1, name='report ts')
h = rep(h, '주: 분포 합계 314개는 참조 313개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>',
        '주: 분포 합계 314개는 참조 313개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>\n' + SUM_PARA, name='html summary')
old_dist = ('분석된 기사 수: 313개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) 2점: 33개, 3점: 212개, 4점: 45개, 5점: 15개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '06:49 갱신에서 financefeeds Brent $95.44·OPEC+·ainvest OPEC+ 동결·JAFX AI 마켓 펄스 3개, BBC 스페인 투표 1개 등 4개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 (marketradar DXY·weekendmarkets DXY·gerchik 주간 매크로·talkmarkets Fed·macrostream Nomura·devdiscourse Tasnim은 이미 참조 기사라 제외; '
    '주: 분포 합계는 314개로 참조 313개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
h = rep(h, old_dist, m['score_distribution'], name='html dist')
h = rep(h, '참조 기사 313개', '참조 기사 318개', name='html ref count')
anchor_325 = ("<li><a href='https://jafx.com/market-pulse/' target='_blank' rel='noopener'>[325] AI Market Pulse — DXY 103.70–103.80, EUR/USD ~1.0951, ING 1.09–1.11 (JAFX)</a></li>")
assert anchor_325 in h, 'ref 325 li not found'
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h.replace(anchor_325, anchor_325 + '\n' + new_lis.rstrip('\n'), 1)
rms_li = '<li>' + RMS_ANCHOR[3:-4] + '</li>'
h = rep(h, rms_li, rms_li + '\n' + '<li>' + RMS_PARA[3:-4] + '</li>', name='html RMS card')
other_anchor = ('주: 분포 합계 314개는 참조 313개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</li>')
h = rep(h, other_anchor, other_anchor + '\n<li>' + OTHER_PT + '</li>', name='html other card')
h = rep(h, "06:49 PT 현재 같은 주장의 확산만 확인 (auranews·hathalyoum 등 동일 사건 재보도; apprised.news는 AI 작성 애그리게이터라 참조 제외) — 독립 확인 없음, 미확인 주장 유지.</li>",
        "06:49 PT 현재 같은 주장의 확산만 확인 (auranews·hathalyoum 등 동일 사건 재보도; apprised.news는 AI 작성 애그리게이터라 참조 제외) — 독립 확인 없음, 미확인 주장 유지. 07:49 PT 현재 같은 주장의 확산만 확인 (jfeed는 IRGC 2척 주장·Sirik 어선 주장을 '독립 확인 없음'으로 명시해 종합 — 동일 사건 재보도) <a href='https://www.jfeed.com/news-world/hormuz-strait-tanker-incidents' target='_blank'>[330]</a>; 신규 미확인 주장 2건 — IRGC 대변인의 미군 아프리카의 뿔·케냐 신규 기지 건설 주장, 해군사령관 Irani의 봉쇄 돌파 주장 <a href='https://updatefoxnews.com/news/574/iran-claims-hormuz-blockade-broken-as-tankers-hit-mines-and-us-rethinks-gulf' target='_blank'>[329]</a> — 모두 독립 확인 없음, 미확인 주장 유지.</li>", name='html Hormuz factor')
h = rep(h, "실효 여유 생산능력 0.45mb/d <a href='https://www.ainvest.com/news/opec-agreed-freeze-quotas-barrel-count-matters-0-45-million-day-2611/' target='_blank'>[323]</a>.</li>",
        "실효 여유 생산능력 0.45mb/d <a href='https://www.ainvest.com/news/opec-agreed-freeze-quotas-barrel-count-matters-0-45-million-day-2611/' target='_blank'>[323]</a>. <strong>07:49 PT 트리거 — 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표</strong> <a href='https://www.democrata.es/en/international/seven-opec-countries-will-keep-their-oil-production-unchanged-in-the-first-quarter-of-2027/' target='_blank'>[326]</a>; Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도 <a href='https://wtbx.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/' target='_blank'>[327]</a>; 2027년 전체 쿼터는 용량 감사 미해결로 미정 — 월요일 아시아 개장이 첫 시장 반응.</li>", name='html OPEC event')
h = rep(h, "마드리드 47.1% (+6.3pp).",
        "마드리드 47.1% (+6.3pp). 07:49 PT 현재 투표 진행 중 — 2차 투표율 발표는 18:30 CET(PT 09:30) 예정 (아직 미발표).", name='html Spain event')
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-29 06:49 PST', '2026-11-29 07:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 06:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 07:49 PST 확인)', name='index h2')
BRIEF = ("<li><strong>11/29 07:49 트리거 브리프 — OPEC+ 7개국, 2027년 Q1 생산 동결 공식 성명 (전체 회의는 진행 중)</strong> — 자발적 감산 7개국(사우디·러시아·이라크·쿠웨이트·카자흐스탄·알제리·오만)이 회의 후 공식 성명으로 2027년 Q1 현 수준 유지를 발표 (Demócrata, 공식 성명). Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며, 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도. 2027년 전체 쿼터는 용량 감사(이라크 4.9mb/d 거부·600만 b/d 요구, 카자흐스탄 이의) 미해결로 미정 — 월요일 아시아 개장이 첫 시장 반응. 금요일 정산 Brent $95.44·WTI $83.08 유지 (정산가 변경 없음). "
    "EUR/USD 금요일 종가 1.0935 유지 (Finnhub 일봉도 1.0935 일치; 주말 indicative 1.0933–1.0940 — 정산가 아님). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승). "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 11월 29일 09:00 ET 업데이트 동일). ECB 12월 인상 91–94.4% 유지 (OIS 94.4%). "
    "프랑스: S&P A+ 유지·전망 negative (강등 아님); AInvest는 프랑스 10년물 4.71%가 이탈리아 4.32%를 웃돈다고 지적 (OAT-Bund ~144bp, Reuters 종가 기준; 기준값 138bp는 BdF 기준). "
    "스페인 투표 진행 중 — 2차 투표율 발표 18:30 CET(PT 09:30) 예정 (아직 미발표); 1차 투표율 내무부 공식 45.54%·El País 잠정 45.71% 병기. "
    "호르무즈 신규 독립 확인 사건 없음 — 신규 미확인 주장 2건 (IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장). "
    "<strong>Sodrak 재확인 (07:51 PT, 크롤 2026-11-29 15:51 UTC) — 02:49와 동일 리비전, 변경 없음: 평균 5.0·중앙값 5.0·47개 기사, 최종 통합 점수 4.1 유지.</strong> 정보 제공일 뿐 매매 조언이 아닙니다. 실시간 시세는 직접 확인하세요.</li>")
idx = rep(idx, '<h2>브리프 (최신순)</h2>\n<ul>\n', '<h2>브리프 (최신순)</h2>\n<ul>\n' + BRIEF + '\n', name='index brief insert')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
feed = rep(feed, 'Sun, 29 Nov 2026 14:49:00 GMT', 'Sun, 29 Nov 2026 15:49:00 GMT', cnt=2, name='feed dates')
NEW_DESC = ("EUR/USD 1.0935 (2026-11-27 금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉 종가도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주간 1.088–1.100 박스권). Brent 1월물 $95.44 (금요일 정산 기준, -1.2%, 주간 +3.1%, 11월 첫 주간 상승). WTI $83.08 (금요일 정산, -0.7%, 주간 -0.4%, 4주 연속 주간 하락 — WSJ). "
    "OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 일일 종가 기준; Boursorama/Reuters 종가 기준 약 144bp라는 별도 추정치는 측정 기준 차이; Finimize는 ~143bp로 보도). "
    "07:49 PST 트리거 — OPEC+ 7개국 Q1 동결 공식 성명, 새 브리프 발행: 자발적 감산 7개국(사우디·러시아·이라크·쿠웨이트·카자흐스탄·알제리·오만)이 회의 후 공식 성명으로 2027년 Q1 현 수준 유지를 발표 (Demócrata, 공식 성명); Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도; 2027년 전체 쿼터는 용량 감사(이라크 4.9mb/d 거부·600만 b/d 요구, 카자흐스탄 이의) 미해결로 미정 — 월요일 아시아 개장이 첫 시장 반응; IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d. "
    "금요일 종가·정산가 변경 없음, 주말 새 정산 없음. EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 주말 indicative 1.0933–1.0940 — weekendmarkets Hyperliquid perp 1.0937 (06:35 ET, 갭 -0.03%), marketpandai 1.0939 (13:28 UTC), ucapital 1.0940, economies.com 1.0933 (11월 29일 10:30 UTC) — 정산가 아님; marketradar의 1.0933 표기는 제공자 차이로 기준값 1.0935 유지). "
    "DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53); JAFX AI 마켓 펄스는 DXY 103.70–103.80 부근 횡보, EUR/USD ~1.0951, ING 1.09–1.11 박스권 전망. 금 주말 indicative $3,668.50 (+2.91%, marketpandai 13:28 UTC — 참고 수준), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%, 1월 누적 50bp 65.5%; predictionmarketspicks 11월 29일 09:00 ET 업데이트 동일 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; Kurums ~99%, wsnext 선물 기준 95% — Fool의 100% 표기는 11월 10일 트윗 인용으로 새 CME 판독이 아니라 범위 유지; Odaily/bbx의 88–90%는 CME 종가와 충돌하는 구/상이 방법론 수치로 제외 유지; worldbyflow의 CME 98.9%는 11월 27일 스냅샷으로 애그리게이터 스레드라 참조 제외), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 17일 인상 확률 OIS 기준 94.4%, Reuters 설문 경제학자 71명 전원 25bp 인상 예상; Admiral Markets 12월 17일 프리뷰는 25bp 인상 시 예금금리 2.50%→2.75%, Nordea '거의 완전히 가격 반영'; De Cos 후계 '지명' 보도는 ECB 공식 발표 없어 '지지' 수준 유지. 유로존 11월 플래시 HICP 12-01 10:00 UTC(11:00 CET) 발표 예정 (컨센서스 3.9%, 10월 4.0%; Nomura 3.7%·코어 2.4%·Deutsche Bank 3.8%·Pantheon 4.1% 전망). "
    "주간 피벗(11월 29일–12월 6일): 중심 1.09407·R1 1.10001·S1 1.08755. 프랑스·스페인 11월 플래시 HICP 둔화 — 프랑스 국가 CPI 2.9% y/y (조화 HICP 3.2%, 예상 3.6%·10월 3.7%), 스페인 4.1% (예상 4.7%·10월 4.9%) — 유로 하락 요인으로 분류. "
    "프랑스 새 결정 없음 — S&P 결정은 A+ 유지·전망 negative (강등 아님), 2027년 적자 전망 5.3%(정부 목표 5% 미달); 국민의회 11월 4일 세입 부분 458대 0 부결; PLF 상원 표결 12-09, 의회 헌법 기한 12-17; AInvest는 프랑스 10년물 4.71%가 이탈리아 4.32%를 웃돌아 프랑스가 이탈리아보다 비싸게 빌린다고 지적 (OAT-Bund ~144bp, Reuters 종가 기준; 기준값 138bp는 BdF 기준); ING 11월 4일 노트는 OAT-Bund 150bp를 선거 불확실성 기간 하한으로 전망, Q3 적자 5.6% (Q2 5.3%에서 확대). "
    "OAT-Bund 금요일 종가 138bp (BdF/Bundesbank 일일 종가 기준; Reuters 종가 기준 OAT 4.6992%·Bund 3.2642% ≈143.5bp, Ideal Investisseur 145.1bp는 측정 기준 차이). "
    "<strong>스페인 총선 투표 진행 중:</strong> 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00), 1차 투표율: 내무부 공식 45.54% (14:00 CET 기준, 2023년 동기 40.48% 대비 +5.06pp, 우편투표 미포함 대면 기준), El País 잠정 집계 45.71% (+5.23pp)·ground.news 45.75% (+5.27pp)는 집계 기준 차이로 병기; 지역별 바스크 47.30% (+10.1pp)·카탈루냐 45.23% (+8.1pp)·발렌시아 50.92%·마드리드 47.1% (+6.3pp); 2차 투표율 발표 18:30 CET(PT 09:30) 예정 (아직 미발표), 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후; 유권자 38,728,356명(해외 270만 명 포함). 최종 여론조사(11월 23일) PP ~31–32%·PSOE ~27.8–31%·Vox ~17–19%, PP+Vox 187–190석 전망 — 참고 수준이며, Euronews의 4개 여론조사 분석(11월 22일)은 PP 127–133석·PSOE 98–119석·Vox 63–80석으로 전망 — 모두 투표 전 전망이지 개표 결과가 아님. 투표율 전망 74–80%(40년 만의 최고 수준 관측). "
    "OPEC+ 오늘(11월 29일) 13:00 GMT(PT 05:00) 4개 화상 회의 — 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표, 전체 OPEC+ 회의는 별도 진행 중 (Reuters); Bloomberg(대의원 2명)·Reuters 소식통 기준 2027년 1분기 목표 동결에 원칙 합의 보도와 일치, 2027년 전체 쿼터는 용량 감사(DeGolyer and MacNaughton) 미해결로 미정; 이라크가 정식 상향 요구(4.9mb/d 감사치 거부, 600만 b/d 인정 요구, 현행 목표 443.1만 b/d), 카자흐스탄도 상향 요구; Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상. Reuters 11월 29일 보도는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술 — 종전 '미확인 주장' 표기를 Reuters 보도 수준으로 변경. 금요일 정산 Brent $95.44 (-1.2%, 주간 +3.1%, 11월 첫 주간 상승), WTI $83.08 (-0.7%). 주말 Brent 선물 ~$95.27 (energyreader, 11월 29일 09:45 UTC 스냅샷 — 정산가 아님). 화면에 보이는 Brent ~$90.84는 2월물 가격으로, 1월물 정산 $95.44와 혼동 금지 — 1월물은 11-30(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — jfeed는 IRGC 2척 기뢰 피격 주장·Sirik 어선 주장을 '독립 확인 없음'으로 명시해 종합 (동일 사건 재보도); 신규 미확인 주장 2건 — IRGC 대변인 Hussein Mohebi의 미군 아프리카의 뿔·케냐 신규 기지 건설 주장, 해군사령관 Irani의 봉쇄 돌파 주장 — 모두 독립 확인 없어 미확인 주장 유지; 이란군이 미군 드론이 11월 29일 03:30(현지시간) Sirik 인근 어선(3명 탑승)을 타격했다고 주장하나 독립 확인 없어 미확인 주장 유지; WaPo 경유 이란의 Starlink 이용 드론 지휘 보도·Khaleej Times 사우디의 리야드 겨냥 후티 미사일 요격 보도도 독립 확인 없어 미확인 주장 유지; Tasnim(IRGC 해군) 유조선 2척 기뢰 피격 주장은 Devdiscourse·democrata·auranews 등에서도 확산되나 같은 사건의 재보도로 미확인 주장 유지; Artesh 11월 28일 23:00 기뢰 피격 주장은 [230]과 동일 사건 (선박명·국적·사상자 미공개 — 미확인 주장 유지); 이란 해군사령관은 호르무즈 해협이 조건 충족 전까지 폐쇄 상태라고 주장; 후티의 사우디 인프라 5건 공격 주장·사우디 26명 사망 집계·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습·후티 Jeddah 항구 위협 보도도 독립 확인 없어 미확인 주장 유지; CENTCOM은 유조선 탈환·링컨함 피격 주장을 날조로 일축; CENTCOM은 11월 26일 Pacific Archer 추진 동력을 무력화했고 봉쇄 단속으로 158척을 전환·6척을 무력화. RegionAlert — IMO 기준 300척·6,000명 지연, 유조선 일일 통과 8–15척(평시 35–40척). JMIC 집계 11월 1일 이후 호르무즈 유조선 17척 피격. "
    "<strong>Sodrak 재확인 (07:51 PT, 크롤 2026-11-29 15:51 UTC) — 02:49와 동일 리비전, 변경 없음: 평균 5.0·중앙값 5.0·범위 0–10·47개 기사, 점수 분포 본문 미표시로 평균 검증 불가 상태 유지, 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지.</strong>\n"
    "10월 PCE 헤드라인 3.8% y/y, 코어 3.3% y/y. 다음 촉매: OPEC+ 2026-11-29 (7개국 Q1 동결 공식 성명, 전체 회의 진행 중), 독일 CPI 11-30, 유로존 플래시 HICP 12-01, 미국 NFP 12-04, Fed 12-09, ECB 12-17, 11월 PCE 12-23. 장중 가격과 정산 가격은 구분해 표기합니다.")
NEW_DESC = NEW_DESC.replace('&', '&amp;')
assert NEW_DESC.count('<strong>') == NEW_DESC.count('</strong>') == 2
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '06:49 PST 재확인' in old_inner, 'snapshot desc anchor missing'
feed = feed[:di+len('<description>')] + NEW_DESC + feed[dj:]
# new trigger item after snapshot item (before week-wrap item)
NEW_ITEM = ("""    <item>
      <title>OPEC+ 7개국, 2027년 Q1 생산 동결 공식 성명 — 전체 회의는 진행 중</title>
      <link>https://wtbx.com/2026/11/29/opec-set-to-keep-oil-output-unchanged-as-iran-war-capacity-rifts-persist/</link>
      <guid isPermaLink="false">currency-updates-2026-11-29-opec-q1-freeze</guid>
      <pubDate>Sun, 29 Nov 2026 15:49:00 GMT</pubDate>
      <description>자발적 감산 7개국(사우디·러시아·이라크·쿠웨이트·카자흐스탄·알제리·오만)이 11월 29일(일) 회의 후 공식 성명으로 2027년 1분기 생산 수준 유지를 발표했다 (Demócrata, 공식 성명). Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며, 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도했다. 2027년 전체 쿼터는 용량 감사(이라크 4.9mb/d 거부·600만 b/d 요구, 카자흐스탄 이의) 미해결로 미정 — 월요일 아시아 개장이 첫 시장 반응. 금요일 정산 Brent $95.44·WTI $83.08 유지 (정산가 변경 없음). 정보 제공일 뿐 매매 조언이 아닙니다. 실시간 시세는 직접 확인하세요.</description>
    </item>
""")
anchor = "    <item>\n      <title>주간 마감 — Brent 금요일 정산 $95.44, OPEC+ 일요일 회의 대기</title>"
assert anchor in feed, 'week-wrap anchor missing'
feed = feed.replace(anchor, NEW_ITEM + anchor, 1)
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-29 06:49 PST', '2026-11-29 07:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '최근 재확인:</strong> 2026-11-29 06:49–06:51 PT — Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사) (자세한 기록은 맨 아래 변경 로그)',
    '최근 재확인:</strong> 2026-11-29 07:49–07:51 PT — Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사) · 트리거: OPEC+ 7개국 Q1 동결 공식 성명 (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
old_cell = ("기사 313개 (06:49 갱신: financefeeds Brent $95.44·OPEC+·ainvest OPEC+ 동결·JAFX AI 마켓 펄스 3개, BBC 스페인 투표 1개 등 4개 추가; "
    "marketradar DXY·weekendmarkets DXY·gerchik 주간 매크로·talkmarkets Fed·macrostream Nomura·devdiscourse Tasnim은 이미 참조라 제외; "
    "주: 분포 합계 314개는 참조 313개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
new_cell = ("기사 318개 (07:49 갱신: democrata OPEC+ 7개국 Q1 동결 공식 성명·wtbx Reuters OPEC+·ainvest 프랑스-이탈리아 금리 역전·updatefoxnews 호르무즈 신규 주장 종합·jfeed 호르무즈 주장 종합 5개 추가; "
    "worldbyflow CME 98.9% 11월 27일 스냅샷은 애그리게이터 스레드라 제외; globalmarketreport247은 블로그라 제외; kurums Fed ~99%·admiralmarkets ECB 프리뷰·marketpandai NFP 프리뷰는 이미 참조라 제외; "
    "주: 분포 합계 319개는 참조 318개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
cmp_ = rep(cmp_, old_cell, new_cell, name='compare A cell')
cmp_ = rep(cmp_,
    '분포 합계 314개 vs 표기 기사 수 313개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1013/314 = 3.23 → 3.2)',
    '분포 합계 319개 vs 표기 기사 수 318개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1030/319 = 3.23 → 3.2)', name='compare consistency cell')
cmp_ = rep(cmp_,
    '오늘 OPEC+ 공식 성명(13:00 GMT, 결정은 일요일 늦은 시각)과 스페인 총선 결과(23:00 UTC), 월요일 독일 11월 CPI와 OAT-Bund 개장이 주말 리스크입니다.',
    '오늘 OPEC+ 7개국 공식 성명(2027년 Q1 동결)으로 7개국분 결정은 확정됐고, 전체 OPEC+ 회의 결과와 스페인 총선 결과(23:00 UTC), 월요일 독일 11월 CPI와 OAT-Bund 개장이 주말 리스크입니다.', name='compare trading view')
cmp_ = rep(cmp_,
    '(11-29 02:49 갱신: 회의는 13:00 GMT(PT 05:00) 개최 — 결정은 일요일 늦은 시각 발표 예상, 월요일 아시아 개장이 첫 반응)</li>',
    '(11-29 02:49 갱신: 회의는 13:00 GMT(PT 05:00) 개최 — 결정은 일요일 늦은 시각 발표 예상, 월요일 아시아 개장이 첫 반응) <strong>07:49 PT 트리거 — 자발적 감산 7개국 공식 성명으로 2027년 Q1 현 수준 유지 발표 (Demócrata); Reuters는 전체 OPEC+ 회의가 별도로 진행 중이며 7개국 성명은 2027년 신규 목표를 언급하지 않았다고 보도; 2027년 전체 쿼터는 용량 감사 미해결로 미정.</strong></li>', name='compare events li')
LOG = ('<div class="alert"><strong>07:49 PST 재확인 (2026-11-29, 크롤 15:51 UTC) — 트리거: OPEC+ 7개국 Q1 동결 공식 성명:</strong> Sodrak browser.open 첫 시도 성공, 02:49 리비전과 동일 — 변경 없음 (평균 5.0·중앙값 5.0·범위 0–10·47개 기사). '
    '점수 분포 본문 미표시로 평균 검증 불가 상태 유지. 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지. 우리 보고서 변경 사항: 참조 313개 → <strong>318개</strong> (democrata OPEC+ 7개국 Q1 동결 공식 성명·wtbx Reuters OPEC+·ainvest 프랑스-이탈리아 금리 역전·updatefoxnews 호르무즈 신규 주장 종합·jfeed 호르무즈 주장 종합 5개 추가), 평균 3.2·중앙값 3.0 유지. '
    '<strong>트리거 브리프 발행:</strong> OPEC+ 자발적 감산 7개국 공식 성명으로 2027년 Q1 동결 확정 — 전체 OPEC+ 회의는 별도 진행 중, 2027년 전체 쿼터는 미정. 스페인 2차 투표율 발표는 18:30 CET(PT 09:30) 예정 (아직 미발표). 호르무즈 신규 미확인 주장 2건 (IRGC 대변인 미군 기지 주장·Irani 봉쇄 돌파 주장) — 모두 미확인 유지.</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
