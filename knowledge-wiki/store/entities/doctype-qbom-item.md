---
name: doctype-qbom-item
description: QBOM Item. Quotation Master의 견적 BOM 품목 행
aliases: ["QBOM Item"]
metadata:
  type: doctype
---
## DocType 정의
- `QBOM Item`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 22개; 필수(*): `item_code`, `qty`, `uom`, `rate` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code"), `original_item` ("Original Item") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-quotation-master]]: `qbom_no` ("QBOM No") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `uom` ("UOM"), `stock_uom` ("Stock UOM") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-warehouse]]: `source_warehouse` ("Source Warehouse") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: qty:Float, stock_qty:Float, allow_alternative_item:Check, amount:Currency, base_amount:Currency, base_rate:Currency, conversion_factor:Float, description:Text Editor, item_name:Data, do_not_explode:Check, has_variants:Check, image:Attach, qty_consumed_per_unit:Float, rate:Currency, sourced_by_supplier:Check, image_view:Image [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-quotation-master]](`items`) [source: repo-doctypes | as-of: 2026-12-14]
