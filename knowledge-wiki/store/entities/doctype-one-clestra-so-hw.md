---
name: doctype-one-clestra-so-hw
description: One Clestra SO HW. One Clestra에서 이관한 SO의 하드웨어 탭 행(도어별 하드웨어 입력값, 84개 컬럼)
aliases: ["One Clestra SO HW"]
metadata:
  type: doctype
---
## DocType 정의
- `One Clestra SO HW`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 84개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: so_no:Data, seq:Int, plant:Data, door_nm:Data, door_type:Data, door_leaf_thk:Data, lockset_height:Data, handle_input_flag:Data, handle:Data, handle_black_color:Data, dummy_for_pair_input_flag:Data, dummy_for_pair:Data, dummy_for_pair_black_color:Data, mortise_input_flag:Data, mortise:Data, wiring_device_input_flag:Data, wiring_device:Data, al_case_for_lockset:Data, al_case_for_door_closer:Data, key_cylinder_input_flag:Data, key_cylinder:Data, key_cylinder_black_color:Data, master_key_input_flag:Data, master_key:Data, flush_bolt_input_flag:Data [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: flush_bolt:Data, hinge_butt_input_flag:Data, hinge_butt:Data, hinge_pivot_input_flag:Data, hinge_pivot:Data, hinge_etc_input_flag:Data, hinge_etc:Data, auto_drop_seal_input_flag:Data, auto_drop_seal:Data, auto_drop_seal_cov_pnt:Data, door_closer_input_flag:Data, door_closer:Data, al_strip_for_40t_44t:Data, door_blind_input_flag:Data, door_blind:Data, fgd_3m_foam_seal_std:Data, fgd_3m_foam_seal_white:Data, fgd_3m_foam_seal_black:Data, fixing_screw_cap_std:Data, fixing_screw_cap_white:Data, fixing_screw_cap_black:Data, edge_back_pnt_digi_prt_no:Data, edge_back_pnt_digi_prt_white:Data, edge_back_pnt_digi_prt_black:Data, note:Small Text [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: crt_tmk:Data, crt_user:Data, upd_tmk:Data, upd_user:Data, door_single_pair:Data, lockset_height_etc:Data, auto_drop_seal_ina_leaf:Data, door_closer_ina_leaf:Data, sliding_operation:Data, soft_closing_input_flag:Data, soft_closing:Data, guide_roller_input_flag:Data, guide_roller:Data, rail_cover_input_flag:Data, rail_cover:Data, hanging_hw:Data, back_painted_border_fgd_color:Data, al_case_for_handle:Data, security_access_control_device:Data, fgd_3m_3m_tape:Data, fgd_3m_tape_screw:Data, sacd_model:Data, hw_tab_seq:Int, edge_back_pnt_digi_prt_yes:Data, hinge_butt_black_color:Data [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: iron_prov_gumi:Data, iron_prov_tc:Data, iron_prov_local:Data, ads_prov_gumi:Data, ads_prov_tc:Data, ads_prov_local:Data, fgd_screw_screw:Data, fgd_3m_foam_seal_other:Data, fixing_screw_cap_other:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 항목마다 입력 플래그(`*_input_flag`)와 값을 쌍으로 두고, 철물·오토드롭씰 공급 주체(Gumi/TC/Local) 칸이 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-one-clestra-so]](`hardware`) [source: repo-doctypes | as-of: 2026-12-14]
- CONFLICT: 2026-12-07 이 표의 행 11,045개로 [[doctype-oc-hardware-spec]] 5,377건(Project + 도어 코드 + 같은 사양 값 단위)을 만들었고, 원래 행은 바뀌지 않았다. [source: session-one-clestra | as-of: 2026-12-07]
- CONFLICT: 같은 날 Project 세션 기록은 원천 One Clestra SO HW를 11,046행(SO 6,293건)으로 센다 [source: session-project | as-of: 2026-12-07]
