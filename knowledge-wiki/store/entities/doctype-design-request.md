---
name: doctype-design-request
description: Design Request. 설계 요청 문서
aliases: ["Design Request", "설계 요청", "DR"]
metadata:
  type: doctype
---
## 이름과 Project 연동 (session-project)
- DR 이름은 `DR-{mpr}-{job}-{contract}-{NN}` 형식이다(예: `DR-3K0-02393-002-01`) [source: session-project | as-of: 2026-12-02]
- 2026-12-02 Project 계약번호 정정 때 `DR-3K0-02393-001-01` → `DR-3K0-02393-002-01`로 rename하고(contract_no 002, Info Comment 남김) tabSeries `DR-3K0-02393-002-`를 1로 맞췄다 [source: session-project | as-of: 2026-12-02]
- 2026-12-02 결정된 "Change Contract No"(3안)는 계약번호 변경 시 [[doctype-project]]와 함께 DR 이름도 바꾼다 [source: session-project | as-of: 2026-12-02]

## 이름 연동 규칙 (Design Request 세션)
- DR.mpr와 DR.contract_no는 project에서 fetch_from하는 Data 칸이며, 제출된 DR에서는 다시 가져오지 않는다 [source: session-design-request | as-of: 2026-12-02]
- Project는 `project_group_id`로 Project Group에 연결되고 Project.mpr는 "MPR Code" Link다 [source: session-design-request | as-of: 2026-12-02]
- 2026-12-02까지는 job_id 변경만 이름 연쇄 변경이 됐다(propagate_job_id_change → rekey_project_name → design_request.rename_for_job_id) [source: session-design-request | as-of: 2026-12-02]
- 2026-12-02 Project 세션이 계약번호 연쇄 변경을 배포했다: Project의 "Change Contract No" 버튼으로 바꾸면 그 Project DR 이름의 계약번호 자리만 바뀐다(`DR-{mpr}-{job}-{새 번호}-{tail}`, 제출본 포함). 옛 계약번호가 이름에 있는 DR만 바꾸고, 바꿀 이름이 이미 있으면 건너뛰며, contract_no 값·Info Comment·tabSeries 카운터를 맞춘다(utils/project_naming.py `_rename_children_for_contract`, `change_contract_no`, `propagate_contract_no_change`) [source: session-design-request | as-of: 2026-12-02]
- 2026-12-03 Project 세션이 MPR 연쇄 변경을 배포했다: Project.mpr를 바꿔 저장하면 on_update(propagate_id_change)가 Project → DR 전부(제출본 포함) → Draft CSO 이름의 MPR 자리와 mpr 값·tabSeries·Info Comment를 맞춘다(project_naming._rename_children). 제출된 CSO가 있으면 MPR 변경을 막고(guard_mpr_change) MPR 칸은 잠그지 않았다 [source: session-design-request | as-of: 2026-12-03]
- 이름의 MPR·계약번호 자리가 옛 값도 새 값도 아닌 DR은 연쇄 변경에서 건너뛴다. DR 쪽 새 함수 없이 project_naming.py 안에서 처리하며 design_request.*는 수정되지 않았다 [source: session-design-request | as-of: 2026-12-03]
- 같은 이름이 되는 DR은 작성 순으로 -01, -02를 다시 매긴다(사용자 지시 2026-12-03: "같은 이름의 DR의 경우 먼저 작성된 순으로 -01, -02를 다시 매겨주세요.") [source: session-design-request | as-of: 2026-12-03]
- `frappe.model.rename_doc.rename_doc(..., force=True)`는 커밋하지 않고 File/DocShare/Comment 참조를 옮기므로 롤백으로 시험 실행할 수 있다 [source: session-design-request | as-of: 2026-12-02]

## FB-00349 이름 불일치 정리 (2026-11~12)
- 원인: 2026-11-04 사용자 ej.cho가 Project.mpr를 3K0→1K0(계약번호 1000→000)로 바꿨는데 이름 연쇄 변경이 없었다 [source: session-design-request | as-of: 2026-12-02]
- 조치: `DR-3K0-99999-1000-01` → `DR-1K0-99999-1000-01`로 바꾸고 DR.mpr=1K0, Info Comment, 파일 1·공유 1·댓글을 옮겨 Resolved [source: session-design-request | as-of: 2026-12-02]
- 남은 불일치(2026-12-02): 계약번호 자리 1000 vs Project 000, Project 이름 PROJ-3K0-99999-1000-001, 이름의 MPR이 어긋난 Project 21건과 DR 5건. 인계 문서로 Project 세션에 넘겼다(보드 48) [source: session-design-request | as-of: 2026-12-02]
- 2026-12-03 Project 세션이 계약번호가 어긋난 Project 10건과 MPR이 어긋난 Project 18건(사용자 승인) 이름을 정리했고, 99999 그룹은 사용자 결정으로 그대로 둔다 [source: session-design-request | as-of: 2026-12-03]
- 제출된 CSO가 있는 Project 3건(02266, 00539, 01800)은 사용자 결정이 필요한 건으로 분류됐다 [source: session-design-request | as-of: 2026-12-03]
- 2026-12-03 DR 5건 이름 변경: DR-X-02386-X-01 → DR-1K0-02386-000-01(9-23 작성), DR-1K0-02387-001-01 → DR-7K0-02387-001-02(9-28), DR-1K0-02389-000-01 → DR-1K0-02389-001-01(9-30), DR-1K0-02389-001-01 → DR-1K0-02389-001-02(10-16), DR-1W0-11277-001-01 → DR-1W0-11277-000-02(10-22). 첨부·공유·댓글·연결 SO가 새 이름으로 옮겨졌고 MPR·계약번호 칸도 맞췄다 [source: session-design-request | as-of: 2026-12-03]
- 02387은 사용자 지시대로 -02로 했지만, 이 문서(9-28)가 기존 DR-7K0-02387-001-01(9-29)보다 먼저 작성돼 번호가 작성 순서와 반대다 [source: session-design-request | as-of: 2026-12-03]
- 그대로 둔 것: 99999 그룹 DR 5건(사용자 결정), 취소본 2건, 계약번호가 비어 이름에 `--`로 들어간 Draft 3건 [source: session-design-request | as-of: 2026-12-03]

## 리스트·첨부·훅
- 2026-12-03 사용자가 DR 리스트 뷰를 고쳐 job_id 필드를 리스트 열과 리스트 필터에 보이게 했다(design_request.json, 커밋 fc2a9e99). 기존 리스트 스크립트는 Assigned To와 SO Status 열을 끼워 넣는다 [source: session-design-request | as-of: 2026-12-03]
- 1366px 이하 화면에서는 Frappe가 리스트 열을 4개로 잘라 Job ID 열이 안 보일 수 있다(직접 확인은 안 함) [source: session-design-request | as-of: 2026-12-03]
- DR.print_attachments는 공유 자식 doctype [[doctype-clestra-sales-order-attachment]]를 쓰고, eClestra Main이 여기에 file_category를 더했다 [source: session-design-request | as-of: 2026-12-02]
- hooks.py CSO on_change 목록: billing_master_preview.on_cso_workflow_change, design_request.on_cso_change, pcs.on_source_change(Quotation 세션); after_delete: design_request.on_cso_after_delete. 이 두 DR 훅이 SO 저장·삭제 때 DR SO Status를 갱신한다 [source: session-design-request | as-of: 2026-12-03]
- DR 대시보드는 DR.so_status를 읽도록 SO 세션이 바꿨다(보드 35 Done) [source: session-design-request | as-of: 2026-12-02]
- [[doctype-additional-features]]와 [[doctype-drawing-type]]은 2026-12-03부터 Custom DocPerm이 있어 권한은 Role Permission Manager에서만 바꾼다 [source: session-design-request | as-of: 2026-12-03]
- 2026-12-03 Photo 세션이 Additional Features 값 "Auto Blind"를 "Blind"로 바꿨다(rename_doc). 이 값을 쓰는 DR과 DR.extra_features는 0건이었다 [source: session-design-request | as-of: 2026-12-03]
- 2026-12-14 hooks.py 확인: CSO `on_change`의 `clestra_app.clestra_selling.doctype.design_request.design_request.on_cso_change`는 연결된 DR의 SO Status를 링크·docstatus가 바뀐 경우만 갱신하고, `after_delete`의 `on_cso_after_delete`는 on_change가 행 삭제 전에 불려 지워질 주문이 보이는 문제 때문에 삭제 뒤 최종 SO Status를 다시 정한다 [source: repo-hooks | as-of: 2026-12-14]
- Project의 job_id·MPR·contract_no 변경 때 `propagate_job_id_change`·`propagate_id_change`가 DR 이름도 따라 바꾼다 [source: repo-hooks | as-of: 2026-12-14]
- DR 관련 패치: `share_approved_design_requests`, `adopt_design_request_orphan_files` [source: repo-hooks | as-of: 2026-12-14]

## 제안만 된 개선 (보드 36, On Hold)
- 7건: Create > Sales Order를 Approved일 때만, Submitted 단계 공유, DR track_changes, CSO 통화 규칙 맞추기, 옛 extra_features 문구 4개, end_client read_only 해제, CSO에서 같은 Project Group의 DHS 고르기(SO 세션 몫). 사용자가 요청할 때만 진행 [source: session-design-request | as-of: 2026-12-02]

## 변경 이력 (repo-git-log-part1)
- 2026-08-12 [[doctype-clestra-sales-order]]의 DR 불러오기 목록 누락과 DR 스크롤 위치를 고쳤다 [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-12 `Design Request.company`를 `fetch_from="project.company"` + read_only=1로 바꿨다; project가 reqd라 회사가 비지 않고, fetch_if_empty가 없어 project를 바꾸면 company도 따라간다(예: PROJ-1G0-62004-000-001 → Clestra Singapore) [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-12 DR 불러오기 회사 필터에 회사 공유 묶음(HK↔SG)을 두었고, "company is not set" OR 조건은 철회했으며, company가 비어 있던 DR 3건을 Project.company로 채웠다(빈 company 0건) [source: repo-git-log-part1 | as-of: 2026-08-12]
- 2026-08-13 SO의 DR 불러오기는 제품 표를 통째로 교체하는 동작이라 단일 선택이며, 코어 MultiSelectDialog를 서브클래싱해 체크 1건으로 제한하고 Company 컬럼·Project 프리필을 둔다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 DR 다이얼로그 Project 프리필이 첫 조회에 걸리지 않던 문제(Link set_value 비동기)를 get_filters_from_setters 폴백으로 고쳤다 [source: repo-git-log-part1 | as-of: 2026-08-13]

## 승인 워크플로 (권한 워크시트 기준)
- 2026-07-31 시점 Design Request 승인 절차는 운영에서 아직 강제되지 않았고, [[doctype-clestra-sales-order]]와 같은 상태(Draft → Submitted → Reviewed → Approved, Rejected/Cancelled)와 기본 역할(Design User, Sales Order Approver, Design Manager)로 초안이 잡혔다 [source: artifact-permission-worksheet | as-of: 2026-07-31]
- Design Request는 제출형(submittable) 문서로 Submit / Cancel / Revise 권한이 적용된다 [source: artifact-permission-worksheet | as-of: 2026-07-31]

## 필드·SO 연결 (도면 자동화 분석 기준)
- Design Request에는 Finished Items 자식 표(SO Finished Items와 거의 같은 필드)와 판넬 모듈 규칙 `panel_module_size`(1000 / Equal / Customize)가 있고, SO는 "Get Items from Design Request" 버튼으로 품목을 옮긴다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 분석 문서는 설계팀 엑셀 차수별 시트 → Design Request 초안(Finished Items) → "Get Items from Design Request" → Clestra Sales Order 초안을 SO 자동화 흐름으로 제안했다([[drawing-automation]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 실제 사용 현황
- [[netflix-seoul]] 건에는 Design Request가 0건이라, 분석 문서가 제안한 DR 경유 흐름은 그 프로젝트에서 쓰인 적이 없다; 그래서 SO 자동화 PoC 1순위를 DR 흐름에서 설계팀 엑셀 가져오기로 바꾸자고 제안했다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- Design Request에 Drawing Type = Detail 값이 있어, 표준 상세도([[doctype-detail-drawing]])를 DR에서 링크하는 안이 제안됐다 [source: session-drawing-list-automation | as-of: 2026-11-11]

## 변경 이력
- 752f1076: `dr_name_for_job_id` / `rename_for_job_id`에 `old_job_id` 선택 인자 추가 — Project가 다른 그룹으로 옮겨져 이미 발급된 job 번호가 바뀌어도 DR 이름이 따라간다; 주지 않으면 기존 동작(X/빈 세그먼트만 교체 = Issue Job ID 경로)이라 `codification.issue_job_id`는 무영향, 그 밖의 번호가 박힌 이름은 보호(skipped), tail(일련번호·개정본 -1 접미사) 보존 [source: repo-git-log-part2 | as-of: 2026-09-23]
- 416e5c16: `so_status` 필드(Select: Awaiting / In Progress / Completed, 기본 Awaiting, Status 섹션 sales_status 옆, read_only, no_copy — Amend는 새 요청이라 다시 계산) — 사용자 결정: 대시보드 상태는 Design Request 문서에서 가져온다 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 4cd64a93: SO Status 계산 규칙 `so_status_from_orders` — 기준은 CSO.`source_design_request` 링크 하나(번호·Project로 추정하지 않음); docstatus 2(Rejected·Cancelled) 제외 후 없으면 Awaiting / docstatus 1이 하나라도 있으면 Completed / Draft만이면 In Progress [source: repo-git-log-part2 | as-of: 2026-09-29]
- 4cd64a93: `refresh_so_status`는 값이 바뀔 때만 `frappe.db.set_value(update_modified=False)`로 쓴다(DR은 submittable이라 save가 제출본에서 막힘), 연결된 CSO의 생성·제출·취소·삭제 때 갱신 [source: repo-git-log-part2 | as-of: 2026-09-29]
- ff410edd: so_status 75건 백필과 연결 누락 7건의 CSO 14건 링크 보정을 마쳤다 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 3c74992c: 주문이 없는 요청(request_type이 Design · B/Q 등 "Sales Order"가 아님)은 CSO가 생기지 않아 so_status가 영원히 Awaiting이었다(Approved Design 7건) — 워크플로 Design Request Approval에 Completed 상태와 전이 Approved → Complete → Completed(Sales Order Approver, 조건 request_type != "Sales Order"), Completed → Reopen → Approved(Sales Manager)를 추가 [source: repo-git-log-part2 | as-of: 2026-10-01]
- 3c74992c: `so_status_from_orders(completed=)` — 워크플로 상태가 Completed면 so_status도 Completed; 누가·언제는 워크플로 Comment가 남긴다 [source: repo-git-log-part2 | as-of: 2026-10-01]
- 66bc53fd: Submit 버튼을 누르면 frappe.confirm으로 한 번 되묻는다(DR·CSO 공용 clestra.workflow 블록), Approve는 그대로 [source: repo-git-log-part2 | as-of: 2026-10-02]
