---
name: doctype-project-billing-master-sub-item
description: Project Billing Master Sub Item. PBM의 panel_cover·door_cover·detail_bom_items·sub_items 공용 하위 품목 행으로 치수·하드웨어·Zone 수량·QR 토큰을 담아 인쇄·포장 라벨의 기준이 된다
aliases: ["Project Billing Master Sub Item", "PBM Sub Item"]
metadata:
  type: doctype
---
## DocType 정의
- `Project Billing Master Sub Item`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 158개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-bom]]: `bom_no` ("BOM No.") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-door-hardware-spec]]: `door_hw_spec` ("Door HW Spec") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `parent_item_code` ("Parent Item"), `item_code` ("Item Code"), `door_frame` ("Door Frame"), `fg_item_code` ("Finished Good"), `leaf_item_code` ("Leaf A Item Code"), `leaf_b_item_code` ("Leaf B Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item-group]]: `item_group` ("Item Group") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: `color` ("Color") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-thickness]]: `leaf_glass_a`, `leaf_glass_b`, `glass_a`, `glass_b`, `keeper_glass_a`, `keeper_glass_b`, `hinge_glass_a`, `hinge_glass_b` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `product_type` ("Product Type") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-purchase-order]]: `purchase_order` ("Purchase Order") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-selection-library]]: `handle_direct` ("Handle Direction"), `key_cylinder` ("Key Cylinder"), `leaf_material` ("Leaf A Material"), `keeper` ("Keeper Side"), `hinge` ("Hinge Side") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-supplier]]: `supplier` ("Supplier") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `stock_uom` ("Stock UOM") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-warehouse]]: `fg_warehouse` ("Target Warehouse") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `door_set_type`: Single/Pair; `base_type_synops`: Conti Base (Flush Type)/Synops Base; `base_type_p85a`: New/Old [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `door_open_type`: Swing/Sliding [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: width:Float, abl_a:Int, abl_b:Int, print_group:Data, depth:Int, product_memo:Data "Product Memo, hinge_depth:Int, unit_depth:Int, keeper_depth:Int, active_leaf_width:Int, active_leaf_height:Int, active_leaf_open_w:Int, active_leaf_open_h:Int, inactive_leaf_width:Int, inactive_leaf_height:Int, inactive_leaf_open_w:Int, inactive_leaf_open_h:Int, hinge_type:Data, item_name:Data, qty:Int, schedule_date:Datetime, bom_level:Int, uom:Data, wo_produced_qty:Float, production_plan_item:Data [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: received_qty:Float, indent:Int, description:Text, actual_qty:Float, projected_qty:Float, ch:Float, ph:Float, panel_crh:Int, panel_trh:Int, base_visible_h:Int, ceiling_visible:Float, under_cut:Int, print_hide:Check, qr_print_include:Check, show_qty_bracket:Check, app_country:Data, indent_level:Int, is_sub_total:Check, zone:Data, product_keyword:Data, active_leaf_keyword:Data, inactive_leaf_keyword:Data, add_desc:Data, ref_name:Data, handle:Data [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: door_closer:Data, door_closer_name:Data, auto_drop_seal:Data, other_auto_drop_seal:Data, butt:Data, pivot:Data, door_image_1:Attach, door_image_2:Attach, flush_bolt:Data, flush_bolt_type:Data, custom_flush_bolt:Data, door_set_type_keyword:Data, leaf_keyword:Data, print_order:Int, qty_prefix:Data, qty_suffix:Data, use_unit:Check, leaf_width:Float, leaf_height:Float, rh_qty:Int, lh_qty:Int, remark:Small Text, blind:Data, fgd_type:Data, lm:Int [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: panel_install_std:Check, panel_install_free_stand:Check, panel_install_bi_block:Check, pw:Float, top:Int, conti_base:Int, uh:Float, size:Data, item_type:Data, rhr_qty:Int, lhr_qty:Int, panel_install_gap15:Check, zone_qty:JSON, zone_1:Int, zone_2:Int, zone_3:Int, zone_4:Int, zone_5:Int, zone_6:Int, zone_7:Int, zone_8:Int, zone_9:Int, zone_10:Int, zone_11:Int, zone_12:Int [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: zone_13:Int, zone_14:Int, zone_15:Int, zone_16:Int, zone_17:Int, zone_18:Int, zone_19:Int, zone_20:Int, exclude_from_cover:Check, item_code_prefix:Data, product_keyword_prefix:Data, product_keyword_suffix:Data, image_caption:Data, old_idx:Data, is_pair_door:Check, is_panel_cover:Check, open_width:Float, open_height:Float, parent_row_no:Int, linked_item_ref:Data, qr_token:Data, source_rows_json:Long Text, manually_added:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- PBM의 `panel_cover`, `door_cover`, `detail_bom_items`, `sub_items` 네 표가 모두 이 DocType을 쓴다 [source: repo-doctypes | as-of: 2026-12-14]
- `type_of_manufacturing` 값: In House / Subcontract / Material Request; `product_section`: Door / Leaf / Panel / Sub Items; `hinge_num`: 0 / 3 / 4 [source: repo-doctypes | as-of: 2026-12-14]
- Zone별 수량 칸 `zone_1`~`zone_20`과 JSON `zone_qty`를 두고(라벨 중 zone_15만 "Virtual Field 15"), QR 토큰(`qr_token`)·`qr_print_include`·`source_rows_json`·`manually_added`가 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-billing-master-preview]](`panel_cover`), [[doctype-billing-master-preview]](`door_cover`), [[doctype-billing-master-preview]](`detail_bom_items`), [[doctype-billing-master-preview]](`sub_items`), [[doctype-grid-test]](`po_items`), [[doctype-project-billing-master]](`panel_cover`), [[doctype-project-billing-master]](`door_cover`), [[doctype-project-billing-master]](`detail_bom_items`), [[doctype-project-billing-master]](`sub_items`) [source: repo-doctypes | as-of: 2026-12-14]
