---
name: doctype-ncr
description: NCR. 월간 운영회의(Monthly Business Review)에서 보는 부적합 보고서(트러블 리포트) — 문제·원인·시정·예방 조치와 비용을 기록한다
aliases: ["NCR", "Non-conformance report", "부적합 보고서", "트러블 리포트"]
metadata:
  type: doctype
---
## DocType 정의
- `NCR`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- title_field: `title` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: KR Team Leader([[role-kr-team-leader]]), System Manager [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: 월간 운영회의([[doctype-monthly-business-review]])에 표시되는 부적합 보고서(트러블 리포트) [source: repo-doctypes | as-of: 2026-12-14]

## 필드
- 필드 16개; 필수(*): `occurred_on`, `project_name`, `title` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project` ("eClestra Project") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: occurred_on:Date, project_name:Data, title:Data, problem:Small Text, cause:Small Text, corrective_action:Small Text, preventive_action:Small Text, cost_material:Currency, cost_labor:Currency, cost_other:Currency, cost_by_client:Currency, total_cost:Currency, remark:Small Text [source: repo-doctypes | as-of: 2026-12-14]
- `category` 값: Technical issue / Technical support / Division / Design / Sales / Sub-contractor / Fab1 / Fab2 / Assemble / Paint / Installation / Warehouse 등; `status`: Open / Closed [source: repo-doctypes | as-of: 2026-12-14]
- 비용은 자재·인건비·기타·고객 부담·합계로 나눠 기록한다 [source: repo-doctypes | as-of: 2026-12-14]

## 변경 이력 (repo-git-log-part2)
- 5f2ff91f: NCR(이름 NCR-YYMM##)이 운영회의 보고(Operation Meeting → 12-07 Monthly Business Review, [[doctype-monthly-business-review]])의 NCR 탭으로 추가됐다 [source: repo-git-log-part2 | as-of: 2026-12-03]

## 운영
- 2026-12-03 기준 NCR 목록은 60건이었다 [source: session-eclestra-main | as-of: 2026-12-03]
