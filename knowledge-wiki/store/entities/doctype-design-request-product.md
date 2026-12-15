---
name: doctype-design-request-product
description: Design Request Product. Design Request의 제품 사양 자식 표 행으로, 설계팀이 받을 제품 타입·높이·색·유리·패널 모듈·도어·하드웨어 요구를 한 행에 담는다
aliases: ["Design Request Product"]
metadata:
  type: doctype
---
## DocType 정의
- `Design Request Product`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 87개; 필수(*): `prod_type` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-door-hardware-spec]]: `door_hw_spec` ("HW") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `door_item_code` ("Door Item Code"), `leaf_item_code` ("Leaf Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: `color_clch`, `color_base`, `color_panel`, `color_junction`, `color`, `color_frame`, `color_transom`, `color_leaf`, `color_lipseal`, `hinge_paint_color`, `handle_paint_color`, `key_cylinder_paint_color` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-thickness]]: `leaf_glass_a` ("Leaf Glass A (Outer)"), `leaf_glass_b` ("Leaf Glass B (Inner)"), `leaf_b_glass_a` ("Leaf B Glass A (Outer)"), `leaf_b_glass_b` ("Leaf B Glass B (Inner)") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `prod_type` ("Prod. Type") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-selection-library]]: `clch_type` ("CL/CH Type"), `base_type` ("Base Type"), `glass_type` ("Glass Type"), `leaf_glass_type` ("Glass Type"), `auto_drop_seal` ("Auto Drop Seal") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `layer`: Single/Double; `grooving`: Grooving/Non-Grooving; `sealing`: 3M Tape/Grooving Seal/Caulking Tape [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `pipe_box`: No/Yes; `booking_system`: No/Yes; `panel_module_cr`: W/B/Trackboard/FGHG/HGD/Etc [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `panel_module_tr`: W/B/Trackboard/Transom Panel/Etc; `pc_cutout`: No/Yes; `glass_spec_type`: Standard/Customize [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `glass_thickness`: 5/6/7/8/10/10.76/12/12.76/16.76; `door_open_type`: Swing/Sliding; `door_set_type`: Single/Pair [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `lockset_h`: 900/950/1000/1050/1100/Custom; `hinge_type`: Butt - Standard/Butt - Standard (Black Color)/Butt - Concealed Hinge (OPW)/Pivot - CL-200/Pivot - CL-300 (Standard)/Piv; `door_closer`: N/Y [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `back_painted_border`: N/Y; `fgd_type`: 3M Tape + Screw (Std.)/3M Tape + 3M Tape [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: ch:Int, ph:Int, ceiling_visible:Int, base_visible_h:Int, custom_module_size:Int, s_panel:Check, hg_panel:Check, fgd_panel:Check, tg_panel:Check, fgs_panel:Check, etc_panel:Check, etc:Data, detailed_module_cr:Data, detailed_module_tr:Data, button_color:Button, button_panel:Button, panel_crh:Int, panel_trh:Int, button_door:Button, door_item_name:Data, include_power_column:Check, button_size:Button, leaf_item_name:Data, is_pair_door:Check, leaf_thk:Data [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: button_hw:Button, mortise:Data, handle:Data, lockset_h_custom:Int, key_cylinder:Data, other_auto_drop_seal:Data, custom_hinge:Data, hinge_painting_req:Check, handle_painting_req:Check, key_cylinder_painting_req:Check, tape_seal_color_gray:Check, tape_seal_color_white:Check, tape_seal_color_black:Check, fix_screw_gray:Check, fix_screw_white:Check, fix_screw_black:Check, blind:Data, mk:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 패널 구성 체크: Solid / Half Glazed / Full Glazed (Double) / Transom Glazed / Full Glazed (Single) / Etc.; `panel_type` 값: SVo / SVc / KDV [source: repo-doctypes | as-of: 2026-12-14]
- `panel_module_size` 값: 1000 / Equal / Customize; Pipe Box·Booking System·P/C Cutout·Power Column 여부를 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 도어 하드웨어(락셋 높이, 실린더, 오토드롭씰, 힌지 종류, 도색 필요·색상, 도어클로저, 테이프씰·고정나사 색, FGD 종류)를 행 안에 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-design-request]](`dr_product_table`) [source: repo-doctypes | as-of: 2026-12-14]
- `Design Request Product`에는 `zone_name` 칸이 없어, SO 세션([[session-sales-order]])의 2026-12-14 조사에서 zone 정보는 이 표에서 가져오지 않았다([[doctype-clestra-sales-order]]의 "Get Items from Design Request") [source: session-sales-order | as-of: 2026-12-14]
## 변경 이력
- 2026-08-25 Design Request Product의 auto_drop_seal을 [[doctype-door-hardware-spec]]과 같은 [[doctype-selection-library]] Link로 통일했다(5개 doctype이 한 옵션 소스) [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-09-14 Item.hinge_type을 frame_hinge_type으로 바꿀 때 Design Request Product의 `hinge_type`은 이름을 그대로 두었다([[doctype-item]]) [source: repo-git-log-part1 | as-of: 2026-09-14]
