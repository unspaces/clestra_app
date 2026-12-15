---
name: doctype-sales-order-formula
description: Sales Order Formula(SOF). 품목별로 Formula Library 수식을 복사해 두고 수주(SO) 단계에서 Leaf 높이·폭을 계산하는 엔진/DocType(SO 전용; PBM은 SOF 레코드를 읽지 않고 코드 헬퍼만 재사용)
aliases: ["Sales Order Formula", "SOF", "sales_order_formula"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Sales Order Formula`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다; 이름 규칙 `field:item_code`(품목당 1건), 권한 역할 Sales Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 11개: item_code(필수) → [[doctype-item]], item_name, status(Active / Inactive), auto_synced, height_formula_ref → [[doctype-formula-library]]("Height Formula (Source)"), height_formula(Code), width_formula_ref → [[doctype-formula-library]], width_formula(Code), applicable_door_frames("Applicable Parent (door_frame) Item Codes"), remark, source_info [source: repo-doctypes | as-of: 2026-12-14]

## hooks.py 자동 동기화 (repo, 2026-12-14)
- Formula Library 저장 시(`on_update` → `on_formula_library_update`) 그 수식을 참조하는 Sales Order Formula의 수식 복사본을 갱신한다 [source: repo-hooks | as-of: 2026-12-14]
- BOM Creator 저장 시(`on_update` → `on_bom_creator_update`) leaf_height/leaf_width 수식을 가진 item_code 레코드를 upsert한다([[doctype-bom-creator]]) [source: repo-hooks | as-of: 2026-12-14]
- 코드 모듈: `clestra_app.clestra_selling.doctype.sales_order_formula.sales_order_formula` [source: repo-hooks | as-of: 2026-12-14]

## 엔진
- 코드 위치: `apps/clestra_app/clestra_app/clestra_selling/doctype/sales_order_formula/sales_order_formula.py` [source: session-formula-library-part1 | as-of: 2026-11-10]
- SOF는 `compute_leaf_dimensions`로 `leaf_height`/`leaf_width` 두 키만 계산하고 open 치수는 계산하지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- `_PARENT_NUMERIC_VARS`(76행)에 `open_width`, `open_height`가 있고, 변수는 `variables = {var: flt(get(var) or 0) for var in _PARENT_NUMERIC_VARS}`(162행)로 None을 0으로 만든다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- `LEAF_ATTRIBUTE_FIELDS = ("leaf_thk", "leaf_act_status", "leaf_material", "leaf_glazing")`(189행)와 `leaf_attribute_vars(item_code, cache=None)`(191행)이 Leaf Item 속성 공급의 정본이다; `leaf_glazing`은 2026-11-10 PBM 세션 커밋 f793b450로 추가되었다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- `leaf_attribute_vars`는 4개 키를 항상 모두 돌려주고(미조회 시 None) `leaf_item_code`도 함께 돌려준다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- SO `finished_items`의 open 치수 필드명은 `leaf_open_w`/`leaf_open_h`라 `open_width` 이름으로는 SOF 수식에 값이 들어오지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- SOF는 Leaf 행마다 그 Leaf Item의 속성(`leaf_glazing` 등)으로 따로 계산하므로 Pair의 Leaf B도 자기 속성을 받는다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- SOF는 SO의 Leaf 치수 자동 계산에 Formula Library 수식을 쓰며, `pbm_only`를 체크한 수식은 `_so_usable_ref`에서 제외된다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-12-04 수식 함수 `has_any(values, *candidates)`를 `sales_order_formula.py`에 정의하고 `_SAFE_GLOBALS`에 넣었다(커밋 `62c42880`); PBM도 이 함수를 import해 쓴다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- PBM은 SOF를 읽지 않는다(SOF는 SO 전용) [source: repo-git-log-part2 | as-of: 2026-09-22]

## 권한
- 2026-12-03부터 Sales Order Formula에는 Custom DocPerm이 있어 권한은 JSON이 아니라 Role Permission Manager(`/app/permission-manager`)에서만 바꾼다([[role-kc-auditor]] 읽기 권한 부여 때 생김) [source: session-formula-library-part2 | as-of: 2026-12-03]

## 이름 규칙과 Item 역전 (2026-08-13 계획)
- SOF autoname은 `field:item_code`라 Item rename 캐스케이드가 SOF docname을 따라가지 않는다; docname이 어긋나면 `apply_to_sales_order`의 `get_cached_doc("Sales Order Formula", row.item_code)`가 조용히 실패해 leaf height/width 계산이 멈춘다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 2026-08-13 시점 SOF는 34개, docname drift 0/34였다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- `_resolve_item_code`(110–138행)는 Item 역전과 함께 passthrough로 바꾸기로 했다(이전에는 DB 조회·abbr-strip·캐시로 pure 코드로 바꿨다) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- leaf-dimension 경로는 door_frame 변수를 부모 행 `item_code`(Link=name)에서 얻고 BOM Creator door_frame CSV에서 얻지 않는다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- SOF는 저장(validate) 때 Formula Library 텍스트를 다시 복사하고 applicable_door_frames를 다시 뽑는다; Formula Library를 raw SQL로 바꾸면 on_formula_library_update가 안 돌아 SOF를 따로 재저장해야 한다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 변경 이력
- fc749046: Formula Library의 pbm_only 수식은 SOF에 들이지 않는다 — 참조가 들어오는 세 곳(`rebuild_from_bom_creator` / `_upsert_from_refs` / 저장 시 `sync_formula_text`)이 모두 `_so_usable_ref`를 거치며 없는 문서나 pbm_only면 None [source: repo-git-log-part2 | as-of: 2026-09-22]
- 사고(fc749046 계기): KR-AT-ALDGAGDA40T-NO-CO의 Leaf 높이 수식 `ch+150`은 PBM 전용인데 BOM Creator 헤더(leaf_height)→SOF 동기화로 SO에 들어와 Leaf 높이가 도어보다 150 높게(ch 3000→3150) 계산됐고 VP 최대 3054 초과로 높이가 비워졌다 [source: repo-git-log-part2 | as-of: 2026-09-22]
- da1b80f3: `compute_leaf_dimensions`가 Leaf 품목 자신의 속성을 변수로 공급한다 — 이전에는 공급하지 않아 품목마다 SOF를 두어야 했다(PBM은 po_items의 같은 필드를 쓴다); 처음엔 leaf_thk / leaf_act_status / leaf_material / leaf_glazing / leaf_glazing_layer + leaf_item_code + region(Leaf 접두어 KR/TC) + frame_region, Formula Variable 레지스트리에 7개 등록 [source: repo-git-log-part2 | as-of: 2026-09-23]
- 8eabbdc0: 사용자 지시("region 은 어디서 튀어나온거야? Clestra Korea 에서 작성한 수식 문서만 통합하고 싶어")로 region/frame_region을 엔진에서 빼고 leaf_glazing/leaf_glazing_layer도 제거 — 남는 Leaf 변수는 `leaf_thk` / `leaf_act_status` / `leaf_material` / `leaf_item_code`였다(~2026-11-10까지, f793b450에서 `leaf_glazing` 다시 추가) [source: repo-git-log-part2 | as-of: 2026-09-23]
- f793b450: `LEAF_ATTRIBUTE_FIELDS`에 `leaf_glazing` 추가(SOF Leaf 수식에도 공급); 헬퍼 `leaf_attribute_vars`를 PBM도 재사용한다 — 이 상수가 Leaf 속성 변수의 정본이다 [source: repo-git-log-part2 | as-of: 2026-11-10]
