---
name: doctype-design-request-finished-items
description: Design Request Finished Items. Design Request의 제품(완제품) 행(제품 타입·품목·치수·리프·색·유리·하드웨어)으로, SO 불러오기 때 CSO finished_items로 옮겨진다
aliases: ["Design Request Finished Items"]
metadata:
  type: doctype
---
## DocType 정의
- `Design Request Finished Items`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 69개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-door-hardware-spec]]: `door_hw_spec` ("Door Hardware Spec") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code"), `leaf_item_code` ("Leaf Item Code"), `leaf_b_item_code` ("Leaf B Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: `color_clch`, `color_transom`, `color_base`, `color_frame`, `color_panel`, `color_leaf`, `color_junction`, `color_lipseal`, `color` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-thickness]]: `leaf_thk`, `leaf_glass_a`, `leaf_glass_b`, `leaf_b_thk`, `leaf_b_glass_a`, `leaf_b_glass_b`, `glass_a`, `glass_b`, `keeper_glass_a`, `keeper_glass_b`, `hinge_glass_a`, `hinge_glass_b` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `product_type` ("Product Type") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project` ("Project") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-selection-library]]: `keeper`, `hinge`, `handle_direct`, `leaf_b_act_status`, `clch_type`, `base_type`, `glass_type` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `stock_uom` ("Unit of Measure") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: width:Int, ceiling_visible:Int, under_cut:Int, leaf_height:Int, leaf_width:Int, fix_leaf_w:Check, equal_leaf_w:Check, leaf_b_height:Int, leaf_b_width:Int, leaf_open_w:Int, leaf_open_h:Int, leaf_act_status:Data, zone_name:Data, ph:Int, base_visible_h:Int, item_name:Data, zone:Data, zone_index:Data, indent_level:Int, parent_row_no:Int, ch:Int, abl_a:Int, abl_b:Int, depth:Int, remark:Text [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: print_attachment:Attach, print_caption:Data, note:Small Text, height:Int, panel_crh:Int, panel_trh:Int, planned_qty:Int [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- Sales Order Finished Items([[doctype-sales-order-finished-items]])와 거의 같은 구조이고 VP·가격 칸은 없다 [source: repo-doctypes | as-of: 2026-12-14]
- `item_type` 값: Door / Leaf / Panel / Option / Price Study / Sub Contract; `finish` 값: Paint / Anodized / Wood Film / Others [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-design-request]](`dr_finished_items`) [source: repo-doctypes | as-of: 2026-12-14]
