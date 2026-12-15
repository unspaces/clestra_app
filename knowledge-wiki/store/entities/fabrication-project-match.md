---
name: fabrication-project-match
description: Fabrication Project Match 페이지(/app/fabrication-project-match). 디자인 스케줄(Fabrication Schedule) 프로젝트 줄을 eClestra Project에 클릭으로 짝지어 Project Activity 히트맵에 디자인 일정이 보이게 하는 화면
aliases: ["Fabrication Project Match", "fabrication_project_match", "/app/fabrication-project-match"]
metadata:
  type: module
---
## 기능 (2026-12-09 신설)
- 2026-12-09 [[seyong]]이 "https://eclestra.com/app/project-match 처럼 만들어줄 수 있어요?"라고 요청해 엑셀 확인표 대신 [[project-match]]와 같은 방식으로 만든 화면이다 [source: session-eclestra-main | as-of: 2026-12-09]
- [[doctype-fabrication-schedule]]의 프로젝트 164개가 한 줄씩 나오고([[doctype-project]]에 짝지을 대상), 진행 중 38개가 위에, 그 안에서 골라야 하는 것이 먼저 나온다; 줄마다 지역, 종류, 기간, 수량, Sales가 보인다 [source: session-eclestra-main | as-of: 2026-12-09]
- 파란 버튼은 Project 세션 2차 짝짓기 추천 Project(77개), 회색 버튼은 그 밖 후보(회사, Job, 계약번호, 연도 표시), Other Project는 직접 검색, Create New Project는 새 Project 생성 표시다 [source: session-eclestra-main | as-of: 2026-12-09]
- 클릭하면 바로 저장되고 그 줄이 목록에서 빠지며 위에 남은 개수가 보인다; 지역 필터와 "Open only"가 있고 휴대폰 화면에서도 쓸 수 있다 [source: session-eclestra-main | as-of: 2026-12-09]
- Create New Project로 표시된 줄은 [[session-project]]가 규칙(Project Group([[doctype-project-group]]), Job ID([[code-job-id]]), 계약번호)대로 Project를 만들어 연결한다 [source: session-eclestra-main | as-of: 2026-12-09]
- 짝을 고르는 즉시 그 Project의 Project Activity 히트맵에 디자인 주가 보인다(히트맵이 Fabrication Schedule.project를 읽음) [source: session-eclestra-main | as-of: 2026-12-09]
- 코드 `page/fabrication_project_match/*.py`는 2026-12-09 05:39 UTC 저장되어 QR 세션([[session-qr]])의 HUP 때 함께 반영됐다 [source: session-eclestra-main | as-of: 2026-12-09]
- 페이지 역할: System Manager, Projects Manager, Projects User, Design Manager [source: session-eclestra-main | as-of: 2026-12-09]
- `get_queue(region, open_only)`: project가 없고 create_project=0인 줄을 (지역, 정규화한 이름)으로 묶고, 후보는 `project_candidates` JSON에 Project 필드를 붙여 보이며, 진행 중 먼저·verdict 순으로 정렬한다 [source: session-eclestra-main | as-of: 2026-12-09]
- `set_project(lines, project)`: project를 넣고 create_project를 끄거나, create_project=1로 표시한 뒤 저장한다; `saving` 가드로 중복 저장을 막는다 [source: session-eclestra-main | as-of: 2026-12-09]
- 2026-12-09 기준 164그룹(진행 중 38), 추천 77개; 커밋 `67f0ae5d` [source: session-eclestra-main | as-of: 2026-12-09]

## 변경 이력 (repo-git-log-part2)
- 67f0ae5d: 디자인 스케줄 묶음을 Project에 클릭으로 연결 — project-match와 같은 방식: 후보 버튼(2차 짝짓기 추천 = 파란색), Other Project, Create New Project [source: repo-git-log-part2 | as-of: 2026-12-09]
