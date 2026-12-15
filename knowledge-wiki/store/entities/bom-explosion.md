---
name: bom-explosion
description: PBM이 BOM·Formula Library로 하위 품목(BOM Items)을 전개하는 과정과 조건 매칭 규칙(get_sub_assembly_items·matches_bom_details). 전개 결과가 생산·청구 수량과 BMP 내용을 정한다
aliases: ["BOM 전개", "BOM explosion", "전개", "get_sub_assembly_items", "matches_bom_details", "BOM 조건 매칭", "resolve_active_bom"]
metadata:
  type: process
---
## 개요·엔진
- 전개는 [[doctype-project-billing-master]]의 모듈 함수 `get_sub_assembly_items`와 그 안의 `matches_bom_details`가 한다; `imported_values_from_so`(SO에서 가져온 값)와 `FRAME_MATCH_FIELDS`의 각 키를 BOM Item 값과 쉼표로 나눈 집합끼리 비교한다 [source: session-pbm | as-of: 2026-12-14]
- [[doctype-billing-master-preview]] 생성은 `flags.skip_missing_bom`을 켜고 같은 엔진(`get_sub_assembly_items`, `generate_billing`)을 돈다 [source: session-pbm | as-of: 2026-12-14]

## 조건 매칭 규칙 (`matches_bom_details`, PBM 세션)
- BOM 쪽이 빈 집합이면 통과하고, PBM 쪽 값이 None이거나 비면 제한을 두지 않는다 — 그래서 PBM `hinge_type`이 비면 모든 Hinge Type 변형 행이 함께 나온다 [source: session-pbm | as-of: 2026-12-01]
- 예외: `door_closer`는 PBM 값이 비면 "N"으로 본다 [source: session-pbm | as-of: 2026-12-01]
- 사례(FB-00352): `TC-REIN.-CL300-P95C32-70`(조건 CL-300)과 `TC-REIN.-CL300AS-P95C32-70`(조건 CL-300AS)이 있는 BOM에서 PBM Hinge Type이 비면 둘 다 2행씩, CL-300이면 CL-300만 2행, CL-300AS면 CL-300AS만 2행이 나온다 [source: session-pbm | as-of: 2026-12-01]
- BOM Item의 Check 조건 필드 `BOM_CHECK_CONDITION_FIELDS = ("equal_leaf_w", "disassembled")`: 값 0(기본값)은 "조건 없음", 1이면 PBM 값도 1이어야 통과한다(29a75f81, 2026-12-14부터) [source: session-pbm | as-of: 2026-12-14]
- 29a75f81 이전에는 Check 필드 0을 값 조건으로 비교해, SO에서 Equal W를 켠 Pair Leaf(PBM 값 1)의 BOM 자식이 전부 빠졌다(~2026-12-14까지); BOM의 Equal Leaf Width 칸은 거의 모두 0이고 1인 행은 없었다 [source: session-pbm | as-of: 2026-12-14]
- 이 규칙 변경은 사용자 요청으로 KR 문서에서도 검증했다: Equal W가 켜진 BMP-KR-26-161 Pair Active Leaf #49가 17→64행(집계 108→144), Equal W가 꺼진 KR PBM 6건(166·157·153·143·142·125)은 완전히 같음 [source: session-pbm | as-of: 2026-12-14]
- BOM 값 1 시험(BOM-KR-MP-AL-70FGDA-006의 KR-FGD70T-SIDE-SQUARE 행을 시험 중에만 1로): Equal W 켜진 Leaf는 0·1 모두 나오고, 꺼진 Leaf(PBM-KR-26-153)는 0이면 나오고 1이면 빠진다 [source: session-pbm | as-of: 2026-12-14]
- `resolve_active_bom`은 행의 bom_no가 취소·비활성이면 조용히 가장 새 활성 BOM으로 바꿔 쓴다(최상위·자식 BOM 모두); 그래서 시뮬레이션은 PBM 행의 bom_no(예: 취소된 BOM-KR-MP-AL-70FGDA-005)가 아니라 엔진이 실제 쓰는 BOM(-006)을 고쳐야 한다 [source: session-pbm | as-of: 2026-12-14]
- OSP(Option·Sub Contract·Price Study) 전개는 product section 가드(약 3158행 `if not is_osp_field and sub_assembly_product_section != current_product_section: continue`)를 건너뛰고, 힌지·키퍼 같은 비OSP 하드웨어는 섹션이 정확히 같아야 한다 — Item Product Section에 "Door/Leaf"를 넣으면 힌지·키퍼가 BOM Items에서 빠진다 [source: session-pbm | as-of: 2026-12-03]

## 변경 이력
- 2026-08-13 `c58a9b6b` Leaf의 dhs([[doctype-door-hardware-spec]]) 상속을 `get_sub_assembly_items` 시작점에서도 멱등 실행한다 — before_save에만 있어 '생성 → 저장' 순서(BMP 자동 생성)에서 Leaf가 Door 앞에 정렬돼 인쇄 세트가 깨졌다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-14 `75f00947` CSV(hw_options/sub_contract/price_study) 전개에서 OSP 3종은 product_section 섹션 가드를 우회한다(hinge/keeper는 가드 유지) — OSP 아이템의 product_section이 비어 대부분의 sub_contract 자녀가 전개되지 않았다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-19 `7c362d95` Leaf/OSP 전개 컨텍스트에 door_set_type/door_open_type을 주입한다(Door 행 값 → 프레임 마스터 순, fill-if-empty) — 비어 있으면 SC BOM의 Single 변형과 Pair 세트 조건이 모두 통과해 힌지 반제품이 3행으로 중복됐다(PBM-KR-26-113, 재생성 후 1행) [source: repo-git-log-part1 | as-of: 2026-08-19]
- 2026-08-19 `9721bfae` Leaf 행이 부모 Door에서 DHS 파생 필드 5종(door_closer/fgd_info/tape_seal_color/fix_screw_cap/key_cylinder)을 상속한다 — 비면 해당 BOM 조건이 무필터 통과해 SEAL 96→32, CLIP 252→28로 과다 집계됐다 [source: repo-git-log-part1 | as-of: 2026-08-19]
- 2026-08-24 `14d9b809`·`4bd43b4a` clch_type/base_type(CL/CH Type·Base Type)을 BOM 조건으로 쓴다: 매칭은 IMPORTED_VALUES_FROM_SO(po행)+BOM_ITEM_FIELDS(BOM Item 행)로 하고, PARENT_FIELDS(BOM 헤더 SELECT)에 넣으면 Unknown column 1054가 나 제외했다 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-27 `78b04c7f` 매칭에서 SO 쪽 door_closer 빈 값을 'N'(도어클로저 없음)으로 간주한다 — 이전에는 무제한 통과라 Y 조건 변형까지 과포함됐다(~2026-08-27까지); BOM 쪽이 빈 행은 종전대로 통과 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `b9f76567` `resolve_active_bom` 도입: 취소·미제출·비활성 bom_no를 같은 아이템의 최신 활성 BOM(회사 체인 순)으로 바꾼다 — BOM Creator 재생성으로 구 BOM 트리가 취소되면 'Cannot link cancelled document'로 저장이 막히고 구 트리가 전개돼 신규 행이 빠졌다(PBM-KR-26-121) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `fcc7289f` 자체 활성 BOM이 없으면 [[doctype-item-bom-alias]]의 소스(KR-) BOM으로 폴백한다(IN- 아이템) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-31 `39c73fd3` OSP 매칭·조건부 색상 컨텍스트(hw_options/sub_contract/price_study)를 도어유닛 union(Door+Leaf CSV+OSP 행 코드)으로 복원했다 — 2026-08-25 CSV 저장을 직접 부모 기준으로 나눈 뒤 Leaf 직속 옵션이 Door 컨텍스트에서 빠져 힌지 조건색이 적용되지 않았다 [source: repo-git-log-part1 | as-of: 2026-08-31]
- 2026-08-31 `8bb9f39e` Formula Library 조건식·BOM 조건 비교에서 Item BOM Alias 아이템 코드를 소스 코드로 치환해 비교한다(`resolve_compare_code`; 표시·저장 값은 불변) [source: repo-git-log-part1 | as-of: 2026-08-31]
- 2026-09-14 `e465b69f` FRAME_MATCH_FIELDS 5종(frame_code/transom/door_leaf_thk/frame_hinge_type/product_type)을 BOM 행 조건으로 쓸 수 있게 했다(BOM Item·BOM Creator Item 필드, Condition Settings Door Unit 입력, PBM matches_bom_details 등재); door_set_type/door_open_type은 기존 SO행 매칭 유지 [source: repo-git-log-part1 | as-of: 2026-09-14]
- 146b5a9a: [[doctype-bom-creator]] Values 다이얼로그에서 값을 지우고 Save해도 클리어가 서버에 도달하지 않던 문제 수정 — `frappe.prompt`의 get_values()가 빈 필드를 빼고 서버 edit_values는 전달된 필드만 갱신했다; 값 필드 17종을 명시해 빈 값("")도 전송(KR-MP-AL-70FGDA-02 #26 제보, bom_configurator.bundle.js) [source: repo-git-log-part2 | as-of: 2026-09-18]
- 38f8a48b: hinge/keeper 반제품 전개 시 Item 마스터의 `door_open_type`·`door_set_type`이 지정돼 있으면 도어 유닛 값과 대조해 불일치면 전개에서 제외한다 — BC 헤더(=Item) 속성이 전개 판정에 관여; 빈 값은 제한 없음, OSP 필드는 게이트 제외 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 38f8a48b 계기: 전 계열 Item에 Swing이 기설정된 Swing 전용 힌지가 frame_code 빈 슬라이딩 도어에 전개되던 문제(PBM-KR-26-134 old_idx 1-1~1-8); A/B 재전개 8문서에서 슬라이딩 유닛의 Hinge-DV 자식만 제거, Swing 유닛·TC는 불변 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 532d2b4e: BOM의 Hinge Type 조건(BUTT/CL-300 등)은 PBM 행의 Hinge Type이 비면 무필터가 되어 모든 블록이 전개된다 — Taicang PBM도 DHS 기준으로 Hinge Type을 채우게 됐다 [source: repo-git-log-part2 | as-of: 2026-10-19]
- e242e2cb: Use Billing Color 체크를 BOM Creator Values 다이얼로그에서 제거하고(VALUE_FIELDS에서도 빼서 저장 시 기존 값을 비우지 않게) Item 마스터로 이관 [source: repo-git-log-part2 | as-of: 2026-10-22]
- f793b450: [[doctype-formula-library]] 조건식의 leaf_thk/leaf_act_status/leaf_material/leaf_glazing이 PBM 스코프에 없어 NameError로 size가 조용히 비던 문제 — SOF([[doctype-sales-order-formula]]) 헬퍼 `leaf_attribute_vars`를 재사용해 메인·OSP 두 지점에서 leaf_item_code 기준으로 주입 [source: repo-git-log-part2 | as-of: 2026-11-10]
- f592e708: PBM `matches_bom_details`가 SO 도어클로저 모델명("GEZE C4")을 "Y"로만 바꿔 비교해서 BOM 조건이 모델명("Clestra D70")이면 포함은 영원히 불일치, Exclude는 무효였다 — "Y" + 모델명 둘 다로 비교하도록 변경(활성 BOM Item의 door_closer는 Y/N뿐이라 기존 결과 불변) [source: repo-git-log-part2 | as-of: 2026-11-11]
- 22ac651a: po_items.`app_country`가 비면 국가 조건 없이 BOM이 전개된다 — SO 불러오기 때 서버가 현장 국가 → 회사 국가 코드(대문자)로 채우게 됐다(FB-00343) [source: repo-git-log-part2 | as-of: 2026-11-19]

## BOM 설정상 미해결 관찰
- Top Cover: 도어클로저가 있는 CL-300AS 도어에는 일반 커버와 CL-300AS용 커버가 둘 다 나온다; 확인한 pivot BOM(P95 4개, Mplus 2개)의 Door Closer=Y 일반 커버 행에 Hinge Type 조건이 없기 때문이며 [[taicang-factory]] 확인이 필요하다(회신에는 넣지 않음) [source: session-pbm | as-of: 2026-12-01]
- 비드 길이: [[hye-jin-kim]]이 2026-11-09~10 45T Leaf 계열 BOM 12개와 비드 BOM(CL-13·CL-37)의 Open Width/Open Height 칸에 자르는 길이 수식을 넣었다 [source: session-pbm | as-of: 2026-12-03]
