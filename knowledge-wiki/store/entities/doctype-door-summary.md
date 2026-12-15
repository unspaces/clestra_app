---
name: doctype-door-summary
description: Door Summary. 도어 요약 행(세트 타입·치수·RH/LH 수량)에 Door Hardware Spec의 하드웨어 값을 텍스트로 복사해 두는 자식 표
aliases: ["Door Summary"]
metadata:
  type: doctype
---
## DocType 정의
- `Door Summary`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 60개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-door-hardware-spec]]: `door_hw_spec_code` ("Door HW Spec") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: `color` ("Color") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `door_set_type_keyword`: S/P [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: door_set_type:Data, product_keyword:Data, width:Int, ch:Int, ph:Int, product_type:Data, remark:Small Text, rh_qty:Int, lh_qty:Int, under_cut:Int, leaf_keyword:Data, leaf_width:Int, leaf_height:Int, ref_name:Data, mortise:Data, handle:Data, lockset_h:Data, lockset_h_custom:Data, dummy:Data, dummy_for_pair:Data, security_access_control:Data, wiring:Data, key_cylinder:Data, master_key:Check, master_key_number:Data [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: door_closer:Data, door_closer_name:Data, inactive_leaf:Check, al_strip:Data, auto_drop_seal:Data, other_auto_drop_seal:Data, ads_cover_painted:Check, for_lockset:Check, for_door_closer:Check, hinge_type:Data, butt:Data, custom_butt:Data, pivot:Data, hinge_other:Data, custom_hinge:Data, flush_bolt:Data, flush_bolt_type:Data, custom_flush_bolt:Data, blind:Data, fgd_type:Data, tape_seal_color_gray:Check, tape_seal_color_white:Check, tape_seal_color_black:Check, fix_screw_white:Check, fix_screw_black:Check [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: back_painted_no:Check, back_painted_yes:Check, fix_screw_gray:Check, lockset_h_second:Data, lockset_h_second_custom:Data, custom_pivot:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `door_hw_spec_code`로 [[doctype-door-hardware-spec]]을 가리키고 하드웨어 항목 값을 텍스트로 복사해 둔다; RH/LH 수량을 따로 센다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
## 변경 이력
- 2026-09-14 Item.hinge_type을 frame_hinge_type으로 바꿀 때 Door Summary의 `hinge_type`은 이름을 그대로 두었다([[doctype-item]]) [source: repo-git-log-part1 | as-of: 2026-09-14]
