---
name: doctype-one-clestra-so-item-sub
description: One Clestra SO Item Sub. One Clestra에서 이관한 SO의 하위 품목(구성 요소) 행
aliases: ["One Clestra SO Item Sub"]
metadata:
  type: doctype
---
## DocType 정의
- `One Clestra SO Item Sub`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 37개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: so_no:Data, zone_id:Data, item_seq:Data, item_kinds:Data, element_seq:Data, plant_id:Data, item_id:Data, code:Data, wording:Small Text, height:Float, width:Float, qty:Float, unit_id:Data, unit_price:Currency, price:Currency, hw_id:Data, accounting_id:Data, panel_type:Data, item_note:Small Text, crt_tmk:Data, crt_user:Data, upd_tmk:Data, upd_user:Data, direction:Data, cl_v:Float [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: uc:Float, disp_no:Data, indi_flag:Data, fix_size_flag:Data, equal_size_flag:Data, astragal_type_flag:Data, leaf_seq:Data, leaf_glass_thk:Float, glass_type:Data, open_w:Float, open_h:Float, oc_migrated_at:Datetime [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-one-clestra-so]](`items_sub`) [source: repo-doctypes | as-of: 2026-12-14]
