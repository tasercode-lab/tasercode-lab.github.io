# -*- coding: utf-8 -*-
"""Hourly update 2026-11-30 08:49 PST. Pattern follows update_0749.py.
New material since 07:49: Fed Jan 2nd-hike odds slip to 58.4% (FXStreet,
from 65.8% day before, 70.4% week before; Dec 97.8% held), US pushed
Iraq/Venezuela to leave OPEC early this year (Reuters via OilPrice,
both refused; Iraq wants ~6mb/d recognition), EUR/USD intraday
1.0880-1.0894 (box floor 1.088 touched, no decisive close break),
Lagarde speech text details (Q3 GDP +0.4%, unemployment 6.5%,
Oct headline 4.0%, core 2.6%), Sodrak SAME revision rechecked
(avg stated 3.34 vs dist-recomputed 3.65, median 4.0, 249, range 0-9).
Report date stays 2026-11-30. No trigger."""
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
assert len(refs) == 463 and refs[-1]['reference_id'] == 477, (len(refs), refs[-1]['reference_id'])
assert d[0]['report_date'] == '2026-11-30'
urls = {r['url'] for r in refs}
new_refs = [
    (478, 'Overheating economy meets a doubtful market: Fed hike odds slip for January (FXStreet)',
     'https://www.fxstreet.com/analysis/overheating-economy-meets-a-doubtful-market-fed-hike-odds-slip-for-january-202611301347', 3),
    (479, 'U.S. Encouraged Iraq and Venezuela to Leave OPEC, Sources Say (OilPrice, Reuters)',
     'https://oilprice.com/Latest-Energy-News/World-News/US-Pushed-Iraq-and-Venezuela-to-Consider-Quitting-OPEC-Sources-Say.html', 3),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 465

old_dist = m['score_distribution']
m['score_distribution'] = ('분석된 기사 수: 465개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 45개, 3점: 350개, 4점: 46개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '08:49 갱신에서 FXStreet Fed 1월 인상 확률 하락·OilPrice/Reuters 미국 OPEC 이탈 압박 2개 기사를 추가해 평균 3.1 유지, 중앙값 3.0 유지 '
    '(baystreet Reuters 유가 기사는 [458]과 동일 Reuters 와이어라 제외; wtbx·lse.co.uk·wdsm710·q106fm·q1019fm·duke.fm·935thelloyd Reuters 유가 기사는 [405]와 동일이라 제외; '
    'oilprice.com은 이미 참조 [454]; priceofoil.com은 실시간 호가 페이지라 제외; incomeinsider·Ackman TradingView·alpha-maven은 [431]과 동일 수치(CME 99.6%)라 제외; '
    'fxbrokertrust 99.9%는 단일 출처 수치로 범위 표기 유지·참조 제외; onebullex 93.5%는 이미 참조 [445]; fidelisfirst는 Stocktwits 인용 2차 집계라 제외; '
    'europesays·kitco Lagarde 기사는 Reuters 와이어 재보도라 제외; marketflux는 집계라 제외; htx·kucoin의 S&P 기사는 동일 CryptoSlate 원문 재보도라 제외; '
    'tftc·bitstream은 의견성 기사라 제외; theruckfilter는 145.1bp 수치가 기존 측정값과 달라 제외; newsquawk는 S&P 재확인에 그쳐 제외; talkmarkets는 주간 전망 개요라 제외; '
    'ING 11월 27일 Rates Spark는 S&P 결정 전 구 맥락이라 제외; businessinsurance AA·inshorts·byteseu AP·thechronicle·kdlg IRGC 기사는 [395]/[437]·[468]과 동일 주장 재보도라 제외; '
    'mena-intel-desk overnight brief는 집계라 제외; geopoliticsunplugged substack은 뉴스레터라 제외; Facebook reel은 소셜 게시물이라 제외; safety4sea는 이미 참조 [462]; '
    'exchange-rates.org는 환율 변환 페이지라 제외; Finnhub OANDA 11월 29일 일봉은 주말 프린트라 정산가 아님으로 제외; wise.com은 금요일 종가 구 값이라 제외; '
    'economies.com 1.0915는 07:15 UTC 구 값이라 제외; Facebook·Instagram 게시물은 소셜 게시물이라 제외; '
    '주: 분포 합계는 466개로 참조 465개보다 1개 많음 — 02:49 실행의 집계 오류 이월이며 기사별 점수가 JSON에 저장되지 않아 어느 항목인지 특정 불가, 평균·중앙값에는 영향 없음)')
m['average_score'] = 3.1
m['median_score'] = 3.0
# check: 2*45+3*350+4*46+5*16+6*7+7*2 = 1460; 1460/466 = 3.133 -> 3.1; median position 233.5 -> 3점

SUM_PARA = ("<p><strong>08:49 PST 갱신:</strong> 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉도 1.0935로 일치, 고가 1.09866·저가 1.09312; "
    "월요일 장중 1.0880–1.0894 범위, 최근 1.0880–1.0887 — exchange-rates.org 1.0880 (15:50 UTC)·1.0887 (15:35 UTC) — 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님; Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님). "
    "DXY ~104.38 (FXStreet [465] 이미 참조) — 20개월 고점 104.53 바로 아래, 달러 강세 지속. "
    "유가 장중 Brent 1월물 $96.15–$96.72 (+0.74–1.3%)·WTI $83.73–$84.20 (+0.78–1.4%) (1046 GMT Reuters [458]·Boston Report [467]·oilprice [454] — 모두 이미 참조) — 2% 기준 미달; 1월물 오늘 마지막 거래일, 2월물 Brent $91.33. "
    "<strong>Fed 1월 추가 인상 확률 하락 (신규): 12월 인상 확률은 금요일 PCE 발표 후 97.8%로 유지되나, 1월 2차 인상 확률은 58.4%로 하락 (전일 65.8%·1주 전 70.4%에서 하락)</strong> "
    "<a href='https://www.fxstreet.com/analysis/overheating-economy-meets-a-doubtful-market-fed-hike-odds-slip-for-january-202611301347' target='_blank'>[478]</a> — 12월 이후 경로 완화 신호, 12월 인상 확률 출처별 약 94–99% 범위 유지 (CME 99.6% [431]·예측시장 95–96% [150][151]·OIS 97% [445] — 모두 이미 참조). "
    "<strong>미국, 이라크·베네수엘라에 OPEC 이탈 권유 (신규, Reuters 보도): 미 행정부가 연초 OPEC 창립 멤버인 이라크·베네수엘라에 탈퇴를 권유했으나 양국 모두 거부; 이라크 석유부는 쿼터 상향 추진으로 선회, OPEC+ 감사치 5mb/d 미만을 거부하고 약 6mb/d 인정을 요구</strong> "
    "<a href='https://oilprice.com/Latest-Energy-News/World-News/US-Pushed-Iraq-and-Venezuela-to-Consider-Quitting-OPEC-Sources-Say.html' target='_blank'>[479]</a> — 이라크 쿼터 분쟁의 배경, 단일 출처 보도 수준으로 기록; OPEC+ 2027년 전체 쿼터는 6월까지 미정 유지. "
    "Lagarde 연설 원문 추가 확인 [471] (이미 참조) — Q3 GDP +0.4% q/q (Q2 +0.6%), 실업률 9월 6.5%, 10월 헤드라인 4.0% (에너지 21.0%), 코어 2.6%; ESRB 16:30 GMT 출석 결과 아직 미보도. "
    "프랑스 새 결정 없음 — S&P A+ 유지·전망 negative (강등 아님); OAT-Bund 장중 약 138.7bp (OAT 4.665%·Bund 3.278% [459] 이미 참조)로 금요일 종가 138bp와 사실상 동일. "
    "스페인 새 진전 없음 — 잠정 최종(PP 134·Vox 52·PSOE 116) 유지, 공식 결과(BOE 게재) 전. 호르무즈 신규 독립 확인 사건 없음 — IRGC 3척 기뢰 피격 주장은 [395]/[437]·[468]과 동일 주장의 재보도(AA·AP 경유)로 참조 제외, JMIC 확인 집계 17척 유지·72시간 신규 확인 공격 없음 [462] (이미 참조); 후티 Jeddah 항·가스시설 공격 주장도 사우디 확인 없어 미확인 유지; 연합군의 Ras Isa 공습·파키스탄 파병은 집계 브리프 경유라 참조 제외. "
    "<strong>Sodrak 동일 리비전 재확인 (08:50 PT, 크롤 16:50 UTC) — 평균 표기 3.34·중앙값 4.0·249개·범위 0–9, 분포 표시로 재계산 909/249 = 3.65 → 표기 평균과 0.31 불일치 (내부 모순) 유지; 중앙값 4.0 정합; 참조 목록 화면 표시 80개 vs 분포 249개로 부분 확인. 최종 통합 점수는 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → 3.4 유지.</strong> "
    "평균 3.1·중앙값 3.0 유지, 참조 463개 → 465개. 트리거 없음 — EUR/USD 박스권 하단 접촉이나 종가 기준 이탈 없음·유가 장중 +1.4% 이하로 2% 기준 미달·Fed 1월 확률 하락은 결정 아님·호르무즈 신규 확인 사건 없음으로 시장 트리거 기준 미달.</p>")

m['summary'] = insert_after_close(m['summary'], '<p><strong>07:49 PST 갱신:</strong>', '</p>', '\n' + SUM_PARA, name='json summary')

RMS_PARA = ("<p><strong>08:49 PST 재확인:</strong> 금요일 종가·정산가 변경 없음. 월요일 장중 EUR/USD 1.0880–1.0894 (최근 1.0880–1.0887, 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님). "
    "유가 장중 Brent $96.15–$96.72·WTI $83.73–$84.20 (+0.74–1.4%, 2% 기준 미달). Fed 1월 2차 인상 확률 58.4%로 하락 (전일 65.8%·1주 전 70.4%) — 12월 인상 확률 97.8% 유지, 12월 이후 경로 완화 신호. "
    "미국, 연초 이라크·베네수엘라에 OPEC 이탈 권유 (Reuters 보도, 양국 거부) — 이라크 쿼터 분쟁 배경. Lagarde 연설 원문 추가 확인 (Q3 GDP +0.4%·실업률 6.5%·10월 헤드라인 4.0%), ESRB 출석 결과 미보도. "
    "프랑스 OAT-Bund 장중 ~138.7bp로 종가와 사실상 동일. 호르무즈 신규 독립 확인 사건 없음 (IRGC 3척 주장은 동일 주장 재보도, 미확인 유지). 스페인 새 진전 없음. "
    "Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9) — 최종 통합 점수 3.4 유지. 내일(12월 1일) 유로존 플래시 HICP 발표 예정.</p>")
m['recent_market_summary'] = insert_after_close(m['recent_market_summary'], '<strong>07:49 PST 재확인:</strong>', '</p>', '\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>08:49 PST 갱신 — 트리거 없음: Fed 1월 인상 확률 하락·미국 OPEC 이탈 압박 보도·Sodrak 동일 리비전 재확인, 실질 움직임 없음:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "월요일 장중 EUR/USD 1.0880–1.0894 (최근 1.0880–1.0887 — exchange-rates.org 1.0880 (15:50 UTC)·1.0887 (15:35 UTC) — 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님; Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님). DXY ~104.38 (FXStreet [465] 이미 참조) — 20개월 고점 104.53 바로 아래; tradingwithishaan 주간 레벨 [447] (이미 참조) — 지지 1.0874·1.0815, 저항 1.0999·1.1064. "
    "<strong>Fed 1월 추가 인상 확률 하락 [478] (신규, FXStreet): 12월 인상 확률은 금요일 PCE 발표 후 97.8%로 유지되나, 1월 2차 인상 확률은 58.4%로 하락 (전일 65.8%·1주 전 70.4%에서 하락)</strong> — 12월 이후 경로 완화 신호; "
    "12월 인상 확률 출처별 약 94–99% 유지 (CME 99.6% [431]·예측시장 95–96% [150][151]·OIS 97% [445] — 모두 이미 참조), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 90–92K·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "<strong>미국, 이라크·베네수엘라에 OPEC 이탈 권유 [479] (신규, OilPrice 경유 Reuters 보도): 미 행정부가 연초 OPEC 창립 멤버인 이라크·베네수엘라에 탈퇴를 권유했으나 양국 모두 거부; 이라크 석유부는 쿼터 상향 추진으로 선회, OPEC+ 감사치 5mb/d 미만을 거부하고 약 6mb/d 인정을 요구</strong> — 이라크 쿼터 분쟁의 배경, 단일 출처 보도 수준으로 기록; "
    "OPEC+ 2027년 전체 쿼터는 6월까지 미정 유지 (이라크 저지로 핵심 쟁점 미합의 — Reuters [336]); 이라크, 쿼터 5.9mb/d 상향 협의 중 [458] (이미 참조). "
    "ECB 12월 인상 91–94.4% (OIS 94.4%) 유지; Lagarde 연설 원문 추가 확인 [471] (이미 참조) — Q3 GDP +0.4% q/q (Q2 +0.6%), 실업률 9월 6.5%, 10월 헤드라인 4.0% (에너지 21.0%), 코어 2.6%; ESRB 16:30 GMT 출석 결과 아직 미보도; 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%). "
    "프랑스: S&P A+ 유지·전망 negative 재확인 (강등 아님); OAT-Bund 장중 약 138.7bp (OAT 4.665%·Bund 3.278% [459] 이미 참조)로 금요일 종가와 사실상 동일 (장중 수치라 월요일 종가에서 재확인 필요). "
    "스페인 새 진전 없음 — 잠정 최종(PP 134·Vox 52·PSOE 116) 유지, 공식 결과(BOE 게재) 전이라 확정 아님. "
    "유가 장중 Brent 1월물 $96.15–$96.72 (+0.74–1.3%)·WTI $83.73–$84.20 (+0.78–1.4%) — 2% 기준 미달; 1월물 오늘 마지막 거래일, 2월물 Brent $91.33. "
    "호르무즈 신규 독립 확인 사건 없음 — IRGC 3척 기뢰 피격 주장은 [395]/[437]·[468]과 동일 주장의 재보도(AA·AP 경유)로 참조 제외; CENTCOM의 11월 29일 기뢰 부설 무인정 격추 확인은 [462] 이미 참조; 후티 Jeddah 항·동부 가스시설 2곳 공격 주장도 사우디 확인 없어 미확인 유지; 연합군의 Ras Isa 공습·파키스탄 파병은 집계 브리프 경유라 참조 제외; 호르무즈 통과량 2023년 주간 평균의 2.8% (IMF PortWatch, [450] 이미 참조). "
    "<strong>Sodrak 동일 리비전 재확인 (08:50 PT, 크롤 16:50 UTC) — 평균 표기 3.34·중앙값 4.0·249개·범위 0–9, 분포 표시로 재계산 909/249 = 3.65 → 표기 평균과 0.31 불일치 (내부 모순) 유지; 중앙값 4.0 정합; 참조 목록 화면 표시 80개 vs 분포 249개로 부분 확인 — 최종 통합 점수 3.4 유지.</strong> "
    "주: 분포 합계 466개는 참조 465개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 없음.")
c['other_key_points'].append(OTHER_PT)

# factors / events by prefix
def find_factor(lst, prefix):
    for i, f in enumerate(lst):
        if f.startswith(prefix):
            return i
    raise AssertionError('not found: ' + prefix)
i = find_factor(c['eur_usd_down_factors'], '<strong>호르무즈 미확인 주장 확산')
c['eur_usd_down_factors'][i] += (" 08:49 PT: IRGC 3척 기뢰 피격 주장(AA·AP 경유 businessinsurance·byteseu·thechronicle·kdlg 재보도)은 [395]/[437]·[468]과 동일 주장의 재보도로 참조 제외 — 선박명·국적·선원 상태 미공개로 독립 확인 불가, 미확인 유지; "
    "JMIC 확인 집계 17척 유지, 72시간 신규 확인 공격 없음 [462] (이미 참조); 후티 Jeddah 항·동부 가스시설 2곳 공격 주장도 사우디 확인 없어 미확인 유지; 연합군의 Ras Isa 공습·파키스탄 파병은 MENA Intel Desk overnight brief 경유 집계라 참조 제외; 호르무즈 통과량 2023년 주간 평균의 2.8% (IMF PortWatch, [450] 이미 참조).")
i = find_factor(c['eur_usd_up_factors'], '<strong>1월 추가 인상 확률')
c['eur_usd_up_factors'][i] += (" 08:49 PT — 1월 2차 인상 확률 58.4%로 하락 (전일 65.8%·1주 전 70.4%에서 하락), 12월 인상 확률은 금요일 PCE 발표 후 97.8% 유지 "
    "<a href='https://www.fxstreet.com/analysis/overheating-economy-meets-a-doubtful-market-fed-hike-odds-slip-for-january-202611301347' target='_blank'>[478]</a> — 12월 이후 경로 완화 신호; 3월까지 2회 인상 가격 반영·mid-2027 3회 ~90%는 fidelisfirst/Stocktwits 인용 2차 집계라 참조 제외.")
i = find_factor(c['eur_usd_up_factors'], '<strong>ECB 12월 인상 컨센서스')
c['eur_usd_up_factors'][i] += (" Lagarde 연설 원문 추가 확인 — Q3 GDP +0.4% q/q (Q2 +0.6%), 실업률 9월 6.5%, 10월 헤드라인 4.0% (에너지 21.0%), 코어 2.6% "
    "<a href='https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.en.html' target='_blank'>[471]</a> (이미 참조); ESRB 16:30 GMT 출석 결과 아직 미보도; 12월 17일 인상 확률 91–94.4% 유지.")
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>OPEC+ 42차 각료회의 결과'):
        c['major_economic_events'][i] = e + (" 08:49 PT — 미국, 연초 이라크·베네수엘라에 OPEC 이탈 권유 (Reuters 보도, 금요일) — 미 행정부가 OPEC 창립 멤버인 이라크·베네수엘라에 탈퇴를 권유했으나 양국 모두 거부; 이라크 석유부는 쿼터 상향 추진으로 선회, OPEC+ 감사치 5mb/d 미만을 거부하고 약 6mb/d 인정을 요구 "
            "<a href='https://oilprice.com/Latest-Energy-News/World-News/US-Pushed-Iraq-and-Venezuela-to-Consider-Quitting-OPEC-Sources-Say.html' target='_blank'>[479]</a> — 이라크 쿼터 분쟁의 배경, 단일 출처 보도 수준으로 기록.")
        break
else:
    raise AssertionError('OPEC event not found')
for i, e in enumerate(c['major_economic_events']):
    if e.startswith('<strong>독일 11월 CPI·유로존 플래시 HICP'):
        c['major_economic_events'][i] = e + (" 08:49 PT — 유로존 플래시 HICP 내일 12월 1일 10:00 UTC 발표 예정 (컨센서스 3.9%, 10월 4.0%); Lagarde 연설 원문 추가 확인 — Q3 GDP +0.4% q/q, 실업률 9월 6.5%, 10월 헤드라인 4.0% (에너지 21.0%), 코어 2.6% "
            "<a href='https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.en.html' target='_blank'>[471]</a> (이미 참조); ESRB 16:30 GMT 출석 결과 아직 미보도.")
        break
else:
    raise AssertionError('CPI event not found')

json.dump(d, open('eurusd-report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('JSON done: refs 465, avg 3.1, median 3.0, report_date 2026-11-30')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-30 07:49 PST', '2026-11-30 08:49 PST', cnt=1, name='report ts')
h = rep(h, old_dist, m['score_distribution'], name='html dist')
h = rep(h, '참조 기사 463개', '참조 기사 465개', name='html ref count')
h = insert_after_close(h, '<p><strong>07:49 PST 갱신:</strong>', '</p>', '\n' + SUM_PARA, name='html summary')
h = insert_after_close(h, '<li><strong>07:49 PST 재확인:</strong>', '</li>', '\n<li>' + RMS_PARA[3:-4] + '</li>', name='html RMS card')
h = insert_after_close(h, '<li><strong>07:49 PST 갱신 — 트리거 없음:', '</li>', '\n<li>' + OTHER_PT + '</li>', name='html other card')
# refs <ol>: append new <li>s before </ol> of refs section
ri = h.find('<section class="card refs">')
assert ri > 0, 'refs section not found'
oe = h.find('</ol>', ri)
assert oe > 0, 'refs </ol> not found'
seg = h[ri:oe]
assert seg.count('<li>') == 463, f"refs ol li count {seg.count('<li>')}"
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h[:oe] + new_lis.rstrip('\n') + '\n' + h[oe:]
# Hormuz factor li
h = insert_after_close(h, '<li><strong>호르무즈 미확인 주장 확산', '</li>',
    " 08:49 PT: IRGC 3척 기뢰 피격 주장(AA·AP 경유 businessinsurance·byteseu·thechronicle·kdlg 재보도)은 [395]/[437]·[468]과 동일 주장의 재보도로 참조 제외 — 선박명·국적·선원 상태 미공개로 독립 확인 불가, 미확인 유지; "
    "JMIC 확인 집계 17척 유지, 72시간 신규 확인 공격 없음 [462] (이미 참조); 후티 Jeddah 항·동부 가스시설 2곳 공격 주장도 사우디 확인 없어 미확인 유지; 연합군의 Ras Isa 공습·파키스탄 파병은 MENA Intel Desk overnight brief 경유 집계라 참조 제외; 호르무즈 통과량 2023년 주간 평균의 2.8% (IMF PortWatch, [450] 이미 참조).", name='html Hormuz factor')
# Jan-odds factor li
h = insert_after_close(h, '<li><strong>1월 추가 인상 확률', '</li>',
    " 08:49 PT — 1월 2차 인상 확률 58.4%로 하락 (전일 65.8%·1주 전 70.4%에서 하락), 12월 인상 확률은 금요일 PCE 발표 후 97.8% 유지 "
    "<a href='https://www.fxstreet.com/analysis/overheating-economy-meets-a-doubtful-market-fed-hike-odds-slip-for-january-202611301347' target='_blank'>[478]</a> — 12월 이후 경로 완화 신호; 3월까지 2회 인상 가격 반영·mid-2027 3회 ~90%는 fidelisfirst/Stocktwits 인용 2차 집계라 참조 제외.", name='html JanOdds factor')
# ECB up factor li
h = insert_after_close(h, '<li><strong>ECB 12월 인상 컨센서스', '</li>',
    " Lagarde 연설 원문 추가 확인 — Q3 GDP +0.4% q/q (Q2 +0.6%), 실업률 9월 6.5%, 10월 헤드라인 4.0% (에너지 21.0%), 코어 2.6% "
    "<a href='https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.en.html' target='_blank'>[471]</a> (이미 참조); ESRB 16:30 GMT 출석 결과 아직 미보도; 12월 17일 인상 확률 91–94.4% 유지.", name='html ECB factor')
# OPEC event li
h = insert_after_close(h, '<li><strong>OPEC+ 42차 각료회의 결과', '</li>',
    " 08:49 PT — 미국, 연초 이라크·베네수엘라에 OPEC 이탈 권유 (Reuters 보도, 금요일) — 미 행정부가 OPEC 창립 멤버인 이라크·베네수엘라에 탈퇴를 권유했으나 양국 모두 거부; 이라크 석유부는 쿼터 상향 추진으로 선회, OPEC+ 감사치 5mb/d 미만을 거부하고 약 6mb/d 인정을 요구 "
    "<a href='https://oilprice.com/Latest-Energy-News/World-News/US-Pushed-Iraq-and-Venezuela-to-Consider-Quitting-OPEC-Sources-Say.html' target='_blank'>[479]</a> — 이라크 쿼터 분쟁의 배경, 단일 출처 보도 수준으로 기록.", name='html OPEC event')
# CPI event li
h = insert_after_close(h, '<li><strong>독일 11월 CPI·유로존 플래시 HICP', '</li>',
    " 08:49 PT — 유로존 플래시 HICP 내일 12월 1일 10:00 UTC 발표 예정 (컨센서스 3.9%, 10월 4.0%); Lagarde 연설 원문 추가 확인 — Q3 GDP +0.4% q/q, 실업률 9월 6.5%, 10월 헤드라인 4.0% (에너지 21.0%), 코어 2.6% "
    "<a href='https://www.ecb.europa.eu/press/key/date/2026/html/ecb.sp261130~d2ee564cfe.en.html' target='_blank'>[471]</a> (이미 참조); ESRB 16:30 GMT 출석 결과 아직 미보도.", name='html CPI event')
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-30 07:49 PST', '2026-11-30 08:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 07:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 08:49 PST 확인)', name='index h2')
BRIEF = ("<li><strong>11/30 08:49 재확인 — Fed 1월 인상 확률 하락·미국 OPEC 이탈 압박 보도·Sodrak 동일 리비전 재확인, 트리거 없음</strong> — 금요일 종가·정산가 변경 없음. 월요일 장중 EUR/USD 1.0880–1.0894 (최근 1.0880–1.0887 — exchange-rates.org 1.0880 (15:50 UTC) — 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님). DXY ~104.38. 유가 장중 Brent 1월물 $96.15–$96.72 (+0.74–1.3%)·WTI $83.73–$84.20 (+0.78–1.4%) — 2% 기준 미달; 1월물 오늘 마지막 거래일. "
    "<strong>Fed 1월 2차 인상 확률 58.4%로 하락 (전일 65.8%·1주 전 70.4%) — 12월 인상 확률 97.8% 유지, 12월 이후 경로 완화 신호.</strong> "
    "<strong>미국, 연초 이라크·베네수엘라에 OPEC 이탈 권유 (Reuters 보도, 양국 거부) — 이라크 쿼터 분쟁 배경.</strong> "
    "Lagarde 연설 원문 추가 확인 (Q3 GDP +0.4%·실업률 6.5%·10월 헤드라인 4.0%), ESRB 출석 결과 미보도. 프랑스: S&P A+ 유지·전망 negative (강등 아님); OAT-Bund 장중 약 138.7bp로 금요일 종가 138bp와 사실상 동일. "
    "스페인 새 진전 없음 — 잠정 최종(PP 134·Vox 52·PSOE 116) 유지. OPEC+ 새 결정 없음 — Q1 동결 유지·2027년 전체 쿼터 6월까지 미정. 호르무즈 신규 독립 확인 사건 없음 — IRGC 3척 주장은 동일 주장 재보도, 미확인 유지. "
    "<strong>Sodrak 동일 리비전 재확인 (08:50 PT, 크롤 16:50 UTC) — 평균 표기 3.34·중앙값 4.0·249개·범위 0–9, 분포 표시로 재계산 909/249 = 3.65 → 표기 평균과 0.31 불일치 (내부 모순) 유지; 중앙값 4.0 정합. 최종 통합 점수는 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → 3.4 유지.</strong> "
    "트리거 없음 — 브리프 미발행.</li>")
idx = rep(idx, '<h2>브리프 (최신순)</h2>\n<ul>\n', '<h2>브리프 (최신순)</h2>\n<ul>\n' + BRIEF + '\n', name='index brief insert')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
feed = rep(feed, 'Mon, 30 Nov 2026 15:49:00 GMT', 'Mon, 30 Nov 2026 16:49:00 GMT', cnt=2, name='feed dates')
NEW_DESC = ("EUR/USD 1.0935 (2026-11-27 금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉 종가도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주간 1.088–1.100 박스권). Brent 1월물 $95.44 (금요일 정산 기준, -1.2%, 주간 +3.1%, 11월 첫 주간 상승). WTI $83.08 (금요일 정산, -0.7%, 주간 -0.4%, 4주 연속 주간 하락 — WSJ). "
    "OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 일일 종가 기준; Boursorama/Reuters 종가 기준 약 144bp라는 별도 추정치는 측정 기준 차이; Finimize는 ~143bp로 보도). "
    "08:49 PST 재확인 — Fed 1월 인상 확률 하락·미국 OPEC 이탈 압박 보도·Sodrak 동일 리비전 재확인, 트리거 없음: 금요일 종가·정산가 변경 없음, 월요일 새 정산 없음. EUR/USD 1.0935 (금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉도 2026-11-27 종가 1.0935로 일치, 고가 1.09866·저가 1.09312; 월요일 장중 1.0880–1.0894 범위, 최근 1.0880–1.0887 — exchange-rates.org 1.0880 (15:50 UTC), FXStreet 1.0887 (Lagarde 청문회 후, -0.4% 일간) — 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님 — 정산가 아님; Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님). "
    "DXY ~104.38 (FXStreet — 20개월 고점 104.53 바로 아래, 월간 +2.2% 전망). "
    "<strong>Fed 1월 추가 인상 확률 하락 (FXStreet): 12월 인상 확률은 금요일 PCE 발표 후 97.8%로 유지되나, 1월 2차 인상 확률은 58.4%로 하락 (전일 65.8%·1주 전 70.4%에서 하락)</strong> — 12월 이후 경로 완화 신호; 12월 인상 확률 출처별 약 94–99% 유지 (CME 99.6%·예측시장 95–96%·OIS 97% — 출처·시점별 차이로 범위 유지), FOMC 블랙아웃 진행 중 — 12월 4일 NFP(예상 90–92K·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "<strong>미국, 이라크·베네수엘라에 OPEC 이탈 권유 (OilPrice 경유 Reuters 보도): 미 행정부가 연초 OPEC 창립 멤버인 이라크·베네수엘라에 탈퇴를 권유했으나 양국 모두 거부; 이라크 석유부는 쿼터 상향 추진으로 선회, OPEC+ 감사치 5mb/d 미만을 거부하고 약 6mb/d 인정을 요구</strong> — 이라크 쿼터 분쟁의 배경, 단일 출처 보도 수준으로 기록; OPEC+ 2027년 전체 쿼터는 6월까지 미정 유지. "
    "Lagarde 연설 원문 추가 확인 — Q3 GDP +0.4% q/q (Q2 +0.6%), 실업률 9월 6.5%, 10월 헤드라인 4.0% (에너지 21.0%), 코어 2.6%; ESRB 16:30 GMT 출석 결과 아직 미보도; ECB 12월 17일 인상 확률 91–94.4% 유지; 유로존 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%, 10월 4.0%). "
    "프랑스 새 결정 없음 — S&P 결정은 A+ 유지·전망 negative (강등 아님); OAT-Bund 장중 약 138.7bp (OAT 4.665%·Bund 3.278%)로 금요일 종가 138bp와 사실상 동일 (장중 수치라 월요일 종가에서 재확인 필요); PLF 상원 표결 12-09, 의회 헌법 기한 12-17. "
    "스페인 새 진전 없음 — 잠정 최종(PP 134·Vox 52·PSOE 116) 유지, 공식 결과(BOE 게재) 전이라 확정 아님. "
    "월요일 장중 Brent 1월물 $96.15–$96.72 (+0.74–1.3%)·WTI $83.73–$84.20 (+0.78–1.4%) — 2% 기준 미달; 1월물 오늘 마지막 거래일, 2월물 Brent $91.33. "
    "호르무즈 신규 독립 확인 사건 없음 — IRGC 3척 기뢰 피격 주장은 동일 주장의 재보도(AA·AP 경유)로 미확인 주장 유지 (선박명·국적·선원 상태 미공개); CENTCOM은 11월 29일 기뢰 부설 시도 무인정을 격추했다고 확인하고 주요 항로는 기뢰가 없다고 밝혔으며, 이란 해군의 유조선 나포 주장도 부인 — CENTCOM 발표도 당사자 발표 수준으로 기록; 후티 Jeddah 항·동부 가스시설 2곳 공격 주장도 사우디 확인 없어 미확인 유지; Jazan 정유소 피격은 11월 26일 Reuters 확인 사건; 호르무즈 통과량 2023년 주간 평균의 2.8% (IMF PortWatch). "
    "<strong>Sodrak 동일 리비전 재확인 (08:50 PT, 크롤 16:50 UTC) — 평균 표기 3.34·중앙값 4.0·249개·범위 0–9, 분포 표시로 재계산 909/249 = 3.65 → 표기 평균과 0.31 불일치 (내부 모순) 유지; 중앙값 4.0 정합; 참조 목록 화면 표시 80개 vs 분포 249개로 부분 확인. 최종 통합 점수는 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → 3.4 유지.</strong> "
    "10월 PCE 헤드라인 3.8% y/y, 코어 3.3% y/y. 다음 촉매: 유로존 플래시 HICP 12-01, 미국 NFP 12-04, Fed 12-09, ECB 12-17, 11월 PCE 12-23. 장중 가격과 정산 가격은 구분해 표기합니다.")
NEW_DESC = NEW_DESC.replace('&', '&amp;')
assert NEW_DESC.count('<strong>') == NEW_DESC.count('</strong>') == 3, NEW_DESC.count('<strong>')
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '07:49 PST 재확인' in old_inner, 'snapshot desc anchor missing'
feed = feed[:di+len('<description>')] + NEW_DESC + feed[dj:]
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-30 07:49 PST', '2026-11-30 08:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '<strong>비교 기준일:</strong> A 2026-11-30 · B 2026-11-30 · <strong>최근 재확인:</strong> 2026-11-30 07:49 PT — Sodrak 새 리비전 확인 (평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9; 표기 평균-분포 불일치 지적) · A 평균 3.1 유지, 최종 통합 3.4 유지 (자세한 기록은 맨 아래 변경 로그)',
    '<strong>비교 기준일:</strong> A 2026-11-30 · B 2026-11-30 · <strong>최근 재확인:</strong> 2026-11-30 08:49 PT — Sodrak 동일 리비전 재확인 (평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9, 크롤 16:50 UTC; 변경 없음) · A 평균 3.1 유지, 최종 통합 3.4 유지 (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
cmp_ = rep(cmp_,
    '(보고서 날짜 표기는 2026-11-30; 2026-11-30 15:52 UTC 크롤 기준 새 리비전 확인 — 평균 표기 3.34·분포 재계산 3.65·249개 기사; 갱신 시각·리비전 수는 이번 가져오기 화면에 표시되지 않음)',
    '(보고서 날짜 표기는 2026-11-30; 2026-11-30 16:50 UTC 크롤 기준 동일 리비전 재확인 — 평균 표기 3.34·분포 재계산 3.65·249개 기사, 변경 없음; 갱신 시각·리비전 수는 이번 가져오기 화면에 표시되지 않음)', name='compare hero sub')
cmp_ = rep(cmp_, '참조 455개 → 463개).</p>',
    '참조 455개 → 463개). (08:49 동일 리비전 재확인 — 평균 표기 3.34·분포 재계산 3.65·중앙값 4.0·249개·범위 0–9, 변경 없음; A 평균 3.1 유지, 참조 463개 → 465개; 최종 통합 3.4 유지).</p>', name='compare conclusion')
cmp_ = rep(cmp_, '가 다음 시험대.</p>',
    '가 다음 시험대. 08:49 현재 월요일 장중 EUR/USD 1.0880–1.0894 (박스권 하단 1.088 접촉, 종가 기준 이탈 없음), Brent 1월물 $96.15–$96.72·WTI $83.73–$84.20 장중 반등 (+0.74–1.4%, 2% 기준 미달), Fed 1월 2차 인상 확률 58.4%로 하락 (12월 97.8% 유지), 미국 OPEC 이탈 압박은 연초 일로 신규 결정 아님 — 내일 유로존 플래시 HICP (컨센서스 3.9%)가 다음 시험대.</p>', name='compare trading view')

def replace_row(s, label, new_a=None, new_b=None, new_c=None):
    pat = re.compile(r'(<tr><td>' + re.escape(label) + r'</td><td>)(.*?)(</td><td>)(.*?)(</td><td>)(.*?)(</td></tr>)', re.S)
    mm = pat.search(s)
    assert mm, f'row not found: {label}'
    a = new_a if new_a is not None else mm.group(2)
    b = new_b if new_b is not None else mm.group(4)
    cc = new_c if new_c is not None else mm.group(6)
    return s[:mm.start()] + mm.group(1) + a + mm.group(3) + b + mm.group(5) + cc + mm.group(7) + s[mm.end():]

cmp_ = replace_row(cmp_, '보고서 날짜',
    new_b='2026-11-30 (08:49 실행 크롤 2026-11-30 16:50 UTC 확인 — 동일 리비전 재확인, 변경 없음 (평균 표기 3.34·분포 재계산 3.65·249개); 독일 11월 CPI 실제 발표치·Lagarde 청문회 실제 발언은 이벤트 행에 미반영 — 시점 낙후 유지; 11월 30일~12월 4일 주간 전망·스페인 결과·OPEC+ 실패·프랑스 침체 반영)',
    new_c='<span class="ok">날짜 일치</span> — A·B 모두 2026-11-30 (A는 07:49 갱신에서 report_date를 2026-11-27에서 2026-11-30으로 교체; 08:49 동일 날짜 유지)')
cmp_ = replace_row(cmp_, '심리 점수',
    new_a='평균 3.1 · 중앙값 3.0 · 범위 2–7 · 기사 465개 (08:49 갱신: FXStreet Fed 1월 인상 확률 하락·OilPrice/Reuters 미국 OPEC 이탈 압박 2개 추가; baystreet Reuters 유가 기사는 [458]과 동일 Reuters 와이어라 제외; wtbx·lse.co.uk·wdsm710·q106fm·q1019fm·duke.fm·935thelloyd Reuters 유가 기사는 [405]와 동일이라 제외; oilprice.com은 이미 참조 [454]; priceofoil.com은 실시간 호가 페이지라 제외; incomeinsider·Ackman TradingView·alpha-maven은 [431]과 동일 수치(CME 99.6%)라 제외; fxbrokertrust 99.9%는 단일 출처 수치로 범위 표기 유지·참조 제외; onebullex 93.5%는 이미 참조 [445]; fidelisfirst는 Stocktwits 인용 2차 집계라 제외; europesays·kitco Lagarde 기사는 Reuters 와이어 재보도라 제외; marketflux는 집계라 제외; htx·kucoin의 S&P 기사는 동일 CryptoSlate 원문 재보도라 제외; tftc·bitstream은 의견성 기사라 제외; theruckfilter는 145.1bp 수치가 기존 측정값과 달라 제외; newsquawk는 S&P 재확인에 그쳐 제외; talkmarkets는 주간 전망 개요라 제외; ING 11월 27일 Rates Spark는 S&P 결정 전 구 맥락이라 제외; businessinsurance AA·inshorts·byteseu AP·thechronicle·kdlg IRGC 기사는 [395]/[437]·[468]과 동일 주장 재보도라 제외; mena-intel-desk overnight brief는 집계라 제외; geopoliticsunplugged substack은 뉴스레터라 제외; Facebook reel은 소셜 게시물이라 제외; safety4sea는 이미 참조 [462]; exchange-rates.org는 환율 변환 페이지라 제외; Finnhub OANDA 11월 29일 일봉은 주말 프린트라 정산가 아님으로 제외; wise.com은 금요일 종가 구 값이라 제외; economies.com 1.0915는 07:15 UTC 구 값이라 제외; Facebook·Instagram 게시물은 소셜 게시물이라 제외; 주: 분포 합계 466개는 참조 465개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)',
    new_b='평균 표기 <strong>3.34</strong> · 중앙값 <strong>4.0</strong> · 범위 0–9 · 분석 기사 249개 · 점수 분포 표시 — 0점 1·1점 31·2점 42·3점 42·4점 32·5점 76·6점 19·7점 4·9점 2 = 249개, 합계 909/249 = 3.65 → <strong>표기 평균 3.34와 불일치 (0.31 차이)</strong>; 중앙값 4.0 정합 (08:49 동일 리비전 재확인, 크롤 16:50 UTC; 07:49 새 리비전 확인; 00:49 버전의 92개·평균 3.74에서 교체됨)',
    new_c='<span class="warn">B 평균 불일치</span> — 분포 재계산 3.65 vs 표기 3.34 (내부 모순); 중앙값 4.0 정합. 최종 대표값은 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → <strong>3.4</strong> (08:49 동일 리비전 재확인으로 유지; 표기 3.34 기준이면 3.2)')
cmp_ = replace_row(cmp_, '내부 정합성',
    new_a='분포 합계 466개 vs 표기 기사 수 465개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.1·중앙값 3.0 재계산 정합 (1460/466 = 3.13 → 3.1)',
    new_c='<span class="warn">A 정합 · B 평균 불일치</span> — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 평균 표기-분포 불일치 지적 (중앙값 정합). B의 기사 수 92개→249개 교체는 07:49 새 리비전으로 기록, 08:49 동일 리비전 재확인; 참조 목록 잘림은 확인 불가로 기록')
cmp_ = replace_row(cmp_, '방법론 메모',
    new_b='00:49→07:49 PT 사이 92개→249개로 교체, 평균 3.74→3.34(표기)·3.65(분포 재계산)·중앙값 4.0 유지·범위 1–9→0–9 — 분포 표시로 중앙값 정합 확인, 평균은 표기-분포 불일치 (909/249 = 3.65); 08:49 동일 리비전 재확인 (크롤 16:50 UTC), 변경 없음',
    new_c='<span class="warn">교체 확인 · 평균 불일치</span> — 92개→249개로 교체, 중앙값 4.0 유지; 표기 평균 3.34는 분포 재계산 3.65와 불일치 (표본 교체 효과 + 표기 오류 가능성); 08:49 동일 리비전 재확인')
cmp_ = replace_row(cmp_, 'EUR/USD 가격 기준',
    new_b='1.0880 지지선 재시험 위협·1.1000/1.0950 저항선 돌파 없으면 하락 압력 지속 — 주간 마감 표기 1.0932는 Capital Street FX 계열 프린트로 우리 기준 종가 1.0935와 제공자 차이; 1.095 지지선 붕괴 시 1.075 하락 위험, 일일 종가 1.1050 상회 시 단기 매도 청산 (06:49 동일 리비전 재확인 — 본문 전체 확인됨; 1.0850/1.0800 추가 하락 가능성 서술 일치; 스페인 결과로 1.0913까지 하락했다는 Sodrak 서술은 월요일 장중 범위 1.0891–1.0920과 정합; 월요일 장중 1.0891–1.0920 범위 유지, Finnhub 11월 29일 일봉 저가 1.08832로 1.088 지지선 바로 위 (05:49 실행의 1.08884에서 재집계 수정)) (07:49 새 리비전 — 1.0880 지지·1.0900/1.0800 하향 목표·1.0943 피벗·1.0972(4H 50 EMA) 저항 제시; "1.0880에서 회복해 1.0950 이상 시도" 서술은 시점 불명확 — 월요일 장중 고점 ~1.0947, 금요일 종가 1.0935) (08:49 동일 리비전 재확인 — 월요일 장중 1.0880–1.0894, 1.088 박스권 하단 접촉이나 종가 기준 결정적 이탈 없음; Finnhub 11월 29일 일봉 저가는 1.0864로 재집계 수정 — 주말 프린트, 정산가 아님)',
    new_c='<span class="bad">B stale 지속</span> — 1.0950 매도 목표는 새 리비전에서 미등장 (구 지적은 해당 버전 기준 유지); 1.0943/1.0972 저항은 월요일 장중 범위와 정합. 가격 기준은 A(종가 1.0935) 채택; 1.0932 마감 표기는 제공자 차이; 08:49 장중 1.0880은 박스권 하단 접촉이나 종가 기준 이탈 아님')
cmp_ = replace_row(cmp_, '핵심 거시 (PCE·Fed)',
    new_b='코어 PCE 3.3% (예상 상회), Q3 GDP 4.3%, Shinyoung Fed 12월 +25bp·1분기 추가 1회 → 4.25–4.50% 전망 (단일 기관 전망의 단정적 서술), United Fidelity Bank 파산(2024년 이후 최대, AP·CNN·FDIC 확인 — 사건 자체 확인됨), 이란 리알 급락 (Investing.com 인용), 프랑스 Q3 -0.2% 기술적 침체, 스페인 총선 PP+Vox 과반 (정치 불확실성), OPEC+ 2027년 합의 실패, S&P 500 조정 국면이나 \'일시적 조정\' 평가 (07:49 새 리비전도 Q3 GDP 4.3%·프랑스 침체·스페인 결과·OPEC+ 실패 유지; Fed 12월 인상 확률은 이벤트 행에 99.9% 단일 수치로 표기 — 범위 표기 정정 유지) (08:49 동일 리비전 재확인 — Fed 1월 추가 인상 64% 서술은 FXStreet 기준 58.4%로 하락해 시점 낙후; 미국 OPEC 이탈 압박(Reuters)은 Sodrak OPEC+ 서술에 미반영)',
    new_c='<span class="ok">대체로 일치</span> — Q3 GDP 4.3%는 BEA 2차 추정치와 일치; 프랑스 침체·스페인 결과·OPEC+ 실패는 양쪽 모두 반영. United Fidelity 파산은 우리 보고서가 AP·CNN·FDIC로 독립 확인해 참조 [333]. 이란 리알 주장은 Sodrak 인용 수준으로만 기록; DXY \'10년 만의 최강 월간 상승률\'·S&P 500 11.6% 하락 수치는 새 리비전에서 미등장 (구 버전 지적은 해당 버전 기준 유지); Morgan Stanley 1.08·$332bn은 새 리비전에서도 소멸; 08:49 신규 — Fed 1월 인상 64%→58.4% 하락 미반영, 미국 OPEC 이탈 압박 미반영')
cmp_ = replace_row(cmp_, 'ECB',
    new_b='Lagarde 청문회 11월 30일 15:30 CET 실시 — "측정된 접근" 유지, 2026년 성장 상향 전망, 물가 상방·성장 하방 리스크 병기 (ECB 연설 원문); 단, Sodrak 이벤트 행은 여전히 청문회 프리뷰 문구로 실제 발언 미반영 — 시점 낙후. 스페인·프랑스 11월 물가 예상 하회로 ECB 인상 압박 완화, 프랑스 Q3 GDP 하향 수정·독일 11월 실업률 상승 (B 요약 인용) (08:49 동일 리비전 재확인 — Lagarde 연설 원문 추가 확인: Q3 GDP +0.4% q/q, 실업률 9월 6.5%, 10월 헤드라인 4.0% (에너지 21.0%), 코어 2.6%; Sodrak 이벤트 행은 여전히 청문회 프리뷰 문구로 실제 발언 미반영 — 시점 낙후 유지; ESRB 16:30 GMT 출석 결과 아직 미보도)')
# critique section: append new items after last </li> in the section
crit_start = cmp_.find('<h2>🔍 비판</h2>')
assert crit_start > 0, 'critique section not found'
crit_end = cmp_.find('</section>', crit_start)
assert crit_end > 0, 'critique section end not found'
last_li = cmp_.rfind('</li>', crit_start, crit_end)
assert last_li > 0, 'critique last li not found'
NEW_CRITS = (
    '\n<li><strong>Fed 1월 추가 인상 64% 서술 시점 낙후(신규, 08:49):</strong> Sodrak 본문은 1월 추가 인상 확률을 64%로 서술하나, FXStreet 기준 CME 1월 2차 인상 확률은 58.4%로 하락 (전일 65.8%·1주 전 70.4%에서 하락) — 12월 인상 확률 97.8%는 유지, 1월 경로 완화 신호 미반영 <a href=\'https://www.fxstreet.com/analysis/overheating-economy-meets-a-doubtful-market-fed-hike-odds-slip-for-january-202611301347\' target=\'_blank\'>[478]</a>.</li>'
    '\n<li><strong>미국 OPEC 이탈 압박 미반영(신규, 08:49):</strong> Reuters 보도(금요일) — 미국 행정부가 연초 이라크·베네수엘라에 OPEC 이탈을 권유했으나 양국 모두 거부; 이라크 석유부는 쿼터 상향 추진으로 선회, OPEC+ 감사치 5mb/d 미만을 거부하고 약 6mb/d 인정을 요구 — Sodrak OPEC+ 서술은 2027년 합의 실패만 반영하고 이탈 압박은 미언급. 이라크 쿼터 분쟁의 배경 설명으로 채택 (단일 출처 보도 수준으로 기록) <a href=\'https://oilprice.com/Latest-Energy-News/World-News/US-Pushed-Iraq-and-Venezuela-to-Consider-Quitting-OPEC-Sources-Say.html\' target=\'_blank\'>[479]</a>.</li>'
    '\n<li><strong>EUR/USD 1.0880 접촉 — Sodrak 1.0880 경고와 정합(신규, 08:49):</strong> 월요일 장중 1.0880–1.0894로 박스권 하단 1.088에 접촉했으나 종가 기준 결정적 이탈은 아님 — Sodrak의 "1.0880 아래 결정적 하향 돌파 시 추가 하락" 경고와 정합, 아직 발동 안 됨. Finnhub 11월 29일 일봉 저가 1.0864는 주말 프린트 재집계로 정산가 아님.</li>'
    '\n<li><strong>Lagarde 청문회 실제 발언 미반영 지속(신규, 08:49):</strong> ECB 연설 원문 추가 확인 — Q3 GDP +0.4% q/q, 실업률 9월 6.5%, 10월 헤드라인 4.0% (에너지 21.0%), 코어 2.6% — Sodrak 이벤트 행은 여전히 청문회 프리뷰 문구로 실제 발언 미반영 (07:49 지적 유지).</li>'
)
cmp_ = cmp_[:last_li+len('</li>')] + NEW_CRITS + cmp_[last_li+len('</li>'):]
# correction table: insert new rows before </table> of the 정정표 table
ct = cmp_.find('✏️ 정정표')
assert ct > 0, 'correction table heading not found'
te = cmp_.find('</table>', ct)
assert te > 0, 'correction table end not found'
NEW_ROWS = (
    '<tr><td>Sodrak Fed 1월 추가 인상 확률 (08:49)</td><td>본문 "1월 추가 인상 64%" 서술</td><td><strong>정정:</strong> FXStreet 기준 CME 1월 2차 인상 확률은 58.4%로 하락 (전일 65.8%·1주 전 70.4%에서 하락) — 12월 97.8%는 유지, 1월 경로 완화 신호. Sodrak 64% 서술은 시점 낙후.</td></tr>\n'
    '<tr><td>Sodrak OPEC+ 서술 — 미국 이탈 압박 (08:49)</td><td>OPEC+ 2027년 합의 실패만 반영, 이탈 압박 미언급</td><td><strong>정정:</strong> Reuters 보도(금요일) — 미국 행정부가 연초 이라크·베네수엘라에 OPEC 이탈을 권유했으나 양국 거부; 이라크는 쿼터 상향 추진으로 선회, 감사치 5mb/d 미만 거부·약 6mb/d 인정 요구. 이라크 쿼터 분쟁의 배경으로 추가 기록 (단일 출처 보도 수준).</td></tr>\n'
)
cmp_ = cmp_[:te] + NEW_ROWS + cmp_[te:]
# log section: insert new entry before 정정표 h3
LOG = ('<div class="alert"><strong>08:49 PST 갱신 — 트리거 없음 (2026-11-30, 크롤 16:50 UTC):</strong> browser.open 첫 시도 성공, <strong>동일 리비전 재확인 — 변경 없음 (평균 표기 3.34·중앙값 4.0·249개·범위 0–9, 분포 표시로 재계산 909/249 = 3.65 → 표기 평균과 0.31 불일치 유지; 중앙값 4.0 정합)</strong> (07:49 새 리비전과 동일); 본문 전체 확인됨 — 참조 목록은 화면 표시 80개 vs 분포 249개로 부분 확인. 재시도 불필요 (첫 시도 성공, denied 없음). '
    '최종 통합 점수 <strong>3.4 유지</strong> ((3.1+3.65)/2 = 3.375, 분포 재계산값 기준; 표기 3.34 기준이면 3.2). '
    '새 비판 추가: Fed 1월 추가 인상 64% 서술 시점 낙후 (FXStreet 기준 58.4%로 하락), 미국 OPEC 이탈 압박 미반영 (Reuters 보도 — 연초 이라크·베네수엘라에 탈퇴 권유, 양국 거부), EUR/USD 1.0880 접촉은 Sodrak 1.0880 경고와 정합 (결정적 이탈 아님), Lagarde 청문회 실제 발언 미반영 지속 (연설 원문 Q3 GDP +0.4%·실업률 6.5%·10월 헤드라인 4.0% 추가 확인). '
    '우리 보고서 변경 사항: 참조 463개 → <strong>465개</strong> (FXStreet Fed 1월 인상 확률 하락·OilPrice/Reuters 미국 OPEC 이탈 압박 2개 추가), 평균 3.1·중앙값 3.0 유지 (재계산 1460/466 = 3.13 → 3.1).</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')

# ---------- news-log / snapshots (parent dir) ----------
NEWS = """
## 2026-11-30 월요일 08:49 PST 실행분 (지난 실행 07:49 PST 이후)

- (a) EUR/USD·달러: 새 정산 없음 (금요일 종가 1.0935 유지). 월요일 장중 1.0880–1.0894 범위, 최근 1.0880–1.0887 (exchange-rates.org 1.0880 (15:50 UTC)·1.0887 (15:35 UTC) — 환율 변환 페이지라 참조 제외; FXStreet Lagarde 기사 1.0887 (청문회 후, -0.4% 일간) [472] (이미 참조); Finnhub OANDA 11월 29일 일봉 저가 1.0864로 재집계 수정 (06:49의 1.08832에서 변경) — 주말 프린트, 정산가 아님). 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님. DXY ~104.38 (FXStreet [465] 이미 참조) — 20개월 고점 104.53 바로 아래. tradingwithishaan 주간 레벨 [447] (이미 참조) — 지지 1.0874·1.0815, 저항 1.0999·1.1064. wise.com은 금요일 종가 1.0935 구 값이라 제외; economies.com 1.0915는 07:15 UTC 구 값이라 제외; Facebook·Instagram 게시물은 소셜 게시물이라 제외. 신규 참조 없음 (a).
- (b) Brent/WTI·OPEC+: 새 정산 없음. 금요일 정산 Brent $95.44 (-1.2%), WTI $83.08 (-0.7%) 유지. 월요일 장중 1046 GMT Reuters 프린트 Brent 1월물 $96.15 (+0.74%)·WTI $83.73 (+0.78%) [458] (이미 참조); Boston Report [467] (이미 참조) $96.72 (+1.3%)·$84.20 (+1.4%); oilprice.com [454] (이미 참조) 갱신 프린트 Brent $96.31·WTI $84.14 — 2% 기준 미달; 2월물 Brent $91.33; 11월 Brent 약 -18%·WTI 약 -19%로 6월 이후 첫 월간 하락 전망; 1월물 오늘 마지막 거래일. **신규 — 미국, 연초 이라크·베네수엘라에 OPEC 이탈 권유 (Reuters 보도, 금요일) [479] (OilPrice 경유): 미 행정부가 OPEC 창립 멤버인 이라크·베네수엘라에 탈퇴를 권유했으나 양국 모두 거부; 이라크 석유부는 쿼터 상향 추진으로 선회, OPEC+ 감사치 5mb/d 미만을 거부하고 약 6mb/d 인정을 요구; MBS가 여름에 베네수엘라 건으로 미 행정부에 개입** — 이라크 쿼터 분쟁의 배경, 단일 출처 보도 수준으로 기록. OPEC+ 새 결정 없음 — Q1 동결 유지·2027년 전체 쿼터 6월까지 미정 (이라크 저지로 핵심 쟁점 미합의 — Reuters [336]); 이라크, 쿼터 5.9mb/d 상향 협의 중 [458] (이미 참조). baystreet Reuters 유가 기사는 [458]과 동일 Reuters 와이어라 제외; wtbx·lse.co.uk·wdsm710·q106fm·q1019fm·duke.fm·935thelloyd Reuters 유가 기사는 [405]와 동일이라 제외; priceofoil.com은 실시간 호가 페이지라 제외. 신규 참조: OilPrice/Reuters 미국 OPEC 이탈 압박 [479] (점수 3).
- (c) Fed: 새 결정 없음. 12월 9일 25bp 인상 확률 출처별 약 94–99% 유지 — CME FedWatch 97.8% (금요일 PCE 발표 후) [478] (신규)·CME 99.6% [431]·volflash 99% 이상 [413]·예측시장 95–96% [150][151]·OIS 97% [445] (모두 이미 참조, [478] 제외). **신규 — Fed 1월 2차 인상 확률 하락 [478] (FXStreet): 1월 추가 인상 확률 58.4% (전일 65.8%·1주 전 70.4%에서 하락)** — 12월 이후 경로 완화 신호; 3월까지 2회 인상 가격 반영·mid-2027 3회 ~90% (fidelisfirst/Stocktwits 인용 — 2차 집계라 참조 제외). incomeinsider >99%·Ackman TradingView·alpha-maven은 [431]과 동일 수치(CME 99.6%)라 제외; fxbrokertrust 99.9%는 단일 출처 수치로 범위 표기 유지·참조 제외; onebullex 93.5%는 이미 참조 [445]; volflash Ackman 기사는 [431]과 동일 수치라 제외. FOMC 블랙아웃 11월 28일–12월 10일; NFP 12-04(예상 90–92K·실업률 4.1%)가 결정 전 마지막 주요 데이터. 신규 참조: FXStreet Fed 1월 확률 [478] (점수 3).
- (d) ECB·유로존 물가: 새 결정 없음. 12월 17일 25bp 인상 확률 91–94.4% 유지 (OIS 94.4% [228]). **Lagarde 연설 원문 추가 확인 [471] (이미 참조): Q3 GDP +0.4% q/q (Q2 +0.6%), 실업률 9월 6.5%, 10월 헤드라인 4.0% (에너지 21.0%), 코어 2.6%** — 2026년 성장 전망 9월 상회, 물가 상방·성장 하방 리스크 병기, '측정된 접근' 유지, 금리 경로 사전 확약 없음; ESRB 16:30 GMT 출석 결과 아직 미보도. 유로존 11월 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%). europesays Lagarde 기사는 Reuters 재보도라 제외; kitco Lagarde 기사는 [472]와 동일 Reuters 와이어라 제외; marketflux는 집계라 제외; FXStreet 유로/파운드 기사는 [472]와 동일 청문회 내용이라 제외; edgeconsultancykw 주간 일정은 동일 일정 정보라 제외. 신규 참조 없음 (d).
- (e) 프랑스: 새 결정 없음. S&P A+ 유지·전망 negative (강등 아님) 재확인. 월요일 채권 장중 스프레드 변동 없음 — OAT 10년물 4.665% (-2.8bp)·Bund 3.278% (+1.8bp) [459] (이미 참조) → 장중 약 138.7bp로 금요일 종가 138bp와 사실상 동일 (장중 수치라 월요일 종가에서 재확인 필요). htx·kucoin의 S&P 기사는 동일 CryptoSlate 원문 재보도라 제외; tftc·bitstream은 의견성 기사라 제외; theruckfilter는 145.1bp 스프레드 수치가 기존 측정값(138bp BdF/Bundesbank·144bp CNBC)과 달라 제외; newsquawk는 S&P 재확인에 그쳐 제외; talkmarkets는 주간 전망 개요라 제외; ING 11월 27일 Rates Spark는 S&P 결정 전 구 맥락이라 제외. PLF 상원 표결 12-09 예정. 신규 참조 없음 (e).
- (f) 호르무즈/후티/IRGC: 신규 독립 확인 사건 없음. IRGC 3척 기뢰 피격 주장 (AA·AP 경유 businessinsurance·byteseu·thechronicle·kdlg 재보도)은 [395]/[437]·[468]과 동일 주장의 재보도라 참조 제외 — 선박명·국적·선원 상태 미공개로 독립 확인 불가, 미확인 유지; JMIC 확인 집계 17척 유지, 72시간 신규 확인 공격 없음 [462] (이미 참조). 후티 Jeddah 항·동부 가스시설 2곳 공격 주장도 사우디 확인 없어 미확인 유지; 연합군의 Ras Isa 공습(5곳+19곳, 크루즈미사일 3기 요격)·파키스탄 파병은 MENA Intel Desk overnight brief 경유 집계라 참조 제외; geopoliticsunplugged substack은 뉴스레터라 제외; Facebook reel은 소셜 게시물이라 제외; safety4sea는 이미 참조 [462]. 후티 Jazan 정유소 피격은 11월 26일 Reuters 확인 사건. 신규 참조 없음 (f).
- 스페인 총선 — 새 진전 없음: 와이어 재보도만. 잠정 최종(PP 134·Vox 52·PSOE 116) 유지, 공식 결과(BOE 게재) 전이라 확정 아님. 신규 참조 없음.
- **트리거 판단: 없음 — EUR/USD 박스권 하단 접촉(장중 1.0880)이나 종가 기준 결정적 이탈 없음·유가 장중 +1.4% 이하로 2% 기준 미달·Fed 1월 확률 하락은 결정 아님·미국 OPEC 이탈 압박은 연초 일로 신규 결정 아님·호르무즈 신규 확인 사건 없음으로 시장 트리거 기준 미달; Fed·ECB·프랑스 새 결정 없음.** 새 브리프 미발행, 채팅 메시지 없음. 피드·보고서·비교 페이지 시간당 갱신 수행 (커밋 예정, 원격 HEAD 확인 예정). 보고서 참조 463개 → 465개, 평균 3.1·중앙값 3.0 유지, 최종 통합 점수 3.4 유지. 피드 항목: 스냅샷 항목만 갱신, 신규 항목 없음 (총 16개 유지).
- **Sodrak 동일 리비전 재확인: browser.open 첫 시도 성공 (08:50 PT, 크롤 2026-11-30 16:50 UTC) — 07:49 리비전과 동일, 변경 없음 (평균 표기 3.34·중앙값 4.0·249개·범위 0–9, 분포 표시로 재계산 909/249 = 3.65 → 표기 평균과 0.31 불일치 유지; 중앙값 4.0 정합).** 재시도 불필요 (첫 시도 성공, denied 없음). 본문 전체 확인됨 — 참조 목록은 화면 표시 80개 vs 분포 249개로 부분 확인. 최종 통합 점수 3.4 유지. 새 비판 추가: Fed 1월 추가 인상 64% 서술 시점 낙후 (FXStreet 기준 58.4%로 하락); 미국 OPEC 이탈 압박 미반영 (Reuters 보도); EUR/USD 1.0880 접촉 — Sodrak 1.0880 경고와 정합 (결정적 이탈 아님); Lagarde 청문회 실제 발언 미반영 지속 (연설 원문 Q3 GDP +0.4%·실업률 6.5%·10월 헤드라인 4.0% 추가 확인).
"""
with open('../news-log.md', 'a', encoding='utf-8') as f:
    f.write(NEWS)

SNAP = """
## 2026-11-30 월요일 08:49 PST 스냅샷 (새 브리프 없음, Sodrak 동일 리비전 재확인)

- EUR/USD 1.0935 (2026-11-27 금요일 종가, 뉴욕 오후 5시 기준; Finnhub 일봉 종가도 1.0935로 일치, 고가 1.09866·저가 1.09312; 주간 1.088–1.100 박스권). 08:49 PST 재확인 — 월요일 장중 1.0880–1.0894 (exchange-rates.org 1.0880 (15:50 UTC)·1.0887 (15:35 UTC)) — 박스권 하단 1.088에 접촉, 종가 기준 결정적 이탈 아님; Finnhub OANDA 11월 29일 일봉 저가는 1.0864로 재집계 수정 (주말 프린트, 정산가 아님).
- Brent 1월물 $95.44 (금요일 정산 기준, -1.2%, 주간 +3.1%, 11월 첫 주간 상승). WTI $83.08 (금요일 정산, -0.7%, 주간 -0.4%, 4주 연속 주간 하락 — WSJ). 08:49 PST 재확인 — 월요일 장중 Brent $96.15–$96.72 (+0.74–1.3%)·WTI $83.73–$84.20 (+0.78–1.4%) — 2% 기준 미달. 1월물 오늘 마지막 거래일; 2월물 $91.33. 11월 Brent 약 -18%·WTI 약 -19%로 6월 이후 첫 월간 하락 전망.
- OAT-Bund 138bp (금요일 종가, BdF/Bundesbank 일일 종가 기준; Boursorama/Reuters 종가 기준 약 144bp라는 별도 추정치는 측정 기준 차이; Finimize는 ~143bp로 보도). 08:49 PST 재확인 — 월요일 장중 OAT 4.665% (-2.8bp)·Bund 3.278% (+1.8bp) → 장중 스프레드 약 138.7bp로 금요일 종가와 사실상 동일 (장중 수치라 월요일 종가에서 재확인 필요).
- DXY ~104.38 (FXStreet, 제공자·시점별 범위), 20개월 고점 104.53 바로 아래, 11월 +2.2%.
- Fed 12월 9일 25bp 인상 확률 출처별 약 94–99% (CME FedWatch 97.8% — 금요일 PCE 발표 후; CME 99.6% 등 출처·시점별 상이); **1월 2차 인상 확률 58.4%로 하락 (전일 65.8%·1주 전 70.4%)** — 12월 이후 경로 완화 신호. 블랙아웃 11월 28일–12월 10일; NFP 12-04(예상 90–92K·실업률 4.1%)가 결정 전 마지막 주요 데이터.
- ECB 12월 17일 25bp 인상 확률 91–94.4% 유지. Lagarde 연설 원문 추가 확인 — Q3 GDP +0.4% q/q, 실업률 9월 6.5%, 10월 헤드라인 4.0% (에너지 21.0%), 코어 2.6%; ESRB 16:30 GMT 출석 결과 미보도. 유로존 11월 플래시 HICP 내일 12월 1일 10:00 UTC (컨센서스 3.9%).
- 프랑스: S&P A+ 유지·전망 negative (강등 아님); PLF 상원 표결 12-09, 의회 헌법 기한 12-17 예정. **미국, 연초 이라크·베네수엘라에 OPEC 이탈 권유 (Reuters 보도, 양국 거부)** — 이라크 쿼터 분쟁 배경 (감사치 5mb/d 미만 거부·약 6mb/d 인정 요구); OPEC+ 2027년 전체 쿼터 6월까지 미정.
- 호르무즈: 신규 독립 확인 사건 없음. IRGC 3척 기뢰 피격 주장(AA·AP 경유 재보도)은 [395]/[437]·[468]과 동일 주장의 재보도로 미확인 유지; JMIC 확인 집계 17척 유지, 72시간 신규 확인 공격 없음; CENTCOM 11월 29일 기뢰 부설 무인정 격추 확인; 후티 Jeddah 항·가스시설 공격 주장도 사우디 확인 없어 미확인; 연합군 Ras Isa 공습·파키스탄 파병은 집계 브리프 경유라 참조 제외.
- Sodrak 동일 리비전 재확인 (08:50 PT, 크롤 16:50 UTC): 평균 표기 3.34·중앙값 4.0·249개·범위 0–9 (07:49 리비전과 동일, 변경 없음). 분포 재계산 909/249 = 3.65 → 표기 평균 3.34와 0.31 불일치 (내부 모순) 유지; 중앙값 4.0 정합. 참조 목록 화면 표시 80개 vs 분포 249개 — 부분 확인. 최종 통합 점수 분포 재계산값 기준 (3.1+3.65)/2 = 3.375 → 3.4 유지.
- 트리거: 없음 — EUR/USD 박스권 하단 접촉이나 종가 기준 이탈 없음·유가 장중 +1.4% 이하로 2% 기준 미달·Fed 1월 확률 하락은 결정 아님·미국 OPEC 이탈 압박은 연초 일로 신규 결정 아님·호르무즈 신규 확인 사건 없음으로 시장 트리거 기준 미달. 새 브리프 미발행, 채팅 메시지 없음.
- 보고서: 참조 463개 → 465개 (FXStreet Fed 1월 인상 확률 하락 [478]·OilPrice/Reuters 미국 OPEC 이탈 압박 [479] 추가), 평균 3.1·중앙값 3.0 유지, 보고서 날짜 2026-11-30 유지. 푸시 커밋 예정, 원격 HEAD 확인 예정, 로컬 미러 동기화 예정.
"""
with open('../snapshots.md', 'a', encoding='utf-8') as f:
    f.write(SNAP)
print('news-log + snapshots done')
