---
name: doctype-project-billing-master-item
description: Project Billing Master Item. PBM의 완제품(po_items) 행으로 품목·BOM·SO 행·치수·색·유리·하드웨어·Leaf A/B 정보를 담아 BOM 전개 조건이 된다
aliases: ["Project Billing Master Item", "PBM Item"]
metadata:
  type: doctype
---
## DocType 정의
- `Project Billing Master Item`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 114개; 필수(*): `item_code`, `planned_qty`, `stock_uom` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-bom]]: `bom_no` ("BOM No") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-clestra-sales-order]]: `sales_order` ("Sales Order") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-door-hardware-spec]]: `door_hw_spec` ("Door HW Spec") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code"), `product_bundle_item` ("Product Bundle Item"), `leaf_item_code` ("Leaf A Item"), `door_frame` ("Door Frame"), `leaf_b_item_code` ("Leaf B Item") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-material-request]]: `material_request` ("Material Request") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: `color` ("Color"), `leaf_color` ("Leaf A Color"), `leaf_b_color` ("Leaf B Color") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-thickness]]: `glass_a`, `glass_b`, `keeper_glass_a`, `keeper_glass_b`, `hinge_glass_a`, `hinge_glass_b`, `leaf_glass_a`, `leaf_glass_b`, `leaf_b_glass_a`, `leaf_b_glass_b` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-selection-library]]: `handle_direct`, `keeper`, `hinge`, `hinge_type`, `hinge_num`, `astragal`, `flush_bolt`, `auto_drop_seal`, `tape_seal_color`, `fix_screw_cap`, `fgd_info`, `door_closer`, `leaf_b_auto_drop_seal`, `key_cylinder`, `clch_type`, `base_type` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `stock_uom` ("UOM") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-warehouse]]: `warehouse` ("Finished Goods Warehouse") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: planned_qty:Float, planned_start_date:Datetime, sales_order_item:Data, material_request_item:Data, item_reference:Data, temporary_name:Data, pending_qty:Float, ordered_qty:Float, description:Text Editor, produced_qty:Float, include_exploded_items:Check, zone:Data, width:Float, ch:Float, ph:Float, base_visible_h:Int, ceiling_visible:Int, under_cut:Int, panel_crh:Int, panel_trh:Int, abl_a:Int, abl_b:Int, print_hide:Check, show_qty_bracket:Check, app_country:Data [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: hw_options:Data, equal_leaf_w:Check, linked_item_docname_a:Data, linked_item_docname_b:Data, linked_item_ref:Data, indent_level:Int, leaf_b_name:Data, hinge_type_custom:Data, flush_bolt_custom:Data, is_pair_door:Check, leaf_name:Data, leaf_act_status:Data, leaf_thk:Data, leaf_material:Data, bom_conditions:Button, qty_prefix:Data, qty_suffix:Data, use_unit:Check, disassembled:Check, leaf_b_act_status:Data, leaf_b_thk:Data, leaf_b_material:Data, product_section:Data, item_code_prefix:Data, leaf_width:Float [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: leaf_height:Float, inactive_leaf_width:Int, inactive_leaf_height:Int, pw:Float, leaf_hw_options:Data, leaf_sub_contract:Data, leaf_price_study:Data, leaf_b_hw_options:Data, leaf_b_sub_contract:Data, leaf_b_price_study:Data, exclude_from_cover:Check, product_keyword_prefix:Data, product_keyword_suffix:Data, depth:Int, price_study:Data, sub_contract:Data, parent_row_no:Int, open_width:Float, open_height:Float, use_billing_color:Check, remark:Text [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `item_type` 값: Door / Leaf / Panel / Option / Price Study / Sub Contract; `door_open_type`: Swing / Sliding; `door_set_type`: Single / Pair [source: repo-doctypes | as-of: 2026-12-14]
- 리프 A/B 각각의 품목·이름·활성 상태·두께·색·재질·유리 A/B·도어 옵션·Sub Contract·Price Study를 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-billing-master-preview]](`po_items`), [[doctype-project-billing-master]](`po_items`) [source: repo-doctypes | as-of: 2026-12-14]
## 변경 이력
- 2026-09-02 show_qty_bracket: po행 체크는 유닛 최상위 detail 행(old_idx=N)에만 전파되고 자식 행 집계 그룹키는 바꾸지 않는다(IMPORTED_VALUES_FROM_SO + NO_FILTER_FIELDS 등재, 미체크는 None) [source: repo-git-log-part1 | as-of: 2026-09-02]
- 2026-09-14 `d7e2bbab` leaf_/leaf_b_ act_status·thk·material 6필드의 fetch_from(leaf_item_code.*)을 지웠다 — 저장마다 Item 마스터 값으로 덮어 마스터가 NULL인 placeholder(KR-MP-NO-LEAF-SW)는 다이얼로그 입력이 사라지고 값이 있으면 수동 수정이 조용히 원복됐다(PBM-KR-26-129 #15); leaf_color도 같은 이유로 먼저 fetch_from을 지운 선례가 있다; 자동 채움은 서버 `_fetch_leaf_fields`(fill-if-empty) [source: repo-git-log-part1 | as-of: 2026-09-14]
