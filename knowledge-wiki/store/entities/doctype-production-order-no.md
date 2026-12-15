---
name: doctype-production-order-no
description: Production Order No. 국가·공장·자릿수·생산 지시 번호·프로젝트를 담는 번호 기록
aliases: ["Production Order No"]
metadata:
  type: doctype
---
## DocType 정의
- `Production Order No`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 6개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project` ("Project") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: 2digits:Int, 3digits:Int, po_no:Int [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `country` 값: Korea / Japan / HK / SGP / China / France / USA; `factory` 값: Gumi / Taicang / France [source: repo-doctypes | as-of: 2026-12-14]
