---
name: doctype-operation-report-team-writer
description: Operation Report Team Writer. Operation Report Team의 보고 작성자 사용자 행
aliases: ["Operation Report Team Writer"]
metadata:
  type: doctype
---
## DocType 정의
- `Operation Report Team Writer`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개; 필수(*): `user` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-user]]: `user` ("User") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-operation-report-team]](`writers`) [source: repo-doctypes | as-of: 2026-12-14]
