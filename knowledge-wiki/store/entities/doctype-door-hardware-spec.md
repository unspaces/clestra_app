---
name: doctype-door-hardware-spec
description: "Door Hardware Spec(DHS). 프로젝트별 도어 하드웨어(힌지·모티스·클로저·드롭씰 등) 사양 문서로, CSO·PBM의 도어 옵션·BOM 조건·인쇄가 이 값을 읽는다"
aliases: ["Door Hardware Spec", "DHS", "HW Spec", "HW spec", "도어 하드웨어 사양", "door_hardware_spec"]
metadata:
  type: doctype
---
## Current picture
- DHS는 [[doctype-project]]에 속해 그 프로젝트의 여러 SO가 같이 쓰는 도어 하드웨어 사양 문서이고, 같은 프로젝트 안에서 Spec 코드는 겹칠 수 없다 [source: session-sales-order | as-of: 2026-12-11]
- 이름 규칙은 `format:{project}-{hw_spec_code}-{##}`, 제목 필드는 hw_spec_code이다 [source: repo-doctypes | as-of: 2026-12-14]
- hw_spec_code 형식은 `SW-{S|P}-{TAG}`(S=Single, P=Pair)이고 TAG는 설계팀 엑셀 도어 이름의 대괄호 태그다 [source: session-sales-order | as-of: 2026-12-14]
- 모듈은 Clestra Selling이다; clestra_manufacturing 모듈에 있었다(~2026-04-15까지) [source: repo-doctypes | as-of: 2026-12-14] [source: repo-git-log-part1 | as-of: 2026-04-15]
- 하드웨어 값은 [[doctype-selection-library]] Link로 고르고 비활성 항목은 드롭다운에서 숨는다(2026-09-16부터 모든 Link에 is_active 필터) [source: repo-git-log-part1 | as-of: 2026-09-16]
- Selection Library Link 수는 커밋 기록에 13개(2026-09-16), repo 정의에 12개(2026-12-14)로 다르게 적혀 있다 [source: repo-git-log-part1 | as-of: 2026-09-16] [source: repo-doctypes | as-of: 2026-12-14]
- `auto_drop_seal`은 Select(CDCM/Athmer M1B/Other)였다(~2026-08-25까지); 그 뒤 Selection Library Link다 [source: repo-git-log-part1 | as-of: 2026-08-25]
- 빈 `door_closer`는 validate에서 'N'(없음)으로 확정된다(2026-08-27부터) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 읽기 전용 `project_group` 필드로 Project Group 단위 검색이 되지만, Project가 그룹을 옮기면 DHS를 다시 저장할 때까지 옛 값이 남는다 [source: session-design-request | as-of: 2026-12-02]
- 제출된 CSO는 hw_spec_mapping을 고정해 프로젝트에 새 DHS가 생겨도 다시 배정하지 않는다 [source: repo-git-log-part1 | as-of: 2026-08-27]
- SO 복제 시 같은 프로젝트면 원본 DHS를 그대로 쓰고 다른 프로젝트면 복사한다(2026-12-11부터) [source: session-sales-order | as-of: 2026-12-11]
- PBM Leaf 행은 부모 Door의 DHS 파생 필드 5종을 상속해 BOM 조건에 쓴다 [source: repo-git-log-part1 | as-of: 2026-08-19]
- Taicang PBM 도어 행 `hinge_type`은 2026-12-01부터 제품 종류와 관계없이 DHS로 채운다; 그전에는 Mplus 도어만 채웠다 [source: session-pbm | as-of: 2026-12-01]
- 규모: 템플릿이 아닌 DHS 665건이 Project 323개에 연결돼 있다 [source: session-project | as-of: 2026-12-07]
- 미결: Netflix 2차·3차 SO의 CDCM 키 실린더 검정/표준이 DHS와 SO에서 엇갈리고, 설계팀 확인 전까지 손대지 않았다 [source: session-sales-order | as-of: 2026-12-14]
- 미결: HW Spec → 옵션 행 자동 생성(HW Spec Item Rule, "Not supplied" 필드)은 2026-12-14 시점 설계만 있다 [source: session-sales-order | as-of: 2026-12-14]
- 미결: "2026 도어 태그 파서 → Door Hardware Spec"의 착수 순서는 사용자 결정을 기다린다(topic 124) [source: session-drawings-management | as-of: 2026-12-14]
- 다른 절: DocType 정의, 필드(repo 기준), 필드 쓰임, 코드 규칙과 프로젝트 소속, 변경 이력, Project Group 필드, SO·Project 연동, PBM Taicang Hinge Type 자동 채움, 하드웨어 값 사용 빈도, 설계 DWG 도어 태그와의 대응, Netflix Seoul 사례, HW Spec → 옵션 행 자동 생성 설계 [source: repo-doctypes | as-of: 2026-12-14]

## DocType 정의 (repo 기준)
- 모듈은 Clestra Selling(폴더 `clestra_selling`)이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 자료에 표시된 플래그(is_submittable, track_changes 등)는 없다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname)은 `format:{project}-{hw_spec_code}-{##}`이고 제목 필드는 hw_spec_code이다 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할은 Design Manager, Design User, Manufacturing Manager, Manufacturing User, System Manager이다 [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 66개이며 이 자료에 표시된 필수 필드는 없다 [source: repo-doctypes | as-of: 2026-12-14]
- 템플릿 필드: is_template, template_name, load_from_template(→[[doctype-door-hardware-spec]], 자기 참조) [source: repo-doctypes | as-of: 2026-12-14]
- 소속·잠금 Link 필드: project→[[doctype-project]], project_group→[[doctype-project-group]], locked_by_so("Locked By Sales Order")→[[doctype-clestra-sales-order]], door_leaf_thk→[[doctype-product-thickness]] [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-selection-library]] Link 필드 12개: soft_closing, guide_roller, rail_cover, mortise("Mortise (Lockset)"), handle, key_cylinder, door_closer, auto_drop_seal, fgd_info, tape_seal_color("Tape & Seal Color"), fix_screw_cap("Fixing Screw Cap"), astragal("Rebate Type") [source: repo-doctypes | as-of: 2026-12-14]
- Select: spec_status(Draft/Submitted), door_open_type(Swing/Sliding), door_set_type(Single/Pair), sliding_operation(Auto/Manual), lockset_h·lockset_h_2nd(900/950/1000/1050/1100/Custom), dummy·al_strip(N/Y), hinge_type(Butt/Pivot/Other), flush_bolt(N/Top & Bottom/Custom), flush_bolt_type(Standard (by Gumi)/Custom), hinge_other(Floor Hinge/Stremler/Custom) [source: repo-doctypes | as-of: 2026-12-14]
- butt Select 값: Standard/Standard (Black Color)/Concealed Hinge (OPW)/Custom [source: repo-doctypes | as-of: 2026-12-14]
- pivot Select 값: CL-200/CL-300 (Standard)/CL-300 (Std., Black Color)/CL-300 (Frame Fix)/CL-300 (Frame Fix, Black Color)/CL-300AS/CL-300A…(원본 목록이 잘렸을 수 있음) [source: repo-doctypes | as-of: 2026-12-14]
- 생산처 체크: by_gumi("Gumi"), by_tc("TC"), by_local("Local") — [[gumi-factory]], [[taicang-factory]], 현지 [source: repo-doctypes | as-of: 2026-12-14]
- 그 밖의 필드: hw_spec_code, door_leaf_thk_custom, hanging, lockset_black_color("Painted"), lockset_h_custom, lockset_h_2nd_custom, dummy_for_pair, dummy_black_color, security_access_control, wiring, master_key, master_key_number, door_closer_name, inactive_leaf, other_auto_drop_seal, ads_inactive_leaf, ads_cover_painted, for_lockset, for_door_closer, custom_butt, custom_pivot, custom_hinge, custom_flush_bolt, blind, back_painted_no/back_painted_yes, note, project_name, key_painted, al_handle_case [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 가리키는 DocType은 8개다: [[doctype-door-summary]], [[doctype-project-billing-master-item]], [[doctype-project-billing-master-sub-item]], [[doctype-design-request-finished-items]], [[doctype-design-request-product]], [[doctype-door-hardware-spec]](load_from_template), [[doctype-sales-order-finished-items]], [[doctype-site-check-defect]] [source: repo-doctypes | as-of: 2026-12-14]

## 필드 쓰임 (2026-12-14 SO 세션 조사)
- 하드웨어를 구조화된 필드로 저장한다: mortise, handle, lockset_black_color, dummy, security_access_control(Data), wiring(Data), key_cylinder, door_closer(+door_closer_name), inactive_leaf, al_strip, auto_drop_seal, ads_inactive_leaf, hinge_type/butt/pivot, flush_bolt, fgd_info, fix_screw_cap, astragal, key_painted, by_gumi/by_tc/by_local 등 [source: session-sales-order | as-of: 2026-12-14]
- door_closer_name의 "Y"는 영업이 구매한 도어클로저를 뜻한다 [source: session-sales-order | as-of: 2026-12-14]
- 저장 값 예: CL-300 Black, BKS B-1314, Athmer M1B, GEZE Boxer, ECO D-2310 Black, HAFELE DCL-33 [source: session-sales-order | as-of: 2026-12-14]
- 'Other'는 종류가 아니라 "따로 적었다"는 표시이며 실제 제품명은 other_auto_drop_seal에 있다(예: 흥기정공, Athmer Schall-EX, GOALF) [source: repo-git-log-part1 | as-of: 2026-08-25]
- "재사용", "영업구매" 같은 공급 제외 정보는 2026-12-14 시점 비고 글로만 있어 프로그램이 읽을 수 없다 [source: session-sales-order | as-of: 2026-12-14]
- 2026-12-14 시점 한국 SO에서 DHS가 있는 도어는 356개이고 그 아래 옵션·외주 행은 1,771개다. DHS 값 하나로 이 행의 83%, 도어 품목으로 6%가 더 설명된다 [source: session-sales-order | as-of: 2026-12-14]

## 코드 규칙과 프로젝트 소속
- DHS는 [[doctype-project]]에 속해 그 프로젝트의 여러 SO가 같이 쓰도록 되어 있고, 같은 프로젝트 안에서 Spec 코드는 겹칠 수 없다 [source: session-sales-order | as-of: 2026-12-11]
- hw_spec_code 형식은 `SW-{S|P}-{TAG}`(S=Single, P=Pair 도어)이며 TAG는 설계팀 엑셀 도어 이름의 대괄호 태그다(예: `[GEN-2000]` → `SW-P-GEN-2000`, SW-P-GEN-01, SW-P-GEN-1600). 태그가 없으면 시트 날짜를 쓴다(예: 휴온스 `SW-S-[2026.12.03]`) [source: session-sales-order | as-of: 2026-12-14]
- SO 복제 시 같은 프로젝트면 DHS를 복사하지 않고 원본을 그대로 쓰고, 다른 프로젝트면 그쪽으로 복사한다(2026-12-11부터) [source: session-sales-order | as-of: 2026-12-11]

## 변경 이력
- 2026-04-15 Door Hardware Spec doctype을 clestra_manufacturing 모듈에서 clestra_selling 모듈로 옮겼다 [source: repo-git-log-part1 | as-of: 2026-04-15]
- 2026-04-20 [[doctype-clestra-sales-order]]에서 선택한 프로젝트에 연결된 DHS를 quick entry 다이얼로그로 만들 수 있게 했다 [source: repo-git-log-part1 | as-of: 2026-04-20]
- 2026-08-13 체크박스 `inactive_leaf` 라벨을 "Inactive Leaf"에서 "Door Closer on Inactive Leaf"로 바꿨다(Quick Entry·리스트·필터에서는 섹션 맥락이 안 보이므로 라벨 자체로 의미 전달) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 `ads_inactive_leaf` "Auto Drop Seal on Inactive Leaf"를 신설했다(auto_drop_seal 섹션, other_auto_drop_seal 뒤, Door Closer 섹션 배치를 미러) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 PBM SO 로더가 Door 행 auto_drop_seal을 DHS.auto_drop_seal에서 채우며('Athmer M1B'→'Athmer' 정규화는 ~2026-08-27까지), ads_inactive_leaf가 체크되면 Leaf B 쪽 auto drop seal에도 반영한다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 PBM 인쇄 Hinge 표기는 DHS hinge_type(Butt/Pivot)에 따라 달라진다(Butt: 'hinge_type : N개', Pivot: pivot 값만) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-19 PBM에서 Leaf 행은 부모 Door의 DHS 파생 필드 5종(door_closer/fgd_info/tape_seal_color/fix_screw_cap/key_cylinder)을 상속해 BOM 조건에 쓰인다(PBM-KR-26-113 과다 집계 교정) [source: repo-git-log-part1 | as-of: 2026-08-19]
- 2026-08-25 `auto_drop_seal`을 Select 하드코딩(CDCM/Athmer M1B/Other)에서 [[doctype-selection-library]] Link(opt_name='Auto Drop Seal' 필터)로 바꿨다(BOM Item/PBM Item 동명 필드와 같은 형태); 기존 값 349건(Athmer M1B 335, Other 13, CDCM 1)은 모두 Selection Library에 있어 링크가 깨지지 않았다 [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-25 [[doctype-door-hardware-spec-child]]와 [[doctype-design-request-product]]의 auto_drop_seal도 같은 Link로 통일했다(5개 doctype이 한 옵션 소스) [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-27 `b18bdacd` door_closer가 비어 있으면 validate에서 Selection Library의 'N'(없음)으로 확정한다 — 빈칸은 '아직 안 정함'과 '달지 않음'을 구분하지 못해 인쇄·BOM 판단이 안 됐다; 기존 35건(Submitted 17 / Draft 11 / 템플릿 7)도 N으로 직접 갱신(잠긴 spec이 있어 save() 대신); 같은 날 PBM BOM 매칭도 SO 쪽 빈 door_closer를 'N'으로 본다 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 PBM SO 로더는 auto_drop_seal을 축약하지 않고 DHS 값('Athmer M1B')을 그대로 쓴다([[doctype-project-billing-master]]) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 제출된 CSO는 hw_spec_mapping(HW Spec 슬롯 매핑)을 고정해, 프로젝트에 새 DHS가 생겨도 다시 배정하지 않는다([[doctype-clestra-sales-order]]) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-09-15 `cae01de2` DHS.door_leaf_thk 1건이 [[doctype-product-thickness]] '25'에서 '25T'로 옮겨졌다(중복 마스터 병합) [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2026-09-16 `75e51af7` Selection Library Link 13개 중 link_filters에 is_active 조건이 있던 5개 외에 나머지 8개(soft_closing, guide_roller, rail_cover, mortise, handle, fgd_info, tape_seal_color, fix_screw_cap)에도 ["Selection Library","is_active","=",1]을 넣어 비활성 항목을 드롭다운에서 숨긴다(JSON과 tabDocField.link_filters를 함께 갱신, reload-doctype 미사용) [source: repo-git-log-part1 | as-of: 2026-09-16]
- 83c95a9a: DHS validate가 같은 프로젝트 안(템플릿은 템플릿끼리)에서 `hw_spec_code` 중복을 막는다 — 화면·인쇄가 코드만 표시해 같은 코드가 여러 개면 구분 불가(BEIGENE SUZHOU PH2 'Dorma271' 사례); 프로젝트 간 동일 코드는 관례대로 허용 [source: repo-git-log-part2 | as-of: 2026-09-18]
- 83c95a9a 동반 데이터 정리: 완전 동일 DHS 54건 merge(525→471), 같은 스코프 잔존 중복 28건에 생성일 순 -02.. 순번 부여, project NULL→'' 정규화 [source: repo-git-log-part2 | as-of: 2026-09-18]
- 081fdd82: DHS의 `astragal` 값이 N이면 CSO finished_items 행 astragal도 N으로 동기화되어 Leaf 폭 수식의 Pair 분기에 쓰인다(기본 Y) [source: repo-git-log-part2 | as-of: 2026-09-23]
- b12e54be: DHS는 하드웨어를 [[doctype-selection-library]]로 고르는데(예: "BKS (B/S=35)" 같은 스펙 표기) 거기엔 가격 필드가 없어, 구매 Item 매핑 테이블이 추가됐다([[doctype-selection-library-item-map]]) [source: repo-git-log-part2 | as-of: 2026-09-28]

## Project Group 필드 (FB-00166, Design Request 세션)
- DHS [[doctype-feedback]]은 [[session-design-request]]가 맡는다(feedback.py 라우팅) [source: session-design-request | as-of: 2026-12-02]
- FB-00166(DHS를 Project Group 단위로 관리해 달라는 요청)은 이전에 해결 메모가 "fixed"였지만 실제로는 고쳐지지 않았었다 [source: session-design-request | as-of: 2026-12-02]
- DHS를 [[doctype-project-group]] 소속으로 통째로 바꾸는 안은 권하지 않았다: 한 그룹 안 여러 Project의 같은 코드 중복 5건 중 2건은 내용이 다르고, CSO·PBM·이름 규칙이 Project 기준이며, Project Group 2,549개 중 Project가 없는 그룹은 14개뿐이다 [source: session-design-request | as-of: 2026-12-02]
- 대신 읽기 전용 `project_group` 필드를 더했다(커밋 b682db0a): Link Project Group, `fetch_from: project.project_group_id`, in_standard_filter, `depends_on: eval:!doc.is_template`, description "Filled from the Project. Use it to find every spec in the same Project Group." [source: session-design-request | as-of: 2026-12-02] [source: repo-git-log-part2 | as-of: 2026-11-27]
- 패치 `patches/backfill_dhs_project_group.py`가 Project의 project_group_id로 640건을 채웠고 불일치 0건이었다. FB-00166은 Resolved, [[doctype-whats-new]] 항목이 만들어졌다 [source: session-design-request | as-of: 2026-12-02] [source: repo-git-log-part2 | as-of: 2026-11-27]
- 주의: Project가 다른 그룹으로 옮겨지면 DHS를 다시 저장할 때까지 저장된 project_group 값이 옛 값으로 남는다 [source: session-design-request | as-of: 2026-12-02]
- 위키([[eclestra-wiki]]) "Door Hardware Spec" 페이지 4개 언어에 "Finding specs by Project Group (2026-11)" 절을 더했다 [source: session-design-request | as-of: 2026-12-02]
- CSO에서 다른 Project(같은 그룹)의 DHS를 재사용하는 것은 SO 세션 몫의 제안으로 남았다 [source: session-design-request | as-of: 2026-12-02]

## SO·Project 연동
- SO의 `get_painted_mismatches`/`check_painted_options`는 DHS와 도장(painted) 옵션 행을 비교해 경고하며, Item.custom_painted 값은 Handle/Key Cylinder/Screw/Wiring Device/Strike Plate다([[doctype-item]]) [source: session-sales-order | as-of: 2026-12-14]
- [[clea]] 답변 설계에서 DHS는 hw_spec_code로 보이기로 했다 [source: session-sales-order | as-of: 2026-12-08]
- 2026-12-07 Project & Project Group 세션이 Project Connections에 DHS 목록을 보이는 읽기 전용 "Specs" 칸(utils/project_dashboard.py)을 추가했고, 같은 날 [[doctype-oc-hardware-spec]]을 DHS 옆에 보이게 했다. DHS 자체는 바뀌지 않았다 [source: session-sales-order | as-of: 2026-12-07]
- Project Connections의 Specs 칸에 "Door Hardware Spec" 문서 수 뱃지가 나온다; 템플릿이 아닌 DHS 665건이 Project 323개에 연결돼 있고, 템플릿(TPL-…) 중 12건도 Project 칸이 채워져 있어 함께 센다(예: `PROJ-1V1-11984-000-001` 뱃지 8) [source: session-project | as-of: 2026-12-07]
- [[doctype-one-clestra-so]] 하드웨어 행을 DHS 문서로 바꾸는 안(B)은 권하지 않았다: DHS의 Handle·Mortise 등은 [[doctype-selection-library]]에서 고르는 칸인데 OC 값은 손으로 쓴 글("安朗杰锁", "同42396订单" 등)이고, 한 Project 안에서 같은 도어 코드가 SO마다 다른 사양(예: `PROJ-3K0-02028-001-001`의 "GEN" 4행)이라 "Project 안 DHS 코드 중복 금지" 규칙과 충돌하며, DHS는 SO·PBM으로 값이 이어지기 때문이다 [source: session-project | as-of: 2026-12-07]

## PBM Taicang Hinge Type 자동 채움 (PBM 세션)
- 2026-12-01 커밋 8ca7678d(FB-00352)부터 Taicang [[doctype-project-billing-master]]의 도어 행 `hinge_type`은 제품 종류와 관계없이 DHS의 `hinge_type`/`butt`/`pivot`과 `leaf_thk`로 [[doctype-formula-library]] "Hinge Type - Mplus" 수식에 따라 채워진다; 이전에는 Mplus 도어만 채워졌다(~2026-12-01까지) [source: session-pbm | as-of: 2026-12-01]
- 자동으로 채우려면 도어 행에 DHS가 지정돼 있고 그 DHS에 Hinge Type과 Butt 또는 Pivot 옵션이 입력돼 있어야 한다(예: Pivot / CL-300AS) [source: session-pbm | as-of: 2026-12-01]
- DHS 옵션 중 Custom, Concealed Hinge, CL-300 (Frame Fix), CL-400, M195 Pivot은 자동으로 채워지지 않아 도어·Leaf 행에서 직접 골라야 한다 [source: session-pbm | as-of: 2026-12-01]
- Taicang `hinge_num`은 DHS 없이 자식 Leaf의 `leaf_height`로 정한다(2500 초과 → 4, 그 밖 3) [source: session-pbm | as-of: 2026-12-01]
- 사례: PBM-TC-26-177에서 Single 도어 DHS는 Pivot / CL-300AS, Pair 도어 DHS는 Butt / Standard였고, 수정 뒤 Single은 CL-300AS, Pair는 BUTT(4"x3")가 채워졌다 [source: session-pbm | as-of: 2026-12-01]

## 하드웨어 값 사용 빈도 (Korea Item 매핑 검토)
- 2026-09-28 기준 DHS에서 쓰인 하드웨어 스펙 값은 187종, 사용 건수 합계 2,103이다; 가장 많은 값은 Auto Drop Seal "Athmer M1B" 428회, Tape & Seal Color "Gray" 122회, Mortise "BKS B-1314(B/S=30)" 121회, Handle "lever Handle" 108회, Fixing Screw Cap "Standard" 98회 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 이 값들의 Korea 구매 Item 후보 검토는 [[artifact-korea-hardware-item-mapping]]에 있다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]

## 설계 DWG 도어 태그와의 대응 (Drawings management)
- 2025 말–2026 설계 DWG 도어 태그 형식 `[D1] / FRAME / LEAF / UW:1050<LH> / UC:12(LH:2633) / K / H / DATE:251218`은 Door Hardware Spec 필드에 거의 그대로 대응한다([[code-door-tag]]). [source: session-drawings-management | as-of: 2026-12-14]
- FRAME 값(`C26 FSDU` 894건, `C26N FSDU` 200건 등)과 LEAF 값(`N54T FGD`, `54T N-FGD` 등)은 같은 값의 표기가 달라 정규화 사전이 필요하다. [source: session-drawings-management | as-of: 2026-12-14]
- "2026 도어 태그 파서 → Door Hardware Spec"은 2026-12-14 설계 자동화([[drawing-automation]]) 우선순위 2로 제안됐고, 착수 순서는 사용자 결정을 기다린다(topic 124, [[doctype-session-topic]]). [source: session-drawings-management | as-of: 2026-12-14]

## Netflix Seoul 사례 (파일 검증)
- 실데이터 불일치: Netflix 2차·3차 SO의 CDCM 키 실린더 검정/표준이 DHS(`GEN-01`은 표준 CDCM)와 SO(검정 CDCM SC-186)에서 서로 엇갈려 있으며, 설계팀 확인 전까지 손대지 않았다 [source: session-sales-order | as-of: 2026-12-14]
- [[netflix-seoul]]에서 양개 2000 도어 힌지는 도면 태그 H:PC, 설계팀 엑셀·SO H:WC로 엇갈리고, DHS `-GEN-2000-01`은 만들어 놓고 SO에서 쓰지 않았다; 사용자는 실무자 확인 전까지 둘 다 바꾸지 말라고 했다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- PROJ-1K0-02360-000-001에도 DHS 4개가 붙어 있고, ASD용 DHS가 02360-001에 만들어진 뒤 4분 후 02373에 다시 만들어졌다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 목표 흐름에서 DHS는 디자인팀 컨펌(선제작요청서·유리발주서) 뒤 사람이 지정하고 최종 컨펌하면 SO가 작성되는 단계에 있다([[drawing-automation]], [[preproduction-request]]) [source: session-netflix-seoul-check | as-of: 2026-12-14]

## HW Spec → 옵션 행 자동 생성 설계 (2단계, 2026-12-14 설계만)
- 제안 새 DocType "HW Spec Item Rule": DHS 필드·match(equals/contains/is set)·값, Item(회사·국가로 거름), Placement(Door/Active leaf/Each leaf/Inactive leaf + "이 DHS 플래그가 켜지면 Inactive leaf에도"), Qty per unit(행 수량 = 부모 수량 × 값), Component(closer, hinge, mortise, handle, key, drop seal, wiring, other), Kind(Supply=부품 자체 / Prep=타공·도장·스트립), 선택 조건(Leaf 두께, product type) [source: session-sales-order | as-of: 2026-12-14]
- 규칙 저장 시 Placement가 품목 Product Section과 맞는지 검사하고, 초기 내용은 확인한 17개 규칙 + 마이닝 후보 약 30개를 설계팀([[role-kr-design-team]]) 검토 전까지 꺼 둔 상태로 넣는다 [source: session-sales-order | as-of: 2026-12-14]
- 제안 DHS 새 필드 "Not supplied": 재사용·타인 구매 부품 목록. 해당 Supply 행은 건너뛰고 Prep 행(타공·도장)은 넣는다(예: Netflix 2차 영업 구매 GEZE 클로저는 타공만, 4차는 CL-300·드롭씰·클로저 재사용이라 외주 행 없음) [source: session-sales-order | as-of: 2026-12-14]
- 실행 시점 제안: Door에 DHS를 넣거나 바꿀 때, DHS가 있는 Door 아래에 Leaf를 넣을 때, 1단계 엑셀 가져오기 뒤, SO 전체 "Apply HW Spec" 버튼 [source: session-sales-order | as-of: 2026-12-14]
- 적용 방식 제안: 서버 함수 하나가 저장 전 폼 데이터로 계획을 계산하고, 옵션 행이 없는 Door는 바로 추가("7 rows added from SW-P-GEN-1600"), 있으면 DHS별 대화창에서 "To add"는 체크, "Not in this HW Spec"은 체크 해제로 보여 조용히 지우는 일이 없게 한다 [source: session-sales-order | as-of: 2026-12-14]
- 문틀 없는 Door(NO-DOOR-FRAME, 교체 Leaf)는 Supply 행을 기본 체크 해제하고, 행은 기존 `insert_below_leaf`로 넣으며 m²당 옵션 치수는 기존 치수 규칙으로 채운다. 저장 구조는 바뀌지 않아 PBM·QR·인쇄 영향 없음 [source: session-sales-order | as-of: 2026-12-14]
- 검사: 기존 도장 옵션 경고를 넓혀 Door 아래 행이 DHS가 뜻하는 것과 다르면 양방향으로 경고한다(저장·승인을 막지 않음) [source: session-sales-order | as-of: 2026-12-14]
- 범위 제안: 한국 품목 먼저, 해외(TC, IN)는 나중(TC는 좌/우 pivot 품목이 있어 손잡이 방향 조건 필요). 승인된 SO는 건드리지 않는다 [source: session-sales-order | as-of: 2026-12-14]
- 이 기능을 만들면 위키에 HW Spec 옵션 절을 4개 언어로 더해야 한다(설계 메모) [source: session-sales-order | as-of: 2026-12-14]
- Leaf 배치는 위치가 아니라 Leaf의 Active/Inactive 상태로 정한다. 위치로 놓으면 3차 교체 Leaf(Inactive)에 모티스·키 행이 잘못 놓였다. DHS 플래그 inactive_leaf, ads_inactive_leaf가 규칙 입력이 된다(클로저·드롭씰은 플래그가 켜질 때만 Inactive leaf에도) [source: session-sales-order | as-of: 2026-12-14]
- 자동 마이닝만으로는 부족했다: 만들지 않은 프로젝트로 시험하니 20개 맞고 8개 잘못 추가, 22개 놓쳤다(우연한 필드를 고름, 예: 클로저 타공을 드롭씰 값에 묶음). 그래서 설계팀이 규칙을 확정하고 마이닝은 후보만 낸다 [source: session-sales-order | as-of: 2026-12-14]
- 품목 의미로 쓴 규칙 17개를 4개 SO에 재생하면 위치까지 맞춘 기준 49 맞음, 18 초과, 7 누락이었다. 초과 13개는 영업 재사용·구매 하드웨어, 4+4는 CDCM 검정/표준 불일치, 1개는 2000폭 도어 DHS 오지정, 누락 3개는 하드웨어가 아닌 우드 필름(OPT-070)·클린룸 3M 테이프(OPT-003) [source: session-sales-order | as-of: 2026-12-14]
- DHS 값 → 품목 예(F1 일치도): `al_strip = Y` → OPT-047 AL extend strip(0.97), `fix_screw_cap = #PAINT` → OPT-098 screw cover paint(0.97), `pivot = CL-300 (Standard)` → SC-079(0.91), `door_closer = HAFELE DCL-33` → SC-154(0.92), `butt = Standard (Black)` → OPT-087(1.00). 자유 글 필드는 contains가 필요(예: "인터락" 또는 "DROP BOLT" → OPT-066) [source: session-sales-order | as-of: 2026-12-14]
- 70T Leaf는 BS35 모티스와 101 mm 키를 쓴다(규칙의 Leaf 두께 조건 예) [source: session-sales-order | as-of: 2026-12-14]
