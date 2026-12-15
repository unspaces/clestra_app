---
name: doctype-quotation-costing-template-item
description: Quotation Costing Template Item. 원가 계산 템플릿의 원가 코드별 수식 행
aliases: ["Quotation Costing Template Item"]
metadata:
  type: doctype
---
## DocType 정의
- `Quotation Costing Template Item`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 2개; 필수(*): `cost_code` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-formula-library]]: `formula` ("Formula") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `cost_code`: AA10/AC40/AB20/AB44/AC33/AC35/AC36/AB30/AC34/AD37/AD43/AD41/AD71/AB52/SP1 [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-quotation-costing-template]](`items`) [source: repo-doctypes | as-of: 2026-12-14]
