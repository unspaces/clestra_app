---
name: doctype-so-scan
description: SO Scan. One Clestra 시절 SO(수주) 스캔 파일(NAS 보관)을 eClestra 문서로 보여 주는 DocType; Clestra Korea 전용
aliases: ["SO Scan", "SO 스캔", "SO scan", "so_scan"]
metadata:
  type: doctype
---
## 정체와 접근
- SO Scan은 [[session-one-clestra]](#2 One Clestra 세션)이 만든 DocType으로, SO 스캔 원본 파일은 [[synology-nas]]에 있다 [source: session-sales-order | as-of: 2026-12-07]
- 보안 제약(사용자 지시): "SO Scan 은 Clestra Korea 직원만 접근이 가능하도록 해주세요. 다른 디비전에서 봐선 안됩니다." [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-07 SO Scan 바로가기를 Selling 워크스페이스(첫 줄 Item 옆)와 One Clestra 워크스페이스(One Clestra SO 옆)에 넣었다(커밋 daf37198) [source: session-sales-order | as-of: 2026-12-07]
- 바로가기는 SO Scan 읽기 역할이 있는 다른 디비전 사용자에게도 보이지만 눌러도 빈 목록만 나와 파일은 노출되지 않는다 [source: session-sales-order | as-of: 2026-12-07]

## DocType 정의 (repo 기준)
- `SO Scan`은 One Clestra 모듈(폴더 `one_clestra`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `hash`, title_field `file_name` [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: 서울 사무소 NAS의 SO 폴더에 있는 파일(스캔 SO PDF, BQ, 유리 발주, 요청서, 도면 등)을 sales order·project에 연결하며, 파일은 NAS에 두고 여기서 열거나 내려받는다 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design Master, Design User, Manufacturing Manager, Manufacturing User, Sales Manager, Sales Order Approver, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 16개: file_name, project → [[doctype-project]], category(SO / BQ / Glass Order / Request Form), folder_project_name, folder_job_id, issued_date, job_id("Job ID (File Name)"), so_number, revision, match_rule, clestra_sales_order → [[doctype-clestra-sales-order]], one_clestra_so → [[doctype-one-clestra-so]], company → [[doctype-company]], nas_path, size(bytes), issued_checked("Issued Date Read") [source: repo-doctypes | as-of: 2026-12-14]
- 위 16개는 레이아웃 칸(Section/Column Break)을 뺀 데이터 필드 수다 — 이 요약에는 레이아웃 칸이 하나도 없으므로, 2026-12-01 기록의 "18개 필드"와는 세는 기준이 다를 수 있다(2026-12-07 Collapsible Section 추가도 이 요약에는 나타나지 않는다) [source: repo-doctypes | as-of: 2026-12-14]
- `match_rule` 값: SO Name / Sub No / Contract No / Same Folder / Project Only / Project Name / Manual / Unmatched [source: repo-doctypes | as-of: 2026-12-14]
- SO Scan은 NAS를 DSM FileStation API와 읽기 전용 계정으로 읽으며 "01. SO Scan" 폴더만 본다(설계 폴더 03. dwg(backup CD)는 대상 아님). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 미리보기 (2026-12-07, 커밋 5754f148)
- 사용자는 SO Scan 문서를 열면 파일 미리보기가 뜨고 생성은 NAS에 맡기기를 원했다 [source: session-sales-order | as-of: 2026-12-07]
- NAS 썸네일 기능은 PDF·DWG·엑셀에 대해 404로 썸네일을 만들지 않고 사진은 원본을 그대로 돌려주므로, NAS에 미리보기 생성을 맡길 수 없었다 [source: session-sales-order | as-of: 2026-12-07]
- 대신 SO Scan 문서 화면 입력 칸 아래에 원본을 띄운다: PDF는 브라우저 PDF 뷰어로 모든 쪽, 사진은 이미지로 보여 준다. 열 때마다 NAS에서 받아 와 약 2초 걸린다 [source: session-sales-order | as-of: 2026-12-07]
- 20MB가 넘는 파일은 바로 띄우지 않고 "Show preview (N MB)" 버튼을 눌러야 읽는다 [source: session-sales-order | as-of: 2026-12-07]
- DWG·엑셀 등은 미리보기 없이 Download 버튼만 있다 [source: session-sales-order | as-of: 2026-12-07]
- Android Chrome에서는 화면 안에 PDF가 그려지지 않아 Open 버튼으로 연다 [source: session-sales-order | as-of: 2026-12-07]
- 미리보기는 입력 칸 아래에 있어 스크롤해야 보이며, 위로 옮길지는 사용자 선택으로 남았다 [source: session-sales-order | as-of: 2026-12-07]
- SO Scan 미리보기는 JS만 바꾼 것이라 재시작이 필요 없었다 [source: session-sales-order | as-of: 2026-12-07]
- 2022년 4월 이전 주문은 One Clestra SO 데이터 없이 스캔 이미지만 있다 [source: session-sales-order | as-of: 2026-12-08]

## 생성 시점 (2026-11-27)
- 2026-11-27 [[session-one-clestra]]가 새 doctype "SO Scan"을 reload_doc로 신규 생성했다: module=One Clestra, istable 아님, autoname=hash [source: session-formula-library-part1 | as-of: 2026-11-27]
- 생성 직후에는 Custom DocPerm이 0건이라 JSON 표준 권한이 동작했다; permission-manager에서 한 번 손대면 Custom DocPerm이 정본이 되고 JSON `permissions`는 무효가 된다는 지적이 있었다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- CONFLICT: 생성 시 `company` Link에 `ignore_user_permissions`가 없어 Company User Permission이 걸린 사용자는 자기 회사 행만 보였다(~2026-12-01 플래그 설정 전까지) [source: session-formula-library-part1 | as-of: 2026-11-27]
- CONFLICT: repo 기록상 `company`의 `ignore_user_permissions=1`은 2026-11-30 06:52 UTC 커밋 5280f33c(so_scan.json·so_scan.py·hooks.py)에 들어 있어, 자기 회사 행만 보이던 상태는 2026-12-01이 아니라 2026-11-30까지였다(커밋본 hooks.py 문법 오류는 같은 날 5d2e48fa로 바로잡음, 운영 파일은 처음부터 정상) [source: repo-git-log-part2 | as-of: 2026-11-30]
## 구조
- `apps/clestra_app/clestra_app/one_clestra/doctype/so_scan/`에 있으며 `so_scan.json`은 18개 필드, `track_changes` 켜짐. [source: session-one-clestra | as-of: 2026-12-01]
- 파일 구분(category): SO, BQ, Glass Order, Request Form. [source: session-one-clestra | as-of: 2026-12-01]
- 연결 규칙(match rule): SO Name, Sub No, Contract No, Same Folder, Project Only, Project Name, Manual, Unmatched. [source: session-one-clestra | as-of: 2026-12-01]
- `project`는 SO에 연결된 행에서 읽기 전용이고, `company` 필드는 `ignore_user_permissions=1`이다. [source: session-one-clestra | as-of: 2026-12-01]
- NAS 폴더 이름은 모두 "프로젝트명(job_id)" 규칙이며, 사용자 요청으로 프로젝트명·job_id 필드와 필터를 추가했다. [source: session-one-clestra | as-of: 2026-12-01]
- [[one-clestra]]에서 생성된 SO PDF 우측 상단의 생성 날짜(예: "2024-05-10 11:32")를 Issued Date로 기록한다. [source: session-one-clestra | as-of: 2026-12-01]
- Issued Date는 `pdftotext -f 1 -l 1 -bbox - -`로 1쪽 높이 상단 6%, 너비 오른쪽 40% 영역을 읽는다. [source: session-one-clestra | as-of: 2026-12-01]
- 목록·폼의 Open 버튼은 pdf·jpg·png·gif를 브라우저에서 열고, 그 밖의 형식은 Download로 `open_pdf?name=`을 통해 내려받는다. [source: session-one-clestra | as-of: 2026-12-01]
- [[doctype-project]]의 Connections 탭에 SO Scan을 넣었다(사용자 요청 2026-11-27). [source: session-one-clestra | as-of: 2026-11-27]
- 테스트 `test_so_scan.py` 3개(통과): `cd sites && ../env/bin/python -m unittest clestra_app.one_clestra.doctype.so_scan.test_so_scan`. [source: session-one-clestra | as-of: 2026-12-01]

## 동작 규칙 (so_scan.py)
- `validate()`는 LOCKED 필드를 되돌리고, SO에 연결된 행의 Project 변경을 막고, 그 밖의 Project 변경은 match rule을 Manual로 바꾸고 company를 채운다. [source: session-one-clestra | as-of: 2026-12-01]
- `open_pdf`는 read 권한을 확인하고 ROOT 안 경로만 허용하며, INLINE_TYPES만 인라인으로 보이고 나머지는 첨부로 보내며 항상 nosniff를 붙인다. [source: session-one-clestra | as-of: 2026-12-01]
- 주요 함수: `_walk`, `_job_folder`, `match`, `_doc_name_year`, `_link_by_name`, `sync`, `_issued`, `read_issued_dates`, `nightly`, `enqueue_sync`. [source: session-one-clestra | as-of: 2026-12-01]
- `hooks.py` cron `"0 4 * * *"`가 `so_scan.enqueue_sync`를 매일 04:00(KST) long 큐로 실행한다(timeout 4500초, job_id `so_scan_sync`). [source: session-one-clestra | as-of: 2026-12-01]
- `sync`는 사용자가 고른 Project(Manual 행)를 유지한다; 사용자가 직접 Project를 고를 수 있다. [source: session-one-clestra | as-of: 2026-12-01]
- 이름 매칭은 `project_references.py`의 `_name_key`를 재사용한다. [source: session-one-clestra | as-of: 2026-12-01]
- Job 99999는 서로 무관한 소규모 프로젝트를 묶는 번호이므로 job 단위 매칭에서 절대 고르지 않는다(이 오류로 잘못된 연결이 생겨 프로젝트 단위 매칭으로 고쳤다). [source: session-one-clestra | as-of: 2026-12-01]
- 01-국내SO 폴더 외 다른 NAS 폴더(BQ, 유리발주서, 요청서) 파일도 Project에 연결했다; 이 파일들은 job·SO 번호가 없어 Sales Order에는 연결할 수 없다. [source: session-one-clestra | as-of: 2026-12-01]
- 사용자 결정: 연결 안 된 BQ·유리발주서·요청서는 그대로 두고 사용자가 직접 Project를 고른다; 검토 목록으로 이름→Project 매핑을 만들지 않는다. [source: session-one-clestra | as-of: 2026-12-01]
- 모호한 PDF 1,007개는 자동 생성하지 않고 검토 목록(`so_scan_review_20261127.xlsx`)으로 보낸다. [source: session-one-clestra | as-of: 2026-11-27]
- 한 파일에서 고른 Project를 같은 이름 파일에 적용하는 기능은 사용자가 요청할 때만 만든다. [source: session-one-clestra | as-of: 2026-12-01]
- 발행일 읽기 작업은 처음에 NAS에서 내려받는 동안 DB 트랜잭션을 잡고 있었고, 이후 먼저 내려받은 뒤 쓰도록 고쳤다. [source: session-one-clestra | as-of: 2026-12-01]

## 권한 상세 (Clestra Korea 전용)
- 사용자 결정: SO Scan은 [[clestra-korea]] 직원만 본다(Sales Order 세션에서 요청). [source: session-one-clestra | as-of: 2026-12-01]
- 접근 코드(커밋 abac1dda, 2026-12-01, Sales Order 세션): `_is_korea(user)`는 Administrator이거나 Company User Permission에 "Clestra Korea"가 있고 User.company가 "Clestra Korea"일 때 참; `get_permission_query_conditions`는 아니면 `"1=0"`, `has_permission`은 아니면 False. [source: session-one-clestra | as-of: 2026-12-01]
- hooks.py의 두 권한 훅 등록과 `company`의 `ignore_user_permissions=1`은 한 세트로만 동작한다; 플래그가 1인 채 훅을 빼면 SO Scan read 권한이 있는 모든 사용자에게 모든 파일이 보인다. 훅을 없앨 때는 먼저 플래그를 0으로 만든다. [source: session-one-clestra | as-of: 2026-12-01]
- so_scan.py, so_scan.json, hooks.py 중 하나만 checkout·stash·revert하지 않는다; 5280f33c·d6e16935의 hooks.py는 문법 오류가 있어 쓰지 않는다. [source: session-one-clestra | as-of: 2026-12-01]
- Custom DocPerm이 기준이다(JSON 권한은 효과 없음): Design Manager/Master/User, Sales Manager, Sales Order Approver, Sales User = Read·Write; Manufacturing Manager/User = Read; System Manager = Read·Write·Delete·Share. Create는 어느 역할에도 없다. [source: session-one-clestra | as-of: 2026-12-01]
- 쓰기 역할은 사용자가 "영업+디자인 (권장)"으로 골랐다. [source: session-one-clestra | as-of: 2026-12-01]
- 권한 변경은 Role Permission Manager 함수(`frappe.core.page.permission_manager.permission_manager.update`)로만 한다. [source: session-one-clestra | as-of: 2026-12-01]
- Share 권한은 System Manager에만 있어 assign_to 자동 공유(`share.add`)가 막힌다; SO Scan에는 DocShare 행이 없고 Global Search 대상도 아니다. [source: session-one-clestra | as-of: 2026-12-01]
- Connections 건수는 권한 훅을 무시한다(`get_doc_count`가 `get_all`을 쓰고 dashboard.js는 role read만 확인); 이 건수를 숨길지는 보드 82번 ②로 Sales Order 세션이 사용자에게 물은 상태. [source: session-one-clestra | as-of: 2026-12-01]
- 접근 점검: Korea 직원 27명 허용(관리자 포함 "Korea 28명"), 차단된 Korea 직원 0명, 다른 회사 57명 차단(China 16, Hong Kong 12, K.K. 9, Singapore 7, Taicang 6, India 5, 회사 빈칸 2). [source: session-one-clestra | as-of: 2026-12-01]
- 목록 조회 검증: 요청자 계정은 19,201건 모두, Korea가 아닌 사용자는 0건이 보였고 표본 파일 읽기·쓰기도 거부됐다. [source: session-one-clestra | as-of: 2026-12-01]
- 12-02 재시작 점검에서도 Korea 전용 설정(회사 필드 설정, 권한 함수 2개, 훅 등록 2개)이 유지됐다. [source: session-one-clestra | as-of: 2026-12-02]

## 동기화 현황
- 2026-12-01 04:00 동기화: 파일 19,201개(신규 6, 변경 14, 삭제 0), complete=True. [source: session-one-clestra | as-of: 2026-12-01]
- match rule별 파일 수(12-01): Project Only 8,928, Unmatched 3,697, Sub No 3,159, Project Name 2,450, Contract No 364, Same Folder 335, SO Name 268. [source: session-one-clestra | as-of: 2026-12-01]
- Issued Date가 있는 파일은 3,626개(12-01); 그날 4개 PDF를 읽었으나 날짜가 없었다. [source: session-one-clestra | as-of: 2026-12-01]
- PWC JAKARTA(job 20584): AAK SGP와 PWC JAKARTA 폴더가 같은 job을 써 8개 파일이 모두 PROJ-X-20584-X-001에 연결됐고, 담당 사용자가 직접 고친다. [source: session-one-clestra | as-of: 2026-12-01]
- "Job OK" 로그만으로 NAS 접속 성공을 판단하지 않고 출력된 결과 줄을 읽는다. [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-02 04:00 동기화: 전체 19,205개, 신규 4, 변경 9, 삭제 0. [source: session-one-clestra | as-of: 2026-12-03]
- 2026-12-04 04:00 동기화: 전체 19,211개, 신규 3, 변경 25, 삭제 0. [source: session-one-clestra | as-of: 2026-12-05]
- 2026-12-05 04:00 동기화: 전체 19,213개, 신규 2, 변경 22, 삭제 0. [source: session-one-clestra | as-of: 2026-12-06]
- hooks.py에서 SO Scan 권한 훅 2줄은 195·200행, 매일 04:00 동기화 등록은 378행에 있었다(~2026-12-03까지). [source: session-one-clestra | as-of: 2026-12-02]
- 2026-12-03 점검(hooks.py 555줄, 수정 14:40:26)부터 SO Scan 줄은 195·200·380행이다. [source: session-one-clestra | as-of: 2026-12-03]
- SO Scan 커밋 3개(매일 04:00 동기화·발행일 읽기, Korea 직원만 열람, 회사 값 변경 제한)는 2026-12-03 기준 모두 원격에 푸시됐다. [source: session-one-clestra | as-of: 2026-12-03]
- 2026-12-03 eClestra Main이 데이터 수정을 Administrator 대신 Clea 이름으로 남기는 규칙을 알렸다; Korea 전용 규칙의 예외는 Administrator뿐이고 Clea는 회사 값이 비어 있어 Clea 이름으로 실행한 스크립트는 SO Scan을 읽거나 고치지 못한다. [source: session-one-clestra | as-of: 2026-12-03]
- 필요하면 Clea를 예외에 넣는 한 줄 수정을 사용자 승인 뒤에 하기로 했고, Clea에 회사 권한(User Permission)을 주는 방식은 다른 화면에서 Clea가 그 회사 문서만 보게 되므로 쓰지 않기로 했다. [source: session-one-clestra | as-of: 2026-12-03]
- Clea는 SO Scan에서 get_list·문서 API를 쓸 수 없고 get_all과 frappe.db는 동작한다. [source: session-one-clestra | as-of: 2026-12-05]
- [[role-kc-auditor]] 감사인 2명은 회사가 Clestra Korea이지만 Korea Company User Permission이 없어 SO Scan 0건이 보인다; Korea UP를 주면 전부 보이게 되며 이는 사용자 결정 사항이다. [source: session-one-clestra | as-of: 2026-12-03]
- 2026-12-03 14:39:33~14:40:26 hooks.py가 빈 파일이던 사고 때 14:40:02 HUP로 뜬 웹 워커가 14:40:35 HUP까지 약 33초 SO Scan 훅 없이 돌았을 수 있으나, nginx·Route History상 그 사이 SO Scan 접근은 없었다. [source: session-one-clestra | as-of: 2026-12-05]
- `bulk_insert`로 만든 행의 owner는 Administrator이고, `nightly()` = `sync()` + `read_issued_dates()`, `enqueue_sync()`는 deduplicate로 큐에 넣는다. [source: session-one-clestra | as-of: 2026-12-05]

## 동기화 비교 규칙과 Project 이름 연결 수정 (2026-12-09~12-10)
- `sync()`는 FIELDS(file_name, category, folder_project_name, folder_job_id, job_id, so_number, revision, match_rule, clestra_sales_order, one_clestra_so, project, company, nas_path, size)를 비교해 `set_value(update_modified=False)`로 쓰므로 Version·수정 시각이 남지 않고, "changed"는 계산 필드가 달라진 행 수다. [source: session-one-clestra | as-of: 2026-12-14]
- Manual 행은 project, company, match_rule을 유지한다. [source: session-one-clestra | as-of: 2026-12-14]
- `_link_by_name`(match rule "Project Name", 구분 BQ·Glass Order·Request Form)은 이름(과 연도)에 맞는 Korea job이 정확히 하나일 때만 연결한다. [source: session-one-clestra | as-of: 2026-12-14]
- 같은 job의 후보가 여럿이면 연도가 가까운 쪽 → 낮은 계약번호 → 이름이 낮은(먼저 만든) Project 순으로 고르고, job 99999 후보가 여럿이면 연결하지 않는다(커밋 af96d765에서 `sorted(cands)` 추가). [source: session-one-clestra | as-of: 2026-12-14]
- 수정 전에는 2026-12-04 02:35부터 도는 RQ long 워커 2개가 각자 다른 문자열 해시 시드를 써서, 밤 작업이 어느 워커에 걸리느냐에 따라 26개 행이 쌍둥이 Project 사이를 오갔다(변경 0·0·9·9 패턴). [source: session-one-clestra | as-of: 2026-12-14]
- 수정은 12-10 04:00 동기화부터 적용됐고, 예상한 8개가 한 번 옮겨진 뒤 dry run(`dry_match.py`) 결과는 0건으로 유지됐다. [source: session-one-clestra | as-of: 2026-12-11]
- 2026-12-09 새 Project IGIS(job 02405)가 생겨 유리발주서 `S-345 (IGIS).pdf`는 이름만으로 IGIS를 고를 수 없게 되어 12-11 동기화에서 규칙대로 Unmatched가 됐다; 필요하면 그 파일 화면에서 Project를 직접 고른다. [source: session-one-clestra | as-of: 2026-12-11]
- SO에 연결된 스캔 파일은 늘 최신 개정을 따라간다: 12-14 오후 Apple Korea SO가 취소 후 개정 01로 다시 제출되어 스캔 파일 1개의 연결이 개정 00 → 01로 옮겨 갈 예정이었다. [source: session-one-clestra | as-of: 2026-12-15]
- 동기화 요약 줄(`{'files':...}`, `{'read':...}`)은 "Job OK (eclestra::so_scan_sync)" 바로 앞에 찍히며, 로그 회전 때문에 `logs/worker.log`, `.1`, `.2`, `.3` 어디에든 있을 수 있다; Scheduled Job Log에는 `so_scan.enqueue_sync` Complete가 매일 남는다. [source: session-one-clestra | as-of: 2026-12-14]
- SO Scan 열람 제한은 세 곳(목록 조건, 권한 확인, 밤 동기화 등록)으로 점검하며 12-15까지 그대로였다; hooks.py에서 cron 등록은 380행으로 옮겨졌다. [source: session-one-clestra | as-of: 2026-12-15]

## 동기화 기록 (12-03 이후)
- 12-03 동기화: 19,208개, 신규 4, 변경 20, 삭제 1(Manual 행 0이라 잃은 것 없음). [source: session-one-clestra | as-of: 2026-12-05]
- 12-05(토) 동기화: 발행일 3개 읽음·실패 0, Job OK 04:01:49 KST. [source: session-one-clestra | as-of: 2026-12-06]
- 12-06(일) 동기화: 19,213개, 신규·변경·삭제 0. [source: session-one-clestra | as-of: 2026-12-07]
- 12-10 동기화: 신규 6, NAS에서 없어진 2개 제외, 변경 8(Project 연결 수정 반영). [source: session-one-clestra | as-of: 2026-12-11]
- 12-11 변경 1(IGIS 행), 12-12 변경 1·삭제 8·신규 12(NAS 이름 변경), 12-13·12-14 신규·변경·삭제 0. [source: session-one-clestra | as-of: 2026-12-15]
- 일별 점검 시 전체 파일 수: 12-10 19,221 → 12-11 19,225 → 12-12 19,228 → 12-13 19,232 → 12-14 19,232 → 12-15 19,232. [source: session-one-clestra | as-of: 2026-12-15]
- 매일 점검에서 Manual 행 0, 사람이 고친(edited) 기록이 사라진 행 0이었다. [source: session-one-clestra | as-of: 2026-12-15]

## 화면 (One Clestra 세션 관찰)
- 2026-12-07 Sales Order 세션 미리보기(5754f148)는 기존 Open과 같은 `open_pdf` 경로로 파일을 가져와 권한을 먼저 확인하므로 Korea 전용 제한이 유지된다; 20MB 넘는 파일은 63개, 평균 1.2MB·약 2초. [source: session-one-clestra | as-of: 2026-12-07]
- 2026-12-07 사용자: "file_name, project 필드 외 정보 들은 Collapsible 되서 PDF 미리 보기가 바로 보이는게 좋겠어요" → file_name·project 외 필드를 접는 Collapsible Section으로 바꿨다(커밋 afce5d55). [source: session-one-clestra | as-of: 2026-12-07]
- 2026-12-07 Sales Order 세션이 Selling·One Clestra 워크스페이스에 SO Scan 바로가기를 넣을 때(daf37198) One Clestra 워크스페이스 JSON도 함께 커밋됐다. [source: session-one-clestra | as-of: 2026-12-07]

## Project 연결과 동기화 (session-project)
- SO Scan은 스캔된 SO PDF를 job·[[doctype-project]]에 연결하며, 2026-11-27 One Clestra 세션이 SO Scan에서 Project를 사용자가 직접 고르게 하는 컨트롤러 변경(commit 0c84bd28)을 web 재시작으로 올렸다 [source: session-project | as-of: 2026-11-27]
- hooks.py에 매일 04:00 KST SO Scan 동기화 스케줄 한 줄이 있다 [source: session-project | as-of: 2026-11-27]
- SO Scan 목록의 File Name 칸이 raw HTML로 보이던 문제는 One Clestra 세션이 고쳤다(Frappe list view의 제목 칸 formatter 결과는 escape된 텍스트로 들어간다) [source: session-project | as-of: 2026-11-27]
- 2026-11-30 eClestra Main 세션이 `so_scan.py`와 hooks.py의 SO Scan 권한 훅 2줄을 올리고 SO Scan만 reload-doc했다(DB와 JSON 필드 목록 동일, 삭제 필드 0) [source: session-project | as-of: 2026-11-30]

## SO Scan job용 새 Project (2026-11-27)
- Project가 없던 SO Scan job 590개에 대해 [[doctype-project-group]]·Project를 590건씩 만들었다. 01745(OLD), 02152('2022'), 10839('접수') 3건은 이름이 이상해 보류했다 [source: session-project | as-of: 2026-11-27]
- 사용자 지시: "MPR만 양식에서 읽고, 계약번호는 비우고 고객은 UNKNOWN MIGRATED로 한다". 연도도 비웠다([[unknown-migrated]]) [source: session-project | as-of: 2026-11-27]
- MPR은 "PDF 를 열면 고정된 위치에 있으니 찾아서 채워주세요"라는 지시에 따라 SO PDF 양식의 고정 위치를 크롭해 읽었고, 크롭 이미지 590장을 넣은 검토용 xlsx(7.1MB)를 만들어 사용자가 검토·확인했다 [source: session-project | as-of: 2026-11-27]
- 이 생성 뒤 One Clestra 세션이 SO Scan을 다시 동기화해 PDF 3,110개가 붙었고, 연결 안 된 SO Scan은 2,095개→115개로 줄었다 [source: session-project | as-of: 2026-11-27]
- 보류된 01745 OLD에는 PDF 96개가 있다 [source: session-project | as-of: 2026-11-27]
- 2026-11-27 collect_mpr_crops 스크립트가 읽기 뒤 commit을 안 해 SO Scan에 metadata lock을 잡고 One Clestra 세션의 ALTER를 막았다; 프로세스를 죽이고 commit을 넣어 재개했다 [source: session-project | as-of: 2026-11-27]

## 생성 (2026-11-27, Photo 세션이 받은 통보)
- 2026-11-27 One Clestra 세션이 새 DocType "SO Scan"을 reload_doc(신규)으로 만들고 restart했다(migrate 아님); NAS의 SO 스캔 폴더 3,213개를 보여 주며, `utils/project_dashboard.py`의 Project Connections Sales 묶음에 추가됐다 [source: session-photo-part1 | as-of: 2026-11-27]
- NAS 연결은 Photo 세션의 `nas.py`(`open_original`, `_login`, `_SSL`)를 그대로 재사용하고 목록은 스레드 8개로 읽는다 [source: session-photo-part1 | as-of: 2026-11-27]
- 같은 날 Sales Order 세션이 CSO Connections에도 SO Scan을 넣었다(`clestra_sales_order_dashboard.py`, 커밋 1de9404d) [source: session-photo-part1 | as-of: 2026-11-27]
- Photo 세션 주의: 두 기능이 NAS 로그인 하나를 같이 써 만료 때 동시 재로그인이 생길 수 있으니 문제가 보이면 동시 읽기 수를 줄이고, SO Scan 정기 작업은 03:00 사진 동기화와 시간을 비키며, `nas.py`를 바꾸면 Photo 세션이 먼저 알린다 [source: session-photo-part1 | as-of: 2026-11-27]
- 11-28 04:00 KST SO Scan 동기화는 NAS가 Tailscale에서 꺼져 "NAS unreachable: timed out"로 실패했고, NAS 복귀 뒤 11-30 04:00 KST 동기화는 19,195 파일을 모두 읽었다(complete True, 새 파일 2, 삭제 0) [source: session-photo-part1 | as-of: 2026-11-30]
- 2026-11-30 13:00 KST 무렵 eClestra Main이 `hooks.py`의 permission_query_conditions·has_permission에 SO Scan 줄을 하나씩 더하고(Project Photo 줄은 그대로) bench restart 뒤 SO Scan만 reload-doc했다(migrate 아님); SO Scan 권한 변경은 세용님이 Main 세션에 직접 요청한 작업이다 [source: session-photo-part1 | as-of: 2026-11-30]
- 2026-12-10 commit af96d765 이전에는 SO Scan이 발주서·BQ 파일을 같은 이름의 Project 쌍 사이에서 밤마다 바꿔 연결했고, 수정 뒤에는 이름이 앞서는 Project 하나에 계속 연결된다 [source: session-project | as-of: 2026-12-10]

## hooks.py 연결 (repo, 2026-12-14)
- `permission_query_conditions`·`has_permission` → `clestra_app.one_clestra.doctype.so_scan.so_scan`의 두 함수: Clestra Korea 직원만 본다; company 필드가 ignore_user_permissions라 이 훅을 빼면 모두에게 전부 보인다(hooks.py 주석) [source: repo-hooks | as-of: 2026-12-14]
- cron `0 4 * * *`(매일 4시 KST) → `so_scan.enqueue_sync`: NAS SO 폴더 → SO Scan 동기화 + 새 PDF의 발행 시각 읽기; 03:00 사진 동기화와 겹치지 않게 4시로 둔다 [source: repo-hooks | as-of: 2026-12-14]
- 모듈은 `clestra_app.one_clestra`(One Clestra 모듈)이다 [source: repo-hooks | as-of: 2026-12-14]
- 2026-12-01 Sales Order 세션 재시작(웹+워커)으로 열람 제한이 Clestra Korea 직원으로 적용됐고, 그때 `hooks.py`, `so_scan.py`, `test_so_scan.py`가 바뀌었다 [source: session-pbm | as-of: 2026-12-01]

## 변경 이력 (repo-git-log-part2)
- a124185b: SO Scan 신규 — 서울 NAS의 디자인팀 SO Scan 폴더(★01 국내·★02 해외) PDF를 목록으로 만들어 CSO·One Clestra SO·Project에 잇는다; 파일은 NAS에 그대로 두고 `open_pdf`가 권한 확인 후 브라우저에서 연다(Project Photo의 nas.py 재사용) [source: repo-git-log-part2 | as-of: 2026-11-27]
- a124185b 연결 순서: 새 형식 이름 = CSO 이름 → 옛 형식은 job별 sub/contract 번호(+R 리비전) → 번호 없는 도면·요청서는 가까운 폴더의 유일한 SO → 그 밖은 폴더 job의 Project만; Project Connections(Sales)·One Clestra SO Connections·CSO Connections(1de9404d)에 표시 [source: repo-git-log-part2 | as-of: 2026-11-27]
- 0c2c56bb: 연결 규칙 보강 — 폴더 괄호 job을 하이픈·쉼표로 이어 쓴 경우("(10564-00403)", "(99999, 0004)") 읽기, 괄호 속 날짜와 6자리 이상 숫자는 job이 아님; 파일 job이 eClestra에 없으면 폴더 job의 Project에 붙인다(예: 파일 HK-10642-…, 폴더 HANG SENG BANK(20502) — 옛 번호와 새 번호); 주문 번호 전체 이름은 마침표 표기(3G0.90500.000.016.31038-00)와 SO- 없는 표기도 읽어 CSO 이름 또는 One Clestra SO의 (job, 계약, sub, 시리얼, 리비전)과 정확히 맞춘다 [source: repo-git-log-part2 | as-of: 2026-11-27]
- 8b290823: 목록 PDF 열기를 기본 행 버튼으로 — Frappe v15는 제목 열 formatter 결과를 HTML이 아니라 글자로 넣는다 [source: repo-git-log-part2 | as-of: 2026-11-27]
- 0d6cdc5d: Project Name (Folder)·Job ID (Folder)를 폴더 이름 규칙 "프로젝트명(job)"에서 읽고("(10523 & 21008)"도), Issued Date는 One Clestra가 만든 SO PDF 첫 쪽 오른쪽 위 "2024-05-10 11:32" 형식을 pdftotext로 읽는다(`read_issued_dates`가 안 읽은 PDF만 NAS에서 받아 채우고 파일이 바뀌면 다시 읽음) [source: repo-git-log-part2 | as-of: 2026-11-27]
- 0d6cdc5d: 기존 Job ID 칸은 Job ID (File Name)으로 이름만 바꾸고 목록·필터에서 뺐다(값·뜻 그대로) [source: repo-git-log-part2 | as-of: 2026-11-27]
- 7ae1826a: Category(SO/BQ/Glass Order/Request Form) 칸 추가 — BQ·유리발주서·요청서 폴더엔 job·SO 번호가 없어 이름(BQ 프로젝트 폴더, 파일 이름 괄호)과 연도로 Korea job이 하나로 정해질 때만 Project에 잇는다(match_rule Project Name, 이름 키는 Project Photo와 같음); Issued Date는 Category SO만 읽는다 [source: repo-git-log-part2 | as-of: 2026-11-27]
- 564d5fe8: 이름 연결은 Project 이름이 같은 쪽을 먼저, 없을 때만 이름이 가리키는 job의 Project 중에서 — 99999는 서로 다른 작은 프로젝트를 모은 job이라 job 단위로 고르면 엉뚱한 Project(Regus 등)에 붙었다(18건) [source: repo-git-log-part2 | as-of: 2026-11-27]
- 3a91f6ba: PDF 아닌 파일(DWG·엑셀·사진 등)도 목록에 넣는다(바로가기·CAD 잠금·백업·로그·글꼴·plot style·Office 임시 파일만 제외); PDF·사진은 Open(새 탭), 나머지는 Download; open_pdf는 PDF·jpeg·png·gif만 inline, 나머지 attachment + nosniff [source: repo-git-log-part2 | as-of: 2026-11-27]
- 0c84bd28: Project를 사용자가 직접 고를 수 있다(Match Rule = Manual, 매일 동기화가 덮어쓰지 않음; SO가 연결된 행은 읽기 전용) — 나머지 칸은 저장 때 동기화 값으로 되돌려 nas_path를 API로 바꿔 다른 NAS 파일을 열 수 없게 하고, open_pdf는 SO 폴더 밖 경로를 거부, track_changes로 누가 바꿨는지 남긴다 [source: repo-git-log-part2 | as-of: 2026-11-27]
- ed9234e0: 매일 04:00(KST) 동기화(Scheduled Job Type `so_scan.enqueue_sync`, cron 0 4 * * *) + 새 PDF 발행 시각 읽기 — 사진 NAS 동기화(03:00)와 시간을 나눔 [source: repo-git-log-part2 | as-of: 2026-11-27]
- 5280f33c: Korea 소속은 나라 구분 없이 모든 SO Scan을 본다(11-30 세용님: SO Scan은 Clestra Korea의 문서) — company User Permission 때문에 Korea 28명 중 27명이 일부만 봤다(대부분 19,195건 중 15,545건); company는 ignore_user_permissions=1, 회사 제한은 훅(get_permission_query_conditions, has_permission)이 건다(세 파일은 항상 함께) [source: repo-git-log-part2 | as-of: 2026-11-30]
- 5d2e48fa: 5280f33c 커밋본의 hooks.py는 부분 스테이징(git apply --unidiff-zero) 사고로 IndentationError였다(운영 파일은 정상) — 5280f33c·d6e16935로 되돌리거나 배포하면 안 되고 5d2e48fa부터 정상 [source: repo-git-log-part2 | as-of: 2026-11-30]
- abac1dda: SO Scan은 Clestra Korea 직원만 본다 — 조건 = User.company가 Clestra Korea이고 Korea User Permission도 있을 것(Administrator 예외), 다른 디비전은 자기 회사 파일도 못 본다; 목록·문서·open_pdf 모두 적용(11-30의 "허용 회사 + 빈 회사" 규칙을 대체) [source: repo-git-log-part2 | as-of: 2026-12-01]
- 5754f148: 문서 화면 파일 미리보기 — PDF는 브라우저 뷰어, 사진은 이미지(NAS 썸네일 API SYNO.FileStation.Thumb는 PDF·DWG·엑셀에 404라 원본을 그대로 그림), 20MB 넘는 파일(63개)은 버튼을 눌러야 읽는다 [source: repo-git-log-part2 | as-of: 2026-12-07]
- afce5d55: 문서 화면에서 파일 이름·Project만 펼치고 나머지는 접힌 Details 구역으로(세용님이 화면에서 추가한 구역을 Project 아래로 옮김) [source: repo-git-log-part2 | as-of: 2026-12-07]
- af96d765: 이름으로 Project를 고를 때 조건이 같으면 늘 이름이 낮은 쪽 — job·계약번호·연도가 같은 쌍둥이 Project(PROJ-…-010 / PROJ-…-010-001)를 집합 순서로 골라 워커마다 달라 발주서·BQ 26개 파일의 Project가 밤마다 오갔다 [source: repo-git-log-part2 | as-of: 2026-12-09]
