---
name: doctype-marketing-user
description: Marketing User. Marketing Settings의 승인자(approvers)·보고 수신자(report_recipients) Table MultiSelect가 쓰는 사용자 행 child DocType
aliases: ["Marketing User", "marketing_user"]
metadata:
  type: doctype
---
## DocType 정의
- `Marketing User`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개; 필수(*): `user` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-user]]: `user` ("User") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-marketing-settings]](`approvers`), [[doctype-marketing-settings]](`report_recipients`) [source: repo-doctypes | as-of: 2026-12-14]
