# Currency Updates Feed — GitHub Pages 배포용

이 폴더가 그대로 GitHub 저장소 루트에 올라가면 됩니다.

## 예상 고정 URL
- 페이지: https://tasercode-lab.github.io/
- RSS:    https://tasercode-lab.github.io/feed.xml

이 저장소는 사용자 사이트 저장소(tasercode-lab.github.io)라 RSS 주소가 https://tasercode-lab.github.io/feed.xml 로 확정됐습니다. 이 URL은 바꾸지 않습니다. 이후 갱신은 같은 feed.xml 파일을 덮어쓰는 방식으로만 합니다.

## GitHub에서 할 일 (1회)
1. 공개(public) 저장소 생성
2. 이 폴더의 파일(feed.xml, index.html, .nojekyll)을 저장소 루트에 업로드/푸시
3. Settings → Pages → Build and deployment → Source: Deploy from a branch → main / (root) 선택 후 Save
4. 몇 분 뒤 위 URL로 열리는지 확인

## 주의
- 기존 24개 브리프(2026-09-15–11-28) 원본은 현재 워크스페이스에 없어 feed.xml에는 2026-11-27 기준 스냅샷 항목만 들어 있습니다. 원본을 받으면 항목을 복원합니다.
- 장중 가격과 정산 가격은 구분 표기합니다. 숫자는 날짜·출처와 함께만 기록합니다.
