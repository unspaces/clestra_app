---
name: doctype-selection-library
description: Selection Library(SL). 하드웨어·유리·천장/베이스 타입 등 선택 값 마스터 DocType; 커스텀 DocType Link 61개가 가리키는 가장 많이 참조되는 마스터이며 회사별 구매 Item 매핑을 담는다
aliases: ["Selection Library", "SL", "selection_library"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Selection Library`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다; 이름 규칙 `field:opt_value`(값 자체가 문서 이름) [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Manufacturing Manager, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- repo-doctypes 요약의 필드 목록은 8개다: project_only, related_product, opt_name("Selection Name"), opt_value(필수 "Value"), is_active, numeric_value, opt_value_kr("Selection Name (KR)"), related_product_type [source: repo-doctypes | as-of: 2026-12-14]
- `opt_name`(값 분류) 선택지(요약 자료에서 잘림): Astragal / Auto Drop Seal / Base Type / CL CH Type / Door Closer / door_hw_values / FGD / Fixing Screw Cap / Flush Bolt / Glass Type / Glas… [source: repo-doctypes | as-of: 2026-12-14]
- Table MultiSelect `related_product` → [[doctype-product-type-multiselect]](Link 대상 Product Name); `related_product_type` → [[doctype-selection-library-product-type]](product_type → [[doctype-product-type]], 필수) [source: repo-doctypes | as-of: 2026-12-14]
- 구매 Item 매핑 자식 표 [[doctype-selection-library-item-map]](company·item_code 필수, item_name, qty "Qty per Door", note)은 Items 모듈 폴더에 정의돼 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 다만 이 요약의 Selection Library 필드 8개에는 이 자식 표를 담는 Table 필드(`item_map`)가 없다 — validate 훅과 패치 `add_selection_library_item_map`(아래 hooks.py 절)으로 보아 부모 필드는 DocType JSON 밖에서 추가되는 것으로 보이며, 이 자료만으로는 확인되지 않는다 [source: repo-doctypes | as-of: 2026-12-14]

## 참조 (repo 기준)
- 커스텀 DocType의 Link 필드 61개가 Selection Library를 가리켜 가장 많이 참조되는 DocType이다(12개 DocType) [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-project-billing-master-item]] 16개(handle_direct, keeper, hinge, hinge_type, hinge_num, astragal, flush_bolt, auto_drop_seal, tape_seal_color, fix_screw_cap, fgd_info, door_closer, leaf_b_auto_drop_seal, key_cylinder, clch_type, base_type) [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-door-hardware-spec]] 12개(soft_closing, guide_roller, rail_cover, mortise, handle, key_cylinder, door_closer, auto_drop_seal, fgd_info, tape_seal_color, fix_screw_cap, astragal) [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-sales-order-finished-items]]·[[doctype-design-request-finished-items]] 각 7개(keeper, hinge, handle_direct, leaf_b_act_status, clch_type, base_type, glass_type); [[doctype-design-request-product]] 5개; [[doctype-project-billing-master-sub-item]] 5개; [[doctype-sales-order-zone]] 2개(clch_type, base_type) [source: repo-doctypes | as-of: 2026-12-14]
- 유리 종류 Link: [[doctype-quotation-master]]·[[doctype-clestra-quotation-item]](glass_type_a/b), [[doctype-estimate-glass-costing]](glass_type), [[doctype-glass-blind-purchase-order]](glass_type); [[doctype-door-hardware-spec-child]](auto_drop_seal) [source: repo-doctypes | as-of: 2026-12-14]

## hooks.py 연결 (repo, 2026-12-14)
- `validate` → `clestra_app.utils.selection_library_map.validate_item_map`: item_map(구매 Item 매핑) 행을 점검해 비활성 Item은 막고, 회사 불일치나 한 회사 중복 행은 경고만 한다 — 238종 입력 중 저장이 끊기지 않게 하려는 것 [source: repo-hooks | as-of: 2026-12-14]
- `doctype_list_js`: `public/js/selection_library_list.js` [source: repo-hooks | as-of: 2026-12-14]
- 관련 패치: `add_selection_library_item_map`, `seed_korea_hw_item_map` [source: repo-hooks | as-of: 2026-12-14]

## 구매 Item 매핑 (Korea 하드웨어 검토)
- Selection Library 문서마다 Item Mapping 자식 표에서 하드웨어 스펙 값 → 구매 [[doctype-item]]을 확정한다; 2026-09-28 [[artifact-korea-hardware-item-mapping]]이 Korea용 후보 초안을 냈다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- DHS에서 실제로 쓰인 하드웨어 스펙 값은 187종이고, 그중 47종은 이름에 브랜드·모델이 없어(lever Handle, Pull Handle, Standard 등) 자동 후보를 낼 수 없었다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 같은 모델이 표기만 다른 값으로 여러 개 있다(예: CMH 701 Lever Handle, GU701, GU-701 HANDLE, GU 701 HANDLE, GU CMH-701 HANDLE, GU-701 Lever, CMH-701 HANDLE …) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 스펙 값 분류(필드): Auto Drop Seal, Tape & Seal Color, Mortise, Handle, Fixing Screw Cap, Door Closer, Key Cylinder [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]

## 변경 이력
- 2026-08-14 제품 적용범위 자식 표 Selection Library Product Type([[doctype-selection-library-product-type]])을 두어 CSO clch_type/base_type 드롭다운을 finished_items.product_type 기준으로 거른다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 기존 related_product(Table MultiSelect)를 쓰지 않은 이유: 그 자식(Product Type Multiselect)은 [[doctype-project-references]] 226행·[[doctype-so-archive-index]] 813행과 공유하고 링크 대상이 [[doctype-product-name]](15건)인데, 필터 기준 finished_items.product_type은 Product Type(30건)이라 이름부터 다르다('M1' vs 'M1 (P94)'); 당시 related_product 값은 CL CH Type·Base Type 11건뿐 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 `numeric_value`가 CSO·DR의 clch_type → ceiling_visible, base_type → base_visible_h 자동 입력값이 된다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-24 PBM/BOM Condition Settings의 CL/CH Type·Base Type이 Selection Library Link가 됐다 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-25 auto_drop_seal을 쓰는 Link 계열 5개 doctype(DHS, DHS Child, Design Request Product, BOM Item, PBM Item)이 Selection Library의 opt_name='Auto Drop Seal' 하나를 옵션 소스로 본다 [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-27 DHS.door_closer의 빈칸은 Selection Library 값 'N'(없음)으로 확정된다([[doctype-door-hardware-spec]]) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-26~09-10 CSO·DR의 표시 높이 자동 입력(numeric_value) 규칙이 여러 번 바뀌어, 최종적으로 서버는 이미 있던 행의 타입 변경 때만, 화면은 새 행의 최초 타입 선택 때만 채운다([[doctype-clestra-sales-order]]) [source: repo-git-log-part1 | as-of: 2026-09-10]
- 2026-09-16 `13deb1ee` 리스트뷰에서 is_active=0 항목을 기본으로 숨긴다(Item 리스트의 disabled 처리와 같은 방식, 필터에 is_active 조건이 없을 때만 is_active=1을 끼움; "N of M" 카운트도 따라감): 전체 349건 중 기본 337건 표시, 12건 숨김; 같은 날 DHS의 Selection Library Link 13개 모두 is_active=1 link_filters를 갖게 됐다 [source: repo-git-log-part1 | as-of: 2026-09-16]
- b12e54be: 하드웨어 → 구매 Item 매핑 자식 테이블(`selection_library_item_map`, [[doctype-selection-library-item-map]]) 추가 — SL 행마다 '어느 회사에서 어느 Item으로 사는가'를 마스터 담당자가 적는다; SL과 [[doctype-item-price]]는 이름 체계가 달라 자동 매칭이 안 된다 [source: repo-git-log-part2 | as-of: 2026-09-28]
- b12e54be: Link 하나가 아니라 회사별 자식 테이블인 이유 — 같은 모델이 회사마다 다른 Item이다(예: GU CMH701 → IN-S-HW-003 · KR-SC-101 · TC-S-HW-075) [source: repo-git-log-part2 | as-of: 2026-09-28]
- 0376cf69: DHS에서 실제로 쓰이는 Selection Library 187종에 Korea 하드웨어 Item 자동매핑 후보를 붙였다 — 확정이 아닌 담당자 검토용 초안, 모든 행 Note에 [AUTO]와 점수·근거 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 0376cf69 매칭 방법: 브랜드 목록을 손으로 관리하지 않고 카테고리별 Item 풀의 토큰 빈도로 드문 토큰에 큰 가중치(IDF), 알파/숫자 경계 부분 토큰('ECO510'↔'ECO 510'), 백셋 불일치 감점(BS30≠BS35) [source: repo-git-log-part2 | as-of: 2026-09-28]
