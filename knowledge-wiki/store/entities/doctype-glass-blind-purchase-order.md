---
name: doctype-glass-blind-purchase-order
description: Glass Blind Purchase Order. 설계팀이 프로젝트·SO별로 유리·블라인드를 공급사에 발주하는 문서(유리 사양·치수 표·리비전·현장 도착일)
aliases: ["Glass Blind Purchase Order", "유리 발주", "Glass PO"]
metadata:
  type: doctype
---
## DocType 정의
- `Glass Blind Purchase Order`는 Clestra Buying 모듈(폴더 `clestra_buying`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `PO-.order_item_code.-.company_abbr.-.YY.-.###` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 26개; 필수(*): `company` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-clestra-sales-order]]: `sales_order` ("Sales Order") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `product_type` ("Product Type") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project` ("Project") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-selection-library]]: `glass_type` ("Glass Type") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-supplier]]: `supplier` ("Supplier") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-user]]: `ordered_by` ("Ordered By") [source: repo-doctypes | as-of: 2026-12-14]
- Table `purchase_table` → [[doctype-glass-purchase-order-table]] (자식 표 필드 8개) [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `blind_operation_type`: Manual/Auto [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: job_id:Data, date:Date, on_site_date:Date, shipping_address:Data, remarks:Data, glass_cleaning:Check, revision_no:Int, glass_thickness:Data, company_abbr:Data, tempering:Check, contract_no:Data, mpr:Data, asap:Check, blind_model_no:Data, order_item_code:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `order_item` 값: Glass / Blind; `purchase_type` 값: New / Additional / Self-breaking; 블라인드는 Manual/Auto 작동 방식과 모델 번호를 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 유리 세척(`glass_cleaning`), 강화 마크(`tempering`), ASAP, 리비전 번호, 현장 도착일(`on_site_date`) 칸이 있다 [source: repo-doctypes | as-of: 2026-12-14]
