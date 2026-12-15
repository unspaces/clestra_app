---
name: doctype-project-billing-master
description: Project Billing Master(PBM). 생산·청구 기준 BOM 문서
aliases: ["Project Billing Master", "PBM", "Billing Master"]
metadata:
  type: doctype
---
## 잠금·Amend와 QR 라벨
- 승인된 PBM은 잠기고, "Amend"로 수정하면 새 revision이 만들어지며 QR 라벨이 다시 생성된다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 현장 변경·공장 문제로 청구 변경이 필요하면 PBM을 Amend해 갱신 라벨을 뽑는다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- PBM 제출·승인 후 라벨이 준비되어 인쇄·부착할 수 있다([[packing-and-qr-labels]]). [source: artifact-freddy-qr-label | as-of: 2026-10-13]

## SO 옵션(OSP) 전개 규칙
- PBM은 SO의 옵션(OSP: Option·Sub Contract·Price Study) 행을 직속 부모 행의 hw_options·sub_contract·price_study CSV로 보낸다 [source: session-sales-order | as-of: 2026-12-03]
- OSP 전개는 Product Section 검사를 건너뛰며(project_billing_master.py 약 3158행 is_osp_field), po 행 Door/Leaf 판정은 item_type이 먼저다. 그래서 Item Product Section "Door/Leaf" 값은 옵션 전개에 영향이 없다(PBM 세션 확인) [source: session-sales-order | as-of: 2026-12-03]
- 옵션이 아닌 하드웨어 칸(hinge·keeper 등)으로 전개되는 품목은 Product Section이 부모(Door 또는 Leaf)와 정확히 같아야 BOM Items에 들어간다 [source: session-sales-order | as-of: 2026-12-03]
- PBM은 SO 각 행 자신의 color 값을 쓴다(Summary 집계 색이 아님) [source: session-sales-order | as-of: 2026-12-03]
- FB-00363(2026-12-14): SO에서 Equal W를 켠 Pair Leaf의 BOM 부품이 PBM에서 전부 빠졌다. BOM Item의 Check 조건 equal_leaf_w·disassembled가 0이면 조건 없음으로 보도록 project_billing_master.py 5줄을 고쳤다(웹 HUP만, migrate 없음) [source: session-sales-order | as-of: 2026-12-14]
- SO 입력이 잘못돼 Leaf 밑 옵션이 한쪽 Leaf에 몰리면 PBM에도 그대로 잡힌다(예: PBM-TC-26-200에 Leaf마다 D70 클로저·드롭씰 2개씩). SO를 고친 뒤에는 PBM의 Get BOM Items를 다시 돌려야 한다 [source: session-sales-order | as-of: 2026-12-14]
## OSP CSV의 Item 코드 형식 (Item 역전, 2026-08-13 계획)
- `tabProject Billing Master Item`의 hw_options / sub_contract / price_study는 콤마 CSV Data 필드이며 역전 전에는 pure 토큰이었다; 역전 때 `{company_abbr}-{pure}`로 결정론적으로 바꾸기로 했다(회사는 Taicang Factory 아니면 Clestra Korea로 판별, 단일 후보가 아니면 토큰 그대로) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 잠긴·승인된 PBM은 재저장으로 스스로 고쳐지지 않으므로 legacy CSV를 마이그레이션 윈도우에서 모두 바꿔야 한다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- PBM의 door_frame / leaf_item_code / leaf_b_item_code는 Item Link, keeper / hinge / astragal / flush_bolt / auto_drop_seal / door_closer / key_cylinder는 Selection Library Link다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- `resolve_item_code_from_name`(68–82행)은 이미 prefixed item_code를 돌려주며 abbr-strip을 다시 넣지 않는다("canonical basis = Item.name = prefixed") [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## Formula Library 수식 평가 스코프 (process_field)
- PBM은 Get Sub Assembly Items 실행 때 [[doctype-formula-library]] 수식을 `process_field(field, formula, parent_value, conditional_fields_for_eval)`로 평가한다; 기존 PBM 저장값은 이 버튼을 다시 돌리기 전에는 수식이 바뀌어도 그대로다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 평가 스코프 = `safe_globals`(`math`, `ceil`, `floor`, `round`, `int`) + `local_variables`(`SIZE_FIELDS` + `qty_custom`) + `conditional_field_values`(`CONDITIONAL_FORMULA_FIELDS` + door_frame 속성 + Leaf 속성) [source: session-formula-library-part1 | as-of: 2026-11-24]
- `SIZE_FIELDS`에는 `leaf_width`, `leaf_height`, `open_width`, `open_height` 등이 있고, 값은 문맥 행에서 `getattr(context_row, field)`로 읽는다 [source: session-formula-library-part1 | as-of: 2026-11-24]
- `CONDITIONAL_FORMULA_FIELDS = ["door_frame", "astragal", "leaf_item_code", "sub_contract"]` [source: session-formula-library-part1 | as-of: 2026-11-10]
- door_frame 속성 7종(`FRAME_ATTRIBUTE_FIELDS`/`get_frame_attributes`, 커밋 27484d5): `frame_code`, `transom`, `door_leaf_thk`(frozenset), `frame_hinge_type`, `product_type`, `door_set_type`, `door_open_type` — 상위 Door(door_frame) Item에서 읽는다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 2026-11-10 커밋 f793b450([[session-pbm]])부터 `leaf_attribute_vars(conditional_field_values["leaf_item_code"], global_cache)`를 `get_frame_attributes` 직후 2지점(메인·OSP)에서 주입해 `leaf_thk`, `leaf_act_status`, `leaf_material`, `leaf_glazing`이 수식 스코프에 들어온다; 스키마 변경·migrate 없음 [source: session-formula-library-part1 | as-of: 2026-11-10]
- f793b450 이전에는 행 필드인 `leaf_thk`/`leaf_material`도 수식 스코프에 없어 `UNIFIED-KR (leaf_width)` 6~10행이 평가 불가였다(~2026-11-10까지) [source: session-formula-library-part1 | as-of: 2026-11-10]
- Pair 도어의 Leaf B(`leaf_b_item_code`) 속성은 공급하지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 평가 직전 `size_fields_keys`의 None을 모두 0으로 보정한다(그래서 `leaf_width`가 비면 `leaf_width-110`은 -110이 된다) [source: session-formula-library-part1 | as-of: 2026-11-24]
- 평가 중 예외(예: 미공급 변수의 NameError)는 `except`에서 삼켜져 해당 치수가 조용히 빈다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- `process_field`는 `if "if" in formula:`면 `return`을 `result =`로 바꿔 exec하는 분기로 보낸다; 그래서 General 수식에 삼항식(ternary)을 쓰면 조용히 None이 되므로 General 수식은 단순 산술이어야 한다(아니면 2행 Conditional) [source: session-formula-library-part1 | as-of: 2026-11-24]
- `local_variables`는 계산된 치수로 갱신되지 않는다(`local_variables["qty"] = stock_qty`만 갱신); 계산값을 자식에 전달하는 코드가 3179~3180행에 주석 처리돼 남아 있다(시도 후 철회) [source: session-formula-library-part1 | as-of: 2026-11-24]
- `HINGE_FORMULA_SCOPE`는 힌지 수식(`hinge_type`, `butt`, `pivot`, `ch`, `panel_trh`, `math`)과 힌지 타입 수식(`hinge_type`, `butt`, `pivot`, `leaf_thk`, `math`)의 스코프를 정한다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- PBM 자식 테이블 doctype 이름은 `Project Billing Master Sub Item`이다(`PBM Sub Item` 아님) [source: session-formula-library-part1 | as-of: 2026-11-24]
## Leaf 행 데이터 (2026-11-24 측정)
- PBM Leaf 행 11,806건 중 4,529건(38.36%)이 `leaf_width` 공란(0)이다 [source: session-formula-library-part1 | as-of: 2026-11-24]
- 예: PBM-KR-26-157의 Half Glazing 도어 3개(idx 1·55·63, Door `KR-MP-P1B-C26-44-P`/`KR-MP-P1B-P-C26-44-P`, Leaf `KR-MP-DGHDA45T`)는 ch=2395, ceiling_visible=10, under_cut=12, panel_crh=0; 27행이 cv=10/uc=12, 4행이 cv=0/uc=12다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 수정된 `COND (leaf_open_height)`로 PBM-KR-26-157을 메모리 재계산(저장 없음)하면 KR-CL-37 open_height가 2057 ×10(All Glazed), 2204.5 ×5(Half Glazing), None ×19였다 [source: session-formula-library-part1 | as-of: 2026-11-10]

## 변경 이력
- 2026-02-12 성능 개선: N+1 쿼리 최적화(parent_fields, bom_items, bom_children 배치 조회), Multiple Print Group·default_bom 배치 쿼리, Formula compile 캐싱(exec/eval → compile), 그룹 기반 pagination(부모+자식 그룹 단위로 페이지 분리) [source: repo-git-log-part1 | as-of: 2026-02-12]
- 2026-03-06 BOM Conditions 버튼 최적화: setInterval 메모리 누수 해소(CSS+Frappe 네이티브 핸들러), user_settings.save()를 최초 1회만 실행(refresh마다 서버 호출 4회 절감), setup_dialog_multiselect_pills 응답 세션 캐시, 데드코드 제거; 버튼 CSS를 JS에서 CSS 파일로 옮기고 셀 중앙 정렬 [source: repo-git-log-part1 | as-of: 2026-03-06]
- 2026-03-12 detail_bom_items 그룹 선택·강조, prod_summary 실시간 총수량, 새 Print Format "Summary"(총수량), 국가 선택에 따른 po_items app_country 자동 갱신, 다국어 이미지 캡션, update sorting 버튼으로 sub_items 재집계·재정렬을 추가했다 [source: repo-git-log-part1 | as-of: 2026-03-12]
- 2026-03-13 이미지 캡션 로직을 개선했다 [source: repo-git-log-part1 | as-of: 2026-03-13]
- 2026-04-20 PBM 리스트 JS(project_billing_master_list.js)와 Packing List용 PBM 항목(packing_list_pbm_item)을 추가했다 [source: repo-git-log-part1 | as-of: 2026-04-20]
- 2026-04-23 PBM용 `clestra_app_v3.css`(가로 스크롤, 동적 헤더, 드롭다운 개선)를 추가했다 [source: repo-git-log-part1 | as-of: 2026-04-23]
- 2026-05-14 Wave 12로 Frappe grid.js의 show_search:true가 복원되면서 detail_bom_items(전역 filter-row 제거 대상에서 예외)의 코어 filter row가 약 28px 어긋나 정렬을 고쳤다(grid_overrides_v15.css) [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-07-10 PBM Sub Item에 `source_rows_json`을 추가했다: generate_billing 집계 때 원본 detail 행(name/zone/qty)을 기록해 [[doctype-item-qr]] 태블릿 카드가 인쇄 순번·존별 카드를 만든다 [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-14 `relink_orphan_qr`: Generate Billing으로 detail 행 name이 바뀌어 끊긴 pbm_child_name을 item_code+zone+size로 다시 연결한다(토큰 유지로 이미 붙인 스티커도 유효); 실행 결과 139건 복구 [source: repo-git-log-part1 | as-of: 2026-07-14]
- 2026-07-20 Clestra Shanghai → Clestra China 회사명 변경에 맞춰 China 분기 company 이름 하드코딩을 갱신했다 [source: repo-git-log-part1 | as-of: 2026-07-20]
- 2026-08-11 트리 연결선 공용 모듈(clestra_tree)을 PBM에도 적용했다(billing_master_preview.py 포함) [source: repo-git-log-part1 | as-of: 2026-08-11]
- 2026-08-12 PBM-KR-26-109 door_cover Door/Leaf 세트 분리 수정: CSO 새 구조(2026-08)는 Leaf 행에 door_hw_spec이 없어 hw 기준 정렬에서 쌍이 갈라졌으므로 `_fetch_leaf_fields`가 부모 Door의 dhs를 fill-if-empty로 상속한다 [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-12 detail_bom_items에 OSP(Option/Sub Contract/Price Study) 행을 노출하고 Sub Item에 item_type(hidden) 마커를 추가했다; generate_billing은 OSP 부모 행을 건너뛰어 집계·인쇄 결과는 그대로다 [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-12 `9a960d73` OSP 행은 그룹 헤더가 아니라 Door/Leaf 그룹 내부의 중간 부모다: indent는 po 행 그대로(Door 직속 1, Leaf 직속 2), old_idx는 그룹 번호를 따르고 자식은 한 단계 추가(12-3 → 12-3-1); 2단 토글, 집계·인쇄 제외 행은 흐림(.pbm-osp-row), door_cover에도 트리 연결선 적용 [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-13 PBM SO 선택 다이얼로그를 코어 MultiSelectDialog로 통일; 규칙: Project 게이트, Approved SO만 선택(Submitted는 회색·선택 불가), 단일 선택; 미사용 get_recent_sales_orders 삭제 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 SO 다이얼로그 판매 회사 매핑(Gumi→Korea, Pune→India)은 같은 날 도입 후 제거됐다; Taicang Factory가 China/Singapore/HK 등 여러 판매 회사 SO를 생산하므로 회사 필터를 전면 해제하고 project 필터에 의존한다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 공장 사용자에게 Company User Permission 때문에 타 판매 회사 SO가 안 보이던 문제(China/Taicang 권한 사용자에게 Singapore SO 미표시)를 전용 custom query `pbm_sales_order_query`(권한 우회, 노출 필드 한정, 상태 강제)로 해결했다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 project_group 선택 시 소속 Project가 1개면 자동 선택한다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 Clestra Korea 한정: Door의 hinge/keeper 중 하나라도 WC 계열(…-WC, …-WC-C)이면 그 값 쌍을 Door 시그니처에 넣어 door_cover 병합에서 별도 그룹으로 분리한다(Leaf는 부모 시그니처를 상속해 세트로 분리); 타 회사 영향 없음 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 Taicang Factory 한정: door_cover 병합 시 원본 Door 행들의 keeper/hinge 값을 수량과 함께 remark에 병기한다(예: `U.C 16<br>K: 2*DV, 1*WC<br>H: 2*J6`, Keeper-/Hinge- 프리픽스 제거, qty 내림차순); KR 문서 remark는 불변 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 Leaf dhs 상속을 get_sub_assembly_items 시작점에서도 멱등 실행: before_save에만 있어 '생성→저장' 순서(BMP 자동 생성)에서 Leaf가 Door 앞에 정렬돼 인쇄 세트가 깨졌다(Johnson - 32190 사례) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 Sub Item(door_cover 편집창)의 qr_section/generate_qr 필드를 삭제했고(qr_token/qr_print_include는 유지), PBM 본문 generate_qr 버튼도 삭제했다 — 승인 시 자동 생성(`ensure_all_item_qr_codes`)으로 대체 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 인쇄 Hinge 표기 규칙: hinge_num '0'은 출력하지 않고, DHS hinge_type=Butt이면 'hinge_type : N개'(EN은 N EA), 0이면 hinge_type만; Pivot이면 라벨 없이 pivot 값만('Pivot | CL-300 (Standard)' → 'CL-300 (Standard)'), pivot이 비면 hinge_type 폴백 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 Print Format "Clestra PBM EN"의 door_closer_name을 door_closer로 고쳤다(KR은 사용자 수정분); format_data(DB)와 앱 fixture를 동기화한다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 SO 로더(get_sales_order_items) 후처리: Door 행의 leaf_*/leaf_b_*(item_code/name/act_status/thk/color/glass_a/glass_b/material)와 door_set_type/door_open_type을 자식 Leaf 행에서 fill-if-empty로 채운다; Leaf가 2개면 B도 채우고 Inactive Leaf는 B로 배정 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 auto_drop_seal은 Door 행 DHS.auto_drop_seal에서 채우며 'Athmer M1B'→'Athmer'로 정규화한다(BOM 조건·Selection 값 형식) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 po_items 트리 연결선은 linked_item_ref(저장 시 set_reference_id가 채움) 기반이라 SO 로드 직후 미저장 상태에서는 parent_row_no(부모 idx) 폴백으로 표시한다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-14 po_items Details(bom_conditions) 버튼을 비활성 행에도 static 버튼 주입으로 상시 표시하고, FontAwesome v4 아이콘 잔재 규칙(폰트 미로딩으로 버튼이 안 보임)을 제거했다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 Save Conditions가 SO 로드 직후 기존 Leaf를 중복 추가하던 문제 수정: parent_row_no 폴백과 이름 없는 Leaf의 A/B 판별(Active=A/Inactive=B, 순서 폴백) 추가 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 PBM Item에 leaf_hw_options/leaf_sub_contract/leaf_price_study와 leaf_b_* 6필드를 추가; Details 다이얼로그 Leaf A/B 섹션에 Door Options/Outsourced/Price Study 필드를 두고, Door OSP의 Leaf 일괄 전파를 중단해 Leaf A 필드는 Leaf A 행에만, Leaf B 필드는 Leaf B 행에만 전파한다(역방향 동기 포함) [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 CSV(hw_options/sub_contract/price_study) 기반 OSP도 detail 중간 부모(예: old_idx 12-13, 자녀 12-13-1)로 노출; OSP 3종은 product_section 섹션 가드를 우회한다(hinge/keeper는 가드 유지) — sub_contract 자녀 대부분이 전개되지 않던 문제 수정 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 35a52b5f: SO 불러오기(`get_from_sales_order`)로 미러링되는 SO 첨부(`sales_order_attachments`)의 `is_print`를 전부 0으로 — 인쇄에 포함할 파일만 사용자가 직접 체크(print_attachments와 동일 방식), 수동 추가 행의 기본 체크는 유지 [source: repo-git-log-part2 | as-of: 2026-09-22]
- ad0c4268: 첨부 변환 캐시로 PBM door_cover 인쇄 이미지(`get_print_image`)가 0.091초→0.001초로 빨라졌다 [source: repo-git-log-part2 | as-of: 2026-09-18]
- 38f8a48b: PBM 하드웨어(hinge/keeper) 전개에 Item `door_open_type`/`door_set_type` 게이트를 넣었다([[bom-explosion]] 참조) [source: repo-git-log-part2 | as-of: 2026-09-22]
- 585ac172: po_items Leaf 행 subrow의 Glass A/B 셀을 Leaf 유리 정본 필드 `leaf_glass_a/b`에 바인딩했다 — Panel용 `glass_a/b`만 읽어 항상 빈 칸이었다(PBM-KR-26-131 #20); 데이터 이동 없음, BOM 매칭 불변, Panel 행은 그대로 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 081fdd82 시점 기록: PBM은 astragal 필드가 있어 Leaf 폭 수식의 Pair 분기가 정상 동작했고, SO만 astragal이 없어 SO와 PBM의 Leaf 폭이 갈렸다 [source: repo-git-log-part2 | as-of: 2026-09-23]
- 532d2b4e: Taicang PBM의 Hinge Type을 Door Hardware Spec 기준으로 자동 채운다(Korea Mplus 규칙 재사용: FL "Hinge Type - Mplus" 경로, DHS Butt/Standard → BUTT(4"x3") 등, fill-if-empty) — Taicang은 hinge_num만 leaf 높이로 계산하고 Hinge Type을 비워 BOM의 Hinge Type 조건(BUTT/CL-300 등)이 무필터가 되어 Butt 도어에 CL-300 D/C 블록이 함께 전개됐다(PBM-TC-26-129, 10개) [source: repo-git-log-part2 | as-of: 2026-10-19]
- 532d2b4e: leaf 높이가 없어도 Hinge Type은 채우고 hinge_num만 미적용; PBM-TC-26-129는 Door 2·Leaf 2행 채운 뒤 재전개해 CL-300 블록 10→0 [source: repo-git-log-part2 | as-of: 2026-10-19]

## 작업 보고서 2026-03-12 (PBM 기능 개선)
- detail_bom_items 그룹 선택: `indent_level == 0` 부모 체크박스를 누르면 하위 자녀가 함께 선택/해제되고, 자녀(`indent_level > 0`)는 개별 선택만 되며, 선택 행은 색으로 강조되고 헤더 체크박스 상태가 자동 갱신된다. [source: repo-docs | as-of: 2026-03-12]
- prod_summary 표 아래 HTML 필드 `total_qty`(summary_section)가 모든 행 `lm` 합을 "Total Quantity: {합계} LM"으로 실시간 표시한다(lm 변경·행 추가/삭제·refresh 때 갱신). [source: repo-docs | as-of: 2026-03-12]
- 새 인쇄 양식 HTML `print_format/print_format_summary.html`은 Summary 표 오른쪽 위에 Jinja `sum(attribute='lm')`로 "Total Quantity: {합계} LM"을 보여 준다. [source: repo-docs | as-of: 2026-03-12]
- `frm.doc.country`를 고르면 Country의 `code`를 대문자로 po_items 모든 행 `app_country`에 일괄 넣는다. [source: repo-docs | as-of: 2026-03-12]
- image_caption 다국어: Item의 `image_caption_kr`·`image_caption_cn`을 읽어 Clestra Korea는 `image_caption_kr`, Taicang Factory/Clestra Shanghai는 `image_caption_cn`, 그 외는 `image_caption`을 쓴다(없으면 `image_caption`으로 대체). [source: repo-docs | as-of: 2026-03-12]
- Update Sorting 버튼(`update_sorting` 서버 메서드)은 generate_billing과 같은 로직으로 sub_items를 다시 만든다: detail_bom_items의 고유 zone 매핑, 같은 combine_key(`item_code`, `print_group`, `color`, `size`, `abl_a`, `abl_b`, `depth`, `print_hide`, `show_qty_bracket`, `qty_prefix`, `qty_suffix`) 행 집계, Size 숫자 접두어(`W:`, `CH:` 등) 정규화, zone_qty JSON 재합산. [source: repo-docs | as-of: 2026-03-12]
- sub_items 정렬 키는 `(product_type, print_group, print_order, color, sortable_numeric_size, item_code)`이다. [source: repo-docs | as-of: 2026-03-12]
- 2026-03-09 같은 커밋에서 `project_billing_master.css`의 detail_bom_items 그리드 레이아웃을 줄이고 old_idx 열 너비를 맞췄으며, BOM Conditions 버튼 아이콘을 가운데 정렬했다. [source: repo-docs | as-of: 2026-03-09]

## 자식 표 구조와 포장 수량 확인(QR 세션 관찰)
- PBM 자식 표 Project Billing Master Sub Item은 parentfield로 door_cover, panel_cover, sub_items, detail_bom_items에 쓰인다. [source: session-qr | as-of: 2026-12-09]
- sub_items는 같은 품목을 여러 부모에 걸쳐 합치고 대표 parent_item_code 하나만 남기며, detail_bom_items는 정확한 parent_item_code를 유지한다. [source: session-qr | as-of: 2026-12-09]
- Packing QR Quantity check는 PBM의 door_cover + panel_cover + sub_items 행(sub_total/print_hide 제외)에서 자식이 있는 커버 행(헤더)을 뺀 수량을 청구 수량으로 본다([[doctype-packing-qr]]). [source: session-qr | as-of: 2026-12-09]
- 사례: PBM-TC-26-162의 door_cover idx 6/8에 TC-MP-FGS70A-IG qty 3/1(TC-MP-P1B-C32-70-P 밑 indent 1)이 있고, sub_items의 부품은 부모 TC-MP-FGD70A-IG 밑으로 합쳐져 있었다. [source: session-qr | as-of: 2026-12-09]
- 12-03 PBM 세션 변경(FB-00355): Open Width·Height 수식이 있는 45T Leaf 비드의 BOM Items size 문자열에 `OW:`/`OH:` 표기가 새로 붙는다. size가 비어 있던 행에만 붙고, PBM Sub Item 필드는 바뀌지 않는다. [source: session-qr | as-of: 2026-12-03]
- 그 결과 이 비드들의 포장 라벨 Size 칸(전에는 빈칸)에 OW 값이 찍히고, /pack에서 길이가 다른 비드를 size로 구분해 고를 수 있게 됐다. [source: session-qr | as-of: 2026-12-03]

## 코드 위치·자식 표 (PBM 세션)
- 코드: `apps/clestra_app/clestra_app/clestra_manufacturing/doctype/project_billing_master/project_billing_master.py`·`.js` ([[clestra-app]]의 clestra_manufacturing 모듈) [source: session-pbm | as-of: 2026-11-30]
- po_items(Manufacturing Items) 행은 `tabProject Billing Master Item`, detail·sub_items·door_cover 행은 `tabProject Billing Master Sub Item`(parentfield로 구분)에 있다; PBM Item에는 `qty` 컬럼이 없다 [source: session-pbm | as-of: 2026-12-14]
- 문서 이름 예: PBM-TC-26-177, PBM-KR-26-174, PBM-IN-26-033 (회사 약어 TC/KR/IN + 연도 + 번호) [source: session-pbm | as-of: 2026-12-03]
- 화면 흐름: Get BOM Items(`call_get_sub_assembly_items`)와 Generate Billing 버튼은 `_pbm_doc_call`(doc: frm.doc)로 doc method를 저장 없이 실행하고, 사용자가 그 뒤 저장한다; 서버 등가는 `d.get_sub_assembly_items(); d.generate_billing(); d.save()` [source: session-pbm | as-of: 2026-12-14]
- Get BOM Items는 `frm.dirty()`를 불러 폼을 저장 가능 상태로 만든다 [source: session-pbm | as-of: 2026-12-01]
- 단계 버튼 응답은 gzip 경로 `run_doc_method_gz`로 보낸다(2026-11-27 배포); 거부 규칙: whitelist 아닌 메서드 403, 오래된(stale) 문서 417, 400MB 압축 폭탄 417, guest 403, 취소 문서 417, 제출 문서는 200 [source: session-pbm | as-of: 2026-11-30]
- PBM이 [[doctype-formula-library]]에서 읽는 필드는 `formula`와 `formula_type`뿐이다(`get_formula_from_library`) [source: session-pbm | as-of: 2026-11-30]
- Formula Library의 `api/formula_helper.py`는 PBM 상수를 읽기만 하고 PBM은 그 파일을 import하지 않는다 [source: session-pbm | as-of: 2026-11-30]
- 2026-12-04 Formula Library 세션이 수식 함수 `has_any`(예: `has_any(door_leaf_thk, ["40T", "43T"])`)를 `process_field`의 `safe_globals`와 21행 import에 추가했다(커밋 62c42880, 정의는 [[doctype-sales-order-formula]]의 sales_order_formula.py) [source: session-pbm | as-of: 2026-12-04]
- PBM은 CSO `billing_status`를 `frappe.db.set_value`로 직접 써서 CSO `on_change` 훅(BMP·Design Request·PCS)이 돌지 않는다 [source: session-pbm | as-of: 2026-12-01]
- PBM은 SO 행 번호(idx)와 Zone을 그대로 가져와 같은 번호끼리 짝이 맞는다; PBM 표는 번호 순, SO 인쇄는 Zone별 묶음이라 같은 품목이 다른 번호로 보일 수 있다(예: PBM-KR-26-174의 KR-MP-KT1DV 390=L9, 391=L4, 392=L7, 394=L8) [source: session-pbm | as-of: 2026-12-03]

## hooks.py 연결 (2026-12-14 기준)
- `doctype_js`: `public/js/drawing_annotation_forms_v7.js` — 주석 도면 공용 다이얼로그, PBM에서는 override 편집용 [source: repo-hooks | as-of: 2026-12-14]
- `doctype_css`: `public/css/project_billing_master.css` [source: repo-hooks | as-of: 2026-12-14]
- `app_include_js`의 `pbm_print_default_v3.js`: [[taicang-factory]] 사용자는 PBM 인쇄 기본 포맷이 "Clestra PBM EN"(새로고침에도 유지) [source: repo-hooks | as-of: 2026-12-14]
- `app_include_js`의 `clestra_tree_lines_v1.js`: 그리드 계층 연결선(트리 도식) 공용 모듈, CSO finished_items와 PBM po_items가 공유 [source: repo-hooks | as-of: 2026-12-14]
- 인쇄용 Jinja 메서드: `get_print_image`(PBM door_cover 단일 이미지 → data URI), `parse_zone_qty`(Panel 섹션 zone별 표의 zone_qty JSON), `render_annotated_drawing`(Door 섹션 주석 도면: 도면 이미지 + 하드웨어 텍스트 오버레이), `item_barcode_svg`/`item_barcode_value`('Code' 컬럼 Code128 바코드, 현장 스캔 포장용), `pick_image`(Item.image 대신 회사·조건별 아이템 이미지) [source: repo-hooks | as-of: 2026-12-14]
- CSO `on_change` 첫 훅 `billing_master_preview.on_cso_workflow_change`가 CSO Approved 진입 때 예비 정산 [[doctype-billing-master-preview]]를 백그라운드로 만든다 [source: repo-hooks | as-of: 2026-12-14]

## 단계 버튼 속도 개선 (보드 52, 2026-11-30, d74c329e)
- 라이브 headless 측정: TC-26-112 Get BOM Items 4.4s→2.7s(서버 대기 1.8s), Generate Billing 2.8s→1.9s(서버 0.86s); KR-26-169 2.1s→1.3s, 1.3s→0.9s; IN-26-033 약 8s(추정)→2.7s, Generate Billing 1.5s [source: session-pbm | as-of: 2026-11-30]
- 느렸던 원인: Item 조회가 인덱스 없는 `item_code` 컬럼으로 15,000건을 스캔, 행마다 빈 쿼리, 버튼마다 변경 확인용으로 문서 전체 재로딩, 화면이 표 하나를 두 번 그림 [source: session-pbm | as-of: 2026-11-30]
- 수정: `get_item_value`는 `frappe.db.get_value("Item", item_code, ...)`로 이름 조회(`{abbr}-{code}` 폴백 유지); OSP 품목명 일괄 조회로 281쿼리 제거; `is_group_warehouse`를 `get_cached_value`로 바꿔 TC-26-112에서 tabSingles 쿼리 373개 제거 [source: session-pbm | as-of: 2026-11-30]
- 수정: `load_doc_before_save` override — `frappe.flags.pbm_light_latest_check`가 있으면 `modified`·`docstatus`만 읽는 가벼운 최신성 검사(`run_doc_method_gz`가 직전에 1회 설정, 같은 요청의 저장은 전체 로드) [source: session-pbm | as-of: 2026-11-30]
- 수정(JS): `apply_toggle_logic`의 `.show()`를 `css('display','')`로, `set_custom_grid_columns`의 `grid.reset_grid()` 이중 그리기 제거 [source: session-pbm | as-of: 2026-11-30]
- 색상 수식 오류(`'KR-OPT-087' in doc.hw_options`가 hw_options 공란에서 실패)가 IN-26-033 Get BOM Items 1회당 Error Log 484행(최근 14일 약 20,000행)을 쓰던 것을 고유 오류당 1회(3행)로 줄였다; 색은 어느 쪽이든 disabled로 결과 동일, 수식은 고치지 않음 [source: session-pbm | as-of: 2026-11-30]
- 검증: 18개 PBM에서 Get BOM Items 결과가 옛 코드와 같고, 신구 화면이 행·문구까지 일치했다 [source: session-pbm | as-of: 2026-11-30]
- 배포 11-30 약 10:30 KST; 롤백은 `git revert d74c329e` + 재시작 + PBM doctype 캐시 비우기, 이전 버전 태그 `backup/pbm-before-speed-20261130`(a8218703), 데이터 쓰기가 없어 DB 백업 없음 [source: session-pbm | as-of: 2026-11-30]
- 남은 느린 부분(보드 56): BOM Details 표가 약 280행을 그리고 10행만 보임(약 0.3s), 응답 JSON 인코딩 0.6~0.8s(TC-26-112) — 2026-11-30 사용자 결정으로 현재 속도 유지 [source: session-pbm | as-of: 2026-11-30]

## 데이터 점검 결과 (보드 29, 조치 없이 종료)
- 6월 이후 PBM 21건이 모든 행의 Applicable Country(`app_country`)가 비어 있다(Draft 19 + 제출 PBM-TC-26-150·PBM-TC-26-157); 비면 모든 나라의 BOM 행으로 전개되며, 모두 11-19 수정 이전에 만든 문서다; 국가 코드 일괄 채움 제안은 사용자가 닫았다 [source: session-pbm | as-of: 2026-11-30]
- PBM-KR-26-164는 36행이 빠져 있었으나 11-19에 취소됐고 amend본이 없다 [source: session-pbm | as-of: 2026-11-30]

## Hinge Type·hinge_num 자동 채움 (`_compute_door_hinge`)
- Taicang `hinge_num`: 자식 Leaf의 `leaf_height`가 2500 초과면 4, 아니면 3이며 Door Hardware Spec(DHS)이 필요 없다 [source: session-pbm | as-of: 2026-12-01]
- Taicang `hinge_type`: [[doctype-door-hardware-spec]]의 `hinge_type`/`butt`/`pivot`과 `leaf_thk`로 Formula Library "Hinge Type - Mplus" 수식을 써서 정한다 [source: session-pbm | as-of: 2026-12-01]
- Taicang에서 Hinge Type 자동 채움은 Mplus 도어에만 적용됐다(~2026-12-01까지) [source: session-pbm | as-of: 2026-12-01]
- 8ca7678d(2026-12-01 15:46 KST)부터 Taicang은 DHS가 있는 모든 제품 종류의 도어에 적용한다(`mplus_only=False`); Korea·India는 여전히 Mplus만 [source: session-pbm | as-of: 2026-12-01]
- 자동으로 채우지 않는 옵션: Custom, Concealed Hinge, CL-300 (Frame Fix), CL-400, M195 Pivot — 도어·Leaf 행에서 직접 선택한다 [source: session-pbm | as-of: 2026-12-01]
- 저장 때 `before_save` → `_recompute_hinge_num`이 Door·Leaf 행의 빈 칸만 채우고 이미 있는 값은 바꾸지 않는다; 스펙대로 다시 채우려면 도어와 Leaf 행 값을 모두 지우고 저장한다 [source: session-pbm | as-of: 2026-12-01]
- SO 불러오기 때는 로더가 계산값을 넣고, 폼에서 `ch`·`door_hw_spec`·`panel_trh`가 바뀌면 `get_hinge_num`을 부른다 [source: session-pbm | as-of: 2026-12-01]
- 기존 PBM에 반영하는 순서: Get BOM Items → 저장 → Hinge Type 확인 → Get BOM Items → Generate Billing [source: session-pbm | as-of: 2026-12-01]
- `_sync_door_cover_hinge`는 `(item_code, door_hw_spec)`로만 매핑해, 같은 도어 코드·스펙이면 높이가 달라도 마지막 도어의 hinge_num이 모든 Door Cover에 들어간다(예: PBM-TC-26-177 P1B-C32-70-P, CH 2398 도어 3개인데 Door Cover 4); 이 값은 도면 힌지 그림 선택에도 쓰인다 [source: session-pbm | as-of: 2026-12-01]
- Door Cover 힌지 개수는 고치지 않기로 했다: 사용자 결정 "실제 갯수는 담당자 판단에 따라 다르게 입력하므로 고치지 않습니다." (보드 84) [source: session-pbm | as-of: 2026-12-03]
- 한국어 위키 `wiki-kr/hinge-auto-assignment`(Hinge 자동 지정) 페이지의 Taicang 절을 2026-12-01 새 규칙으로 고쳤다; 다른 언어 페이지는 찾지 못했다 [source: session-pbm | as-of: 2026-12-01]

## SIZE 표기 (`_generate_size_string`)
- 행 종류별 SIZE: Door → W/CH, Leaf → LW/LH, Panel → W/CH/PW/PH; 그 다음 폴백은 W/CH [source: session-pbm | as-of: 2026-12-03]
- Leaf 부품 SIZE를 LW/LH만으로 보이게 한 것은 원래 사용자 요청이었다 [source: session-pbm | as-of: 2026-12-03]
- 73329c41(2026-12-03)부터 위 치수가 하나도 없는 행은 `open_width`/`open_height`로 `OW:615`, `OH:2020`처럼 표시하고, sub_items 집계(같은 길이끼리 묶기) 키 접두어 목록 두 곳도 `["W:", "CH:", "LW:", "LH:", "PW:", "PH:", "OW:", "OH:"]`가 됐다 [source: session-pbm | as-of: 2026-12-03]
- `process_field`는 수식이 없으면 None을 돌려 부모 값을 상속하지 않는다 [source: session-pbm | as-of: 2026-12-03]
- 인쇄 양식의 SIZE 칸은 SIZE 문자열이 아니라 숫자 칸을 width+ph, ch, width, pw, ph, leaf_width, leaf_height 순으로 읽고, 6836b9d3(2026-12-03)부터 그다음 open_width, open_height, 마지막으로 `manually_added` 행만 size 문자열을 쓴다 [source: session-pbm | as-of: 2026-12-03]

## 인쇄 양식
- PBM 인쇄 양식: "Clestra PBM", "Clestra PBM EN", "PBM Print"(앱 JSON 파일 + DB), "Billing Master Preview"(DB에만 있음) [source: session-pbm | as-of: 2026-12-03]
- 표준 인쇄 양식은 앱 JSON 파일과 DB `format_data` 두 곳에 있고, developer_mode에서 `doc.save()`하면 파일을 다시 내보내므로 DB는 `frappe.db.set_value` 후 `frappe.clear_document_cache`로 고친다; 인쇄 양식 변경은 DB에서 바로 적용돼 재시작이 필요 없다 [source: session-pbm | as-of: 2026-12-03]
- 인쇄 시험은 `frappe.www.printview.get_rendered_template(doc, print_format=..., no_letterhead=1)`로 메모리 렌더한다; `frappe.get_print`는 내부에서 커밋하므로 라이브 문서에 임시 데이터를 넣지 않는다 [source: session-pbm | as-of: 2026-12-14]
- 2026-10-15부터 Taicang billing master 출력물의 모든 품목 행(door, door leaf, panel, 각 sub-item line)에 품목 바코드가 인쇄되어, 포장 작업자가 이 종이를 스캔해 패키지를 만든다(Door와 Leaf는 따로 바코드를 가짐)([[packing-and-qr-labels]]) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 바코드는 billing master 출력물에서 각 품목명 아래에 있다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]

## 피드백 처리 기록
- FB-00344("Keeper 조건 설정 설명", [[alvin]]): 사용자 승인 "FB-00344 건 승인합니다. 사용자가 잘못 설정한 조건에 대해 반드시 설명해주시기 바랍니다." 후 처리, 11-23부터 Resolved, 2026-11-30 보드 28 종료 [source: session-pbm | as-of: 2026-11-30]
- 2026-12-01 기준 PBM/BOM 티켓 중 FB-00274는 Canceled, FB-00009는 Rejected다 [source: session-pbm | as-of: 2026-12-01]
- FB-00352(Alvin, PBM-TC-26-177, "PBM 数据错误", 2026-12-01): CL-300과 CL-300AS 자재가 모두 나온 원인은 도어 3개의 Hinge Type 공란(P95 Align 도어라 Taicang Mplus 한정 자동 채움 대상이 아니었음)이다; BOM(09-22 Taicang 작성)은 조건이 맞았다 [source: session-pbm | as-of: 2026-12-01]
- FB-00352 결과: Single 도어 CL-300AS, Pair 도어 BUTT(4"x3"); detail 197→195행(`TC-REIN.-CL300-P95C32-70` 2행 빠짐); 다른 P95/C45 Draft 14건은 품목별 행 수 동일; Taicang Draft의 P95/C45 도어 행 77개 중 76개가 Hinge Type 공란이었다 [source: session-pbm | as-of: 2026-12-01]
- FB-00352 회신(승인된 영어 문구, 1,056자)은 원인·DHS 설정·새/기존 PBM 순서·자동 채움 제외 옵션을 담았고, 롤백 태그 `backup/pbm-before-fb352-20261201`(5bcb09e9) [source: session-pbm | as-of: 2026-12-01]
- FB-00355([[hye-jin-kim]], PBM-KR-26-174 BOM Items 198-5~198-8 SIZE 공란, 2026-12-03): 요청자가 11-09~10에 45T Leaf 계열 BOM 12개와 비드 BOM(CL-13·CL-37)에 자르는 길이 수식을 Open Width/Open Height 칸에 넣었고, Leaf 부품 SIZE가 LW/LH만 보여 빈칸이었으며 sub_items에서 길이가 다른 비드가 한 줄로 합쳐졌다; 요청자 잘못 없음 [source: session-pbm | as-of: 2026-12-03]
- FB-00355 결과: PBM-KR-26-174 비드 28행에 길이가 생기고 sub_items 비드가 4줄→길이별 6줄, Door Cover·Panel Cover 불변, 최근 PBM 7건 불변; 198-5 `OW:615`, 198-6 `OH:2020`, 198-7 `OW:613`, 198-8 `OH:2060` [source: session-pbm | as-of: 2026-12-03]
- FB-00355 첫 수정본은 Leaf 행 자체에 `OW:665`를 붙여 Door Cover가 바뀌어, 다른 치수가 없는 행으로 한정했다 [source: session-pbm | as-of: 2026-12-03]
- FB-00356(Hye Jin Kim, "PBM 인쇄물 SIZE 누락", Group 402-LEAF-44T): 11-10 BOM 변경 이후 비드 길이가 Open Width/Height 칸에만 있어 인쇄 SIZE가 비었다; 양식 4개 수정 후 PBM-KR-26-174 Group 402-LEAF-44T 6행에 2029, 2020, 615, 2069, 2060, 613이 찍힌다(Clestra PBM·EN 모두) [source: session-pbm | as-of: 2026-12-03]
- FB-00363([[alvin]], PBM-TC-26-200, 2026-12-14 "items for pair door leafs do not displayed"): Pair 도어 Leaf 아래 BOM 부품(상부 레일, 힌지, 블록, 프로파일, 플러시볼트, 도어클로저, 드롭씰)이 빠졌다 — 원인은 SO Leaf의 Equal W 체크가 BOM 조건으로 비교된 것([[bom-explosion]]) [source: session-pbm | as-of: 2026-12-14]
- FB-00363 결과: PBM-TC-26-200 Active Leaf 8→25행, Inactive Leaf 2→22행, 집계 101→126행; Clea 이름으로 다시 생성·저장(detail 428, sub_items 126, door_cover 5; 플러시볼트·키퍼·드롭씰·더스트박스 추가); Equal W 없는 PBM-TC-26-177은 결과 동일 [source: session-pbm | as-of: 2026-12-14]
- FB-00363 회신: "I found that the Equal Leaf Width option ticked on the pair door leaves in the Sales Order was wrongly filtering out the leaf BOM items, and I fixed it so this option now only sets the leaf width. I regenerated PBM-TC-26-200, so please check the print again." [source: session-pbm | as-of: 2026-12-14]
- `equal_leaf_w=1`인 다른 문서는 그대로 두었다: Draft PBM-IN-26-032·PBM-IN-26-035·PBM-TC-26-045(담당자가 Get BOM Items 재실행하면 고쳐짐), 취소 PBM-TC-26-197, BMP 12건(BMP-SG-26-440, BMP-KR-26-161, BMP-KR-26-295 포함; 다시 만들면 메일이 또 감) [source: session-pbm | as-of: 2026-12-14]

## 개별 문서 상황
- PBM-KR-26-174: 2026-12-03 12:16 KST에 다시 정렬된 SO에 맞춰 번호를 바꿨다(사용자 선택 "바꾸기 (추천)", 수정자 Administrator — Clea 규칙 이전); 13:49에 요청자가 SO에서 다시 불러와 leaf·옵션 행을 손으로 추가해 136행은 `sales_order_item`이 없다(정상 사용) [source: session-pbm | as-of: 2026-12-03]
- PBM-KR-26-157(11-10 이후 손대지 않은 Draft): 직접 추가한 Leaf 2행 Width가 100이라 다시 만들면 비드에 `OW:-315` 같은 음수가 보인다; 따로 연락하지 않았다 [source: session-pbm | as-of: 2026-12-03]
- PBM-TC-26-177: Generate Billing을 다시 누르면 목문 Leaf `TC-P95-NON-WD-GL-LEAF`가 Sub Items에서 Door Cover로 옮겨진다(door_cover 5→6) — 2026-12-01 15:10 Taicang 사용자가 그 Item의 `exclude_from_cover`를 1→0으로 바꾼 탓이며 수정과 무관 [source: session-pbm | as-of: 2026-12-01]
- PBM-TC-26-177에서 Get BOM Items마다 `Error evaluating width: name 'a' is not defined` 수식 오류가 2건씩 기록된다(수정 전부터; 해당 수식 미확인) [source: session-pbm | as-of: 2026-12-01]
- PBM-TC-26-200의 SO(SO-1G0-62027-001-001-32267-01) Pair 도어 2개는 Active Leaf 밑에 TC-OPT-012·TC-S-HW-145·TC-S-HW-221이 두 번씩(idx 56–61, 73–78) 있고 Inactive Leaf엔 없어, Leaf마다 D70 도어클로저와 드롭씰(TC-DROP-SEAL-ALAGD, W:846)이 2개씩 잡힌다 — 12-10 화면 수기 입력 탓(Sales Order 세션 확인) [source: session-pbm | as-of: 2026-12-14]

## Formula Library 평가 관찰 (Formula Library 세션 part2)
- PBM은 Door 행 아래 Leaf A·B를 별도 po_items 행으로 두고, 각 Leaf 행은 자기 Item의 `leaf_thk`, `leaf_act_status`, `leaf_material`, `leaf_glazing`을 받는다(`project_billing_master.py` 890~895행, `leaf_item_code` = 그 행의 item_code); Door 행 직속 BOM 품목은 Leaf A 속성만 본다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- PBM은 None인 치수 필드를 0으로 보정하고, `process_field`는 예외를 삼켜 값이 조용히 빈다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- PBM `safe_globals`에는 `sqrt`가 없다(빌더 함수 목록과의 기존 불일치, 2026-12-04 기준 고치지 않음) [source: session-formula-library-part2 | as-of: 2026-12-04]
- PBM 코드는 `formula_helper`를 import하지 않고, `formula_helper`가 PBM 상수를 읽기만 한다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-12-01 FB-00352 배포로 Taicang P95·C45 도어도 Formula Library `Hinge Type - Mplus` 수식으로 Hinge Type이 자동 입력된다(수식과 `HINGE_FORMULA_SCOPE`는 그대로); 이 수식을 고치면 이제 Taicang 도어에도 영향이 간다 [source: session-formula-library-part2 | as-of: 2026-12-01]
- 2026-12-04 `has_any` 시험: PBM-TC-26-177, PBM-KR-26-166, PBM-TC-26-152(197·281·338행)는 변환 전후 결과가 같았고, 프레임 속성을 M1 C32 40T/54T로 바꾼 메모리 시험에서 `has_any` 24회 호출, Leaf 폭 927(M1 기대값)이 나왔다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-01~12-04에 잘못된 아스트라갈·Half Glazing 수식 결과로 계산된 PBM의 Leaf 폭 등은 저절로 다시 계산되지 않으며, 2026-12-04 기준 찾아보거나 재계산하지 않았다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-14 FB-00363 변경(`project_billing_master.py` 5줄) 뒤에도 `has_any` import와 `safe_globals` 항목은 유지됐다 [source: session-formula-library-part2 | as-of: 2026-12-14]
