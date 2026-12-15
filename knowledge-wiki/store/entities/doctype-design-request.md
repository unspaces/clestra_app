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
