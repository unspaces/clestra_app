---
name: doctype-one-clestra-so-item-main
description: One Clestra SO Item Main. One Clestra에서 이관한 SO의 주 품목 행
aliases: ["One Clestra SO Item Main"]
metadata:
  type: doctype
---
## DocType 정의
- `One Clestra SO Item Main`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 54개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: so_no:Data, zone_id:Data, item_seq:Data, item_kinds:Data, plant_id:Data, panel_type:Data, item_group:Data, item_id:Data, code:Data, wording:Small Text, reference:Small Text, height:Float, width:Float, qty:Float, unit_id:Data, unit_price:Currency, price:Currency, color:Data, hw_id:Data, accounting_id:Data, item_note:Small Text, crt_tmk:Data, crt_user:Data, upd_tmk:Data, upd_user:Data [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: cl_v:Float, uc:Float, sum_lm_flag:Data, lm:Float, m2:Float, disp_no:Data, keeper_item_id:Data, keeper_code:Data, keeper_wording:Small Text, hinge_item_id:Data, hinge_code:Data, hinge_wording:Small Text, door_type:Data, height_ph:Float, glass_thk_1st:Float, glass_thk_2nd:Float, glass_thk_1st_key_in:Float, glass_thk_2nd_key_in:Float, panel_crh:Float, panel_trh:Float, color_leaf:Data, color_door_frame:Data, color_door_transom:Data, indi_flag:Data, etc_leaf_glass_thk:Float [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: abl_a:Float, abl_b:Float, depth:Float, oc_migrated_at:Datetime [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-one-clestra-so]](`items_main`) [source: repo-doctypes | as-of: 2026-12-14]
