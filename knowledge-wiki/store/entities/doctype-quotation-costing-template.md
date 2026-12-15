---
name: doctype-quotation-costing-template
description: Quotation Costing Template. 제품 구분별 원가 코드→수식 템플릿
aliases: ["Quotation Costing Template"]
metadata:
  type: doctype
---
## DocType 정의
- `Quotation Costing Template`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 변경 이력 기록(track_changes) [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:template_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 5개; 필수(*): `template_name`, `items` [source: repo-doctypes | as-of: 2026-12-14]
- Table `items` ("Items") → [[doctype-quotation-costing-template-item]] (자식 표 필드 2개, Link 대상 [[doctype-formula-library]]) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: template_name:Data, product_section:Data, is_active:Check, description:Small Text [source: repo-doctypes | as-of: 2026-12-14]
