# -*- coding: utf-8 -*-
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
assert len(refs) == 298 and refs[-1]['reference_id'] == 310, (len(refs), refs[-1]['reference_id'])
urls = {r['url'] for r in refs}
new_refs = [
    (311, 'Economy Today 2026-11-29 (Candid Dragon)',
     'https://candiddragon.com/economy-today-2026-11-29/', 3),
    (312, 'OPEC has agreed in principle to leave its oil production quotas unchanged through Q1 2027 (Le Private Banker)',
     'https://news.leprivatebanker.com/2026/11/29/opec-has-agreed-in-principle-to-leave-its-oil-production-quotas-unchanged-through-the-first-quarter-of-2027-formal-approval-is-expected-at-online-ministerial-meetings-on-sunday-while-iraq-rejects-t/', 5),
    (313, 'OPEC Agrees in Principle to Hold Oil Quotas Steady Through Q1 2027 (PrimeXBT)',
     'https://primexbt.ch/news/opec-agrees-in-principle-to-hold-oil-quotas-steady-through-q1-2027/', 5),
    (314, 'Oil Brent Price Drop (Traders Union)',
     'https://tradersunion.com/news/market-voices/show/4457477-oil-brent-price-drop/', 5),
    (315, 'Midwest Economy Stalls as Fed Eyes Likely December Rate Hike (WSNext)',
     'https://wsnext.com/midwest-economy-stalls-as-fed-eyes-likely-december-rate-hike/', 3),
    (316, 'Inflation Monitor — November 2026 (Bank of Greece)',
     'https://www.bankofgreece.gr/Publications/INFLATION MONITOR_2026_11_13.pdf', 6),
    (317, 'UOB Macro Note — 5 November 2026',
     'https://www.uob.com.sg/assets/web-resources/research/pdf/MN_261105.pdf', 6),
    (318, 'The Coalition of the Insolvent (Larry C. Johnson, Substack)',
     'https://larrycjohnson.substack.com/p/the-coalition-of-the-insolvent', 2),
    (319, 'Spanish voter turnout at 45.5% so far — higher than in 2023 election (Devdiscourse)',
     'https://www.devdiscourse.com/article/international/4013608-spanish-voter-turnout-at-455-so-far---higher-than-in-2023-election', 5),
    (320, 'Spanish Elections 2026 Live (Europe à Contre-Courant)',
     'https://europeacontrecourant.eu/en/spanish-elections-2026-live/', 5),
    (321, 'Two oil tankers burn after mines explode in the Strait of Hormuz (Demócrata)',
     'https://www.democrata.es/en/international/two-oil-tankers-burn-after-mines-explode-in-the-strait-of-hormuz/', 4),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 309

m['score_distribution'] = ('분석된 기사 수: 309개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 33개, 3점: 209개, 4점: 45개, 5점: 14개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '05:49 갱신에서 candiddragon 경제 요약·leprivatebanker OPEC+ 원칙 합의·primexbt OPEC+ 원칙 합의·tradersunion Brent 하락·wsnext Fed 95%·Bank of Greece 물가 모니터·UOB 매크로 노트·larrycjohnson 의견·devdiscourse 스페인 1차 투표율·europeacontrecourant 스페인 라이브·democrata 호르무즈 재보도 11개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 '
    '(khodakhah 주간 스코어카드·jafx EUR 펄스·vtmarkets·fxstreet·kurums Fed·defirate·ING 유럽 스프레드 7개는 이미 참조 기사라 제외; blazetrends 스페인 투표·jfeed 호르무즈는 동일 사건이라 제외; '
    '주: 분포 합계는 310개로 참조 309개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
m['average_score'] = 3.2
m['median_score'] = 3.0

SUM_PARA = ("<p><strong>05:49 PST 갱신:</strong> 금요일 종가·정산가 변경 없음, 주말 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주말 indicative 1.0933–1.0940 — economies.com 1.0933, weekendmarkets 1.0934, Hyperliquid perp 1.0937, marketpandai 1.0939, ucapital 1.0940 — 정산가 아님; khodakhah의 1.0933 표기는 제공자 차이로 기준값 1.0935 유지 "
    "<a href='https://markets.khodakhah.net/weekly/2026-11-29.html' target='_blank'>[285]</a>). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 금 장중 고점 $3,685.39 (종가 아님), 금 주말 indicative $3,668.50(+2.91%), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; defirate 종합 94% (06:16 ET) <a href='https://defirate.com/odds/fed-decision/' target='_blank'>[150]</a>, kurums ~99%, wsnext 선물 기준 95% <a href='https://wsnext.com/midwest-economy-stalls-as-fed-eyes-likely-december-rate-hike/' target='_blank'>[315]</a>). "
    "ECB 12월 인상 91–94.4% (OIS 94.4%), Bank of Greece 11월 16일 모니터는 12월 인상 거의 확실 + 2027년 2회 추가 인상 전망 <a href='https://www.bankofgreece.gr/Publications/INFLATION MONITOR_2026_11_13.pdf' target='_blank'>[316]</a>, UOB 11월 5일 노트는 12월 최종 인상·예금금리 2.75% 전망 <a href='https://www.uob.com.sg/assets/web-resources/research/pdf/MN_261105.pdf' target='_blank'>[317]</a>; 유로존 플래시 HICP 12-01 (컨센서스 3.9%). "
    "프랑스: ING 11월 4일 노트는 OAT-Bund 150bp를 선거 불확실성 기간 하한으로 전망, Q3 적자 5.6% (Q2 5.3%에서 확대) — OAT-Bund 138bp 기준 유지. "
    "<strong>스페인 1차 투표율 45.54% (내무부 14:00 CET 기준, 2023년 동기 40.48% 대비 +5.06pp):</strong> 2차 투표율 발표 18:30 CET(PT 09:30) 예정, 투표 종료 20:00 CET(PT 11:00), 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후 "
    "<a href='https://www.devdiscourse.com/article/international/4013608-spanish-voter-turnout-at-455-so-far---higher-than-in-2023-election' target='_blank'>[319]</a> <a href='https://europeacontrecourant.eu/en/spanish-elections-2026-live/' target='_blank'>[320]</a>. "
    "OPEC+ 4개 화상 회의 개시 (13:00 GMT) — 진행 중, 공식 결정 아직 없음; 원칙 합의 보도 유지 (Bloomberg 대의원 2명·Reuters 소식통) "
    "<a href='https://news.leprivatebanker.com/2026/11/29/opec-has-agreed-in-principle-to-leave-its-oil-production-quotas-unchanged-through-the-first-quarter-of-2027-formal-approval-is-expected-at-online-ministerial-meetings-on-sunday-while-iraq-rejects-t/' target='_blank'>[312]</a> <a href='https://primexbt.ch/news/opec-agrees-in-principle-to-hold-oil-quotas-steady-through-q1-2027/' target='_blank'>[313]</a>; "
    "주말 Brent 선물 ~$95.27 (정산가 아님), 화면 Brent ~$90.84는 2월물 가격 — 1월물 정산 $95.44와 혼동 금지. "
    "호르무즈 신규 독립 확인 사건 없음 — WaPo 경유 이란의 Starlink 이용 드론 지휘 보도·Khaleej Times 사우디의 리야드 겨냥 후티 미사일 요격 보도·미군 드론의 Sirik 어선 타격 주장(2명 부상·1명 실종, [301]과 동일 사건)·Tasnim 2척 주장의 확산 "
    "<a href='https://www.democrata.es/en/international/two-oil-tankers-burn-after-mines-explode-in-the-strait-of-hormuz/' target='_blank'>[321]</a> 모두 미확인 주장 유지. "
    "Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사 — 분포 미표시로 검증 불가; 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지). "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 298개 → 309개. 주: 분포 합계 310개는 참조 309개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>")

m['summary'] = rep(m['summary'],
    '주: 분포 합계 299개는 참조 298개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>',
    '주: 분포 합계 299개는 참조 298개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>\n' + SUM_PARA, name='json summary')

RMS_PARA = ("<p><strong>05:49 PST 재확인:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0940 (정산가 아님). 스페인 1차 투표율 45.54% (+5.06pp vs 2023) — 2차 발표 18:30 CET(PT 09:30) 예정. "
    "OPEC+ 4개 화상 회의 개시 (13:00 GMT) — 진행 중, 공식 결정 아직 없음. 호르무즈 신규 미확인 주장 3건 (Starlink·리야드 요격·Sirik 어선) — 모두 미확인 유지. Sodrak 02:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.1 유지.</p>")
RMS_ANCHOR = ("<p><strong>04:49 PST 재확인:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0940 (정산가 아님). 스페인 투표 진행 중 — 첫 투표율 발표 14:30 CET(PT 05:30) 예정. "
    "OPEC+ 오늘 13:00 GMT(PT 05:00) 화상 회의 개시 — 원칙 합의 보도, 공식 승인은 회의 후. 이란군 어선 드론 타격 주장·Tasnim 확산 모두 미확인 유지. Sodrak 02:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.1 유지.</p>")
m['recent_market_summary'] = rep(m['recent_market_summary'], RMS_ANCHOR, RMS_ANCHOR + '\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>05:49 PST 재확인 — 스페인 1차 투표율·OPEC+ 개시, 트리거 없음:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "주말 indicative 1.0933–1.0940 (정산가 아님); khodakhah의 금요일 종가 표기 1.0933은 제공자 차이로 기준값 1.0935 유지 <a href='https://markets.khodakhah.net/weekly/2026-11-29.html' target='_blank'>[285]</a>; 금 장중 고점 $3,685.39 (종가 아님), 금 주말 indicative $3,668.50(+2.91%), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; defirate 종합 94% (06:16 ET) <a href='https://defirate.com/odds/fed-decision/' target='_blank'>[150]</a>, kurums ~99%, wsnext 선물 기준 95% <a href='https://wsnext.com/midwest-economy-stalls-as-fed-eyes-likely-december-rate-hike/' target='_blank'>[315]</a>), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%), Bank of Greece 11월 16일 모니터는 12월 인상 거의 확실 + 2027년 2회 추가 인상 전망 <a href='https://www.bankofgreece.gr/Publications/INFLATION MONITOR_2026_11_13.pdf' target='_blank'>[316]</a>, UOB 11월 5일 노트는 12월 최종 인상·예금금리 2.75% 전망 <a href='https://www.uob.com.sg/assets/web-resources/research/pdf/MN_261105.pdf' target='_blank'>[317]</a>; 유로존 플래시 HICP 12-01 (컨센서스 3.9%). "
    "프랑스: ING 11월 4일 노트는 OAT-Bund 150bp를 선거 불확실성 기간 하한으로 전망, Q3 적자 5.6% (Q2 5.3%에서 확대) <a href='https://think.ing.com/downloads/pdf/article/european-bond-spreads-in-a-duel-with-the-bad' target='_blank'>[161]</a>; OAT-Bund 138bp 기준 유지. "
    "스페인 1차 투표율 45.54% (내무부 14:00 CET 기준, 2023년 동기 40.48% 대비 +5.06pp; 우편투표 미포함 대면 기준) <a href='https://www.devdiscourse.com/article/international/4013608-spanish-voter-turnout-at-455-so-far---higher-than-in-2023-election' target='_blank'>[319]</a> <a href='https://europeacontrecourant.eu/en/spanish-elections-2026-live/' target='_blank'>[320]</a> — 2차 투표율 발표 18:30 CET(PT 09:30) 예정, 투표 종료 20:00 CET(PT 11:00), 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 4개 화상 회의 개시 (13:00 GMT) — 진행 중, 공식 결정 아직 없음; 원칙 합의 보도 유지 (Bloomberg 대의원 2명·Reuters 소식통) <a href='https://news.leprivatebanker.com/2026/11/29/opec-has-agreed-in-principle-to-leave-its-oil-production-quotas-unchanged-through-the-first-quarter-of-2027-formal-approval-is-expected-at-online-ministerial-meetings-on-sunday-while-iraq-rejects-t/' target='_blank'>[312]</a> <a href='https://primexbt.ch/news/opec-agrees-in-principle-to-hold-oil-quotas-steady-through-q1-2027/' target='_blank'>[313]</a>; 주말 Brent 선물 ~$95.27 (정산가 아님), 화면 Brent ~$90.84는 2월물 가격 — 1월물 정산 $95.44와 혼동 금지, 1월물은 11월 30일(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — WaPo 경유 이란의 Starlink 이용 드론 지휘 보도·Khaleej Times 사우디의 리야드 겨냥 후티 미사일 요격 보도·미군 드론의 Sirik 어선 타격 주장(2명 부상·1명 실종, [301]과 동일 사건)·Tasnim 2척 주장의 확산 <a href='https://www.democrata.es/en/international/two-oil-tankers-burn-after-mines-explode-in-the-strait-of-hormuz/' target='_blank'>[321]</a> 모두 미확인 주장 유지. "
    "Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사 — 분포 미표시로 검증 불가; 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지). "
    "주: 분포 합계 310개는 참조 309개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.")
c['other_key_points'].append(OTHER_PT)

# factors / events by prefix
def find_factor(lst, prefix):
    for i, f in enumerate(lst):
        if f.startswith(prefix):
            return i
    raise AssertionError('not found: ' + prefix)
i = find_factor(c['eur_usd_down_factors'], '<strong>호르무즈 미확인 주장 확산')
c['eur_usd_down_factors'][i] += (" WaPo 경유 이란의 Starlink 이용 드론 지휘 보도·Khaleej Times 사우디의 리야드 겨냥 후티 미사일 요격 보도·미군 드론의 Sirik 어선 타격 주장(2명 부상·1명 실종, [301]과 동일 사건)도 독립 확인 없어 미확인 주장 유지 "
    "<a href='https://www.democrata.es/en/international/two-oil-tankers-burn-after-mines-explode-in-the-strait-of-hormuz/' target='_blank'>[321]</a>.")
i = find_factor(c['eur_usd_up_factors'], '<strong>1월 추가 인상 확률')
c['eur_usd_up_factors'][i] += (" defirate 종합 94% (11월 29일 06:16 ET) <a href='https://defirate.com/odds/fed-decision/' target='_blank'>[150]</a>·wsnext 선물 기준 95% <a href='https://wsnext.com/midwest-economy-stalls-as-fed-eyes-likely-december-rate-hike/' target='_blank'>[315]</a>도 출처별 약 94–99% 범위 안에 있음.")
i = find_factor(c['eur_usd_down_factors'], '<strong>S&amp;P 세부 전망')
c['eur_usd_down_factors'][i] += (" ING 11월 4일 노트는 OAT-Bund 150bp를 선거 불확실성 기간 하한으로 전망했고, 프랑스 Q3 적자는 5.6%로 Q2 5.3%에서 확대됨 <a href='https://think.ing.com/downloads/pdf/article/european-bond-spreads-in-a-duel-with-the-bad' target='_blank'>[161]</a>.")
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>스페인 총선 투표'):
        c['major_economic_events'][i] = e + (" 05:49 PT 현재 1차 투표율 45.54% 발표 (내무부 14:00 CET 기준, 2023년 동기 40.48% 대비 +5.06pp; 우편투표 미포함 대면 기준) "
            "<a href='https://www.devdiscourse.com/article/international/4013608-spanish-voter-turnout-at-455-so-far---higher-than-in-2023-election' target='_blank'>[319]</a> "
            "<a href='https://europeacontrecourant.eu/en/spanish-elections-2026-live/' target='_blank'>[320]</a>. 2차 투표율 발표 18:30 CET(PT 09:30) 예정.")
        break
else:
    raise AssertionError('Spain event not found')
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>OPEC+ 전체 회의'):
        c['major_economic_events'][i] = e + (" 05:49 PT 현재 4개 화상 회의 개시 (13:00 GMT) — 진행 중, 공식 결정 아직 없음; 원칙 합의 보도 유지 (Bloomberg 대의원 2명·Reuters 소식통) "
            "<a href='https://news.leprivatebanker.com/2026/11/29/opec-has-agreed-in-principle-to-leave-its-oil-production-quotas-unchanged-through-the-first-quarter-of-2027-formal-approval-is-expected-at-online-ministerial-meetings-on-sunday-while-iraq-rejects-t/' target='_blank'>[312]</a> "
            "<a href='https://primexbt.ch/news/opec-agrees-in-principle-to-hold-oil-quotas-steady-through-q1-2027/' target='_blank'>[313]</a>.")
        break
else:
    raise AssertionError('OPEC event not found')

json.dump(d, open('eurusd-report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('JSON done: refs 309, avg 3.2, median 3.0')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-29 04:49 PST', '2026-11-29 05:49 PST', cnt=1, name='report ts')
h = rep(h, '주: 분포 합계 299개는 참조 298개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>',
        '주: 분포 합계 299개는 참조 298개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>\n' + SUM_PARA, name='html summary')
old_dist = ('분석된 기사 수: 298개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) 2점: 32개, 3점: 207개, 4점: 44개, 5점: 9개, 6점: 5개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '04:49 갱신에서 bworldonline·qncnews·finwire OPEC+ 원칙 합의 3개, theworldopinion 어선 드론 타격 주장·devdiscourse Tasnim 확산 2개, ucapital·gerchik 주간 매크로 2개, theglobuzz·mallorca·infopulsetoday 스페인 투표 3개, techyam Fed 98.1%·appistos·particle 프랑스 S&P 3개 등 13개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 (chinaview Xinhua Artesh·thestreet Fed·fool Fed·qncnews 프랑스 S&P·vision-market 프랑스 주간 랩은 이미 참조 기사라 제외; '
    '주: 분포 합계는 299개로 참조 298개보다 1개 많음 — 02:49 실행의 집계 오류 이월이며 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가, 평균·중앙값에는 영향 없음)')
h = rep(h, old_dist, m['score_distribution'], name='html dist')
h = rep(h, '참조 기사 298개', '참조 기사 309개', name='html ref count')
anchor_310 = ("<li><a href='https://particle.news/story/sp-keeps-france-at-a-but-lowers-outlook-to-negative' target='_blank' rel='noopener'>[310] S&P Keeps France at A+ but Lowers Outlook to Negative (Particle)</a></li>")
assert anchor_310 in h, 'ref 310 li not found'
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h.replace(anchor_310, anchor_310 + '\n' + new_lis.rstrip('\n'), 1)
# RMS card
rms_li = '<li>' + RMS_ANCHOR[3:-4] + '</li>'
h = rep(h, rms_li, rms_li + '\n' + '<li>' + RMS_PARA[3:-4] + '</li>', name='html RMS card')
# other-points card
other_anchor = ('주: 분포 합계 299개는 참조 298개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</li>')
h = rep(h, other_anchor, other_anchor + '\n<li>' + OTHER_PT + '</li>', name='html other card')
# Hormuz factor li
h = rep(h, "미확인 주장 유지 <a href='https://www.devdiscourse.com/article/international/4013585-two-tankers-hit-naval-mines-in-strait-of-hormuz-tasnim' target='_blank'>[302]</a>.</li>",
        "미확인 주장 유지 <a href='https://www.devdiscourse.com/article/international/4013585-two-tankers-hit-naval-mines-in-strait-of-hormuz-tasnim' target='_blank'>[302]</a>. WaPo 경유 이란의 Starlink 이용 드론 지휘 보도·Khaleej Times 사우디의 리야드 겨냥 후티 미사일 요격 보도·미군 드론의 Sirik 어선 타격 주장(2명 부상·1명 실종, [301]과 동일 사건)도 독립 확인 없어 미확인 주장 유지 <a href='https://www.democrata.es/en/international/two-oil-tankers-burn-after-mines-explode-in-the-strait-of-hormuz/' target='_blank'>[321]</a>.</li>", name='html Hormuz factor')
# Jan-odds factor li
h = rep(h, "(Fool의 100% 표기는 11월 10일 트윗 인용으로 새 CME 판독이 아님).</li>",
        "(Fool의 100% 표기는 11월 10일 트윗 인용으로 새 CME 판독이 아님). defirate 종합 94% (11월 29일 06:16 ET) <a href='https://defirate.com/odds/fed-decision/' target='_blank'>[150]</a>·wsnext 선물 기준 95% <a href='https://wsnext.com/midwest-economy-stalls-as-fed-eyes-likely-december-rate-hike/' target='_blank'>[315]</a>도 출처별 약 94–99% 범위 안에 있음.</li>", name='html JanOdds factor')
# Spain event li (unclosed <li> in source - append after the voter-count sentence)
h = rep(h, '유권자 38,728,356명(해외 270만 명 포함).',
        '유권자 38,728,356명(해외 270만 명 포함). 05:49 PT 현재 1차 투표율 45.54% 발표 (내무부 14:00 CET 기준, 2023년 동기 40.48% 대비 +5.06pp; 우편투표 미포함 대면 기준) <a href=\'https://www.devdiscourse.com/article/international/4013608-spanish-voter-turnout-at-455-so-far---higher-than-in-2023-election\' target=\'_blank\'>[319]</a> <a href=\'https://europeacontrecourant.eu/en/spanish-elections-2026-live/\' target=\'_blank\'>[320]</a>. 2차 투표율 발표 18:30 CET(PT 09:30) 예정.', name='html Spain event')
# OPEC event li
h = rep(h, '카자흐스탄도 상향 요구; Rapidan은 변경 없음 예상.</li>',
        '카자흐스탄도 상향 요구; Rapidan은 변경 없음 예상. 05:49 PT 현재 4개 화상 회의 개시 (13:00 GMT) — 진행 중, 공식 결정 아직 없음; 원칙 합의 보도 유지 (Bloomberg 대의원 2명·Reuters 소식통) <a href=\'https://news.leprivatebanker.com/2026/11/29/opec-has-agreed-in-principle-to-leave-its-oil-production-quotas-unchanged-through-the-first-quarter-of-2027-formal-approval-is-expected-at-online-ministerial-meetings-on-sunday-while-iraq-rejects-t/\' target=\'_blank\'>[312]</a> <a href=\'https://primexbt.ch/news/opec-agrees-in-principle-to-hold-oil-quotas-steady-through-q1-2027/\' target=\'_blank\'>[313]</a>.</li>', name='html OPEC event')
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-29 04:49 PST', '2026-11-29 05:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 04:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 05:49 PST 확인)', name='index h2')
BRIEF = ("<li><strong>11/29 05:49 재확인 — 스페인 1차 투표율 45.54%·OPEC+ 회의 개시·Sodrak 변경 없음, 트리거 없음</strong> — 금요일 종가·정산가 변경 없음. 주말, 새 정산 없음. EUR/USD 1.0935 (Finnhub 일봉도 1.0935 일치; 주말 indicative 1.0933–1.0940 — economies.com 1.0933·weekendmarkets 1.0934·Hyperliquid perp 1.0937·marketpandai 1.0939·ucapital 1.0940, 정산가 아님; khodakhah의 1.0933 표기는 제공자 차이). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 금 장중 고점 $3,685.39 (종가 아님), 금 주말 indicative $3,668.50 (+2.91%), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; defirate 종합 94% (06:16 ET), kurums ~99%, wsnext 선물 기준 95%); FOMC 블랙아웃 진행 중, NFP 12-04가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 확률 91–94.4% 유지 (OIS 94.4%; Bank of Greece 11월 16일 모니터는 12월 인상 거의 확실 + 2027년 2회 추가 인상 전망, UOB 11월 5일 노트는 12월 최종 인상·예금금리 2.75% 전망); 유로존 플래시 HICP 12-01 10:00 UTC (컨센서스 3.9%). "
    "프랑스: ING 11월 4일 노트는 OAT-Bund 150bp를 선거 불확실성 기간 하한으로 전망, Q3 적자 5.6% (Q2 5.3%에서 확대); S&P A+ 유지·전망 negative; OAT-Bund 138bp 기준 유지. "
    "<strong>스페인 1차 투표율 45.54% (내무부 14:00 CET 기준, 2023년 동기 40.48% 대비 +5.06pp):</strong> 2차 투표율 발표 18:30 CET(PT 09:30) 예정, 투표 종료 20:00 CET(PT 11:00), 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후; 유권자 38,728,356명. 최종 여론조사 PP ~31–32%·PSOE ~27.8–31%·Vox ~17–19% — 참고 수준. "
    "OPEC+ 4개 화상 회의 개시 (13:00 GMT) — 진행 중, 공식 결정 아직 없음; 원칙 합의 보도 유지 (Bloomberg 대의원 2명·Reuters 소식통); Reuters는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술 (종전 미확인 주장 표기 변경); 이라크 4.9 vs 6.0mb/d 분쟁. 주말 Brent 선물 ~$95.27 (정산가 아님); Brent 1월물 11/30 만기 — 화면 2월물 가격(~$90.84)과 정산가($95.44) 혼동 금지. "
    "호르무즈 신규 독립 확인 사건 없음 — WaPo 경유 이란의 Starlink 이용 드론 지휘 보도·Khaleej Times 사우디의 리야드 겨냥 후티 미사일 요격 보도·미군 드론의 Sirik 어선 타격 주장(2명 부상·1명 실종, [301]과 동일 사건)·Tasnim 2척 주장 확산 모두 미확인 주장 유지. "
    "<strong>Sodrak 재확인 (05:51 PT, 크롤 2026-11-29 13:51 UTC) — 02:49와 동일 리비전, 변경 없음: 평균 5.0·중앙값 5.0·47개 기사, 최종 통합 점수 4.1 유지.</strong> 트리거 없음 — 브리프 미발행.</li>")
idx = rep(idx, '<h2>브리프 (최신순)</h2>\n<ul>\n', '<h2>브리프 (최신순)</h2>\n<ul>\n' + BRIEF + '\n', name='index brief insert')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
feed = rep(feed, 'Sun, 29 Nov 2026 12:49:00 GMT', 'Sun, 29 Nov 2026 13:49:00 GMT', cnt=2, name='feed dates')
NEW_DESC = ("EUR/USD 1.0935 (2026-11-27 금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉 종가도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주간 1.088–1.100 박스권). Brent 1월물 $95.44 (금요일 정산 기준, -1.2%, 주간 +3.1%, 11월 첫 주간 상승). WTI $83.08 (금요일 정산, -0.7%, 주간 -0.4%, 4주 연속 주간 하락 — WSJ). "
    "OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 일일 종가 기준; Boursorama/Reuters 종가 기준 약 144bp라는 별도 추정치는 측정 기준 차이; Finimize는 ~143bp로 보도). "
    "05:49 PST 재확인 — 스페인 1차 투표율 45.54%·OPEC+ 회의 개시·Sodrak 변경 없음, 트리거 없음: 금요일 종가·정산가 변경 없음, 주말 새 정산 없음. EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 주말 indicative 1.0933–1.0940 — economies.com 1.0933(11월 29일 10:30 UTC), weekendmarkets 1.0934(06:35 ET), Hyperliquid perp 1.0937, marketpandai 1.0939(09:26 UTC), ucapital 1.0940 — 정산가 아님; khodakhah의 1.0933 표기는 제공자 차이로 기준값 1.0935 유지). "
    "DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 금 장중 고점 $3,685.39 (종가 아님), 금 주말 indicative $3,668.50 (+2.91%, marketpandai 09:26 UTC — 참고 수준), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%, 1월 누적 50bp 65.5%; techyam 기준 CME 98.1%, Kurums ~99%, TheStreet 97–98%, defirate 종합 94% (06:16 ET), wsnext 선물 기준 95% — Fool의 100% 표기는 11월 10일 트윗 인용으로 새 CME 판독이 아니라 범위 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 17일 인상 확률 OIS 기준 94.4%, Reuters 설문 경제학자 71명 전원 25bp 인상 예상; Bank of Greece 11월 16일 모니터는 12월 인상 거의 확실 + 2027년 2회 추가 인상 전망, UOB 11월 5일 노트는 12월 최종 인상·예금금리 2.75% 전망. 유로존 11월 플래시 HICP 12-01 10:00 UTC(11:00 CET) 발표 예정 (컨센서스 3.9%, 10월 4.0%; Nomura 3.7%·코어 2.4%·Deutsche Bank 3.8%·Pantheon 4.1% 전망). "
    "주간 피벗(11월 29일–12월 6일): 중심 1.09407·R1 1.10001·S1 1.08755. 프랑스·스페인 11월 플래시 HICP 둔화 — 프랑스 국가 CPI 2.9% y/y (조화 HICP 3.2%, 예상 3.6%·10월 3.7%), 스페인 4.1% (예상 4.7%·10월 4.9%) — 유로 하락 요인으로 분류. "
    "프랑스 새 결정 없음 — S&P 결정은 A+ 유지·전망 negative (강등 아님), 2027년 적자 전망 5.3%(정부 목표 5% 미달); 국민의회 11월 4일 세입 부분 458대 0 부결; PLF 상원 표결 12-09, 의회 헌법 기한 12-17; ING 11월 4일 노트는 OAT-Bund 150bp를 선거 불확실성 기간 하한으로 전망, Q3 적자 5.6% (Q2 5.3%에서 확대). "
    "OAT-Bund 금요일 종가 138bp (BdF/Bundesbank 일일 종가 기준; Reuters 종가 기준 OAT 4.6992%·Bund 3.2642% ≈143.5bp, Ideal Investisseur 145.1bp는 측정 기준 차이). "
    "<strong>스페인 총선 투표 진행 중:</strong> 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00), 1차 투표율 45.54% 발표 (내무부 14:00 CET 기준, 2023년 동기 40.48% 대비 +5.06pp, 우편투표 미포함 대면 기준), 2차 투표율 발표 18:30 CET(PT 09:30) 예정, 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후; 유권자 38,728,356명(해외 270만 명 포함), 투표소 61,033개 팀 10:28까지 준비 완료. 최종 여론조사(11월 23일) PP ~31–32%·PSOE ~27.8–31%·Vox ~17–19%, PP+Vox 187–190석 전망 — 참고 수준이며, Euronews의 4개 여론조사 분석(11월 22일)은 PP 127–133석·PSOE 98–119석·Vox 63–80석으로 전망 — 모두 투표 전 전망이지 개표 결과가 아님. 투표율 전망 74–80%(40년 만의 최고 수준 관측). "
    "OPEC+ 오늘(11월 29일) 13:00 GMT(PT 05:00) 4개 화상 회의 개시 — 진행 중, 공식 결정 아직 없음; Bloomberg(대의원 2명)·Reuters 소식통 기준 2027년 1분기 목표 동결에 원칙 합의 보도, 공식 승인은 회의 후 예정, 결정은 일요일 늦은 시각, 월요일 아시아 개장이 첫 반응; 이라크가 정식 상향 요구(4.9mb/d 감사치 거부, 600만 b/d 인정 요구, 현행 목표 443.1만 b/d), 용량 감사(DeGolyer and MacNaughton) 미해결; Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상. Reuters 11월 29일 보도는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술 — 종전 '미확인 주장' 표기를 Reuters 보도 수준으로 변경. 금요일 정산 Brent $95.44 (-1.2%, 주간 +3.1%, 11월 첫 주간 상승), WTI $83.08 (-0.7%). 주말 Brent 선물 ~$95.27 (energyreader, 11월 29일 09:45 UTC 스냅샷 — 정산가 아님). 화면에 보이는 Brent ~$90.84는 2월물 가격으로, 1월물 정산 $95.44와 혼동 금지 — 1월물은 11-30(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — 이란군이 미군 드론이 11월 29일 03:30(현지시간) Sirik 인근 어선(3명 탑승)을 타격했다고 주장하나 독립 확인 없어 미확인 주장 유지; WaPo 경유 이란의 Starlink 이용 드론 지휘 보도·Khaleej Times 사우디의 리야드 겨냥 후티 미사일 요격 보도도 독립 확인 없어 미확인 주장 유지; Tasnim(IRGC 해군) 유조선 2척 기뢰 피격 주장은 Devdiscourse·democrata 등에서도 확산되나 같은 사건의 재보도로 미확인 주장 유지; Artesh 11월 28일 23:00 기뢰 피격 주장은 [230]과 동일 사건 (선박명·국적·사상자 미공개 — 미확인 주장 유지); 이란 해군사령관은 호르무즈 해협이 조건 충족 전까지 폐쇄 상태라고 주장; 후티의 사우디 인프라 5건 공격 주장·사우디 26명 사망 집계·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습·후티 Jeddah 항구 위협 보도도 독립 확인 없어 미확인 주장 유지; CENTCOM은 유조선 탈환·링컨함 피격 주장을 날조로 일축; CENTCOM은 11월 26일 Pacific Archer 추진 동력을 무력화했고 봉쇄 단속으로 158척을 전환·6척을 무력화. RegionAlert — IMO 기준 300척·6,000명 지연, 유조선 일일 통과 8–15척(평시 35–40척). JMIC 집계 11월 1일 이후 호르무즈 유조선 17척 피격. "
    "<strong>Sodrak 재확인 (05:51 PT, 크롤 2026-11-29 13:51 UTC) — 02:49와 동일 리비전, 변경 없음: 평균 5.0·중앙값 5.0·범위 0–10·47개 기사, 점수 분포 본문 미표시로 평균 검증 불가 상태 유지, 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지.</strong>\n"
    "10월 PCE 헤드라인 3.8% y/y, 코어 3.3% y/y. 다음 촉매: OPEC+ 2026-11-29, 독일 CPI 11-30, 유로존 플래시 HICP 12-01, 미국 NFP 12-04, Fed 12-09, ECB 12-17, 11월 PCE 12-23. 장중 가격과 정산 가격은 구분해 표기합니다.")
NEW_DESC = NEW_DESC.replace('&', '&amp;')
assert NEW_DESC.count('<strong>') == NEW_DESC.count('</strong>') == 2
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '04:49 PST 재확인' in old_inner, 'snapshot desc anchor missing'
feed = feed[:di+len('<description>')] + NEW_DESC + feed[dj:]
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-29 04:49 PST', '2026-11-29 05:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '최근 재확인:</strong> 2026-11-29 04:49–04:51 PT — Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사) (자세한 기록은 맨 아래 변경 로그)',
    '최근 재확인:</strong> 2026-11-29 05:49–05:51 PT — Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사) (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
old_cell = ("기사 298개 (04:49 갱신: bworldonline·qncnews·finwire OPEC+ 원칙 합의 3개, theworldopinion 어선 드론 타격 주장·devdiscourse Tasnim 확산 2개, ucapital·gerchik 주간 매크로 2개, theglobuzz·mallorca·infopulsetoday 스페인 투표 3개, techyam Fed 98.1%·appistos·particle 프랑스 S&P 3개 등 13개 추가; "
    "chinaview Xinhua Artesh·thestreet Fed·fool Fed·qncnews 프랑스 S&P·vision-market 프랑스 주간 랩은 이미 참조라 제외; 주: 분포 합계 299개는 참조 298개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
new_cell = ("기사 309개 (05:49 갱신: candiddragon 경제 요약·leprivatebanker OPEC+ 원칙 합의·primexbt OPEC+ 원칙 합의·tradersunion Brent 하락·wsnext Fed 95%·Bank of Greece 물가 모니터·UOB 매크로 노트·larrycjohnson 의견·devdiscourse 스페인 1차 투표율·europeacontrecourant 스페인 라이브·democrata 호르무즈 재보도 11개 추가; "
    "khodakhah 주간 스코어카드·jafx EUR 펄스·vtmarkets·fxstreet·kurums Fed·defirate·ING 유럽 스프레드 7개는 이미 참조라 제외; blazetrends 스페인 투표·jfeed 호르무즈는 동일 사건이라 제외; "
    "주: 분포 합계 310개는 참조 309개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
cmp_ = rep(cmp_, old_cell, new_cell, name='compare A cell')
cmp_ = rep(cmp_,
    '<td>분포 합계 280개 = 표기 기사 수 280개 일치, 평균·중앙값 재계산 정합</td>',
    '<td>분포 합계 310개 vs 표기 기사 수 309개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (999/310 = 3.22 → 3.2)</td>', name='compare consistency cell')
LOG = ('<div class="alert"><strong>05:49 PST 재확인 (2026-11-29, 크롤 13:51 UTC):</strong> Sodrak browser.open 첫 시도 성공, 02:49 리비전과 동일 — 변경 없음 (평균 5.0·중앙값 5.0·범위 0–10·47개 기사). '
    '점수 분포 본문 미표시로 평균 검증 불가 상태 유지. 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지.</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
