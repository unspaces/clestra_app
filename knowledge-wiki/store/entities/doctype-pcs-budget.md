---
name: doctype-pcs-budget
description: PCS Budget. PCS의 예산 단계 행(Initial/Agreed/Revised/Final)과 작성·확인·검토·승인·관리 서명
aliases: ["PCS Budget"]
metadata:
  type: doctype
---
## DocType 정의
- `PCS Budget`는 Clestra Quotation 모듈(폴더 `clestra_quotation`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 19개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-clestra-quotation]]: `quotation` ("Quotation") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-user]]: `prepared_by` ("Prepared By"), `checked_by` ("Checked By"), `reviewed_by` ("Reviewed By"), `approved_by` ("Approved By"), `administration_by` ("Administration By") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: label:Data, budget_date:Date, sales_amount:Currency, total_cost:Currency, margin:Currency, margin_pct:Percent, prepared_on:Date, checked_on:Date, reviewed_on:Date, approved_on:Date, administration_on:Date [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `stage` 값: Initial / Agreed / Revised / Final; `status`: Open / Approved [source: repo-doctypes | as-of: 2026-12-14]
- 단계마다 작성(prepared)·확인(checked)·검토(reviewed)·승인(approved)·관리(administration) 사용자와 날짜를 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-pcs]](`budgets`) [source: repo-doctypes | as-of: 2026-12-14]
