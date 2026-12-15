---
name: artifact-item-reversal-plan
description: 아티팩트 「item_reversal_plan.md」(2026-08-13). Item의 item_code를 name({abbr}-{pure_code})과 같게 만드는 역전 마이그레이션 실행 계획(검토용)으로, 같은 날 실행된 Item 코드 체계 전환의 설계·위험·검증 기준
aliases: ["item_reversal_plan.md", "Item item_code := name 역전 마이그레이션", "Item 역전 마이그레이션 실행 플랜", "item reversal plan", "prefix 전면 통일"]
metadata:
  type: document
---
## Current picture
- 문서는 2026-08-13 쓴 검토용 실행 계획이며 머리말 상태는 "검토용 · 미실행"(백업 확인 → 3개 GO 게이트 뒤 실행)이다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 목표 불변식: 모든 Item에 대해 `Item.item_code == Item.name == {company_abbr}-{pure_code}`, 최종 게이트 `item_code != name` 건수 0 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 확정 전략: "prefix 전면 통일 — item_code = name = {abbr}-{pure_code}, resolver passthrough" [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 계획 규모: blanket SQL 13,682(clean 13,360 + collider 322), rename 376, 코드 변경 14, 데이터 7단계, 롤백 = 전체 복원 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 실행: 같은 날 01:55 UTC 커밋 `15e3451f`가 Item 14,074건 전량 item_code := name(rename 489건 + blanket flip 13,682건)을 적용했다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 계획과 실행의 차이: rename은 계획 376건, 커밋 489건이며, §6 검증 게이트 결과는 커밋 기록에 없다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 핵심 경고: `_resolve_item_code` passthrough·D1·item_code flip은 한 윈도우에서 해야 한다(중간 갭에는 leaf 치수·색이 None) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 문서 안 불일치(CONFLICT): VERIFY ①(D4)·②(drawing_annotation)는 머리말에서 YES 확정, 본문 끝 줄에서는 여전히 미확정이다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 실행 이후 상태는 [[code-item-code]] 변경 이력을 본다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 다른 절: 목적·대상·날짜, 결정 확정, 목표 불변식과 규모, 1 Hook 처리, 2 Resolver 전환, 3 데이터 마이그레이션 순서, 5 코드 변경 목록, 6 검증, 7 롤백·8 실행 순서, 실행 결과(커밋 기록) [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 목적·대상·날짜
- [[doctype-item]]의 item_code를 name과 같은 `{company_abbr}-{pure_code}`로 바꾸는 역전 마이그레이션의 실행 계획서다; 마지막 수정 2026-08-13 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 문서 상태 표기: "검토용 · 미실행" — 백업 확인 → 3개 GO 게이트를 거쳐야만 실행된다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 계획은 여러 리뷰어(BOM, item-naming, item-price, formula, PBM)가 확인(CONFIRMED)한 위험 지점을 반영해 쓰였다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 이 문서 자체는 실행 결과를 담지 않는다; 실행 이후 상태는 [[code-item-code]]의 변경 이력을 본다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 결정 확정 (2026-08-13)
- 전략: "prefix 전면 통일 — item_code = name = {abbr}-{pure_code}, resolver passthrough" [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- CONFLICT: <VERIFY> ① door_frame CSV → prefixed 마이그(D4) 실행: YES [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- CONFLICT: <VERIFY> ② drawing_annotation cross-company 템플릿 재사용 유지: YES(필터 수정) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 백업 `20260813_090002-eclestra-database.sql.gz` 무결성 OK, 실행 직전 fresh 백업 1회 추가 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 채택 이유: PBM·Formula 두 서브시스템이 prefixed 리터럴을 요구하고, 그래야 현재 깨져 있는 sub_contract SO 경로가 고쳐진다; BOM 리뷰어의 "FL을 pure로 유지" 가정은 채택하지 않았다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 목표 불변식과 규모
- 불변식: 모든 Item에 대해 `Item.item_code == Item.name == {company_abbr}-{pure_code}`; 최종 게이트 `SELECT COUNT(*) FROM tabItem WHERE item_code != name` MUST = 0 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 라이브 실측: clean(name = {abbr}-{item_code}) 13,360건은 rename 없이 item_code := name(raw SQL) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- irregular 698건 중 non-collider 376건(target 미존재)은 rename_doc로 이름 변경 + Link 캐스케이드, collider 322건(target을 이미 다른 별개 Item이 소유; item_code가 다른 Item name을 가리키는 drift)은 rename 금지하고 item_code := name [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 규모 요약: blanket SQL 13,682(clean 13,360 + collider 322), rename 376, 코드 변경 14, 데이터 7단계, 롤백 = 전체 복원 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 1. Hook 처리 (데이터 이전보다 먼저 배포)
- `utils/item_rename.py::autoname`: name만 prefixed로 두던 것을 `doc.name = doc.item_code = target`으로 둘 다 설정; `expected_name`의 double-prefix 가드(TC-16 류)를 그대로 쓴다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- `after_rename_item`의 `{abbr}-` strip/복원 블록 삭제: 이 블록이 core item.py의 `item_code=new_name`을 매 rename마다 pure로 되돌려 376건의 불변식을 조용히 깨던 원흉이다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- `tabItem Price SET item_code_display` UPDATE 블록 삭제(필드 자체 제거 예정, rename 중 pure 코드로 재오염) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- Formula Library([[doctype-formula-library]]) / Condition Formula Detail([[doctype-condition-formula-detail]]) 리터럴 전파 재작성: old_item_code 스냅샷 기준, raw REPLACE() 금지, quote-anchored 정규식 `(door_frame|leaf_item_code|sub_contract)\s*[=!]=\s*["']literal["']`만 치환(FLM-ETC ⊂ FLM-ETCH substring 오치환과 double-prefix 방지), `if frappe.flags.in_migrate: return` 가드 추가 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- autoname Property Setter 두 개는 `expression:` 유지(되돌리지 말 것): `field:item_code`로 바꾸면 `_sync_autoname_field`가 validate 단계에서 name을 item_code로 복사해 edit-item_code→rename 흐름이 죽는다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 데이터 마이그레이션은 hook 우회: clean/collider 업데이트를 doc.save()로 하면 on_update가 rename_on_item_code_change를 깨워 자기참조 캐스케이드 사고가 나므로 raw SQL만 쓴다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 2. Resolver 전환 (같은 릴리스)
- `sales_order_formula.py::_resolve_item_code` → passthrough(DB read·abbr-strip·cache 삭제); 이후 door_frame/leaf_item_code 변수는 prefixed Item.name [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- `project_billing_master.py::resolve_item_code_from_name`은 동작 변경 없음(이미 prefixed item_code 반환), 주석만 "canonical basis = Item.name = prefixed"로; abbr-strip 재도입 금지 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 3. 데이터 마이그레이션 순서 (단일 patch, in_migrate, 순서가 load-bearing)
- (a) 376 non-collider rename 먼저: `expected_name` 기반 분류(naive CONCAT 금지), `rename_doc(..., force=True, merge=False)`; core가 모든 Link(Item) 컬럼(BOM, BOM Item, BOM Creator, QBOM*, Sales Order Formula.item_code, Sales Order Item, Item Price 등)을 캐스케이드 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- (b) PBM CSV 마이그레이션(rename 후·flip 전, 하드 게이트): `tabProject Billing Master Item`의 hw_options / sub_contract / price_study 콤마 CSV pure 토큰을 최종 canonical `{abbr}-{pure}`로 결정론적 매핑, company 판별 get_item_company(Taicang Factory else Clestra Korea), miss 시 KeyError 없이 pass-through, `set_value(update_modified=False)` [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 잠긴·승인된 PBM([[doctype-project-billing-master]])은 재저장으로 스스로 고쳐지지 않으므로 legacy PBM CSV를 이 윈도우에서 모두 바꿔야 한다; flip 뒤에는 pure 토큰↔company 판별 소스가 사라진다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- door_frame/leaf_item_code/leaf_b_item_code(Link=Item)와 keeper/hinge/astragal/flush_bolt/auto_drop_seal/door_closer/key_cylinder(Link=Selection Library, [[doctype-selection-library]])는 PBM CSV 마이그 대상이 아니다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- (c) blanket flip: `UPDATE tabItem SET item_code = name WHERE item_code != name`(13,682행); 라이브 검증 NULL company_abbr 0, company_abbr≠Company.abbr 0, company 없는 Item 0 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- (d) D1: Formula Library / Condition Formula Detail 리터럴 pure→prefixed(quote 정규식, astragal 제외, raw SQL); 범위 door_frame = FL.formula 72행 + CFD, sub_contract = FL.formula 1 + CFD 1(둘 다 Clestra Korea) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- (e) D4(조건부): BOM/BOM Creator([[doctype-bom-creator]])의 door_frame Data CSV pure→prefixed(`patches/update_bom_door_frame_item_codes_260424.py::_rewrite_csv` 재사용) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- (f) D2: is_conditional=1 [[doctype-product-color]] 15건 재저장(generate_formula_from_rules 재생성) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- (g) D3: [[doctype-sales-order-formula]] 34개 전부 재저장, name != item_code인 SOF는 rename_doc로 docname 정합(SOF autoname=field:item_code라 캐스케이드가 docname을 따라가지 않음), 이후 `rebuild_from_bom_creator(purge_stale=True)` [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 5. 코드 변경 목록 (요약)
- `overrides/item_price.py` 삭제 + hooks.py([[clestra-app]]) Item Price override 줄 삭제; `overrides/importer_patch.py` 삭제(영향: 모든 Data Import의 Item-link 검증이 stock name-only로 복귀) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- Item Price([[doctype-item-price]]) 목록 보기: `setup_item_price_list_view_settings.py` FIELDS[0]을 item_code로, `public/js/item_price_list.js` WIDTHS 키 item_code_display → item_code(누락 시 130px 고정폭 상실·Item Type 잘림 회귀, 2026-08-04 'Sub Contra'/Rate 소실 사례) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- patches.txt 65·67행(add/reapply_item_price_item_code_display) 삭제와 패치 파일 삭제는 같은 커밋이어야 한다(아니면 새 사이트 migrate에서 ModuleNotFoundError) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 새 patch: List View Settings 재푸시, Custom Field Item Price.item_code_display 삭제(DB 컬럼은 자동 drop 안 됨, 무해) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- `drawing_annotation.py`([[doctype-drawing-annotation]]) cross-company 템플릿 재사용을 살리려면 `item_code={pure}` 필터 → `name LIKE '%-{suffix}'` [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 변경 없음: item_hooks.py(sync_product_section/sync_detail_spec/propagate_item_type_to_item_price), item_door_attrs, codification.py, oc_item_image.py, finished_items_utils.py, BOM/BOM Creator/QBOM 컨트롤러 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 6. 검증
- 6.1 `item_code != name` 건수 0(하드 게이트); 6.2 BOM Item, BOM Creator Item(fg_item 포함), Sales Order Item, Item Price, BOM의 orphan Link 0; 6.3 SOF `name != item_code` 0; 6.4 D4 실행 시 door_frame CSV 잔여 pure 토큰 0 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 스팟체크: legacy PBM 토큰이 모두 Item으로 존재, FL 리터럴이 `{abbr}-`로 시작(astragal은 prefix 없음), 샘플 SO leaf height/width 계산 유지 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 7. 롤백·8. 실행 순서
- 롤백은 부분 역연산이 아니라 전체 복원: 코드 revert + `bench --site eclestra --force restore <백업>` + migrate + restart; 복원 뒤 `item_code!=name` 건수가 마이그 전 값(≈13,682)인지 확인, migrate 전 DB↔JSON diff 확인, 이후 ensure_custom_permissions 재실행 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 순서: GO #1(백업 확인) → 코드 변경 전량 한 커밋 → GO #2(diff 리뷰 + VERIFY 결정) → `bench migrate`(376 rename → PBM CSV → flip → D1 → D4 → D2 → D3 → Custom Field 삭제/FIELDS 재푸시) → `bench restart` → GO #3(§6 검증) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 핵심 경고: `_resolve_item_code` passthrough·D1·item_code flip은 한 윈도우에서 해야 한다(중간 갭에는 leaf 치수·색이 모두 None) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- collider 322건은 rename 대상에서 빼 blanket SQL로 흡수한다(force-merge 금지 — 별개 제품을 파괴함); 잔여 collider가 진짜 중복이면 조용히 skip하지 말고 명시적 merge 결정으로 처리한다(skip은 item_code != name을 남겨 목표 실패) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- Custom Field `item_code_display` 삭제는 fixtures로 재생성되지 않는다(fixtures 미구성, 확인됨) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- CONFLICT: 문서 머리말은 VERIFY ①(D4)·②(drawing_annotation)를 2026-08-13 "YES"로 확정했다고 적지만, 본문 끝 줄은 두 항목을 여전히 "미확정(<VERIFY>)"으로 남겨 두었다(문서 안 불일치) [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 실행 결과 (커밋 기록, 해결 단계 보충)
- (해결 단계 보충) 계획은 같은 날 실행됐다: 2026-08-13 01:55 UTC 커밋 `15e3451f`가 Item 14,074건 전량 item_code := name(rename 489건 cascade + blanket flip 13,682건)을 적용했고 참조 재정합(PBM CSV, Formula·CFD 리터럴, BOM door_frame)은 라이브 데이터에 1회성으로 적용했다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 같은 커밋이 `overrides/importer_patch.py`·`overrides/item_price.py`와 Item Price `item_code_display` 필드·패치를 지우고, `_resolve_item_code`를 passthrough로 바꾸고, CFD condition/result_formula를 Data→Small Text로 바꿨다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 커밋의 rename 건수(489)는 계획서의 rename 376건과 다르다; §6 검증 게이트(item_code != name = 0, orphan 0, SOF drift 0)의 실행 결과는 커밋 기록에 없다 [source: repo-git-log-part1 | as-of: 2026-08-13]
