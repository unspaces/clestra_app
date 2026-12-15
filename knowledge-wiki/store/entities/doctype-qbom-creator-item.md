---
name: doctype-qbom-creator-item
description: QBOM Creator Item. QBOM Creator의 자재 행(품목·완제품·창고·수량·단가·전개 여부)
aliases: ["QBOM Creator Item"]
metadata:
  type: doctype
---
## DocType 정의
- `QBOM Creator Item`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 23개; 필수(*): `item_code`, `fg_item` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code"), `fg_item` ("Finished Goods Item") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item-group]]: `item_group` ("Item Group") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `uom` ("UOM"), `stock_uom` ("Stock UOM") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-warehouse]]: `source_warehouse` ("Source Warehouse") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: item_name:Data, is_expandable:Check, sourced_by_supplier:Check, description:Small Text, qty:Float, rate:Currency, stock_qty:Float, conversion_factor:Float, amount:Currency, base_rate:Currency, base_amount:Currency, do_not_explode:Check, parent_row_no:Data, fg_reference_id:Data, instruction:Small Text, qbom_created:Check, excluding_vp:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-qbom-creator]](`items`) [source: repo-doctypes | as-of: 2026-12-14]
