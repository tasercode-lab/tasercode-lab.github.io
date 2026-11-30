# -*- coding: utf-8 -*-
import json, sys
def rep(s, old, new, cnt=1, name=''):
    n = s.count(old)
    assert n == cnt, f'{name}: expected {cnt} of {old[:60]!r}, got {n}'
    return s.replace(old, new)

# ---------- JSON ----------
d = json.load(open('eurusd-report.json', encoding='utf-8'))
c = d[0]['report_content']
m = c['market_sentiment_analysis']
refs = c['reference_articles']
assert len(refs) == 280 and refs[-1]['reference_id'] == 292, (len(refs), refs[-1]['reference_id'])
urls = {r['url'] for r in refs}
new_refs = [
    (293, 'Brent rose after strikes on Saudi oil sites, Brent futures now $95.27/bbl (EnergyReader)',
     'https://energyreader.io/brief/20363', 3),
    (294, 'Two Tankers Explode in Strait of Hormuz (Tasnim)',
     'http://www.tasnimnews.ir/en/news/2026/11/29/3760978/two-tankers-explode-in-strait-of-hormuz', 2),
    (295, 'Open the polling stations of the 29N with 38.6 million voters called (Demócrata)',
     'https://www.democrata.es/en/general-elections-spain/they-open-the-polling-stations-for-29n-with-38-6-million-voters-called-to-vote-and-more-than-1-6-million-participating-for-the-first-time/', 3),
    (296, 'Spaniards Vote in High-Stakes General Election as Center-Right Leads (Particle)',
     'https://particle.news/story/spaniards-vote-in-high-stakes-general-election-as-center-right-leads', 3),
    (297, 'Friday 4 Dec: US jobs in focus (MarketPandaI)',
     'http://marketpandai.com/briefing/2026-12-04', 3),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 285

# distribution: 2:28->29, 3:193->197, 4:44, 5:9, 6:5, 7:2 (sum 286 vs refs 285 - +1 carryover flagged)
old_dist = m['score_distribution']
assert '2점: 28개, 3점: 193개, 4점: 44개, 5점: 9개, 6점: 5개, 7점: 2개' in old_dist
m['score_distribution'] = ('분석된 기사 수: 285개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 29개, 3점: 197개, 4점: 44개, 5점: 9개, 6점: 5개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '03:49 갱신에서 energyreader 주말 유가·Tasnim IRGC 2척 주장·democrata 개표 안내·particle 스페인 투표·marketpandai 주말 브리핑 5개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 '
    '(marketradar DXY·predictionmarketspicks Fed·trade2spike OPEC+·thenewswire 후티 5건·europesays 스페인 투표일·europesays 프랑스 S&P 6개는 이미 참조 기사라 제외; '
    '주: 분포 합계는 286개로 참조 285개보다 1개 많음 — 02:49 실행의 집계 오류로 보이며 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가, 평균·중앙값에는 영향 없음)')
m['average_score'] = 3.2
m['median_score'] = 3.0

SUM_PARA = ("<p><strong>03:49 PST 갱신:</strong> 금요일 종가·정산가 변경 없음, 주말 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주말 indicative 1.0934–1.0939 — Hyperliquid perp 1.0937, marketpandai 1.0939 — 정산가 아님 "
    "<a href='http://marketpandai.com/briefing/2026-12-04' target='_blank'>[297]</a>). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 금 주말 indicative $3,668.50(+2.91%), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%, 1월 누적 50bp 65.5%; predictionmarketspicks 11월 29일 05:00 ET — Kalshi 25bp 93.5%·합계 95%, Polymarket 94.5%, 선물 내재 98.6% "
    "<a href='https://predictionmarketspicks.com/tools/fed-rate-tracker/december-2026?ref=narrativeflowintel.com' target='_blank'>[121]</a>). ECB 12월 인상 91–94.4% (OIS 94.4%), 유로존 플래시 HICP 12-01 (컨센서스 3.9%; Nomura 3.7%·DB 3.8%·Pantheon 4.1% 전망). "
    "스페인 총선 투표 진행 중 — 종료 20:00 CET(PT 11:00), 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후; 새 결과 없음 "
    "<a href='https://www.democrata.es/en/general-elections-spain/they-open-the-polling-stations-for-29n-with-38-6-million-voters-called-to-vote-and-more-than-1-6-million-participating-for-the-first-time/' target='_blank'>[295]</a> "
    "<a href='https://particle.news/story/spaniards-vote-in-high-stakes-general-election-as-center-right-leads' target='_blank'>[296]</a>. "
    "OPEC+ 오늘 13:00 GMT(PT 05:00) — 아직 미개최, 1분기 동결 원칙 합의 보도이나 공식 결정 아님; 결정은 일요일 늦은 시각, 월요일 아시아 개장이 첫 반응; 주말 Brent 선물 ~$95.27 (정산가 아님) "
    "<a href='https://energyreader.io/brief/20363' target='_blank'>[293]</a>. 화면 Brent ~$90.84는 2월물 가격 — 1월물 정산 $95.44와 혼동 금지, 1월물은 11월 30일(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — Tasnim의 IRGC 해군 2척 기뢰 피격 주장 "
    "<a href='http://www.tasnimnews.ir/en/news/2026/11/29/3760978/two-tankers-explode-in-strait-of-hormuz' target='_blank'>[294]</a>·후티 5건 공격 주장·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습 보도 모두 미확인 주장 유지. "
    "Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사 — 분포 미표시로 검증 불가; 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지). "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 280개 → 285개. 주: 분포 합계 286개는 참조 285개보다 1개 많음 — 02:49 실행의 집계 오류로 보이며, 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>")

m['summary'] = rep(m['summary'],
    '평균 3.2 유지·중앙값 3.0 유지, 참조 271개 → 280개. 트리거 없음.</p>',
    '평균 3.2 유지·중앙값 3.0 유지, 참조 271개 → 280개. 트리거 없음.</p>\n' + SUM_PARA, name='json summary')

RMS_PARA = ("<p><strong>03:49 PST 재확인:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0934–1.0939 (정산가 아님). 스페인 투표 진행 중 — 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 오늘 13:00 GMT(PT 05:00) — 아직 미개최, 결정은 일요일 늦은 시각, 월요일 아시아 개장이 첫 반응. Tasnim/IRGC·후티 주장 미확인 유지. Sodrak 02:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.1 유지.</p>")
RMS_ANCHOR = ("<p><strong>02:49 PST 재확인 — Sodrak 새 리비전, 트리거 없음:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0947 (정산가 아님). 스페인 투표 진행 중 — 종료 20:00 CET(PT 11:00), 공식 결과 23:00 UTC 이후. "
    "OPEC+ 오늘 13:00 GMT(PT 05:00) 결정은 일요일 늦은 시각, 월요일 아시아 개장이 첫 반응. Sodrak 새 리비전 평균 5.0·47개 기사 — 분포 미표시로 검증 불가, 최종 통합 점수 3.7 → 4.1. "
    "화면 Brent ~$90.84는 2월물 가격 — 정산 $95.44와 혼동 금지.</p>")
m['recent_market_summary'] = rep(m['recent_market_summary'], RMS_ANCHOR, RMS_ANCHOR + '\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>03:49 PST 재확인 — Sodrak 변경 없음, 트리거 없음:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "주말 indicative 1.0934–1.0939 (Hyperliquid perp 1.0937·marketpandai 1.0939 — 정산가 아님) <a href='http://marketpandai.com/briefing/2026-12-04' target='_blank'>[297]</a>; 금 주말 indicative $3,668.50(+2.91%), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%, 1월 누적 50bp 65.5%; predictionmarketspicks 11월 29일 05:00 ET — Kalshi 25bp 93.5%·합계 95%, Polymarket 94.5%, 선물 내재 98.6% "
    "<a href='https://predictionmarketspicks.com/tools/fed-rate-tracker/december-2026?ref=narrativeflowintel.com' target='_blank'>[121]</a>), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%), 유로존 플래시 HICP 12-01 (컨센서스 3.9%; Nomura 3.7%·DB 3.8%·Pantheon 4.1% 전망). "
    "프랑스 새 결정 없음 — OAT-Bund 138bp 기준 유지 (Reuters 종가 기준 ~144bp·Ideal Investisseur 145.1bp는 측정 기준 차이). "
    "스페인 총선 투표 진행 중 — 종료 20:00 CET(PT 11:00), 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후; 새 결과 없음 "
    "<a href='https://www.democrata.es/en/general-elections-spain/they-open-the-polling-stations-for-29n-with-38-6-million-voters-called-to-vote-and-more-than-1-6-million-participating-for-the-first-time/' target='_blank'>[295]</a> "
    "<a href='https://particle.news/story/spaniards-vote-in-high-stakes-general-election-as-center-right-leads' target='_blank'>[296]</a>. "
    "OPEC+ 오늘 13:00 GMT(PT 05:00) 4개 회의 — 아직 미개최, 1분기 동결 원칙 합의 보도이나 공식 결정 아님; 결정은 일요일 늦은 시각, 월요일 아시아 개장이 첫 반응; 주말 Brent 선물 ~$95.27 (정산가 아님) "
    "<a href='https://energyreader.io/brief/20363' target='_blank'>[293]</a>. 화면 Brent ~$90.84는 2월물 가격 — 1월물 정산 $95.44와 혼동 금지, 1월물은 11월 30일(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — Tasnim의 IRGC 해군 2척 기뢰 피격 주장 "
    "<a href='http://www.tasnimnews.ir/en/news/2026/11/29/3760978/two-tankers-explode-in-strait-of-hormuz' target='_blank'>[294]</a>·후티 5건 공격 주장·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습 보도 모두 미확인 주장 유지. "
    "Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사 — 분포 미표시로 검증 불가; 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지). "
    "주: 분포 합계 286개는 참조 285개보다 1개 많음 — 02:49 집계 오류로 보이며 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.")
c['other_key_points'].append(OTHER_PT)

# down factor #12 (Hormuz) - append Tasnim direct report [294] + Ras Isa
assert c['eur_usd_down_factors'][12].startswith('<strong>호르무즈 미확인 주장 확산')
c['eur_usd_down_factors'][12] += (" Tasnim의 직접 보도도 같은 사건을 전하나 관영 매체 단일 출처로 미확인 주장 유지 "
    "<a href='http://www.tasnimnews.ir/en/news/2026/11/29/3760978/two-tankers-explode-in-strait-of-hormuz' target='_blank'>[294]</a>; "
    "사우디 주도 연합군의 Ras Isa 항구 대피 명령 및 공습 보도도 독립 확인 없어 미확인 주장 유지.")
# up factor #5 (Jan odds) - append predictionmarketspicks
assert c['eur_usd_up_factors'][5].startswith('<strong>1월 추가 인상 확률')
c['eur_usd_up_factors'][5] += (" predictionmarketspicks 11월 29일 05:00 ET 기준 12월 인상 확률은 Kalshi 25bp 93.5%·합계 95%, Polymarket 94.5%, 선물 내재 98.6% — CME 11월 27일 종가 98.4%와 같은 출처별 약 94–99% 범위 "
    "<a href='https://predictionmarketspicks.com/tools/fed-rate-tracker/december-2026?ref=narrativeflowintel.com' target='_blank'>[121]</a>.")
# Spain event - append 03:49 status
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>스페인 총선 투표'):
        assert e.endswith('출구조사 종료 직후·공식 결과 23:00 UTC(PT 15:00) 이후.'), e[-120:]
        c['major_economic_events'][i] = e + ' 03:49 PT 현재 투표 진행 중 — 새 결과 없음. 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후.'
        break
else:
    raise AssertionError('Spain event not found')

json.dump(d, open('eurusd-report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('JSON done: refs 285, avg 3.2, median 3.0')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-29 02:49 PST', '2026-11-29 03:49 PST', cnt=1, name='report ts')
h = rep(h, '평균 3.2 유지·중앙값 3.0 유지, 참조 271개 → 280개. 트리거 없음.</p>',
        '평균 3.2 유지·중앙값 3.0 유지, 참조 271개 → 280개. 트리거 없음.</p>\n' + SUM_PARA, name='html summary')
h = rep(h, old_dist,
        m['score_distribution'], name='html dist')
h = rep(h, '참조 기사 280개', '참조 기사 285개', name='html ref count')
# ref list items
anchor_292 = ("<li><a href='https://thenewswire.in/tanker-hits-mine-near-hormuz-houthis-claim-five-saudi-strikes/' target='_blank' rel='noopener'>[292] Tanker hits mine near Hormuz as Houthis claim five Saudi strikes (Saudi: 26 killed in suspected Houthi attacks since Sep 23 - claims unconfirmed)</a></li>")
assert anchor_292 in h, 'ref 292 li not found'
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h.replace(anchor_292, anchor_292 + '\n' + new_lis.rstrip('\n'), 1)
# Trading Implications card
h = rep(h, '최종 통합 점수 3.7 → 4.1.</li>',
        '최종 통합 점수 3.7 → 4.1.</li>\n' + RMS_PARA.replace('<p>', '<li>').replace('</p>', '</li>'), name='html RMS card')
# other-points card
h = rep(h, '(이전 3.7은 Sodrak 4.25 반영 시 마지막 확인값). 트리거 없음.</li>',
        '(이전 3.7은 Sodrak 4.25 반영 시 마지막 확인값). 트리거 없음.</li>\n<li>' + OTHER_PT + '</li>', name='html other card')
# down factor li (Hormuz)
h = rep(h, "<a href='https://thenewswire.in/tanker-hits-mine-near-hormuz-houthis-claim-five-saudi-strikes/' target='_blank'>[292]</a>.</li></ul></section>",
        "<a href='https://thenewswire.in/tanker-hits-mine-near-hormuz-houthis-claim-five-saudi-strikes/' target='_blank'>[292]</a>. Tasnim의 직접 보도도 같은 사건을 전하나 관영 매체 단일 출처로 미확인 주장 유지 <a href='http://www.tasnimnews.ir/en/news/2026/11/29/3760978/two-tankers-explode-in-strait-of-hormuz' target='_blank'>[294]</a>; 사우디 주도 연합군의 Ras Isa 항구 대피 명령 및 공습 보도도 독립 확인 없어 미확인 주장 유지.</li></ul></section>", name='html down factor')
# up factor li (Jan odds)
h = rep(h, "[59]</a></li>\n<li><strong>유로존 11월 HICP 상방 리스크",
        " predictionmarketspicks 11월 29일 05:00 ET 기준 12월 인상 확률은 Kalshi 25bp 93.5%·합계 95%, Polymarket 94.5%, 선물 내재 98.6% — CME 11월 27일 종가 98.4%와 같은 출처별 약 94–99% 범위 <a href='https://predictionmarketspicks.com/tools/fed-rate-tracker/december-2026?ref=narrativeflowintel.com' target='_blank'>[121]</a>.</li>\n<li><strong>유로존 11월 HICP 상방 리스크", name='html up factor')
# Spain event li
h = rep(h, '02:49 PT 현재 투표 진행 중 — 새 결과 없음. 투표 종료 20:00 CET(PT 11:00), 출구조사 종료 직후·공식 결과 23:00 UTC(PT 15:00) 이후.',
        '02:49 PT 현재 투표 진행 중 — 새 결과 없음. 투표 종료 20:00 CET(PT 11:00), 출구조사 종료 직후·공식 결과 23:00 UTC(PT 15:00) 이후. 03:49 PT 현재 투표 진행 중 — 새 결과 없음. 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후.', name='html Spain event')
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-29 02:49 PST', '2026-11-29 03:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 02:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 03:49 PST 확인)', name='index h2')
BRIEF = ("<li><strong>11/29 03:49 재확인 — 스페인 투표 진행 중·Sodrak 변경 없음, 트리거 없음</strong> — 금요일 종가·정산가 변경 없음. 주말, 새 정산 없음. EUR/USD 1.0935 (Finnhub 일봉도 1.0935 일치; 주말 indicative 1.0934–1.0939 — Hyperliquid perp 1.0937·marketpandai 1.0939, 정산가 아님). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 금 주말 indicative $3,668.50 (+2.91%), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%, 1월 누적 50bp 65.5%; predictionmarketspicks 11월 29일 05:00 ET — Kalshi 25bp 93.5%·합계 95%, Polymarket 94.5%, 선물 내재 98.6%); FOMC 블랙아웃 진행 중, NFP 12-04가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 확률 91–94.4% 유지 (OIS 94.4%); 유로존 플래시 HICP 12-01 10:00 UTC (컨센서스 3.9%; Nomura 3.7%·코어 2.4%·DB 3.8%·Pantheon 4.1% 전망). "
    "프랑스: 새 결정 없음 — S&P A+ 유지·전망 negative (2027년 적자 전망 5.3%, 국민의회 세입 부분 458대 0 부결, PLF 상원 표결 12-09); OAT-Bund 138bp 기준 유지 (Reuters 종가 기준 ~144bp는 측정 기준 차이). "
    "<strong>스페인 총선 투표 진행 중:</strong> 투표 종료 20:00 CET(PT 11:00), 내무부 투표율 발표 14:00·18:00 CET, 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후; 유권자 38,616,949명. 최종 여론조사 PP ~31–32%·PSOE ~27.8–31%·Vox ~17–19%, PP+Vox 187–190석 전망 — 참고 수준. "
    "OPEC+ 오늘 11/29(일) 13:00 GMT — 아직 미개최, 1분기 동결 원칙 합의 보도·공식 결정 아님; 결정은 일요일 늦은 시각, 월요일 아시아 개장이 첫 반응; 주말 Brent 선물 ~$95.27 (정산가 아님); Brent 1월물 11/30 만기 — 화면 2월물 가격(~$90.84)과 정산가($95.44) 혼동 금지. "
    "호르무즈 신규 독립 확인 사건 없음 — Tasnim(IRGC 해군) 유조선 2척 기뢰 피격 주장·후티 5건 공격 주장·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습 보도 모두 미확인 주장 유지. "
    "<strong>Sodrak 재확인 (03:50 PT) — 02:49와 동일 리비전, 변경 없음: 평균 5.0·중앙값 5.0·47개 기사, 최종 통합 점수 4.1 유지.</strong> 트리거 없음 — 브리프 미발행.</li>")
idx = rep(idx, '<h2>브리프 (최신순)</h2>\n<ul>\n', '<h2>브리프 (최신순)</h2>\n<ul>\n' + BRIEF + '\n', name='index brief insert')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
feed = rep(feed, 'Sun, 29 Nov 2026 10:49:00 GMT', 'Sun, 29 Nov 2026 11:49:00 GMT', cnt=2, name='feed dates')
NEW_DESC = ("EUR/USD 1.0935 (2026-11-27 금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉 종가도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주간 1.088–1.100 박스권). Brent 1월물 $95.44 (금요일 정산 기준, -1.2%, 주간 +3.1%, 11월 첫 주간 상승). WTI $83.08 (금요일 정산, -0.7%, 주간 -0.4%, 4주 연속 주간 하락 — WSJ). "
    "OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 일일 종가 기준; Boursorama/Reuters 종가 기준 약 144bp라는 별도 추정치는 측정 기준 차이; Finimize는 ~143bp로 보도). "
    "03:49 PST 재확인 — 스페인 투표 진행 중·Sodrak 변경 없음, 트리거 없음: 금요일 종가·정산가 변경 없음, 주말 새 정산 없음. EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 주말 indicative 1.0934–1.0939 — Hyperliquid perp 1.0937, weekendmarkets 11월 29일 06:35 ET; marketpandai 1.0939, 09:26 UTC — 정산가 아님). "
    "DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 금 주말 indicative $3,668.50 (+2.91%, marketpandai 09:26 UTC — 참고 수준), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%, 1월 누적 50bp 65.5%; predictionmarketspicks 11월 29일 05:00 ET — Kalshi 25bp 93.5%·합계 95%, Polymarket 94.5%, 선물 내재 98.6%; bbx·kucoin의 88–90%는 CME 종가와 충돌해 제외), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 17일 인상 확률 OIS 기준 94.4%, Reuters 설문 경제학자 71명 전원 25bp 인상 예상. 유로존 11월 플래시 HICP 12-01 10:00 UTC(11:00 CET) 발표 예정 (컨센서스 3.9%, 10월 4.0%; Nomura 3.7%·코어 2.4%·Deutsche Bank 3.8%·Pantheon 4.1% 전망). "
    "주간 피벗(11월 29일–12월 6일): 중심 1.09407·R1 1.10001·S1 1.08755. 프랑스·스페인 11월 플래시 HICP 둔화 — 프랑스 국가 CPI 2.9% y/y (조화 HICP 3.2%, 예상 3.6%·10월 3.7%), 스페인 4.1% (예상 4.7%·10월 4.9%) — 유로 하락 요인으로 분류. "
    "프랑스 새 결정 없음 — S&P 결정은 A+ 유지·전망 negative (강등 아님), 2027년 적자 전망 5.3%(정부 목표 5% 미달); 국민의회 11월 4일 세입 부분 458대 0 부결; PLF 상원 표결 12-09, 의회 헌법 기한 12-17. "
    "OAT-Bund 금요일 종가 138bp (BdF/Bundesbank 일일 종가 기준; Reuters 종가 기준 약 144bp·Ideal Investisseur 145.1bp는 측정 기준 차이). "
    "<strong>스페인 총선 투표 진행 중:</strong> 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00), 내무부 투표율 발표 14:00·18:00 CET, 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후; 유권자 38,616,949명(해외 2,663,407명 포함), 첫 투표 160만 명 이상. 최종 여론조사(11월 23일) PP ~31–32%·PSOE ~27.8–31%·Vox ~17–19%, PP+Vox 187–190석 전망 — 참고 수준이며, PP 128석·PSOE 116석·Vox 61석 수치는 투표 전 전망이지 개표 결과가 아님. 투표율 전망 74–80%(40년 만의 최고 수준 관측). "
    "OPEC+ 오늘(11월 29일) 13:00 GMT 4개 회의 — 아직 미개최, Reuters 소식통 3곳 기준 2027년 1분기 목표 동결에 원칙 합의 보도, 공식 결정 아님; 이라크가 정식 상향 요구, 용량 감사 미해결 (이라크 4.9 vs 5.2mb/d); 결정은 일요일 늦은 시각, 월요일 아시아 개장이 첫 반응. 금요일 정산 Brent $95.44 (-1.2%, 주간 +3.1%, 11월 첫 주간 상승), WTI $83.08 (-0.7%). 주말 Brent 선물 ~$95.27 (energyreader, 11월 29일 09:45 UTC 스냅샷 — 정산가 아님). 화면에 보이는 Brent ~$90.84는 2월물 가격으로, 1월물 정산 $95.44와 혼동 금지 — 1월물은 11-30(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — Tasnim(IRGC 해군) 11월 29일 유조선 2척 기뢰 피격 주장(1척 200만 배럴 이상 적재, Khasab 북쪽)은 단일 출처·관영 매체로 미확인 주장 유지; Artesh 11월 28일 23:00 기뢰 피격 주장은 [230]과 동일 사건 (선박명·국적·사상자 미공개 — 미확인 주장 유지); 후티의 사우디 인프라 5건 공격 주장·사우디 26명 사망 집계·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습·후티 Jeddah 항구 위협 보도도 독립 확인 없어 미확인 주장 유지; CENTCOM은 유조선 탈환·링컨함 피격 주장을 날조로 일축; CENTCOM은 11월 26일 Pacific Archer 추진 동력을 무력화했고 봉쇄 단속으로 158척을 전환·6척을 무력화. RegionAlert — IMO 기준 300척·6,000명 지연, 유조선 일일 통과 8–15척(평시 35–40척). JMIC 집계 11월 1일 이후 호르무즈 유조선 17척 피격. "
    "<strong>Sodrak 재확인 (03:50 PT, 크롤 2026-11-29 11:49 UTC) — 02:49와 동일 리비전, 변경 없음: 평균 5.0·중앙값 5.0·범위 0–10·47개 기사, 점수 분포 본문 미표시로 평균 검증 불가 상태 유지, 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지.</strong>\n"
    "10월 PCE 헤드라인 3.8% y/y, 코어 3.3% y/y. 다음 촉매: OPEC+ 2026-11-29, 독일 CPI 11-30, 유로존 플래시 HICP 12-01, 미국 NFP 12-04, Fed 12-09, ECB 12-17, 11월 PCE 12-23. 장중 가격과 정산 가격은 구분해 표기합니다.")
NEW_DESC = NEW_DESC.replace('&', '&amp;')
assert NEW_DESC.count('<strong>') == NEW_DESC.count('</strong>') == 2
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '02:49 PST 재확인' in old_inner, 'snapshot desc anchor missing'
feed = feed[:di+len('<description>')] + NEW_DESC + feed[dj:]
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-29 02:49 PST', '2026-11-29 03:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '최근 재확인:</strong> 2026-11-29 02:49–02:50 PT — Sodrak 새 리비전 확인 (평균 5.0·47개 기사), 최종 통합 점수 3.7 → 4.1 (자세한 기록은 맨 아래 변경 로그)',
    '최근 재확인:</strong> 2026-11-29 03:49–03:50 PT — Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사) (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
old_cell = ("기사 280개 (02:49 갱신: marketradar DXY 22개월 고점·khodakhah 주간 마감·trade2spike OPEC+ 회의·webull Fed 블랙아웃·discernmentai CME 98.6%·cointelegraph Brooks 반론·xinhua Artesh 주장·newsinisrael IRGC 2척 주장·thenewswire 후티 5건 주장 9개 추가; "
    "tradersangle 일일 마감·financefeeds $96.30·europesays HICP 프리뷰·oanda ECB 의사록·vision-market 프랑스 주간 랩·finimize 유로존 국채는 이미 참조라 제외; dailyvoa epaper판은 기존 [178]과 동일 기사라 제외)")
new_cell = ("기사 285개 (03:49 갱신: energyreader 주말 유가·Tasnim IRGC 2척 주장·democrata 개표 안내·particle 스페인 투표·marketpandai 주말 브리핑 5개 추가; "
    "marketradar DXY·predictionmarketspicks Fed·trade2spike OPEC+·thenewswire 후티 5건·europesays 스페인 투표일·europesays 프랑스 S&P 6개는 이미 참조라 제외; "
    "주: 분포 합계 286개는 참조 285개보다 1개 많음 — 02:49 집계 오류로 보이며 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
cmp_ = rep(cmp_, old_cell, new_cell, name='compare A cell')
LOG = ('<div class="alert"><strong>03:49 PST 재확인 (2026-11-29, 크롤 11:49 UTC):</strong> Sodrak browser.open 첫 시도 성공, 02:49 리비전과 동일 — 변경 없음 (평균 5.0·중앙값 5.0·범위 0–10·47개 기사). '
    '점수 분포 본문 미표시로 평균 검증 불가 상태 유지. 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지.</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
# layout guard: no log box between hero and the comparison table
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
