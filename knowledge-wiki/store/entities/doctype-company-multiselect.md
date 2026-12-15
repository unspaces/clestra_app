---
name: doctype-company-multiselect
description: Company Multiselect. 회사(표준 Company)를 여러 개 고르는 자식 표(Opportunities 경쟁사)
aliases: ["Company Multiselect"]
metadata:
  type: doctype
---
## DocType 정의
- `Company Multiselect`는 Clestra CRM 모듈(폴더 `clestra_crm`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-opportunities]](`competitors`) [source: repo-doctypes | as-of: 2026-12-14]
