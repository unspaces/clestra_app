---
name: doctype-opportunities
description: Opportunities. Clestra CRM 모듈의 영업 기회 문서 — 영업 단계·금액·마진·성공 확률·경쟁사·실주 사유·일정을 기록한다
aliases: ["Opportunities", "Opportunity", "영업 기회"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Opportunities`는 Clestra CRM 모듈(폴더 `clestra_crm`)의 커스텀 DocType이다; 이 자료에는 autoname·title_field가 없음 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Projects Manager, Projects User, Sales Manager, Sales Master Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드 (repo 기준)
- 필드 32개, 필수 필드 없음 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company"), `lost_against` ("Lost Against") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-customer]]: `customer`; Link → [[doctype-currency]]: `currency`; Link → [[doctype-user]]: `sales_rep` ("Sales Rep.") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `products` ("Products") [source: repo-doctypes | as-of: 2026-12-14]
- Table MultiSelect `competitors` ("Competitors") → [[doctype-company-multiselect]] (자식 표 필드 1개: company → [[doctype-company]]) [source: repo-doctypes | as-of: 2026-12-14]
- `project_type` 값: After-sales Service / Construction / Core Business / Core Business + / Extension / Renovation / Re-Use / Transformation / Turnkey [source: repo-doctypes | as-of: 2026-12-14]
- `status`는 단계 번호가 붙은 영업 단계다: 1-Contact / 2-Meeting / 3-Specification / 4-Offer Based on Specification / 5-Offer Without Specification / 6-Verbal Approval / 7-Wo…(요약 자료에서 잘림) [source: repo-doctypes | as-of: 2026-12-14]
- `lost_reason` 값: Project Canceled / Postponed / High Price / Unfavorable Terms & Cond. / Lack of References / Failed to Meet Specification / Lack of…(잘림) [source: repo-doctypes | as-of: 2026-12-14]
- 물량 칸 volume_lm/volume_m2/volume_pcs, 금액·마진·성공 확률(%)·연결 금액(`consol_amount`), Job Number, 입찰일·프로젝트 접수일·제작 시작/종료(MAD)일·시공 시작/완료일, 경쟁사 분석, flash/joker 체크, banner/tags/reference 텍스트를 둔다 [source: repo-doctypes | as-of: 2026-12-14]
