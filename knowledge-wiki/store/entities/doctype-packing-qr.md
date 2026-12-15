---
name: doctype-packing-qr
description: Packing QR(옛 Project Packing List, 문서 번호 PPL-). 프로젝트 포장 명세서 — PBM 품목을 팔레트·상자에 담고 팔레트 QR·수량 확인·인쇄를 하는 생산지원팀 DocType(QR 세션 담당)
aliases: ["Packing QR", "packing_qr", "packing-qr", "Project Packing List", "PPL", "Packing List", "포장 명세서", "패킹리스트"]
metadata:
  type: doctype
---
## Current picture
- Packing QR는 2026-07-09 Project Packing List에서 이름만 바꾼 같은 DocType이고, 문서 번호 접두어 PPL-은 옛 이름의 흔적이다 [source: repo-git-log-part1 | as-of: 2026-07-09]
- 현재 정의: Clestra Manufacturing 모듈, autoname `format:PPL-{project}-{####}`, 필수 `project`와 `packing_mode`(Top-down / Bottom-up) [source: repo-doctypes | as-of: 2026-12-14]
- 자식 표 4개: `pbm_items`([[doctype-packing-list-pbm-item]]), `items`([[doctype-packing-list-detail]]), `pallets`([[doctype-packing-pallet]]), `shipments`([[doctype-packing-shipment]]) [source: repo-doctypes | as-of: 2026-12-14]
- 포장 모드: Top-down(기본, 구미 [[gumi-factory]]) / Bottom-up(Taicang [[taicang-factory]] 상향식 — 상자 [[doctype-packing-package]]를 팔레트에 싣는다) [source: repo-git-log-part2 | as-of: 2026-10-19]
- 12-10 기준 Packing QR 문서는 4건이고 모두 Bottom-up(Taicang) 방식이다 [source: session-qr | as-of: 2026-12-10]
- `company`는 포장하는 공장이고 `project`의 회사(고객 쪽 법인)와 다를 수 있다; 라벨 프린터는 12-10부터 Packing QR 회사로 고른다 [source: repo-git-log-part2 | as-of: 2026-12-10]
- Quantity check: PBM 청구 수량과 상자 수량을 품목 코드별로 비교하며, 12-09부터 헤더 판정에 detail_bom_items도 본다(그 전엔 sub_items만) [source: session-qr | as-of: 2026-12-09]
- 팔레트 QR: 12-10부터 Pallets 표에 있는 팔레트 토큰을 저장 때 지우지 않는다(그 전엔 Bottom-up에서 저장하면 QR이 지워졌다) [source: session-qr | as-of: 2026-12-10]
- 데스크 Scan Add: 12-10부터 상자 라벨(패키지 QR)도 알아보고 고른 팔레트에 싣는다(그 전엔 품목 QR만) [source: session-qr | as-of: 2026-12-10]
- 인쇄 형식 "Clestra Packing QR": 12-10부터 긴 Size가 칸 안에서 줄바꿈된다(그 전엔 nowrap으로 Qty·Color 칸을 덮었다) [source: session-qr | as-of: 2026-12-10]
- 권한: 12-03 Custom DocPerm 전환(기존 권한 + KC Auditor 읽기), 이후 Role Permission Manager에서만 바꾼다; 12-10부터 받는 쪽(CHKK 등)은 /pack에서 보기만 한다 [source: session-qr | as-of: 2026-12-10]
- 사건: 11-11~11-27 `on_trash`가 whitelist돼 "Check Qty vs Billing" 버튼이 403이었고 47b564d6로 고쳤다; 그 기간 삭제 이력 조사는 하지 않기로 12-03 결정했다 [source: session-qr | as-of: 2026-12-03]
- 운영 권고(2026-11-09): 문서마다 소유자 1명만 데스크에서 저장하고 다른 사람은 폰의 자기 Package에서만 작업한다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 다른 절: 개요와 이름, 옛 이름 Project Packing List, DocType 정의, 필드·자식 표, 버튼과 메서드, Quantity check, 팔레트 QR 유지 규칙, Scan Add, 인쇄 형식, 권한, 사건, 사례 데이터, 변경 이력(part1·part2) [source: session-qr | as-of: 2026-12-10]

## 개요와 이름
- 운영 URL은 `/app/packing-qr/<name>`이고 현장·세션은 Packing QR 문서를 "packing list"(포장 명세서)라고 부른다. [source: session-qr | as-of: 2026-12-10]
- 문서 이름 예: `PPL-PROJ-1J0-30560-001-001-0106` [source: session-project | as-of: 2026-11-27]
- 12-10 기준 Packing QR 문서는 4건뿐이다. [source: session-qr | as-of: 2026-12-10]
- 코드는 `clestra_manufacturing/doctype/packing_qr/packing_qr.py`이며 [[session-qr]]이 소유한다 [source: session-project | as-of: 2026-11-27]
- 코드 위치: `apps/clestra_app/clestra_app/clestra_manufacturing/doctype/packing_qr/packing_qr.py`·`packing_qr.js`(모듈 Clestra Manufacturing). [source: session-qr | as-of: 2026-12-10]
- 관련 업무 흐름 전체는 [[packing-and-qr-labels]], 작업자 화면은 [[pack-page]]에 있다 [source: session-qr | as-of: 2026-12-10]

## 옛 이름 Project Packing List
- 2026-07-09 커밋 `1b77bdd0`에서 Project Packing List를 Packing QR로 rename했다(DB rename_doc으로 테이블·자식 parenttype·File 참조 자동 이전, 1/97/3건 검증) — 즉 같은 DocType이다; 생산지원팀용 패킹리스트+팔레트 QR 문서이고, 생산팀용은 [[doctype-item-qr]]이다 [source: repo-git-log-part1 | as-of: 2026-07-09]
- 이름 변경 이유: 생산팀 = Item QR(아이템 QR 스티커), 생산지원팀 = Packing QR(패킹리스트+팔레트 QR)로 팀별 대칭 명명 [source: repo-git-log-part1 | as-of: 2026-07-09]
- [[session-qr]] 자료에서 포장 명세서 DocType은 "Packing QR"로 불리며 문서 이름이 `PPL-`로 시작한다(예: PPL-PROJ-1J0-30560-001-001-0106). Project Packing List와 같은 DocType(이름 변경)인지는 그 자료에는 없음(위 repo 기록으로 확인됨). [source: session-qr | as-of: 2026-12-10]
- 2026-12-14 repo head의 custom DocType 목록에는 Project Packing List라는 DocType이 없고 Packing QR(Clestra Manufacturing, autoname `format:PPL-{project}-{####}`)이 있다 — PPL 이름 접두어가 옛 이름의 흔적이다 [source: repo-doctypes | as-of: 2026-12-14]
- 같은 목록에 Packing List Item은 없고 Packing List Detail([[doctype-packing-list-detail]])과 Packing List PBM Item([[doctype-packing-list-pbm-item]])이 있다 [source: repo-doctypes | as-of: 2026-12-14]

## DocType 정의 (repo 기준)
- `Packing QR`은 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `format:PPL-{project}-{####}`, title_field `project_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 21개; 필수(*): `project` → [[doctype-project]], `packing_mode`(Top-down / Bottom-up) [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-customer]]: `customer`; [[doctype-company]]: `company`; `status` 값: Draft / In Progress / Packed / Shipped / Delivered [source: repo-doctypes | as-of: 2026-12-14]
- Table `pbm_items` ("Project Billing Masters") → [[doctype-packing-list-pbm-item]] (15개 필드: project_billing_master(필수) → [[doctype-project-billing-master]], MPR·Job·Contract·Sub·Serial·Rev, 도어·리프·패널·서브 품목 수, 배정/미배정 수) [source: repo-doctypes | as-of: 2026-12-14]
- Table `shipments` → [[doctype-packing-shipment]] (shipment_no, ship_date, status Draft/Packed/Shipped, remark) [source: repo-doctypes | as-of: 2026-12-14]
- Table `items` → [[doctype-packing-list-detail]] (28개 필드: print_no, group_label, pallet_no, qty, item_code, 치수·색·Zone, source_table/source_row_name, combined_qty/combined_from, item_qr_token·item_qr_image) [source: repo-doctypes | as-of: 2026-12-14]
- Table `pallets` → [[doctype-packing-pallet]] (pallet_no, shipment_no, label, pallet_size, qr_token, qr_image) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: project_name, lm("L/M"), packing_date, pbm_display(HTML), pallet_prefix("Pallet Serial No"), pallet_count("Pallet Count (legacy)"), pallet_qr_list(HTML), items_toolbar(HTML), total_pallets, total_items, pallet_qr_tokens(JSON), remarks [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-packing-package]]의 `packing_qr`(필수)가 Packing QR을 Link로 참조한다 [source: repo-doctypes | as-of: 2026-12-14]

## 필드·자식 표 (QR 세션)
- 연결된 PBM은 Packing QR 자체 필드가 아니라 자식 표 `pbm_items`에 있다(`project_billing_master` 칸은 없음). [source: session-qr | as-of: 2026-12-09]
- `company`는 포장하는 공장(예: Taicang Factory)이고, `project`의 회사(고객 쪽 법인, 예: [[clestra-kk]])와 다를 수 있다. [source: session-qr | as-of: 2026-12-10]
- 팔레트 정보는 두 곳에 있다: JSON 칸 `pallet_qr_tokens` {"N": {token, qr_image, label}}와 자식 표 `pallets`(Packing Pallet: pallet_no, shipment_no, label, pallet_size, qr_token, qr_image). 화면의 인쇄 전 확인은 JSON을 본다. [source: session-qr | as-of: 2026-12-10]
- 팔레트 라벨 기본값은 `{pallet_prefix 또는 '#'}{pallet_no}`이다(예: "#1"). [source: session-qr | as-of: 2026-12-10]
- 폼의 Details 탭에 Pallets, Shipments, Items 표가 있다. [source: session-qr | as-of: 2026-12-10]
- Bottom-up(Taicang) 포장 방식에서는 Items 표의 품목에 pallet_no가 배정되지 않고, 상자([[doctype-packing-package]])를 팔레트에 싣는다. [source: session-qr | as-of: 2026-12-10]

## 버튼과 메서드
- 폼의 "Check Qty vs Billing" 버튼은 `frm.call`로 `check_packed_vs_billing`을 부르므로 이 메서드에 `@frappe.whitelist()`가 있어야 한다 [source: session-project | as-of: 2026-11-27]
- Frappe `run_doc_method`는 whitelist 여부를 `method_obj.__func__`로 확인한다(바운드 메서드를 그대로 넘겨 시험하면 틀린 결과가 난다) [source: session-project | as-of: 2026-11-27]

## Quantity check(수량 확인)
- Bottom-up 수량 확인 `_check_against_packages`는 품목 코드별 합계로 청구(billing)와 포장(packed)을 비교한다. [source: session-qr | as-of: 2026-12-09]
- 청구 수량 = PBM([[doctype-project-billing-master]])의 door_cover + panel_cover + sub_items 행(sub_total/print_hide 제외)에서 "헤더"(자식이 있는 커버 행)를 뺀 것이다. 포장 수량 = 취소되지 않은 Packing Package의 Packing Package Item qty 합이다. [source: session-qr | as-of: 2026-12-09]
- 헤더 판정은 커버(door_cover·panel_cover) 품목 중 sub_items 또는 detail_bom_items에 parent_item_code로 나오는 품목이다(`headers = covers & parents`). 자식 없는 커버 행은 그 자체가 실물이라 그대로 센다. [source: session-qr | as-of: 2026-12-09]
- 이전에는 sub_items만 보고 헤더를 판정해서, sub_items가 같은 품목을 합치며 대표 부모를 하나만 남기는 탓에 70FGS 리프(TC-MP-FGS70A-IG)의 자재가 70FGD(TC-MP-FGD70A-IG) 밑으로 가면 70FGS가 "부족"으로 떴다(~2026-12-09까지). [source: session-qr | as-of: 2026-12-09]
- 12-09 커밋 `fd429347`부터 detail_bom_items의 parent_item_code도 함께 봐서 헤더를 판정한다. 영향 범위는 QR 0105·0106 두 건뿐이었다. [source: session-qr | as-of: 2026-12-09]

## 팔레트 QR 유지 규칙
- 이전 코드는 저장할 때마다 품목이 배정되지 않은 팔레트의 QR 정보를 지웠고, Taicang 방식에서는 품목에 팔레트가 배정되지 않아 팔레트 라벨을 고쳐 저장하면 QR이 지워져 "Pallet QR not generated yet"이 떴다(~2026-12-10까지). [source: session-qr | as-of: 2026-12-10]
- 12-10 커밋 `d3821c86`부터 `_generate_pallet_qrs`는 Pallets 표에 있는 팔레트의 qr_token·qr_image를 JSON에 유지·백필하고, `_sync_pallets_grid`는 표에서 지운 팔레트(get_doc_before_save 비교)만 JSON에서도 지운다. [source: session-qr | as-of: 2026-12-10]
- 확인 스크립트 `clestra_manufacturing/test_pallet_tokens.py`는 DB에 쓰지 않고(set_value·commit monkeypatch, 끝에 rollback) 토큰 유지와 삭제 팔레트 미백필을 검사한다. 고친 코드에서 통과, 고치기 전 코드에서 실패한다. [source: session-qr | as-of: 2026-12-10]
- 같은 이유로 QR 정보가 지워졌던 PPL-PROJ-1V4-11941-000-001-0104의 팔레트 1 토큰을 12-10 복구했다. [source: session-qr | as-of: 2026-12-10]

## Scan Add(데스크 스캔 추가)
- 데스크 Packing QR 폼의 Scan Add(`ppl_scan_add_item`)는 원래 품목 QR 라벨(`token=` 파라미터, [[doctype-qr-label]])만 알아봐서 상자 라벨(패키지 QR `/pkg?t=...`)을 찍으면 "This QR is not registered"가 떴다(~2026-12-10까지). [source: session-qr | as-of: 2026-12-10]
- 12-10 커밋 `605f9dda`부터 Scan Add에서 패키지 QR을 찍으면 시작할 때 고른 팔레트에 `package_api.load_onto_pallet(package, pallet_no, packing_qr)`로 상자를 싣는다([[pack-page]]와 같은 서버 기능). [source: session-qr | as-of: 2026-12-10]
- 다른 포장 명세서의 상자는 "That package belongs to another packing list"로 거절하고, 없는 코드는 "not found" 안내가 뜬다. [source: session-qr | as-of: 2026-12-10]
- 화면 스크립트(JS)만 바뀌어 clear-cache로 반영했다. [source: session-qr | as-of: 2026-12-10]

## 인쇄 형식 "Clestra Packing QR"
- 포장 명세서 인쇄 형식은 "Clestra Packing QR"이다. [source: session-qr | as-of: 2026-12-10]
- Jinja 인쇄 형식이며 custom_format=0이라 렌더 원본은 `format_data`의 `_custom_html` 필드이고, CSS는 Print Format의 css 칸에 있다. 파일 위치는 `clestra_manufacturing/print_format/clestra_packing_qr/clestra_packing_qr.json`이다. [source: session-qr | as-of: 2026-12-10]
- Bottom-up 분기는 팔레트 → 패키지(`tr.pkq-pkg`) → 품목 순으로 그리고, 열 클래스는 c-pkg/c-desc/c-size/c-qty/c-color다. [source: session-qr | as-of: 2026-12-10]
- `.c-size`에 `white-space: nowrap`이 있어 `W:210, CH:2400, PW:200, PH:2344` 같은 긴 사이즈가 Qty·Color 칸을 덮었다(~2026-12-10까지). [source: session-qr | as-of: 2026-12-10]
- 12-10 커밋 `890741c6`부터 nowrap을 빼서 긴 Size가 칸 안에서 줄바꿈된다(0106의 #83 행은 4줄). 서식 설정(DB 레코드)만 바뀌어 재시작 없이 반영됐다. 한 줄로 보려면 Size 칸을 넓히고 Description 칸을 줄이면 된다. [source: session-qr | as-of: 2026-12-10]

## 권한
- 12-03 eClestra Main([[session-eclestra-main]])의 Custom DocPerm 전환 때 Packing QR 권한은 기존 권한이 그대로 복사됐고, 읽기 전용 KC Auditor([[role-kc-auditor]]) 한 줄만 더해졌다. 이후 권한은 Role Permission Manager에서만 바꾸며 JSON의 permissions는 반영되지 않는다. [source: session-qr | as-of: 2026-12-03]
- 12-10부터 받는 쪽(CHKK 등, Company 권한이 자기 법인뿐)은 Packing QR 쓰기 권한이 없어 /pack에서 박스·팔레트를 보기만 한다([[pack-page]] 보기 전용 모드, 커밋 `556ee75e`). [source: session-qr | as-of: 2026-12-10]

## 사건: Check Qty vs Billing 403 (2026-11-11 ~ 2026-11-27)
- 2026-11-11 `on_trash`를 `@frappe.whitelist()` 데코레이터와 `check_packed_vs_billing` 사이에 끼워 넣어 whitelist가 `on_trash`로 옮겨 갔다. 그 결과 버튼은 "Method Not Allowed / You are not permitted to access this resource" 403이 났고 `on_trash`는 외부에서 부를 수 있게 됐다 [source: session-project | as-of: 2026-11-27]
- Taicang의 [[alvin]]이 "he said I can't use the "check Qty VS Billing""로 보고했다 [source: session-project | as-of: 2026-11-27]
- 2026-11-27 commit 47b564d6로 `on_trash`의 데코레이터를 없애고 `check_packed_vs_billing`에 되돌렸으며, 06:12:38 UTC web 재시작으로 배포했다 [source: session-project | as-of: 2026-11-27]
- 2026-11-27 Project & Project Group 세션([[session-project]])이 Packing QR 버튼 403 수정(커밋 47b564d6)을 web restart로 배포했다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- 11-11~11-27 노출 기간(읽기 권한 사용자가 on_trash를 부를 수 있었음)은 QR 세션이 따로 보고하기로 했다 [source: session-project | as-of: 2026-11-27]
- on_trash 권한 구멍(11-11~11-27)은 11-27 커밋 `47b564d6`에서 막혔다. 그 기간 삭제 이력 조사는 12-03 세용님([[seyong]]) 결정("아니오 진행하지 않겠습니다")으로 하지 않았다. [source: session-qr | as-of: 2026-12-03]
- 조사 가능 범위 판단: 11-11~11-27 정기 백업은 이미 지워졌고 남은 것은 11-19 13:38 UTC 수동 백업 하나라 11-19 뒤에 생겼다 지워진 Package는 찾을 수 없었다. [source: session-qr | as-of: 2026-12-02]

## 사례 데이터와 운영 권고
- 12-10 기준 Packing QR 4건은 모두 Bottom-up(Taicang) 방식이다. [source: session-qr | as-of: 2026-12-10]
- PPL-PROJ-1J0-30560-001-001-0106: PBM-TC-26-162에 연결, company = Taicang Factory, 프로젝트 회사 = Clestra K.K.([[clestra-kk]])이다. [source: session-qr | as-of: 2026-12-10]
- 0106의 팔레트 1은 [[freddy]] 쪽이 12-10 12:45 KST에 지우고 다시 만들면서 직접 넣었던 라벨 "#CUB-01"과 크기 "910*1370*3300"이 없어지고 "#1"·크기 빈칸이 됐다. [source: session-qr | as-of: 2026-12-10]
- PPL-PROJ-1V4-11941-000-001-0101(Taicang): 2026-11-09 데스크 품목 표에 행이 손으로 추가되고(08:52·08:53·11:59·12:01 현지시각) 11:59·12:01에 [[freddy]]와 [[alvin]]이 1분 남짓 간격으로 같은 문서를 저장했으며 Package는 0개였다; [[seyong]]이 이 문서를 Bottom-up으로 설정하고 "Top-down으로 되돌려 옛 방식으로 마치기" 또는 "지금 전환(입력한 행은 계획 데이터로 무시)" 중 선택을 요청했다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 2026-11-09 Seyong 권고: packing 문서마다 소유자 1명만 데스크 화면에서 저장(문서 생성·PBM 추가·Pallet 생성)하고, 다른 사람은 폰의 자기 Package에서만 작업하며 데스크 품목 표로는 포장하지 않는다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]

## 변경 이력 (repo-git-log-part1)
- 2026-04-10 Project Packing List UI용 CSS, Packing List Detail/Packing List Item 자식 doctype, QR 코드 생성 유틸 `qr_generator.py`가 추가됐다 [source: repo-git-log-part1 | as-of: 2026-04-10]
- 2026-04-20 PBM 항목을 담는 packing_list_pbm_item 자식 표와 project_packing_list.js 변경이 들어갔다 [source: repo-git-log-part1 | as-of: 2026-04-20]
- 2026-07-09 rename 때 고아 doctype Packing List Pallet / Packing List Item(0행·0참조) 2종을 삭제했다 [source: repo-git-log-part1 | as-of: 2026-07-09]
- 2026-07-13 Settings 탭 신설: pallet_prefix(Serial No)·pallet_count(legacy)를 옮기고 Pre-generate 개념을 없앴다 [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-13 Assign Pallet / Split Qty / +Pallet QR / QR 스캔 버튼을 items 그리드 하단 고정 바(grid-footer sticky, CSO 패턴)로 모았다; +Pallet QR은 추가 개수를 물어 최대번호+n까지 만든다 [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-13 버그 수정: 페이지 넘김 시 Pallet# 라벨이 다시 그려지지 않던 문제(존재하지 않는 change_page를 후킹; v15는 grid_pagination.go_to_page), Packing List Detail에 editable_grid=1 명시(미설정 시 행 클릭에 편집창이 열림) [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-13 `cda61f11` 자식 doctype Packing Pallet(No/Label/QR)을 신설해 Pallets를 표준 그리드로 바꿨다; 팔레트 라벨은 그리드 label 값을 우선 쓰고(표시·필터·Assign 다이얼로그·알림 모두), `pallet_qr_tokens` JSON과 그리드를 validate에서 양방향 동기화한다(레거시 백필, 라벨 수정 시 JSON 갱신 — www 스캔·인쇄 호환) [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-13 pbm_display 커스텀 HTML을 없애고 pbm_items 표준 그리드 + Load Items 버튼(선택행/전체)으로 바꿨다; '+ Pallet QR'은 Pallets 그리드 버튼으로 옮기고 선택행 Print 버튼을 붙였다 [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-13 Packing List Detail에 print_no/group_label을 추가: No는 PBM 인쇄물 규칙(Door = hw_spec 그룹마다 리셋, Panel = 순차, Sub = (product_type, print_group)마다 리셋), Group은 Door: hw_spec_code · Panel: keyword · Sub: print_group; load/스캔/validate에서 백필 [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-13 items 필터를 코어 그리드 검색행으로 바꾸고 `remove_grid_filter_row` v3→v4에서 `.ppl-filter-allowed` 마커가 있는 그리드만 예외로 했다(마커는 packing_qr.js만 부여, 타 doctype 무영향) [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-14 items 그리드 헤더: Pallet# · Zone · PBM No · Group · Item Name · Size · Qty · Color [source: repo-git-log-part1 | as-of: 2026-07-14]
- 2026-07-16 items 그리드 Group 열 검색을 문서 내 distinct 그룹 드롭다운으로 바꿨다(grid.filter + go_to_page(1)로 코어 필터 재사용) [source: repo-git-log-part1 | as-of: 2026-07-16]

## 변경 이력 (repo-git-log-part2)
- 033e8bf5: `packing_mode`(Top-down 기본 / Bottom-up) 추가 — Bottom-up은 Taicang 상향식 포장 [source: repo-git-log-part2 | as-of: 2026-10-19]
- c9cd4dae: Taicang 신규 문서는 Bottom-up으로 시딩, 자재 행 삭제 차단; 'Open Packing App' 버튼은 Bottom-up일 때만 뜬다 [source: repo-git-log-part2 | as-of: 2026-11-09]
- ed88ec32: PBM 표에 취소된 PBM이 남아 빌링 집계가 두 배가 되던 문제 — `check_packed_vs_billing`·`package_api._pbm_names`가 `_live_pbms()`(docstatus<2)를 쓰고 Add PBM 다이얼로그 자동 적재도 취소본 제외 [source: repo-git-log-part2 | as-of: 2026-11-09]
- 529880e8/0e926c0e: Packages 다이얼로그에서 Package 이름(✎ → `package_label`)을 바로 수정(Taicang 요청), Rename 프롬프트 z-index 2001로 목록 앞에 표시 [source: repo-git-log-part2 | as-of: 2026-11-09]
- 407a8d12: 팔레트 QR(URL)은 그대로 두고 착지점만 모드에 맞게 가른다 — /pallet은 하향식(구미) 아이템 뷰라 상향식 문서면 `/pack?ppl=..&pallet=N`으로 넘긴다; `load_onto_pallet(packing_qr=)` 가드로 다른 출하 건의 박스를 찍으면 거부 [source: repo-git-log-part2 | as-of: 2026-11-09]
- 16cb7df7: Package Rename 뒤 화면이 멈추던 문제 — msgprint 목록을 닫으면서 바로 다시 열어 bootstrap 모달 전환이 겹쳐 투명한 `.modal-backdrop`이 남아 클릭을 모두 흡수했다; 다이얼로그를 다시 띄우지 않고 해당 행만 갱신한다(set_value 응답의 `label_version`/`label_stale`로 Label 칸까지) [source: repo-git-log-part2 | as-of: 2026-11-10]
- e711582d: 폼에 "Add Billing Line"(승인된 PBM에 수기 청구 자재 한 줄 추가, PBM Approver 전용) — 적재는 기존 `load_items_from_pbms` 재사용(이미 적재된 행은 건너뜀) [source: repo-git-log-part2 | as-of: 2026-11-10]
- f3009fd2: 상향식 포장 실적을 인쇄·검증에 반영([[freddy]]) — 수량 점검에서 자식이 있는 door_cover/panel_cover 조립 헤더(문틀·리프)를 빌링 목표에서 제외(실물은 sub_items 자재로 쪼개 포장돼 영원히 '미포장'으로 남았다), 미적재 Package Qty를 실제 담긴 수량으로, Print by Shipment 팝업을 클릭과 같은 tick에 연다 [source: repo-git-log-part2 | as-of: 2026-11-11]
- f3009fd2: 인쇄 서식 'Clestra Packing QR'은 Bottom-up일 때 팔레트 → 包件 → 자재 계층으로 렌더한다 [source: repo-git-log-part2 | as-of: 2026-11-11]
- b2f7a0b4: Packing QR 삭제 시 Packing Package를 연쇄 삭제(on_trash가 없어 고아로 남았다; 라벨 보호 규칙이 Cancelled를 예외로 두므로 상태를 내린 뒤 지움), System Manager 삭제 권한 [source: repo-git-log-part2 | as-of: 2026-11-11]
- e6b36c2e: Add Billing Line 다이얼로그에 Size·Color(color는 Product Color Link — [[doctype-product-color]]) — 규격이 비면 包件 명세서 Size/Color가 빈칸이고 스캔 선택지에서도 구분이 안 된다 [source: repo-git-log-part2 | as-of: 2026-11-12]
- 973ce31a: add_billing_line이 Item 마스터([[doctype-item]])의 print_group/print_order/product_type/product_section을 복사한다(안 채워 PBM 인쇄에서 "Group: None" 묶음으로 떨어졌다, Freddy 2026-11-13); 기존 manually_added 4건 백필 [source: repo-git-log-part2 | as-of: 2026-11-13]
- 2127ce75: Add Billing Line에 Prefix(수량 앞머리, 예 "RH") — 새 필드 없이 PBM 인쇄 3종이 Qty 앞에 찍는 `row.qty_prefix`에 연결([[alvin]] 요청) [source: repo-git-log-part2 | as-of: 2026-11-19]
- 21d1878a: Remove Billing Line — 승인자 전용, manually_added 행만, QR Label과 적재된 Packing List Detail까지 걷고 부모 modified를 올림; 이미 포장된 행(Packing Package Item 참조)은 거부(Alvin 2026-11-19) [source: repo-git-log-part2 | as-of: 2026-11-19]
- 4d47008a: add_billing_line이 층 칸 수량(`zone_qty`)과 image_caption도 채운다 — `_zone_qty_json`이 입력 zone을 공백·대소문자 무시로 이 PBM의 기존 zone_qty 키에 맞추고("R7099(CH2400)" → "R7099 (CH2400)") 맞는 키가 없으면 비운다(없는 층 열을 새로 만들지 않음), 캡션은 generate_billing과 같은 회사별 분기(KR/CN/기본) [source: repo-git-log-part2 | as-of: 2026-11-19]
- 2b7326ab: 수기 행을 제 인쇄 그룹 자리에 끼워 넣는다(`_place_in_print_group`: 같은 print_group 마지막 행 뒤, product_type은 그룹 값) — 같은 "Group: 4003-LEAF-70FGD"가 제목만 같은 표 세 개로 흩어졌다(Alvin 2026-11-19); 보정: TC-26-162 수기 18건, TC-26-150 4건, 162 블록 10개 → 6개 [source: repo-git-log-part2 | as-of: 2026-11-19]
- 47b564d6: "Check Qty vs Billing" 버튼 403 수정 — 11-11 b2f7a0b4가 on_trash를 `@frappe.whitelist()`와 `check_packed_vs_billing` 사이에 끼워 데코레이터가 on_trash로 옮겨 갔다; 그동안 버튼은 "Method Not Allowed"였고 on_trash는 외부에서 호출 가능한 상태(권한 우회 삭제 위험)였다 — Taicang(Alvin) 2026-11-27 신고 [source: repo-git-log-part2 | as-of: 2026-11-27]
- fd429347: Quantity check가 부품으로 포장된 문짝 리프를 '부족'으로 표시하던 문제 — sub_items는 같은 품목을 합치며 부모를 하나만 남겨(70FGS 리프 자재가 70FGD 밑으로) 헤더로 인식되지 않았다; 자식은 detail_bom_items에서도 찾는다(Freddy 12-09) [source: repo-git-log-part2 | as-of: 2026-12-09]
- 71f1e3be: Packing QR 라벨 프린터([[doctype-label-printer]])를 Project 회사가 아니라 Packing QR 회사(포장 공장)로 해석 — Project 회사(예: Clestra K.K.)에는 프린터가 없어 여러 회사 권한이 있는 사용자가 'Multiple printers available' 오류로 팔레트 라벨을 못 찍었다(12-10 신고); 기본 회사도 frappe.defaults 대신 User.company를 먼저 본다 [source: repo-git-log-part2 | as-of: 2026-12-10]
- d3821c86: 저장할 때 상향식 팔레트의 QR 토큰이 지워져 Print가 'Pallet QR not generated'로 막히던 문제 — on_update가 아이템에 배정되지 않은 팔레트 토큰을 지웠는데 상향식(Taicang)은 아이템에 pallet_no가 없다; Pallets 그리드에 있는 팔레트는 유지·행 QR이 있으면 복원, 그리드에서 지운 팔레트는 토큰도 지움(Freddy 12-10) [source: repo-git-log-part2 | as-of: 2026-12-10]
- 605f9dda: 데스크 Scan Add가 Package QR(/pkg?t=)을 알아보고 고른 Pallet에 박스를 싣는다(`load_onto_pallet`, 다른 포장명세서 박스는 거부) — 이전엔 'This QR is not registered'(Taicang 12-10) [source: repo-git-log-part2 | as-of: 2026-12-10]
- 890741c6: 패킹리스트 서식 Size 칸 줄바꿈 허용 — 상향식 Size는 'W:210, CH:2400, PW:200, PH:2344'처럼 길어 Qty·Color 칸을 덮었다 [source: repo-git-log-part2 | as-of: 2026-12-10]
