---
name: doctype-sales-order-finished-items-new
description: Sales Order Finished Items New. 주문 상세 행의 간소화 신형(34개 필드 — 구분·품목·치수·수량·가격·VP·색)으로, 2026-12-14 repo에서는 부모 표가 없다
aliases: ["Sales Order Finished Items New"]
metadata:
  type: doctype
---
## DocType 정의
- `Sales Order Finished Items New`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 34개; 필수(*): `product_section` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: `color`, `color_frame`, `color_transom`, `color_leaf`, `color_lipseal`, `color_panel`, `color_clch`, `color_base`, `color_junction` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `product_type` ("Product Type") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project` ("Project") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `stock_uom` ("Unit of Measure") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `product_section`: Door/Leaf/Panel/Option/Price Study/Sub Contract; `calc_price_unit`: EA//M2 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: item_name:Data, height:Int, ch:Int, ph:Int, width:Int, under_cut:Int, planned_qty:Int, lm:Float, square_m:Float, calc_price:Float, price:Float, vp:Float, vp_amount:Float, use_vp:Check, manufacturer_dc:Percent, indent_level:Int, parent_row_no:Int, fg_reference_id:Data, remark:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
