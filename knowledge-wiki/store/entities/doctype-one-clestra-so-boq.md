---
name: doctype-one-clestra-so-boq
description: One Clestra SO BOQ. One Clestra에서 이관한 SO의 BOQ 행(원래 컬럼명 그대로)
aliases: ["One Clestra SO BOQ"]
metadata:
  type: doctype
---
## DocType 정의
- `One Clestra SO BOQ`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 55개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: job_id:Data, cont_no:Data, sub_no:Data, so_no:Data, section_id:Data, item_seq:Data, item_kinds:Data, plant_id:Data, panel_type:Data, item_group:Data, item_id:Data, code:Data, wording:Small Text, reference:Small Text, height:Float, width:Float, qty:Float, unit_id:Data, unit_price:Currency, price:Currency, color:Data, hw_id:Data, accounting_id:Data, item_note:Small Text, crt_tmk:Data [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: crt_user:Data, upd_tmk:Data, upd_user:Data, cl_v:Float, uc:Float, sum_lm_flag:Data, lm:Float, m2:Float, disp_no:Data, keeper_item_id:Data, keeper_code:Data, keeper_wording:Small Text, hinge_item_id:Data, hinge_code:Data, hinge_wording:Small Text, door_type:Data, height_ph:Float, glass_thk_1st:Float, glass_thk_2nd:Float, glass_thk_1st_key_in:Float, glass_thk_2nd_key_in:Float, panel_crh:Float, panel_trh:Float, color_leaf:Data, color_door_frame:Data [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: color_door_transom:Data, indi_flag:Data, etc_leaf_glass_thk:Float, new_so_no:Data, oc_migrated_at:Datetime [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- One Clestra 원본 컬럼(job_id, cont_no, sub_no, so_no, item_kinds, plant_id, code, wording, 단가, 색, 키퍼·힌지 코드, 유리 두께 등)을 Data/Float로 옮겼고 `oc_migrated_at`에 이관 시각을 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-one-clestra-so]](`boq`) [source: repo-doctypes | as-of: 2026-12-14]
