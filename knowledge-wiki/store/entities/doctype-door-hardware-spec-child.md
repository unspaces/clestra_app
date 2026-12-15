---
name: doctype-door-hardware-spec-child
description: Door Hardware Spec Child. Door Hardware Spec과 같은 도어 하드웨어 항목(락셋·힌지·도어클로저·오토드롭씰 등)을 프로젝트별 자식 표 행으로 두는 DocType(repo 정의에는 이를 쓰는 부모 표가 없음)
aliases: ["Door Hardware Spec Child", "DHS Child"]
metadata:
  type: doctype
---
## DocType 정의
- `Door Hardware Spec Child`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 62개; 필수(*): `project` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: `color` ("Color") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project` ("Project") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-selection-library]]: `auto_drop_seal` ("Auto Drop Seal") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `sliding_operation`: Auto/Manual; `door_leaf_thk`: 10T/12T/25T/29T/40T/43T/44T/54T/58T/83T/116T (OPW)/Custom; `lockset_h`: 900/950/1000/1050/1100/Custom [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `lockset_h_2nd`: 900/950/1000/1050/1100/Custom; `dummy`: N/Y; `door_closer`: N/Y [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `al_strip`: N/Y; `hinge_type`: Butt/Pivot/Other; `butt`: Standard/Standard (Black Color)/Concealed Hinge (OPW)/Custom [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `pivot`: CL-200/CL-300 (Standard)/CL-300 (Std., Black Color)/CL-300 (Frame Fix)/CL-300 (Frame Fix, Black Color)/CL-300AS/CL-300A; `hinge_other`: Floor Hinge/Stremler/Custom; `flush_bolt`: N/Y [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `flush_bolt_type`: Standard (by Gumi)/Custom; `fgd_type`: 3M Tape + Screw (Std.)/3M Tape + 3M Tape; `door_set_type`: Single/Pair [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `door_open_type`: Swing/Sliding [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: by_gumi:Check, by_tc:Check, by_local:Check, door_leaf_thk_custom:Data, soft_closing:Data, guide_roller:Data, rail_cover:Data, hanging:Data, lockset_black_color:Check, lockset_h_custom:Int, lockset_h_2nd_custom:Int, dummy_for_pair:Data, dummy_black_color:Check, mortise:Data, security_access_control:Data, wiring:Data, key_cylinder:Data, master_key:Check, master_key_number:Data, door_closer_name:Data, inactive_leaf:Check, other_auto_drop_seal:Data, ads_cover_painted:Check, for_lockset:Check, for_door_closer:Check [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: custom_butt:Data, custom_pivot:Data, custom_hinge:Data, custom_flush_bolt:Data, uc:Int, blind:Data, tape_seal_color_gray:Check, tape_seal_color_white:Check, tape_seal_color_black:Check, fix_screw_gray:Check, fix_screw_white:Check, fix_screw_black:Check, back_painted_no:Check, back_painted_yes:Check, note:Text, handle:Data, group_no:Int, hw_spec_code:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 공급 주체 체크 `by_gumi`/`by_tc`/`by_local`, 리프 두께(10T~116T(OPW)/Custom), 락셋 높이(900~1100/Custom), 힌지(Butt/Pivot/Other), 플러시 볼트 등 [[doctype-door-hardware-spec]]과 같은 항목을 Select·Data로 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
## 변경 이력
- 2026-08-25 Door Hardware Spec Child의 auto_drop_seal을 [[doctype-door-hardware-spec]]·[[doctype-design-request-product]]와 같은 [[doctype-selection-library]] Link로 통일했다(5개 doctype이 한 옵션 소스) [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-09-14 Item.hinge_type을 frame_hinge_type으로 바꿀 때 DHS Child의 `hinge_type`은 이름을 그대로 두었다([[doctype-item]]) [source: repo-git-log-part1 | as-of: 2026-09-14]
