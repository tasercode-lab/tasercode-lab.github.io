import sys

path = 'eurusd-compare.html'
h = open(path, encoding='utf-8').read()
orig = h

def rep(old, new, name):
    global h
    n = h.count(old)
    assert n == 1, f'{name}: anchor count {n}'
    h = h.replace(old, new)

# 1. Timestamp
rep('🕒 최종 갱신: 2026-11-30 06:49 PST (America/Los_Angeles)',
    '🕒 최종 갱신: 2026-11-30 07:04 PST (America/Los_Angeles)', 'timestamp')

# 2. Hero recheck line
rep('2026-11-30 06:49–06:50 PT — Sodrak 동일 리비전(점수·기사 수 동일), 본문은 독일 소매판매·수입물가 발표를 당일 부분 반영 (평균 3.74·중앙값 4.0·92개·범위 1–9, 분포 표시로 정합 확인) · A 평균 3.1 유지, 최종 통합 3.4 유지 · 트리거 없음: 월요일 유럽 오전 소폭 변동 지속·유가 장중 +1.3~1.4%·독일 소매판매 예상 하회·수입물가 급등·IRGC 4번째 주장 미확인·Lagarde 청문회 진행 중, 실질 움직임 없음 (자세한 기록은 맨 아래 변경 로그)',
    '2026-11-30 07:04 PT — 정정: 06:49의 프랑스 침체 비판은 오류로 판정, Sodrak 동일 리비전 재확인, 변경 없음 (평균 3.74·중앙값 4.0·92개·범위 1–9, 분포 표시로 정합 확인) · 독일 소매판매·수입물가·중국 PMI 반영은 00:49 리비전에 이미 포함됨 · A 평균 3.1 유지, 최종 통합 3.4 유지 (자세한 기록은 맨 아래 변경 로그)', 'hero')

# 3. Report-date row B cell
rep('2026-11-30 (보고서 날짜 표기 있음; 06:49 실행 크롤 2026-11-30 14:50 UTC 재확인 — 동일 리비전(점수·기사 수 동일), 본문은 독일 소매판매·수입물가·중국 PMI 발표를 당일 부분 반영해 갱신; 11월 30일~12월 4일 주간 전망·스페인 결과·OPEC+ 실패·프랑스 CPI 둔화 반영)',
    '2026-11-30 (보고서 날짜 표기 있음; 06:49 실행 크롤 2026-11-30 14:50 UTC 재확인 — 동일 리비전(점수·기사 수 동일), 변경 없음; 독일 소매판매·수입물가·중국 PMI 반영은 00:49 리비전에 이미 포함; 11월 30일~12월 4일 주간 전망·스페인 결과·OPEC+ 실패·프랑스 CPI 둔화 반영)', 'report-date row')

# 4. Verdict cell of '핵심 거시' row — restore pre-06:49 text
rep('스페인 결과·OPEC+ 실패는 양쪽 모두 반영. 단, Sodrak의 \'프랑스 기술적 침체 진입\' 서술은 INSEE 확정치(Q1 -0.2%·Q2 0.0%·Q3 -0.2%)와 충돌하는 오류로, 우리 보고서는 03:49에 정정했고 Sodrak은 유지 중 — 이 항목은 불일치 (06:49 비판 항목 참조).',
    '프랑스 침체·스페인 결과·OPEC+ 실패는 양쪽 모두 반영.', 'verdict cell')

# 5. Conclusion sentence — restore pre-06:49 text
rep('새 리비전은 스페인 결과·OPEC+ 실패를 반영해 우리 보고서와 방향이 일치합니다. 단, Sodrak이 \'프랑스 기술적 침체 진입\'으로 서술한 부분은 INSEE 확정치(Q1 -0.2%·Q2 0.0%·Q3 -0.2%)와 충돌하는 오류로, 우리 보고서는 03:49에 정정한 바 있습니다 (06:49 비판 항목 참조). 차이는 가격 시점',
    '새 리비전은 스페인 결과·OPEC+ 실패·프랑스 침체를 반영해 우리 보고서와 방향이 일치합니다. 차이는 가격 시점', 'conclusion')

# 6. False critique item — replace whole <li>...</li> with a corrected entry
marker = '<strong>프랑스 기술적 침체 서술 오류 (신규, 06:49):</strong>'
assert h.count(marker) == 1, f'critique marker count {h.count(marker)}'
start = h.rfind('<li>', 0, h.index(marker))
end = h.index('</li>', h.index(marker)) + len('</li>')
corrected = ('<li><strong>프랑스 기술적 침체 서술 — Sodrak 정합 (정정, 07:04):</strong> 06:49에 \'Sodrak의 프랑스 기술적 침체 서술은 오류\'라고 기록했으나 이는 잘못된 비판입니다. '
    'INSEE 2026-11-27 수정 국민계정 기준 Q2는 미반올림 -0.02%(헤드라인 0.0%로 반올림)이므로 Q1 -0.2%·Q2 -0.02%·Q3 -0.2%는 3분기 연속 위축으로 기술적 침체에 해당합니다 (Reuters 보도; 13:49 정정의 정정으로 03:49 정정 철회됨). '
    '06:49 비판은 철회 전인 03:49 정정(8월 상세 계정 기준)을 근거로 한 것으로, 우리 보고서의 최신 입장(프랑스 기술적 침체(Q3 -0.2%)가 유로 약세 요인으로 재확인됨) 및 22:49 기록(\'Sodrak의 프랑스 기술적 침체 서술은 INSEE 기준과 일치해 오류가 아님\')과도 모순됩니다. '
    'Sodrak의 서술은 오류가 아니며, 대조표 \'핵심 거시\' 행 판정과 결론 문장을 \'대체로 일치\'로 복원합니다.</li>')
h = h[:start] + corrected + h[end:]

# 7. Change-log correction alert, inserted immediately before the 정정표 h3
anchor = '<h3>✏️ 정정표 — 틀린 정보와 확정값</h3>'
assert h.count(anchor) == 1
alert = ('<div class="alert"><strong>07:04 PT 정정 (06:49 실행 후속):</strong> 06:49 갱신이 비교 페이지에 남긴 \'프랑스 기술적 침체 서술 오류\' 비판은 잘못됐습니다. '
    'INSEE 2026-11-27 수정 국민계정 기준 Q2는 미반올림 -0.02%(헤드라인 0.0%로 반올림)이므로 Q1 -0.2%·Q2 -0.02%·Q3 -0.2%는 3분기 연속 위축으로 기술적 침체에 해당합니다 (Reuters 보도; 13:49 정정의 정정, 커밋 eac5129로 03:49 정정 철회됨). '
    '06:49 비판은 철회 전인 03:49 정정(8월 상세 계정, Q2 0.0% 보합 기준)을 근거로 했고, 우리 보고서의 최신 입장(프랑스 기술적 침체(Q3 -0.2%)가 유로 약세 요인으로 재확인됨)과도 모순됩니다. '
    'Sodrak의 \'프랑스 기술적 침체 진입\' 서술은 오류가 아니며, 대조표 \'핵심 거시\' 행 판정·결론 문장·비판 항목을 \'대체로 일치\'로 복원했습니다. '
    '같은 오류: 06:49의 \'Sodrak 본문 당일 부분 갱신\' 서술도 잘못됐습니다 — 독일 소매판매·수입물가·중국 PMI 반영은 00:49 리비전에 이미 포함돼 있었고, 00:49(크롤 08:50 UTC)와 06:49(크롤 14:50 UTC) 직접 확인 본문은 동일합니다. '
    '히어로 재확인 줄과 \'보고서 날짜\' 행을 \'동일 리비전, 변경 없음\'으로 바로잡았습니다. 최종 통합 점수 3.4 유지 (변경 없음).</div> ')
h = h.replace(anchor, alert + anchor)

assert h != orig
open(path, 'w', encoding='utf-8').write(h)
print('OK — all 7 fixes applied')
