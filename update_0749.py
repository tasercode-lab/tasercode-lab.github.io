# -*- coding: utf-8 -*-
"""Hourly update 2026-11-30 07:49 PST. Pattern follows update_0649.py.
New material since 06:49: German Nov CPI actual print (Destatis 2.6% y/y,
HICP 2.7%), Lagarde ECON testimony delivered (measured approach, no new
signal), EUR/USD intraday 1.0882-1.0920 (box bottom 1.088 held), oil
intraday +0.74-1.4% (below 2%), OAT-Bund intraday ~138.7bp (flat),
Sodrak NEW revision (avg stated 3.34 vs distribution-recomputed 3.65,
median 4.0, 249 articles, range 0-9). Report date 2026-11-27 -> 2026-11-30
per rule (h). No trigger."""
import json, re

def rep(s, old, new, cnt=1, name=''):
    n = s.count(old)
    assert n == cnt, f'{name}: expected {cnt} of {old[:70]!r}, got {n}'
    return s.replace(old, new)

def insert_after_close(s, start_marker, close_tag, insertion, name=''):
    i = s.find(start_marker)
    assert i > 0, f'{name}: start marker not found: {start_marker[:60]!r}'
    j = s.find(close_tag, i)
    assert j > 0, f'{name}: close tag not found after {start_marker[:60]!r}'
    return s[:j+len(close_tag)] + insertion + s[j+len(close_tag):]

# ---------- JSON ----------
d = json.load(open('eurusd-report.json', encoding='utf-8'))
c = d[0]['report_content']
m = c['market_sentiment_analysis']
refs = c['reference_articles']
assert len(refs) == 455 and refs[-1]['reference_id'] == 469, (len(refs), refs[-1]['reference_id'])
assert d[0]['report_date'] == '2026-11-27'
urls = {r['url'] for r in refs}
new_refs = [
    (470, 'Inflation rate of +2.6% expected in November 2026 (Destatis)',
     'https://www.destatis.de/EN/Press/2026/11/PE26_417_611.html', 3),
    (471, 'Hearing of the Committee on Economic and Monetary Affairs of the European Parliament — Lagarde (ECB)',
     'https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.en.html', 4),
    (472, 'Lagarde speech: Measured approach to policy decisions remains appropriate (FXStreet)',
     'https://www.fxstreet.com/news/lagarde-speech-measured-approach-to-policy-decisions-remains-appropriate-202611301445', 3),
    (473, 'Germany annual CPI inflation softens to 2.6% in November vs. 2.7% expected (FXStreet)',
     'https://www.fxstreet.com/news/germany-annual-cpi-inflation-holds-steady-at-28-in-november-vs-27-expected-202611301306', 3),
    (474, 'Euro slips toward $1.0900 as dollar eyes third straight monthly gain (PrimeXBT)',
     'https://primexbt.com/news/euro-slips-toward-1-0900-as-dollar-eyes-third-straight-monthly-gain/', 3),
    (475, 'Strait of Hormuz: is it open? Status, ship traffic and oil flows (Strategic Energy Map)',
     'https://strategicenergymap.org/chokepoints/strait-of-hormuz/', 3),
    (476, 'Inflationary Pressure Fades Further In Germany (ING via Talkmarkets)',
     'https://talkmarkets.com/article/inflationary-pressure-fades-further-in-germany', 3),
    (477, "ECB's Lagarde: A measured approach to policy decisions remains appropriate (InvestingLive)",
     'https://investinglive.com/central-banks/ecb-s-lagarde-a-measured-approach-to-policy-decisions-remains-appropriate/', 3),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 463

d[0]['report_date'] = '2026-11-30'
m['score_distribution'] = ('분석된 기사 수: 463개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 45개, 3점: 348개, 4점: 46개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '07:49 갱신에서 Destatis 독일 11월 CPI·ECB Lagarde 연설·FXStreet Lagarde·FXStreet 독일 CPI·PrimeXBT 유로 하락·StrategicEnergyMap 호르무즈·ING 독일 물가·InvestingLive Lagarde 8개 기사를 추가해 평균 3.1 유지, 중앙값 3.0 유지 '
    '(Sucden FX는 이미 참조 [453]; InvestingLive 독일 CPI는 이미 참조 [464]; FXStreet 유로 장중은 이미 참조 [465]; Kitco DXY는 [457]과 동일 Reuters 와이어라 제외; '
    'Morningstar/DJN 프랑스 채권 기사는 [459]와 동일 수치(OAT 4.665%·Bund 3.278%)라 제외; NPR 호르무즈 기사는 [395]/[437]·[468]과 동일 주장 재보도라 제외; MENA Intel Desk는 집계라 제외; '
    '주: 분포 합계는 464개로 참조 463개보다 1개 많음 — 02:49 실행의 집계 오류 이월이며 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가, 평균·중앙값에는 영향 없음)')
m['average_score'] = 3.1
m['median_score'] = 3.0
# check: 2*45+3*348+4*46+5*16+6*7+7*2 = 1454; 1454/464 = 3.134 -> 3.1; median position 232 -> 3점

SUM_PARA = ("<p><strong>07:49 PST 갱신:</strong> 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉도 1.0935로 일치, 고가 1.09866·저가 1.09312; "
    "월요일 장중 1.0882–1.0920 범위, 최근 1.0882–1.0889 — exchange-rates.org 1.0882 (15:40 UTC)·FXStreet 1.0887 (Lagarde 청문회 후, -0.4% 일간) — 박스권 하단 1.088 바로 위, 이탈 없음). "
    "DXY 104.19–104.38 (Reuters 와이어 [457]·FXStreet [465] — 제공자·시점별 범위, 이미 참조) — 20개월 고점 104.53 바로 아래, 달러 강세 지속. "
    "Brent 1월물 $96.15 (+0.74%, 1046 GMT Reuters [458] 이미 참조)·WTI $83.73 (+0.78%) 장중 반등, Boston Report [467] (이미 참조) $96.72 (+1.3%)·$84.20 (+1.4%) — 2% 기준 미달; 1월물 오늘 마지막 거래일, 2월물 Brent $91.33. 금 주말 indicative $3,668.50(+2.91%), VIX 23.8. "
    "<strong>독일 11월 CPI 실제 발표 완료 (Destatis 잠정): 전국 CPI +2.6% y/y (예상 2.7% 하회, 10월 2.8%), 전월비 -0.5%; HICP +2.7% y/y (예상 부합)·전월비 -0.6%; 코어 +2.2% (10월 2.1%); 에너지 +9.6% y/y (10월 +12.2%에서 둔화)</strong> "
    "<a href='https://www.destatis.de/EN/Press/2026/11/PE26_417_611.html' target='_blank'>[470]</a> <a href='https://www.fxstreet.com/news/germany-annual-cpi-inflation-holds-steady-at-28-in-november-vs-27-expected-202611301306' target='_blank'>[473]</a> — 전국 CPI 0.1pp 하회·HICP 예상 일치로 물가 둔화 지속, 12월 이후 추가 인상 명분 약화 (하락 요인 방향 유지); ING 평가 — 인플레이션 압력 추가 완화 "
    "<a href='https://talkmarkets.com/article/inflationary-pressure-fades-further-in-germany' target='_blank'>[476]</a>. "
    "<strong>Lagarde ECON 청문회 실시 (11월 30일 15:30 CET): '측정된 접근' 유지, 2026년 성장 전망 9월 상회, 물가 상방·성장 하방 리스크 병기, 금리 경로 사전 확약 없음</strong> "
    "<a href='https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.en.html' target='_blank'>[471]</a> <a href='https://www.fxstreet.com/news/lagarde-speech-measured-approach-to-policy-decisions-remains-appropriate-202611301445' target='_blank'>[472]</a> — 새 정책 신호 없음, 12월 17일 인상 확률 91–94.4% 유지; 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%). "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME FedWatch 95.8% <a href='https://primexbt.com/news/euro-slips-toward-1-0900-as-dollar-eyes-third-straight-monthly-gain/' target='_blank'>[474]</a>·CME 99.6% [431] — 출처·시점별 차이로 범위 유지; Waller의 50bp 인상 주장도 범위 상단에 영향 없음). "
    "프랑스 새 결정 없음 — S&P A+ 유지·전망 negative (강등 아님); OAT-Bund 장중 약 138.7bp (OAT 4.665%·Bund 3.278% [459] 이미 참조)로 금요일 종가 138bp와 사실상 동일. "
    "스페인 새 진전 없음 — 잠정 최종(PP 134·Vox 52·PSOE 116) 유지, 공식 결과(BOE 게재) 전. OPEC+ 새 결정 없음 — Q1 동결 유지·2027년 전체 쿼터 6월까지 미정. "
    "호르무즈 신규 독립 확인 사건 없음 — IRGC 3번째 유조선 기뢰 피격 주장은 [395]/[437]·[468]과 동일 주장의 재보도로 참조 제외 (NPR 기사도 동일 주장), CENTCOM의 11월 29일 기뢰 부설 무인정 격추 확인은 [462] 이미 참조; 후티 Jeddah·가스시설 공격 주장도 사우디 확인 없어 미확인 유지 "
    "<a href='https://strategicenergymap.org/chokepoints/strait-of-hormuz/' target='_blank'>[475]</a>. "
    "<strong>Sodrak 새 리비전 확인 (07:52 PT, 크롤 15:52 UTC) — 평균 표기 3.34·중앙값 4.0·249개·범위 0–9, 분포 표시로 재계산 909/249 = 3.65 → 표기 평균과 0.31 불일치 (내부 모순 지적); 중앙값 4.0 정합; 참조 목록 화면 표시 80개 vs 분포 249개로 부분 확인. 최종 통합 점수는 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → 3.4 유지.</strong> "
    "<strong>보고서 날짜를 2026-11-27에서 2026-11-30으로 교체</strong> (일일 보고서 규정 (h) — 날짜 변경 시 새 report_date; 과거 보고서 누적 없음, 항상 최신 1개). "
    "평균 3.1·중앙값 3.0 유지, 참조 455개 → 463개. 트리거 없음 — EUR/USD 박스권 유지(하단 1.088 이탈 없음)·유가 장중 +1.4% 이하로 2% 기준 미달·독일 CPI 0.1pp 하회·Lagarde 새 신호 없음·호르무즈 신규 확인 사건 없음으로 시장 트리거 기준 미달.</p>")

m['summary'] = insert_after_close(m['summary'], '<p><strong>06:49 PST 갱신:</strong>', '</p>', '\n' + SUM_PARA, name='json summary')

RMS_PARA = ("<p><strong>07:49 PST 재확인:</strong> 금요일 종가·정산가 변경 없음. 월요일 장중 EUR/USD 1.0882–1.0920 (최근 1.0882–1.0889, 박스권 하단 1.088 바로 위, 이탈 없음). "
    "유가 장중 Brent $96.15–$96.72·WTI $83.73–$84.20 (+0.74–1.4%, 2% 기준 미달). 독일 11월 CPI 실제 발표 완료 — 전국 2.6% (예상 2.7% 하회)·HICP 2.7% (예상 부합)·코어 2.2%. "
    "Lagarde 청문회 실시 — '측정된 접근' 유지, 새 정책 신호 없음. 프랑스 OAT-Bund 장중 ~138.7bp로 종가와 사실상 동일. 호르무즈 신규 독립 확인 사건 없음 (3번째 유조선 주장은 동일 주장 재보도, 미확인 유지). 스페인 새 진전 없음. "
    "Sodrak 새 리비전 확인 (평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9) — 최종 통합 점수 3.4 유지. 보고서 날짜 2026-11-30으로 교체. "
    "오늘 독일 11월 CPI·Lagarde 청문회 완료, 내일(12월 1일) 유로존 플래시 HICP 발표 예정.</p>")
m['recent_market_summary'] = insert_after_close(m['recent_market_summary'], '<strong>06:49 PST 재확인:</strong>', '</p>', '\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>07:49 PST 갱신 — 트리거 없음: 독일 11월 CPI 실제 발표·Lagarde 청문회 실시·Sodrak 새 리비전 확인, 실질 움직임 없음:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "월요일 장중 EUR/USD 1.0882–1.0920 (최근 1.0882–1.0889 — exchange-rates.org 1.0882 (15:40 UTC)·FXStreet 1.0887 (Lagarde 청문회 후, -0.4% 일간) — 박스권 하단 1.088 바로 위, 이탈 없음; Finnhub OANDA 11월 29일 일봉 저가 1.08832 (06:49 재집계 기준)). DXY 104.19–104.38 (Reuters [457]·FXStreet [465] — 제공자·시점별 범위); tradingwithishaan 주간 레벨 [447] (이미 참조) — 지지 1.0874·1.0815, 저항 1.0999·1.1064. 금 주말 indicative $3,668.50 (+2.91%), VIX 23.8. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME FedWatch 95.8% <a href='https://primexbt.com/news/euro-slips-toward-1-0900-as-dollar-eyes-third-straight-monthly-gain/' target='_blank'>[474]</a>·CME 99.6% [431] — 출처·시점별 차이로 범위 유지; Waller의 50bp 인상 주장도 범위 상단에 영향 없음), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 90–92K·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%) 유지; 유로존 플래시 HICP 12-01 10:00 UTC (컨센서스 3.9%). "
    "<strong>독일 11월 CPI 실제 발표 완료 [470][473] (Destatis 잠정): 전국 CPI +2.6% y/y (예상 2.7% 하회, 10월 2.8%), 전월비 -0.5%; HICP +2.7% y/y (예상 부합)·전월비 -0.6%; 코어 +2.2% (10월 2.1%); 에너지 +9.6% y/y (10월 +12.2%에서 둔화)</strong> — 물가 둔화 지속으로 12월 이후 추가 인상 명분 약화 (하락 요인 방향 유지); ING 평가 — 인플레이션 압력 추가 완화 <a href='https://talkmarkets.com/article/inflationary-pressure-fades-further-in-germany' target='_blank'>[476]</a>. "
    "<strong>Lagarde ECON 청문회 실시 (11월 30일 15:30 CET) [471][472] (ECB 연설 원문·FXStreet): '측정된 접근' 유지, 2026년 성장 전망 9월 상회, 물가 상방·성장 하방 리스크 병기, 금리 경로 사전 확약 없음</strong> — 새 정책 신호 없음; EUR/USD 청문회 후 1.0887 (-0.4% 일간). "
    "프랑스: S&P A+ 유지·전망 negative 재확인 (강등 아님); OAT-Bund 장중 약 138.7bp (OAT 4.665%·Bund 3.278% [459] 이미 참조)로 금요일 종가와 사실상 동일 (장중 수치라 월요일 종가에서 재확인 필요). "
    "스페인 새 진전 없음 — 잠정 최종(PP 134·Vox 52·PSOE 116) 유지, 공식 결과(BOE 게재) 전이라 확정 아님. "
    "OPEC+ 새 결정 없음 — Q1 동결 유지·2027년 전체 쿼터 6월까지 미정 (이라크 저지로 핵심 쟁점 미합의 — Reuters [336]); 이라크, 쿼터 5.9mb/d 상향 협의 중 [458] (이미 참조). "
    "호르무즈 신규 독립 확인 사건 없음 — IRGC 3번째 유조선 기뢰 피격 주장은 [395]/[437]·[468]과 동일 주장의 재보도로 참조 제외 (NPR 기사도 동일 주장); CENTCOM의 11월 29일 기뢰 부설 무인정 격추 확인은 [462] 이미 참조; 후티 Jeddah 항·동부 가스시설 2곳 공격 주장도 사우디 확인 없어 미확인 유지 <a href='https://strategicenergymap.org/chokepoints/strait-of-hormuz/' target='_blank'>[475]</a>; 호르무즈 통과량 2023년 주간 평균의 2.8% (IMF PortWatch, [450] 이미 참조). "
    "<strong>Sodrak 새 리비전 확인 (07:52 PT, 크롤 15:52 UTC) — 평균 표기 3.34·중앙값 4.0·249개·범위 0–9, 분포 표시로 재계산 909/249 = 3.65 → 표기 평균과 0.31 불일치 (내부 모순); 중앙값 4.0 정합; 참조 목록 화면 표시 80개 vs 분포 249개로 부분 확인 — 최종 통합 점수 3.4 유지.</strong> "
    "<strong>보고서 날짜 2026-11-27 → 2026-11-30 교체</strong> (일일 보고서 규정 (h)). "
    "주: 분포 합계 464개는 참조 463개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.")
c['other_key_points'].append(OTHER_PT)

# factors / events by prefix
def find_factor(lst, prefix):
    for i, f in enumerate(lst):
        if f.startswith(prefix):
            return i
    raise AssertionError('not found: ' + prefix)
i = find_factor(c['eur_usd_down_factors'], '<strong>호르무즈 미확인 주장 확산')
c['eur_usd_down_factors'][i] += (" 07:49 PT: IRGC 3번째 유조선 기뢰 피격 주장(Ghanam Island 인근)은 [395]/[437]·[468]과 동일 주장의 재보도로 참조 제외 (NPR 기사도 동일 주장) — 선박명·국적·선원 상태 미공개로 독립 확인 불가, 미확인 유지; "
    "CENTCOM은 11월 29일 기뢰 부설 시도 무인정을 격추했다고 확인하고 주요 항로는 기뢰가 없다고 밝혔으며, 이란 해군의 유조선 나포 주장도 부인 — CENTCOM 발표도 당사자 발표 수준으로 기록 "
    "<a href='https://strategicenergymap.org/chokepoints/strait-of-hormuz/' target='_blank'>[475]</a>; 후티 Jeddah 항·동부 가스시설 2곳 공격 주장도 사우디 확인 없어 미확인 유지; 호르무즈 통과량 2023년 주간 평균의 2.8% (IMF PortWatch, [450] 이미 참조).")
i = find_factor(c['eur_usd_up_factors'], '<strong>1월 추가 인상 확률')
c['eur_usd_up_factors'][i] += (" primexbt 기준 CME FedWatch 95.8% <a href='https://primexbt.com/news/euro-slips-toward-1-0900-as-dollar-eyes-third-straight-monthly-gain/' target='_blank'>[474]</a> — 범위 약 94–99% 유지 (CME 99.6% [431]도 같은 범위 안); Waller의 50bp 인상 주장도 범위 상단에 영향 없음.")
i = find_factor(c['eur_usd_up_factors'], '<strong>ECB 12월 인상 컨센서스')
c['eur_usd_up_factors'][i] += (" Lagarde ECON 청문회 실시 (11월 30일 15:30 CET) — '측정된 접근' 유지, 2026년 성장 전망 9월 상회, 물가 상방·성장 하방 리스크 병기, 금리 경로 사전 확약 없음 "
    "<a href='https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.en.html' target='_blank'>[471]</a> <a href='https://www.fxstreet.com/news/lagarde-speech-measured-approach-to-policy-decisions-remains-appropriate-202611301445' target='_blank'>[472]</a> — 새 정책 신호 없음, 12월 17일 인상 확률 91–94.4% 유지.")
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>독일 11월 CPI·유로존 플래시 HICP'):
        c['major_economic_events'][i] = e + (" 07:49 PT 실제 발표 완료 — Destatis 잠정: 전국 CPI +2.6% y/y (예상 2.7% 하회, 10월 2.8%), 전월비 -0.5%; HICP +2.7% y/y (예상 부합)·전월비 -0.6%; 코어 +2.2% (10월 2.1%); 에너지 +9.6% y/y (10월 +12.2%에서 둔화) "
            "<a href='https://www.destatis.de/EN/Press/2026/11/PE26_417_611.html' target='_blank'>[470]</a> <a href='https://www.fxstreet.com/news/germany-annual-cpi-inflation-holds-steady-at-28-in-november-vs-27-expected-202611301306' target='_blank'>[473]</a>; ING 평가 — 인플레이션 압력 추가 완화 "
            "<a href='https://talkmarkets.com/article/inflationary-pressure-fades-further-in-germany' target='_blank'>[476]</a>. Lagarde ECON 청문회 11월 30일 15:30 CET 실시 — '측정된 접근' 유지, 2026년 성장 전망 9월 상회, 물가 상방·성장 하방 리스크 병기 "
            "<a href='https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.en.html' target='_blank'>[471]</a> <a href='https://www.fxstreet.com/news/lagarde-speech-measured-approach-to-policy-decisions-remains-appropriate-202611301445' target='_blank'>[472]</a>; EUR/USD 청문회 후 1.0887 (-0.4% 일간). 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%).")
        break
else:
    raise AssertionError('CPI event not found')

json.dump(d, open('eurusd-report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('JSON done: refs 463, avg 3.1, median 3.0, report_date 2026-11-30')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-30 06:49 PST', '2026-11-30 07:49 PST', cnt=1, name='report ts')
h = rep(h, '<strong>보고서 날짜:</strong> 2026-11-27 (금) · 최종 종가 기준 보고서',
        '<strong>보고서 날짜:</strong> 2026-11-30 (월) · 금요일 종가 기준 보고서', name='report hero date')
# dist: replace old dist text exactly (reconstructed from JSON dump)
old_dist = ('분석된 기사 수: 455개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) 2점: 45개, 3점: 341개, 4점: 45개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '06:49 갱신에서 FXStreet 유로 장중·독일 소매판매 2개, Boston Report OPEC+ 1개, splash247 IRGC 4번째 주장 1개, investinglive 독일 수입물가 1개 기사를 추가해 평균 3.1 유지, 중앙값 3.0 유지 — '
    'dailyforex 1.0918·volflash 1.0908·volflash DXY 104.28은 [465]와 동일 범위라 제외; Medium \'Jobs Week\'의 Yahoo Finance 금요일 종가 1.0972는 기준 종가 1.0935와 충돌해 제외; tradetank66 substack·Facebook 게시물·finscans는 소셜/집계라 제외; '
    'wtbx·lse.co.uk·wdsm710·q106fm·q1019fm Reuters 유가 기사는 [458]과 동일 Reuters 와이어(1046 GMT)라 제외; energynow는 이미 참조 [458]; fxleaders는 이미 참조 [412]; morgandowney는 이미 참조 [461]; '
    'sharecast·investinglive 소매판매 기사는 [466]과 동일 Destatis 발표라 제외; kelofm·lapost·wtbx·krro·northlandnewsradio·wncy·mymixfm Reuters 소매판매 기사는 [466]과 동일 Reuters 와이어라 제외; '
    'tradersview.deriv.me·finwire는 동일 Destatis 수치라 제외; tradingview dpa·hubu.de·osna.fm·theistanbulpost·consumerproductsworld·globaleye24·particle.news 수입물가 기사는 [469]와 동일 Destatis 발표라 제외; '
    'fxpanic은 forexlive 미러라 제외; tradingeconomics·mql5는 데이터 페이지라 제외; ECB 주간 일정(15:30 CET)은 이미 참조 [397]; kucoin 주간 일정은 이미 참조 [414]; edgeconsultancykw 주간 일정은 동일 일정 정보라 제외; '
    'YouTube 라이브는 제외; AND Magazine substack은 뉴스레터라 제외; inshorts·byteseu·thechronicle 3번째 유조선 기사는 [395]/[437]과 동일 주장 재보도라 제외; omitted.news는 집계라 제외; discoveryalert는 이미 참조 [395]; '
    'theglobalthinkerss 블로그는 제외; Morningstar/DJN 프랑스 채권 기사는 [459]와 동일 수치(OAT 4.665%·Bund 3.278%)라 제외; htx·weex·kucoin·25finz의 S&P 기사는 동일 CryptoSlate 원문 재보도라 제외; ING 11월 4일 Rates Spark는 S&P 결정 전 구 맥락이라 제외; '
    '주: 분포 합계는 456개로 참조 455개보다 1개 많음 — 02:49 실행의 집계 오류 이월이며 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가, 평균·중앙값에는 영향 없음)')
h = rep(h, old_dist, m['score_distribution'], name='html dist')
h = rep(h, '참조 기사 455개', '참조 기사 463개', name='html ref count')
h = insert_after_close(h, '<p><strong>06:49 PST 갱신:</strong>', '</p>', '\n' + SUM_PARA, name='html summary')
h = insert_after_close(h, '<li><strong>06:49 PST 재확인:</strong>', '</li>', '\n<li>' + RMS_PARA[3:-4] + '</li>', name='html RMS card')
h = insert_after_close(h, '<li><strong>06:49 PST 갱신 — 트리거 없음:', '</li>', '\n<li>' + OTHER_PT + '</li>', name='html other card')
# refs <ol>: append new <li>s before </ol> of refs section
ri = h.find('<section class="card refs">')
assert ri > 0, 'refs section not found'
oe = h.find('</ol>', ri)
assert oe > 0, 'refs </ol> not found'
seg = h[ri:oe]
assert seg.count('<li>') == 455, f"refs ol li count {seg.count('<li>')}"
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h[:oe] + new_lis.rstrip('\n') + '\n' + h[oe:]
# Hormuz factor li
h = insert_after_close(h, '<li><strong>호르무즈 미확인 주장 확산', '</li>',
    " 07:49 PT: IRGC 3번째 유조선 기뢰 피격 주장(Ghanam Island 인근)은 [395]/[437]·[468]과 동일 주장의 재보도로 참조 제외 (NPR 기사도 동일 주장) — 선박명·국적·선원 상태 미공개로 독립 확인 불가, 미확인 유지; "
    "CENTCOM은 11월 29일 기뢰 부설 시도 무인정을 격추했다고 확인하고 주요 항로는 기뢰가 없다고 밝혔으며, 이란 해군의 유조선 나포 주장도 부인 — CENTCOM 발표도 당사자 발표 수준으로 기록 "
    "<a href='https://strategicenergymap.org/chokepoints/strait-of-hormuz/' target='_blank'>[475]</a>; 후티 Jeddah 항·동부 가스시설 2곳 공격 주장도 사우디 확인 없어 미확인 유지; 호르무즈 통과량 2023년 주간 평균의 2.8% (IMF PortWatch, [450] 이미 참조).", name='html Hormuz factor')
# Jan-odds factor li
h = insert_after_close(h, '<li><strong>1월 추가 인상 확률', '</li>',
    " primexbt 기준 CME FedWatch 95.8% <a href='https://primexbt.com/news/euro-slips-toward-1-0900-as-dollar-eyes-third-straight-monthly-gain/' target='_blank'>[474]</a> — 범위 약 94–99% 유지 (CME 99.6% [431]도 같은 범위 안); Waller의 50bp 인상 주장도 범위 상단에 영향 없음.", name='html JanOdds factor')
# ECB up factor li
h = insert_after_close(h, '<li><strong>ECB 12월 인상 컨센서스', '</li>',
    " Lagarde ECON 청문회 실시 (11월 30일 15:30 CET) — '측정된 접근' 유지, 2026년 성장 전망 9월 상회, 물가 상방·성장 하방 리스크 병기, 금리 경로 사전 확약 없음 "
    "<a href='https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.en.html' target='_blank'>[471]</a> <a href='https://www.fxstreet.com/news/lagarde-speech-measured-approach-to-policy-decisions-remains-appropriate-202611301445' target='_blank'>[472]</a> — 새 정책 신호 없음, 12월 17일 인상 확률 91–94.4% 유지.", name='html ECB factor')
# CPI event li (19:49 추가)
h = insert_after_close(h, '<li><strong>독일 11월 CPI·유로존 플래시 HICP', '</li>',
    " 07:49 PT 실제 발표 완료 — Destatis 잠정: 전국 CPI +2.6% y/y (예상 2.7% 하회, 10월 2.8%), 전월비 -0.5%; HICP +2.7% y/y (예상 부합)·전월비 -0.6%; 코어 +2.2% (10월 2.1%); 에너지 +9.6% y/y (10월 +12.2%에서 둔화) "
    "<a href='https://www.destatis.de/EN/Press/2026/11/PE26_417_611.html' target='_blank'>[470]</a> <a href='https://www.fxstreet.com/news/germany-annual-cpi-inflation-holds-steady-at-28-in-november-vs-27-expected-202611301306' target='_blank'>[473]</a>; ING 평가 — 인플레이션 압력 추가 완화 "
    "<a href='https://talkmarkets.com/article/inflationary-pressure-fades-further-in-germany' target='_blank'>[476]</a>. Lagarde ECON 청문회 11월 30일 15:30 CET 실시 — '측정된 접근' 유지, 2026년 성장 전망 9월 상회, 물가 상방·성장 하방 리스크 병기 "
    "<a href='https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.en.html' target='_blank'>[471]</a> <a href='https://www.fxstreet.com/news/lagarde-speech-measured-approach-to-policy-decisions-remains-appropriate-202611301445' target='_blank'>[472]</a>; EUR/USD 청문회 후 1.0887 (-0.4% 일간). 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%).", name='html CPI event')
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-30 06:49 PST', '2026-11-30 07:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 06:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 07:49 PST 확인)', name='index h2')
BRIEF = ("<li><strong>11/30 07:49 재확인 — 독일 CPI 실제 발표·Lagarde 청문회 실시·Sodrak 새 리비전 확인, 트리거 없음</strong> — 금요일 종가·정산가 변경 없음. 월요일 장중 EUR/USD 1.0882–1.0920 (최근 1.0882–1.0889 — exchange-rates.org 1.0882 (15:40 UTC)·FXStreet 1.0887 (Lagarde 청문회 후, -0.4% 일간) — 박스권 하단 1.088 바로 위, 이탈 없음). DXY 104.19–104.38 (Reuters [457]·FXStreet [465] — 제공자·시점별 범위). 유가 장중 Brent 1월물 $96.15–$96.72 (+0.74–1.3%)·WTI $83.73–$84.20 (+0.78–1.4%) — 2% 기준 미달; 1월물 오늘 마지막 거래일. "
    "<strong>독일 11월 CPI 실제 발표 완료 (Destatis 잠정): 전국 CPI +2.6% y/y (예상 2.7% 하회, 10월 2.8%), 전월비 -0.5%; HICP +2.7% y/y (예상 부합)·전월비 -0.6%; 코어 +2.2% (10월 2.1%); 에너지 +9.6% y/y (10월 +12.2%에서 둔화)</strong> — 물가 둔화 지속으로 12월 이후 추가 인상 명분 약화 (하락 요인 방향 유지). "
    "<strong>Lagarde ECON 청문회 실시 (11월 30일 15:30 CET): '측정된 접근' 유지, 2026년 성장 전망 9월 상회, 물가 상방·성장 하방 리스크 병기, 금리 경로 사전 확약 없음</strong> — 새 정책 신호 없음, 12월 17일 인상 확률 91–94.4% 유지. 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%). "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME FedWatch 95.8%·CME 99.6% — 출처·시점별 차이로 범위 유지; Waller의 50bp 인상 주장도 범위 상단에 영향 없음). 프랑스: S&P A+ 유지·전망 negative (강등 아님); OAT-Bund 장중 약 138.7bp로 금요일 종가 138bp와 사실상 동일. "
    "스페인 새 진전 없음 — 잠정 최종(PP 134·Vox 52·PSOE 116) 유지, 공식 결과(BOE 게재) 전. OPEC+ 새 결정 없음 — Q1 동결 유지·2027년 전체 쿼터 6월까지 미정. 호르무즈 신규 독립 확인 사건 없음 — IRGC 3번째 유조선 주장은 동일 주장 재보도, 미확인 유지. "
    "<strong>Sodrak 새 리비전 확인 (07:52 PT, 크롤 15:52 UTC) — 평균 표기 3.34·중앙값 4.0·249개·범위 0–9, 분포 표시로 재계산 909/249 = 3.65 → 표기 평균과 0.31 불일치 (내부 모순 지적); 중앙값 4.0 정합; 참조 목록 화면 표시 80개 vs 분포 249개로 부분 확인. 최종 통합 점수는 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → 3.4 유지.</strong> "
    "<strong>보고서 날짜 2026-11-27 → 2026-11-30 교체</strong> (일일 보고서 규정 (h)). 트리거 없음 — 브리프 미발행.</li>")
idx = rep(idx, '<h2>브리프 (최신순)</h2>\n<ul>\n', '<h2>브리프 (최신순)</h2>\n<ul>\n' + BRIEF + '\n', name='index brief insert')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
feed = rep(feed, 'Mon, 30 Nov 2026 14:49:00 GMT', 'Mon, 30 Nov 2026 15:49:00 GMT', cnt=2, name='feed dates')
NEW_DESC = ("EUR/USD 1.0935 (2026-11-27 금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉 종가도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주간 1.088–1.100 박스권). Brent 1월물 $95.44 (금요일 정산 기준, -1.2%, 주간 +3.1%, 11월 첫 주간 상승). WTI $83.08 (금요일 정산, -0.7%, 주간 -0.4%, 4주 연속 주간 하락 — WSJ). "
    "OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 일일 종가 기준; Boursorama/Reuters 종가 기준 약 144bp라는 별도 추정치는 측정 기준 차이; Finimize는 ~143bp로 보도). "
    "07:49 PST 재확인 — 독일 11월 CPI 실제 발표·Lagarde 청문회 실시·Sodrak 새 리비전 확인, 트리거 없음: 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음. EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 월요일 장중 1.0882–1.0920 범위, 최근 1.0882–1.0889 — exchange-rates.org 1.0882 (15:40 UTC), FXStreet 1.0887 (Lagarde 청문회 후, -0.4% 일간) — 박스권 하단 1.088 바로 위, 이탈 없음 — 정산가 아님). "
    "DXY 104.19–104.38 (Reuters 와이어·FXStreet — 제공자·시점별 범위; 주중 22개월 고점 104.53, 월간 +2.2% 전망). 금 주말 indicative $3,668.50 (+2.91%), VIX 23.8. "
    "<strong>독일 11월 CPI 실제 발표 완료 (Destatis 잠정): 전국 CPI +2.6% y/y (예상 2.7% 하회, 10월 2.8%), 전월비 -0.5%; HICP +2.7% y/y (예상 부합)·전월비 -0.6%; 코어 +2.2% (10월 2.1%); 에너지 +9.6% y/y (10월 +12.2%에서 둔화)</strong> — 전국 CPI 0.1pp 하회·HICP 예상 일치로 물가 둔화 지속, 12월 이후 추가 인상 명분 약화 (하락 요인 방향 유지); ING 평가 — 인플레이션 압력 추가 완화. "
    "<strong>Lagarde ECON 청문회 실시 (11월 30일 15:30 CET): '측정된 접근' 유지, 2026년 성장 전망 9월 상회, 물가 상방·성장 하방 리스크 병기, 금리 경로 사전 확약 없음</strong> — 새 정책 신호 없음, 12월 17일 인상 확률 91–94.4% (OIS 94.4%) 유지; 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%, 10월 4.0%). "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME FedWatch 95.8%·CME 99.6% — 출처·시점별 차이로 범위 유지; Waller의 50bp 인상 주장도 범위 상단에 영향 없음), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 90–92K·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "프랑스 새 결정 없음 — S&P 결정은 A+ 유지·전망 negative (강등 아님); OAT-Bund 장중 약 138.7bp (OAT 4.665%·Bund 3.278%)로 금요일 종가 138bp와 사실상 동일 (장중 수치라 월요일 종가에서 재확인 필요); PLF 상원 표결 12-09, 의회 헌법 기한 12-17. "
    "스페인 새 진전 없음 — 잠정 최종(PP 134·Vox 52·PSOE 116) 유지, 공식 결과(BOE 게재) 전이라 확정 아님. "
    "OPEC+ 새 결정 없음 — Q1 동결 유지, 2027년 전체 쿼터 6월까지 미정 (이라크 저지로 핵심 쟁점 미합의); 이라크, 쿼터 5.9mb/d 상향 협의 중. 월요일 장중 Brent 1월물 $96.15–$96.72 (+0.74–1.3%)·WTI $83.73–$84.20 (+0.78–1.4%) — 2% 기준 미달; 1월물 오늘 마지막 거래일, 2월물 Brent $91.33. "
    "호르무즈 신규 독립 확인 사건 없음 — IRGC 3번째 유조선 기뢰 피격 주장은 동일 주장의 재보도로 미확인 주장 유지 (선박명·국적·선원 상태 미공개); CENTCOM은 11월 29일 기뢰 부설 시도 무인정을 격추했다고 확인하고 주요 항로는 기뢰가 없다고 밝혔으며, 이란 해군의 유조선 나포 주장도 부인 — CENTCOM 발표도 당사자 발표 수준으로 기록; 후티 Jeddah 항·동부 가스시설 2곳 공격 주장도 사우디 확인 없어 미확인 유지; Jazan 정유소 피격은 11월 26일 Reuters 확인 사건; 호르무즈 통과량 2023년 주간 평균의 2.8% (IMF PortWatch). "
    "<strong>Sodrak 새 리비전 확인 (07:52 PT, 크롤 15:52 UTC) — 평균 표기 3.34·중앙값 4.0·249개·범위 0–9, 분포 표시로 재계산 909/249 = 3.65 → 표기 평균과 0.31 불일치 (내부 모순); 중앙값 4.0 정합; 참조 목록 화면 표시 80개 vs 분포 249개로 부분 확인. 최종 통합 점수는 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → 3.4 유지.</strong> "
    "보고서 날짜 2026-11-27 → 2026-11-30 교체 (일일 보고서 규정 (h)). "
    "10월 PCE 헤드라인 3.8% y/y, 코어 3.3% y/y. 다음 촉매: 독일 CPI 11-30 (발표 완료), 유로존 플래시 HICP 12-01, 미국 NFP 12-04, Fed 12-09, ECB 12-17, 11월 PCE 12-23. 장중 가격과 정산 가격은 구분해 표기합니다.")
NEW_DESC = NEW_DESC.replace('&', '&amp;')
assert NEW_DESC.count('<strong>') == NEW_DESC.count('</strong>') == 3, NEW_DESC.count('<strong>')
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '06:49 PST 갱신' in old_inner, 'snapshot desc anchor missing'
feed = feed[:di+len('<description>')] + NEW_DESC + feed[dj:]
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-30 07:04 PST', '2026-11-30 07:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '<strong>비교 기준일:</strong> A 2026-11-27 · B 2026-11-30 · <strong>최근 재확인:</strong> 2026-11-30 07:04 PT — 정정: 06:49의 프랑스 침체 비판은 오류로 판정, Sodrak 동일 리비전 재확인, 변경 없음 (평균 3.74·중앙값 4.0·92개·범위 1–9, 분포 표시로 정합 확인) · 독일 소매판매·수입물가·중국 PMI 반영은 00:49 리비전에 이미 포함됨 · A 평균 3.1 유지, 최종 통합 3.4 유지 (자세한 기록은 맨 아래 변경 로그)',
    '<strong>비교 기준일:</strong> A 2026-11-30 · B 2026-11-30 · <strong>최근 재확인:</strong> 2026-11-30 07:49 PT — Sodrak 새 리비전 확인 (평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9; 표기 평균-분포 불일치 지적) · A 평균 3.1 유지, 최종 통합 3.4 유지 (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
cmp_ = rep(cmp_,
    '(보고서 날짜 표기는 가져오기 화면에 미표시 — 내용 기준 2026-11-30 (주간 전망 11월 30일–12월 4일), 2026-11-30 03:51 UTC 크롤 기준 새 리비전 확인; 갱신 시각·리비전 수는 이번 가져오기 화면에 표시되지 않음)',
    '(보고서 날짜 표기는 2026-11-30; 2026-11-30 15:52 UTC 크롤 기준 새 리비전 확인 — 평균 표기 3.34·분포 재계산 3.65·249개 기사; 갱신 시각·리비전 수는 이번 가져오기 화면에 표시되지 않음)', name='compare hero sub')
cmp_ = rep(cmp_,
    'A 3.1 · B 3.74의 평균 (3.1+3.74)/2 = 3.42 → 3.4 — 약세 우위이나 중립 근접',
    'A 3.1 · B 3.65(분포 재계산값; 표기 3.34와 불일치)의 평균 (3.1+3.65)/2 = 3.375 → 3.4 — 약세 우위이나 중립 근접', name='compare KPI')
cmp_ = rep(cmp_,
    '(06:49 동일 리비전 재확인 — 본문 전체 확인됨). 최종 점수는 (3.1+3.74)/2 = 3.42 → <strong>3.4</strong>로 확정합니다 (이전 3.6은 Sodrak 4.0 반영 시 마지막 확인값으로, 현재 검증된 값이 아닙니다. 06:49 갱신에서 Sodrak 동일 리비전 재확인 — 평균 3.74·중앙값 4.0·92개·범위 1–9, 분포 표시로 정합 확인; A 평균 3.1 유지, 참조 450개 → 455개).</p>',
    '(06:49 동일 리비전 재확인 — 본문 전체 확인됨). (07:49 새 리비전 확인 — 평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9; 물가 둔화는 하락 요인으로 올바르게 분류 유지, 단 "11월 3.8% 둔화" 수치는 플래시 HICP 미발표 시점의 확정 서술로 오류; 독일 CPI 이벤트 행은 여전히 발표 전 예상치 표기.) 최종 점수는 (3.1+3.65)/2 = 3.375 → <strong>3.4</strong>로 확정합니다 (이전 3.4는 Sodrak 3.74 반영 시 마지막 확인값; 분포 재계산값 3.65 기준, 표기 3.34 기준이면 3.2. 07:49 갱신에서 Sodrak 새 리비전 확인 — 평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9, 표기 평균-분포 불일치 지적; A 평균 3.1 유지, 참조 455개 → 463개).</p>', name='compare conclusion')
cmp_ = rep(cmp_, '유가 갭 리스크는 일단 소멸했습니다.</p>',
    '유가 갭 리스크는 일단 소멸했습니다. 07:49 현재 월요일 장중 EUR/USD 1.0882–1.0920 (박스권 하단 1.088 바로 위, 이탈 없음), Brent 1월물 $96.15–$96.72·WTI $83.73–$84.20 장중 반등 (+0.74–1.4%, 2% 기준 미달), 독일 11월 CPI 2.6% 발표 완료 (예상 2.7% 하회), Lagarde 청문회 "측정된 접근" 유지 — 내일 유로존 플래시 HICP (컨센서스 3.9%)가 다음 시험대.</p>', name='compare trading view')

def replace_row(s, label, new_a=None, new_b=None, new_c=None):
    pat = re.compile(r'(<tr><td>' + re.escape(label) + r'</td><td>)(.*?)(</td><td>)(.*?)(</td><td>)(.*?)(</td></tr>)', re.S)
    mm = pat.search(s)
    assert mm, f'row not found: {label}'
    a = new_a if new_a is not None else mm.group(2)
    b = new_b if new_b is not None else mm.group(4)
    cc = new_c if new_c is not None else mm.group(6)
    return s[:mm.start()] + mm.group(1) + a + mm.group(3) + b + mm.group(5) + cc + mm.group(7) + s[mm.end():]

cmp_ = replace_row(cmp_, '보고서 날짜',
    new_a='2026-11-30',
    new_b='2026-11-30 (07:49 실행 크롤 2026-11-30 15:52 UTC 확인 — 새 리비전(평균 표기 3.34·분포 재계산 3.65·249개); 독일 11월 CPI 실제 발표치·Lagarde 청문회 실제 발언은 이벤트 행에 미반영 — 시점 낙후; 11월 30일~12월 4일 주간 전망·스페인 결과·OPEC+ 실패·프랑스 침체 반영)',
    new_c='<span class="ok">날짜 일치</span> — A·B 모두 2026-11-30 (A는 07:49 갱신에서 report_date를 2026-11-27에서 2026-11-30으로 교체)')
cmp_ = replace_row(cmp_, '심리 점수',
    new_a='평균 3.1 · 중앙값 3.0 · 범위 2–7 · 기사 463개 (07:49 갱신: Destatis 독일 11월 CPI·ECB Lagarde 연설·FXStreet Lagarde·FXStreet 독일 CPI·PrimeXBT 유로 하락·StrategicEnergyMap 호르무즈·ING 독일 물가·InvestingLive Lagarde 8개 추가; Sucden FX [453]·InvestingLive CPI [464]·FXStreet 유로 장중 [465]은 이미 참조라 제외; Kitco DXY는 [457]과 동일 Reuters 와이어라 제외; Morningstar/DJN 프랑스 채권 기사는 [459]와 동일 수치라 제외; NPR 호르무즈 기사는 [395]/[437]·[468]과 동일 주장 재보도라 제외; MENA Intel Desk는 집계라 제외; 주: 분포 합계 464개는 참조 463개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)',
    new_b='평균 표기 <strong>3.34</strong> · 중앙값 <strong>4.0</strong> · 범위 0–9 · 분석 기사 249개 · 점수 분포 표시 — 0점 1·1점 31·2점 42·3점 42·4점 32·5점 76·6점 19·7점 4·9점 2 = 249개, 합계 909/249 = 3.65 → <strong>표기 평균 3.34와 불일치 (0.31 차이)</strong>; 중앙값 4.0 정합 (07:49 새 리비전 확인; 00:49 버전의 92개·평균 3.74에서 교체됨)',
    new_c='<span class="warn">B 평균 불일치</span> — 분포 재계산 3.65 vs 표기 3.34 (내부 모순); 중앙값 4.0 정합. 최종 대표값은 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → <strong>3.4</strong> (이전 3.4는 Sodrak 3.74 반영 시 마지막 확인값; 표기 3.34 기준이면 3.2)')
cmp_ = replace_row(cmp_, '내부 정합성',
    new_a='분포 합계 464개 vs 표기 기사 수 463개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.1·중앙값 3.0 재계산 정합 (1454/464 = 3.13 → 3.1)',
    new_b='점수 분포 표시 — 0점 1·1점 31·2점 42·3점 42·4점 32·5점 76·6점 19·7점 4·9점 2 = 249개, 합계 909/249 = 3.65 → <strong>표기 평균 3.34와 불일치</strong>; 중앙값 4.0 정합. 참조 목록 화면 표시 80개 vs 분포 249개 — 목록 잘림으로 부분 확인.',
    new_c='<span class="warn">A 정합 · B 평균 불일치</span> — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 평균 표기-분포 불일치 지적 (중앙값 정합). B의 기사 수 92개→249개 교체는 새 리비전으로 기록, 참조 목록 잘림은 확인 불가로 기록')
cmp_ = replace_row(cmp_, '방법론 메모',
    new_b='00:49→07:49 PT 사이 92개→249개로 교체, 평균 3.74→3.34(표기)·3.65(분포 재계산)·중앙값 4.0 유지·범위 1–9→0–9 — 분포 표시로 중앙값 정합 확인, 평균은 표기-분포 불일치 (909/249 = 3.65)',
    new_c='<span class="warn">교체 확인 · 평균 불일치</span> — 92개→249개로 교체, 중앙값 4.0 유지; 표기 평균 3.34는 분포 재계산 3.65와 불일치 (표본 교체 효과 + 표기 오류 가능성)')
cmp_ = replace_row(cmp_, 'ECB',
    new_b='Lagarde 청문회 11월 30일 15:30 CET 실시 — "측정된 접근" 유지, 2026년 성장 상향 전망, 물가 상방·성장 하방 리스크 병기 (ECB 연설 원문); 단, Sodrak 이벤트 행은 여전히 청문회 프리뷰 문구로 실제 발언 미반영 — 시점 낙후. 스페인·프랑스 11월 물가 예상 하회로 ECB 인상 압박 완화, 프랑스 Q3 GDP 하향 수정·독일 11월 실업률 상승 (B 요약 인용)')
cmp_ = replace_row(cmp_, '스페인·프랑스 물가',
    new_b='하락 요인으로 올바르게 분류 (물가 둔화 → ECB 추가 인상 명분 약화) — 02:49 오류 재발은 새 리비전에서 해소됨. 단, "유로존 11월 물가 3.8%로 둔화" 수치는 플래시 HICP 미발표(12월 1일 예정) 시점의 확정 서술로 오류.',
    new_c='<span class="ok">분류 수정됨 · 수치 오류</span> — B가 하락 요인으로 올바르게 분류 (02:49 오류 해소); 다만 11월 3.8% 수치는 미발표 확정 서술로 오류 지적')
cmp_ = replace_row(cmp_, '기술적 분석',
    new_b='새 리비전: 저항 1.0943 피벗·1.0972(4H 50 EMA), 지지 1.0881·1.0850·1.0815, 1.0880 하회 시 1.0740까지 하락 위험; 1.0950 매도 목표는 새 리비전에서 미등장',
    new_c='<span class="ok">B 우위</span> — 단기 기술 디테일은 B가 풍부. 최종 레벨에 B의 1.0881·1.0850·1.0815 지지와 1.0943·1.0972 저항 반영. 단, 1.0950 매도 목표 지적은 구 버전 기준 유지')
cmp_ = replace_row(cmp_, '금 (XAU/USD)',
    new_b='새 리비전: 금 월요일 모멘텀 상실, "3개월 연속 월간 하락세를 기록할 것으로 예상" 서술 — 독립 확인 없음, 미확인 수준으로 기록',
    new_c='<span class="warn">미확인 서술</span> — "3개월 연속 월간 하락"은 독립 확인 없어 채택하지 않음; 구 버전 지적은 해당 버전 기준 유지')
cmp_ = replace_row(cmp_, '출처 품질',
    new_b='참조 목록 화면 표시 80개 vs 분포 표기 249개 — 목록 잘림으로 부분 확인. 본문 인용에 YouTube 2건·X 게시물·BigGo 쇼핑 페이지(finance.biggo.com)·TradingView 미러 포함 — 출처 오염 지속. 구 버전(v2 기준) 각주 38개 중 [1] X 게시물·[15] BigGo 쇼핑 페이지 혼입·[13] "ECB 금리 인하" 충돌은 구 버전 지적',
    new_c='<span class="warn">부분 확인</span> — 목록 표시 80개 vs 분포 249개, 목록 잘림으로 부분 확인. 본문 인용에 약한 출처 포함. 구 버전 오염 지적은 해당 버전 기준 유지')
# price row: append to B cell, replace verdict
cmp_ = rep(cmp_, 'Finnhub 11월 29일 일봉 저가 1.08832로 1.088 지지선 바로 위 (05:49 실행의 1.08884에서 재집계 수정))</td>',
    'Finnhub 11월 29일 일봉 저가 1.08832로 1.088 지지선 바로 위 (05:49 실행의 1.08884에서 재집계 수정)) (07:49 새 리비전 — 1.0880 지지·1.0900/1.0800 하향 목표·1.0943 피벗·1.0972(4H 50 EMA) 저항 제시; "1.0880에서 회복해 1.0950 이상 시도" 서술은 시점 불명확 — 월요일 장중 고점 ~1.0947, 금요일 종가 1.0935)</td>', name='compare price B')
cmp_ = rep(cmp_, '<span class="bad">B stale</span> — 1.0950 저항선은 금요일 종가 1.0935에 이미 하회됨. 가격 기준은 A(종가 1.0935) 채택; 1.0932 마감 표기는 제공자 차이',
    '<span class="bad">B stale 지속</span> — 1.0950 매도 목표는 새 리비전에서 미등장 (구 지적은 해당 버전 기준 유지); 1.0943/1.0972 저항은 월요일 장중 범위와 정합. 가격 기준은 A(종가 1.0935) 채택; 1.0932 마감 표기는 제공자 차이', name='compare price verdict')
# macro row: append to B cell
cmp_ = rep(cmp_, "S&P 500 조정 국면이나 '일시적 조정' 평가</td>",
    "S&P 500 조정 국면이나 '일시적 조정' 평가 (07:49 새 리비전도 Q3 GDP 4.3%·프랑스 침체·스페인 결과·OPEC+ 실패 유지; Fed 12월 인상 확률은 이벤트 행에 99.9% 단일 수치로 표기 — 범위 표기 정정 유지)</td>", name='compare macro B')
# critique section: append new items after last </li> in the section
crit_start = cmp_.find('<h2>🔍 비판</h2>')
assert crit_start > 0, 'critique section not found'
crit_end = cmp_.find('</section>', crit_start)
assert crit_end > 0, 'critique section end not found'
last_li = cmp_.rfind('</li>', crit_start, crit_end)
assert last_li > 0, 'critique last li not found'
NEW_CRITS = (
    '\n<li><strong>Sodrak 평균 표기-분포 불일치(신규, 07:49):</strong> 새 리비전은 평균 <strong>3.34</strong>로 표기하나, 본문 분포(0점 1·1점 31·2점 42·3점 42·4점 32·5점 76·6점 19·7점 4·9점 2 = 249개)로 재계산하면 909/249 = <strong>3.65</strong> — 0.31 차이의 내부 모순. 중앙값 4.0은 분포로 정합. 최종 통합 점수는 검증된 재계산값 3.65 기준으로 (3.1+3.65)/2 = 3.4 유지 (표기 3.34 기준이면 3.2).</li>'
    '\n<li><strong>독일 11월 CPI 이벤트 행 시점 낙후(신규, 07:49):</strong> 이벤트 행이 여전히 발표 전 예상치(+2.8% y/y)를 표기하나, Destatis 실제 발표치는 +2.6% y/y (예상 2.7% 하회), HICP +2.7% (예상 부합) — 실제 발표 미반영.</li>'
    '\n<li><strong>유로존 11월 물가 3.8% 확정 서술 오류(신규, 07:49):</strong> 하락 요인에 "유로존 인플레이션은 11월에 3.8%로 둔화"를 확정 수치로 서술하나, 11월 플래시 HICP는 12월 1일 10:00 UTC 발표 예정으로 아직 미발표 — 확정 서술은 오류. 분류 자체는 하락 요인으로 올바르게 수정됨 (02:49 오류 재발 해소).</li>'
    '\n<li><strong>스페인 총선 "출구조사" 서술 시점 낙후(신규, 07:49):</strong> 이벤트·하락 요인에 "스페인 총선 출구조사 결과"로 서술하나, 100% 개표 잠정 최종(PP 134·Vox 52·PSOE 116)이 이미 발표됨 — 출구조사 서술은 시점 낙후.</li>'
    '\n<li><strong>Fed 12월 인상 확률 99.9% 단일 수치(신규, 07:49):</strong> 이벤트 행에 "시장 확률 99.9%"로 단일 수치를 표기하나, 출처별 약 94–99% 범위로 표기해야 함 (CME 95.8%·99.6% 등 출처·시점별 상이).</li>'
    '\n<li><strong>"미국 팬(Fan)의 의회 청문회" garbled 표현(신규, 07:49):</strong> Trading Implications에 "미국 팬(Fan)의 의회 청문회"라는 표현이 있으나, 이번 주 예정된 청문회는 엔비디아 CEO 젠슨 황의 의회 청문회로 보임 — 표기 오류/모호성.</li>'
    '\n<li><strong>출처 오염 지속(신규, 07:49):</strong> 참조 목록은 화면 표시 80개 vs 분포 249개로 잘림 (부분 확인만 가능). 본문 인용에 YouTube 2건·X 게시물·BigGo 쇼핑 페이지(finance.biggo.com)·TradingView 미러 포함 — 약한 출처 비판 유지.</li>'
    '\n<li><strong>금 "3개월 연속 월간 하락" 미확인 서술(신규, 07:49):</strong> 기타 핵심 포인트에 금이 "3개월 연속 월간 하락세를 기록할 것으로 예상"된다고 서술하나, 독립 확인 없어 미확인 수준으로 기록 (채택하지 않음).</li>'
)
cmp_ = cmp_[:last_li+len('</li>')] + NEW_CRITS + cmp_[last_li+len('</li>'):]
# correction table: insert new rows before </table> of the 정정표 table
ct = cmp_.find('✏️ 정정표')
assert ct > 0, 'correction table heading not found'
te = cmp_.find('</table>', ct)
assert te > 0, 'correction table end not found'
NEW_ROWS = (
    '<tr><td>Sodrak 새 리비전 (07:49)</td><td>평균 3.74·중앙값 4.0·92개 기사 (00:49 리비전)</td><td><strong>정정:</strong> 새 리비전은 평균 표기 3.34·중앙값 4.0·249개·범위 0–9 — 분포 재계산 909/249 = 3.65로 표기 평균 3.34와 불일치 (0.31 차이), 중앙값 4.0 정합. 최종 통합 점수는 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → <strong>3.4 유지</strong> (이전 3.4는 Sodrak 3.74 반영 시 마지막 확인값). 참조 목록 화면 표시 80개 vs 분포 249개 — 목록 잘림으로 부분 확인.</td></tr>\n'
    '<tr><td>Sodrak 독일 11월 CPI (07:49)</td><td>이벤트 행에 발표 전 예상치 +2.8% y/y 표기</td><td><strong>정정:</strong> 실제 발표치는 Destatis 기준 +2.6% y/y (예상 2.7% 하회), HICP +2.7% (예상 부합), 코어 +2.2% — Sodrak 이벤트 행은 발표 미반영으로 시점 낙후.</td></tr>\n'
    '<tr><td>Sodrak 유로존 11월 물가 (07:49)</td><td>"유로존 인플레이션은 11월에 3.8%로 둔화" 확정 서술</td><td><strong>정정:</strong> 11월 플래시 HICP는 12월 1일 10:00 UTC 발표 예정으로 아직 미발표 — 확정 수치 서술은 오류. 컨센서스 3.9%·10월 4.0%.</td></tr>\n'
    '<tr><td>Sodrak Fed 확률 (07:49)</td><td>이벤트 행 "시장 확률 99.9%" 단일 수치</td><td><strong>정정:</strong> 출처별 약 94–99% 범위로 표기 (CME 95.8%·99.6% 등 출처·시점별 상이).</td></tr>\n'
    '<tr><td>Sodrak 스페인 총선 서술 (07:49)</td><td>"스페인 총선 출구조사 결과" 서술</td><td><strong>정정:</strong> 100% 개표 잠정 최종 (PP 134·Vox 52·PSOE 116) 발표됨 — 출구조사 서술은 시점 낙후.</td></tr>\n'
    '<tr><td>Sodrak 물가 둔화 분류 (07:49)</td><td>이전 오류 — 상승 요인으로 분류</td><td><strong>정정:</strong> 새 리비전은 유로존 물가 둔화를 하락 요인으로 올바르게 분류 — 02:49 오류 재발 해소 확인.</td></tr>\n'
)
cmp_ = cmp_[:te] + NEW_ROWS + cmp_[te:]
# log section: insert new entry before 정정표 h3
LOG = ('<div class="alert"><strong>07:49 PST 갱신 — 트리거 없음 (2026-11-30, 크롤 15:52 UTC):</strong> browser.open 첫 시도 성공, Sodrak 새 리비전 확인 — 평균 표기 3.34·중앙값 4.0·범위 0–9·249개 기사 (00:49 리비전 3.74·4.0·92개에서 교체). '
    '점수 분포 표시로 재계산 909/249 = 3.65 → <strong>표기 평균 3.34와 0.31 불일치 (내부 모순)</strong>; 중앙값 4.0 정합. 참조 목록 화면 표시 80개 vs 분포 249개 — 목록 잘림으로 부분 확인. '
    '최종 통합 점수는 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → <strong>3.4 유지</strong> (이전 3.4는 Sodrak 3.74 반영 시 마지막 확인값; 표기 3.34 기준이면 3.2). '
    '새 비판 추가: 평균 표기-분포 불일치, 독일 CPI 이벤트 행 발표 전 예상치(+2.8%) 유지·실제 발표치(2.6%) 미반영, 유로존 11월 물가 "3.8% 둔화" 확정 서술 오류 (플래시 HICP 12월 1일 발표 예정, 아직 미발표), 스페인 "출구조사" 서술 시점 낙후, Fed 99.9% 단일 수치, "미국 팬(Fan) 청문회" garbled 표현, 출처 오염 지속 (YouTube·X·BigGo 쇼핑 페이지). '
    '수정됨: 유로존 물가 둔화는 하락 요인으로 올바르게 분류 (02:49 오류 재발 해소); 프랑스 기술적 침체 서술은 정합 (07:04 정정 유지). '
    '우리 보고서 변경 사항: 참조 455개 → <strong>463개</strong> (Destatis CPI·ECB 연설·FXStreet Lagarde·FXStreet CPI·PrimeXBT·StrategicEnergyMap·ING·InvestingLive Lagarde 8개 추가), 평균 3.1·중앙값 3.0 유지 (재계산 1454/464 = 3.13 → 3.1). 보고서 날짜 2026-11-27 → <strong>2026-11-30</strong> 교체 (일일 보고서 규정 (h)).</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
