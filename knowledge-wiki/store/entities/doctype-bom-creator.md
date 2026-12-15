---
name: doctype-bom-creator
description: ERPNext BOM Creator와 Clestra 포크(치수·하드웨어·유리 Custom Field, BOM Configurator 트리 UI, 조건 pill). 도어·패널 BOM을 만드는 도구이며 발행 BOM의 커스텀 필드가 PBM 전개 결과를 정한다
aliases: ["BOM Creator", "bom_creator", "BOM Configurator", "bom_configurator", "BOM Creator Item", "Condition Settings", "BOM Creator Values", "Back to Draft"]
metadata:
  type: doctype
---
## Current picture
- 본체는 clestra_app override(`overrides/bom_creator/bom_creator.py`, `bom_creator_item.py`)이고 upstream ERPNext 소스는 순정으로 둔다 [source: repo-docs | as-of: 2026-07-05]
- hooks.py가 `override_doctype_class`와 `override_whitelisted_methods` 11개로 override를 등록한다 [source: repo-hooks | as-of: 2026-12-14]
- Custom Field는 BOM Creator 80개 + BOM Creator Item 78개, 발행 대상 BOM 66개·BOM Item 63개는 `add_bom_custom_fields_mirror`가 미러링한다; 부족하면 세 패치를 다시 돌린다 [source: repo-docs | as-of: 2026-07-05]
- `create_bom`은 상수 목록(SIZE_FIELDS·BOM_DETAIL_FIELDS 등)에 있는 필드만 BOM에 복사한다 [source: repo-docs | as-of: 2026-07-05]
- 2026-06 bench update가 BOM/BOM Item Custom Field를 지워 발행 BOM 커스텀 값이 NULL이 됐고, 미러 패치와 sub-tree aware backfill로 1,611 필드를 고쳤다 [source: repo-docs | as-of: 2026-07-05]
- 행 매칭은 parent_row_no를 고려한 sub-tree aware ROW_NUMBER여야 한다(평면 매칭은 40% 오매칭) [source: repo-docs | as-of: 2026-07-05]
- 조건(Condition Settings)에는 CL/CH·Base Type, frame 5필드, Exclude Door Closer가 더해졌다(2026-08~11) [source: repo-git-log-part2 | as-of: 2026-11-11]
- 2026-12-09부터 취소된 BOM Creator를 같은 이름으로 Draft로 되돌리는 `back_to_draft` 버튼이 있다(이 문서로 만든 BOM이 있으면 막힘, Amend 권한 필요) [source: repo-git-log-part2 | as-of: 2026-12-09]
- 담당 세션은 [[session-pbm]]이다 [source: session-pbm | as-of: 2026-12-14]
- 다른 절: 개요·담당 · Override 구조 · hooks.py 연결 · door_frame CSV · Cancelled → Draft 되돌림 · 변경 이력 · bench update 손상과 복구 · Wave 이관 교훈 [source: session-pbm | as-of: 2026-12-14]

## 개요·담당
- [[session-pbm]]이 BOM Creator 영역을 맡는다 [source: session-pbm | as-of: 2026-12-14]
- BOM Creator로 만든 BOM은 [[doctype-project-billing-master]]의 전개([[bom-explosion]])에 쓰인다; BOM Creator로 BOM을 다시 만들어 옛 BOM 트리가 일괄 취소되면 PBM의 낡은 bom_no가 저장을 막던 문제를 PBM 쪽 resolve_active_bom(같은 아이템 최신 활성 BOM으로 교체)으로 고쳤다(2026-08-27) [source: repo-git-log-part1 | as-of: 2026-08-27]

## Override 구조 (BOM_CREATOR_POST_UPDATE_NOTES.md, 작성 2026-06-09, 최종 커밋 2026-07-05)
- BOM Creator 본체는 Clestra override(`apps/clestra_app/clestra_app/overrides/bom_creator/bom_creator.py`, 약 54KB, `bom_creator_item.py`)이고, upstream `erpnext/manufacturing/doctype/bom_creator/`는 순정(pristine)으로 둔다. [source: repo-docs | as-of: 2026-07-05]
- 등록: hooks.py `override_doctype_class`, `override_whitelisted_methods`(11개 함수), 폼 JS는 `public/js/bom_creator.js`(doctype_js). [source: repo-docs | as-of: 2026-07-05]
- Custom Field는 BOM Creator 80개 + BOM Creator Item 78개(`patches/add_bom_creator_custom_fields.py`), Property Setter는 BOM Creator 9개 + BOM Creator Item 1개(`patches/add_bom_creator_property_setters.py`)다. [source: repo-docs | as-of: 2026-07-05]
- 발행(publish) 대상 BOM/BOM Item Custom Field는 `patches/add_bom_custom_fields_mirror.py`가 BOM Creator·BOM Creator Item 정의를 미러링한다(BOM 66개, BOM Item 63개, patches.txt 등록, migrate마다 멱등 재실행). [source: repo-docs | as-of: 2026-07-05]
- 발행 흐름: `on_submit` → `enqueue_create_boms` → `create_boms`(약 484행)가 items를 idx 순서로 돌며 `production_item_wise_rm[(fg_item, fg_reference_id)]`를 만들고, 하위→루트(reverse_tree) 순서로 `create_bom`(약 563행)을 불러 BOM을 만든 뒤 save·submit한다. [source: repo-docs | as-of: 2026-07-05]
- `create_bom`은 BOM 부모에 `BOM_FIELDS`·`SIZE_FIELDS`·`BOM_DETAIL_FIELDS`를 행 값(없으면 BOM Creator 값)으로 복사하고, BOM Item에 `ALL_BOM_ITEM_FIELDS`(= BOM_ITEM_BASE + BOM_ITEM_QTY + SIZE_FIELDS + BOM_DETAIL_FIELDS)를 복사한다. 이 상수 목록에 없는 필드는 BOM에 저장되지 않는다. [source: repo-docs | as-of: 2026-07-05]
- `SIZE_FIELDS` = width, ch, pw, ph, leaf_width, leaf_height, ceiling_visible, base_visible_h, under_cut, open_width, open_height, panel_crh, panel_trh, abl_a, abl_b, depth. [source: repo-docs | as-of: 2026-07-05]
- `BOM_DETAIL_FIELDS`에는 door_open_type, door_set_type, door_frame, door_closer, handle_direct, hw_options, sub_contract, price_study, keeper·hinge 계열, leaf_* 계열, equal_leaf_w, auto_drop_seal, astragal, flush_bolt, app_country, print_hide, qty_custom/prefix/suffix, use_unit, show_qty_bracket, exclude_fields, for_pair_door 등이 있다. [source: repo-docs | as-of: 2026-07-05]
- `PARENT_ITEM_FIELDS` = product_section, product_keyword, door_open_type, door_set_type, color, print_hide, show_qty_bracket. [source: repo-docs | as-of: 2026-07-05]
- 발행 매칭 키: `BOM.bom_creator`(BOM Creator 이름) + `BOM.bom_creator_item`(발행한 fg 행 name, top-level은 ""). BOM Item 순번은 `ROW_NUMBER() OVER (PARTITION BY parent, parent_row_no, item_code ORDER BY idx)`와 같다(sub-tree aware). [source: repo-docs | as-of: 2026-07-05]
- parent_row_no를 무시한 평면 매칭은 BOM Creator Item 17,031행 중 6,721행(40%)을 다른 행과 잘못 매칭한다. [source: repo-docs | as-of: 2026-07-05]
- hooks.py doc_events "BOM Creator" `on_update`는 leaf_height/leaf_width 수식을 가진 item_code 레코드를 `sales_order_formula.on_bom_creator_update`로 upsert한다(발행과 무관, [[doctype-sales-order-formula]]). [source: repo-docs | as-of: 2026-07-05]

## hooks.py 연결 (repo-hooks, main 5e52238b)
- 2026-12-14 hooks.py에도 `override_doctype_class`로 BOM Creator → `clestra_app.overrides.bom_creator.bom_creator.BOMCreator`, BOM Creator Item → `...bom_creator_item.BOMCreatorItem`이 등록돼 있다(주석: 도어·리프·패널 도메인 로직 전체를 clestra_app으로 옮겨 ERPNext 소스를 upstream 원본으로 되돌릴 수 있게 함) [source: repo-hooks | as-of: 2026-12-14]
- `override_whitelisted_methods` 11개: get_children, add_item, add_sub_assembly, duplicate, delete_node, delete_node_origin, edit_qty, edit_conditions, edit_values, get_item_details, get_bom_details — upstream 함수는 Clestra 추가 인자(idx, qty_custom, qty_prefix/suffix, exclude_fields)를 모른다 [source: repo-hooks | as-of: 2026-12-14]
- `doctype_js` BOM Creator → `public/js/bom_creator.js`; doc_events BOM Creator `on_update` → `sales_order_formula.on_bom_creator_update`; 관련 패치 `add_bom_creator_custom_fields`, `add_bom_creator_property_setters`, `add_bom_custom_fields_mirror` [source: repo-hooks | as-of: 2026-12-14]

## door_frame CSV (Item 역전 계획, 2026-08-13)
- BOM / BOM Creator(Item)에는 door_frame Data CSV(도어 프레임 Item 코드 나열)가 있고 역전 전에는 pure 코드였다; D4 단계로 `{abbr}-pure`로 바꾸기로 결정했다(`patches/update_bom_door_frame_item_codes_260424.py::_rewrite_csv` 재사용, [[artifact-item-reversal-plan]], [[code-item-code]]) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 이 CSV의 런타임 소비자(비교에 쓰이는지, 표시용인지)가 확정되지 않아 BOM 리뷰어와 Formula 리뷰어 의견이 갈렸다; SOF leaf-dimension 경로는 이 CSV를 쓰지 않는다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 검증 쿼리: `door_frame REGEXP '(^|,)[[:space:]]*(KR|IN|TC|SPD)-'`로 prefixed 여부 확인(마이그 전 0행이 정상) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- `rebuild_from_bom_creator(purge_stale=True)`가 BOM Creator에서 SOF를 다시 만든다; auto_synced=0 수동 SOF는 purge 대상이 아니다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## Cancelled → Draft 되돌림
- 사용자 요청으로 BOM Creator 7건(KR-M1-KDV1835, KR-M1-KDV1850, KR-M1-KDV3550, KR-M1-KDV5050, KR-M1-KDV3535, KR-M1-KLS18, KR-M1-KLS35; 행 수 13·14·14·14·24·6·6)을 Cancelled에서 Draft로 되돌렸다; 같은 날 16:18~16:38에 한 사용자가 제출했다가 바로 취소한 문서들이었다 [source: session-project | as-of: 2026-12-08]
- Amend를 쓰면 `KR-M1-KDV1835-1`처럼 새 번호가 생기므로 같은 문서 번호를 그대로 Draft로 바꾸고 품목 행도 Draft로 바꿨다; 이 문서들로 만든 BOM이 없어 영향받는 문서는 없었다 [source: session-project | as-of: 2026-12-08]
- [[clea]] 이름으로 고치고 문서마다 "Cancelled에서 Draft로 되돌림" 댓글을 남겼으며, 되돌리기 전 내용을 백업했다; 이미 Completed인 `KR-M1-KLS35-B`는 손대지 않았다 [source: session-project | as-of: 2026-12-08]
- 버튼 이전 2026-12-09 사용자 요청 3건으로 PBM 세션이 취소된 BOM Creator 7건(KR-M1-SKAB-W, KR-M1-SKAB-D, KR-ALIGN-KDV3030, KR-ALIGN-KMEDV, KR-ALIGN-KABDV, KR-ALIGN-DV-CAP, KR-ALIGN-WC-A)을 Clea 이름으로 Draft로 되돌렸다 [source: session-pbm | as-of: 2026-12-09]
- 55b9f765: 취소 문서에 'Back to Draft' 버튼 — Amend는 이름이 -1로 바뀌므로 취소한 BOM Creator를 같은 이름 그대로 Draft로 되돌린다(12-09 세용님([[seyong]]) 요청); Amend 권한이 있을 때만 보이고, 이 문서로 만든 BOM이 있으면 막으며, 'Cancelled → Draft' 기록을 남긴다 [source: repo-git-log-part2 | as-of: 2026-12-09] [source: session-pbm | as-of: 2026-12-09]
- 2026-12-09 PBM 세션이 `back_to_draft` 기능을 넣었다(commit 55b9f765): 취소된 BOM Creator 상단 "Back to Draft / Draft로 되돌리기" 버튼으로 부모 docstatus 0 + status Draft, BOM Creator Item 행 docstatus 0, 기록 댓글; 이 문서로 만든 BOM이 있으면 막고 Amend 권한이 필요하다 [source: session-project | as-of: 2026-12-09]
- 9c1a24ec: 버튼 라벨은 두 언어를 함께 쓰지 않고 회사 국가가 Korea인 사용자에게 'Draft로 되돌리기', 그 외에는 'Back to Draft'(clestra.t, 세용님) [source: repo-git-log-part2 | as-of: 2026-12-09] [source: session-pbm | as-of: 2026-12-09]
- `back_to_draft`(overrides/bom_creator/bom_creator.py, whitelist) 막는 문구: 취소 문서가 아니면 "Only a cancelled BOM Creator can go back to Draft.", 이 문서로 만든 BOM이 있으면 "BOMs were created from this BOM Creator, so it cannot go back to Draft."(영어로만 나옴); 권한은 `check_permission("amend")` [source: session-pbm | as-of: 2026-12-09]
- 버튼은 Manufacturing User·Manufacturing Manager에게 보이고 KC Auditor([[role-kc-auditor]])에게는 안 보인다; 시험: 취소·BOM 없음 → Draft, 취소·BOM 있음(예: AT-ALAGDA40T) → 막힘, 제출 문서 → 막힘, Amend 권한 없는 사용자 → 막힘(KC Auditor는 PermissionError) [source: session-pbm | as-of: 2026-12-09]
- 9c1a24ec는 화면 코드만 바뀌어 웹 재시작 없이 BOM Creator 캐시만 비웠고, 이미 열어 둔 BOM Creator 화면은 새로고침해야 버튼이 보인다 [source: session-pbm | as-of: 2026-12-09]
- ca64e8f0: Draft 버튼이 실제로 동작하도록 이름(dt/dn)으로 호출(frm.call은 취소 문서 전체를 보내 'Cannot edit cancelled document'로 막혔다), 새 문서 하위 행 `fg_reference_id`를 바로잡는 코드를 on_insert에서 after_insert로 옮김(Frappe는 after_insert만 부른다; 처음 저장 후 바로 제출하면 BOM 생성이 KeyError로 실패했다, KR-M1-KSVO1850) (FB-00358) [source: repo-git-log-part2 | as-of: 2026-12-09]
- FB-00358 조사에서 `fg_reference_id`가 임시 값으로 남은 최근 문서는 KR-M1-KSVO1850 하나였고, 2025년의 취소 문서 "Sample of MP-FSDU-C26-B"도 같은 상태였지만 그대로 두었다 [source: session-pbm | as-of: 2026-12-09]

## 변경 이력
- 2026-04-15 ERPNext BOM/BOM Creator/Item 보강이 Quotation Master 개편 커밋에 포함됐다 [source: repo-git-log-part1 | as-of: 2026-04-15]
- 2026-04-20 BOM Creator 아이템을 indent 레벨에 따라 들여써 표시하게 했다 [source: repo-git-log-part1 | as-of: 2026-04-20]
- 2026-05-13 `7a978b56` Wave Phase A+B+C: ERPNext 코어 안의 Clestra BOM Creator 포크를 clestra_app으로 옮겼다 — Phase A Custom Field 158개(`add_bom_creator_custom_fields`), Phase B .py override, Phase C .js override; ERPNext 쪽 파일은 upstream v15.29.0으로 복원 [source: repo-git-log-part1 | as-of: 2026-05-13]
- Phase A 중 BOM Creator 자체 필드 80개: 치수(width/ch/pw/ph/depth/leaf_*/abl_*), 하드웨어(hinge*/keeper*/key_cylinder/door_closer/astragal/flush_bolt/fix_screw_cap/tape_seal_color), 유리(glass_a/b) 등 [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-05-14 Wave 8에서 BOM Creator/Quick Entry 수정과 Property Setter 패치(`add_bom_creator_property_setters`)를 추가했다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- Wave 7 중복 다이얼로그 수정으로 clestra_app/public/js/bom_creator.js가 파일 첫머리에서 `frappe.ui.form.handlers["BOM Creator"] = {}`로 upstream 핸들러 체이닝을 끊는데, 이것이 bom_creator_indent.js의 refresh 핸들러까지 지워 items 그리드 들여쓰기 접두어가 사라졌고 2026-05-14 고쳤다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-07-05 bench update 뒤 BOM Creator 점검 메모(BOM_CREATOR_POST_UPDATE_NOTES.md)를 남겼다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-08-13 BOM Configurator: Conditions/Values 다이얼로그를 열기 전 해당 행을 DB에서 새로 읽어 병합한다 — Duplicate(Include Conditions) 직후 낡은 노드 데이터 때문에 복제 값이 빈 것처럼 보였다(복제 저장 자체는 정상) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 그 fresh 조회에서 `frappe.db.get_list`에 parent 대신 parent_doctype을 넘기도록 고쳤다(TypeError) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 BOM 트리 노드 툴바 버튼을 상시 표시하고 배경·테두리를 항상 그렸다(~2026-08-24까지) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-21 equal_leaf_w(Check) 필드가 BOM Creator Item에도 있다 [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-24 위 툴바 상시 표시를 되돌려 코어 기본(클릭한 노드만)으로 복귀했다 — bom_conditions 버튼 요청을 트리 툴바로 오해해 넣은 것이었고 실제 대상(PBM 그리드 Details 버튼 상시 표시)은 따로 구현됐다 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-24 Condition Settings(Panel 섹션 Glass B 아래)에 CL/CH Type·Base Type Link(Selection Library) 필드와 조건 pill 라벨(CL/CH, Base)을 추가했다; BOM Creator Item은 Custom Field, BOM Item은 코어 JSON DocField로 연계하고 get_children/BOM 변환/duplicate/PBM 매칭 전 경로에 반영; 루트 노드 Conditions 저장 후 pill 미갱신도 고쳤다 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-25 BOM Creator Item 조회를 doc.company 단일 필터로 통일했다(items 그리드 item_code/fg_item set_query에 company 필터 신설; India→Korea+India, Gumi→Korea 확대 조회 특례 폐지, Gumi BOM Creator 문서 0건 확인) [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-25 New BOM Creator 다이얼로그: Company 필드 편집 허용(기본값 User.company), Company 변경 시 Currency를 Company.default_currency로 자동 갱신 [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-25 Multi-level BOM Creator 다이얼로그: Item Code 선택 시 Name에 같은 값을 자동 입력하고 이미 있으면 -01, -02… 순번으로 유일화 [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-25 BOM Tree Add Item에 'Search All Companies' 체크박스: 체크하면 회사 필터를 풀고 전 회사 카탈로그를 검색한다(기본은 doc.company) [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-09-07 `95189c7e` BOM Creator 리스트뷰 컬럼을 개인 List Settings와 무관하게 ID/Status/Item Name/Company로 강제한다(setup_columns 래핑 + before_render 재적용, PBM 리스트와 같은 패턴) [source: repo-git-log-part1 | as-of: 2026-09-07]
- 2026-09-14 `e465b69f` frame 속성 조건 필드 5종(FRAME_MATCH_FIELDS: frame_code/transom/door_leaf_thk/frame_hinge_type/product_type)을 BOM 행 조건으로 쓸 수 있게 BOM Item(코어 JSON DocField)·BOM Creator Item(Custom Field)에 추가하고, BC→BOM 복사 체인 BOM_DETAIL_FIELDS와 PBM matches_bom_details에 넣었다; Condition Settings 다이얼로그 Door Unit에 5필드(CSV 다중값)와 트리 조건 pill 라벨 추가; door_set_type/door_open_type은 기존 SO행 매칭 유지 [source: repo-git-log-part1 | as-of: 2026-09-14]
- 2026-09-15 `68949a40` Condition Settings frame 5필드 입력 UX: Transom·Frame Hinge Type은 Item 필드 옵션과 같은 Select, Product Type은 Link, Frame Code·Door Leaf Thk는 Glass A와 같은 Awesomplete pill 다중 선택(door_leaf_thk 옵션은 Product Thickness type=Leaf 조회); `01f22026` 다이얼로그를 다시 열 때 저장값 pill이 비어 보이던 문제(df.default 폴백) 수정 [source: repo-git-log-part1 | as-of: 2026-09-15]
- 146b5a9a: BOM Creator Values 다이얼로그에서 값을 지우고 Save해도 클리어가 서버에 도달하지 않던 문제 수정 — 값 필드 17종을 명시해 빈 값("")도 전송(KR-MP-AL-70FGDA-02 #26 제보) [source: repo-git-log-part2 | as-of: 2026-09-18]
- e242e2cb: Use Billing Color 체크를 BOM Creator Values 다이얼로그(VALUE_FIELDS)에서 빼고 Item 마스터(`use_billing_color`)로 이관 [source: repo-git-log-part2 | as-of: 2026-10-22]
- f592e708: Condition Settings 다이얼로그 Door Closer 아래 "Exclude Door Closer"(`exclude_door_closer`) 체크 추가 — 기존 exclude_fields 체계(`{door_closer: 1}`)를 그대로 타서 저장·트리 pill(빨간 X)·BOM 복사·PBM 배제 판정이 기존 경로 [source: repo-git-log-part2 | as-of: 2026-11-11]
- b7e42d33: 같은 아이템 그룹 안의 같은 아이템 행에 자식을 달면 저장 시 행 번호와 함께 막는다 — 제출 후 백그라운드에서 BOMRecursionError로 Failed 되던 것(MP-ALDGAGDA40T-TC-02) [source: repo-git-log-part2 | as-of: 2026-11-12]

## bench update 손상과 복구 (2026-06)
- bench update v15.33→v15.110(2026-06-08) 뒤 "BOM Creator가 BOM을 잘못 저장한다"는 보고가 있었다: 2026-06-01 15:30 이후 발행 BOM에서 leaf_width·leaf_height·door_frame 등 커스텀 필드가 NULL, PBM Get BOM Items에서 LH/RH 자식이 잘못 나오고 같은 item_code(예: KR-MP-AL-70FGDA)마다 자식 수가 달랐다. [source: repo-docs | as-of: 2026-07-05]
- 원인: update가 `tabCustom Field`의 BOM/BOM Item 항목을 0건으로 지워(DB 컬럼은 남음) `bom.set("leaf_width", …)`가 조용히 버려졌다. 복구는 `add_bom_custom_fields_mirror` 패치다. [source: repo-docs | as-of: 2026-07-05]
- 데이터 복구 시행착오: 1차 item_code만으로 JOIN(같은 item_code 다중 행에 같은 값 복사, BEAD25/GASKET 오류) → 2차 parent+item_code ROW_NUMBER(LH/RH sub-BOM 자식 오매칭) → 3차 sub-tree aware ROW_NUMBER(PARTITION BY parent, COALESCE(parent_row_no,''), item_code)로 67개 필드 정정. 임시 스크립트는 모두 지웠다. [source: repo-docs | as-of: 2026-07-05]
- 2026-06-02 추가 진단: 격리 시뮬레이션(save 후 rollback)으로 현재 override 발행 흐름은 정상이고, 사용자 사례(예: `B-CL-353-SEAL-001` BI leaf_width에 부모 값)는 2025-12-03~2026-06-08 bench update 시점에 발행된 BOM의 과거 데이터 손상으로 결론 냈다. [source: repo-docs | as-of: 2026-07-05]
- 2026-06-02 정정: 전체 BOM 3,094개 중 336개 BOM(730 BOM Item 행, 1,611 필드)이 BOM Creator와 불일치했고, sub-tree aware backfill(size_fields·detail_fields 전체)로 1,611 필드를 정정했다. [source: repo-docs | as-of: 2026-07-05]
- 메타 무결성 기대값: Custom Field BOM ≥ 66, BOM Item ≥ 63, BOM Creator ≥ 80, BOM Creator Item ≥ 78. 부족하면 add_bom_creator_custom_fields, add_bom_creator_property_setters, add_bom_custom_fields_mirror 패치를 다시 돌린다. [source: repo-docs | as-of: 2026-07-05]
- 다시 불일치가 나면 진단 순서: 증상 확정(BOM Creator 이름·발행 시각) → BOM Creator Item vs BOM/BOM Item SQL 비교 → create_boms/create_bom 로깅 → Custom Field 수 확인 → override 컨트롤러 활성 확인(`clestra_app.overrides.bom_creator.bom_creator`) → upstream 대비 diff. [source: repo-docs | as-of: 2026-07-05]

## BOM Creator Wave(2026-05-13) 이관 교훈 (UPSTREAM_DRIFT.md)
- 이관 코드 자체는 정상 데이터에서 맞게 돌았고, 뒤따른 수정 연쇄의 원인 비율은 drift 경계 상태 결합 약 45%, 테스트 중 스스로 만든 데이터 손상 약 25%, 그 수정 중 들어간 2차 버그 약 20%, 통합 중 나온 UX 요구 약 10%였다. [source: repo-docs | as-of: 2026-07-05]
- drift 경계: 번들이 서버 변경 RPC 뒤마다 `_bom_reload_tree()` → `tree.load_children(root, true)`를 부르고, Clestra판 `render_children_of_all_nodes`가 `root.$ul.empty()` 뒤 최상위 노드를 다시 만들며 조건 pill이 사라졌다. 그래서 clestra_app에서 `tree.load_children`을 monkey-patch해 BOMConfigurator 전체를 다시 만들고 펼친 노드를 복원한다. [source: repo-docs | as-of: 2026-07-05]
- 데이터 손상: 삭제 재귀의 `get_children`이 `parent_row_no = "None"` 문자열로 걸러 손자 행이 남아 고아(`fg_reference_id=NULL`)가 됐고, 이후 "At row N: set Parent Row No for item …" 오류가 났다. `reorder_items_hierarchically`에 고아를 최상위로 올리고 `fg_item`을 정규화하는 자가 복구를 넣었다. [source: repo-docs | as-of: 2026-07-05]
- 2차 버그: `add_item`/`add_sub_assembly`를 `save → reorder → save`에서 `reorder → save`로 바꾸자, Frappe `set_new_name`이 첫 save 때에만 새 자식 행 name을 주기 때문에 `renumber_and_update_parent_links`가 name 없는 새 행의 parent_row_no를 비웠다. name이 없으면 `fg_reference_id`로 대체하도록 다시 고쳤다. `save → reorder → save` 순서는 지켜야 하는 순서다. [source: repo-docs | as-of: 2026-07-05]
- Wave 7에서 BOM Creator의 DB에만 있던 Property Setter(필드 9개 + doctype 1개)가 이관 뒤 검증에서야 드러났다. [source: repo-docs | as-of: 2026-07-05]
