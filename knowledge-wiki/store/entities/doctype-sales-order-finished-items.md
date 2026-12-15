---
name: doctype-sales-order-finished-items
description: Sales Order Finished Items. Clestra Sales Order의 finished_items 자식 표로, Door·Leaf·Panel·Option 등 완제품 행 트리와 치수·VP·금액 계산의 단위이며 PBM BOM 전개의 입력이다
aliases: ["Sales Order Finished Items", "finished_items", "SO finished_items", "FG 행", "tabSales Order Finished Items"]
metadata:
  type: doctype
---
## Current picture
- Sales Order Finished Items는 [[doctype-clestra-sales-order]]의 `finished_items`("Order Details") 자식 표(84필드)이며, Door/Panel 최상위 아래 Leaf·Option·Sub Contract·Price Study 부속 행이 붙는 완제품 행 트리다 [source: repo-doctypes | as-of: 2026-12-14] [source: repo-git-log-part2 | as-of: 2026-09-17]
- 계층은 `fg_reference_id`(부모 행 이름)로 잇고 `parent_row_no`(부모 idx)는 예전 복구 수단이며, indent_level은 2026-08-09부터 트리 깊이에서 파생된다 [source: repo-git-log-part2 | as-of: 2026-09-17] [source: repo-git-log-part1 | as-of: 2026-08-09]
- OSP 규칙: Option·Sub Contract는 항상 말단, 최상위 Price Study는 컨테이너가 될 수 있고, 2026-09-17부터 Leaf 밑 서브아이템은 자식을 받지 않는다 [source: repo-git-log-part1 | as-of: 2026-08-12] [source: repo-git-log-part2 | as-of: 2026-09-17]
- OSP 치수·금액은 Item.stock_uom 기준(LM은 width, M2는 width·height 상속)이고, EA는 2026-09-09부터 치수를 곱하지 않고 개당 금액이다 [source: repo-git-log-part1 | as-of: 2026-08-14] [source: repo-git-log-part1 | as-of: 2026-09-09]
- 정밀도: lm·square_m 3자리, vp·unit_price·price_amount 2자리(2026-09-17부터; 그 전 1자리라 소수 둘째자리 요율이 반올림됐다) [source: repo-git-log-part2 | as-of: 2026-09-17]
- Leaf 높이·폭 공식은 [[doctype-sales-order-formula]], BOM 전개는 [[doctype-project-billing-master]]가 맡고, 행 값(예 Equal W)이 PBM Leaf 행으로 그대로 복사된다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14] [source: session-pbm | as-of: 2026-12-14]
- 한국 SO의 zone_name은 공간이 아니라 발주 차수(예 선제작2차-R2)다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 간소화 신형 [[doctype-sales-order-finished-items-new]](34필드)은 2026-12-14 repo에서 부모 표가 없다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 노드의 다른 절: DocType 정의 · 주요 필드 · 행 계층과 OSP 규칙 · 변경 이력 · Equal W와 PBM [source: repo-doctypes | as-of: 2026-12-14]

## DocType 정의 (repo 기준)
- `Sales Order Finished Items`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 자식 테이블(istable) DocType이고 필드는 84개다; 부모는 [[doctype-clestra-sales-order]](`finished_items`, 라벨 "Order Details") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code`, `leaf_item_code`, `leaf_b_item_code`, `fg_item`("Finished Goods Item"); [[doctype-product-type]]: `product_type`; [[doctype-project]]: `project`; [[doctype-door-hardware-spec]]: `door_hw_spec`; [[doctype-uom]]: `stock_uom` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-selection-library]]: keeper("Keeper Side"), hinge("Hinge Side"), handle_direct, leaf_b_act_status, clch_type, base_type, glass_type [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-thickness]]: leaf_thk, leaf_glass_a/b, leaf_b_thk, leaf_b_glass_a/b, glass_a/b("Outer"/"Inner"), keeper_glass_a/b, hinge_glass_a/b [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: color_clch, color_transom, color_base, color_frame, color_panel, color_leaf, color_junction, color_lipseal, color [source: repo-doctypes | as-of: 2026-12-14]
- Select: item_type(Door / Leaf / Panel / Option / Price Study / Sub Contract), finish(Paint / Anodized / Wood Film / Others), calc_price_unit(EA / M2), astragal(Y / N) [source: repo-doctypes | as-of: 2026-12-14]
- 치수 필드: width, height, ch, ph, under_cut, ceiling_visible, base_visible_h, abl_a, abl_b, depth, panel_crh, panel_trh, leaf A/B height·width, leaf_open_w/h, fix_leaf_w, equal_leaf_w, dim_override [source: repo-doctypes | as-of: 2026-12-14]
- 가격·수량 필드: planned_qty("Qty"), lm, square_m, unit_price, vp, vp_amount, price_amount, use_vp, manufacturer_dc("Manufacturer Discount") [source: repo-doctypes | as-of: 2026-12-14]
- 계층·기타 필드: zone_name, zone_index, indent_level, parent_row_no, fg_reference_id, item_name, leaf_act_status, hw_options("Door Options"), price_study, sub_contract, remark, note, print_attachment, print_caption [source: repo-doctypes | as-of: 2026-12-14]
- 간소화 신형 [[doctype-sales-order-finished-items-new]](34필드)은 이 자료의 커스텀 DocType 중 부모가 없다 [source: repo-doctypes | as-of: 2026-12-14]

## 주요 필드 (도면 자동화 분석 기준)
- 필드: zone_name, item_type(Door/Leaf/Panel/Option), item_code, width, height, ch, ph, planned_qty, 색상 8종(color_*), door_hw_spec, 힌지·키퍼 방향(hinge, keeper), 리프 치수(leaf_height 등), handle_direct, under_cut, 유리 A/B. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- Design Request Finished Items도 거의 같은 필드라 SO의 "Get Items from Design Request" 버튼으로 옮겨지고, 높이·폭 공식은 [[doctype-sales-order-formula]], BOM 전개는 [[doctype-project-billing-master]]가 맡는다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 한국 SO의 zone_name은 공간이 아니라 발주 차수(예: 선제작2차-R2, PC add)다([[preproduction-request]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 행 계층과 OSP 규칙
- `fg_reference_id`는 부모 행을 '행 이름'으로 가리키고, 예전 복구 수단 `parent_row_no`는 부모 idx다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- 행 계층: Door/Panel(최상위) 아래 Leaf·Option·Sub Contract·Price Study 부속 행이 붙고, 2026-09-17부터 Leaf 밑 서브아이템은 자식을 받지 않는다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- OSP(Option/Sub Contract/Price Study) 규칙(2026-08-12): Option·Sub Contract는 항상 말단이고, Price Study는 최상위(indent 0) 메인 아이템이면 컨테이너가 되어 서브아이템을 받는다; 라이브에는 indent 0 OSP가 Price Study 7, Sub Contract 26, Option 1건 있었다 [source: repo-git-log-part1 | as-of: 2026-08-12]

## 변경 이력
- 2026-03-11 sales_order_finished_items에 VP 금액·총계 계산이 들어갔다 [source: repo-git-log-part1 | as-of: 2026-03-11]
- 2026-04-10 새 doctype `SalesOrderFinishedItemsNew`([[doctype-sales-order-finished-items-new]])를 만들어 판매 주문 완제품 행을 관리하게 했다 [source: repo-git-log-part1 | as-of: 2026-04-10]
- 2026-07-06 CSO 복제 시 자식 fg_reference_id에 임시 이름이 남던 문제를 parent_row_no 기반 resync로 보정했다 [source: repo-git-log-part1 | as-of: 2026-07-06]
- 2026-08-09 계층 리팩터: indent_level을 트리 깊이(fg_reference_id 부모 사슬)에서 파생하게 했다(롤백 기준점 커밋 f9eea9bd 직후, apps/clestra_app 커밋 730254d·6dcb0af) [source: repo-git-log-part1 | as-of: 2026-08-09]
- 2026-08-12 형제 정렬: 부모 직속 OSP를 Leaf 같은 컨테이너보다 앞에 둔다(서버 `reorder_items_hierarchically`, 화면 `_reorder_finished_items_dfs`) [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-14 OSP 치수 산정이 Item.stock_uom 기준이 됐다(LM: width 상속, M2: width·height 상속; 그 외 dimension_rule 폴백 — EA의 dimension_rule 폴백은 ~2026-09-09까지) [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 드래그로 부모 행을 옮기면 후손이 함께 이동한다(`_fi_pull_descendants_after`, `_fi_sync_dom_order`) [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-09-09 stock_uom=EA인 OSP 자식 행은 치수를 곱하지 않고 개당 금액으로 계산한다(서버 osp_measure_spec, 화면 _osp_measure_spec 동일) [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-09 abl_a/abl_b(Int, 라벨 'ABL A'/'ABL B')는 PBM 인쇄에서 품명 옆에 (abl_a + abl_b)로 찍히며, 당시 전체 9,690행 중 20행만 값이 있었다; Item.requires_abl_input 품목은 CSO 서브행에서 ABL A / ABL B / Depth를 입력받는다 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-15 keeper_glass_a 9건(한 제출 문서)이 Product Thickness '25'(Leaf 타입)를 가리키고 있었는데 유리 두께 칸에 리프 두께를 고른 입력 오류로 보였다('25'→'25T' 병합 때 확인) [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2d0d7470: `lm`/`square_m` 필드 precision을 3으로 올렸다(DB decimal(21,3)) — vp_amount를 3자리 측정치로 계산하므로 저장·표시 자리수를 맞춤 [source: repo-git-log-part2 | as-of: 2026-09-17]
- b6b74354: `vp`·`unit_price`·`price_amount` precision을 1(decimal(21,1))에서 2로 올렸다 — 감사(2026-09-17) 결함: Item Price의 소수 둘째자리 요율이 저장 때 반올림됐다(0.75→0.8, 6.7% 과대; 21.15→21.2), 당시 영향 행 0건(잠재 결함) [source: repo-git-log-part2 | as-of: 2026-09-17]
- dfaa3b1e: 숨김 Check 필드 `dim_override` 추가 — 부속 행이 부모에서 상속한 Width/Height를 사용자가 고쳤는지 기억하는 플래그; 개정(amend)은 모든 행이 새 행으로 들어와 전후 비교 추론이 불가능해 행에 명시, 개정·복제 때 복사된다 [source: repo-git-log-part2 | as-of: 2026-09-18]
- 081fdd82: `astragal` Select(Y/N) 기본 Y, hidden 필드 추가 — DHS astragal이 N일 때만 N으로 동기화 [source: repo-git-log-part2 | as-of: 2026-09-23]

## Equal W와 PBM (PBM 세션, FB-00363)
- Pair 도어 Leaf의 "Equal W"(`equal_leaf_w`, Leaf 폭 = Door 폭 / 2) 체크박스는 2026-08-21 Sales Order 세션이 추가했고, 값이 [[doctype-project-billing-master]] Leaf 행으로 그대로 복사된다 [source: session-pbm | as-of: 2026-12-14]
- PBM 엔진이 이 값을 BOM 조건으로 비교해 Equal W를 켠 Pair Leaf의 BOM 자식이 모두 빠졌다(~2026-12-14까지); 2026-12-14 29a75f81부터 BOM 쪽 Check 조건(Equal Leaf Width, Disassembled)이 0이면 "조건 없음"으로 보고 1일 때만 PBM 값도 1이어야 통과한다(`BOM_CHECK_CONDITION_FIELDS`) — SO의 Equal W 동작 자체는 그대로다([[bom-explosion]]) [source: session-pbm | as-of: 2026-12-14]
- Feedback 쿼리에서 이 자식 표는 `tabSales Order Finished Items`(finished_items)이고 `fg_reference_id`와 `equal_leaf_w`를 가진다 [source: session-pbm | as-of: 2026-12-14]
- SO-1G0-62027-001-001-32267-01은 두 Pair 도어 모두 Active Leaf에 TC-OPT-012, TC-S-HW-145, TC-S-HW-221이 두 번씩(idx 56–61, 73–78) 있고 Inactive Leaf에는 없다 — 2026-12-10 수기 입력(Leaf 선택기가 Leaf 1 기본값, Pair 2용으로 블록 복사)이 -01 개정에 이어진 것으로 Sales Order 세션이 확인했고 데이터는 고치지 않았다 [source: session-pbm | as-of: 2026-12-14]
- 2026-12-09 FB-00358: 새 문서를 한 번 저장하고 바로 제출하면 자식 `fg_reference_id`가 임시 값이거나 비어 있는 문제가 BOM Creator 쪽에서 있었다([[doctype-bom-creator]]) [source: session-pbm | as-of: 2026-12-09]
