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
assert len(refs) == 285 and refs[-1]['reference_id'] == 297, (len(refs), refs[-1]['reference_id'])
urls = {r['url'] for r in refs}
new_refs = [
    (298, 'OPEC+ set to keep oil output unchanged as US-Iran war and capacity rifts persist (BusinessWorld/Reuters)',
     'https://bworldonline.com/world/2026/11/29/797331/opec-set-to-keep-oil-output-unchanged-as-us-iran-war-and-capacity-rifts-persist/', 3),
    (299, 'OPEC Plus Agrees in Principle to Hold Oil Output Quotas Steady Through Early 2027 (QNC News)',
     'https://qncnews.com/2026/11/29/opec-plus-agrees-in-principle-to-hold-oil-output-quotas-steady-through-early-2027/', 3),
    (300, 'OPEC+ agrees in principle to keep oil quotas unchanged in Q1 2027 - Bloomberg (Finwire)',
     'https://finwire.io/news/economy-news/opec-agrees-in-principle-to-keep-oil-quotas-unchanged-in-q1-2027-bloomberg', 3),
    (301, 'Oil Tanker Fire Near Strait of Hormuz, Iran Cites Violations (The World Opinion)',
     'https://theworldopinion.com/world/oil-tanker-fire-strait-of-hormuz-iran-navy', 2),
    (302, 'Two tankers hit naval mines in Strait of Hormuz, Tasnim (Devdiscourse)',
     'https://www.devdiscourse.com/article/international/4013585-two-tankers-hit-naval-mines-in-strait-of-hormuz-tasnim', 2),
    (303, 'Europe macro week: French inflation 2.9%, EUR/USD 1.0940 (UCapital)',
     'https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc', 3),
    (304, 'Weekly Macroeconomic Highlights November 23-November 27, 2026 (Gerchik & Co)',
     'http://gerchik-trade.com/en/analytics/fundamental-analysis/weekly-macroeconomic-highlights-november-23-november-27-2026', 3),
    (305, 'Spain Election: Voting Begins as Housing Costs Dominate (The Globuzz)',
     'https://theglobuzz.com/2026/11/29/spain-election-housing-costs-far-right-november-2026/', 3),
    (306, 'Spain election: All 61,033 teams ready (Mallorca.com)',
     'https://www.mallorca.com/en/magazin/news/general-election-spain--03-35', 3),
    (307, "Spain Votes in Snap Election That Could End Sanchez's Eight-Year Rule (Info Pulse Today)",
     'https://infopulsetoday.com/spain-votes-in-snap-election-that-could-end-sanchezs-eight-year-rule/', 3),
    (308, 'Fed December Rate Hike Odds Near-Certain — CME 98.1% for Dec 9 (Techyam)',
     'https://techyam.com/fed-december-rate-hike-odds-near-certain/', 3),
    (309, 'France: S&P shifts outlook to negative; A+ rating affirmed (AppiSToS)',
     'https://www.appistos.gr/en/gallia-sp-arnitikes-prooptikes-a-plus-27-noemvriou-2026.html', 3),
    (310, "S&P Keeps France at A+ but Lowers Outlook to Negative (Particle)",
     'https://particle.news/story/sp-keeps-france-at-a-but-lowers-outlook-to-negative', 3),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 298

# distribution: 2:29->32, 3:197->207, 4:44, 5:9, 6:5, 7:2 (sum 299 vs refs 298 - +1 carryover)
# score sum 914+37=951; 951/299=3.18 -> avg 3.2; median 3.0 (150th of 299 is 3)
old_dist = m['score_distribution']
assert '2점: 29개, 3점: 197개, 4점: 44개, 5점: 9개, 6점: 5개, 7점: 2개' in old_dist
m['score_distribution'] = ('분석된 기사 수: 298개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 32개, 3점: 207개, 4점: 44개, 5점: 9개, 6점: 5개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '04:49 갱신에서 bworldonline·qncnews·finwire OPEC+ 원칙 합의 3개, theworldopinion 어선 드론 타격 주장·devdiscourse Tasnim 확산 2개, ucapital·gerchik 주간 매크로 2개, theglobuzz·mallorca·infopulsetoday 스페인 투표 3개, techyam Fed 98.1%·appistos·particle 프랑스 S&P 3개 등 13개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 '
    '(chinaview Xinhua Artesh·thestreet Fed·fool Fed·qncnews 프랑스 S&P·vision-market 프랑스 주간 랩은 이미 참조 기사라 제외; '
    '주: 분포 합계는 299개로 참조 298개보다 1개 많음 — 02:49 실행의 집계 오류 이월이며 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가, 평균·중앙값에는 영향 없음)')
m['average_score'] = 3.2
m['median_score'] = 3.0

SUM_PARA = ("<p><strong>04:49 PST 갱신:</strong> 금요일 종가·정산가 변경 없음, 주말 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주말 indicative 1.0933–1.0940 — economies.com 1.0933(11월 29일 10:30 UTC), weekendmarkets 1.0934(06:35 ET), Hyperliquid perp 1.0937, marketpandai 1.0939(09:26 UTC), ucapital 1.0940 — 정산가 아님 "
    "<a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 금 주말 indicative $3,668.50(+2.91%), VIX 23.8 — 03:49와 같은 참고값, 새 판독 없음. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; techyam 기준 CME 98.1% <a href='https://techyam.com/fed-december-rate-hike-odds-near-certain/' target='_blank'>[308]</a>, Kurums ~99%, TheStreet 97–98% — Fool의 100% 표기는 11월 10일 트윗 인용으로 새 CME 판독이 아니라 범위 유지). ECB 12월 인상 91–94.4% (OIS 94.4%), 유로존 플래시 HICP 12-01 (컨센서스 3.9%). "
    "스페인 총선 투표 진행 중 — 첫 투표율 발표 14:30 CET(PT 05:30) 예정, 새 결과 없음 "
    "<a href='https://theglobuzz.com/2026/11/29/spain-election-housing-costs-far-right-november-2026/' target='_blank'>[305]</a> "
    "<a href='https://www.mallorca.com/en/magazin/news/general-election-spain--03-35' target='_blank'>[306]</a> "
    "<a href='https://infopulsetoday.com/spain-votes-in-snap-election-that-could-end-sanchezs-eight-year-rule/' target='_blank'>[307]</a>. "
    "OPEC+ 오늘 13:00 GMT(PT 05:00) 화상 회의 개시 — Bloomberg·Reuters 보도 기준 2027년 1분기 목표 동결에 원칙 합의, 공식 승인은 회의 후 예정, 결정은 일요일 늦은 시각 "
    "<a href='https://bworldonline.com/world/2026/11/29/797331/opec-set-to-keep-oil-output-unchanged-as-us-iran-war-and-capacity-rifts-persist/' target='_blank'>[298]</a> "
    "<a href='https://qncnews.com/2026/11/29/opec-plus-agrees-in-principle-to-hold-oil-output-quotas-steady-through-early-2027/' target='_blank'>[299]</a> "
    "<a href='https://finwire.io/news/economy-news/opec-agrees-in-principle-to-keep-oil-quotas-unchanged-in-q1-2027-bloomberg' target='_blank'>[300]</a>. "
    "Reuters 11월 29일 보도는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술 — 종전 '미확인 주장' 표기를 Reuters 보도 수준으로 변경. "
    "호르무즈 신규 독립 확인 사건 없음 — 이란군이 미군 드론이 11월 29일 03:30(현지시간) Sirik 인근 어선을 타격했다고 주장 "
    "<a href='https://theworldopinion.com/world/oil-tanker-fire-strait-of-hormuz-iran-navy' target='_blank'>[301]</a>·Tasnim IRGC 2척 기뢰 피격 주장의 확산 "
    "<a href='https://www.devdiscourse.com/article/international/4013585-two-tankers-hit-naval-mines-in-strait-of-hormuz-tasnim' target='_blank'>[302]</a> 모두 미확인 주장 유지; Artesh 주장은 [230]과 동일 사건. "
    "Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사 — 분포 미표시로 검증 불가; 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지). "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 285개 → 298개. 주: 분포 합계 299개는 참조 298개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>")

m['summary'] = rep(m['summary'],
    '평균 3.2 유지·중앙값 3.0 유지, 참조 280개 → 285개. 주: 분포 합계 286개는 참조 285개보다 1개 많음 — 02:49 실행의 집계 오류로 보이며, 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>',
    '평균 3.2 유지·중앙값 3.0 유지, 참조 280개 → 285개. 주: 분포 합계 286개는 참조 285개보다 1개 많음 — 02:49 실행의 집계 오류로 보이며, 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>\n' + SUM_PARA, name='json summary')

RMS_PARA = ("<p><strong>04:49 PST 재확인:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0933–1.0940 (정산가 아님). 스페인 투표 진행 중 — 첫 투표율 발표 14:30 CET(PT 05:30) 예정. "
    "OPEC+ 오늘 13:00 GMT(PT 05:00) 화상 회의 개시 — 원칙 합의 보도, 공식 승인은 회의 후. 이란군 어선 드론 타격 주장·Tasnim 확산 모두 미확인 유지. Sodrak 02:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.1 유지.</p>")
RMS_ANCHOR = ("<p><strong>03:49 PST 재확인:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0934–1.0939 (정산가 아님). 스페인 투표 진행 중 — 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 오늘 13:00 GMT(PT 05:00) — 아직 미개최, 결정은 일요일 늦은 시각, 월요일 아시아 개장이 첫 반응. Tasnim/IRGC·후티 주장 미확인 유지. Sodrak 02:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.1 유지.</p>")
m['recent_market_summary'] = rep(m['recent_market_summary'], RMS_ANCHOR, RMS_ANCHOR + '\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>04:49 PST 재확인 — Sodrak 변경 없음, 트리거 없음:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "주말 indicative 1.0933–1.0940 (economies.com 1.0933·weekendmarkets 1.0934·Hyperliquid perp 1.0937·marketpandai 1.0939·ucapital 1.0940 — 정산가 아님) <a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>; 금 주말 indicative $3,668.50(+2.91%), VIX 23.8 — 03:49와 같은 참고값. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; techyam 98.1% <a href='https://techyam.com/fed-december-rate-hike-odds-near-certain/' target='_blank'>[308]</a>, Kurums ~99%, TheStreet 97–98%), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%), 유로존 플래시 HICP 12-01 (컨센서스 3.9%). "
    "프랑스 새 결정 없음 — S&P A+ 유지·전망 negative <a href='https://www.appistos.gr/en/gallia-sp-arnitikes-prooptikes-a-plus-27-noemvriou-2026.html' target='_blank'>[309]</a> <a href='https://particle.news/story/sp-keeps-france-at-a-but-lowers-outlook-to-negative' target='_blank'>[310]</a>; OAT-Bund 138bp 기준 유지 (Reuters 종가 기준 OAT 4.6992%·Bund 3.2642% ≈143.5bp, Ideal Investisseur 145.1bp는 측정 기준 차이). "
    "스페인 총선 투표 진행 중 — 첫 투표율 발표 14:30 CET(PT 05:30) 예정, 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후; 새 결과 없음 "
    "<a href='https://theglobuzz.com/2026/11/29/spain-election-housing-costs-far-right-november-2026/' target='_blank'>[305]</a> "
    "<a href='https://www.mallorca.com/en/magazin/news/general-election-spain--03-35' target='_blank'>[306]</a> "
    "<a href='https://infopulsetoday.com/spain-votes-in-snap-election-that-could-end-sanchezs-eight-year-rule/' target='_blank'>[307]</a>. "
    "OPEC+ 오늘 13:00 GMT(PT 05:00) 화상 회의 개시 — Bloomberg·Reuters 보도 기준 2027년 1분기 목표 동결에 원칙 합의, 공식 승인은 회의 후 예정 "
    "<a href='https://bworldonline.com/world/2026/11/29/797331/opec-set-to-keep-oil-output-unchanged-as-us-iran-war-and-capacity-rifts-persist/' target='_blank'>[298]</a> "
    "<a href='https://qncnews.com/2026/11/29/opec-plus-agrees-in-principle-to-hold-oil-output-quotas-steady-through-early-2027/' target='_blank'>[299]</a>; "
    "Reuters 11월 29일 보도는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술 — 종전 '미확인 주장' 표기를 Reuters 보도 수준으로 변경; 이라크 4.9 vs 6.0mb/d 분쟁·용량 감사 미해결. "
    "호르무즈 신규 독립 확인 사건 없음 — 이란군의 미군 드론 어선 타격 주장 "
    "<a href='https://theworldopinion.com/world/oil-tanker-fire-strait-of-hormuz-iran-navy' target='_blank'>[301]</a>·Tasnim IRGC 2척 주장의 확산 "
    "<a href='https://www.devdiscourse.com/article/international/4013585-two-tankers-hit-naval-mines-in-strait-of-hormuz-tasnim' target='_blank'>[302]</a> 모두 미확인 주장 유지; Artesh 주장은 [230]과 동일 사건. "
    "Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사 — 분포 미표시로 검증 불가; 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지). "
    "주: 분포 합계 299개는 참조 298개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.")
c['other_key_points'].append(OTHER_PT)

# down factor #12 (Hormuz) - append fishing-boat claim [301] + Tasnim spread [302]
assert c['eur_usd_down_factors'][12].startswith('<strong>호르무즈 미확인 주장 확산')
c['eur_usd_down_factors'][12] += (" 이란군이 11월 29일 03:30(현지시간) 미군 드론이 Sirik 인근 어선(3명 탑승)을 타격했다고 주장하나 독립 확인 없어 미확인 주장 유지 "
    "<a href='https://theworldopinion.com/world/oil-tanker-fire-strait-of-hormuz-iran-navy' target='_blank'>[301]</a>; "
    "Tasnim IRGC 2척 기뢰 피격 주장은 Devdiscourse 등에서도 확산되나 같은 사건의 재보도로 미확인 주장 유지 "
    "<a href='https://www.devdiscourse.com/article/international/4013585-two-tankers-hit-naval-mines-in-strait-of-hormuz-tasnim' target='_blank'>[302]</a>.")
# up factor #5 (Jan odds) - append techyam 98.1% / Kurums ~99% / TheStreet 97-98%
assert c['eur_usd_up_factors'][5].startswith('<strong>1월 추가 인상 확률')
c['eur_usd_up_factors'][5] += (" techyam 기준 CME 12월 9일 25bp 인상 확률 98.1% "
    "<a href='https://techyam.com/fed-december-rate-hike-odds-near-certain/' target='_blank'>[308]</a>, Kurums ~99%, TheStreet 97–98% — 출처별 약 94–99% 범위 유지 (Fool의 100% 표기는 11월 10일 트윗 인용으로 새 CME 판독이 아님).")
# Spain event - append 04:49 status
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>스페인 총선 투표'):
        assert e.endswith('03:49 PT 현재 투표 진행 중 — 새 결과 없음. 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후.'), e[-120:]
        c['major_economic_events'][i] = e + ' 04:49 PT 현재 투표 진행 중 — 첫 투표율 발표 14:30 CET(PT 05:30) 예정, 새 결과 없음. 투표소 61,033개 팀 10:28까지 준비 완료, 유권자 38,728,356명(해외 270만 명 포함).'
        break
else:
    raise AssertionError('Spain event not found')
# OPEC event - UAE status change + 04:49 status
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>OPEC+ 전체 회의'):
        assert 'UAE 탈퇴설은 다른 출처에서 확인되지 않아 미확인 주장으로 표기합니다.' in e
        e = e.replace('일부 매체가 언급한 UAE 탈퇴설은 다른 출처에서 확인되지 않아 미확인 주장으로 표기합니다.',
                      'Reuters 11월 29일 보도는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술합니다 — 종전 \'미확인 주장\' 표기를 Reuters 보도 수준으로 변경합니다.')
        assert e.endswith("(현행 목표 431만 b/d) <a href='https://unbiasedheadlines.com/article/brent-ends-week-near-95-as-opec-is-set-to-hold-q1-targets-and-iraq-presses' target='_blank'>[128]</a>"), e[-120:]
        c['major_economic_events'][i] = e + (' 04:49 PT 현재 — Bloomberg(대의원 2명)·Reuters 소식통 기준 2027년 1분기 목표 동결에 원칙 합의 보도, 공식 승인은 오늘 13:00 GMT(PT 05:00) 시작되는 화상 회의에서 예정; '
            '이라크는 4.9mb/d 감사치를 거부하고 600만 b/d 인정을 요구(현행 목표 443.1만 b/d), Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상 '
            "<a href='https://bworldonline.com/world/2026/11/29/797331/opec-set-to-keep-oil-output-unchanged-as-us-iran-war-and-capacity-rifts-persist/' target='_blank'>[298]</a> "
            "<a href='https://finwire.io/news/economy-news/opec-agrees-in-principle-to-keep-oil-quotas-unchanged-in-q1-2027-bloomberg' target='_blank'>[300]</a>.")
        break
else:
    raise AssertionError('OPEC event not found')

json.dump(d, open('eurusd-report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('JSON done: refs 298, avg 3.2, median 3.0')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-29 03:49 PST', '2026-11-29 04:49 PST', cnt=1, name='report ts')
h = rep(h, '평균 3.2 유지·중앙값 3.0 유지, 참조 280개 → 285개. 주: 분포 합계 286개는 참조 285개보다 1개 많음 — 02:49 실행의 집계 오류로 보이며, 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>',
        '평균 3.2 유지·중앙값 3.0 유지, 참조 280개 → 285개. 주: 분포 합계 286개는 참조 285개보다 1개 많음 — 02:49 실행의 집계 오류로 보이며, 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</p>\n' + SUM_PARA, name='html summary')
h = rep(h, old_dist, m['score_distribution'], name='html dist')
h = rep(h, '참조 기사 285개', '참조 기사 298개', name='html ref count')
# ref list items
anchor_297 = ("<li><a href='http://marketpandai.com/briefing/2026-12-04' target='_blank' rel='noopener'>[297] Friday 4 Dec: US jobs in focus (MarketPandaI)</a></li>")
assert anchor_297 in h, 'ref 297 li not found'
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h.replace(anchor_297, anchor_297 + '\n' + new_lis.rstrip('\n'), 1)
# Trading Implications card
h = rep(h, 'Sodrak 02:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.1 유지.</li>',
        'Sodrak 02:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.1 유지.</li>\n' + RMS_PARA.replace('<p>', '<li>').replace('</p>', '</li>'), name='html RMS card')
# other-points card
h = rep(h, '주: 분포 합계 286개는 참조 285개보다 1개 많음 — 02:49 집계 오류로 보이며 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</li>',
        '주: 분포 합계 286개는 참조 285개보다 1개 많음 — 02:49 집계 오류로 보이며 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.</li>\n<li>' + OTHER_PT + '</li>', name='html other card')
# down factor li (Hormuz)
h = rep(h, 'Ras Isa 항구 대피 명령 및 공습 보도도 독립 확인 없어 미확인 주장 유지.</li></ul></section>',
        'Ras Isa 항구 대피 명령 및 공습 보도도 독립 확인 없어 미확인 주장 유지. 이란군이 11월 29일 03:30(현지시간) 미군 드론이 Sirik 인근 어선(3명 탑승)을 타격했다고 주장하나 독립 확인 없어 미확인 주장 유지 '
        "<a href='https://theworldopinion.com/world/oil-tanker-fire-strait-of-hormuz-iran-navy' target='_blank'>[301]</a>; "
        'Tasnim IRGC 2척 기뢰 피격 주장은 Devdiscourse 등에서도 확산되나 같은 사건의 재보도로 미확인 주장 유지 '
        "<a href='https://www.devdiscourse.com/article/international/4013585-two-tankers-hit-naval-mines-in-strait-of-hormuz-tasnim' target='_blank'>[302]</a>.</li></ul></section>", name='html down factor')
# up factor li (Jan odds)
h = rep(h, "[121]</a>.</li>\n<li><strong>유로존 11월 HICP 상방 리스크",
        " techyam 기준 CME 12월 9일 25bp 인상 확률 98.1% <a href='https://techyam.com/fed-december-rate-hike-odds-near-certain/' target='_blank'>[308]</a>, Kurums ~99%, TheStreet 97–98% — 출처별 약 94–99% 범위 유지 (Fool의 100% 표기는 11월 10일 트윗 인용으로 새 CME 판독이 아님).</li>\n<li><strong>유로존 11월 HICP 상방 리스크", name='html up factor')
# Spain event li
h = rep(h, '03:49 PT 현재 투표 진행 중 — 새 결과 없음. 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후.',
        '03:49 PT 현재 투표 진행 중 — 새 결과 없음. 잠정 결과 21:00 CET(PT 12:00)부터·공식 결과 23:00 UTC(PT 15:00) 이후. 04:49 PT 현재 투표 진행 중 — 첫 투표율 발표 14:30 CET(PT 05:30) 예정, 새 결과 없음. 투표소 61,033개 팀 10:28까지 준비 완료, 유권자 38,728,356명(해외 270만 명 포함).', name='html Spain event')
# OPEC event li - UAE status + 04:49 status
h = rep(h, '일부 매체가 언급한 UAE 탈퇴설은 다른 출처에서 확인되지 않아 미확인 주장으로 표기합니다.',
        "Reuters 11월 29일 보도는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술합니다 — 종전 '미확인 주장' 표기를 Reuters 보도 수준으로 변경합니다.", name='html OPEC UAE')
h = rep(h, "(현행 목표 431만 b/d) <a href='https://unbiasedheadlines.com/article/brent-ends-week-near-95-as-opec-is-set-to-hold-q1-targets-and-iraq-presses' target='_blank'>[128]</a>",
        "(현행 목표 431만 b/d) <a href='https://unbiasedheadlines.com/article/brent-ends-week-near-95-as-opec-is-set-to-hold-q1-targets-and-iraq-presses' target='_blank'>[128]</a>"
        " 04:49 PT 현재 — Bloomberg(대의원 2명)·Reuters 소식통 기준 2027년 1분기 목표 동결에 원칙 합의 보도, 공식 승인은 오늘 13:00 GMT(PT 05:00) 시작되는 화상 회의에서 예정; "
        "이라크는 4.9mb/d 감사치를 거부하고 600만 b/d 인정을 요구(현행 목표 443.1만 b/d), Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상 "
        "<a href='https://bworldonline.com/world/2026/11/29/797331/opec-set-to-keep-oil-output-unchanged-as-us-iran-war-and-capacity-rifts-persist/' target='_blank'>[298]</a> "
        "<a href='https://finwire.io/news/economy-news/opec-agrees-in-principle-to-keep-oil-quotas-unchanged-in-q1-2027-bloomberg' target='_blank'>[300]</a>.", name='html OPEC status')
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-29 03:49 PST', '2026-11-29 04:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 03:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 04:49 PST 확인)', name='index h2')
BRIEF = ("<li><strong>11/29 04:49 재확인 — 스페인 투표 진행 중·OPEC+ 개회 임박·Sodrak 변경 없음, 트리거 없음</strong> — 금요일 종가·정산가 변경 없음. 주말, 새 정산 없음. EUR/USD 1.0935 (Finnhub 일봉도 1.0935 일치; 주말 indicative 1.0933–1.0940 — economies.com 1.0933·weekendmarkets 1.0934·Hyperliquid perp 1.0937·marketpandai 1.0939·ucapital 1.0940, 정산가 아님). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 금 주말 indicative $3,668.50 (+2.91%), VIX 23.8 — 03:49와 같은 참고값. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; techyam 98.1%, Kurums ~99%, TheStreet 97–98% — Fool 100%는 11월 10일 트윗 인용이라 범위 유지); FOMC 블랙아웃 진행 중, NFP 12-04가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 확률 91–94.4% 유지 (OIS 94.4%); 유로존 플래시 HICP 12-01 10:00 UTC (컨센서스 3.9%). "
    "프랑스: 새 결정 없음 — S&P A+ 유지·전망 negative; OAT-Bund 138bp 기준 유지 (Reuters 종가 기준 OAT 4.6992%·Bund 3.2642% ≈143.5bp, Ideal Investisseur 145.1bp는 측정 기준 차이). "
    "<strong>스페인 총선 투표 진행 중:</strong> 첫 투표율 발표 14:30 CET(PT 05:30) 예정; 투표 종료 20:00 CET(PT 11:00), 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후; 유권자 38,728,356명, 투표소 61,033개 팀 준비 완료. 최종 여론조사 PP ~31–32%·PSOE ~27.8–31%·Vox ~17–19% — 참고 수준. "
    "OPEC+ 오늘 11/29(일) 13:00 GMT(PT 05:00) 화상 회의 개시 — Bloomberg·Reuters 보도 기준 2027년 1분기 목표 동결에 원칙 합의, 공식 승인은 회의 후 예정; Reuters는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술 (종전 미확인 주장 표기 변경); 이라크 4.9 vs 6.0mb/d 분쟁. 주말 Brent 선물 ~$95.27 (정산가 아님); Brent 1월물 11/30 만기 — 화면 2월물 가격(~$90.84)과 정산가($95.44) 혼동 금지. "
    "호르무즈 신규 독립 확인 사건 없음 — 이란군 미군 드론 어선 타격 주장(11월 29일 03:30, Sirik 인근, 3명 탑승)·Tasnim IRGC 2척 주장 확산 모두 미확인 주장 유지; Artesh 주장은 [230]과 동일 사건. "
    "<strong>Sodrak 재확인 (04:51 PT, 크롤 2026-11-29 12:51 UTC) — 02:49와 동일 리비전, 변경 없음: 평균 5.0·중앙값 5.0·47개 기사, 최종 통합 점수 4.1 유지.</strong> 트리거 없음 — 브리프 미발행.</li>")
idx = rep(idx, '<h2>브리프 (최신순)</h2>\n<ul>\n', '<h2>브리프 (최신순)</h2>\n<ul>\n' + BRIEF + '\n', name='index brief insert')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
feed = rep(feed, 'Sun, 29 Nov 2026 11:49:00 GMT', 'Sun, 29 Nov 2026 12:49:00 GMT', cnt=2, name='feed dates')
NEW_DESC = ("EUR/USD 1.0935 (2026-11-27 금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉 종가도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주간 1.088–1.100 박스권). Brent 1월물 $95.44 (금요일 정산 기준, -1.2%, 주간 +3.1%, 11월 첫 주간 상승). WTI $83.08 (금요일 정산, -0.7%, 주간 -0.4%, 4주 연속 주간 하락 — WSJ). "
    "OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 일일 종가 기준; Boursorama/Reuters 종가 기준 약 144bp라는 별도 추정치는 측정 기준 차이; Finimize는 ~143bp로 보도). "
    "04:49 PST 재확인 — 스페인 투표 진행 중·OPEC+ 개회 임박·Sodrak 변경 없음, 트리거 없음: 금요일 종가·정산가 변경 없음, 주말 새 정산 없음. EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 주말 indicative 1.0933–1.0940 — economies.com 1.0933(11월 29일 10:30 UTC), weekendmarkets 1.0934(06:35 ET), Hyperliquid perp 1.0937, marketpandai 1.0939(09:26 UTC), ucapital 1.0940 — 정산가 아님). "
    "DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53). 금 주말 indicative $3,668.50 (+2.91%, marketpandai 09:26 UTC — 참고 수준), VIX 23.8 — 03:49와 같은 참고값, 새 판독 없음. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%, 1월 누적 50bp 65.5%; techyam 기준 CME 98.1%, Kurums ~99%, TheStreet 97–98% — Fool의 100% 표기는 11월 10일 트윗 인용으로 새 CME 판독이 아니라 범위 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 17일 인상 확률 OIS 기준 94.4%, Reuters 설문 경제학자 71명 전원 25bp 인상 예상. 유로존 11월 플래시 HICP 12-01 10:00 UTC(11:00 CET) 발표 예정 (컨센서스 3.9%, 10월 4.0%; Nomura 3.7%·코어 2.4%·Deutsche Bank 3.8%·Pantheon 4.1% 전망). "
    "주간 피벗(11월 29일–12월 6일): 중심 1.09407·R1 1.10001·S1 1.08755. 프랑스·스페인 11월 플래시 HICP 둔화 — 프랑스 국가 CPI 2.9% y/y (조화 HICP 3.2%, 예상 3.6%·10월 3.7%), 스페인 4.1% (예상 4.7%·10월 4.9%) — 유로 하락 요인으로 분류. "
    "프랑스 새 결정 없음 — S&P 결정은 A+ 유지·전망 negative (강등 아님), 2027년 적자 전망 5.3%(정부 목표 5% 미달); 국민의회 11월 4일 세입 부분 458대 0 부결; PLF 상원 표결 12-09, 의회 헌법 기한 12-17. "
    "OAT-Bund 금요일 종가 138bp (BdF/Bundesbank 일일 종가 기준; Reuters 종가 기준 OAT 4.6992%·Bund 3.2642% ≈143.5bp, Ideal Investisseur 145.1bp는 측정 기준 차이). "
    "<strong>스페인 총선 투표 진행 중:</strong> 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00), 첫 투표율 발표 14:30 CET(PT 05:30) 예정, 잠정 결과 21:00 CET(PT 12:00)부터, 공식 결과 23:00 UTC(PT 15:00) 이후; 유권자 38,728,356명(해외 270만 명 포함), 투표소 61,033개 팀 10:28까지 준비 완료. 최종 여론조사(11월 23일) PP ~31–32%·PSOE ~27.8–31%·Vox ~17–19%, PP+Vox 187–190석 전망 — 참고 수준이며, Euronews의 4개 여론조사 분석(11월 22일)은 PP 127–133석·PSOE 98–119석·Vox 63–80석으로 전망 — 모두 투표 전 전망이지 개표 결과가 아님. 투표율 전망 74–80%(40년 만의 최고 수준 관측). "
    "OPEC+ 오늘(11월 29일) 13:00 GMT(PT 05:00) 화상 회의 개시 — Bloomberg(대의원 2명)·Reuters 소식통 기준 2027년 1분기 목표 동결에 원칙 합의 보도, 공식 승인은 회의 후 예정, 결정은 일요일 늦은 시각, 월요일 아시아 개장이 첫 반응; 이라크가 정식 상향 요구(4.9mb/d 감사치 거부, 600만 b/d 인정 요구, 현행 목표 443.1만 b/d), 용량 감사(DeGolyer and MacNaughton) 미해결; Rystad는 2027년 500만 b/d 공급 과잉 전망, Rapidan은 변경 없음 예상. Reuters 11월 29일 보도는 UAE가 수개월 전 OPEC·OPEC+를 탈퇴했다고 기정사실로 서술 — 종전 '미확인 주장' 표기를 Reuters 보도 수준으로 변경. 금요일 정산 Brent $95.44 (-1.2%, 주간 +3.1%, 11월 첫 주간 상승), WTI $83.08 (-0.7%). 주말 Brent 선물 ~$95.27 (energyreader, 11월 29일 09:45 UTC 스냅샷 — 정산가 아님). 화면에 보이는 Brent ~$90.84는 2월물 가격으로, 1월물 정산 $95.44와 혼동 금지 — 1월물은 11-30(월) 만기. "
    "호르무즈 신규 독립 확인 사건 없음 — 이란군이 미군 드론이 11월 29일 03:30(현지시간) Sirik 인근 어선(3명 탑승)을 타격했다고 주장하나 독립 확인 없어 미확인 주장 유지; Tasnim(IRGC 해군) 유조선 2척 기뢰 피격 주장은 Devdiscourse 등에서도 확산되나 같은 사건의 재보도로 미확인 주장 유지; Artesh 11월 28일 23:00 기뢰 피격 주장은 [230]과 동일 사건 (선박명·국적·사상자 미공개 — 미확인 주장 유지); 이란 해군사령관은 호르무즈 해협이 조건 충족 전까지 폐쇄 상태라고 주장; 후티의 사우디 인프라 5건 공격 주장·사우디 26명 사망 집계·사우디 주도 연합군 Ras Isa 항구 대피 명령 및 공습·후티 Jeddah 항구 위협 보도도 독립 확인 없어 미확인 주장 유지; CENTCOM은 유조선 탈환·링컨함 피격 주장을 날조로 일축; CENTCOM은 11월 26일 Pacific Archer 추진 동력을 무력화했고 봉쇄 단속으로 158척을 전환·6척을 무력화. RegionAlert — IMO 기준 300척·6,000명 지연, 유조선 일일 통과 8–15척(평시 35–40척). JMIC 집계 11월 1일 이후 호르무즈 유조선 17척 피격. "
    "<strong>Sodrak 재확인 (04:51 PT, 크롤 2026-11-29 12:51 UTC) — 02:49와 동일 리비전, 변경 없음: 평균 5.0·중앙값 5.0·범위 0–10·47개 기사, 점수 분포 본문 미표시로 평균 검증 불가 상태 유지, 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지.</strong>\n"
    "10월 PCE 헤드라인 3.8% y/y, 코어 3.3% y/y. 다음 촉매: OPEC+ 2026-11-29, 독일 CPI 11-30, 유로존 플래시 HICP 12-01, 미국 NFP 12-04, Fed 12-09, ECB 12-17, 11월 PCE 12-23. 장중 가격과 정산 가격은 구분해 표기합니다.")
NEW_DESC = NEW_DESC.replace('&', '&amp;')
assert NEW_DESC.count('<strong>') == NEW_DESC.count('</strong>') == 2
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '03:49 PST 재확인' in old_inner, 'snapshot desc anchor missing'
feed = feed[:di+len('<description>')] + NEW_DESC + feed[dj:]
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-29 03:49 PST', '2026-11-29 04:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '최근 재확인:</strong> 2026-11-29 03:49–03:50 PT — Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사) (자세한 기록은 맨 아래 변경 로그)',
    '최근 재확인:</strong> 2026-11-29 04:49–04:51 PT — Sodrak 02:49 리비전과 동일, 변경 없음 (평균 5.0·중앙값 5.0·47개 기사) (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
old_cell = ("기사 285개 (03:49 갱신: energyreader 주말 유가·Tasnim IRGC 2척 주장·democrata 개표 안내·particle 스페인 투표·marketpandai 주말 브리핑 5개 추가; "
    "marketradar DXY·predictionmarketspicks Fed·trade2spike OPEC+·thenewswire 후티 5건·europesays 스페인 투표일·europesays 프랑스 S&P 6개는 이미 참조라 제외; "
    "주: 분포 합계 286개는 참조 285개보다 1개 많음 — 02:49 집계 오류로 보이며 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
new_cell = ("기사 298개 (04:49 갱신: bworldonline·qncnews·finwire OPEC+ 원칙 합의 3개, theworldopinion 어선 드론 타격 주장·devdiscourse Tasnim 확산 2개, ucapital·gerchik 주간 매크로 2개, theglobuzz·mallorca·infopulsetoday 스페인 투표 3개, techyam Fed 98.1%·appistos·particle 프랑스 S&P 3개 등 13개 추가; "
    "chinaview Xinhua Artesh·thestreet Fed·fool Fed·qncnews 프랑스 S&P·vision-market 프랑스 주간 랩은 이미 참조라 제외; "
    "주: 분포 합계 299개는 참조 298개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
cmp_ = rep(cmp_, old_cell, new_cell, name='compare A cell')
LOG = ('<div class="alert"><strong>04:49 PST 재확인 (2026-11-29, 크롤 12:51 UTC):</strong> Sodrak browser.open 첫 시도 성공, 02:49 리비전과 동일 — 변경 없음 (평균 5.0·중앙값 5.0·범위 0–10·47개 기사). '
    '점수 분포 본문 미표시로 평균 검증 불가 상태 유지. 최종 통합 점수 (3.2+5.0)/2 = 4.1 유지. '
    '우리 보고서 변경 사항: OPEC+ 원칙 합의 보도(Bloomberg·Reuters) 반영, UAE 탈퇴 표기를 Reuters 보도 수준으로 변경(종전 미확인 주장), 스페인 투표율 발표 14:30 CET 예정 반영.</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
# layout guard: no log box between hero and the comparison table
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
