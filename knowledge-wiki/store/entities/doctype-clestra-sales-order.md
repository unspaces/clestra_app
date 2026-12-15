---
name: doctype-clestra-sales-order
description: Clestra Sales Order(CSO). 수주 문서
aliases: ["Clestra Sales Order", "CSO", "SO", "Sales Order"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- 모듈은 Clestra Selling(폴더 `clestra_selling`)이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그는 is_submittable, track_changes이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname)은 `format: SO-{mpr}-{job_id}-{contract_no}-{sub_no}-{serial_no}-{revision_no}`이고 제목 필드는 project_name이다 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할은 Design Manager, Design User, Manufacturing Manager, Manufacturing User, System Manager이다 [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 130개로 custom DocType 가운데 필드가 가장 많은 축에 든다 [source: repo-doctypes | as-of: 2026-12-14]
- 필수 필드: company(→[[doctype-company]]), created_by(→[[doctype-user]]), mpr, job_id, contract_no, sub_no, set_warehouse("Factory"→[[doctype-warehouse]]), shipping_method, country(→[[doctype-country]]), city(→[[doctype-city]]) [source: repo-doctypes | as-of: 2026-12-14]
- User Link 필드: created_by, project_manager, sales_person, submitted_by, approved_by, reviewed_by 모두 →[[doctype-user]] [source: repo-doctypes | as-of: 2026-12-14]
- 그 밖의 Link 필드: project→[[doctype-project]], factory_currency·local_currency→[[doctype-currency]], point_value·alt_point_value("VP for Printing")→[[doctype-point-value]], zone_product_type·product_type·print_filter_product_type→[[doctype-product-type]], client_company→[[doctype-customer]], contact_person→[[doctype-contact]], source_design_request→[[doctype-design-request]], serial_slot("Serial Slot")→[[doctype-so-archive-index]], amended_from→[[doctype-clestra-sales-order]], workflow_state→[[doctype-workflow-state]] [source: repo-doctypes | as-of: 2026-12-14]
- 자식 표: finished_items("Order Details")→[[doctype-sales-order-finished-items]], zone_summary→[[doctype-sales-order-zone]], print_attachments→[[doctype-clestra-sales-order-attachment]], drawing_previews→[[doctype-clestra-sales-order-drawing-preview]] [source: repo-doctypes | as-of: 2026-12-14]
- Select: get_items_from(빈 값/Design Request), shipping_method(Sea/Air/Truck/Courier), scope_of_supply(Supply Ex-Work/Supply Transport/Supply + Supervisor/Supply + Erect), sales_status(OIF/Panic/Pre Order), billing_status(빈 값/Billing in Progress), incoterms(DDP/Domestic/FOB/CFR/CIF/EXW…) [source: repo-doctypes | as-of: 2026-12-14]
- 하드웨어 체크 필드 hw_check_1~hw_check_30(Check 30개)과 hw_spec_summary(HTML), hw_spec_mapping(JSON), add_door_hw_spec 버튼("Add Door Hardware Spec")이 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 공장 금액 필드: total_aa10_cost, total_manufacturer_dc, apply_factory_over_charge, factory_over_charge_rate, factory_over_charge_threshold_lm("Over-charge Threshold (LM)"), factory_over_charge_amount, apply_factory_discount 버튼("Apply Manufacturer Discount"), manufacturer_dc_rules(JSON), total_aa10_sales, total_aa10_discount [source: repo-doctypes | as-of: 2026-12-14]
- 환율 필드: exchange_rate("Exchange Rate (as quoted)", Data), exchange_rate_multiplier("Conversion Factor (Factory → Local)"), exchange_rate_date("Rate Date (Source)") [source: repo-doctypes | as-of: 2026-12-14]
- 인쇄 옵션 필드: print_cover_page, print_computation, print_items, print_codes_sum, print_filter_product_type, print_filter_zone, agent_dealer("Agent/Dealer Version"), use_alt_point_value("Use a different VP for printing"), view_dealer_print 버튼("View Dealer Copy") [source: repo-doctypes | as-of: 2026-12-14]
- 합계·Zone 필드: lm_link, square_m_link, grand_total_lm, grand_total_square_m, grand_total_vp, zone_summary_html, zone_list_computation, zone_product_type_zone_list_computation, zone_selected, codes_sum(HTML), computation(HTML) [source: repo-doctypes | as-of: 2026-12-14]
- 결재 기록 필드: submitted_by/submitted_date, reviewed_by/reviewed_date, approved_by/approved_date [source: repo-doctypes | as-of: 2026-12-14]
- 그 밖의 필드: project_name, general_contractor, date, created_by_name, serial_no, revision_no, sales_person_not_designated, expected_qty_lm, contract_amount, zip_code, street_address, building_name, ex_work_date, on_site_date, notes, client_remarks, company_abbr, default_select, get_from_design_request 버튼, local_project_no, forwarding, urgent [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 가리키는 DocType은 11개다: [[doctype-production-schedule-item]], [[doctype-glass-blind-purchase-order]], [[doctype-service-request]], [[doctype-billing-master-preview]], [[doctype-project-billing-master]], [[doctype-project-billing-master-item]], [[doctype-clestra-commercial-invoice]], [[doctype-door-hardware-spec]](locked_by_so), [[doctype-so-archive-index]], [[doctype-so-scan]], [[doctype-site-check]] [source: repo-doctypes | as-of: 2026-12-14]

## 코드 위치와 소유
- 코드는 clestra_app의 `clestra_selling/doctype/clestra_sales_order/` 아래(clestra_sales_order.js 등)이며 [[session-sales-order]]가 소유한다 [source: session-sales-order | as-of: 2026-12-03]
- developer_mode=1이라 폼 JS 변경은 새로 여는 브라우저에 재시작 없이 바로 적용되고, Python·인쇄 쪽 변경은 bench restart가 필요하다 [source: session-sales-order | as-of: 2026-12-03]
- 새로 만든 저장 전 SO는 `auto_save_now`가 `frm.is_new()`를 건너뛰므로 자동 저장되지 않는다 [source: session-sales-order | as-of: 2026-12-03]

## Finished Items 트리 (Door / Leaf / 옵션)
- SO의 finished_items 트리는 행의 `fg_reference_id`(부모 행 name)로 만들고, `indent_level`은 파생 값이다(Door 0, Leaf 1, 옵션(OSP) 1 또는 2) [source: session-sales-order | as-of: 2026-12-03]
- 옵션(OSP) 유형은 Option, Sub Contract, Price Study 품목이며 [[doctype-project-billing-master]]는 OSP 행을 직속 부모의 hw_options·sub_contract·price_study CSV로 보낸다 [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03 이전 방식: 문틀(Frame/Door)용 옵션은 Door 아래, 문짝용 옵션은 Leaf 아래에 사용자가 직접 넣었는데, 해외 디비전이 이해하지 못해 예전의 -P/-D/-L 별도 코드 방식으로 돌아갈 상황이었다 [source: session-sales-order | as-of: 2026-12-03]
- 결정(2026-12-03, [[seyong]] 승인): 옵션은 Door 아래에 입력하고, 품목 [[doctype-item]]의 Product Section 값으로 자리를 자동으로 정한다. Product Section 정리는 설계팀 담당자 1에게 맡기고 이미 입력된 SO는 그대로 둔다 [source: session-sales-order | as-of: 2026-12-03]
- 자동 배치 규칙(`_fi_place_osp_by_section`): Door 바로 아래에 넣은 OSP 행만 대상이며, Product Section이 Leaf면 Leaf로 옮기고(Pair Door면 Leaf 1/Leaf 2 선택), Door/Leaf면 "Where does {품목} go?" 창에서 Door / Leaf(Pair Door는 Door / Leaf 1 / Leaf 2) 중 고른다 [source: session-sales-order | as-of: 2026-12-03]
- 선택 창의 첫 선택지 이름은 "Frame"이었다가(~2026-12-03) 사용자 요청으로 "Door"로 바뀌었다(커밋 6b6e728c) [source: session-sales-order | as-of: 2026-12-03]
- Door/Leaf/Panel 값(2026-12-03 추가, 커밋 a460a77e): Door 아래에 넣으면 Door/Leaf와 같은 선택 창(Panel 선택지 없음), Panel 아래에 넣으면 묻지 않고 그대로 둔다 [source: session-sales-order | as-of: 2026-12-03]
- 옮긴 뒤 "{0} moved under {1}" 알림을 띄우며, 옵션을 넣기 전에 Leaf 행이 먼저 있어야 한다(알려진 한계) [source: session-sales-order | as-of: 2026-12-03]
- 자동 배치는 화면(UI)에서만 하고 저장 구조는 바뀌지 않으며, 서버 저장 시 보정은 없어 기존 초안은 저장해도 바뀌지 않는다 [source: session-sales-order | as-of: 2026-12-03]
- Product Section이 잘못된 품목(예: TC-OPT-019)은 정리 전까지 잘못 배치될 수 있다 [source: session-sales-order | as-of: 2026-12-03]
- 시험 파일 test_osp_place_options.js가 `_fi_osp_place_options` 결과를 검사한다(Leaf 1개→[], Leaf 2개→Leaf 1/Leaf 2, Door/Leaf 2개→Door/Leaf 1/Leaf 2 등) [source: session-sales-order | as-of: 2026-12-03]

## 색상 (Overall Color)와 인쇄 Summary
- 2026-12-03(FB-00357, 커밋 db77280d)부터 Door의 Overall Color를 바꾸면 그 Door 아래 Leaf 행 색도 같이 바뀐다(행 입력, 상세 색상 창, Bulk Edit 모두). Leaf 손잡이 방향이 Door를 따라가는 것과 같은 방식 [source: session-sales-order | as-of: 2026-12-03]
- 그 전에는 Leaf 색을 Leaf 행에서 따로 입력했다(~2026-12-03) [source: session-sales-order | as-of: 2026-12-03]
- 저장 시 서버가 Leaf 색을 Door 색으로 강제하지 않으므로 기존 SO는 열어서 저장해도 바뀌지 않고, Leaf에서 다시 고칠 수 있다 [source: session-sales-order | as-of: 2026-12-03]
- 의도적으로 Leaf 색을 Door와 다르게 넣은 것으로 보이는 예: 1K0-02389 Door 1035-GOLD / Leaf 7099. 이런 SO도 Door 색을 다시 바꾸면 Leaf가 같이 바뀐다 [source: session-sales-order | as-of: 2026-12-03]
- FB-00357 원인 SO(42726-02)에서는 요청자가 확정 색 SPBS04454를 Panel 행과 Door 행에만 한 줄씩 넣어, 각 Door 아래 Leaf 10행과 Price Study 행 TC-P-AC-742가 TBC로 남았다 [source: session-sales-order | as-of: 2026-12-03]
- 인쇄 Summary 색상은 2026-12-03 전까지 zone 안 모든 행 색을 쉼표로 모았다(예: "SPBS04454, TBC") [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03부터 인쇄 Summary 색상은 Panel/Door/Leaf 행만 모은다(화면 Zone 요약의 Overall Color와 같은 규칙). Price Study 같은 부속 행 색은 Summary에서 빠지고 ITEMS 섹션에는 그대로 인쇄된다 [source: session-sales-order | as-of: 2026-12-03]
- 공장 주문 시 색이 미확정이면 비고에 "color to be confirmed (TBC)"로 넣고 나중에 amend로 확정 색을 넣는 운용이 있다(Taicang) [source: session-sales-order | as-of: 2026-12-03]
- PBM은 각 행 자신의 color를 쓰므로 Leaf 행이 TBC로 남으면 PBM에도 TBC로 넘어간다 [source: session-sales-order | as-of: 2026-12-03]
- 승인된 SO는 직접 고치지 않고 amend(다음 버전 -03 등)로 고치는 것이 원칙이며, 승인 문서 직접 수정은 세용님 확인이 필요하다 [source: session-sales-order | as-of: 2026-12-03]
- 색상 필드: color(Overall)와 상세 8개 color_frame, color_transom, color_leaf, color_lipseal(STD), color_panel, color_clch, color_base, color_junction. `color` 트리거가 상세 8개를 채운다 [source: session-sales-order | as-of: 2026-12-07]
- Bulk Edit는 값을 직접 넣고 트리거를 부르지 않으므로, color를 Bulk Edit할 때 Leaf 전파를 따로 호출하도록 했다(`_fi_propagate_color_to_leaves`) [source: session-sales-order | as-of: 2026-12-07]
- PBM, QR, BOM은 모두 각 행 자신의 `color`를 쓴다 [source: session-sales-order | as-of: 2026-12-07]
- Leaf 손잡이 방향은 Door를 따르며 화면과 서버 모두 맞춘다. Leaf 색은 화면에서만 Door를 따르고 서버 동기화가 없어 의도적인 차이가 남을 수 있다 [source: session-sales-order | as-of: 2026-12-07]
- 인쇄 Summary 색상은 Print Format "Clestra Sales Order"의 format_data에서 `get_print_zone_colors()`(clestra_sales_order.py)를 불러 만들며, 2026-12-03부터 item_type이 Panel/Door/Leaf인 행만 zone별로 모은다 [source: session-sales-order | as-of: 2026-12-07]

## 제출 시 행 정렬
- 2026-12-03부터 SO를 제출할 때 품목 행을 출력물 Zone 순서로 한 번 정렬한다(clestra_sales_order.py, 사용자 승인, 12:10 KST bench restart로 반영) [source: session-design-request | as-of: 2026-12-03]
- 이미 승인된 SO의 행을 일괄 재정렬하는 것은 2026-12-03 시점 승인되지 않았다 [source: session-sales-order | as-of: 2026-12-03]

## 자식 테이블
- 완제품 행 자식 테이블은 "Sales Order Finished Items"(`tabSales Order Finished Items`), zone 테이블은 "Sales Order Zone"이다 [source: session-sales-order | as-of: 2026-12-07]
- `_REORG_is_osp_type`은 Option, Sub Contract, Price Study를 OSP로 본다 [source: session-sales-order | as-of: 2026-12-07]

## Leaf 없는 Door에 문짝 옵션 넣기 (2026-12-07)
- 사용자가 Leaf보다 문짝용 옵션(Product Section=Leaf)을 먼저 넣으면 "{품목} goes on a Leaf. It will move under the Leaf when you add one to this Door." 안내(주황)를 띄우고 그 행을 일단 Door 아래에 둔다 [source: session-sales-order | as-of: 2026-12-07]
- 그 Door에 첫 Leaf를 추가하면(`_fi_pull_leaf_options`) Door 바로 아래에 있던 Product Section=Leaf 옵션이 그 Leaf 아래로 자동으로 옮겨진다. Pair Door면 첫 Leaf(Leaf 1)로 가고 두 번째 Leaf 추가 때는 아무것도 옮기지 않는다 [source: session-sales-order | as-of: 2026-12-07]
- Door/Leaf, Door/Leaf/Panel, Door, Panel 품목은 자동으로 옮기지 않는다 [source: session-sales-order | as-of: 2026-12-07]
- 이 변경(커밋 7e10f1d7)으로 "옵션 넣기 전 Leaf가 먼저 있어야 한다"는 한계와 위키 3-8의 "문짝(Leaf)을 먼저 넣은 뒤 옵션을 넣으세요" 문장은 낡은 내용이 됐다(~2026-12-07까지) [source: session-sales-order | as-of: 2026-12-07]
- 사용자 선택(AskUserQuestion): "Leaf 추가 시 자동 이동 (Recommended)" [source: session-sales-order | as-of: 2026-12-07]

## SO 복제 (Duplicate)
- 2026-12-11(FB-00359, 요청자 Dae Chun YUN)부터 복제 창 제목은 "Duplicate Sales Order", 대상 칸 이름은 "New Project"에서 "Target Project"로 바뀌었고 원본 프로젝트가 기본값으로 들어간다. 다른 프로젝트로 복제할 때만 그 칸을 바꾼다 [source: session-sales-order | as-of: 2026-12-11]
- 같은 프로젝트로 복제하면 원본 Sub No가 그대로 남는다(다음 Sub No를 받는 안은 사용자가 빼라고 결정). 다른 프로젝트로 복제하면 새 Sub No를 받는다 [source: session-sales-order | as-of: 2026-12-11]
- 같은 프로젝트로 복제하면 [[doctype-door-hardware-spec]]을 복사하지 않고 원본 Spec을 그대로 쓴다. 다른 프로젝트로 복제하면 그쪽으로 복사한다 [source: session-sales-order | as-of: 2026-12-11]
- 그 전에는(~2026-12-11) 같은 프로젝트로 복제하면 서버가 DHS를 같은 프로젝트 안에 하나 더 복사하려다 Spec 코드 중복으로 막혀 주황색 "Duplication Warning"이 떴다(FB-00360, 예: GOISU Mumbai 프로젝트) [source: session-sales-order | as-of: 2026-12-11]
- FB-00360의 "Value too big" 메시지 원인: 오류 기록(Error Log) 코드가 제목 자리에 긴 오류 문장을 넣어 140자 제한을 넘었다. SO 코드의 복제, 행 L/M 계산, 단가 계산 세 곳을 고쳤다(커밋 3a4f7c86) [source: session-sales-order | as-of: 2026-12-11]
- 기존 SO를 보면 한 프로젝트 안의 SO는 거의 모두 Sub No가 서로 다르다(647묶음 중 6묶음만 같은 Sub No 공유) [source: session-sales-order | as-of: 2026-12-11]
- 위키 Revision No 페이지(wiki-en/kr/cn/jp/revision-no)의 Duplicate 절은 "Duplicate — copying a Sales Order" 제목과 같은 프로젝트(기본)/다른 프로젝트 두 열 표(Serial No, Sub No, Revision No, Items·Zones, Door Hardware Specs)로 2026-12-11 고쳐졌다 [source: session-sales-order | as-of: 2026-12-11]

## 리비전과 상태 규칙
- SO 이름 예: SO-3K0-02191-002-004-01311-00, SO-1V3-17837-001-001-42726-02. 끝의 -00, -01, -02가 리비전이며, SO-3K0-02191-002-004-01311-00을 다른 Sub No로 복제하면 004가 005로 바뀐다(네 번째 묶음이 Sub No). 리비전 앞 다섯 자리는 Serial No로 복제 때 항상 새로 받는다 [source: session-sales-order | as-of: 2026-12-11]
- 짧은 표기로 SO를 리비전 앞 번호와 리비전으로 부른다(예: 42726-02, 01190-01, 32267-01) [source: session-sales-order | as-of: 2026-12-14]
- SO를 수정(amend)하는 동안에는 이전 Approved 문서가 이미 취소된 상태라, "현재 사양"을 볼 때는 취소·반려되지 않은 SO 중 SO마다 가장 높은 리비전을 쓴다 [source: session-sales-order | as-of: 2026-12-08]
- 예외: SO-3K0-02210-002-013-01169는 -00과 -01이 둘 다 Approved다(2026-12-08 확인) [source: session-sales-order | as-of: 2026-12-08]
- finished_items.project 칸은 채워진 행이 0건이고, 자식 행 docstatus는 부모와 같다(불일치 0건) [source: session-sales-order | as-of: 2026-12-08]
- 맨 위 단계(indent 0)에도 Option·Price Study·Sub Contract 행이 약 780개 있다 [source: session-sales-order | as-of: 2026-12-08]
- Leaf 행 수량은 sub item 수량이라 SO 물량 집계에 쓰지 않고, 수량은 맨 위 행의 수량과 L/M 합계를 쓴다. SO 행에는 m2 칸이 없다 [source: session-sales-order | as-of: 2026-12-08]

## 관련 필드·함수 (2026-12-14 조사)
- CSO 필드: `on_site_date`, `notes`, `source_design_request`(Design Request 링크; `design_request`·`attachment` 칸은 없음), zone_summary(Sales Order Zone: zone id, zone_name, product_type, ch, ph, zone_overall_color 등), finished_items(Sales Order Finished Items), print_attachments(자식 행의 `attachment` 필드) [source: session-sales-order | as-of: 2026-12-14]
- "Get Items from Design Request": 서버 `get_design_request_data(source_dr)`가 `{header, items, zones, source}`를 돌려주고 JS `pull_design_request(frm, dr_name)`가 clear_table 후 add_child로 적용한다([[doctype-design-request]]) [source: session-sales-order | as-of: 2026-12-14]
- `insert_below_leaf(frm, pair, items)`는 OSP 행을 fg_reference_id·indent·idx와 함께 넣는다 [source: session-sales-order | as-of: 2026-12-14]
- `get_bundle_recommendations`는 전체 프로젝트 이력 기반 옵션 묶음 추천이며, 확인한 SO에서 실제 옵션의 2/7, 2/5, 3/8만 맞혔다(옵션은 도어 종류가 아니라 프로젝트별 하드웨어 사양을 따른다) [source: session-sales-order | as-of: 2026-12-14]
- `hw_options`는 파생 CSV일 뿐이고, Leaf 행에는 `leaf_act_status`(Active/Inactive)가 있다 [source: session-sales-order | as-of: 2026-12-14]
- 2026-12-14 시점 Door를 고를 때 Leaf가 자동으로 만들어지지는 않는다 [source: session-sales-order | as-of: 2026-12-14]
- 인쇄 형식 파일은 clestra_selling/print_format 아래(clestra_sales_order, oc_so_*)에 있다 [source: session-sales-order | as-of: 2026-12-14]
- Leaf 상태 분포(한국 SO): Active 2,966행, Inactive 138행, 미지정 460행 [source: session-sales-order | as-of: 2026-12-14]

## Pair 도어 Leaf 1 / Leaf 2 선택 창 문제 (2026-12-14, 보드 127)
- SO-1G0-62027-001-001-32267-01(싱가포르 건, TC 품목)의 Pair 도어 2개에서 Leaf 밑 옵션·외주 행(TC-OPT-012 클로저 타공, TC-S-HW-145 D70 클로저, TC-S-HW-221 드롭씰)이 Active Leaf 밑에 두 번씩 몰리고 Inactive Leaf 밑에는 0행이었다(PBM 세션 제보) [source: session-sales-order | as-of: 2026-12-14]
- 결과로 이 SO로 만든 PBM-TC-26-200에 Leaf마다 D70 도어클로저와 드롭씰이 2개씩 잡혔다 [source: session-sales-order | as-of: 2026-12-14]
- 원인은 프로그램 버그가 아니라 입력 방식: 12-10 -00 작성 때 옵션 3개가 달린 싱글 도어 블록을 복사하고 두 번째 Leaf를 넣은 뒤 같은 3개를 다시 넣었는데, 그때 두 Leaf가 모두 Active라 "Leaf 1 / Leaf 2" 창에 같은 Leaf 둘이 보였고 기본값 Leaf 1로 들어갔다. 8분 뒤 Leaf 2를 Inactive로 바꾸고, 그 1분 뒤 Pair 도어 1을 통째로 복사해 Pair 도어 2를 만들었다 [source: session-sales-order | as-of: 2026-12-14]
- 행 위치(PBM 세션 제보): Pair 도어 1(idx 46, TC-MP-P1B-P-C26-4054-P)의 Active Leaf(idx 55, TC-MP-ALAGDA40T) 밑 idx 56~61에 3종 ×2, Inactive Leaf(idx 62, TC-MP-ALAGDI40T) 밑 0행; Pair 도어 2(idx 63)는 Active Leaf(idx 72) 밑 73~78에 같은 3종 ×2, Inactive Leaf(idx 79) 밑 0행. PBM에 2개씩 잡힌 드롭씰은 TC-DROP-SEAL-ALAGD(W:846)다 [source: session-sales-order | as-of: 2026-12-14]
- 두 번째 묶음은 Inactive Leaf 몫이었을 가능성이 크지만, Inactive Leaf에 자체 클로저·드롭씰이 필요한지는 요청자 확인이 필요하다: Inactive Leaf BOM에 이미 자체 드롭씰이 있고 Door에 하부 플러시볼트 드롭씰 키트(TC-S-HW-169)가 있다 [source: session-sales-order | as-of: 2026-12-14]
- 12-14 -01이 -00에서 amend되며 그대로 이어졌고, 11월 이후 만든 SO 중 이 모양은 이 두 도어뿐이다 [source: session-sales-order | as-of: 2026-12-14]
- 개선 제안(결정 대기): 선택 창에 각 Leaf의 Active/Inactive 상태와 품목을 표시하고, 그 품목이 아직 없는 Leaf를 기본값으로 한다 [source: session-sales-order | as-of: 2026-12-14]
- SO를 고치면(요청자 amend 또는 승인 후 직접 수정) PBM-TC-26-200은 Get BOM Items를 다시 돌려야 한다 [source: session-sales-order | as-of: 2026-12-14]

## 데이터 범위
- 2022년 4월 이전 주문은 [[one-clestra]] SO 데이터가 없고 스캔 이미지만 있어 색상 등 항목 집계가 불가능하다. 집계 가능 범위는 2022년 4월부터다 [source: session-sales-order | as-of: 2026-12-08]
- 다만 1분 뒤(2026-12-08 06:24 UTC) 실제 컬러 집계는 One Clestra SO 2,648건을 2020년~2026년 6월 범위로 셌고, 2020년분은 주문 45건·프로젝트 20개만 있어 일부만 있는 데이터(과소 집계 가능)로 보았다 — 2022년 4월 이전 데이터가 전혀 없다는 앞 보고와 같은 자료 안에서 어긋난다 [source: session-sales-order | as-of: 2026-12-08]
- 사용자 결정(2026-11-27): CSO 목록은 레거시(One Clestra) 주문을 기본으로 숨긴다(생성일 정렬 시 872건이 묻히는 문제); 두 시스템에 모두 입력된 주문 19건은 이관에서 제외; 2022-04 이전 주문은 SO 스캔 기반 CSO로 만든다는 계획은 승인 대기([[one-clestra-migration]]). [source: session-one-clestra | as-of: 2026-11-27]

## 변경 이력: VP·금액·자리수
- d3c569bc: VP 금액 계산에 쓰는 측정치(면적 ㎡·길이 m·미터높이)를 소수 2자리에서 3자리로 바꿨다(사용자 요청: mm→㎡ 환산 시 작은 면적 행의 금액 오차); 표시 단위 /M2·/LM·/MH는 유지 [source: repo-git-log-part2 | as-of: 2026-09-17]
- 측정치 자리수는 상수 `VP_MEASURE_PRECISION`(서버·화면 같은 이름)으로 묶였고, 계산 지점은 서버 `_apply_osp_dimension_amounts`·`_apply_vp_unit_amounts`, 화면 `_fi_vp_amount`·`_sync_osp_dim_rows` 네 곳이다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- 원칙: 서버·화면 중 한쪽만 고치면 화면 금액과 저장 금액이 어긋난다(EA 개당 계산에서 같은 사고가 있었다) [source: repo-git-log-part2 | as-of: 2026-09-17]
- cefaece8: 문서를 열기만 해도 Not Saved가 되던 문제 수정 — `grand_total_vp`가 Int 필드라 서버는 236483을 저장하는데 로드 직후 화면 `update_grand_total_vp`가 236483.30999…를 넣었다; 값이 같으면 set_value를 건너뛰게 했다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- 6adb1714: `grand_total_vp`를 반올림이 아니라 버림으로 맞췄다(Int 저장 시 frappe `cint`가 소수부를 버리므로); 라이브 371건 대조 결과 반올림 기준 불일치 90건, 버림 기준 40건이며 남은 40건은 서버 계산 도입 전(화면만 계산하던 시절) 저장값이 틀린 문서로 다음 저장 때 교정된다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- 12ef6a36: `grand_total_vp`를 Int에서 Float precision 2(DB decimal(21,2))로 바꿨다 — Int라 236,483.31이 236,483으로 잘렸다; 서버 `calculate_totals`와 화면 `update_grand_total_vp` 모두 `cint`→`flt(..., 2)` [source: repo-git-log-part2 | as-of: 2026-09-17]
- 12ef6a36: Codes Sum의 VP(요율) 표시를 소수 1자리로 내렸다(원천 VP Table.vp가 Int라 사실상 정수), 인쇄 서식도 화면과 같은 자리수로 — 이 1자리 표시는 같은 날 f9caa14f에서 2자리로 되돌려졌다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- 4218b436: Codes Sum의 행 VP, 행 VP Amount, 그룹 합계 VP Amount를 소수 2자리로 표시하게 했다(정수 표시로 236,483.31의 .31이 보이지 않았다) [source: repo-git-log-part2 | as-of: 2026-09-17]
- f9caa14f: Codes Sum 화면의 행·그룹 합계 LM·㎡를 3자리로, 인쇄의 `"%.2f"|format(...)` 14곳을 모두 `"%.3f"`로 바꿨다(Codes Sum 행·합계, Items 소계, Zone별 L/M·㎡, 제품타입 합계, 표지 총계) — 개정본과 원본이 같은 치수인데 6.59 vs 6.587로 달라 보이던 문제 [source: repo-git-log-part2 | as-of: 2026-09-17]
- f9caa14f: VP 요율 표시는 화면·인쇄 모두 2자리로 되돌렸다(vp 필드 precision이 2로 올라갔기 때문, b6b74354) [source: repo-git-log-part2 | as-of: 2026-09-17]
- f7c9fd73: finished_items 그리드에서 VP·VP Amount 열을 Unit Price·Price Amount 앞에 두어 Codes Sum 탭·인쇄 Codes Sum과 같은 VP→가격 순서로 맞췄다 [source: repo-git-log-part2 | as-of: 2026-09-21]
- 0c7860a4: 화면·리스트·Report·인쇄 숫자를 소수 최대 2자리 반올림 + 끝 0 제거로 바꿨다 — Float/Percent 포맷터를 SO와 자식 표에만 덮어씀(입력칸·저장값은 그대로, exchange_rate_multiplier 제외), Computation·Codes Sum HTML 표는 공용 `frappe.utils.clestra_num2`, 인쇄는 n2 매크로로 `%.3f`(14곳)·fmt_money 2자리(3곳)·할인율·VP 포인트 단가 교체 — 09-17의 LM·㎡ 3자리 표시는 이로써 대체됐다 [source: repo-git-log-part2 | as-of: 2026-10-22]
- 630f4643: 원화 단가도 단위(M2/LM/MH)면 측정치 × 단가로 계산한다 — VP 행에만 있던 단위 환산 규칙(`_apply_vp_unit_amounts` / `_fi_vp_amount`)을 unit_price에도 적용; 사례: KR-SC-256(Item Price ㎡당 74,750)이 최상위 Sub Contract라 단가 × 수량만 계산(01260-00: 448,500 → 1,157,578.5 = 15.486㎡ × 74,750); 초안은 열 때 고쳐 자동 저장, 승인 1건은 미변경 [source: repo-git-log-part2 | as-of: 2026-10-24]

## 변경 이력: finished_items 트리·그리드
- 20372770: finished_items 트리 연결선을 화면에 그려지는(선택 Zone) 행만으로 계산하게 했다; 부모가 다른 Zone에 있는 행은 부모 링크를 끊어 최상위로 표시한다(21064-07에 5건) [source: repo-git-log-part2 | as-of: 2026-09-17]
- dcdf774d: 저장 중 새 이름을 받은 행(복제·개정본)의 `fg_reference_id`를 idx(`parent_row_no`)가 아니라 옛 행 이름(`localname`, `_amended_from`)으로 다시 잇게 했다 — idx 방식은 행 순서가 바뀌면 자식이 조용히 엉뚱한 부모에 붙었다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- 사고(dcdf774d 계기): 21064-07을 복제 후 저장하자 자식 33행이 다른 Zone의 무관한 행 밑으로 끌려가고 최상위 Door 3개가 자식을 전부 잃었다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- cefaece8: 다른 Zone 행이 연속되는 구간에 두꺼운 회색 띠가 생기던 문제(숨긴 .data-row의 래퍼 .grid-row border가 쌓임)와 Edit 폼 자동 닫힘을 고쳤다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- 70635cb4: Leaf 밑으로 들어간 서브아이템(Price Study 등)은 더 이상 서브아이템을 받지 않는다 — Price Study가 컨테이너인 건 최상위나 Door/Panel 직속 '메인 아이템'일 때뿐; 판정은 `_fi_can_have_children` 한 곳(Add Sub Item 버튼·드래그 재결속·부모 선택 목록 공통) [source: repo-git-log-part2 | as-of: 2026-09-17]
- 70635cb4: 기존 데이터는 건드리지 않고 서버 검증도 추가하지 않았다(라이브에 이 모양이 남은 문서는 21064 개정본 8개, 61282 개정본 2개) [source: repo-git-log-part2 | as-of: 2026-09-17]
- 1c05112e: finished_items를 선택 Zone 행만 렌더하도록 바꿨다(전 Zone을 그린 뒤 숨기던 방식 폐기); 불변식 — 문서 배열 `frm.doc.finished_items`는 그대로 두고 `grid.data`만 걸러 저장 payload에는 전 Zone 행이 실린다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- 0d0f85de: 수동 저장 직전(validate, zero-qty 확인 전)에 item_code가 없는 빈 행을 지운다; 다른 행의 `fg_reference_id`가 가리키는 행(자식 딸린 행)은 남기고, 자동 저장은 이 validate를 거치지 않아 입력 중인 새 행은 사라지지 않는다 [source: repo-git-log-part2 | as-of: 2026-09-21]
- 0d0f85de 배경: 마지막 칸 Tab·행 추가로 생긴 빈 행 때문에 `_fi_confirm_zero_qty` "Quantity is 0" 경고가 잦았고, Save anyway로 넘기면 빈 행째 저장돼 Amend로 계속 복사됐다 [source: repo-git-log-part2 | as-of: 2026-09-21]
- f1d993f1: 행 드래그가 의도한 위치로 안 가거나 동작하지 않던 문제 수정 — 1c05112e 이후 `grid.data`가 Zone 부분집합이 되어 코어 Sortable onUpdate(data-idx)가 첫 Zone 외에서 실패했다; Sortable 패치, 전용 그립, 그룹 단위 이동 추가 [source: repo-git-log-part2 | as-of: 2026-09-22]
- c3865b16: 드래그 2차 — 재도출이 옮기지 않은 행의 부모까지 바꿔 Door 직속 옵션을 Leaf가 '훔치던' 문제; 이제 옮긴 행 하나만(only_name) 다시 도출하고 `_reorder_finished_items_dfs`(서버 `reorder_items_hierarchically`와 같은 규칙)로 트리 순서를 정규화하며 `_fi_snap_drop`은 삭제, 저장 후 순서 '튐'도 사라졌다 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 5ae83ff0: 최상위(메인) Sub Contract에도 Add Sub Item ⊕ — `CONTAINER_TYPES` / `FI_CONTAINER_TYPES`(서버·화면 같은 집합)에 Sub Contract 추가; 2026-08-12에 Sub Contract를 '항상 말단'으로 정했던 규칙을 바꿨다(Price Study처럼 메인 아이템 역할 외주가 실제로 쓰임, 01273-00 KR-SC-101 밑 KR-OPT-090) [source: repo-git-log-part2 | as-of: 2026-11-09]
- 5ae83ff0: 단 화면은 최상위 외주만 컨테이너로 본다 — Door/Panel 직속 외주(1,700여 행)까지 컨테이너로 보면 드래그 스냅이 바로 아래 Option을 외주 밑에 붙인다 [source: repo-git-log-part2 | as-of: 2026-11-09]
- a6cbcbfc: Door 아래 옵션은 품목 Product Section으로 문틀/문짝 자리를 정한다 — Leaf 품목: 문짝이 1장이면 자동으로 그 밑, Pair Door는 Leaf 1 / Leaf 2 선택; Door/Leaf 품목(Item·BOM·BOM Creator Product Section에 값 추가): 자리 선택; 저장 구조(문짝 옵션 = Leaf의 자식)는 그대로라 PBM·QR·인쇄 변경 없음; 이유: 해외 디비전이 위치로 문틀·문짝을 가르는 규칙을 따라오지 못해서(12-03 세용님) [source: repo-git-log-part2 | as-of: 2026-12-03]
- 6b6e728c/a460a77e: 옵션 자리 선택지를 Frame → Door로(세용님), Product Section Door/Leaf/Panel — Door 아래에서는 Door/Leaf와 같게 선택, Panel 아래는 그대로 [source: repo-git-log-part2 | as-of: 2026-12-03]
- c34a2385: finished_items 그리드의 Height 머리글만 5px 위에 있던 문제 — TRH 두 줄 표시용 여백·줄 높이 규칙이 머리글 행(`.grid-row`)에도 걸렸다; 규칙을 본문 행(`.grid-body`)으로 한정 [source: repo-git-log-part2 | as-of: 2026-12-01]
- 7e10f1d7: Leaf 없는 Door에 넣은 문짝 옵션은 안내 후 첫 Leaf를 추가할 때 그 밑으로 이동 [source: repo-git-log-part2 | as-of: 2026-12-07]

## 변경 이력: 표시 높이·상속 치수
- 381cd702: 새 행 추가(`finished_items_add`)가 같은 Zone 마지막 최상위 행에서 exclude 목록 외 전부 복사해 `ceiling_visible`/`base_visible_h`까지 따라오면서 Ceiling Type/Base Type 자동 입력이 막히던 문제 — 두 필드를 exclude에 넣었다 [source: repo-git-log-part2 | as-of: 2026-09-18]
- fe16e1f8: 사용자가 주로 쓰는 custom subrow의 CL & Base 다이얼로그(`_open_clbasetype_detail_dialog`)에서도 표시 높이를 자동 입력하게 했다 — 서버 `_fill_visible_heights`는 '처음 보는 행'을 건드리지 않아 새 행은 아무도 채우지 않았다(01203-00 9행 전부 빈 채 저장) [source: repo-git-log-part2 | as-of: 2026-09-18]
- 표시 높이 자동 입력 규칙: 판정은 `_fi_autofill_height` 한 곳(그리드 인라인·다이얼로그 공통), 우리가 넣은 값일 때만 교체하고 비동기 조회 사이 값이 바뀌었으면 포기한다 [source: repo-git-log-part2 | as-of: 2026-09-18]
- eb0424a1: 타입을 빠르게 두 번 고를 때 Selection Library 조회 응답 순서 경합으로 화면 타입과 값이 어긋나던 문제 — 콜백에서 타입을 다시 확인해 낡은 응답을 버린다 [source: repo-git-log-part2 | as-of: 2026-09-18]
- ca00b567: Option/Sub Contract/Price Study 부속 행이 부모에서 상속하는 폭·높이를 사용자가 고칠 수 있게 했다 — 부모와 다른 값이면 `dim_override=1`로 그 값으로 계산·부모 변경에도 유지, 0으로 비우거나 부모와 같은 값이면 다시 부모를 따른다(예: KR-OPT-108 PVC 파이프 길이가 도어 폭 866으로 고정되던 문제) [source: repo-git-log-part2 | as-of: 2026-09-18]
- 923edc10: 표시 높이 로직을 초기화했다 — 사용자가 정한 규칙: 자동 입력은 CL & Base 모달에서만, 새 행은 앞 행을 복제, 그 밖에서는 절대 바꾸지 않는다(같은 문제가 10번 넘게 반복돼 사용자가 "처음부터 다시"를 지시); 09-18의 그리드 타입 핸들러 자동 입력 규칙은 이로써 대체됐다 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 923edc10 계기: SO-1V2-17794-000-002-42564-00에서 행을 추가할 때마다 ceiling_visible이 13으로 들어오고 사용자가 매번 0으로 고쳤다(복제된 타입이 그리드 핸들러를 깨워 13을 채움, 모달 Update의 set_value가 타입을 다시 써 사용자 값을 되돌림) [source: repo-git-log-part2 | as-of: 2026-09-29]
- fd6b1d59: Zone CH 목록에서 부속 행(Option·Sub Contract)의 높이·ch를 뺀다 — 부속 행 ch는 Add Sub Item이 부모에서 복사한 값이라 Move to Zone으로 옮긴 그룹의 옛 CH(2703)가 2차 Zone에 섞였다(SO-3K0-02324-001-005-01222-00 제보); 화면 `_fi_zone_height_value` / 서버 `_zone_height_value` [source: repo-git-log-part2 | as-of: 2026-09-29]
- 5d604435: Zone CL/Base를 Ceiling·Base 따로, 타입이 입력된 첫 최상위 행에서 (타입, 높이) 짝으로 가져온다 — 첫 행(Panel)이 비면 Zone 목록이 비던 문제; 화면 `_fi_take_zone_clbase` / 서버 `_take_zone_clbase` 같은 규칙 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 9a794eb8: 적대적 리뷰(8건) 반영 — Zone 요약 CL/Base 높이는 대표 행 값을 그대로(행에서 고친 높이가 Zone 목록·인쇄 V.H.에 안 가던 문제), CL & Base 모달은 Enter 시 먼저 blur, 모달이 열린 동안 자동저장을 미루고 바뀐 행 이름을 따라간다 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 84cbded6: Leaf 행 높이 칸은 Leaf Height만 표시하고(그리드에 CH/PH 미표시) 서버 before_save가 Leaf의 ph를 0으로 비운다 — 01234-00에서 판넬(2215 / 2185) 뒤 Door가 PH를 복제해 오고 Add Sub Item이 Leaf에 넘겨 Leaf 높이 칸이 2143 대신 2215 / 2185로 보였다 [source: repo-git-log-part2 | as-of: 2026-10-13]
- 0495fe1e: PH는 판넬만 — Door도 높이 칸에 CH/PH를 보이지 않고 저장 때(Leaf 계산 전) PH를 비운다 [source: repo-git-log-part2 | as-of: 2026-10-13]
- 6960cfda: 해외 목재 포장 옵션(KR-OPT-084)은 Leaf 밑에서도 Door Unit 폭으로 계산하고 양개는 나눈다(서버 `osp_door_unit_widths` / 화면 `_osp_door_unit_widths`) — 31024-01에서 Leaf(906) 폭으로 Door(1000)보다 적게 산정(53.454 → 59 VP); 다른 LM 옵션은 Leaf 폭 그대로 [source: repo-git-log-part2 | as-of: 2026-10-16]

## 변경 이력: Pair 도어·하드웨어
- 01e2c726: 인쇄물에서 Pair(양개) 도어의 Leaf 누락을 표시한다 — 해당 Door 하드웨어 줄 밑에 "⚠ Pair door — 2 leaves expected, 1 entered."; 판정 근거는 `Item.door_set_type`(Single/Pair)이지 품목코드 표기(-P- 등, 접두사 KR-/TC-·접미사 -B/-P가 섞여 있음)가 아니다, 2개 초과도 경고 (62005 제보) [source: repo-git-log-part2 | as-of: 2026-09-18]
- 8dd7fad0: Pair 도어 Leaf 누락을 입력 화면에서도 경고한다(painted-warn-row 경로, `check_painted_options`); 판정은 모듈 함수 `pair_door_leaf_gaps()`로 인쇄(`get_pair_door_leaf_gaps`)·화면이 공유하고 미저장 dict 행도 검사한다 [source: repo-git-log-part2 | as-of: 2026-09-18]
- 83c95a9a: `render_hw_spec_summary`가 매핑에서 탈락한 DHS를 참조하는 행을 발견하면 같은 슬롯의 대체 spec으로 일괄 갱신을 confirm한다(No/대체 없음이면 비움) — 매핑 밖 spec이 행에 남아 PBM까지 흘러가던 사고 방지 [source: repo-git-log-part2 | as-of: 2026-09-18]
- 8b587701: Door Hardware Spec 체크 칸을 10 → 30(`hw_check_11`~`hw_check_30`)으로, 화면·서버 `HW_SPEC_SLOTS = 30`, Spec 조회 limit 20 제거(Spec 11개 이상 프로젝트, 예 30543: 14개); 체크박스 영역은 약 5줄 넘으면 스크롤(max-height 200px) [source: repo-git-log-part2 | as-of: 2026-10-08]
- 8b587701: 인쇄(`get_hw_spec_summary`)가 `hw_spec_mapping`을 무시하고 생성순 처음 10개를 칸 위치로 짝지어 Spec을 지우고 다시 만들면 화면과 다른 Spec이 인쇄됐다(라이브 11건, 승인 8건) — 이제 화면과 같은 매핑(칸 → Spec) 중 체크된 칸을 칸 번호 순으로 [source: repo-git-log-part2 | as-of: 2026-10-08]
- 63ea3a79: Pair Door도 Leaf 손잡이 방향 = Door로 전파·저장 보정하고 Leaf 서브행에 Handle을 표시 — 기존 전파·서버 보정·제출 경고는 'Pair는 공장이 LH/RH 하나씩 잡는다'며 Pair를 제외했다; 실데이터 Pair 73개 중 53개가 Leaf=Door이고 BOM 변형도 그 기준 [source: repo-git-log-part2 | as-of: 2026-11-09]
- 63ea3a79 사고: PBM-TC-26-152(42679-00)에서 Pair Door 28을 LH→RH로 바꿨는데 Leaf 2장이 LH로 남아 TC-TC2044-TOP이 반대 변형(-011)으로 골라져 공장 인쇄가 반대로 나왔다 [source: repo-git-log-part2 | as-of: 2026-11-09]

## 변경 이력: 인쇄
- 4fc2db7d: 인쇄 Codes Sum 컬럼 폭 재배분 — Item Name 20→15, LM 6→7, M² 7→8, VP 7→9, Total VPs 9→11, Price 9→8(합 100%, table-layout:fixed); VP 단위(/M2·/LM)는 숫자 아래 줄로 내렸다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- 8544e395: 인쇄 ITEMS 섹션 Unit Price를 굵게 표시하지 않는다(Height·Width와 같은 굵기), Qty는 굵게 유지 [source: repo-git-log-part2 | as-of: 2026-09-21]
- 첨부 PDF 인쇄 변환·캐시·진행률은 [[print-attachments]]에서 다룬다(2026-09-18~21 변경) [source: repo-git-log-part2 | as-of: 2026-09-21]
- 5e8d9e08: 인쇄 ITEMS 코드 아래 Color 표시 — Panel: Color (12T+10T)(glass_a/glass_b, 숫자로 끝나면 T), Door: Color, Leaf: Color (leaf_glass_a+leaf_glass_b), Panel에 PH가 있으면 높이 아래 `PH={ph}`; 병합 키에 ph·glass 5필드 추가(362건 중 6건이 갈라짐) [source: repo-git-log-part2 | as-of: 2026-10-13]
- c70c8cf6: TRH를 Door 하단 바에서 빼고 Height 칸 아래 `TRH=`로 표시(Door·Panel) [source: repo-git-log-part2 | as-of: 2026-10-22]
- e00f7a61: 최상위(indent 0) Price Study·Sub Contract도 Item Code 아래 Color (Glass A+Glass B) 표시; 하위(indent>0) 행은 Add Sub Item이 부모 color·glass를 복사해 둔 값이라 제외(Sub Contract 하위 712행에 부모 유리 값이 남아 있음) [source: repo-git-log-part2 | as-of: 2026-11-09]
- 8ec41a8a: 하위 Price Study·Sub Contract도 크기가 있으면 Items 섹션에 Height·Width 표시 — 값이 있는 칸만(LM 품목은 폭만, MH는 높이만), 부모에서 복사돼 남은 PH·TRH·CRH는 하위 행에 찍지 않음 [source: repo-git-log-part2 | as-of: 2026-11-09]
- 7e3abd8c: 언더컷 0을 '-' 대신 0으로 인쇄 — `under_cut`은 Int(NOT NULL)라 0과 미입력이 구분되지 않는데 인쇄만 0을 '-'로 바꿔 화면과 달랐다(SO-3K0-02201-002-005-01268-00) [source: repo-git-log-part2 | as-of: 2026-11-10]
- f3a0ab1c: 표지 Zone 표에 CL/CH·Base(타입, V.H.) 짝을 전부 표시한다(FB-00350) — zone_summary는 타입이 입력된 첫 행 하나만 담아 한 Zone의 나머지 짝이 빠졌다(22063-01: 패널 KLP30/3만 찍히고 도어 C32/18 누락); `get_print_zone_clbase()`가 최상위 행 짝을 모으고 짝마다 rowspan으로 줄을 나눈다 [source: repo-git-log-part2 | as-of: 2026-11-24]
- 3d3d0c37: 인쇄 ITEMS 표 Item Code 왼쪽에 No. 칸(finished_items 행 번호) — PBM Manufacturing Items 번호와 대조용(FB-00354); 사양이 같아 합쳐진 행은 `consolidate_zone_rows`가 남긴 원래 번호(print_nos)를 모두 적는다 [source: repo-git-log-part2 | as-of: 2026-12-03]
- db77280d: Door 색을 바꾸면 Leaf도 따라가고, 인쇄 Summary 색상은 Panel/Door/Leaf만(FB-00357) [source: repo-git-log-part2 | as-of: 2026-12-03]

## 변경 이력: 초기 구축 (2026-03~07, repo-git-log-part1)
- 2026-03-09 Sales Order·Quotation Pricing·PBM 동시 업데이트 커밋이 있었다(clestra_sales_order.json/py/js) [source: repo-git-log-part1 | as-of: 2026-03-09]
- 2026-03-11 판매 주문 항목(sales_order_finished_items)에 VP 금액과 총계 업데이트 기능을 추가했다 [source: repo-git-log-part1 | as-of: 2026-03-11]
- 2026-04-10 새 자식 doctype `SalesOrderFinishedItemsNew`(Sales Order Finished Items)를 만들고, `migrate_zone_summary_to_zone.py`로 Sales Order Zone 자식 표 데이터를 Zone doctype으로 옮겼다 [source: repo-git-log-part1 | as-of: 2026-04-10]
- 2026-04-20 선택한 프로젝트에 연결된 [[doctype-door-hardware-spec]]을 만드는 quick entry 다이얼로그, product section별 planned_qty 필드 표시 제어, 새로 추가한 zone 자동 선택을 추가했다 [source: repo-git-log-part1 | as-of: 2026-04-20]
- 2026-04-23 `clestra_sales_order_v10.css`/`v14.css`(그리드 팝오버, sticky 헤더, 아이템 계층 시각 구분)와 `draggable_dialog_v1.js`(끌어 옮기는 다이얼로그)를 추가했다 [source: repo-git-log-part1 | as-of: 2026-04-23]
- 2026-07-06 CSO 복제 시 자식 행 fg_reference_id에 임시 이름이 남던 문제를 parent_row_no 기반 resync로 보정했다 [source: repo-git-log-part1 | as-of: 2026-07-06]
- 2026-07-13 SO의 [[doctype-vp-management]] 조회에 order_by='start_date desc, creation…'를 넣어 최신 start_date 요율을 쓰게 했다 [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-16 회귀 사고: Cost Code 작업(0ce8679)에서 report_structure 헬퍼를 분리할 때 `get_computation_data`의 `@frappe.whitelist()`가 헬퍼로 잘못 옮겨져 Computation 탭이 'Method Not Allowed'로 전면 차단됐고, 같은 날 복구했다 [source: repo-git-log-part1 | as-of: 2026-07-16]
- 2026-07-13 grid-footer를 플로팅 필로 바꾸는 실험을 Packing QR·CSO에 적용했다가 CSO는 같은 날 기존 flat sticky footer로 롤백했다(clestra_sales_order_v47.css) [source: repo-git-log-part1 | as-of: 2026-07-13]

## 변경 이력: finished_items 계층 리팩터 (2026-08, repo-git-log-part1)
- 2026-08-09 finished_items의 indent_level을 트리 깊이에서 파생하게 하고 트리 연결선을 그리기 시작했다(계층 리팩터; 롤백 기준점 커밋 f9eea9bd 직후) [source: repo-git-log-part1 | as-of: 2026-08-09]
- 2026-08-10 깊이 파생 이후 회귀 4건을 고쳤고 트리 연결선 렌더 기준(행/셀, 부모→첫 자식 선)을 조정했다 [source: repo-git-log-part1 | as-of: 2026-08-10]
- 2026-08-10 인쇄 ITEMS 합산 기준을 확대했고(print_attachments.py), 2026-08-11 합산 시 부모를 인식하게 했다 [source: repo-git-log-part1 | as-of: 2026-08-11]
- 2026-08-10 SO 인쇄 Amount 대표 금액을 현지통화로 환산해 표시한다 [source: repo-git-log-part1 | as-of: 2026-08-10]
- 2026-08-11 point_value 필드를 Data에서 Link로 바꾸고 오염값 3건을 정정했다 [source: repo-git-log-part1 | as-of: 2026-08-11]
- 2026-08-11 set_warehouse를 바꾸면 factory_currency가 자동 반영된다 [source: repo-git-log-part1 | as-of: 2026-08-11]
- 2026-08-11 서브아이템 복제 시 손자 행 재부모지정, OPT-038 분류 정정, 할인 다이얼로그 중복 열림(핸들러 누적) 수정, 아이템 이동(Move) 시 서브아이템 동반 이동을 반영했다 [source: repo-git-log-part1 | as-of: 2026-08-11]
- 2026-08-11 트리 연결선을 공용 모듈(clestra_tree)로 분리하고, ⌘Z(undo 스냅샷)와 unit_price를 복원했다 [source: repo-git-log-part1 | as-of: 2026-08-11]
- 2026-08-12 CSO JS 유실 사고를 복구하고 의도한 변경을 재적용했다(b8ea840) [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-12 Price Study를 컨테이너로 인정: Custom Item을 Price Study로 등록하면 그 행이 메인 아이템이 되어 서브아이템을 받는다(사용자 확인), Option/Sub Contract는 항상 말단이다; Option/Sub Contract 행에 잘못 들어간 CSV 잔재는 자가치유한다 [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-12 이전에는 "item_type ∈ OSP_TYPES면 부모가 될 수 없다"로 고정돼, 메인 Price Study의 hw_options/sub_contract/price_study가 계산되지 않았다(~2026-08-12까지) [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-12 형제 정렬에서 부모 직속 OSP를 Leaf 등 컨테이너보다 앞에 둔다(`reorder_items_hierarchically`/`_reorder_finished_items_dfs`); Pair Door에서 Door 직속 OSP가 마지막 Leaf 뒤에 붙어 "그 Leaf의 옵션"으로 읽히던 증상이 계층 리팩터의 출발점이었다(예: SO-1K0-02376 #37) [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-12 연필 버튼으로 행 편집 폼을 열 때 폼 윗부분이 상단 고정 요소에 가려지던 문제를 form_render에서 실제 고정 요소 하단을 측정해 보정했다 [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-12 최상위(indent 0) Price Study/Sub Contract는 Width/CH를 직접 입력할 수 있다(Option은 제외); 인쇄는 `indent_level == 0 or item_type == "Leaf"` 조건으로 치수를 출력한다 [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-14 finished_items 행 드래그 시 자식이 따라오게 했다: 재도출(rederive_parent_child_by_visual_order) 전에 `_fi_pull_descendants_after`로 후손을 부모 뒤에 붙이고 idx를 1..n으로 다시 매기며, `_fi_sync_dom_order`로 화면 순서도 맞춘다; 이전에는 Door만 빠져나가 남은 Leaf/OSP의 fg_reference_id가 실제로 바뀌었다 [source: repo-git-log-part1 | as-of: 2026-08-14]

## 변경 이력: Item Search Helper·DR 불러오기 (2026-08, repo-git-log-part1)
- 2026-08-12 DR(Design Request) 불러오기 목록 누락과 DR 스크롤을 고쳤다 [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-13 DR 불러오기(pull_design_request) 다이얼로그는 직접 만든 표 → 코어 MultiSelectDialog로 바뀌었고, 체크 1건 제한(단일 선택, 전체 선택 체크박스 숨김), setters에 project/company(필터 겸 컬럼), Project 프리필을 쓴다; 기존 행이 있으면 교체 확인을 띄운다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 Item Search Helper에 item_type별 사양 필터를 넣었다: Door = door_open_type · door_set_type · transom · frame_code | door_leaf_thk · handle_direct · hinge_type, Leaf = leaf_act_status | leaf_thk | leaf_material, Panel = panel_set_type [source: repo-git-log-part1 | as-of: 2026-08-13]
- 사양 필터 드롭다운 값은 하드코딩하지 않고 서버 `get_item_spec_facets`가 실제 쓰이는 값을 많이 쓰이는 순으로 돌려준다(건수 표기 "Swing (572)"는 같은 날 제거) [source: repo-git-log-part1 | as-of: 2026-08-13]

## 변경 이력: point_value·환율·할증 (2026-08, repo-git-log-part1)
- 2026-08-13 point_value 자동선택(auto_select_point_value)에도 드롭다운과 같은 status='Active' 필터를 적용했다; 이전에는 시작일만 최신인 Inactive 요율이 자동으로 들어갔다(예: Domestic TC-DO-22-04 1.75 Inactive ↔ TC-DO-19-06 1.81 Active, Overseas TC-OV-22-04 1.75 ↔ TC-OV-19-06 2.01) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-14 point_value를 서버에서 확정한다: local_currency는 서버 validate(set_local_currency_from_company)가 채우는데 선택 로직이 클라이언트에만 있어 통화와 어긋났다(예: SO-1W0-21060-000-001-21053-00, company=Clestra Hong Kong, factory=KRW/local=HKD인데 Domestic 요율 GUMI-DO-26-01이 걸림) [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 수량 0 행 경고(행 안내·저장 확인)를 추가했다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 exchange_rate_date는 조회 기준일(오늘)이 아니라 근거 Currency Exchange 레코드의 날짜를 기록한다(`resolve_market_rate`가 rate·근거날짜·근거설명 반환; 조회는 `date <= 기준일` 최신 레코드) [source: repo-git-log-part1 | as-of: 2026-08-14]
- 환율 방향 정의: `exchange_rate_multiplier` = 1 factory 통화당 local 통화 배율이며 인쇄가 공장통화 금액에 곱해 현지통화를 만든다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 `exchange_rate`는 Currency Exchange 고시가를 글자 그대로 저장하고(검증용, read_only, 예: KRW→HKD 쌍에 HKD→KRW 고시가 180.33), 인쇄 배율은 새 필드 `exchange_rate_multiplier`(read_only, 예: 0.005545389)로 분리했다; 정방향 쌍은 둘이 같다(CNY→JPY 23.763, CNY→HKD 1.156) [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 이전에는 exchange_rate 한 필드가 인쇄 배율 역할을 해 역방향 레코드만 있는 쌍에서 마스터 숫자와 달라 보였다(~2026-08-14까지) [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 factory_over_charge_rate를 총 LM에서 파생한다: 총 LM이 임계 미만이면 할증률(%) = 임계 LM − 총 LM, 이상이면 0(예: 임계 25, 총 8.6 → 16.4%, 총 24.9 → 0.1%); 저장(before_save)과 계산(get_computation_data)이 `factory_over_charge_rate_for()`를 같이 쓰며 필드는 read_only [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 이전 factory_over_charge_rate는 doctype 기본값 0 그대로라 할증이 항상 0원이었다(61건 전부 0, ~2026-08-14까지); 라이브 53건을 정정했다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 OSP(Option/Price Study/Sub Contract) 치수 산정 기준을 dimension_rule에서 `Item.stock_uom`으로 바꿨다: LM → 부모 width 상속, `lm = width/1000 × qty`; M2 → 부모 width·height 상속, `square_m = w×h/1,000,000 × qty`; vp 행이면 `vp_amount = 측정치 × vp`, 아니면 `price_amount = 측정치 × unit_price`; 그 외 stock_uom은 dimension_rule(ALL/HEIGHT/WIDTH) 폴백 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 Codes Sum 합산 키에 LM/M2 품목의 height/width를 넣었다(MH는 height에 누적하는 구조라 제외): OSP 치수 상속 뒤 같은 코드 옵션이 폭 3250/1000/2100로 갈라졌는데 한 줄로 합쳐져 첫 행 치수만 남던 문제(SO-1W0-21060-000-001-21053-00의 KR-OPT-084) [source: repo-git-log-part1 | as-of: 2026-08-14]

## 환율 사용 규칙 (EXCHANGE_RATE_GUIDE.md, 최종 커밋 2026-08-14)
- 환율 관련 필드: Factory Currency(공장·원가 통화, 사용자 선택), Local Currency(회사 기본 통화로 자동, 수정 가능), Exchange Rate (as quoted)(`exchange_rate`, Currency Exchange 숫자 그대로, 대조용 읽기 전용), Conversion Factor (Factory → Local)(`exchange_rate_multiplier`, 현지금액 = 공장금액 × 이 값, 읽기 전용), Rate Date (Source)(`exchange_rate_date`, 근거 Currency Exchange 레코드 날짜). [source: repo-docs | as-of: 2026-08-14]
- 숫자를 둘로 나눈 이유: ECOS가 `외화 → KRW` 방향으로만 적재해 구미(KRW) 주문을 HKD로 청구할 때 마스터엔 `1 HKD = 180.33 KRW`만 있다. 사용자가 대조할 숫자는 180.33이지만 환산은 180.33으로 나눠야(0.005545389 곱하기) 하므로 따로 저장한다. 정방향 쌍(예 CNY→JPY 23.763)은 두 값이 같다. [source: repo-docs | as-of: 2026-08-14]
- 갱신·확정 시점: ① 통화를 고르면 즉시 조회해 미리보기 ② 초안 저장 때마다 오늘(수정일) 기준 최신 환율로 갱신(통화가 같고 같은 날 이미 채워졌으면 다시 조회하지 않음) ③ 제출 후 결재 대기 동안은 바꾸지 않음 ④ 워크플로가 Approved로 바뀌면 결재 일자 기준으로 확정(최종값). [source: repo-docs | as-of: 2026-08-14]
- 결정 우선순위: ① 공장=현지 통화면 1 ② 기간·통화쌍에 맞는 활성 [[doctype-exchange-rate-hedge]]가 있으면 그 고정 환율(시장 요율 무시) ③ [[doctype-currency-exchange]] 시장 요율 — 정방향(from=Factory, to=Local) 기준일 이하 최신은 고시가=배율, 역방향만 있으면 고시가는 그대로 두고 배율만 1/환율, 둘 다 없으면 실시간 환율을 조회해 Currency Exchange 레코드를 자동 생성 ④ 그래도 없으면 환율을 덮어쓰지 않고 필드 아래 안내("No exchange rate found")를 띄우며 Currency Exchange나 헤지를 수동 등록해야 한다. [source: repo-docs | as-of: 2026-08-14]
- 환율을 사람이 직접 정하는 결정은 주문서가 아니라 Exchange Rate Hedge에서 관리한다(기간·사유가 함께 남도록). 주문서의 Exchange Rate는 직접 수정할 수 없다. [source: repo-docs | as-of: 2026-08-14]
- 제출·최종 결재 때 확정된 환율은 주문서 타임라인 코멘트에 "Exchange rate 180.33 (factory→local factor 0.005545389), as of 2026-08-12. Source: 2026-08-12-HKD-KRW-Selling-Buying (1 HKD = 180.33 KRW)" 형식으로 기록되고, 초안 단계 변경은 문서 버전 이력으로 본다. [source: repo-docs | as-of: 2026-08-14]
- 통화가 다른데 환율이 1로 나오면 요율을 찾지 못한 경우다. [source: repo-docs | as-of: 2026-08-14]

## 승인 워크플로 "Clestra Sales Order Approval" (권한 워크시트 기준)
- 상태 흐름: Draft → Submitted → Reviewed → Approved, 분기 Rejected / Cancelled [source: artifact-permission-worksheet | as-of: 2026-07-31]
- Draft —Submit→ Submitted는 Design User, Submitted —Review→ Reviewed와 Submitted/Reviewed —Approve→ Approved는 Sales Order Approver, Submitted/Reviewed/Approved —Reject→ Rejected와 Approved —Cancel→ Cancelled는 Design Manager가 기본 역할이다 [source: artifact-permission-worksheet | as-of: 2026-07-31]
- CSO는 제출형(submittable) 문서라 Submit / Cancel / Revise(Amend) 권한이 적용되며, 2026-07-31 사용자에게 문서별 User/Role 권한 배정을 받는 워크시트가 만들어졌다([[artifact-permission-worksheet]]) [source: artifact-permission-worksheet | as-of: 2026-07-31]

## 원천 데이터와 자동화 (Netflix Seoul 검증)
- [[netflix-seoul]] SO의 실제 원천은 설계 DWG가 아니라 설계팀 엑셀 `(선제작)Netflix Seoul.xlsx`의 차수별 시트이며, SO의 Zone(`zone_name`)은 공간이 아니라 발주 차수다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 02373의 CSO는 7건(승인 5, 취소 2 — 취소분은 각각 -01 개정본으로 대체)이고 1차분 SO-2373-01은 [[one-clestra]] SO(SOR202607-0040)에만 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 도면 태그로 채울 수 있는 행 필드는 `width`, `leaf_height`, `handle_direct`, `under_cut`, `planned_qty`, `color`이고, `zone_name`, `remark`, 프로파일·비드 정척 수량은 도면에서 채울 수 없다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 2026-12-14 전체 CSO는 1,043건이며 Clestra Korea로 회사가 제한된 읽기 전용 API 계정에는 191건이 보인다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 변경 이력: Job ID 변경·이름 재키잉
- CSO 이름 형식: `SO-{mpr}-{job_id}-{contract_no}-{sub_no}-{serial_no}-{revision_no}`; job_id는 `fetch_from(project.job_id)`+reqd라 Project 저장만으로는 따라오지 않는다 [source: repo-git-log-part2 | as-of: 2026-09-23]
- 0a77901a: `rename_for_job_id(project_names, new_job_id, old_job_id=None)`(@whitelist) — Project Job ID 변경을 Draft(docstatus 0) CSO 이름·job_id·SO Archive Index가 따라간다; 제출/취소본은 이유와 함께 skipped [source: repo-git-log-part2 | as-of: 2026-09-23]
- 0a77901a 시점 라이브에 이미 2건이 어긋나 있었다(PROJ-1P0-60014-000-001의 자식, Project job 50018 vs 이름 60014) [source: repo-git-log-part2 | as-of: 2026-09-23]
- a2b33f62: 적대적 검토(3관점, 확정 9건) 반영 — rename이 코어 권한 검사에 걸려 조용히 skipped되던 문제(Project를 옮길 수 있는 Projects Manager/User, Sales Manager/User 4개 역할은 CSO write가 없음)를 `rename_doc(ignore_permissions=True, show_alert=False)`로 고치고, 대신 함수 머리에서 Project write를 요구; 개정 키 충돌 차단·문서 단위 롤백·오류 로그 추가 [source: repo-git-log-part2 | as-of: 2026-09-23]

## 변경 이력: Leaf·astragal
- 081fdd82: finished_items에 `astragal`(Select Y/N, 기본 Y, hidden) 추가 — Leaf 폭 수식(KR AL40T/44T, TC AL40T)은 astragal == "Y"/"N"으로 분기하는데 SO에 필드가 없어 변수가 항상 None이라 Pair 도어 폭을 못 냈다(같은 입력에 astragal="N"이면 851) [source: repo-git-log-part2 | as-of: 2026-09-23]
- 081fdd82: 서버 before_save에서 Leaf 계산 전에 `_sync_astragal_from_dhs` — 행의 door_hw_spec(DHS).astragal이 N으로 저장돼 있을 때만 N, 그 외 Y [source: repo-git-log-part2 | as-of: 2026-09-23]

## 재시작 통보로 본 변경 (Account 세션 관찰)
- 2026-12-03 `clestra_sales_order.py` 변경: 제출(submit)할 때 품목 행을 출력물 Zone 순서로 한 번 정렬한다(세용님 승인). [source: session-account | as-of: 2026-12-03]
- 2026-12-03 FB-00357(커밋 `db77280d`): 인쇄 Summary 색상 변경. [source: session-account | as-of: 2026-12-03]

## 변경 이력: DR 대시보드
- c03651dd: CSO 목록 상단 Design Request 대시보드에서 링크(`source_design_request`) 없는 DR을 (mpr, job_id, contract_no)로 매칭하던 것을 Project로 매칭하게 했다 — 이 조합은 Project를 가르지 못한다(라이브 201조합, 99999 외 198); 제보: 주문이 없는 AMAZON(AWS)_8F(DR-1K0-99999-000-01, 09-28 승인)가 'Completed'로 보였다 [source: repo-git-log-part2 | as-of: 2026-09-29]
- ff410edd: DR 대시보드 Status를 `Design Request.so_status`에서 그대로 읽고, CSO를 찾아 매번 계산하던 코드와 번호/Project 추정 폴백을 지웠다(사용자 결정) — c03651dd의 Project 매칭은 같은 날 대체됐다 [source: repo-git-log-part2 | as-of: 2026-09-29]
## 변경 이력 (Formula Library 세션이 본 배포 통보)
- 2026-11-23 커밋 35e0eeb9: CSO 승인 시 [[doctype-project]]의 납품 제품을 채운다(Sales Order 세션, restart만) [source: session-formula-library-part1 | as-of: 2026-11-23]
- 2026-11-23 커밋 b040e66f(FB-00346), 2026-11-24 da7aa4f2(FB-00347), 2026-11-24 f3a0ab1c(FB-00350)로 `clestra_sales_order.py`가 배포됐다(migrate 없음) [source: session-formula-library-part1 | as-of: 2026-11-24]
- 2026-11-25 커밋 5507719a(FB-00351): 제품 행이 없는 SO의 제출(submit)을 막는다(`clestra_sales_order.py` 3줄) [source: session-formula-library-part1 | as-of: 2026-11-25]
- 2026-11-26 [[session-eclestra-main]]이 `Clestra Sales Order Attachment`(자식표)에 `file_category` 필드를 추가했다(JSON 4 = DB 4) [source: session-formula-library-part1 | as-of: 2026-11-26]

## hooks.py doc_events (2026-12-14 기준)
- `before_insert` → `codification.assign_serial_to_sales_order`: 회사(발행국)+공장 기준으로 다음 가용 Serial No를 자동 지정한다(Project Codification Asia); SO autoname에 serial_no가 들어가므로 이름 생성 전에 해야 하며, Revision(같은 job_id+contract+sub)은 원 주문의 serial을 재사용한다 — [[code-project-number]] [source: repo-hooks | as-of: 2026-12-14]
- `after_insert` → `codification.bind_serial_to_sales_order`: Serial No 레지스트리 행에 SO 정보 스냅샷 + 바인딩(고유성 강제) [source: repo-hooks | as-of: 2026-12-14]
- `on_trash` → `codification.release_serial_on_trash`: 다른 revision이 없으면 serial을 해제(Available)하고, 있으면 최신 revision으로 다시 지정한다 [source: repo-hooks | as-of: 2026-12-14]
- `on_update` → `clestra_app.drawing_converter.pipeline.run`(첨부 DWG/DXF 도면을 인쇄용 PNG로 자동 변환·캐싱, 무거우면 자동 enqueue — [[drawing-automation]]) 그리고 `codification.refresh_serial_snapshot`(SO Archive Index 열 갱신: 첫 Zone·Computation 합계·Door·승인일 — [[doctype-so-archive-index]]) [source: repo-hooks | as-of: 2026-12-14]
- `on_update_after_submit` → `codification.refresh_serial_snapshot` [source: repo-hooks | as-of: 2026-12-14]
- `on_change` 3개(순서대로): `billing_master_preview.on_cso_workflow_change`(Approved 진입 시 [[doctype-billing-master-preview]] 백그라운드 생성), `design_request.on_cso_change`(연결된 [[doctype-design-request]]의 SO Status 갱신, 링크·docstatus가 바뀐 경우만), `pcs.on_source_change`(이 프로젝트의 예산서 [[doctype-pcs]]에서 승인 전 단계를 백그라운드 갱신) [source: repo-hooks | as-of: 2026-12-14]
- `after_delete` → `design_request.on_cso_after_delete`: on_change는 행을 지우기 전에 불려 지워질 주문이 아직 보이므로 삭제 뒤 최종 SO Status를 다시 계산한다 [source: repo-hooks | as-of: 2026-12-14]
- daily 스케줄 `codification.notify_serial_integrity`가 CSO ↔ Serial No 정합성을 스캔한다(32099·22041이 몇 주 뒤 사용자 제보로 발견된 것이 계기) [source: repo-hooks | as-of: 2026-12-14]
- `doctype_js`의 `drawing_annotation_forms_v7.js`(주석 도면 미리보기), `app_include_css`의 `clestra_sales_order_v47.css`, `clestra_tree_lines_v1.js`(finished_items 트리 연결선) [source: repo-hooks | as-of: 2026-12-14]
- PCS `on_change` 훅은 2026-11-30 Quotation 세션이 CSO on_change 목록 끝(BMP 훅 뒤)에 추가했다; SO 저장 때 연결된 PCS를 찾아 저장 뒤 갱신을 큐에 넣으며, 조회·큐 넣기가 실패하면 SO 저장도 실패한다 [source: session-pbm | as-of: 2026-11-30]
- [[doctype-project-billing-master]]가 `billing_status`를 `frappe.db.set_value`로 직접 써서 이 on_change 훅들은 PBM의 청구 상태 변경으로는 돌지 않는다 [source: session-pbm | as-of: 2026-12-01]

## PBM과 맞닿은 SO 동작 (PBM 세션 관찰)
- SO 인쇄는 Zone별로 묶어 보여 주고 PBM은 SO 행 번호 순이라 같은 품목이 다른 번호로 보였다; 사용자 요청 "승인할 때 한 번만 재정렬하는 방식으로 수정해달라고 SO 세션에 전달해주세요."에 따라 Sales Order 세션이 제출 시 Zone 순서 정렬을 배포했다(커밋 eb3e184c) [source: session-pbm | as-of: 2026-12-03]
- 배포 뒤 승인된 SO 4건 모두 행 순서가 인쇄물 Zone 순서와 같고 PBM으로도 그 순서로 들어오는 것을 확인했다(보드 91 Done) [source: session-pbm | as-of: 2026-12-03]
- Pair 도어 Leaf의 "Equal W"(`equal_leaf_w`, Leaf 폭 = Door 폭 / 2) 체크는 08-21 Sales Order 세션이 추가했고 PBM Leaf 행으로 복사된다; 2026-12-14부터 PBM BOM 전개에서는 이 값이 BOM 필터로 쓰이지 않는다(FB-00363, [[bom-explosion]]) [source: session-pbm | as-of: 2026-12-14]
- 자식 표 `tabSales Order Finished Items`에는 `fg_reference_id`와 `equal_leaf_w`가 있고 `door_set_type` 컬럼은 없다 [source: session-pbm | as-of: 2026-12-14]
- 2026-12-01 Sales Order 세션 재시작으로 [[doctype-so-scan]] 열람이 Clestra Korea 직원으로 제한됐고, 같은 날 두 번째 재시작으로 User의 회사·다중 회사 값을 System Manager만 바꿀 수 있게 됐다 [source: session-pbm | as-of: 2026-12-01]

## 변경 이력: 워크플로·검색·회사 판정
- 66bc53fd: Submit 버튼 클릭 시 확인 창(frappe.confirm) — DR과 같은 clestra.workflow 블록, Yes면 코어 핸들러(필수값 검사 → before_workflow_action → apply_workflow) 그대로 [source: repo-git-log-part2 | as-of: 2026-10-02]
- fc3ee3cb: Item Search Helper의 Door 사양 필터가 통째로 안 뜨던 문제 수정 — 목록의 `hinge_type`은 Item에 없는 필드였다(실제 `frame_hinge_type`: Butt/Pivot/Floor); 2026-08-13 cf27a467부터 깨져 있었고, 없는 필드는 건너뛰게 했다 [source: repo-git-log-part2 | as-of: 2026-10-02]
- 1ceb8288: 품목 `app_country` 판정 기준을 SO country(배송국)에서 주문 회사(Company.abbr)로 바꿨다(사용자 지정) — Singapore 주문에 KR 전용 품목이 들어간 사례(31027-00); item_code 드롭다운·Load more·Item Search Helper·이름 검색·번들 추천 등 6곳이 so_company를 보낸다 [source: repo-git-log-part2 | as-of: 2026-10-08]
- 1ceb8288: 검색 목록만 거르고 코드를 직접 입력·붙여넣으면 Link 검증이 품목 존재만 봐서 들어왔다 — 입력 즉시(`_fi_item_country_ok`)와 저장 때(`_check_item_countries`, validate) 막는다 [source: repo-git-log-part2 | as-of: 2026-10-08]
- 7ec964b4: app_country 회사 코드는 abbr 그대로 쓰고 Clestra K.K.만 매핑 `APP_COUNTRY_CODE_BY_ABBR = {"KK": "JP"}`(사용자 지정; 일본 품목은 app_country가 JP로 적혀 있음) — 국가 코드 폴백은 뺐다; 라이브 위반은 31027-00 5행뿐 [source: repo-git-log-part2 | as-of: 2026-10-08]
- 9a8c5421: item_code Load more·품목명 검색·묶음 추천도 공장 판정 공용 함수 `_item_company_for_warehouse`(GUMI·TC·PUNE)를 쓴다 — GUMI·TC만 아는 사본 때문에 PUNE 창고 주문에서 company=''로 전체 6,653개(인도 162개) 품목이 섞였다 [source: repo-git-log-part2 | as-of: 2026-10-15]

## 변경 이력: Zone
- 494510f7: Project를 바꿔도 품목 행의 Zone(zone_name·zone_selected)을 지우지 않는다 — Zone이 Project 소속이던 시절 코드; 지금 Zone은 문서의 zone_summary(고유 id)에 속해 Project와 무관하다; 사례 SO-3K0-01892-006-006-01239-01(취소·Amend 후 Project 005→006 변경으로 2행이 숨고 재입력해 Codes Sum 두 배) [source: repo-git-log-part2 | as-of: 2026-10-06]
- 8878ccd3: Zone 밖 품목 행 안전장치 — 서버 `_place_rows_without_zone`(before_save, Zone 집계 전)이 부모 행 Zone이 유효하면 그 Zone, 아니면 Zone이 하나뿐일 때 그 Zone에 넣고, 화면 `_fi_stray_zone_alert`가 남은 행을 상단에 알리고 'Move to {Zone}' 버튼 제공(Draft만) [source: repo-git-log-part2 | as-of: 2026-10-06]
- 8878ccd3 배경: Zone이 비었거나 없는 Zone을 가리키는 행은 그리드·인쇄 ITEMS에서 빠지는데 Codes Sum·LM/㎡·VP 합계에는 잡혀 인쇄물과 금액이 어긋났다(01239-01) [source: repo-git-log-part2 | as-of: 2026-10-06]
- ff9e2717: Zone Delete 오인 삭제 방지 — 버튼 이름 Delete → Delete Zone, 품목 행이 체크돼 있으면 Zone 삭제를 막고 그리드 Delete 안내, 확인 문구에 Zone 이름과 지워질 품목 수; 사고: 21072-01에서 빈 행을 지우려다 Zone 툴바 'Delete'를 눌러 Zone과 품목 18행이 함께 지워졌다 [source: repo-git-log-part2 | as-of: 2026-10-29]

## 변경 이력: 할인
- c91af7cc: Manufacturer Discount를 규칙으로 기록 — 숨김 JSON 필드 `manufacturer_dc_rules`에 Apply 시 {범위, 요율, Product Type}을 순서대로 기록(같은 범위는 교체, 마지막 규칙이 이긴다, 0 = 제거), 범위 판정 `_mfr_dc_scope_match`를 다이얼로그·자동 적용·서버가 공유, 새 행은 품목 선택 후 규칙 요율(`_mfr_dc_rule_rate`), 기존 행은 개별 수정 존중 [source: repo-git-log-part2 | as-of: 2026-10-12]
- c91af7cc 배경: 할인 요율을 Apply 시점에 있던 행에만 찍어 그 뒤 추가한 행이 0%로 남았다(SO-1V1-11984-000-003-42505-00: 적용 뒤 추가한 35행을 -01에서 다시 15%) [source: repo-git-log-part2 | as-of: 2026-10-12]
- 8b82cee8: Sub Contract(외주) 행은 Manufacturer Discount를 받지 않는다 — 서버 before_save가 SC 행 manufacturer_dc = 0, 화면은 품목 선택 시 0·Edit Price and Discount 요율 칸 읽기 전용; Add Sub Item·복제가 부모 요율(15%)을 복사해 31023-04의 SC 3행에 할인이 붙었고, 일괄 적용 'All Items (without SC)'는 외주를 건드리지 않아 남았다(라이브 할인 붙은 외주 53행 전부 부모 요율 복사) [source: repo-git-log-part2 | as-of: 2026-10-14]
- 5b0ccacf: 외주 할인이 남은 초안은 열 때(refresh) SC 행 manufacturer_dc를 0으로 고치고 자동 저장한다(쓰기 권한 있는 Draft만) — 예: AD03_G 할인 26,100이 그대로 보이던 31023-04 [source: repo-git-log-part2 | as-of: 2026-10-14]
- b504d02d: VP를 가진 Option·Price Study는 Manufacturer Discount 0%로 두지 않는다 — 0%로 남은 VP 옵션/PS의 자식은 부모(Door·Leaf·Panel까지 위로) 요율, 최상위는 주문 요율(할인 받은 행들의 요율이 하나일 때만)을 서버 before_save에서 채우고 초안은 열 때 채워 자동 저장; 사례 31027-00/-01: 새 최상위 행이 외주 0%를 복제해 KR-PS-350만 0%, 할인율 9.672% [source: repo-git-log-part2 | as-of: 2026-10-20]

## 변경 이력: 2026-08 중순 — 개정·가격표·Equal W·인쇄 (repo-git-log-part1)
- 2026-08-14 `2c982ce9` 즉시 개정: 승인된 주문에 PBM이 걸려 있어도 개정(Revise)·반려를 막지 않고, before_cancel의 `_cancel_related_billing_masters`가 sales_order로 연결된 docstatus<2 PBM을 모두 취소하고 cancel_reason을 남긴다(Draft PBM은 Document.cancel()이 안 돼 docstatus를 직접 2로) [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 이전에는 PBM이 걸린 승인 주문의 개정·반려가 차단돼 사용자가 PBM을 먼저 손으로 취소해야 했다(~2026-08-14까지); 당시 라이브 PBM 195건이 모두 Draft였다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 말단 행(Option/Sub Contract 등, 자식을 못 받는 행)을 드래그하면 바로 위의 '자식을 받을 수 있는' 행이 부모가 된다(Door와 Leaf 사이 → Door의 자식, Leaf A 밑 → Leaf A의 자식, Leaf B 밑 → Leaf B의 자식); Move Under 버튼은 숨겼다; 컨테이너 행(Door/Panel/Leaf/Price Study)은 기존 규칙 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 clch_type/base_type 드롭다운을 [[doctype-selection-library]]의 제품 적용범위(새 자식 표 Selection Library Product Type)로 거른다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 clch_type → ceiling_visible, base_type → base_visible_h에 Selection Library.numeric_value를 자동 입력한다(CSO finished_items·zone_summary, DR dr_finished_items); fetch_from을 쓰지 않은 이유는 수기 값 보존(ceiling_visible: clch_type 지정 907행 중 592행이 numeric_value와 다름, base_visible_h: 868행 중 538행) [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 Codes Sum에서 자식 OSP 행의 LM/M2는 0으로 잡는다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-17 일반 단가(get_calculated_price standard_rate)를 공장 창고별 가격표에서 조회한다: TC → Standard Selling CN(CNY), GUMI → Standard Selling KR(KRW), PUNE → Standard Selling IN(INR), 매핑 없는 창고(판매법인 창고 등)는 KR 기본 [source: repo-git-log-part1 | as-of: 2026-08-17]
- 2026-08-17 이전에는 "Standard Selling KR" 하드코딩이라 Taicang 창고 문서에서 CNY 가격만 있는 하드웨어 단가가 0으로 나왔다(예: TC-S-HW-221 239, TC-S-HW-143 402, TC-S-HW-016 159 CNY) [source: repo-git-log-part1 | as-of: 2026-08-17]
- 2026-08-18 인쇄 Amount 헤더에 할인율을 붙인다("2. Discount Cost (15%)"): 행별 manufacturer_dc가 한 종류일 때만 붙이고 섞이면 비운다(라이브 할인 문서 16건은 모두 한 종류), '%g' 형식 [source: repo-git-log-part1 | as-of: 2026-08-18]
- 인쇄 format_data는 중첩 JSON이라 삽입 문자열의 줄바꿈을 리터럴 `\n`으로 넣어야 하며, 실제 개행을 넣으면 json.loads가 깨져 인쇄 전체가 500이 된다(2026-08-18 작업 중 한 번 발생) [source: repo-git-log-part1 | as-of: 2026-08-18]
- 2026-08-20 set_warehouse가 'All Warehouses - PUNE'이면 finished_items item_code 검색과 Item Search Helper가 Item.company='Clestra India'로 한정된다(라이브 310건); 창고→회사 매핑을 `FI_ITEM_COMPANY_BY_WAREHOUSE` + `_item_company_for_warehouse`로 통합 [source: repo-git-log-part1 | as-of: 2026-08-20]
- 2026-08-20 VP 재동기화(_resync_leaf_vp) 대상을 Door/Leaf/Panel로 넓히고 치수가 하나라도 있으면 재조회한다(예: dimension_rule=WIDTH인 IN-MP-KLP30); 치수 없는 부속(BRK-2W-SET 등)은 vp가 비었을 때만 — 이전에는 Leaf이고 height·width가 둘 다 있을 때만 돌아 vp=0이 굳었다 [source: repo-git-log-part1 | as-of: 2026-08-20]
- 2026-08-21 인쇄 ITEMS: 같은 부모 밑 자식 행(Leaf/Option/Sub Contract)은 병합하지 않는다 — 자식 planned_qty는 부모 수량이 전파된 파생값(_sync_child_qty_to_parent)이라 합산은 중복 계상이다(신고 건 SO-1G0-61282-000-003-32118-00 zone 'R&S (GF)' 12행이 8행으로 합쳐짐) [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-21 인쇄 ITEMS: 품목이 지정되지 않은 행은 출력하지 않는다(데이터는 그대로; 라이브 12문서 25행); 표 마감선은 더미 행 대신 표 자체 border-bottom 1.5px [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-21 Pair Door의 Leaf subrow에 'Eq.W'(Equal W) 체크박스: 체크하면 row.equal_leaf_w에 저장하고 Leaf width = 부모 Door width / 2; 부모 Door가 Pair일 때만 보이고(판정 Item.door_set_type, get_effective_dim_rules 반환), 제출본에서는 disabled [source: repo-git-log-part1 | as-of: 2026-08-21]
- equal_leaf_w 필드는 이미 Sales Order Finished Items · Design Request Finished Items · BOM Creator Item에 있었다(Check); 2026-08-21부터 체크/해제가 같은 Door·같은 깊이의 Leaf 형제 모두에 전파되며 해제 시 폭은 그대로 둔다 [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-21 `_DIM_RULE_CACHE` 일괄 적재(apply_all_dimension_rule_readonly)가 dimension_rule/include_lm만 담아 stock_uom·door_set_type이 빠졌던 결함(Equal W 미표시, OSP 치수 미리보기 폴백)을 고쳤다 [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-21 Single Door에 Leaf가 2장 이상이면 경고한다(화면 토스트 + 제출 시 서버 orange msgprint); 사례 SO-1G0-99995---32186-02/-01의 Single Door TC-MP-P1B-C26-4054-B에 Active/Inactive 두 장(입력 오류) [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-24 Serial 슬롯은 주문의 당해 연도 + 공장(레거시 행 factory)이 맞을 때만 유효하다(`_slot_matches`; pool 행은 공장 검사 제외, amended_from 개정본은 원본 슬롯 승계로 면제); Job 61056 사고: 2024년 Gumi 레거시 행(31082)이 2026년 Taicang 주문의 개정 슬롯으로 배정돼 공장이 처리할 수 없었다 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-24 개정본 삭제 시 시리얼 슬롯이 잘못 풀리던 문제(release_serial_on_trash의 year 문자열·int 비교)와 revision_change_report에서 자식 테이블 변경이 빠지던 문제를 고쳤다 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-24 개정본은 최초 승인 환율·배율·기준일을 승계한다(`_original_exchange_rate()`; 원본에 배율이 없거나 통화쌍이 바뀌면 평소대로 조회) — 이전에는 개정마다 시세를 다시 잡아 21053 주문 인쇄 금액이 00 180.33 / 01 181.0 / 03 176.55로 달라졌다 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-25 PUNE 창고 VP 가격표 매핑을 추가했다(IN-OPT-137 VP 57이 조회되지 않던 문제); 공장별 가격표 매핑은 STANDARD_PRICE_LIST_BY_WAREHOUSE와 같은 dict 형태 [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-25 Auto Drop Seal이 'Other'면 화면(Hardwares 탭)·인쇄(HARDWARE SPECIFICATIONS, get_hw_spec_summary) 모두 실제 제품명(other_auto_drop_seal)을 보인다(라이브 13건 중 9건이 제품명 보유) [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-25 Door의 handle_direct 변경을 그 Door의 Leaf 자식에 전파한다(`_fi_propagate_handle_to_leaves`; Pair Door는 공장이 LH/RH를 하나씩 잡으므로 제외, Option/Sub Contract 자식 제외) + 제출 시 불일치 경고; 당시 불일치 102행 중 100행이 Single 부모였다 [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-25 VP Table.unit이 M2/LM인 품목은 VP 금액에 면적·길이를 곱한다(Door/Panel/Leaf 제품 행 포함; 예 KR-OPW-KR-AL-IPD-1200 2722×1200 = 3.27㎡ × 4,490 = 14,682, 이전엔 4,490); 판별은 VP Table.unit(M2 138행/LM 327행/EA 156,973행), get_effective_dim_rules의 vp_measure를 서버(_apply_vp_unit_amounts)와 그리드(_fi_vp_amount)가 공유; 측정치는 소수 2자리(이후 2026-09-17 3자리로 변경) [source: repo-git-log-part1 | as-of: 2026-08-25]
## 변경 이력: 2026-08-26~27 — Serial·Sub No 정합성 (repo-git-log-part1)
- 2026-08-26 `5ec6b6e1` SO-1G0-61275-000-002-32099-00을 serial 32201로 재발행했다: One Clestra P&G 주문(job 61275, sub 002, rev 00~03)이 쓰는 serial 32099를 eClestra 문서가 같이 써 공장이 처리하지 못했다; `_is_revision_of`가 mpr+job+contract+sub가 같으면 '같은 주문의 개정'으로 보고 OC 슬롯을 일부러 재사용했는데 이후 sub_no가 002→004로 바뀌어 근거가 사라졌다 [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `2a4543d0` `_guard_name_key_fields`: 제출본은 이름 키 필드(mpr/job_id/contract_no/sub_no) 변경을 막고(Amend 유도) Draft는 이름을 필드에 맞춰 rename한다; `_resync_serial_registry`는 Draft에서 serial 근거가 바뀌면 레지스트리 예약도 옮기고 남의 예약(OC 레거시/다른 주문)이면 새 번호를 발급한다; 정합성 일일 스캔 추가(당시 이름·필드 불일치 라이브 19건) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `6696bbae` SO-1W0-21058-000-001-22041-00 → SO-1W0-21058-000-001-22045-00 재채번: One Clestra가 22041을 SOR202608-0052(job 11299)로 따로 채번해 다른 job·project·고객 주문과 충돌; OC가 22041을 갖고 레지스트리 2026-22041→2026-22045, BMP-HK-26-001 헤더 serial_no도 22045로 [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `e811a3ad` One Clestra serial 승계 폐지(사용자 결정 2026-08-26): MPR+Job+Contract+Sub가 같아도 신규·복제 문서는 항상 새 Serial No를 받는다; `_find_revision_row`는 amended_from이 있는 개정본에만 동작; 근거 사고는 31082(2026년 Taicang 주문이 2024년 Gumi 행을 물음)와 32099 [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 이전에는 MPR+Job+Contract+Sub가 같으면 One Clestra 레거시 행의 serial을 이어받았다(OC 주문을 eClestra에서 이어 쓰라는 취지)(~2026-08-26까지) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `535baed9` 정합성 스캔이 CSO↔One Clestra 번호 충돌도 잡는다: 키가 같은 '승계형' 8건과 키가 다른 '충돌' 10건을 나누고 알림은 충돌만 [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `9e9db5a0` on_update에서 rename한 뒤 self.name을 새 이름으로 맞춘다(키 필드 변경 Draft 자동 rename 이후 'Could not find Reference Name'으로 저장이 롤백되던 문제, SO-1G0-62002-000--32202-00) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `9ba3d822`·`079c3e2b` Sub No가 비면 기본값 '001'로 채운다(화면: 신규에서 Project 선택 시, 서버: Draft validate·before_insert) — Duplicate/copy_doc 문서가 빈 Sub No로 저장이 막혔다(라이브 40건); 채워지면 이름의 빈 구간도 메워진다(SO-3J0-30058-013--12071-00 → SO-3J0-30058-013-001-12071-00) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `c0f7c093` serial 재예약 시 화면 필드 serial_slot도 함께 옮긴다(라이브 6건이 옛 slot을 가리킴) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-27 `1d5f8af9` Sub No 자동 채번: 신규 SO에서 Project를 고르면 같은 (MPR, Job, Contract)의 다음 Sub No를 One Clestra 발행분까지 세어 채운다(취소·반려분도 사용으로 셈, 못 정하면 001); 검증 02276→003(OC만), 30543→004(CSO만), 61056→003(양쪽), 새 job→001 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `df4b4edf`·`e7cb23f1` serial 슬롯을 풀 때(문서 삭제 release_serial_on_trash, 재예약 _release_serial_row) job_id/sub_no/rev_no/project 스냅샷도 비운다(레거시 One Clestra 행은 예외) — [[doctype-so-archive-index]] 목록에서 배정된 것처럼 보였다(라이브 8행) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-09-02 `3f12a35f` Duplicate 시 MPR+Job+Contract+Sub 키가 이미 쓰였으면(CSO·One Clestra SO 모두 확인) Sub No를 다음 번호로 재발행하고 알린다(개정본 제외; 검증 006/12079 복제 → 007/12080); `423e4f84`·`6bd88bde` Duplicate 화면에서 원본 Serial No/Sub No를 비우고 peek_next_serial/next_sub_no로 미리보기를 채운다(copy_doc onload 콜백) [source: repo-git-log-part1 | as-of: 2026-09-02]
- 2026-08-31 `d52a5c93` 개정본에 직전 승인자 도장이 따라오던 문제: before_insert에서 제출·검토·승인 도장 6개 필드를 비운다(코어 copy_doc은 amend일 때 no_copy를 무시) [source: repo-git-log-part1 | as-of: 2026-08-31]

## 변경 이력: 2026-08-26~09-10 — VP·Codes Sum·인쇄 금액 (repo-git-log-part1)
- 2026-08-26 `f090c549` VP Table에서 height_from/to(또는 width_from/to)가 둘 다 0인 축은 '그 축은 보지 않는다'로 처리한다(`_vp_axis_open`); 이전엔 범위 비교로 VP가 0으로 떨어졌다 — NO-DOOR-FRAME/NO-LEAF-AL 같은 공제 품목이 모두 이 형태(라이브 136건), 예 KR-ACUERA-L-KR-CCHANNEL-WELD 0→84 [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `8b0dbc6b` 음수 VP(공제 옵션, 예 TC-OPT-066 -119, 7품목)를 정상값으로 통과시킨다(get_calculated_price·get_computation_data AA10 내역의 판정을 > 0에서 != 0으로) — 라이브 137행(취소본 제외 62행)에서 값이 안 보였다 [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `d92db166` 인쇄 Amount: cost_code가 없어 어느 그룹에도 안 든 금액을 '5. Sub Cost (Group D)'에 합산한다(라이브 미분류 32품목 모두 Sub Contract); 이전엔 G-Total Cost가 그룹 A~D 합계뿐이라 빠졌다(SO-3G0-99999-001-112-32195-00 0원 → CNY 402) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `b1e49f04` Codes Sum 병합에서 LM/M2/MH 행의 수량·금액이 빠지던 문제 수정(TC-OPT-039 6+1행이 6으로; SO-1V2-17794-000-001-42496-00 제보; 라이브 35줄) — vp_amount 총액은 영향 없음 [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `cbddd883` 최상위 Price Study/Sub Contract 행도 Item.dimension_rule(ALL/HEIGHT/WIDTH)을 지킨다; 비었거나 NONE이면 둘 다 열어 둔다(라이브 79행 중 74행); 예 KR-PS-265(HEIGHT) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-27 `aeec235d` VP 요율 단위 MH(미터-높이)도 금액에 높이를 곱한다(KR-P81-KT1F-METER 높이 2000, VP 5/MH → 10); VP Table unit MH 307행, 영향 라이브 2건 2행 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-28 `da7f663d` 최상위 OSP 행의 L/M·㎡가 0으로 남던 문제(Item.include_lm을 켜도 zone L/M에 안 잡힘; SO-3K0-01913-033-057-01198-00 KR-PS-325/327) — `_osp_measured_row_names`에 indent>0 조건 [source: repo-git-log-part1 | as-of: 2026-08-28]
- 2026-08-28 `b1913748` Codes Sum 병합 키에 MH 품목도 치수를 넣고 병합 시 height 누적을 없앴다(KR-P85A-F-STRIP h=3007 36개와 h=2400 2개가 한 줄로 합쳐졌다); MH는 이제 man-hour가 아니라 미터-높이 요율 [source: repo-git-log-part1 | as-of: 2026-08-28]
- 2026-09-04 `78cb4a92`·`c7b2c034` VP 단위 판정 우선순위: VP Table.unit → Item Price(currency='VP').uom → Item.stock_uom; 최상위 OSP 행도 단위 환산(KR-PS-242 Price Study·MH·ch 6400: 6 → 38.4) [source: repo-git-log-part1 | as-of: 2026-09-04]
- 2026-09-07 `12d47676` 인쇄 ITEMS 헤더 L/M·㎡에서 OSP 자식(indent>0)을 뺀다(21060: Summary 7.58 / ITEMS 15.16 → 둘 다 7.58) [source: repo-git-log-part1 | as-of: 2026-09-07]
- 2026-09-09 `e3c6b6b7`·`b1031584` stock_uom=EA인 OSP 자식은 치수를 곱하지 않고 개당 계산한다(서버 osp_measure_spec·화면 _osp_measure_spec 동일) — 같은 KR-PS-338이 최상위 1,262 / 자식 3,565로 갈렸다; dimension_rule은 치수 축이지 요율 단위가 아니다 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-09 `a5b1454f` grand_total_vp를 서버 calculate_totals에서도 확정한다(01177: 행 3,741 / 헤더 3,732로 어긋남) [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-10 `c808e4e1`·`9ad8bc9f` Codes Sum VP를 치수 단위일 때만 {vp}/M2·/LM·/MH로 표시(인쇄 7pt 회색, 화면 0.8em); get_effective_dim_rules가 vp_unit 라벨을 함께 보내고 vp_measure를 그 라벨에서 파생 [source: repo-git-log-part1 | as-of: 2026-09-10]
- 2026-08-28 `1de929e0` 딜러 사본 인쇄(Dealer Copy): Print Settings에서 체크 → VP 선택 → View Dealer Copy; 저장된 point_value는 그대로 두고 인쇄 계산만 대체 VP로(`effective_point_value`), 옵션은 db_set(update_modified=False)로 기록해 제출본에서도 쓴다; alt_point_value는 같은 공장 + Active [[doctype-point-value]]만 [source: repo-git-log-part1 | as-of: 2026-08-28]

## 변경 이력: 2026-08-26~09-10 — 표시 높이(ceiling_visible/base_visible_h) 규칙 변천 (repo-git-log-part1)
- 2026-08-26 clch_type/base_type → 표시 높이 자동 입력을 하루 동안 여러 번 바꿨다: 다이얼로그·일괄 편집 경로 보정(`fd5326c0`), 모달에서 높이가 비면 채움(`4c90c876`), 서버 validate `_fill_visible_heights` 신설(`392a34c1`), 모달 onchange 즉시 덮기(`d5fd0b13`), 서버는 빈 칸만(`ec14d14d`), 서버 자동 입력 삭제(`1d68b9c1` revert) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-27 `18d537e2` 다른 세션이 파일을 덮어써 지워졌던 `_fill_visible_heights`를 복구했다 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `c29eeb83` 사용자 결정(2026-08-27): 이번 저장에서 타입이 바뀌면 새 타입 값, 높이가 비면 채움, 그 외는 손대지 않음(검증 KLP30→13, 사용자 99 유지, KLP34→23) — '높이가 비면 채움' 분기는 ~2026-09-09까지 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-28 `5f149d84` 자식 테이블 clch_type/base_type 트리거(비동기)가 저장 뒤 사용자 수정값을 덮던 원인 수정 — 높이가 비었을 때만 채움 [source: repo-git-log-part1 | as-of: 2026-08-28]
- 2026-09-09 `4507699b` 0은 사용자 선택으로 본다: 서버는 '이번 저장에서 타입이 바뀜(빈 타입→선택 포함)'일 때만 채운다(같은 지적 3회; SO-1W0-21064-000-001-22042-03 무변경 저장에서 0/0 → 13/17); zone_summary도 같은 문제 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-09 `d92f48e2`·`3d82f10e` 작성자가 6군데(서버 _fill_visible_heights·calculate_totals(zone_summary), 모달 sync_height, 자식 트리거, 일괄 편집, 부모→자식 상속)였던 것을 서버 한 곳으로 줄이고 화면 자동 입력을 모두 없앴다(같은 지적 4회) [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-10 `5293f253` 서버는 직전 저장에 없던 행을 채우지 않는다 — 개정·복제는 모든 행이 새 행이라 22042-04에서 100행이 0 → 13/17로 되살아났다; 역할 분담: 서버 = 이미 있던 행의 타입 변경, 화면 = 새 행의 최초 타입 선택 [source: repo-git-log-part1 | as-of: 2026-09-10]
- 2026-08-26 `179d76f9` Ceiling & Base 모달의 Link 2개도 그리드와 같은 서버 쿼리(selection_library_by_product_type)로 행 product_type 적용범위를 거른다(예 'Mplus (P94+)' → bead/KLP/KLP30/KLP85 for POD) [source: repo-git-log-part1 | as-of: 2026-08-26]

## 변경 이력: 2026-08-26~09-17 — 폼·Leaf·인쇄·리스트 (repo-git-log-part1)
- 2026-08-26 `dd9943e7` sales_person_not_designated 체크박스: 체크하면 Sales Person을 비워 둘 수 있다(sales_person reqd → mandatory_depends_on + read_only_depends_on, 서버 `_validate_sales_person`이 체크 없는 빈 값 차단, 체크 시 기존 담당자 지움); 이전엔 sales_person reqd=1이라 담당자 미정 주문을 저장할 수 없었다(~2026-08-26까지) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 `78bcc78a` [[doctype-clestra-commercial-invoice]]가 CSO 코드섬 행 키(item_code/planned_qty/unit_price)를 읽게 고쳤다 [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-27 `fdca7391` 제출된 주문(docstatus != 0)은 저장된 hw_spec_mapping을 그대로 쓰고 재배정하지 않는다 — HW 탭 렌더가 새 Door Hardware Spec을 빈 슬롯에 배정해 제출본의 모든 저장이 'Not allowed to change ... after submission'으로 거부됐다 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `0e0eb472`·`2c771391` 제출 문서(docstatus==1)는 onload에서 frm.dirty를 무력화해 Update 버튼이 뜨지 않는다; 제출 후 allow_on_submit 필드는 workflow_state/billing_status 둘뿐(서버가 씀) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `18d537e2` `_sync_leaf_handle_direction`: validate에서 Single 부모 Door의 Leaf handle_direct를 부모 값으로 맞춘다(Pair·set_type 미상 제외) — 정정이 네 번 반복되고 100행 일괄 보정 뒤에도 재발(42495-01), 유입은 Leaf가 나중에 추가되는 경로였다 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `ad071957` Leaf height/width 자동 계산(calculate_leaf_dimensions)은 입력이 바뀌었을 때만 돈다(부모 height/width/ch/ph/under_cut/panel_trh/panel_crh 변경, Leaf 신규, 품목·부모 변경, 치수 빈 경우) — 이전엔 저장마다 공식값으로 덮어 손으로 넣은 폭이 사라졌다(사용자 제보 2026-08-27) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `e635f043`·`06ddc6de` Design Request·CSO의 Approve/Submit을 Actions 드롭다운에서 빼서 그 왼쪽에 같은 스타일(btn-primary btn-sm) 버튼으로 세운다(Approve를 누르려다 Reject을 눌렀다는 제보 2026-08-27); Review/Reject/Cancel/Help는 Actions에 남는다 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `0b2f57f9`→`57498bf3` 인쇄 Summary: 한 zone 안에서 색이 섞이면 처음엔 'N Colors'로 적다가 같은 날 행에서 모은 색을 모두 쉼표로 나열하도록 바꿨다(PH-2 HG PANEL → '19-60A, S75904'); ITEMS Panel 행 item_code 밑에 color도 인쇄 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-28 `1b523f64`·`82f70f9a`·`6dfb7761` CSO 리스트 필터와 그리드 사이에 Design Request Dashboard: 승인 DR과 후속 CSO 진행 상태(Rq. Type/Project/Job ID/Contr. No/Rq. Date/Recv'd Date/Status/Sales/Technical); Rq. Date = DR이 Approved로 바뀐 시각(DR은 track_changes=0이라 Workflow Comment 근거), Recv'd Date/Technical = 그 DR로 처음 만든 CSO의 작성 시각·작성자; 서버가 User.company로 거름; 상태 라벨 'Awaiting Intake' → 'Awaiting' [source: repo-git-log-part1 | as-of: 2026-08-28]
- 2026-09-07 `1ce6fae3` DR Dashboard: 5행 뒤 스크롤, source_design_request 없이 만든 SO도 MPR+Job+Contract로 매칭(승인 DR 7건 중 6건이 직접 작성), 취소·반려본 제외 — Awaiting 7건이 Completed 6 / Awaiting 1로 갱신 [source: repo-git-log-part1 | as-of: 2026-09-07]
- 2026-08-31 finished_items 그리드 사용성: 행 편집 모드에서도 zone_index 트리 아이콘 유지(`09b01cc6`·`28243960`), 화면 하단 고정 가로 스크롤바(`9d070c95`, 2026-09-09 `aec98c4a`로 grid-footer 버튼 가림 수정), 입력칸에 커서가 있는 동안 자동 저장 보류(30초 상한, `189c6b9d`), Qty에서 Tab → 같은 행 Remark(`ca94ff7e`), Tab 이동 시 Remark 입력 유실 수정(2026-09-02 `9afb6d95`) [source: repo-git-log-part1 | as-of: 2026-08-31]
- 2026-08-31 `35d1b111` Price Study이면서 product_section=Panel인 최상위 행도 custom-subrow(색상·유리·CL&Base)를 보인다(`_fi_is_panel_like`; 라이브 18행) [source: repo-git-log-part1 | as-of: 2026-08-31]
- 2026-09-02 `4ee509cb` finished_items 품목 검색을 Item Group Finished Product / Sub Assemblies로 한정했다(이전엔 Raw Material/BOM ID만 빼서 Products·Semi-finished Products도 나옴) [source: repo-git-log-part1 | as-of: 2026-09-02]
- 2026-09-02 `d236dc13`→`242cbc72` 인쇄 CODES SUM 정렬 = item_type 우선순위(Door→Leaf→Panel→Option→Price Study→Sub Contract) → item_code → width 내림차순 → height 내림차순(이전: 타입 우선순위 → 원본 idx); ITEMS 섹션과 화면 Codes Sum 정렬은 그대로 [source: repo-git-log-part1 | as-of: 2026-09-02]
- 2026-09-02 `ddf2ce25` before_save에서 문서가 쓰는 첨부 URL(print_attachments.attachment, finished_items.print_attachment)의 File 중 고아·임시 이름(new-clestra-sales-order-…)에 붙은 것만 이 문서로 재부착한다 — private 첨부 열람 권한은 File.attached_to 문서로 판정돼 업로더 외에는 거부됐다(PBM-KR-26-123에서 발견) [source: repo-git-log-part1 | as-of: 2026-09-02]
- 2026-09-09 `e8be5b3e`·`c40fbba8` Item.requires_color_input 품목(예 KR-SC-032 페인트)은 서브행 Color 칸만 켜고, 같은 zone Door/Panel/Leaf 색이 하나로 정해질 때 빈 칸만 채우며 저장 시 OSP 색 비우기(clear_colors_for_osp_rows)에서 예외 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-09 `35c8ab65` Item.requires_abl_input 품목 서브행에 ABL A / ABL B / Depth 칸(같은 다이얼로그, indent 제한 없음) [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-14 `b063b71c` transom이 달린 Door(Item.transom이 비어 있지도 'Full height'도 아님)는 TRH가 필수다 — DG 도어 Leaf 높이 = TRH - 55 - 3 - undercut이라 TRH가 비면 음수 높이가 저장됐다(21063-02 Leaf 높이 -73); 인쇄 Door 부속 행에 TRH 칸 [source: repo-git-log-part1 | as-of: 2026-09-14]
- 2026-09-14 TRH 표시: 인쇄 ITEMS Height 칸의 TRH=는 부속 행과 중복이라 제거(`765ff1f6`), 화면 finished_items Height 칸에 CH/PH 아래 TRH를 최상위 Door/Panel 행에서만 표시(`eb0fa4df`·`25a5423f`·`0c5b8fd3`) [source: repo-git-log-part1 | as-of: 2026-09-14]
- 2026-09-15 `8b28338d` Design Request의 Create > Sales Order로 연 새 CSO는 refresh에서 pull_design_request를 한 번 부른다 [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2026-09-16 `202fd3a9` DR 자동 불러오기가 개정 문서의 제품 행을 지우던 사고(32210-02: Amend 직후 제품 81행과 zone 3개가 사라짐) 수정 — 가드가 frm.is_new()뿐이었고 source_design_request는 no_copy가 아니라 개정본에도 복사됐다(소스 DR DR-1G0-61221-000-01은 0행) [source: repo-git-log-part1 | as-of: 2026-09-16]
- 2026-09-16 CSO 리스트뷰: Date 컬럼을 Created On(creation, MM-DD-YY)으로 교체(`580266fa`·`a034a9fd`), Rev. No 라벨, Project Name 최대 2줄(`bb8dab8f`·`100d491e`·`db0f6d3a`) [source: repo-git-log-part1 | as-of: 2026-09-16]
- 2026-09-17 `a8a5fc0b` [[doctype-item-bundle]] 추천이 Panel 그룹과 Leaf 없는 Door 그룹도 다룬다 [source: repo-git-log-part1 | as-of: 2026-09-17]

## 상태별 건수와 리비전 규칙 (session-project, 2026-12-08)
- 2026-12-08 CSO 상태: Draft 60, Submitted 13, Reviewed 1, Approved 564 (docstatus<2); Rejected 205, Cancelled 141 (docstatus 2) [source: session-project | as-of: 2026-12-08]
- 리비전을 만들면 이전 것이 docstatus 2가 되므로 보통 SO 하나에 살아 있는 문서는 1건이다; 예외로 `SO-3K0-02210-002-013-01169`의 -00과 -01이 둘 다 Approved다(07-21 따로 생성, amended_from 없음) — 이름 끝 "-NN"을 뗀 기준으로 가장 높은 리비전만 쓴다 [source: session-project | as-of: 2026-12-08]
- CSO의 색상·제품·HW가 든 행 목록은 `finished_items`이다 [source: session-project | as-of: 2026-12-08]

## PCS 연동 관점 (Quotation 세션 관찰)
- PCS가 SO에서 가져다 쓰는 금액은 SO Computation 함수 `get_computation_data`이다; 2026-12-03 FB-00357(Door 색 변경 시 Leaf 색 연동, 인쇄 Summary 색상은 Panel·Door·Leaf만)과 2026-12-11 FB-00359(같은 프로젝트 안 SO 복제 시 기존 도어 하드웨어 사양 재사용, 오류 기록 3곳 인자 순서 수정)는 이 함수를 바꾸지 않아 PCS 원가에 영향이 없었다. [source: session-quotation | as-of: 2026-12-11]
- 제출(submit) 때 `reorder_items_hierarchically(by_zone=True)`가 `zone_print_rank(zone_summary)` 순서로 행을 다시 정렬한다; PCS에는 영향이 없다. [source: session-quotation | as-of: 2026-12-09]
- Draft SO는 편집 중 약 1.5초마다 자동 저장되고 저장마다 on_change가 돌아, 프로젝트에 PCS가 있으면 자동 저장마다 PCS 갱신 작업이 하나씩 쌓일 수 있다는 지적이 있었고, PCS 쪽은 Redis SET NX로 작업을 합쳐 처리한다. [source: session-quotation | as-of: 2026-11-30]

## 변경 이력: 제출 검증·복제
- b040e66f: Volume(L/M) 행은 CH·Width가 없으면 제출을 막는다(FB-00346) [source: repo-git-log-part2 | as-of: 2026-11-23]
- da7aa4f2: 복제 시 Date는 오늘(`date` no_copy=1; Amend는 Frappe가 no_copy를 무시해 원본 날짜 유지), Local Currency는 원본 유지 — `set_local_currency_from_company`가 신규 저장을 'company 변경'으로 보지 않고 비었을 때만 회사 통화(Gumi inventory 복제본의 HKD가 첫 저장에서 KRW로 덮이던 문제, FB-00347) [source: repo-git-log-part2 | as-of: 2026-11-24]
- 5507719a: 제품 행이 없으면 제출을 막는다(FB-00351) — Design Request 대신 빈 SO를 만들어 제출하면 수정도 불러오기도 안 되는 문서가 남았다 [source: repo-git-log-part2 | as-of: 2026-11-25]
- 35e0eeb9: 승인 시 Project 납품 제품에 Product Name을 추가한다 [source: repo-git-log-part2 | as-of: 2026-11-23]
- 1de9404d: CSO Connections 탭에 SO Scan 표시 [source: repo-git-log-part2 | as-of: 2026-11-27]
- eb3e184c: 제출할 때(before_submit 검사 뒤) 품목 행을 출력물 Zone 순서로 한 번 정렬(`reorder_items_hierarchically(by_zone=True)`) — 인쇄 ITEMS는 Product Type 알파벳 → zone_summary 순으로 Zone을 찍는데 표 끝에 추가한 행의 idx(=인쇄 No.·PBM Manufacturing Items 번호)가 어긋났다(PBM이 있는 SO 104개 중 19개); 하위 행은 부모와 함께, 같은 Zone 안 순서·행 name은 그대로, 이미 제출된 SO는 바꾸지 않음 [source: repo-git-log-part2 | as-of: 2026-12-03]
- 3a4f7c86: 복제 창 Target Project 기본값 = 원본 프로젝트, 같은 프로젝트 안 복제면 Door Hardware Spec을 복사하지 않고 재사용(복사하면 hw_spec_code가 겹쳐 저장이 막혔다) (FB-00359, FB-00360); frappe.log_error를 키워드 인자로(한 줄 메시지가 140자 제목에 들어가 'Value too big') [source: repo-git-log-part2 | as-of: 2026-12-11]
- 5f42b69f: 복제한 SO의 Revision No는 00부터(revision_no no_copy + 기본값 00); Amend는 Frappe가 no_copy도 복사하고 before_naming이 원본+1로 올린다(FB-00361) [source: repo-git-log-part2 | as-of: 2026-12-11]

## 사용 통계와 AI 주문 입력안 (EXCOM 덱, 2026-11)
- eClestra 운영 DB(2026-09-29까지 30·90일) 기준 전체 편집의 51%가 Sales Order이고, 주문당 평균 40라인을 고객 PDF에서 손으로 입력한다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 신·구 시스템을 합친 과거 주문 21,000건이 이미 한곳에서 검색 가능하다. [source: artifact-ai-excom | as-of: 2026-11-17]
- AI 파일럿의 첫 과제는 고객 PDF → 주문 라인 초안이며 목표 추출 정확도는 90%다([[ai-adoption]]). [source: artifact-ai-excom | as-of: 2026-11-17]
- PDF와 실제 입력 라인이 있는 과거 주문 105건으로 사용자에게 보이기 전에 추출 정확도를 잴 계획이다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 주문 입력 수작업은 월 약 23시간으로 계산됐다(ChatGPT 먼저 시나리오의 1년 지연 비용 ₩11.0M 근거). [source: artifact-ai-excom | as-of: 2026-11-17]
- 2026-11-16 덱은 Sales Order가 이미 eClestra에 있어 표준화된 데이터로 무엇이 가능한지 보여주는 예라고 했다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
