---
name: doctype-operation-report-team
description: Operation Report Team. Monthly Business Review 팀 월간보고를 쓰는 팀(서울·구미 10팀) 목록과 팀별 작성자(Report Writers) 설정; 작성자만 그 팀 보고서를 고칠 수 있다
aliases: ["Operation Report Team", "Report Writers"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Operation Report Team`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 이름 규칙 `field:team_code`, title_field `team_name`, 권한 역할 KR Team Leader, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: 월간 운영회의([[doctype-monthly-business-review]])에서 보고하는 팀(Seoul과 Gumi) [source: repo-doctypes | as-of: 2026-12-14]
- 필드 7개: team_code(필수), team_name(필수), sequence("Order"), department → [[doctype-department]], company → [[doctype-company]], disabled, writers(Table MultiSelect) → [[doctype-operation-report-team-writer]] (user → [[doctype-user]]) [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 참조: [[doctype-operation-meeting-action]](`report_team`), [[doctype-team-monthly-report]](`report_team`) [source: repo-doctypes | as-of: 2026-12-14]

## 구조와 규칙
- 팀마다 `writers` Table MultiSelect(라벨 "Report Writers")가 있고, 자식 DocType `Operation Report Team Writer`([[doctype-operation-report-team-writer]])는 `user` Link 하나를 가진다(2026-12-03 신설) [source: session-eclestra-main | as-of: 2026-12-03]
- `validate`는 작성자에게 [[role-kr-team-leader]]가 없으면 경고한다 [source: session-eclestra-main | as-of: 2026-12-03]
- `can_edit(team, user)`: 작성자 목록이 비어 있으면 모두 편집 가능, Administrator·System Manager는 항상 가능; [[doctype-team-monthly-report]]가 이 규칙을 쓴다 [source: session-eclestra-main | as-of: 2026-12-03]
- 팀 코드: SALES, SUPPORT, A.M.T, IT, DESIGN, PM, GUMI, TECH, PRODUCTION, GUMI_SUPPORT [source: session-eclestra-main | as-of: 2026-12-03]

## 운영
- 2026-12-04 기준 문서 10건(팀 10개)이고 [[business-review-kr]]의 Setup 카드에 링크가 있다 [source: session-eclestra-main | as-of: 2026-12-04]

## 미결: 작성자 지정 상태
- 2026-12-03 팀별 작성자 후보 목록이 제안됐고 SALES와 SUPPORT는 계정을 확정하지 못했다; 작성자 확정은 세용님([[seyong]]) 결정 대기였다 [source: session-eclestra-main | as-of: 2026-12-03]
