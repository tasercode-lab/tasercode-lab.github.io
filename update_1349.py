# -*- coding: utf-8 -*-
"""Hourly update 2026-11-29 13:49 PST. Pattern follows update_1249.py.
New material since 12:49:
- TRIGGER: Spain provisional count advanced 43% -> 89.97% (22:50 CET,
  elconstitucional, Interior Ministry provisional): PP 132, PSOE 116,
  Vox 52 -> PP+Vox 184, PP+Vox+UPN 186 vs 176 majority (+10, was +6 at
  43%). Vox 33 -> 52 (+19 vs 2023), first national coalition entry likely.
  Progression snapshots: lavozdelsur 53.3% (PP 133/PSOE 118/Vox 50, 183),
  orain 67% (PP 136/PSOE 117/Vox 50, PP+Vox+UPN 188). Seat counts wobble
  slightly as the count advances, majority direction consistent. Still
  provisional - official results 23:00 UTC (PT 15:00).
- EUR/USD: Finnhub daily candle 2026-11-27 close 1.0935 re-confirmed.
  Weekend indicative 1.0932-1.0948 - swiftedge perp 1.0945 (17:19 UTC);
  weekendmarkets perp 1.0944 (17:50 UTC); ucapital 1.0940; economies.com
  1.0933 (10:30 UTC); arincen 1.09470; naif 1.0939. Not settlement.
- Fed: blackout Nov 28-Dec 10. Dec hike ~94-99% maintained (CME Nov 27
  close 98.4%; predictionmarketspicks 13:00 ET - Kalshi 96%, futures
  98.6%, unchanged; Noodles 12:54 UTC FedWatch 98.6%, +71.5bp thru Jul
  2027, 2nd hike by Jan 27 64.4% - already refs). Odaily/bbx 88-90%
  still excluded. NFP Dec 4 last major data.
- ECB: no new decision. OIS 94.4% unchanged; Nomura cuts Nov HICP
  forecast to 3.7% / core 2.4% (from 3.8%/2.6%) on France/Spain soft
  prints - macrostream [142] already a ref. Flash HICP Dec 1
  (consensus 3.9%). europesays preview already refs [20]/[95].
- France: no new decision. S&P A+ maintained, outlook negative (not a
  downgrade); Talay [340] EC cleared 2027 draft budget Nov 24, deficit
  5.4% vs govt 5% target. sellthenews BdF 'overreaction' article EXCLUDED
  - garbles PM name as 'Emmanuel Moulin', unreliable. PLF Senate 12-09.
- OPEC+ follow-ups only: dataforgestudio weekly - WTI $83.08 (-0.16%
  WoW), Brent Feb $90.84 (-1.24% WoW, NOT Jan settlement $95.44); US
  reported pushing Venezuela/Iraq to consider leaving OPEC - single
  source, recorded as reported claim only. eigof WTI $83.33 conflicts
  with Reuters settlement $83.08 - excluded.
- Hormuz: no new independent confirmation; same IRGC 2-tanker claim
  spreading further (cumhuriyetdaily, newsoneusa, hit.tv - same
  statement, excluded; jfeed [330] IRGC video-release claim also
  unverified; thefreedompress [352] already ref). Iran drone-shootdown
  claim also unverified. Houthi 5 attacks + coalition response -
  thenewswire [292] already ref.
- Sodrak: browser.open first try success (13:51 PT, crawl 21:51 UTC) -
  NEW REVISION (metrics changed): avg 4.8 / median 5.0 unchanged, but
  articles 30 -> 28, range 2-10 -> 0.0-10.0, score distribution NOT
  shown in this fetch (only 'total 28' summary line; reference list
  shows 6 rows + 'additional references in metadata' note) so internal
  consistency only partially verifiable (28 x 4.8 = 134.4, rounded).
  New revision weekly close 1.0932 = Capital Street FX print, provider
  difference vs our 1.0935 baseline. 12:49 'max 10' contradiction note
  kept as version-specific (verification deferred this time).
  Final integrated score 4.0 unchanged.
New refs 355-357 (3 refs; lavozdelsur/orain/dataforgestudio).
Distribution: 2pt 35, 3pt 241, 4pt 45, 5pt 16, 6pt 7, 7pt 2 = 346 (refs
345, +1 carryover). Sum 1109, 1109/346 = 3.2052 -> 3.2; median
position 173-174 -> 3pt. Avg 3.2, median 3.0 maintained.
[349] title updated to the 89.97% snapshot (same live-page URL).
"""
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
assert len(refs) == 342 and refs[-1]['reference_id'] == 354, (len(refs), refs[-1]['reference_id'])
urls = {r['url'] for r in refs}
new_refs = [
    (355, 'PP y Vox superan ampliamente la mayoría absoluta con más de la mitad de los votos escrutados (La Voz del Sur — 내무부 잠정 집계 53.3% 개표: PP 133석(31.67%)·PSOE 118석(29.67%)·Vox 50석(15.50%), PP+Vox 183석으로 과반 176석 확보 (+7석); PP는 2023년 대비 4석 감소, Vox는 33석에서 50석으로 +17석)',
     'https://www.lavozdelsur.es/actualidad/politica/elecciones-generales/pp-y-vox-superan-ampliamente-la-mayoria-absoluta-con-mas-de-la-mitad-de-los-votos-escrutados.html', 3),
    (356, 'El PP gana las elecciones en España y suma mayoría absoluta con Vox (Orain — 67% 개표 기준 PP 136석(31.89%)·PSOE 117석(29.47%)·Vox 50석(15.66%), PP+Vox+UPN 188석; 개표 진행 중 의석 소폭 변동)',
     'https://orain.eus/es/politica/elecciones/elecciones-generales/2026/11/29/el-pp-gana-las-elecciones-en-espana-y-suma-mayor%C3%ADa-absoluta-con-Vox/', 3),
    (357, 'Commodities Weekly — Sunday November 29 2026 (DataForgeStudio — WTI $83.08(주간 -0.16%), Brent 2월물 $90.84(주간 -1.24%) — 1월물 정산 $95.44와 혼동 금지; OPEC+ Q1 동결 확인; 미국이 베네수엘라·이라크의 OPEC 이탈을 압박했다는 보도 — 단일 출처 보도 수준으로만 기록)',
     'https://dataforgestudio.xyz/2026/11/commodities-weekly-sunday-november-29-2026/', 3),
]
for rid, title, url, sc in new_refs:
    assert url not in urls, f'dup {url}'
    refs.append({'reference_id': rid, 'title': title, 'url': url})
assert len(refs) == 345
# update [349] title to the 89.97% snapshot (same live-page URL)
r349 = [r for r in refs if r['reference_id'] == 349][0]
OLD349 = 'Spain election results LIVE: PP holds 133 seats with 43% counted, PP and Vox total 182 (elconstitucional — 내무부 잠정 집계 43% 개표: PP 133석·PSOE 119석·Vox 49석, PP+Vox 182석으로 과반 176석 확보, PP+Vox+UPN 184석; 36.15% 기준 PP 133·PSOE 119·Vox 49, 합계 182석)'
assert r349['title'] == OLD349, 'ref 349 title mismatch'
r349['title'] = ('Spain election results LIVE: PP 132, PSOE 116, Vox 52 with 89.97% counted, PP+Vox+UPN 186 '
    '(elconstitucional — 내무부 잠정 집계 89.97% 개표(22:50 CET): PP 132석·PSOE 116석·Vox 52석, PP+Vox 184석·PP+Vox+UPN 186석으로 과반 176석 확보 (+10석); '
    '53.3% 기준 PP 133·PSOE 118·Vox 50, 합계 183석; 67% 기준 PP 136·PSOE 117·Vox 50, 합계 188석(PP+Vox+UPN) — 개표 진행 중 의석 소폭 변동, 과반 방향은 일관되게 확인)')

OLD_DIST_START = '분석된 기사 수: 342개'
assert m['score_distribution'].startswith(OLD_DIST_START), 'dist head mismatch'
assert '2점: 35개, 3점: 238개' in m['score_distribution'], 'dist counts mismatch'
NEW_DIST = ('분석된 기사 수: 345개 (점수 기준: 0=EUR/USD 강한 하락, 5=중립, 10=강한 상승) '
    '2점: 35개, 3점: 241개, 4점: 45개, 5점: 16개, 6점: 7개, 7점: 2개, 0·1·8·9·10점: 0개 — '
    '13:49 갱신에서 lavozdelsur 스페인 잠정 결과(53.3% 개표)·orain 스페인 잠정 결과(67% 개표)·dataforgestudio 유가 주간 정리 3개 기사를 추가해 평균 3.2 유지, 중앙값 3.0 유지 '
    '(elconstitucional [349] 제목은 동일 URL 라이브 페이지의 89.97% 개표 기준으로 갱신; macrostream Nomura HICP 전망 하향·europesays HICP 프리뷰·noodles FedWatch 98.6%·predictionmarketspicks Fed 트래커·energyreader 주말 Brent는 이미 참조라 제외; '
    'cumhuriyetdaily·newsoneusa·hit.tv 호르무즈 보도는 동일 IRGC 성명이라 제외; eigof WTI $83.33 표기는 Reuters 정산가($83.08)와 충돌해 제외; '
    'sellthenews BdF \'과잉반응\' 기사는 총리명 오기(\'Emmanuel Moulin\')로 신뢰도 낮아 제외; rapporteur·theapexwire 스페인 개표 스냅샷은 elconstitucional 89.97% 기준에 superseded돼 제외; '
    '주: 분포 합계는 346개로 참조 345개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)')
m['score_distribution'] = NEW_DIST
m['average_score'] = 3.2
m['median_score'] = 3.0
# check: 2*35+3*241+4*45+5*16+6*7+7*2 = 1109; 1109/346 = 3.2052 -> 3.2; median position 173-174 -> 3점

SUM_PARA = ("<p><strong>13:49 PST 트리거 — 스페인 잠정 개표 89.97% (PP+Vox+UPN 186석 과반 — 잠정, 확정 아님); Sodrak 새 리비전 확인, 최종 통합 점수 4.0 유지:</strong> 금요일 종가·정산가 변경 없음, 주말 새 정산 없음 — EUR/USD 1.0935(뉴욕 오후 5시 기준; Finnhub 일봉 2026-11-27 종가 1.0935 재확인, 고가 1.09866·저가 1.09312, 전일 종가 1.09692, -0.31%; 주말 indicative 1.0932–1.0948 — swiftedge perp 1.0945 (17:19 UTC, 범위 1.0932–1.0947, +0.08%) "
    "<a href='https://swiftedge.uk/eurusd/today' target='_blank'>[135]</a>, weekendmarkets Hyperliquid perp 1.0944 (17:50 UTC, 갭 +0.06% vs 종가 1.0937) "
    "<a href='https://weekendmarkets.site/weekend-forex/' target='_blank'>[342]</a>, ucapital 1.0940 "
    "<a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>, economies.com 1.0933 (11월 29일 10:30 UTC), arincen 1.09470, naif 1.0939 — 정산가 아님; weekendmarkets의 종가 표기 1.0937은 제공자 차이로 기준값 1.0935 유지). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승; 주중 22개월 고점 104.53) 유지. "
    "Brent 1월물 정산 $95.44·WTI $83.08 유지 — 주말 WTI perp $83.42 (+0.21%, 19:05 UTC)·Brent perp $90.76 (+0.07%, 2월물) "
    "<a href='https://weekendmarkets.site/weekend-oil-price/' target='_blank'>[343]</a>, energyreader 주말 Brent $95.27 (09:45 UTC 스냅샷 — 정산가 아님); financefeeds 기준 레벨: 상단 $98.06·하단 $92.57 "
    "<a href='https://financefeeds.com/brent-crude-oil-price-95-44-sunday-opec-plus-set-to-hold-q1-2027-output-bull-98-bear-92-57/' target='_blank'>[322]</a>. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 13:00 ET 업데이트 — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; Noodles Research 12:54 UTC 업데이트: FedWatch 98.6%, 2027년 7월까지 누적 +71.5bp, 1월 27일까지 2차 인상 64.4% — 이미 참조; ceoeconomy: 선물은 12월 인상을 사실상 완전 반영(약 2주간 지속), 1월 27일까지 누적 +50bp 확률 64%, 2027년 중반까지 약 71bp 인상 반영, 2027년 3번째 인상 확률은 3분의 1로 후퇴 "
    "<a href='https://ceoeconomy.com/article/treasury-yields-fed-december-hike-priced-blackout-williams' target='_blank'>[353]</a>; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌해 제외 유지), FOMC 블랙아웃 11월 28일–12월 10일 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%; Nomura 11월 HICP 전망을 3.7%·코어 2.4%로 하향 — 프랑스·스페인 물가 둔화 반영, macrostream은 이미 참조; risingstarstocks: 프랑스 HICP 3.2% 둔화에도 ECB 인상 기대가 유로를 끌어올리지 못함, OAT/Bund 약 150bp (11월 26일 기준) "
    "<a href='https://www.risingstarstocks.com/2026/11/29/the-ecb-is-about-to-hike-and-the-euro-is-not-listening/' target='_blank'>[354]</a>). 프랑스: 새 결정 없음 — S&P A+ 유지·전망 negative 재확인 (강등 아님); Talay: EC가 11월 24일 2027년 초안 예산을 지출 경로 부합으로 판정, 2027년 적자 전망 5.4% vs 정부 목표 5%; sellthenews의 BdF 총재 '과잉반응' 기사는 총리명을 'Emmanuel Moulin'으로 오기해 신뢰도 낮아 제외; PLF 상원 표결 12-09 예정. "
    "<strong>스페인 잠정 개표 89.97% (트리거):</strong> 22:50 CET 내무부 잠정 집계 — PP 132석·PSOE 116석·Vox 52석, PP+Vox 184석·PP+Vox+UPN 186석으로 과반 176석 확보 (+10석) "
    "<a href='https://www.elconstitucional.es/en/spain-general-election-2026-results-live-29n-vote-count-today_98_126.html' target='_blank'>[349]</a>; lavozdelsur 53.3% 개표 기준 PP 133·PSOE 118·Vox 50, 합계 183석 "
    "<a href='https://www.lavozdelsur.es/actualidad/politica/elecciones-generales/pp-y-vox-superan-ampliamente-la-mayoria-absoluta-con-mas-de-la-mitad-de-los-votos-escrutados.html' target='_blank'>[355]</a>; orain 67% 개표 기준 PP 136·PSOE 117·Vox 50, 합계 188석(PP+Vox+UPN) "
    "<a href='https://orain.eus/es/politica/elecciones/elecciones-generales/2026/11/29/el-pp-gana-las-elecciones-en-espana-y-suma-mayor%C3%ADa-absoluta-con-Vox/' target='_blank'>[356]</a> — 개표 진행 중 의석 소폭 변동하나 PP+Vox 과반 방향은 일관되게 확인; Vox는 2023년 33석에서 52석으로 +19석, 첫 전국 연정 진입 가능성; 아직 잠정 개표일 뿐 확정 아님, 공식 결과 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 후속 보도 — dataforgestudio 주간 정리: WTI $83.08(주간 -0.16%), Brent 2월물 $90.84(주간 -1.24%) — 1월물 정산 $95.44와 혼동 금지 "
    "<a href='https://dataforgestudio.xyz/2026/11/commodities-weekly-sunday-november-29-2026/' target='_blank'>[357]</a>; 미국이 베네수엘라·이라크의 OPEC 이탈을 압박했다는 보도 — 단일 출처 보도 수준으로만 기록; Q1 동결 확인. 신규 결정 없음. "
    "호르무즈 신규 독립 확인 사건 없음 — IRGC 일요일 아침 2척 기뢰 피격 주장의 확산 계속 (cumhuriyetdaily·newsoneusa·hit.tv도 동일 성명 전달 — 동일 성명이라 참조 제외; jfeed [330]의 IRGC 기뢰 피격 영상 공개 주장도 독립 확인 없음; thefreedompress [352]는 이미 참조; 이란군 정찰 드론 격추 주장·Sirik 어선 미 드론 피격 주장도 미확인 유지); 후티 5건 공격 주장·사우디 주도 연합군 대응은 thenewswire [292] 이미 참조. "
    "Sodrak 새 리비전 확인 — 평균 4.8·중앙값 5.0 유지, 분석 기사 30개 → 28개, 범위 2–10 → 0.0–10.0, 점수 분포 미표시로 평균 정합은 이번에 검증 불가 (28개 × 4.8 = 134.4, 반올림 표기); 참조 목록 화면 표시 6개 + 추가 참조 메타데이터 안내로 부분 확인; 새 리비전 주간 마감 표기 1.0932는 Capital Street FX 계열 프린트로 우리 기준 종가 1.0935와 제공자 차이. 최종 통합 점수 4.0 유지. "
    "평균 3.2 유지·중앙값 3.0 유지, 참조 342개 → 345개. 주: 분포 합계 346개는 참조 345개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 있음 — 스페인 잠정 개표 89.97% 브리프 발행.</p>")

SUM_TAIL = ('평균 3.2 유지·중앙값 3.0 유지, 참조 336개 → 342개. 주: 분포 합계 343개는 참조 342개보다 1개 많음 — 02:49 실행의 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 있음 — 스페인 잠정 결과 브리프 발행.</p>')
m['summary'] = rep(m['summary'], SUM_TAIL, SUM_TAIL + '\n' + SUM_PARA, name='json summary')

RMS_PARA = ("<p><strong>13:49 PST 트리거 — 스페인 잠정 개표 89.97%:</strong> 금요일 종가·정산가 변경 없음. 주말 indicative 1.0932–1.0948 (정산가 아님; swiftedge perp 1.0945, 17:19 UTC; weekendmarkets perp 1.0944, 17:50 UTC; ucapital 1.0940, arincen 1.09470, naif 1.0939). "
    "스페인 잠정 개표 89.97% (22:50 CET) — PP 132석·Vox 52석, PP+Vox+UPN 186석으로 과반 176석 확보 (+10석), PSOE 116석 2위 — 43% 개표 기준 182석에서 과반 폭 확대, 확정 아님, 공식 결과는 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 후속 보도만 확인 (dataforgestudio 주간 정리 — WTI $83.08, Brent 2월물 $90.84; 신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지 (Nomura HICP 전망 3.7%·코어 2.4%로 하향). 호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인, 영상 공개 주장도 미확인. Sodrak 새 리비전 확인 (평균 4.8·중앙값 5.0 유지, 기사 30개 → 28개, 범위 0.0–10.0, 분포 미표시로 정합 부분 검증만 가능) — 최종 통합 점수 4.0 유지.</p>")
m['recent_market_summary'] = rep(m['recent_market_summary'],
    '호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인, 후티 5건 공격 주장도 미확인. Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>',
    '호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인, 후티 5건 공격 주장도 미확인. Sodrak 08:49 리비전과 동일, 변경 없음 — 최종 통합 점수 4.0 유지.</p>\n' + RMS_PARA, name='json RMS')

OTHER_PT = ("<strong>13:49 PST 트리거 — 스페인 잠정 개표 89.97%: PP+Vox+UPN 186석 과반 (잠정, 확정 아님); Sodrak 새 리비전 확인, 최종 통합 점수 4.0 유지:</strong> 금요일 종가 EUR/USD 1.0935·Brent $95.44·WTI $83.08·OAT-Bund 138bp 모두 유지. "
    "주말 indicative 1.0932–1.0948 (swiftedge Hyperliquid perp 1.0945, 17:19 UTC, 범위 1.0932–1.0947 <a href='https://swiftedge.uk/eurusd/today' target='_blank'>[135]</a>; weekendmarkets perp 1.0944, 17:50 UTC, 갭 +0.06% vs 종가 1.0937 <a href='https://weekendmarkets.site/weekend-forex/' target='_blank'>[342]</a>; ucapital 1.0940 <a href='https://ucapital.com/en/news/macro/europe-macro-week-french-inflation-eurusd-6b0bea3bc884248cf7cff0dc' target='_blank'>[303]</a>; economies.com 1.0933 (11월 29일 10:30 UTC); arincen 1.09470; naif 1.0939 — 정산가 아님); Finnhub 일봉 2026-11-27 종가 1.0935·고가 1.09866·저가 1.09312·전일 종가 1.09692 재확인; weekendmarkets의 종가 표기 1.0937은 제공자 차이로 기준값 1.0935 유지. "
    "주말 WTI perp $83.42 (+0.21%, 19:05 UTC)·Brent perp $90.76 (+0.07%, 2월물) <a href='https://weekendmarkets.site/weekend-oil-price/' target='_blank'>[343]</a>; energyreader 주말 Brent $95.27 (09:45 UTC 스냅샷 — 정산가 아님); financefeeds 기준 레벨 상단 $98.06·하단 $92.57 <a href='https://financefeeds.com/brent-crude-oil-price-95-44-sunday-opec-plus-set-to-hold-q1-2027-output-bull-98-bear-92-57/' target='_blank'>[322]</a>. "
    "Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 13:00 ET — Kalshi 25bp 93.5%·합계 96%, Polymarket 94.5%, 선물 내재 98.6%; Noodles Research 12:54 UTC — FedWatch 98.6%, 2027년 7월까지 누적 +71.5bp, 1월 27일까지 2차 인상 64.4% — 이미 참조; ceoeconomy: 선물 사실상 완전 반영, 1월 27일까지 누적 +50bp 64%, 2027년 중반까지 약 71bp, 2027년 3번째 인상 확률 3분의 1로 후퇴 <a href='https://ceoeconomy.com/article/treasury-yields-fed-december-hike-priced-blackout-williams' target='_blank'>[353]</a>; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌해 제외 유지), FOMC 블랙아웃 11월 28일–12월 10일 진행 중 — 12월 4일 NFP(예상 9만·실업률 4.1%)가 결정 전 마지막 주요 데이터. "
    "ECB 12월 인상 91–94.4% (OIS 94.4%; Nomura 11월 HICP 전망 3.7%·코어 2.4%로 하향 — 프랑스·스페인 물가 둔화 반영, macrostream은 이미 참조; risingstarstocks: 프랑스 HICP 3.2% 둔화에도 ECB 인상 기대가 유로를 끌어올리지 못함, OAT/Bund 약 150bp (11월 26일 기준) <a href='https://www.risingstarstocks.com/2026/11/29/the-ecb-is-about-to-hike-and-the-euro-is-not-listening/' target='_blank'>[354]</a>); 유로존 플래시 HICP 12-01 (컨센서스 3.9%). "
    "프랑스: 새 결정 없음 — S&P A+ 유지·전망 negative 재확인 (강등 아님); Talay: EC가 11월 24일 2027년 초안 예산을 지출 경로 부합으로 판정, 2027년 적자 전망 5.4% vs 정부 목표 5%; sellthenews의 BdF 총재 '과잉반응' 기사는 총리명을 'Emmanuel Moulin'으로 오기해 신뢰도 낮아 제외; PLF 상원 표결 12-09 예정. "
    "스페인 잠정 개표 89.97% (트리거) — 22:50 CET 내무부 잠정 집계: PP 132석·PSOE 116석·Vox 52석, PP+Vox 184석·PP+Vox+UPN 186석으로 과반 176석 확보 (+10석) <a href='https://www.elconstitucional.es/en/spain-general-election-2026-results-live-29n-vote-count-today_98_126.html' target='_blank'>[349]</a>; lavozdelsur 53.3% 개표 기준 PP 133·PSOE 118·Vox 50, 합계 183석 <a href='https://www.lavozdelsur.es/actualidad/politica/elecciones-generales/pp-y-vox-superan-ampliamente-la-mayoria-absoluta-con-mas-de-la-mitad-de-los-votos-escrutados.html' target='_blank'>[355]</a>; orain 67% 개표 기준 PP 136·PSOE 117·Vox 50, 합계 188석(PP+Vox+UPN) <a href='https://orain.eus/es/politica/elecciones/elecciones-generales/2026/11/29/el-pp-gana-las-elecciones-en-espana-y-suma-mayor%C3%ADa-absoluta-con-Vox/' target='_blank'>[356]</a> — 개표 진행 중 의석 소폭 변동하나 PP+Vox 과반 방향은 일관되게 확인; Vox는 2023년 33석에서 52석으로 +19석, 첫 전국 연정 진입 가능성; 아직 잠정 개표일 뿐 확정 아님, 공식 결과 23:00 UTC(PT 15:00) 이후. "
    "OPEC+ 후속 보도 — dataforgestudio 주간 정리: WTI $83.08(주간 -0.16%), Brent 2월물 $90.84(주간 -1.24%) — 1월물 정산 $95.44와 혼동 금지 <a href='https://dataforgestudio.xyz/2026/11/commodities-weekly-sunday-november-29-2026/' target='_blank'>[357]</a>; 미국이 베네수엘라·이라크의 OPEC 이탈을 압박했다는 보도 — 단일 출처 보도 수준으로만 기록; Q1 동결 확인. 신규 결정 없음 — 트리거 없음 (OPEC+). "
    "호르무즈 신규 독립 확인 사건 없음 — IRGC 일요일 아침 2척 기뢰 피격 주장의 확산 계속 (cumhuriyetdaily·newsoneusa·hit.tv도 동일 성명 전달 — 동일 성명이라 참조 제외; jfeed [330]의 IRGC 기뢰 피격 영상 공개 주장도 독립 확인 없음; thefreedompress [352]는 이미 참조; 이란군 정찰 드론 격추 주장·Sirik 어선 미 드론 피격 주장도 미확인 유지); 후티 5건 공격 주장·사우디 주도 연합군 대응은 thenewswire [292] 이미 참조. "
    "Sodrak 새 리비전 확인 — 평균 4.8·중앙값 5.0 유지, 분석 기사 30개 → 28개, 범위 2–10 → 0.0–10.0, 점수 분포 미표시로 평균 정합은 이번에 검증 불가 (28개 × 4.8 = 134.4, 반올림 표기); 참조 목록 화면 표시 6개 + 추가 참조 메타데이터 안내로 부분 확인; 새 리비전 주간 마감 표기 1.0932는 Capital Street FX 계열 프린트로 우리 기준 종가 1.0935와 제공자 차이. 최종 통합 점수 4.0 유지. "
    "주: 분포 합계 346개는 참조 345개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가; 평균·중앙값에는 영향 없음. 트리거 있음 — 스페인 잠정 개표 89.97% 브리프 발행.")
assert c['other_key_points'][-1].startswith('<strong>12:49 PST 트리거'), c['other_key_points'][-1][:60]
c['other_key_points'].append(OTHER_PT)

HORMUZ_APPEND = (" 13:49 PT: 같은 IRGC 2척 주장의 확산 계속 — cumhuriyetdaily·newsoneusa·hit.tv도 동일 성명 전달 (동일 성명이라 참조 제외); "
    "jfeed (이미 참조 [330]): IRGC가 기뢰 피격 영상 공개를 주장하나 독립 확인 없음; 이란군 정찰 드론 격추 주장도 미확인; "
    "Sirik 어선 미 드론 피격 주장(2명 부상·1명 실종)은 thefreedompress [352] 이미 참조 — 모두 미확인 주장 유지.")
OPEC_APPEND = (" <strong>13:49 PT 후속 보도 — dataforgestudio 주간 정리: WTI $83.08(주간 -0.16%), Brent 2월물 $90.84(주간 -1.24%) — 1월물 정산 $95.44와 혼동 금지; OPEC+ Q1 동결 확인; 미국이 베네수엘라·이라크의 OPEC 이탈을 압박했다는 보도 — 단일 출처 보도 수준으로만 기록</strong> "
    "<a href='https://dataforgestudio.xyz/2026/11/commodities-weekly-sunday-november-29-2026/' target='_blank'>[357]</a>; 신규 결정 없음 — 트리거 없음.")
SPAIN_APPEND = (" <strong>13:49 PT 트리거 — 잠정 개표 89.97% (22:50 CET, 내무부 잠정 집계): PP 132석·PSOE 116석·Vox 52석, PP+Vox 184석·PP+Vox+UPN 186석으로 과반 176석 확보 (+10석)</strong> "
    "<a href='https://www.elconstitucional.es/en/spain-general-election-2026-results-live-29n-vote-count-today_98_126.html' target='_blank'>[349]</a>; lavozdelsur 53.3% 개표 기준 PP 133·PSOE 118·Vox 50, 합계 183석 "
    "<a href='https://www.lavozdelsur.es/actualidad/politica/elecciones-generales/pp-y-vox-superan-ampliamente-la-mayoria-absoluta-con-mas-de-la-mitad-de-los-votos-escrutados.html' target='_blank'>[355]</a>; orain 67% 개표 기준 PP 136·PSOE 117·Vox 50, 합계 188석(PP+Vox+UPN) "
    "<a href='https://orain.eus/es/politica/elecciones/elecciones-generales/2026/11/29/el-pp-gana-las-elecciones-en-espana-y-suma-mayor%C3%ADa-absoluta-con-Vox/' target='_blank'>[356]</a> — 개표 진행 중 의석 소폭 변동하나 PP+Vox 과반 방향은 일관되게 확인; Vox는 2023년 33석에서 52석으로 +19석, 첫 전국 연정 진입 가능성; 아직 잠정 개표일 뿐 확정 아님, 공식 결과 23:00 UTC(PT 15:00) 이후.")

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
print('JSON done: refs 345, avg 3.2, median 3.0')

# ---------- HTML report ----------
h = open('eurusd-report.html', encoding='utf-8').read()
h = rep(h, '2026-11-29 12:49 PST', '2026-11-29 13:49 PST', cnt=1, name='report ts')
h = rep(h, SUM_TAIL, SUM_TAIL + '\n' + SUM_PARA, name='html summary')
di = h.find('분석된 기사 수: 342개')
assert di > 0, 'html dist not found'
dj = h.find('평균·중앙값에는 영향 없음)', di) + len('평균·중앙값에는 영향 없음)')
h = h[:di] + NEW_DIST + h[dj:]
h = rep(h, '참조 기사 342개', '참조 기사 345개', name='html ref count')
r349_old_li = ("<li><a href='https://www.elconstitucional.es/en/spain-general-election-2026-results-live-29n-vote-count-today_98_126.html' target='_blank' rel='noopener'>[349] " + OLD349 + "</a></li>")
assert h.count(r349_old_li) == 1, 'ref 349 li not found'
r349_new_li = ("<li><a href='https://www.elconstitucional.es/en/spain-general-election-2026-results-live-29n-vote-count-today_98_126.html' target='_blank' rel='noopener'>[349] " + r349['title'] + "</a></li>")
h = h.replace(r349_old_li, r349_new_li, 1)
r354 = [r for r in refs if r['reference_id'] == 354][0]
anchor_354 = f"<li><a href='{r354['url']}' target='_blank' rel='noopener'>[354] {r354['title']}</a></li>"
assert h.count(anchor_354) == 1, 'ref 354 li not found'
new_lis = ''
for rid, title, url, sc in new_refs:
    new_lis += f"<li><a href='{url}' target='_blank' rel='noopener'>[{rid}] {title}</a></li>\n"
h = h.replace(anchor_354, anchor_354 + '\n' + new_lis.rstrip('\n'), 1)
def insert_li_after(h, marker, new_li, name):
    assert h.count(marker) == 1, f'{name}: marker count {h.count(marker)}'
    i = h.find(marker)
    j = h.find('</li>', i)
    assert j > 0, f'{name}: no </li>'
    return h[:j+5] + '\n' + new_li + h[j+5:]
h = insert_li_after(h, '<li><strong>12:49 PST 트리거 — 스페인 잠정 결과:</strong>',
    '<li>' + RMS_PARA[3:-4] + '</li>', 'html RMS card')
h = insert_li_after(h, '<li><strong>12:49 PST 트리거 — 스페인 잠정 결과: PP+Vox 181–182석 과반 (잠정, 확정 아님); Sodrak 동일 리비전 재확인, 최종 통합 점수 4.0 유지:</strong>',
    '<li>' + OTHER_PT + '</li>', 'html other card')
h = insert_li_after(h, '<li><strong>호르무즈 미확인 주장 확산', '<li>' + HORMUZ_APPEND.strip() + '</li>', 'html Hormuz factor')
h = insert_li_after(h, '<li><strong>OPEC+ 전체 회의', '<li>' + OPEC_APPEND.strip() + '</li>', 'html OPEC event')
h = insert_li_after(h, '<li><strong>스페인 총선 투표', '<li>' + SPAIN_APPEND.strip() + '</li>', 'html Spain event')
bi = h.find('eurusd-compare.html')
assert bi > 0 and bi < h.find('<header'), 'compare link banner missing before header'
open('eurusd-report.html', 'w', encoding='utf-8').write(h)
print('HTML report done')

# ---------- index.html ----------
idx = open('index.html', encoding='utf-8').read()
idx = rep(idx, '2026-11-29 12:49 PST', '2026-11-29 13:49 PST', cnt=1, name='index ts')
idx = rep(idx, '(기준: 2026-11-27 금요일 종가, 12:49 PST 확인)', '(기준: 2026-11-27 금요일 종가, 13:49 PST 확인)', name='index h2')
BRIEF = ("<li><strong>11/29 13:49 트리거 브리프 — 스페인 총선 잠정 개표 89.97%: PP+Vox+UPN 186석 과반 (잠정, 확정 아님)</strong> — 22:50 CET 내무부 잠정 집계: PP 132석·PSOE 116석·Vox 52석, PP+Vox 184석·PP+Vox+UPN 186석으로 과반 176석 확보 (+10석); 43% 개표 기준 182석에서 과반 폭 확대. Vox는 2023년 33석에서 52석으로 +19석, 첫 전국 연정 진입 가능성. 53.3% 개표 기준 PP 133·PSOE 118·Vox 50, 합계 183석; 67% 개표 기준 PP 136·PSOE 117·Vox 50, 합계 188석(PP+Vox+UPN) — 개표 진행 중 의석 소폭 변동, 과반 방향은 일관되게 확인. 아직 잠정 개표일 뿐 확정 아님 — 공식 결과는 23:00 UTC(PT 15:00) 이후. 월요일 EUR 개장 첫 반응. 금요일 종가 EUR/USD 1.0935·정산 Brent $95.44·WTI $83.08 유지 (정산가 변경 없음). 주말 indicative EUR/USD 1.0932–1.0948 (정산가 아님). DXY 주간 종가 104.04(+0.2%, 5주 연속 상승). Fed 12월 인상 확률 출처별 약 94–99% 유지 (CME 11월 27일 종가 98.4%; predictionmarketspicks 13:00 ET — Kalshi 96%, 선물 내재 98.6%). ECB 12월 인상 91–94.4% 유지 (OIS 94.4%; Nomura 11월 HICP 전망 3.7%·코어 2.4%로 하향). 프랑스: 새 결정 없음 — S&P A+ 유지·전망 negative (강등 아님); OAT-Bund 138bp 기준 유지. OPEC+ 후속 보도만 확인 (dataforgestudio 주간 정리 — WTI $83.08, Brent 2월물 $90.84; 미국이 베네수엘라·이라크 이탈 압박 보도 — 단일 출처 수준). 호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인 (미확인 주장 유지), 영상 공개 주장도 미확인. "
    "<strong>Sodrak 새 리비전 확인 (13:51 PT, 크롤 2026-11-29 21:51 UTC) — 평균 4.8·중앙값 5.0 유지, 기사 30개 → 28개, 범위 2–10 → 0.0–10.0, 분포 미표시로 정합 부분 검증만 가능. 최종 통합 점수 4.0 유지.</strong> 정보 제공일 뿐 매매 조언이 아닙니다. 실시간 시세는 직접 확인하세요.</li>")
idx = rep(idx, '<h2>브리프 (최신순)</h2>\n<ul>\n', '<h2>브리프 (최신순)</h2>\n<ul>\n' + BRIEF + '\n', name='index brief insert')
open('index.html', 'w', encoding='utf-8').write(idx)
print('index done')

# ---------- feed.xml ----------
feed = open('feed.xml', encoding='utf-8').read()
assert feed.count('Sun, 29 Nov 2026 20:49:00 GMT') == 3, 'expected 3x 20:49 (channel + snapshot + 12:49 provisional item)'
feed = feed.replace('Sun, 29 Nov 2026 20:49:00 GMT', 'Sun, 29 Nov 2026 21:49:00 GMT', 2)
assert feed.count('Sun, 29 Nov 2026 21:49:00 GMT') == 2
assert 'currency-updates-2026-11-29-spain-provisional' in feed and 'Sun, 29 Nov 2026 20:49:00 GMT' in feed, '12:49 provisional item pubDate must stay 20:49'
assert 'currency-updates-2026-11-29-spain-exit-poll' in feed and 'Sun, 29 Nov 2026 19:49:00 GMT' in feed, 'exit-poll item pubDate must stay 19:49'
assert 'currency-updates-2026-11-29-opec-full-meeting' in feed and 'Sun, 29 Nov 2026 16:49:00 GMT' in feed, '08:49 trigger item pubDate must stay 16:49'
assert 'currency-updates-2026-11-29-opec-q1-freeze' in feed and 'Sun, 29 Nov 2026 15:49:00 GMT' in feed, '07:49 trigger item pubDate must stay 15:49'
gi = feed.find('currency-updates-2026-11-27-close')
assert gi > 0
di = feed.find('<description>', gi)
dj = feed.find('</description>', di)
old_inner = feed[di+len('<description>'):dj]
assert '12:49 PST 트리거' in old_inner, 'snapshot desc anchor missing'
def repd(old, new, name):
    global old_inner
    assert old_inner.count(old) == 1, f'{name}: count {old_inner.count(old)} for {old[:60]!r}'
    old_inner = old_inner.replace(old, new)
repd('12:49 PST 트리거 — 스페인 잠정 결과 (PP+Vox 181–182석 과반 — 잠정, 확정 아님):', '13:49 PST 트리거 — 스페인 잠정 개표 89.97% (PP+Vox+UPN 186석 과반 — 잠정, 확정 아님):', 'desc trigger head')
repd("<strong>스페인 잠정 결과 발표 (트리거, 확정 아님):</strong> 43% 개표(21:47 CET, 내무부 잠정 집계) — PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위, PP+Vox+UPN 184석 (elconstitucional); Poliwave 26.3% 개표(21:32 CET) 기준 PP 133·PSOE 115·Vox 48, 합계 181석; 출구조사(RTVE/Sigma Dos PP 131–136·Vox 44–48·합계 175–184, TVE PP 129–134) 방향과 일치; zarknews의 '97.6% 개표, PP+Vox 191–197석' 주장은 잠정 개표와 충돌해 오보로 판정; next-edition의 'PP 과반 미달'은 PP 단독(133석) 기준으로는 정확 — 11:49의 '모순' 판정은 PP 단독과 블록 혼동으로 정정; 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00);",
     "<strong>스페인 잠정 개표 89.97% (트리거, 확정 아님):</strong> 22:50 CET 내무부 잠정 집계 — PP 132석·PSOE 116석·Vox 52석, PP+Vox 184석·PP+Vox+UPN 186석으로 과반 176석 확보 (+10석); 53.3% 개표 기준 PP 133·PSOE 118·Vox 50, 합계 183석 (lavozdelsur); 67% 개표 기준 PP 136·PSOE 117·Vox 50, 합계 188석(PP+Vox+UPN) (orain); 43% 개표 기준 PP 133·PSOE 119·Vox 49, 합계 182석 (elconstitucional); Poliwave 26.3% 개표 기준 PP 133·PSOE 115·Vox 48, 합계 181석; 개표 진행 중 의석 소폭 변동하나 과반 방향은 일관되게 확인; 출구조사(RTVE/Sigma Dos PP 131–136·Vox 44–48·합계 175–184, TVE PP 129–134) 방향과 일치; zarknews의 '97.6% 개표, PP+Vox 191–197석' 주장은 잠정 개표와 충돌해 오보로 판정; next-edition의 'PP 과반 미달'은 PP 단독(133석) 기준으로는 정확 — 11:49의 '모순' 판정은 PP 단독과 블록 혼동으로 정정; 11월 29일 09:00 CET(PT 00:00) 개시, 투표 종료 20:00 CET(PT 11:00);", 'desc Spain head')
repd('잠정 결과 진행 중(43% 개표 기준 PP+Vox 182석), 공식 결과 23:00 UTC(PT 15:00) 이후;',
     '잠정 개표 진행 중(89.97% 기준 PP+Vox+UPN 186석), 공식 결과 23:00 UTC(PT 15:00) 이후;', 'desc Spain results')
repd('kivorent·forexrev·bworldonline은 동일 공식 성명이라 제외.',
     'kivorent·forexrev·bworldonline은 동일 공식 성명이라 제외. 후속 보도 — dataforgestudio 주간 정리: WTI $83.08(주간 -0.16%), Brent 2월물 $90.84(주간 -1.24%) — 1월물 정산 $95.44와 혼동 금지; 미국이 베네수엘라·이라크의 OPEC 이탈을 압박했다는 보도 — 단일 출처 보도 수준으로만 기록.', 'desc OPEC followup')
repd('hathalyoum·cumhuriyet·auranews는 동일 성명이라 제외;',
     'hathalyoum·cumhuriyet·auranews는 동일 성명이라 제외; 13:49 PT: 같은 주장의 확산 계속 — cumhuriyetdaily·newsoneusa·hit.tv도 동일 IRGC 성명 전달 (참조 제외); IRGC의 기뢰 피격 영상 공개 주장(jfeed [330])도 독립 확인 없음; 이란군 정찰 드론 격추 주장도 미확인;', 'desc Hormuz IRGC')
repd('<strong>Sodrak 동일 리비전 재확인 (12:52 PT, 크롤 2026-11-29 20:52 UTC) — 평균 4.8·중앙값 5.0·범위 2–10·30개 기사, 분포 표시 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 — 08:49 리비전과 동일, 변경 없음); 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 유지; 신규 지적: 헤더 "최고: 10"은 분포(10점 0개, 최고 5점)와 모순 — 내부 불일치. 최종 통합 점수 4.0 유지.</strong>',
     '<strong>Sodrak 새 리비전 확인 (13:51 PT, 크롤 2026-11-29 21:51 UTC) — 평균 4.8·중앙값 5.0 유지, 분석 기사 30개 → 28개, 범위 2–10 → 0.0–10.0, 점수 분포 미표시로 평균 정합은 이번에 검증 불가 (28개 × 4.8 = 134.4, 반올림 표기); 참조 목록 화면 표시 6개 + 추가 참조 메타데이터 안내로 부분 확인; 12:49의 헤더 "최고: 10" 모순 지적은 해당 버전 기준 유지 — 새 리비전은 분포 미표시라 검증 보류; 새 리비전 주간 마감 표기 1.0932는 Capital Street FX 계열 프린트로 우리 기준 종가 1.0935와 제공자 차이. 최종 통합 점수 4.0 유지.</strong>', 'desc Sodrak')
repd('다음 촉매: 스페인 총선 잠정 결과 진행 중(43% 개표, PP+Vox 182석)·공식 결과 23:00 UTC(PT 15:00), 독일 CPI 11-30,',
     '다음 촉매: 스페인 총선 잠정 개표 진행 중(89.97%, PP+Vox+UPN 186석)·공식 결과 23:00 UTC(PT 15:00), 독일 CPI 11-30,', 'desc catalysts')
feed = feed[:di+len('<description>')] + old_inner + feed[dj:]
NEW_ITEM = ("""    <item>
      <title>스페인 총선 잠정 개표 89.97% — PP+Vox+UPN 186석 과반 (잠정, 확정 아님)</title>
      <link>https://www.elconstitucional.es/en/spain-general-election-2026-results-live-29n-vote-count-today_98_126.html</link>
      <guid isPermaLink="false">currency-updates-2026-11-29-spain-90pct</guid>
      <pubDate>Sun, 29 Nov 2026 21:49:00 GMT</pubDate>
      <description>스페인 총선 잠정 개표 89.97% (22:50 CET, 내무부 잠정 집계): PP 132석·PSOE 116석·Vox 52석, PP+Vox 184석·PP+Vox+UPN 186석으로 과반 176석 확보 (+10석) — 43% 개표 기준 182석에서 과반 폭 확대, Vox는 2023년 33석에서 52석으로 +19석. 53.3% 개표 기준 PP 133·PSOE 118·Vox 50, 합계 183석; 67% 개표 기준 PP 136·PSOE 117·Vox 50, 합계 188석(PP+Vox+UPN) — 개표 진행 중 의석 소폭 변동, 과반 방향은 일관되게 확인. 아직 잠정 개표일 뿐 확정 아님 — 공식 결과는 23:00 UTC(PT 15:00) 이후. Vox의 첫 전국 연정 진입 가능성 — 월요일 EUR 개장 첫 반응. 금요일 종가 EUR/USD 1.0935·정산 Brent $95.44·WTI $83.08 유지. 정보 제공일 뿐 매매 조언이 아닙니다. 실시간 시세는 직접 확인하세요.</description>
    </item>
""")
anchor = "    <item>\n      <title>스페인 총선 잠정 결과 — PP+Vox 181–182석 과반 (잠정, 확정 아님)</title>"
assert anchor in feed, '12:49 provisional item anchor missing'
feed = feed.replace(anchor, NEW_ITEM + anchor, 1)
open('feed.xml', 'w', encoding='utf-8').write(feed)
print('feed done')

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-29 12:49 PST', '2026-11-29 13:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '최근 재확인:</strong> 2026-11-29 12:49–12:52 PT — Sodrak 08:49 리비전과 동일, 변경 없음 (평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인) · 트리거 있음: 스페인 잠정 결과 (PP+Vox 181–182석 과반 — 잠정, 확정 아님) (자세한 기록은 맨 아래 변경 로그)',
    '최근 재확인:</strong> 2026-11-29 13:49–13:51 PT — Sodrak 새 리비전(지표 변경): 평균 4.8·중앙값 5.0 유지, 기사 30개 → 28개, 범위 2–10 → 0.0–10.0, 분포 미표시로 정합 부분 검증만 가능 · 트리거 있음: 스페인 잠정 개표 89.97% (PP+Vox+UPN 186석 과반 — 잠정, 확정 아님) (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
cmp_ = rep(cmp_, '2026-11-29 20:52 UTC 크롤 기준 동일 리비전 재확인', '2026-11-29 21:51 UTC 크롤 기준 새 리비전 확인', cnt=2, name='compare crawl')
cmp_ = rep(cmp_, '(본문 표시, 2026-11-29 20:52 UTC 크롤 재확인)', '(본문 표시, 2026-11-29 21:51 UTC 크롤 재확인)', name='compare date cell')
cmp_ = rep(cmp_,
    '<td>2026-11-29 (본문 표시, 2026-11-29 21:51 UTC 크롤 재확인)</td><td><span class="warn">날짜 다름</span> — B는 08:49 리비전과 동일(12:49 재확인), A는 금요일 거래일 기준 유지</td>',
    '<td>2026-11-29 (본문 표시, 2026-11-29 21:51 UTC 크롤 재확인)</td><td><span class="warn">날짜 다름</span> — B는 새 리비전(13:49 확인), A는 금요일 거래일 기준 유지</td>', name='compare date row')
old_a = ("기사 342개 (12:49 갱신: elconstitucional 스페인 잠정 결과(43% 개표)·poliwave 스페인 잠정 결과(26.3% 개표)·tradersagency OPEC+ 공식 성명·thefreedompress 호르무즈 IRGC 성명(IANS/Xinhua)·ceoeconomy Fed 완전 반영·risingstarstocks ECB 인상과 유로 약세 6개 추가; depor 20.26% 개표 스냅샷은 43% 기준에 superseded돼 제외; next-edition PP 과반 미달은 PP 단독 기준으로는 정확 — elconstitucional·poliwave가 개표 수치 커버; devdiscourse 호르무즈 Tasnim [302]·jfeed [330]·thenewswire 후티 5건 주장 [292]·apprised.news [279]는 이미 참조라 제외; hathalyoum·cumhuriyet·auranews 호르무즈 보도는 동일 IRGC 성명이라 제외; kivorent·forexrev·bworldonline OPEC+ 보도는 tradersagency와 동일 공식 성명이라 제외; webull·meridian의 선물 내재 100% 판독은 ceoeconomy와 동일 가격 반영이라 제외; weex 프랑스 스프레드는 이미 참조 [334]; ucapital·economies.com·arincen·ccvia·naif 주말 indicative는 swiftedge [135]가 이미 참조라 제외; "
    "주: 분포 합계 343개는 참조 342개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
new_a = ("기사 345개 (13:49 갱신: lavozdelsur 스페인 잠정 결과(53.3% 개표)·orain 스페인 잠정 결과(67% 개표)·dataforgestudio 유가 주간 정리 3개 추가; elconstitucional [349] 제목은 동일 URL 라이브 페이지의 89.97% 개표 기준으로 갱신; macrostream Nomura HICP 전망 하향·europesays HICP 프리뷰·noodles FedWatch 98.6%·predictionmarketspicks Fed 트래커·energyreader 주말 Brent는 이미 참조라 제외; cumhuriyetdaily·newsoneusa·hit.tv 호르무즈 보도는 동일 IRGC 성명이라 제외; eigof WTI $83.33 표기는 Reuters 정산가($83.08)와 충돌해 제외; sellthenews BdF '과잉반응' 기사는 총리명 오기('Emmanuel Moulin')로 신뢰도 낮아 제외; rapporteur·theapexwire 스페인 개표 스냅샷은 elconstitucional 89.97% 기준에 superseded돼 제외; "
    "주: 분포 합계 346개는 참조 345개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
cmp_ = rep(cmp_, old_a, new_a, name='compare A cell')
cmp_ = rep(cmp_,
    '평균 <strong>4.8</strong> · 중앙값 <strong>5.0</strong> · 범위 2–10 · 분석 기사 30개 · 점수 분포 표시 (5점 28개·2점 2개) — 합계 30 = 표기 30, 평균 재계산 144/30 = 4.8 정합 (08:49 재확인 — 새 리비전; 09:49 재확인 — 동일 리비전, 변경 없음; 10:49 재확인 — 동일 리비전, 변경 없음; 11:49 재확인 — 동일 리비전, 변경 없음; 12:49 재확인 — 동일 리비전, 변경 없음)',
    '평균 <strong>4.8</strong> · 중앙값 <strong>5.0</strong> · 범위 0.0–10.0 · 분석 기사 28개 · 점수 분포 미표시 — 28개 × 평균 4.8 = 134.4로 반올림 표기, 분포 없이는 정합 검증 불가 (13:49 재확인 — 새 리비전, 지표 변경; 08:49–12:49 재확인은 30개·범위 2–10·분포 표시로 정합 확인)', name='compare B cell')
cmp_ = rep(cmp_,
    '<span class="ok">B 정합 확인</span> — 점수 분포 표시로 평균 4.8의 내부 정합성을 확인 (144/30 = 4.8). 최종 대표값은 양 평균의 평균 (3.2+4.8)/2 = <strong>4.0</strong> (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값)',
    '<span class="warn">B 부분 검증</span> — 분포 미표시로 평균 4.8의 내부 정합성을 이번에는 검증 불가 (28개 기준 합계는 134.4로 반올림 표기). 최종 대표값은 양 평균의 평균 (3.2+4.8)/2 = <strong>4.0</strong> (이전 4.1은 Sodrak 5.0 반영 시 마지막 확인값)', name='compare B verdict')
cmp_ = rep(cmp_,
    '분포 합계 343개 vs 표기 기사 수 342개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1100/343 = 3.21 → 3.2)',
    '분포 합계 346개 vs 표기 기사 수 345개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1109/346 = 3.21 → 3.2)', name='compare consistency A')
cmp_ = rep(cmp_,
    '점수 분포 표시됨 — 합계 30개 = 표기 30개, 평균 4.8 재계산 정합 (144/30 = 4.8). 단, 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 (목록 잘림 가능성); 단, 헤더 “최고: 10”은 분포(10점 0개, 최고 5점)와 모순 — 내부 불일치 (12:49 신규 지적)',
    '점수 분포 미표시 — 합계 검증 불가 (28개 × 4.8 = 134.4, 반올림 표기). 참조 목록 화면 표시 6개 + 추가 참조 메타데이터 안내 — 목록 잘림으로 부분 확인. 범위 표기 0.0–10.0으로 변경 (이전 2–10) — 0점·10점 기사 존재 여부는 분포 미표시로 확인 불가; 헤더 “최고: 10” 모순 지적(12:49)은 해당 버전 기준 유지, 이번에는 검증 보류.', name='compare consistency B')
cmp_ = rep(cmp_,
    '<span class="ok">양쪽 정합</span> — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 분포 합계·평균 정합 확인 (02:49의 B 검증 불가는 해소됨). 단, B의 헤더 “최고: 10”은 분포와 모순되는 내부 불일치, 참조 목록 29개 vs 분포 30개 차이는 확인 불가로 기록',
    '<span class="warn">A 정합 · B 부분 검증</span> — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 분포 미표시로 평균 정합 검증 불가 (08:49–12:49의 분포 정합 확인은 해당 버전 기준 유지). B의 범위·기사 수 변경은 새 리비전으로 기록, 참조 목록 잘림은 확인 불가로 기록', name='compare consistency verdict')
cmp_ = rep(cmp_,
    '02:49→08:49 PT 사이 47개→30개로 교체, 평균 5.0→4.8 (−0.2) — 분포 표시로 교체 내역 부분 검증 가능 (5점 28·2점 2)',
    '08:49→13:49 PT 사이 30개→28개로 교체, 평균 4.8 유지·범위 2–10→0.0–10.0 — 분포 미표시로 교체 내역 검증 불가', name='compare methodology')
cmp_ = rep(cmp_,
    '<span class="warn">교체 확인</span> — 47개→30개 축소는 기사 교체, 분포 표시로 평균 검증 가능해짐 (02:49의 검증 불가는 해소됨)',
    '<span class="warn">교체 확인</span> — 30개→28개 축소는 기사 교체, 분포 미표시로 평균 검증은 이번에 불가 (08:49–12:49의 분포 정합 확인은 해당 버전 기준 유지)', name='compare methodology verdict')
cmp_ = rep(cmp_,
    '1.0950을 매도 목표·저항선으로 제시 — 금요일 종가 1.0935가 이미 목표 아래로, 목표 시점 낙후 (08:49 새 리비전에도 1.0986 저항·1.0950 매도 목표 유지)',
    '1.0950을 매도 목표·저항선으로 제시 — 금요일 종가 1.0935가 이미 목표 아래로, 목표 시점 낙후 (08:49 리비전 기준; 13:49 새 리비전은 기술적 구간이 화면 잘림으로 미확인, 주간 마감 표기 1.0932는 Capital Street FX 계열 프린트로 우리 기준 종가 1.0935와 제공자 차이)', name='compare price B')
cmp_ = rep(cmp_,
    '대칭 삼각형 패턴: 저항 1.0986, 1.0980 아래 하락 시 1.0864까지, 1.10 위 안착 시 1.1113까지; 1.0950 매도 목표 유지',
    '대칭 삼각형 패턴: 저항 1.0986, 1.0980 아래 하락 시 1.0864까지, 1.10 위 안착 시 1.1113까지; 1.0950 매도 목표 유지 (13:49 새 리비전은 기술적 구간이 화면 잘림으로 미확인 — 08:49 리비전 기준 유지)', name='compare tech B')
cmp_ = rep(cmp_,
    '코어 PCE 3.3% (예상 상회), Q3 GDP 4.3%, Shinyoung Fed 12월 +25bp·1분기 추가 1회 → 4.25–4.50% 전망, United Fidelity Bank 파산(2024년 이후 최대, AP·CNN·FDIC 확인 — 사건 자체 확인됨), 이란 리알 달러당 ~3백만 리알 급락 (Investing.com 인용), S&P 500 10월 고점 대비 11.6% 하락 조정 국면 (Sodrak 인용, 독립 확인 없음)',
    '코어 PCE 3.3% (예상 상회), Q3 GDP 4.3%, Shinyoung Fed 12월 +25bp·1분기 추가 1회 → 4.25–4.50% 전망, United Fidelity Bank 파산(2024년 이후 최대, AP·CNN·FDIC 확인 — 사건 자체 확인됨), 이란 리알 달러당 ~3백만 리알 급락 (Investing.com 인용), S&P 500 10월 고점 대비 11.6% 하락 조정 국면 (Sodrak 인용, 독립 확인 없음), DXY 11월 10년 만의 최강 월간 상승률 주장 (Sodrak 인용, 독립 확인 없음)', name='compare macro B')
cmp_ = rep(cmp_,
    '대체로 일치</span> — Q3 GDP 4.3%는 BEA 2차 추정치와 일치. United Fidelity 파산은 우리 보고서가 AP·CNN·FDIC로 독립 확인해 참조 [333] 추가. 이란 리알·S&P 500 조정은 Sodrak 인용 수준으로만 기록, Morgan Stanley 1.08·$332bn은 새 리비전에서 소멸',
    '대체로 일치</span> — Q3 GDP 4.3%는 BEA 2차 추정치와 일치. United Fidelity 파산은 우리 보고서가 AP·CNN·FDIC로 독립 확인해 참조 [333] 추가. 이란 리알·S&P 500 조정·DXY 월간 상승률 주장은 Sodrak 인용 수준으로만 기록, Morgan Stanley 1.08·$332bn은 새 리비전에서 소멸', name='compare macro verdict')
cmp_ = rep(cmp_,
    '<td>342개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>',
    '<td>345개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>', name='compare src A')
cmp_ = rep(cmp_,
    '참조 목록 화면 표시 29개 (분포 표기 30개와 1개 차이 — 목록 잘림 가능성). 확인된 참조에 YouTube·X·news.google.com·podcast(Apple)·vocal.media 포함 — 약한 출처 비판 유지. 구 버전(v2 기준) 각주 38개 중 [1] X 게시물·[15] BigGo 쇼핑 페이지 혼입·[13] “ECB 금리 인하” 충돌은 구 버전 지적',
    '참조 목록 화면 표시 6개 + 추가 참조 메타데이터 안내 (분포 표기 28개 — 목록 잘림으로 부분 확인). 본문 인용에 pinterest·news.google.com·인도네시아 지역 매체(suaragarut·demokratis) 포함 — 약한 출처 비판 유지. 구 버전(v2 기준) 각주 38개 중 [1] X 게시물·[15] BigGo 쇼핑 페이지 혼입·[13] “ECB 금리 인하” 충돌은 구 버전 지적', name='compare src B')
cmp_ = rep(cmp_,
    '<span class="warn">부분 확인</span> — 목록 표시 29개 vs 분포 30개, 1개 차이. 확인된 참조에 약한 출처 포함. 구 버전 오염 지적은 해당 버전 기준 유지',
    '<span class="warn">부분 확인</span> — 목록 표시 6개 vs 분포 28개, 목록 잘림으로 부분 확인. 본문 인용에 약한 출처 포함. 구 버전 오염 지적은 해당 버전 기준 유지', name='compare src verdict')
cmp_ = rep(cmp_,
    '보고서 날짜 2026-11-29 본문 표시, 리비전 수·갱신 시각 미표시 (2026-11-29 21:51 UTC 크롤 기준 새 리비전 확인)',
    '보고서 날짜 2026-11-29 본문 표시, 리비전 수·갱신 시각 미표시 (2026-11-29 21:51 UTC 크롤 기준 새 리비전 확인 — 기사 30개→28개, 범위 2–10→0.0–10.0)', name='compare revision row')
cmp_ = rep(cmp_,
    'Sodrak은 08:49 새 리비전(평균 4.8·중앙값 5.0·30개 기사, 분포 표시로 평균 정합 확인 144/30 = 4.8)과 동일하며 11:49 재확인(크롤 19:52 UTC)과 12:49 재확인(크롤 20:52 UTC)에서 변경이 없었고, 참조 목록 화면 표시 29개 vs 분포 표기 30개의 1개 차이는 확인 불가로 기록합니다. 헤더 “최고: 10”은 분포(10점 0개, 최고 5점)와 모순 — 내부 불일치로 기록합니다.',
    'Sodrak은 13:49에 새 리비전으로 변경됐습니다 — 평균 4.8·중앙값 5.0 유지, 분석 기사 30개 → 28개, 범위 2–10 → 0.0–10.0, 점수 분포 미표시로 평균 정합은 이번에 검증 불가 (28개 × 4.8 = 134.4, 반올림 표기). 참조 목록은 화면 잘림으로 부분 확인 (표시 6개 + 추가 참조 메타데이터 안내). 헤더 “최고: 10” 모순 지적(12:49)은 해당 버전 기준 유지 — 새 리비전은 분포 미표시라 검증 보류합니다. 새 리비전의 주간 마감 표기 1.0932는 Capital Street FX 계열 프린트로, 우리 기준 종가 1.0935와 제공자 차이입니다.', name='final conclusion')
cmp_ = rep(cmp_,
    '12:49 갱신에서 A 평균 3.2 유지, 참조 336개 → 342개)',
    '13:49 갱신에서 A 평균 3.2 유지, 참조 342개 → 345개)', name='final conclusion refs')
cmp_ = rep(cmp_,
    '스페인 잠정 결과 (43% 개표, 21:47 CET) — PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위 — 출구조사(PP 131–136·Vox 44–48) 방향과 일치하나 잠정 결과로 확정 아님, 공식 결과는 23:00 UTC(PT 15:00) 이후; 2차 투표율 68.14% (1979년 이후 해당 시각 최고 기록).',
    '스페인 잠정 개표 89.97% (22:50 CET) — PP 132석·Vox 52석, PP+Vox+UPN 186석으로 과반 176석 확보 (+10석), PSOE 116석 2위 — 43% 개표 기준 182석에서 과반 폭 확대, Vox는 2023년 33석에서 52석으로 +19석, 첫 전국 연정 진입 가능성; 잠정 결과로 확정 아님, 공식 결과는 23:00 UTC(PT 15:00) 이후; 2차 투표율 68.14% (1979년 이후 해당 시각 최고 기록).', name='final trading')
cmp_ = rep(cmp_,
    'WP의 이란 Starlink 드론 지휘 보도는 단일 매체 보도, 미확인.</li>',
    'WP의 이란 Starlink 드론 지휘 보도는 단일 매체 보도, 미확인. 13:49 추가: 같은 IRGC 2척 주장의 확산 계속 — cumhuriyetdaily·newsoneusa·hit.tv도 동일 성명 전달 (동일 성명이라 참조 제외); jfeed (이미 참조 [330]): IRGC가 기뢰 피격 영상 공개를 주장하나 독립 확인 없음; 이란군 정찰 드론 격추 주장도 미확인; Sirik 어선 미 드론 피격 주장(2명 부상·1명 실종)은 thefreedompress [352] 이미 참조 — 모두 미확인 주장 유지.</li>', name='final down hormuz')
cmp_ = rep(cmp_,
    '신규 결정 없음 — 트리거 없음.</strong></li>',
    '신규 결정 없음 — 트리거 없음.</strong> <strong>13:49 PT 후속 보도 — dataforgestudio 주간 정리: WTI $83.08(주간 -0.16%), Brent 2월물 $90.84(주간 -1.24%) — 1월물 정산 $95.44와 혼동 금지; 미국이 베네수엘라·이라크의 OPEC 이탈을 압박했다는 보도 — 단일 출처 보도 수준으로만 기록. 신규 결정 없음 — 트리거 없음.</strong></li>', name='compare events li')
cmp_ = rep(cmp_,
    '2026-11-30(월) 독일 11월 CPI + 스페인 총선 공식 결과(오늘 23:00 UTC 발표)에 따른 월요일 갭 리스크</strong> — 잠정 결과(43% 개표) PP 133석·Vox 49석, PP+Vox 182석으로 과반 확보 (Poliwave 26.3% 개표 기준 PP 133·Vox 48, 합계 181석); Vox 연정 진입 여부가 관전 포인트',
    '2026-11-30(월) 독일 11월 CPI + 스페인 총선 공식 결과(오늘 23:00 UTC 발표)에 따른 월요일 갭 리스크</strong> — 잠정 개표 89.97% 기준 PP 132석·Vox 52석, PP+Vox+UPN 186석으로 과반 확보 (53.3% 기준 PP 133·Vox 50, 합계 183석; 67% 기준 PP 136·Vox 50, 합계 188석(PP+Vox+UPN)); Vox 연정 진입 여부가 관전 포인트', name='compare events spain')
cmp_ = rep(cmp_,
    '<li><strong>최고 점수 표기 모순(신규, 12:49):</strong> 헤더에 “최저: 2 | 최고: 10”으로 표기했으나 점수 분포에는 10점 0개(6–10점 모두 0개, 최고는 5점 28개) — 분포와 헤더가 모순됩니다. 평균 4.8·중앙값 5.0은 분포로 재계산해 정합하나, 최고 점수 표기는 오류로 기록합니다.</li>',
    '<li><strong>최고 점수 표기 모순(신규, 12:49):</strong> 헤더에 “최저: 2 | 최고: 10”으로 표기했으나 점수 분포에는 10점 0개(6–10점 모두 0개, 최고는 5점 28개) — 분포와 헤더가 모순됩니다. 평균 4.8·중앙값 5.0은 분포로 재계산해 정합하나, 최고 점수 표기는 오류로 기록합니다.</li><li><strong>Sodrak 새 리비전 — 기사 수·범위 변경, 분포 미표시(신규, 13:49):</strong> 평균 4.8·중앙값 5.0은 유지되나 분석 기사 수가 30개 → 28개로 줄고 범위 표기가 2–10 → 0.0–10.0으로 변경됐습니다. 점수 분포가 본문에 표시되지 않아 평균 4.8의 내부 정합성(합계 검증)은 이번에 확인할 수 없습니다 (28개 × 4.8 = 134.4로 반올림 표기; 5점 26개·2점 2개 = 134 → 4.786 ≈ 4.8이면 정합하나 미확인). 참조 목록도 화면 표시 6개 + 추가 참조 메타데이터 안내로 잘려 부분 확인만 가능합니다. 12:49의 “최고: 10” 모순 지적은 해당 버전 기준 유지 — 새 리비전은 분포 미표시라 검증 보류합니다. 새 리비전의 주간 마감 표기 1.0932는 Capital Street FX 계열 프린트로, 우리 기준 종가 1.0935와 제공자 차이입니다.</li>', name='compare critique sodrak 1349')
LOG = ('<div class="alert"><strong>13:49 PST 트리거 — 스페인 잠정 개표 89.97% (2026-11-29, 크롤 21:51 UTC):</strong> Sodrak browser.open 첫 시도 성공, <strong>새 리비전으로 변경됨</strong> — 보고서 날짜 2026-11-29 본문 표시, 평균 4.8·중앙값 5.0 유지, 분석 기사 <strong>30개 → 28개</strong>, 범위 <strong>2–10 → 0.0–10.0</strong>, 점수 분포 미표시로 평균 정합은 이번에 검증 불가 (28개 × 4.8 = 134.4, 반올림 표기). 참조 목록 화면 표시 6개 + 추가 참조 메타데이터 안내 — 목록 잘림으로 부분 확인. 12:49의 "최고: 10" 모순 지적은 해당 버전 기준 유지 — 새 리비전은 분포 미표시라 검증 보류. 새 리비전 주간 마감 표기 1.0932는 Capital Street FX 계열 프린트로 우리 기준 종가 1.0935와 제공자 차이. 최종 통합 점수 4.0 유지. 우리 보고서 변경 사항: 참조 342개 → <strong>345개</strong> (lavozdelsur 스페인 잠정 결과 53.3% 개표·orain 스페인 잠정 결과 67% 개표·dataforgestudio 유가 주간 정리 3개 추가; elconstitucional [349] 제목은 동일 URL 라이브 페이지의 89.97% 개표 기준으로 갱신; macrostream·europesays·noodles·predictionmarketspicks·energyreader는 이미 참조라 제외; cumhuriyetdaily·newsoneusa·hit.tv는 동일 IRGC 성명이라 제외), 평균 3.2·중앙값 3.0 유지. '
    '<strong>스페인 잠정 개표 89.97% (트리거):</strong> 22:50 CET — PP 132석·PSOE 116석·Vox 52석, PP+Vox+UPN 186석으로 과반 176석 확보 (+10석) — 43% 개표 기준 182석에서 과반 폭 확대, Vox는 2023년 33석에서 52석으로 +19석. 아직 잠정 개표일 뿐 확정 아님, 공식 결과 23:00 UTC(PT 15:00) 이후. OPEC+ 후속 보도만 확인 (dataforgestudio 주간 정리, 신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지 (Nomura HICP 전망 3.7%·코어 2.4%로 하향). 호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인, 영상 공개 주장도 미확인.</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
