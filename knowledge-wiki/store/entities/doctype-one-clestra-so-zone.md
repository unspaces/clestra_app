---
name: doctype-one-clestra-so-zone
description: One Clestra SO Zone. One Clestra에서 이관한 SO의 Zone 행(시스템·높이·마감·색·CL/CH·베이스·유리 두께)
aliases: ["One Clestra SO Zone"]
metadata:
  type: doctype
---
## DocType 정의
- `One Clestra SO Zone`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 39개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: so_no:Data, zone_id:Data, zone_no:Data, note:Small Text, plant:Data, system:Data, height_ch:Float, height_ph:Float, finish:Data, color:Data, ceil_chan_type:Data, vi_cl_ch_height:Float, base_type:Data, crt_tmk:Data, crt_user:Data, upd_tmk:Data, upd_user:Data, floor_level:Float, vi_base_height:Float, glass_thk_1st:Float, glass_thk_2nd:Float, panel_crh:Float, panel_trh:Float, vi_cl_ch_height_key_in:Float, vi_base_height_key_in:Float [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: glass_thk_1st_key_in:Float, glass_thk_2nd_key_in:Float, ceil_chan_type_key_in:Data, base_type_key_in:Data, disp_no:Data, color_cl_ch:Data, color_base_type:Data, color_panel:Data, color_junction:Data, color_door_transom:Data, color_door_frame:Data, color_door_leaf:Data, color_door_lip_seal:Data, oc_migrated_at:Datetime [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-one-clestra-so]](`zones`) [source: repo-doctypes | as-of: 2026-12-14]
