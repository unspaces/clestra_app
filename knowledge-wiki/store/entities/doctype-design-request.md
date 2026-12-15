---
name: doctype-design-request
description: Design Request(DR, 설계 요청). 프로젝트별 설계·주문 요청 문서로, 승인되면 "Get Items from Design Request"·Create > Sales Order로 CSO 초안이 되고 SO Status로 후속 주문 진행을 보여 준다
aliases: ["Design Request", "설계 요청", "DR", "design_request"]
metadata:
  type: doctype
---
## Current picture
- Design Request(DR)는 Clestra Selling 모듈의 제출형 설계·주문 요청 문서다(필드 52개, 제목 project_name); 제품 행은 dr_finished_items([[doctype-design-request-finished-items]])다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 형식은 `DR-{mpr}-{job}-{contract}-{NN}`(예: DR-3K0-02393-002-01)이고, Job ID 미발급이면 빈 자리를 X로 채운다(2026-09-07~) [source: session-project | as-of: 2026-12-02] [source: repo-git-log-part1 | as-of: 2026-09-07]
- Project의 job_id·계약번호(2026-12-02~)·MPR(2026-12-03~)이 바뀌면 DR 이름도 제출본까지 따라 바뀌고, 같은 이름이 되는 DR은 작성 순으로 -01, -02를 다시 매긴다 [source: session-design-request | as-of: 2026-12-03]
- 승인 워크플로는 CSO와 같은 Draft → Submitted → Reviewed → Approved(분기 Rejected/Cancelled)이고, 주문 없는 요청을 위해 Approved → Complete → Completed가 있다(2026-10-01~) [source: artifact-permission-worksheet | as-of: 2026-07-31] [source: repo-git-log-part2 | as-of: 2026-10-01]
- SO Status(`so_status`: Awaiting / In Progress / Completed)는 CSO.`source_design_request` 링크로만 계산한다: 살아 있는 CSO가 없으면 Awaiting, 제출본이 있으면 Completed, Draft만이면 In Progress [source: repo-git-log-part2 | as-of: 2026-09-29]
- CSO 저장·삭제 때 훅 `on_cso_change`·`on_cso_after_delete`가 SO Status를 갱신하고, CSO 목록의 DR 대시보드는 이 값을 그대로 읽는다 [source: repo-hooks | as-of: 2026-12-14] [source: repo-git-log-part2 | as-of: 2026-09-29]
- 저장된 DR의 Create > Sales Order(2026-09-15~)는 source_design_request를 심은 새 [[doctype-clestra-sales-order]]를 열고 품목을 불러온다 [source: repo-git-log-part1 | as-of: 2026-09-15]
- Approved인 동안 DR은 everyone 읽기 공유된다(다른 회사 DR 첨부를 CSO 작성자가 못 열던 문제) [source: repo-git-log-part1 | as-of: 2026-09-15]
- client_company(라벨 General Contractor)는 시공사, end_client는 발주처(Project.customer)라 서로 다른 값이다 [source: repo-git-log-part1 | as-of: 2026-09-08]
- 통화는 CSO와 같은 규칙으로 validate에서 채우고, ex_work_date가 비면 on_site_date - 1일로 채운다 [source: repo-git-log-part1 | as-of: 2026-09-07] [source: repo-git-log-part1 | as-of: 2026-09-08]
- 코드 소유는 [[session-design-request]]이고 2026-12-01~15에는 DR 코드 변경이 없었다; 열린 주제는 보드 36(제안 7건, On Hold) 하나다 [source: session-design-request | as-of: 2026-12-15]
- FB-00349 정리로 2026-12-03 DR 5건 이름을 Project 번호에 맞췄고, 99999 그룹 5건·취소본 2건·계약번호가 빈 Draft 3건은 그대로 뒀다 [source: session-design-request | as-of: 2026-12-03]
- 실제 사용: [[netflix-seoul]]에는 DR이 0건이라 SO 자동화 PoC 1순위를 DR 흐름 대신 설계팀 엑셀 가져오기로 바꾸자는 제안이 나왔다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 다른 절: DocType 정의, 필드, 승인 워크플로, 이름 규칙과 Project 연동, CSO 연동·훅·대시보드, 리스트·권한, 변경 이력, FB-00349 이름 불일치 정리, 실제 사용 현황과 자동화 제안, 제안만 된 개선 [source: repo-doctypes | as-of: 2026-12-14]

## DocType 정의 (repo 기준)
- 모듈은 Clestra Selling(폴더 `clestra_selling`)이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그는 is_submittable이다 [source: repo-doctypes | as-of: 2026-12-14]
- 제목 필드는 project_name이고, 이 자료의 DocType 정의에는 autoname 항목이 없다 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할은 Design Manager, Design User, Sales Manager, Sales Master Manager, Sales User, System Manager이다 [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 52개이며 필수 필드는 project(→[[doctype-project]]), created_by(→[[doctype-user]]), set_warehouse("Factory"→[[doctype-warehouse]]), shipping_method, sales_person(→[[doctype-user]]), country(→[[doctype-country]]), city(→[[doctype-city]]), ex_work_date, on_site_date, due_date이다 [source: repo-doctypes | as-of: 2026-12-14]
- 그 밖의 Link 필드: company→[[doctype-company]], project_manager→[[doctype-user]], factory_currency·local_currency→[[doctype-currency]], point_value→[[doctype-point-value]], client_company("General Contractor")·end_client("End Client")→[[doctype-customer]], contact_person→[[doctype-contact]], building_name("Building Name")→[[doctype-address]], amended_from→[[doctype-design-request]] [source: repo-doctypes | as-of: 2026-12-14]
- 자식 표: additional_features(Table MultiSelect)→[[doctype-additional-features-multiselect]], drawing_type(Table MultiSelect)→[[doctype-drawing-type-multiselect]], print_attachments→[[doctype-clestra-sales-order-attachment]], dr_product_table→[[doctype-design-request-product]], dr_finished_items("Products")→[[doctype-design-request-finished-items]] [source: repo-doctypes | as-of: 2026-12-14]
- Select: so_status(Awaiting/In Progress/Completed), request_type(Sales Order/Design/B/Q/B/Q + Design), sales_status(OIF/Panic/Pre Order), shipping_method(Sea/Air/Truck/Courier), scope_of_supply(Supply Ex-Work/Supply Transport/Supply + Supervisor/Supply + Erect), incoterms(DDP/Domestic/FOB/CFR/CIF/EXW…) [source: repo-doctypes | as-of: 2026-12-14]
- 그 밖의 필드: project_name, date, extra_features("Detailed Description"), company_abbr, created_by_name, mpr, job_id, contract_no, expected_qty_lm, contract_amount, exchange_rate, exchange_rate_date, client_remarks, dr_notes, zip_code, street_address, local_project_no, forwarding, one_ton_truck_only("1-Ton Truck Only"), urgent [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 가리키는 곳: [[doctype-clestra-sales-order]](source_design_request) [source: repo-doctypes | as-of: 2026-12-14]
- Design Request에는 Finished Items 자식 표(SO Finished Items와 거의 같은 필드)와 판넬 모듈 규칙 `panel_module_size`(1000 / Equal / Customize)가 있고, SO는 "Get Items from Design Request" 버튼으로 품목을 옮긴다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 승인 워크플로 (권한 워크시트 기준)
- 2026-07-31 시점 Design Request 승인 절차는 운영에서 아직 강제되지 않았고, [[doctype-clestra-sales-order]]와 같은 상태(Draft → Submitted → Reviewed → Approved, Rejected/Cancelled)와 기본 역할(Design User, Sales Order Approver, Design Manager)로 초안이 잡혔다 [source: artifact-permission-worksheet | as-of: 2026-07-31]
- Design Request는 제출형(submittable) 문서로 Submit / Cancel / Revise 권한이 적용된다 [source: artifact-permission-worksheet | as-of: 2026-07-31]

## 이름 규칙과 Project 연동(연쇄 변경)
- DR 이름은 `DR-{mpr}-{job}-{contract}-{NN}` 형식이다(예: `DR-3K0-02393-002-01`) [source: session-project | as-of: 2026-12-02]
- DR.mpr와 DR.contract_no는 project에서 fetch_from하는 Data 칸이며, 제출된 DR에서는 다시 가져오지 않는다 [source: session-design-request | as-of: 2026-12-02]
- Project는 `project_group_id`로 Project Group([[doctype-project-group]])에 연결되고 Project.mpr는 "MPR Code" Link다 [source: session-design-request | as-of: 2026-12-02]
- 2026-12-02까지는 job_id 변경만 이름 연쇄 변경이 됐다(propagate_job_id_change → rekey_project_name → design_request.rename_for_job_id) [source: session-design-request | as-of: 2026-12-02]
- 2026-12-02 Project 계약번호 정정 때 `DR-3K0-02393-001-01` → `DR-3K0-02393-002-01`로 rename하고(contract_no 002, Info Comment 남김) tabSeries `DR-3K0-02393-002-`를 1로 맞췄다 [source: session-project | as-of: 2026-12-02]
- 2026-12-02 결정된 "Change Contract No"(3안)는 계약번호 변경 시 [[doctype-project]]와 함께 DR 이름도 바꾼다 [source: session-project | as-of: 2026-12-02]
- 2026-12-02 Project 세션([[session-project]])이 계약번호 연쇄 변경을 배포했다: Project의 "Change Contract No" 버튼으로 바꾸면 그 Project DR 이름의 계약번호 자리만 바뀐다(`DR-{mpr}-{job}-{새 번호}-{tail}`, 제출본 포함). 옛 계약번호가 이름에 있는 DR만 바꾸고, 바꿀 이름이 이미 있으면 건너뛰며, contract_no 값·Info Comment·tabSeries 카운터를 맞춘다(utils/project_naming.py `_rename_children_for_contract`, `change_contract_no`, `propagate_contract_no_change`) [source: session-design-request | as-of: 2026-12-02]
- 2026-12-03 Project 세션이 MPR 연쇄 변경을 배포했다: Project.mpr를 바꿔 저장하면 on_update(propagate_id_change)가 Project → DR 전부(제출본 포함) → Draft CSO 이름의 MPR 자리와 mpr 값·tabSeries·Info Comment를 맞춘다(project_naming._rename_children). 제출된 CSO가 있으면 MPR 변경을 막고(guard_mpr_change) MPR 칸은 잠그지 않았다 [source: session-design-request | as-of: 2026-12-03]
- 이름의 MPR·계약번호 자리가 옛 값도 새 값도 아닌 DR은 연쇄 변경에서 건너뛴다. DR 쪽 새 함수 없이 project_naming.py 안에서 처리하며 design_request.*는 수정되지 않았다 [source: session-design-request | as-of: 2026-12-03]
- 같은 이름이 되는 DR은 작성 순으로 -01, -02를 다시 매긴다(사용자 지시 2026-12-03: "같은 이름의 DR의 경우 먼저 작성된 순으로 -01, -02를 다시 매겨주세요.") [source: session-design-request | as-of: 2026-12-03]
- `frappe.model.rename_doc.rename_doc(..., force=True)`는 커밋하지 않고 File/DocShare/Comment 참조를 옮기므로 롤백으로 시험 실행할 수 있다 [source: session-design-request | as-of: 2026-12-02]
- Project의 job_id·MPR·contract_no 변경 때 `propagate_job_id_change`·`propagate_id_change`가 DR 이름도 따라 바꾼다 [source: repo-hooks | as-of: 2026-12-14]

## CSO 연동·훅·대시보드
- hooks.py CSO on_change 목록: billing_master_preview.on_cso_workflow_change, design_request.on_cso_change, pcs.on_source_change([[session-quotation]]); after_delete: design_request.on_cso_after_delete. 이 두 DR 훅이 SO 저장·삭제 때 DR SO Status를 갱신한다 [source: session-design-request | as-of: 2026-12-03]
- 2026-12-14 hooks.py 확인: CSO `on_change`의 `clestra_app.clestra_selling.doctype.design_request.design_request.on_cso_change`는 연결된 DR의 SO Status를 링크·docstatus가 바뀐 경우만 갱신하고, `after_delete`의 `on_cso_after_delete`는 on_change가 행 삭제 전에 불려 지워질 주문이 보이는 문제 때문에 삭제 뒤 최종 SO Status를 다시 정한다 [source: repo-hooks | as-of: 2026-12-14]
- DR 대시보드는 DR.so_status를 읽도록 SO 세션([[session-sales-order]])이 바꿨다(보드 35 Done) [source: session-design-request | as-of: 2026-12-02]
- DR.print_attachments는 공유 자식 doctype [[doctype-clestra-sales-order-attachment]]를 쓰고, eClestra Main([[session-eclestra-main]])이 여기에 file_category를 더했다 [source: session-design-request | as-of: 2026-12-02]
- DR 관련 패치: `share_approved_design_requests`, `adopt_design_request_orphan_files` [source: repo-hooks | as-of: 2026-12-14]

## 리스트·권한
- 2026-12-03 사용자가 DR 리스트 뷰를 고쳐 job_id 필드를 리스트 열과 리스트 필터에 보이게 했다(design_request.json, 커밋 fc2a9e99). 기존 리스트 스크립트는 Assigned To와 SO Status 열을 끼워 넣는다 [source: session-design-request | as-of: 2026-12-03] [source: repo-git-log-part2 | as-of: 2026-12-03]
- 1366px 이하 화면에서는 Frappe가 리스트 열을 4개로 잘라 Job ID 열이 안 보일 수 있다(직접 확인은 안 함) [source: session-design-request | as-of: 2026-12-03]
- [[doctype-additional-features]]와 [[doctype-drawing-type]]은 2026-12-03부터 Custom DocPerm이 있어 권한은 Role Permission Manager에서만 바꾼다 [source: session-design-request | as-of: 2026-12-03]
- 2026-12-03 Photo 세션([[session-photo]])이 Additional Features 값 "Auto Blind"를 "Blind"로 바꿨다(rename_doc). 이 값을 쓰는 DR과 DR.extra_features는 0건이었다 [source: session-design-request | as-of: 2026-12-03]

## 변경 이력
- 2026-08-12 [[doctype-clestra-sales-order]]의 DR 불러오기 목록 누락과 DR 스크롤 위치를 고쳤다 [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-12 `Design Request.company`를 `fetch_from="project.company"` + read_only=1로 바꿨다; project가 reqd라 회사가 비지 않고, fetch_if_empty가 없어 project를 바꾸면 company도 따라간다(예: PROJ-1G0-62004-000-001 → Clestra Singapore([[clestra-singapore]])) [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-12 DR 불러오기 회사 필터에 회사 공유 묶음(HK↔SG)을 두었고, "company is not set" OR 조건은 철회했으며, company가 비어 있던 DR 3건을 Project.company로 채웠다(빈 company 0건) [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-13 SO의 DR 불러오기는 제품 표를 통째로 교체하는 동작이라 단일 선택이며, 코어 MultiSelectDialog를 서브클래싱해 체크 1건으로 제한하고 Company 컬럼·Project 프리필을 둔다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 DR 다이얼로그 Project 프리필이 첫 조회에 걸리지 않던 문제(Link set_value 비동기)를 get_filters_from_setters 폴백으로 고쳤다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-27 `e635f043`·`06ddc6de` Approve/Submit을 Actions 드롭다운에서 빼서 그 왼쪽에 btn-primary 버튼으로 세운다(Approve를 누르려다 Reject을 눌렀다는 제보 2026-08-27; Review/Reject/Cancel/Help는 Actions에 남음; DR·CSO 폼 스크립트가 같은 전역 스코프라 `clestra.workflow` 네임스페이스에 대입) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `f640d763` DR 리스트뷰 Created By 뒤에 Assigned To(_assign) 컬럼을 setup_columns 결과에 직접 끼워 넣는다(표준 필드라 in_list_view 불가; 이메일 대신 이름 표시, 클릭하면 필터) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-28 승인된 DR과 후속 CSO 진행 상태를 CSO 리스트 상단 Design Request Dashboard로 보인다([[doctype-clestra-sales-order]]) [source: repo-git-log-part1 | as-of: 2026-08-28]
- 2026-09-07 `2b44dce8` 계약 미확정 건의 Job ID 미발급 상태 지원(DR 몫): DR autoname 빈 세그먼트를 Project와 같은 X로 채운다(DR-1V4-X-061-01; 이전 DR-1V4--061-01) — Project Group 쪽 job_id_pending은 [[doctype-project-group]] [source: repo-git-log-part1 | as-of: 2026-09-07]
- 2026-09-07 `e727d5a7`·`fe285db6` factory_currency/local_currency를 CSO와 같은 규칙(set_factory_currency_from_warehouse / set_local_currency_from_company)으로 validate에서 채운다 — 이전엔 채우는 로직이 없어 신규 폼의 시스템 기본통화(KRW)가 남아, 라이브 46건 중 Taicang인데 factory_currency=KRW 9건, Hong Kong인데 local_currency=KRW 8건이었다; 규칙: 이번 저장에서 사용자가 통화를 직접 바꿨으면 그대로, 신규 문서는 비었을 때만, 저장된 문서는 통화를 안 건드리고 창고·회사만 바꿨을 때 따라감 [source: repo-git-log-part1 | as-of: 2026-09-07]
- 2026-09-08 `6ac479c5` Client Information 섹션을 Customer Information으로, client_company 라벨을 General Contractor로 바꾸고 값은 Project.general_contractor에서 받는다; end_client(read_only, fetch_from project.customer)를 신설해 기존 46건 백필; Building Name을 Address 링크로 바꿨고 워크플로 버튼 중복을 없앴다 — Project.customer는 발주처(End Client), DR client는 시공사(GC)라 다른 값 [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-08 zip_code를 숨겼다(우편번호 정본은 Address.pincode, 기존 값 4건은 컬럼에 남음); 새 Address의 country 기본값은 앱 address.js set_default_country가 정한다 [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-08 `7f622a04` ex_work_date가 비어 있을 때만 서버가 on_site_date - 1일로 채운다(둘 다 reqd라 Data Import·API에서 on_site_date만으로 저장 가능; CSO `_derive_ex_work_date`와 같은 규칙, 덮어쓰지 않음) [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-08 `d9e348d8` drawing_type을 다중 선택(Table MultiSelect → [[doctype-drawing-type-multiselect]])으로 바꾸고 옵션 doctype [[doctype-drawing-type]]을 새로 만들어 기존 Select 옵션 4개(Floor Plan/Elevation/Detail/Others)를 시드했다 [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-08 `4f3f49a3` Extra Features 섹션 extra_features 바로 위에 additional_features(Table MultiSelect)를 넣었다 — Project References가 쓰던 [[doctype-additional-features-multiselect]]를 그대로 재사용(기존 35행 영향 없음) [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-10 `6ae54265` 표시 높이(clch_type/base_type → 높이) 작성자를 서버 하나로: 화면 자식 트리거 `_dr_fetch_numeric_value`가 가드 없이 Selection Library.numeric_value로 덮던 것을 없앴다(CSO에서 2026-09-09에 고친 구조 이식) [source: repo-git-log-part1 | as-of: 2026-09-10]
- 2026-09-15 `8b28338d` 저장된 DR에 Create > Sales Order 버튼(CSO create 권한이 있을 때만): route_options로 source_design_request를 심어 새 CSO를 연다; 이전엔 CSO를 먼저 만들고 "Get Items from Design Request"로 DR을 골라야 했다 [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2026-09-15 `c410bc66` Approved인 동안 DR을 everyone 읽기 공유한다(on_change → `_sync_approved_share`, 패치 share_approved_design_requests) — 다른 회사 DR의 첨부를 CSO 작성 담당자가 못 열었고, 원인은 Company 기준 User Permission(이 사이트 116건)이었다(File 권한은 부모 문서 권한을 따름) [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2026-09-15 `84be8f48` 저장 전에 올린 첨부가 임시 이름(new-design-request-…)에 붙어 업로더만 열 수 있던 문제 수정(DR-3K0-01080-057-01; 패치 adopt_design_request_orphan_files) — CSO·PBM은 이미 `_adopt_orphan_files`로 고쳐 두었다 [source: repo-git-log-part1 | as-of: 2026-09-15]
- 752f1076: `dr_name_for_job_id` / `rename_for_job_id`에 `old_job_id` 선택 인자 추가 — Project가 다른 그룹으로 옮겨져 이미 발급된 job 번호가 바뀌어도 DR 이름이 따라간다; 주지 않으면 기존 동작(X/빈 세그먼트만 교체 = Issue Job ID 경로)이라 `codification.issue_job_id`는 무영향, 그 밖의 번호가 박힌 이름은 보호(skipped), tail(일련번호·개정본 -1 접미사) 보존 [source: repo-git-log-part2 | as-of: 2026-09-23]
- 416e5c16: `so_status` 필드(Select: Awaiting / In Progress / Completed, 기본 Awaiting, Status 섹션 sales_status 옆, read_only, no_copy — Amend는 새 요청이라 다시 계산) — 사용자 결정: 대시보드 상태는 Design Request 문서에서 가져온다 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 4cd64a93: SO Status 계산 규칙 `so_status_from_orders` — 기준은 CSO.`source_design_request` 링크 하나(번호·Project로 추정하지 않음); docstatus 2(Rejected·Cancelled) 제외 후 없으면 Awaiting / docstatus 1이 하나라도 있으면 Completed / Draft만이면 In Progress [source: repo-git-log-part2 | as-of: 2026-09-29]
- 4cd64a93: `refresh_so_status`는 값이 바뀔 때만 `frappe.db.set_value(update_modified=False)`로 쓴다(DR은 submittable이라 save가 제출본에서 막힘), 연결된 CSO의 생성·제출·취소·삭제 때 갱신 [source: repo-git-log-part2 | as-of: 2026-09-29]
- ff410edd: so_status 75건 백필과 연결 누락 7건의 CSO 14건 링크 보정을 마쳤다 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 3c74992c: 주문이 없는 요청(request_type이 Design · B/Q 등 "Sales Order"가 아님)은 CSO가 생기지 않아 so_status가 영원히 Awaiting이었다(Approved Design 7건) — 워크플로 Design Request Approval에 Completed 상태와 전이 Approved → Complete → Completed(Sales Order Approver, 조건 request_type != "Sales Order"), Completed → Reopen → Approved(Sales Manager)를 추가 [source: repo-git-log-part2 | as-of: 2026-10-01]
- 3c74992c: `so_status_from_orders(completed=)` — 워크플로 상태가 Completed면 so_status도 Completed; 누가·언제는 워크플로 Comment가 남긴다 [source: repo-git-log-part2 | as-of: 2026-10-01]
- 66bc53fd: Submit 버튼을 누르면 frappe.confirm으로 한 번 되묻는다(DR·CSO 공용 clestra.workflow 블록), Approve는 그대로 [source: repo-git-log-part2 | as-of: 2026-10-02]
- a4980cf6/d49747a8: Project의 계약번호·MPR이 바뀌면 DR 이름도 함께 바뀐다 [source: repo-git-log-part2 | as-of: 2026-12-03]

## FB-00349 이름 불일치 정리 (2026-11~12)
- 원인: 2026-11-04 한 영업 사용자가 Project.mpr를 3K0→1K0(계약번호 1000→000)로 바꿨는데 이름 연쇄 변경이 없었다 [source: session-design-request | as-of: 2026-12-02]
- 조치: `DR-3K0-99999-1000-01` → `DR-1K0-99999-1000-01`로 바꾸고 DR.mpr=1K0, Info Comment, 파일 1·공유 1·댓글을 옮겨 Resolved [source: session-design-request | as-of: 2026-12-02]
- 남은 불일치(2026-12-02): 계약번호 자리 1000 vs Project 000, Project 이름 PROJ-3K0-99999-1000-001, 이름의 MPR이 어긋난 Project 21건과 DR 5건. 인계 문서로 [[session-project]]에 넘겼다(보드 48) [source: session-design-request | as-of: 2026-12-02]
- 2026-12-03 Project 세션이 계약번호가 어긋난 Project 10건과 MPR이 어긋난 Project 18건(사용자 승인) 이름을 정리했고, 99999 그룹은 사용자 결정으로 그대로 둔다 [source: session-design-request | as-of: 2026-12-03]
- 제출된 CSO가 있는 Project 3건(02266, 00539, 01800)은 사용자 결정이 필요한 건으로 분류됐다 [source: session-design-request | as-of: 2026-12-03]
- 2026-12-03 DR 5건 이름 변경: DR-X-02386-X-01 → DR-1K0-02386-000-01(9-23 작성), DR-1K0-02387-001-01 → DR-7K0-02387-001-02(9-28), DR-1K0-02389-000-01 → DR-1K0-02389-001-01(9-30), DR-1K0-02389-001-01 → DR-1K0-02389-001-02(10-16), DR-1W0-11277-001-01 → DR-1W0-11277-000-02(10-22). 첨부·공유·댓글·연결 SO가 새 이름으로 옮겨졌고 MPR·계약번호 칸도 맞췄다 [source: session-design-request | as-of: 2026-12-03]
- 이름을 바꾼 DR의 변경 전 상태: DR-X-02386-X-01 Approved, DR-1K0-02387-001-01 Completed, DR-1K0-02389-000-01 Completed, DR-1W0-11277-001-01 Submitted — 제출·완료된 DR도 rename 대상이었다 [source: session-design-request | as-of: 2026-12-03]
- 처음(04:58 UTC)에는 4건만 바꿀 계획이었고 뒤 3건은 이름이 겹쳐 -02가 되므로 승인을 구했다; 번호가 바뀌는 것이 곤란하면 DR-X-02386-X-01 한 건만 바꾸는 대안도 냈다. 사용자의 작성 순 재번호 지시로 02389의 기존 -01(10-16 작성)도 -02로 옮겨 5건이 됐다 [source: session-design-request | as-of: 2026-12-03]
- Project 세션 통보(2026-12-03): Project rename으로 DR의 project 링크는 모두 새 이름을 가리키고, PROJ-1K0-02266-000 → PROJ-3K0-02266-001-001의 DR(DR-3K0-02266-001-01/-02)은 이미 맞았으며, DR-X-02387-X-02는 취소본이다 [source: session-design-request | as-of: 2026-12-03]
- 02387은 사용자 지시대로 -02로 했지만, 이 문서(9-28)가 기존 DR-7K0-02387-001-01(9-29)보다 먼저 작성돼 번호가 작성 순서와 반대다 [source: session-design-request | as-of: 2026-12-03]
- 그대로 둔 것: 99999 그룹 DR 5건(사용자 결정), 취소본 2건, 계약번호가 비어 이름에 `--`로 들어간 Draft 3건 [source: session-design-request | as-of: 2026-12-03]

## 실제 사용 현황과 자동화 제안
- [[netflix-seoul]] 건에는 Design Request가 0건이라, 분석 문서가 제안한 DR 경유 흐름은 그 프로젝트에서 쓰인 적이 없다; 그래서 SO 자동화 PoC 1순위를 DR 흐름에서 설계팀 엑셀 가져오기로 바꾸자고 제안했다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- Design Request에 Drawing Type = Detail 값이 있어, 표준 상세도([[doctype-detail-drawing]])를 DR에서 링크하는 안이 제안됐다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 분석 문서는 설계팀 엑셀 차수별 시트 → Design Request 초안(Finished Items) → "Get Items from Design Request" → Clestra Sales Order 초안을 SO 자동화 흐름으로 제안했다([[drawing-automation]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 제안만 된 개선 (보드 36, On Hold)
- 7건: Create > Sales Order를 Approved일 때만, Submitted 단계 공유, DR track_changes, CSO 통화 규칙 맞추기, 옛 extra_features 문구 4개, end_client read_only 해제, CSO에서 같은 Project Group의 DHS([[doctype-door-hardware-spec]]) 고르기(SO 세션 몫). 사용자가 요청할 때만 진행 [source: session-design-request | as-of: 2026-12-02]
