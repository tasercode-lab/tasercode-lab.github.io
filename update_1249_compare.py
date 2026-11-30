# -*- coding: utf-8 -*-
"""Compare-only rerun for 12:49 (JSON/HTML/index/feed already updated)."""
def rep(s, old, new, cnt=1, name=''):
    n = s.count(old)
    assert n == cnt, f'{name}: expected {cnt} of {old[:70]!r}, got {n}'
    return s.replace(old, new)

# ---------- compare ----------
cmp_ = open('eurusd-compare.html', encoding='utf-8').read()
cmp_ = rep(cmp_, '2026-11-29 11:49 PST', '2026-11-29 12:49 PST', cnt=1, name='compare ts')
cmp_ = rep(cmp_,
    '최근 재확인:</strong> 2026-11-29 11:49–11:52 PT — Sodrak 08:49 리비전과 동일, 변경 없음 (평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인) · 트리거 있음: 스페인 출구조사 (PP 1위, PP+Vox 과반 턱걸이 — 확정 아님) (자세한 기록은 맨 아래 변경 로그)',
    '최근 재확인:</strong> 2026-11-29 12:49–12:52 PT — Sodrak 08:49 리비전과 동일, 변경 없음 (평균 4.8·중앙값 5.0·30개 기사, 분포 정합 재확인) · 트리거 있음: 스페인 잠정 결과 (PP+Vox 181–182석 과반 — 잠정, 확정 아님) (자세한 기록은 맨 아래 변경 로그)', name='compare hero')
cmp_ = rep(cmp_, '2026-11-29 19:52 UTC 크롤 기준 동일 리비전 재확인', '2026-11-29 20:52 UTC 크롤 기준 동일 리비전 재확인', cnt=2, name='compare crawl')
cmp_ = rep(cmp_,
    '<td>2026-11-29 (본문 표시, 2026-11-29 19:52 UTC 크롤 재확인)</td><td><span class="warn">날짜 다름</span> — B는 08:49 리비전과 동일(11:49 재확인), A는 금요일 거래일 기준 유지</td>',
    '<td>2026-11-29 (본문 표시, 2026-11-29 20:52 UTC 크롤 재확인)</td><td><span class="warn">날짜 다름</span> — B는 08:49 리비전과 동일(12:49 재확인), A는 금요일 거래일 기준 유지</td>', name='compare date row')
old_a = ("기사 336개 (11:49 갱신: antiguatribune 스페인 출구조사·zerohedge 스페인 출구조사·boereport OPEC+ 용량 평가 연기·newsoneusa 호르무즈 IRGC 2척 주장·political.org 호르무즈 트래커 5개 추가; swiftedge 주말 EUR/USD perp·ainvest OPEC+ 동결 분석은 이미 참조라 제외; briefly.co 출구조사 보도는 antiguatribune·zerohedge와 동일 RTVE/Sigma Dos 조사라 제외; Instagram 출구조사 게시물은 소셜 출처라 제외; predictionmarketspicks Fed 트래커 13:00 ET 업데이트는 이미 참조된 동일 URL이라 제외; kurums·wsnext Fed 확률은 이미 참조라 제외; Odaily/TradingView·bbx의 88–90%는 CME 종가와 충돌해 제외 유지; gate.com 프로필 글은 소셜 프로필 출처라 제외; thefreedompress·hathalyoum·jfeed 호르무즈 보도는 newsoneusa와 동일 IRGC 성명이라 제외; eigof 유가 표기는 Reuters 정산가와 충돌하는 2월물 혼동으로 제외; "
    "주: 분포 합계 337개는 참조 336개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
new_a = ("기사 342개 (12:49 갱신: elconstitucional 스페인 잠정 결과(43% 개표)·poliwave 스페인 잠정 결과(26.3% 개표)·tradersagency OPEC+ 공식 성명·thefreedompress 호르무즈 IRGC 성명(IANS/Xinhua)·ceoeconomy Fed 완전 반영·risingstarstocks ECB 인상과 유로 약세 6개 추가; depor 20.26% 개표 스냅샷은 43% 기준에 superseded돼 제외; next-edition PP 과반 미달은 PP 단독 기준으로는 정확 — elconstitucional·poliwave가 개표 수치 커버; devdiscourse 호르무즈 Tasnim [302]·jfeed [330]·thenewswire 후티 5건 주장 [292]·apprised.news [279]는 이미 참조라 제외; hathalyoum·cumhuriyet·auranews 호르무즈 보도는 동일 IRGC 성명이라 제외; kivorent·forexrev·bworldonline OPEC+ 보도는 tradersagency와 동일 공식 성명이라 제외; webull·meridian의 선물 내재 100% 판독은 ceoeconomy와 동일 가격 반영이라 제외; weex 프랑스 스프레드는 이미 참조 [334]; ucapital·economies.com·arincen·ccvia·naif 주말 indicative는 swiftedge [135]가 이미 참조라 제외; "
    "주: 분포 합계 343개는 참조 342개보다 1개 많음 — 02:49 집계 오류 이월, 기사별 점수가 JSON에 저장되지 않아 특정 불가, 평균·중앙값에는 영향 없음)")
cmp_ = rep(cmp_, old_a, new_a, name='compare A cell')
cmp_ = rep(cmp_,
    '10:49 재확인 — 동일 리비전, 변경 없음; 11:49 재확인 — 동일 리비전, 변경 없음)',
    '10:49 재확인 — 동일 리비전, 변경 없음; 11:49 재확인 — 동일 리비전, 변경 없음; 12:49 재확인 — 동일 리비전, 변경 없음)', name='compare B cell')
cmp_ = rep(cmp_,
    '분포 합계 337개 vs 표기 기사 수 336개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1083/337 = 3.21 → 3.2)',
    '분포 합계 343개 vs 표기 기사 수 342개 — 1개 차이 (02:49 집계 오류 이월, 기사별 점수 미저장으로 특정 불가); 평균 3.2·중앙값 3.0 재계산 정합 (1100/343 = 3.21 → 3.2)', name='compare consistency A')
cmp_ = rep(cmp_,
    '점수 분포 표시됨 — 합계 30개 = 표기 30개, 평균 4.8 재계산 정합 (144/30 = 4.8). 단, 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 (목록 잘림 가능성)',
    '점수 분포 표시됨 — 합계 30개 = 표기 30개, 평균 4.8 재계산 정합 (144/30 = 4.8). 단, 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 (목록 잘림 가능성); 단, 헤더 “최고: 10”은 분포(10점 0개, 최고 5점)와 모순 — 내부 불일치 (12:49 신규 지적)', name='compare consistency B')
cmp_ = rep(cmp_,
    '양쪽 정합</span> — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 분포 정합 확인 (02:49의 B 검증 불가는 해소됨). 참조 목록 29개 vs 분포 30개 차이는 확인 불가로 기록',
    '양쪽 정합</span> — A는 분포 합계 1개 차이 이월(평균·중앙값 정합), B는 분포 합계·평균 정합 확인 (02:49의 B 검증 불가는 해소됨). 단, B의 헤더 “최고: 10”은 분포와 모순되는 내부 불일치, 참조 목록 29개 vs 분포 30개 차이는 확인 불가로 기록', name='compare consistency verdict')
cmp_ = rep(cmp_,
    '<td>336개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>',
    '<td>342개, 1차 출처(Reuters·ECB·BEA 계열) 우선</td>', name='compare src A')
cmp_ = rep(cmp_,
    'Sodrak은 08:49 새 리비전(평균 4.8·중앙값 5.0·30개 기사, 분포 표시로 평균 정합 확인 144/30 = 4.8)과 동일하며 10:49 재확인(크롤 18:51 UTC)과 11:49 재확인(크롤 19:52 UTC)에서 변경이 없었고, 참조 목록 화면 표시 29개 vs 분포 표기 30개의 1개 차이는 확인 불가로 기록합니다.',
    'Sodrak은 08:49 새 리비전(평균 4.8·중앙값 5.0·30개 기사, 분포 표시로 평균 정합 확인 144/30 = 4.8)과 동일하며 11:49 재확인(크롤 19:52 UTC)과 12:49 재확인(크롤 20:52 UTC)에서 변경이 없었고, 참조 목록 화면 표시 29개 vs 분포 표기 30개의 1개 차이는 확인 불가로 기록합니다. 헤더 “최고: 10”은 분포(10점 0개, 최고 5점)와 모순 — 내부 불일치로 기록합니다.', name='final conclusion')
cmp_ = rep(cmp_,
    '11:49 갱신에서 A 평균 3.2 유지, 참조 331개 → 336개)',
    '12:49 갱신에서 A 평균 3.2 유지, 참조 336개 → 342개)', name='final conclusion refs')
cmp_ = rep(cmp_,
    '스페인 RTVE/Sigma Dos 출구조사 — PP 131–136석·Vox 44–48석, 합계 175–184석으로 과반 176석 턱걸이, PSOE 119–124석 2위 — 확정 아님, 잠정 결과는 21:00 CET(PT 12:00)부터; 2차 투표율 68.14% (1979년 이후 해당 시각 최고 기록).',
    '스페인 잠정 결과 (43% 개표, 21:47 CET) — PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위 — 출구조사(PP 131–136·Vox 44–48) 방향과 일치하나 잠정 결과로 확정 아님, 공식 결과는 23:00 UTC(PT 15:00) 이후; 2차 투표율 68.14% (1979년 이후 해당 시각 최고 기록).', name='final trading')
cmp_ = rep(cmp_,
    '신규 미확인 주장: 후티의 Jeddah 항구·모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장 — 공격이 아니라 위협 주장).</li>',
    '신규 미확인 주장: 후티의 Jeddah 항구·모든 사우디 홍해 항구 타격 위협 (Ras Isa 연료 터미널 공습에 대한 보복 주장 — 공격이 아니라 위협 주장). 12:49 추가: 같은 IRGC 2척 주장의 확산 계속 — devdiscourse Tasnim/Reuters [302]·jfeed [330]는 이미 참조; thefreedompress (IANS/Xinhua [352]): IRGC 성명 전문, Irani "호르무즈는 조건 충족 전까지 폐쇄 유지" 발언, Sirik 어선 미 드론 피격 주장 (2명 부상·1명 실종) 포함 — 모두 미확인 주장 유지. hathalyoum·cumhuriyet·auranews는 동일 IRGC 성명이라 제외 (auranews 이미 [272]). 신규 미확인 주장: 후티의 사우디 인프라 5건 공격 주장 (과거 48시간) + 사우디 주도 연합군 후티 자산 공습 — thenewswire [292]는 이미 참조; 사우디 당국 집계 9월 23일 이후 26명 사망 (23명은 공항 공격) — 사우디 당국 발표 인용 수준; IndiGo 리야드·담맘 운항 중단 12월 7일까지 연장. 사우디 리야드향 후티 미사일 요격 주장 (Khaleej Times 경유, apprised [279]는 이미 참조) — 단일 출처, 미확인. 이란군 정찰 드론 격추 주장도 미확인. WP의 이란 Starlink 드론 지휘 보도는 단일 매체 보도, 미확인.</li>', name='final down hormuz')
cmp_ = rep(cmp_,
    'ainvest 분석: IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d. 신규 결정 없음 — 트리거 없음.</strong></li>',
    'ainvest 분석: IEA 기준 10월 생산 32.07mb/d vs 목표 34.45mb/d, 실효 여유 생산능력 0.45mb/d. 신규 결정 없음 — 트리거 없음.</strong> <strong>12:49 PT 후속 보도 — tradersagency (OPEC 공식 성명): MSC 평가를 2027년 생산 기준의 참고자료로 승인, 일부 국가의 추가 협의를 2027년 3월 말까지 마무리, 신규 쿼터 결정은 2027년 6월 6일 43차 회의(또는 시장 여건상 더 이른 시점); Q1 목표 동결은 대의원 확인; kivorent·forexrev·bworldonline은 동일 공식 성명이라 제외. 신규 결정 없음 — 트리거 없음.</strong></li>', name='compare events li')
cmp_ = rep(cmp_,
    '2026-11-30(월) 독일 11월 CPI + 스페인 총선 결과(오늘 23:00 UTC 발표)에 따른 월요일 갭 리스크</strong> — Poliwave 전망 PP 137석·최다 의석 확률 62%, 과반 사실상 불가',
    '2026-11-30(월) 독일 11월 CPI + 스페인 총선 공식 결과(오늘 23:00 UTC 발표)에 따른 월요일 갭 리스크</strong> — 잠정 결과(43% 개표) PP 133석·Vox 49석, PP+Vox 182석으로 과반 확보 (Poliwave 26.3% 개표 기준 PP 133·Vox 48, 합계 181석); Vox 연정 진입 여부가 관전 포인트', name='compare events spain')
cmp_ = rep(cmp_,
    '<li><strong>분포 합계 불일치 해소(정정):</strong> 21:49 버전의 “26개 vs 36개” 불일치는 새 리비전에서 분포 합계 31개 = 표기 31개로 해소됐습니다. 평균 4.25·중앙값 4.0은 31개 분포로 재계산해 정합 확인했습니다. 단, 2점 기사 5개가 빠지고 고득점 기사 10개가 추가되는 교체라 단순 추가가 아닙니다.</li>',
    '<li><strong>분포 합계 불일치 해소(정정):</strong> 21:49 버전의 “26개 vs 36개” 불일치는 새 리비전에서 분포 합계 31개 = 표기 31개로 해소됐습니다. 평균 4.25·중앙값 4.0은 31개 분포로 재계산해 정합 확인했습니다. 단, 2점 기사 5개가 빠지고 고득점 기사 10개가 추가되는 교체라 단순 추가가 아닙니다.</li><li><strong>최고 점수 표기 모순(신규, 12:49):</strong> 헤더에 “최저: 2 | 최고: 10”으로 표기했으나 점수 분포에는 10점 0개(6–10점 모두 0개, 최고는 5점 28개) — 분포와 헤더가 모순됩니다. 평균 4.8·중앙값 5.0은 분포로 재계산해 정합하나, 최고 점수 표기는 오류로 기록합니다.</li>', name='compare critique max10')
cmp_ = rep(cmp_,
    '<tr><td>1월 추가 인상 확률 (최종 상승 요인 항목)</td><td>“58%까지 후퇴” (01:49 추가)</td><td><strong>정정:</strong> CME 11월 27일 종가 기준 65.5%로 반등 — 되돌림 재료 약화로 항목 문구 수정</td></tr>',
    '<tr><td>1월 추가 인상 확률 (최종 상승 요인 항목)</td><td>“58%까지 후퇴” (01:49 추가)</td><td><strong>정정:</strong> CME 11월 27일 종가 기준 65.5%로 반등 — 되돌림 재료 약화로 항목 문구 수정</td></tr><tr><td>스페인 총선 next-edition·zarknews 판정 (11:49)</td><td>11:49 실행이 next-edition의 “PP 과반 미달”과 zarknews의 “97.6% 개표, PP+Vox 191–197석”을 “서로 모순”으로 묶어 함께 미확인으로 제외</td><td><strong>정정 (12:49):</strong> 잠정 개표(43% 기준 PP+Vox 182석) 확인 — next-edition은 PP 단독(133석) 기준 과반 미달로 정확했고, zarknews의 191–197석은 개표와 충돌해 오보로 판정. 11:49 메모는 PP 단독과 PP+Vox 블록을 혼동한 것 — 정정합니다.</td></tr>', name='compare correction table')
LOG = ('<div class="alert"><strong>12:49 PST 트리거 — 스페인 잠정 결과 (2026-11-29, 크롤 20:52 UTC):</strong> Sodrak browser.open 첫 시도 성공, <strong>08:49 리비전과 동일, 변경 없음</strong> — 보고서 날짜 2026-11-29 본문 표시, 평균 4.8·중앙값 5.0 유지·범위 2–10·30개 기사, 점수 분포 표시 (5점 28개·2점 2개 = 30개, 합계 144/30 = 4.8 정합 재확인). 참조 목록 화면 표시 29개 vs 분포 표기 30개 — 1개 차이 유지. <strong>신규 지적: 헤더 “최고: 10”은 분포(10점 0개, 6–10점 모두 0개, 최고 5점)와 모순 — 내부 불일치.</strong> 최종 통합 점수 4.0 유지. 우리 보고서 변경 사항: 참조 336개 → <strong>342개</strong> (elconstitucional 스페인 잠정 결과 43% 개표·poliwave 스페인 잠정 결과 26.3% 개표·tradersagency OPEC+ 공식 성명·thefreedompress 호르무즈 IRGC 성명(IANS/Xinhua)·ceoeconomy Fed 완전 반영·risingstarstocks ECB 인상과 유로 약세 6개 추가; devdiscourse [302]·jfeed [330]·thenewswire [292]·apprised [279]는 이미 참조라 제외), 평균 3.2·중앙값 3.0 유지. '
    '<strong>스페인 잠정 결과 (트리거):</strong> 43% 개표(21:47 CET) — PP 133석·Vox 49석, 합계 182석으로 과반 176석 확보, PSOE 119석 2위 — 출구조사 방향과 일치하나 잠정 결과로 확정 아님, 공식 결과 23:00 UTC(PT 15:00) 이후. zarknews의 “97.6% 개표, PP+Vox 191–197석” 주장은 잠정 개표와 충돌해 오보로 판정; next-edition의 “PP 과반 미달”은 PP 단독(133석) 기준으로는 정확 — 11:49의 "모순" 판정은 PP 단독과 PP+Vox 블록을 혼동한 것으로 정정. Sodrak의 08:49 리비전은 출구조사·잠정 결과 발표 전 내용이라 스페인 결과 미반영 — 우리 보고서만 반영. OPEC+ 후속 보도만 확인 (공식 성명 — MSC 평가 승인, 쿼터 결정 2027년 6월 6일로 연기, 신규 결정 없음). Fed ~94–99%·ECB 91–94.4% 유지. 호르무즈 신규 독립 확인 사건 없음 — IRGC 2척 주장 확산만 확인, 후티 5건 공격 주장도 미확인.</div>')
cmp_ = rep(cmp_, '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', LOG + '\n<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>', name='compare log')
seg = cmp_[cmp_.find('</header>'):cmp_.find('<h2>📋')]
assert 'okbox' not in seg and 'alert' not in seg, 'log box between hero and table!'
open('eurusd-compare.html', 'w', encoding='utf-8').write(cmp_)
print('compare done')
print('ALL FILES UPDATED')
