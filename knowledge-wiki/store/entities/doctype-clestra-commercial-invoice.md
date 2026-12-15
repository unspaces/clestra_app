---
name: doctype-clestra-commercial-invoice
description: Clestra Commercial Invoice(CCI). One Clestra SO 또는 Clestra Sales Order의 코드섬에서 회차별 수출용 상업 송장을 만드는 제출형 DocType(2026-07-05 신설, System Manager 전용)
aliases: ["Clestra Commercial Invoice", "Commercial Invoice", "clestra_commercial_invoice", "CCI", "상업 송장"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Clestra Commercial Invoice`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 제출형(is_submittable) 커스텀 DocType이다; 이름 규칙 `CCI-.YYYY.-.#####`, title_field `order_no` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager뿐 [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 23개; 필수(*): `source_type`(One Clestra SO / Clestra Sales Order) [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-one-clestra-so]]: `one_clestra_so`; Link → [[doctype-clestra-sales-order]]: `clestra_sales_order`; Link → [[doctype-project]]: `project`; Link → [[doctype-company]]: `company`; Link → [[doctype-currency]]: `currency` [source: repo-doctypes | as-of: 2026-12-14]
- Table `items` → [[doctype-clestra-commercial-invoice-item]] (자식 표 11개 필드: code, wording, height, width, total_qty, invoiced_qty("Invoiced (prev)"), qty("Qty (this)"), pts_unit, price_unit, amount_pts, amount) [source: repo-doctypes | as-of: 2026-12-14]
- 머리 필드: get_codes_sum(Button "Get Codes Sum"), order_no, invoice_round(회차), invoice_date, mpr_code, job_id, contract_no, sub_no, serial_no, revision_no([[code-project-number]]), project_name, 이번 회차 합계 total_qty/total_pts/total_amount, remarks [source: repo-doctypes | as-of: 2026-12-14]

## 변경 이력
- 2026-07-05 `66a0755f` 커밋에서 SO Archive Index([[doctype-so-archive-index]]), Exchange Rate Hedge([[doctype-exchange-rate-hedge]])와 함께 신규 doctype으로 들어갔다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-08-26 이전에는 Clestra Sales Order 분기가 One Clestra 키 이름(code/qty)을 읽어, CSO로 만든 인보이스가 전 라인 수량 0·코드 공란·금액 0이 됐고, 회차 차감 키도 code라 코드가 비면 다른 품목이 한 키로 상계될 수 있었다(~2026-08-26까지) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `78bcc78a` CSO 코드섬 행은 Sales Order Finished Items([[doctype-sales-order-finished-items]]) 필드명(item_code/planned_qty/unit_price)으로 읽는다; 검증 라이브 3개 SO에서 수량 0→361/57/660, 금액 0→18,744/1,096/42,196으로 원본과 일치; 당시 CCI 문서는 0건이라 실사용 피해는 없었다 [source: repo-git-log-part1 | as-of: 2026-08-26]
