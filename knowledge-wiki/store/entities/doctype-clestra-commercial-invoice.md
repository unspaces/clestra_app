---
name: doctype-clestra-commercial-invoice
description: Clestra Commercial Invoice. 수출용 상업 송장 DocType(2026-07-05 신설)
aliases: ["Clestra Commercial Invoice", "Commercial Invoice", "clestra_commercial_invoice"]
metadata:
  type: doctype
---

## 변경 이력
- 2026-07-05 `66a0755f` 커밋에서 SO Archive Index, Exchange Rate Hedge와 함께 신규 doctype으로 들어갔다 [source: repo-git-log-part1 | as-of: 2026-07-05]

## DocType 정의 (repo 기준)
- `Clestra Commercial Invoice`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 제출형(is_submittable) 커스텀 DocType이다; 이름 규칙 `CCI-.YYYY.-.#####`, title_field `order_no` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager뿐 [source: repo-doctypes | as-of: 2026-12-14]
## 필드 (repo 기준)
- 필드 23개; 필수(*): `source_type`(One Clestra SO / Clestra Sales Order) [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-one-clestra-so]]: `one_clestra_so`; Link → [[doctype-clestra-sales-order]]: `clestra_sales_order`; Link → [[doctype-project]]: `project`; Link → [[doctype-company]]: `company`; Link → [[doctype-currency]]: `currency` [source: repo-doctypes | as-of: 2026-12-14]
- Table `items` → [[doctype-clestra-commercial-invoice-item]] (자식 표 11개 필드: code, wording, height, width, total_qty, invoiced_qty("Invoiced (prev)"), qty("Qty (this)"), pts_unit, price_unit, amount_pts, amount) [source: repo-doctypes | as-of: 2026-12-14]
- 머리 필드: get_codes_sum(Button "Get Codes Sum"), order_no, invoice_round(회차), invoice_date, mpr_code, job_id, contract_no, sub_no, serial_no, revision_no, project_name, 이번 회차 합계 total_qty/total_pts/total_amount, remarks [source: repo-doctypes | as-of: 2026-12-14]
