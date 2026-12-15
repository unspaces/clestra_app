---
name: doctype-operation-meeting-action
description: Operation Meeting Action. 월간 운영회의(Monthly Business Review) 결정·조치 행
aliases: ["Operation Meeting Action"]
metadata:
  type: doctype
---
## DocType 정의
- `Operation Meeting Action`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 4개; 필수(*): `action` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-operation-report-team]]: `report_team` ("Team") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `status`: Open/Done [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: action:Small Text, due_date:Date [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-monthly-business-review]](`actions`) [source: repo-doctypes | as-of: 2026-12-14]
