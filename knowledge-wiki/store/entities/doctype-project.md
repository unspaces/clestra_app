---
name: doctype-project
description: ERPNext 표준 Project DocType(Clestra가 Custom Field·Property Setter·훅으로 확장). MPR·Job ID·계약번호를 이름에 담은 계약 단위로, CSO·DR·PBM 등 31개 custom DocType이 매달리는 기준 단위
aliases: ["Project", "프로젝트", "tabProject"]
metadata:
  type: doctype
---
## Current picture
- Project는 ERPNext 표준 DocType이라 project.json을 건드리지 않고 Custom Field·Property Setter·훅으로 확장하며, custom DocType 31개가 Link 필드로 Project를 가리킨다 [source: repo-doctypes | as-of: 2026-12-14] [source: repo-git-log-part2 | as-of: 2026-11-23]
- Project ID는 MPR·job_id·계약번호를 담는다(예 `PROJ-3K0-02393-002-001`; 이름 조각 위치 `_SEGMENT = {"mpr": 1, "contract_no": 3}`), 번호 규칙은 [[code-project-number]] [source: session-project | as-of: 2026-12-03] [source: repo-git-log-part2 | as-of: 2026-09-23]
- customer·project_group_name·job_id·company는 [[doctype-project-group]]에서 오는 read-only fetch라 그룹을 고쳐야 바뀐다 [source: session-project | as-of: 2026-11-27] [source: repo-git-log-part1 | as-of: 2026-08-21]
- contract_no: 비면 같은 job 안 max+1로 3자리 자동 채번, 저장 뒤에는 잠기고 "Change Contract No" 버튼으로만 바꾸며 같은 Project Group 안 중복은 막힌다(2026-12-02 a4980cf6부터; 그 전에는 누구나 고칠 수 있었다) [source: session-project | as-of: 2026-12-02] [source: repo-git-log-part2 | as-of: 2026-12-03]
- job_id·MPR·계약번호가 바뀌면 Project·[[doctype-design-request]](제출본 포함)·미제출 CSO 이름이 따라 바뀌고, 제출된 CSO가 있으면 변경이 막힌다(Cancel → Amend) [source: repo-hooks | as-of: 2026-12-14]
- MPR 칸은 저장 뒤 화면에서 읽기 전용(2026-12-03 요청, 2026-12-07 60ba6331 커밋)이며 서버 차단·"Change MPR" 버튼은 보드 97 결정 대기다 [source: session-project | as-of: 2026-12-07]
- 이름 표시: ID·이름은 바꾸지 않고 링크 드롭다운에 계약번호·`project_year`를 함께 보인다(2026-11-27 사용자 결정, search_fields) [source: session-project | as-of: 2026-11-27] [source: repo-git-log-part2 | as-of: 2026-11-27]
- validate 맨 앞 `clean_project_names`가 이름의 전각·특수 공백을 정리한다(2026-11-27부터) [source: repo-hooks | as-of: 2026-12-14]
- 추가 칸: `oc_project_name`(One Clestra 원래 이름, 3,955건), `project_year`, 다중 고객 표 `project_customers`([[doctype-project-customer]]), GC 담당자 3필드, Details 탭 납품 제품 5칸·Reference 4칸 [source: repo-git-log-part2 | as-of: 2026-11-27] [source: repo-git-log-part1 | as-of: 2026-09-09] [source: repo-git-log-part2 | as-of: 2026-12-02]
- `Project.disclosure`·industry는 아직 어떤 코드도 읽지 않고 사진 비공개·필터는 앨범([[doctype-project-references]]) 값을 쓴다; 어느 쪽을 정본으로 할지는 보드 62 [[seyong]] 결정 대기다 [source: session-project | as-of: 2026-11-30] [source: session-photo-part2 | as-of: 2026-12-11]
- Connections: Clestra Sales Order·Design Request·Photos·[[doctype-so-scan]]·Site([[doctype-work-schedule]])·Specs(Door Hardware Spec·[[doctype-oc-hardware-spec]]); One Clestra SO는 보이지 않게 한다 [source: repo-git-log-part1 | as-of: 2026-09-08] [source: repo-git-log-part2 | as-of: 2026-11-23] [source: session-project | as-of: 2026-12-07] [source: session-one-clestra | as-of: 2026-12-07]
- Activity 히트맵·기록 목록에 공사(Work Schedule)·디자인팀(Fabrication)·구미공장(Production) 일정을 6개월 전~6개월 뒤로 표시한다(2026-12-04 구현, 2026-12-07 커밋) [source: session-project | as-of: 2026-12-04] [source: repo-git-log-part2 | as-of: 2026-12-07]
- 건수: 2026-11-27 병합으로 4,400→4,352건, 2026-11-30 4,949건, 2026-12-14 내보내기 4,986건 [source: session-project | as-of: 2026-11-27] [source: session-project | as-of: 2026-11-30] [source: session-drawings-management | as-of: 2026-12-14]
- 병합은 `rename_doc(merge=True)` 뒤 원본 삭제라 원본 필드·자식 표가 버려지므로 사전 diff가 필요하다; 2026-11-27 중복 48묶음 중 47쌍을 병합했다 [source: session-project | as-of: 2026-11-27] [source: session-photo-part1 | as-of: 2026-11-27]
- One Clestra 동기화의 dedup 키는 `oc_proj_no`(CR_PROJECT.PROJ_NO)이고 증분 update는 project_name·company·고객 링크를 바꾸지 않는다 [source: repo-docs | as-of: 2026-08-21]
- [[doctype-pcs]]가 Project 필드 11칸을 읽으므로 그 필드 이름을 바꿀 때는 Quotation 세션에 알린다 [source: session-project | as-of: 2026-11-30]
- 미결: 예비 계약번호(`003P`/`003L`) 방식(보드 107), MPR 둘째 자리가 숫자인 7건(보드 120), 쌍둥이 Project 99쌍 병합 여부, `project_dashboard.py` Cancelled 필터 수정 미커밋(2026-12-14 기준) [source: session-project | as-of: 2026-12-07] [source: session-project | as-of: 2026-12-14] [source: session-one-clestra | as-of: 2026-12-14]
- 이 노드의 다른 절: 개요와 참조 구조 · 필드와 제약 · Reference 구역 상세 · 이름·번호 자동 처리 · 코드 구조 · hooks.py 연결 · 계약번호 변경 문제와 3안 · Change Contract No 동작 · 이름-계약번호 불일치 정리 · MPR 변경 시 이름 연동 · MPR 변경 연동 배포와 18건 정정 · MPR 칸 잠금 · 병합 방법 · 중복 Project 병합·이름 정리 계획 · Activity 스케줄 표시 · Connections Specs 칸 · One Clestra 연결 · CR_PROJECT 동기화 규칙 · 변경 이력 · 건수 변화 · 예비 계약번호 질문 · 이후 상태 [source: session-project | as-of: 2026-12-14]

## 개요와 참조 구조 (repo 기준)
- Project는 ERPNext 표준 DocType이라 clestra_app custom DocType 목록에는 정의가 없고, custom DocType 31개가 Link 필드 하나씩(모두 31개)으로 Project를 가리킨다 [source: repo-doctypes | as-of: 2026-12-14]
- 필드 이름이 project인 곳(29개): [[doctype-fabrication-schedule]], [[doctype-project-photo]], [[doctype-project-references]], [[doctype-qbom-creator]], [[doctype-glass-blind-purchase-order]], [[doctype-service-request]], [[doctype-billing-master-preview]], [[doctype-door-hardware-spec-child]], [[doctype-item-qr]], [[doctype-ncr]], [[doctype-packing-package]], [[doctype-packing-qr]], [[doctype-production-order-no]], [[doctype-project-billing-master]], [[doctype-qr-label]], [[doctype-pcs]](필수), [[doctype-clestra-commercial-invoice]], [[doctype-clestra-sales-order]], [[doctype-design-request]](필수), [[doctype-design-request-finished-items]], [[doctype-door-hardware-spec]], [[doctype-exchange-rate-hedge]], [[doctype-sales-order-finished-items]], [[doctype-sales-order-finished-items-new]], [[doctype-sales-order-zone]], [[doctype-so-archive-index]], [[doctype-oc-hardware-spec]], [[doctype-so-scan]], [[doctype-work-schedule]] [source: repo-doctypes | as-of: 2026-12-14]
- 필드 이름이 proj인 곳: [[doctype-inspection]], [[doctype-site-check]] [source: repo-doctypes | as-of: 2026-12-14]
- 새 DocType [[doctype-pcs]](예산서)가 Project를 Link로 쓰고 mpr·job_id·contract_no·project_name·company·customer·general_contractor·contact_person·mobile_number·expected_start_date·expected_end_date 11칸을 읽기만 한다. 이 필드 이름을 바꿀 때는 Quotation 세션에 알려야 한다 [source: session-project | as-of: 2026-11-30]
- 2026-07-31 [[artifact-permission-worksheet]]의 권한 배정 대상 문서 5개 중 하나이며, 비제출형이라 Submit / Cancel / Revise 권한은 해당 없음(—)이다 [source: artifact-permission-worksheet | as-of: 2026-07-31]

## 필드와 제약
- `tabProject.project_name`은 UNIQUE 키다. 병합 때 살아남는 쪽 이름은 원본을 지운 뒤에 바꿔야 한다(먼저 바꾸면 "Duplicate entry ... for key 'project_name'" IntegrityError) [source: session-project | as-of: 2026-11-27]
- DB collation utf8mb4_unicode_ci는 대소문자를 구분하지 않고 U+3000을 U+0020과 같게 본다. 공백만 다른 이름으로 rename하면 rename_doc가 대상이 있다고 판단하므로 임시 이름을 거친 2단계 rename을 쓰고, 검증은 `binary` 비교로 한다 [source: session-project | as-of: 2026-11-27]
- `customer`, `project_group_name`, `job_id`, `company`는 read-only `fetch_from project_group_id.*` 필드다(값의 원천은 [[doctype-project-group]]) [source: session-project | as-of: 2026-11-27]
- `Project.mpr`은 "MPR Code"([[doctype-mpr-code]])로 가는 Link다 [source: session-project | as-of: 2026-11-27]
- `oc_proj_no`는 [[one-clestra]] 원래 프로젝트 번호(`PRJ` + 4자리 연도로 시작)이고, `project_name_region`은 현지어 이름 칸이다 [source: session-project | as-of: 2026-11-27]
- Custom Field `oc_project_name`(Data, read_only, insert_after `oc_proj_no`, label "OC Original Project Name")을 patch `add_project_oc_project_name`(commit bc467622)으로 추가하고, `CR_PROJECT.csv`의 PROJ_NM(앞뒤 공백 제거)으로 3,955행을 채웠다 [source: session-project | as-of: 2026-11-27]
- Custom Field `project_year`(Data, length 4, insert_after `contract_no`)를 patch `add_project_year_search_fields`로 추가했다. backfill 식: `if(oc_proj_no regexp '^PRJ[0-9]{4}', substr(oc_proj_no,4,4), year(creation))` [source: session-project | as-of: 2026-11-27]
- Property Setter로 Project `search_fields` = "project_name,contract_no,project_year,customer,status" [source: session-project | as-of: 2026-11-27] [source: session-photo-part1 | as-of: 2026-11-27]
- 이름 표시 형식은 rename 대신 "이름 옆에 계약번호·연도 표시" 방식으로 사용자가 정했다("위 추천(이름 옆에 계약번호·연도 표시)으로 가죠") [source: session-project | as-of: 2026-11-27]
- Details 탭에 납품 제품 5칸이 있다(patch `add_project_delivered_products_tab`, [[session-photo]] 작업에서 Project References 값을 옮긴 것) [source: session-project | as-of: 2026-11-30]
- Details 탭 납품 제품 아래에 "Reference" 구역 4칸을 추가했다: Disclosure(Visible/Hidden), Industry(앨범과 같은 선택지), Reference Link(SharePoint 폴더 등), Reference Remark(비고). patch `add_project_reference_fields` [source: session-project | as-of: 2026-11-30]
- 이미 Project에 연결된 앨범 14개의 값은 Project의 빈 Reference 칸에 복사했다(9개 Project에 값이 들어감). NAS 경로·사진 수는 폴더 단위 값이라 옮기지 않았다 [source: session-project | as-of: 2026-11-30]
- `Project.disclosure`를 읽는 코드는 없다. 사진 비공개(`Project Photo.restricted`)와 사진 업종 필터는 아직 앨범([[doctype-project-references]]) 값을 쓰므로, Disclosure·Industry 설명을 그 내용으로 고쳤다 [source: session-project | as-of: 2026-11-30]
- Project의 Additional Features(`delivered_add_feat`) 선택 목록 값 "Auto Blind"가 2026-12-03 Photo 세션에 의해 "Blind"로 rename됐다(그 값을 쓰는 Project 0건, 앨범 2개) [source: session-project | as-of: 2026-12-03]

## Reference 구역 상세 (commit d8c2e99a, 2026-12-02)
- patch `add_project_reference_fields`(patches.txt에서 `add_project_year_search_fields` 다음, Quotation의 `seed_pcs_cost_codes` 앞)가 Details 탭 `delivered_add_feat` 뒤에 필드를 만든다: `reference_section`(Section Break "Reference"), `disclosure`(Select, 선택지는 Project References meta에서 읽음), `industry`(Select), `reference_column`, `reference_link`(Data, URL, length 500), `reference_remark`(Small Text) [source: session-project | as-of: 2026-12-02]
- `disclosure` 설명: "Whether this project may be shown as a reference. Photo visibility is still set on the album (Project References), not here." [source: session-project | as-of: 2026-12-02]
- `industry` 설명: "Industry of the end client. Photo filters still use the album (Project References) value." [source: session-project | as-of: 2026-12-02]
- 앨범→Project 복사 매핑 `COPY = {"disclosure": "disclosure", "industry": "industry", "reference_remark": "remark", "reference_link": "link"}`; Project의 `delivered_*` 5칸은 앨범으로 합집합 복사된다 [source: session-project | as-of: 2026-12-02]
- 패치는 DB에 손으로 먼저 실행했고, 사용자 "커밋해주세요"에 따라 2026-12-02 commit d8c2e99a로 커밋했다(그 전까지 미커밋, push 안 함) [source: session-project | as-of: 2026-12-02]

## 이름·번호 자동 처리
- `Project.autoname`은 `assign_contract_no`를 불러 빈 contract_no에 자동 번호(001)를 매기고 `project_year`를 채운다(비어 있을 때). 빈 값으로 만들려면 일회성 스크립트 프로세스 안에서만 monkeypatch한다 [source: session-project | as-of: 2026-11-27]
- `project_naming.py`의 `clean_spaces(value)`: `re.sub(" {2,}", " ", re.sub(r"[^\S ]", " ", value)).strip()` — 일반 공백이 아닌 모든 공백 문자를 일반 공백으로 바꾸고 연속 공백을 하나로 줄인다 [source: session-project | as-of: 2026-11-27]
- `clean_project_names`가 `project_name`, `project_name_region`에 `clean_spaces`를 적용하며, hooks.py Project.validate의 첫 항목으로 등록됐다("뒤 훅들이 정리된 이름을 보게 맨 앞"), commit 55598634 [source: session-project | as-of: 2026-11-27]

## 코드 구조: project_naming.py와 Project 훅 (2026-12-03)
- hooks.py Project doc_events — validate: `clean_project_names`, `pad_contract_no`, `guard_job_id_change`, `guard_contract_no`, `guard_mpr_change`; on_update: `propagate_job_id_change`, `propagate_id_change`(옛 이름 `propagate_contract_no_change`) [source: session-project | as-of: 2026-12-03]
- `_job_scope`: 같은 job = 같은 project_group_id, 그룹이 없으면 job_id+company [source: session-project | as-of: 2026-12-03]
- `guard_contract_no`(validate): 비어 있지 않은 contract_no의 직접 수정을 `doc.flags.contract_no_change` 없이는 막고, 제출 CSO가 있으면 막고, 새 값·바뀐 값은 같은 그룹 내 중복이면 막는다; 빈 값→값 입력은 허용; install/migrate/patch 중에는 건너뛴다 [source: session-project | as-of: 2026-12-03]
- `_SEGMENT = {"mpr": 1, "contract_no": 3}`(이름에서 바꿀 조각 위치), `_swap_segments`, `_bump_series`(DR prefix의 tabSeries 올림) [source: session-project | as-of: 2026-12-03]
- `_rename_children(project, swaps)`: 모든 DR(제출본 포함)을 rename하고 Info Comment·series 갱신; CSO는 Draft만 `_sub_no_taken_under_job` 확인 뒤 rename하고 `refresh_serial_snapshot` 후 [[doctype-so-archive-index]] 행의 mpr/contract_no를 직접 고친다; Draft [[doctype-project-billing-master]]의 contract_no도 고친다 [source: session-project | as-of: 2026-12-03]
- `propagate_id_change`(on_update): mpr 또는 contract_no가 바뀌면 `_canonical_project_name`으로 Project rename → 자식 rename → Project Info Comment → msgprint 제목 "Project ID updated" [source: session-project | as-of: 2026-12-03]
- whitelist: `contract_no_dialog_data(project)`, `change_contract_no(project, new_contract_no)`(숫자만, 3자리로 채움, 플래그 설정 뒤 `doc.save()`) [source: session-project | as-of: 2026-12-03]
- `project.js`: refresh에서 저장된 non-blank contract_no를 잠그고 "Change Contract No" 버튼 → 창(Current/New Contract No, "Numbers already used in this job", 기본 버튼 "Change") → `change_contract_no` 호출 뒤 새 이름으로 이동 [source: session-project | as-of: 2026-12-03]
- Sales Order 세션의 `_sub_no_taken_under_job`·`refresh_serial_snapshot`을 import해 쓰므로 그 시그니처가 바뀌면 알려 달라고 했다 [source: session-project | as-of: 2026-12-03]

## hooks.py 연결 (repo, 2026-12-14 기준)
- `autoname` → `clestra_app.utils.project_naming.autoname` [source: repo-hooks | as-of: 2026-12-14]
- `validate` 순서: `clean_project_names`(전각 공백·끝 공백 정리, 뒤 훅들이 정리된 이름을 보게 맨 앞) → `pad_contract_no` → `guard_job_id_change`(제출된 CSO가 달린 Project는 그룹을 옮길 수 없음 — SO 번호가 이미 나감) → `guard_contract_no`(같은 job 안 중복 금지, 저장 후 변경은 Change Contract No 버튼으로만) → `guard_mpr_change`(제출된 CSO가 달린 Project는 MPR 변경 불가) [source: repo-hooks | as-of: 2026-12-14]
- `on_update`: `propagate_job_id_change`(job_id가 바뀌면 Project·DR·CSO 이름을 따라가게; rename이 Link를 모두 갱신하므로 마지막) → `propagate_id_change`(MPR·contract_no가 바뀌면 Project·DR·Draft CSO 이름의 그 자리를 맞춤) — [[code-project-number]] [source: repo-hooks | as-of: 2026-12-14]
- `doctype_js`: `project.js`, `project_merge.js`; `doctype_list_js`: `project_list.js` [source: repo-hooks | as-of: 2026-12-14]
- `override_doctype_dashboards` Project → `project_dashboard.get_dashboard_data`; `additional_timeline_content` Project → `project_dashboard.get_timeline`(Project Activity에 공사·디자인·구미공장 일정, 2026-12-04 세용님 요청) [source: repo-hooks | as-of: 2026-12-14]
- Project 관련 패치: `add_project_custom_fields`, `set_project_job_id_fetch_from`, `update_project_naming_series`, `disable_project_quick_entry`, `make_project_group_id_required`, `set_project_customer_fetch_from_group`, `set_project_group_name_fetch_from`, `set_project_company_fetch_from_group`, `set_project_company_in_standard_filter`, `add_project_customers_table`, `reorder_project_customer_details`, `hide_project_sales_order`, `hide_project_dept_priority_and_prune_groups`, `add_project_gc_contact_fields`, `hide_project_template_field`, `backfill_stale_project_job_id`, `fix_giordano_job_id_0669`, `add_project_delivered_products_tab`, `add_project_oc_project_name`, `add_project_year_search_fields`, `add_project_reference_fields`, `add_oc_so_project_link` [source: repo-hooks | as-of: 2026-12-14]
- `add_project_reference_fields` 패치는 2026-12-01 PBM 세션 시점에 다른 세션의 미추적(untracked) 파일이었고 2026-12-14 patches.txt에는 들어 있다 [source: session-pbm | as-of: 2026-12-01]

## 계약번호(contract_no) 변경 문제와 3안 (2026-12-02)
- 계기: 2026-12-02 Sales Order 세션이 사용자 요청으로 `PROJ-3K0-02393-001-001`을 `PROJ-3K0-02393-002-001`(CIC 분체 도장 단납, 계약 002)로 rename했다; 계약 001은 같은 그룹 `KR-CIC-02393`의 `PROJ-1K0-02393-001-001`(CIC Office)이 쓰고 있었고, 계약번호 칸은 사용자가 이미 002로 고쳐 둔 상태였다 [source: session-project | as-of: 2026-12-02]
- 2026-12-02 당시 상태: 계약번호는 저장 후에도 누구나 고칠 수 있었고, 고쳐도 Project·DR·CSO 이름은 따라가지 않았다(Job ID를 바꿀 때만 이름이 따라감)(~2026-12-02 a4980cf6 배포까지) [source: session-project | as-of: 2026-12-02]
- 2026-12-02 당시 상태: 새 Project는 같은 job 안에서 가장 큰 번호+1을 자동으로 받지만, 직접 입력한 번호는 중복 검사 없이 통과했다(~2026-12-02 a4980cf6 배포까지) [source: session-project | as-of: 2026-12-02]
- 이미 어긋난 데이터: 이름 속 번호와 계약번호 칸이 다른 Project 13건(그중 6건은 제출된 SO 있음), 같은 job·회사 안에서 계약번호가 겹치는 묶음 132개(그중 19개는 MPR이 다른 Project끼리 같은 번호) [source: session-project | as-of: 2026-12-02]
- 사용자 요청: "계약번호 수정 시 동일한 문제가 발생하지 않도록 조치를 취해주세요" — 1안(자동 생성 후 수정 버튼), 2안(수정 시 중복 안내 표시) 외 아이디어 제안 요청 [source: session-project | as-of: 2026-12-02]
- 결정(2026-12-02 07:53 사용자 "3안으로 진행해주세요"): ① 저장 후 계약번호 칸 잠금(생성 때는 자동 번호) ② "Change Contract No" 버튼으로만 변경(이 job에서 쓰는 번호 목록과 다음 빈 번호 표시, 겹치는 번호 차단) ③ 확인 시 Project·DR·미제출 CSO 이름을 Job ID 변경 코드로 한 번에 rename ④ 제출된 CSO가 있으면 변경 차단(Cancel 후 Amend 안내) ⑤ 새로 만들 때도 같은 job 안 중복 번호를 서버에서 차단(기존 132개 묶음은 건드리지 않음) [source: session-project | as-of: 2026-12-02]
- 2안(경고만)은 권하지 않았다: 경고를 넘기고 저장하면 이름이 어긋난 채 남고, 가져오기·다른 문서에서 생성 같은 화면 밖 경로는 경고를 거치지 않기 때문이다 [source: session-project | as-of: 2026-12-02]
- 중복 차단 범위는 "같은 job 안에서 전부 막기"로 만들기로 했다(같은 MPR 안에서만 막을지는 사용자 결정 사항으로 제시됨) [source: session-project | as-of: 2026-12-02]

## Change Contract No 동작 (2026-12-02 08:01 배포, commit a4980cf6)
- 잠금: 저장된 Project의 Contract No. 칸은 읽기 전용이며, 화면 밖에서 직접 고쳐도 서버(hooks의 `guard_contract_no`)가 막는다 [source: session-project | as-of: 2026-12-02]
- "Change Contract No" 버튼 창은 현재 번호, 다음 빈 번호(미리 입력), 같은 job에서 이미 쓰는 번호 목록을 보여 준다 [source: session-project | as-of: 2026-12-02]
- 바꾸면(`propagate_contract_no_change`) Project, [[doctype-design-request]](제출본 포함), 미제출 Sales Order 이름의 계약번호 자리가 함께 바뀌고, 바뀐 이름 목록이 창과 Project 댓글에 남는다. 취소된 Sales Order는 번호를 유지한다 [source: session-project | as-of: 2026-12-02]
- 중복 차단: 같은 Project Group 안에서 이미 쓰는 번호는 새로 만들 때도 바꿀 때도 막히고 다음 빈 번호를 알려 준다 [source: session-project | as-of: 2026-12-02]
- 제출된 Sales Order가 있으면 변경 불가이며 Cancel 후 Amend를 안내한다(화면 안내문 "The Contract No cannot be changed because these Sales Orders are submitted…"와 서버 오류 문구가 다르지만 제목 "Submitted Sales Order exists"는 같아 그대로 뒀다) [source: session-project | as-of: 2026-12-02]
- 계약번호가 빈 Project 1,311건은 잠그지 않는다(필수 칸이라 잠그면 저장 불가). 번호를 넣어 저장하면 이름의 `X` 자리가 그 번호로 바뀐다 [source: session-project | as-of: 2026-12-02]
- 코드 파일: `project_naming.py`, `hooks.py`, `project.js`; 2026-12-03 사용자 "커밋"에 따라 commit a4980cf6(push 안 함) [source: session-project | as-of: 2026-12-03]
- 시험: `PROJ-1K0-02402-001-001`(DR 3건, 미제출 SO 1건)로 001→009 변경을 끝까지 돌려 이름이 모두 따라가는 것을 확인하고 되돌렸다; `PROJ-3K0-02393-002-001`은 제출 SO 때문에 막히는 것을 확인했다 [source: session-project | as-of: 2026-12-02]
- [[eclestra-wiki]] 4개 언어 project 페이지에 "Contract No" 절(자동 채움·저장 후 잠김·중복 금지, Change Contract No 3단계, 취소 SO 번호 유지, 제출 SO 있으면 불가, 오류 3종 표)과 스크린샷 2장이 추가되고, project-codification §3·project-registration 표에 한 줄씩 안내가 들어갔다 [source: session-project | as-of: 2026-12-02]

## 이름-계약번호 불일치 정리 (2026-12-03)
- 사용자 결정(보드 87 댓글): "커밋. 이름-계약번호 불일치 건 바로 잡아줄래요? 기존 중복은 그대로 둘게요." [source: session-project | as-of: 2026-12-03]
- 13건 중 10건은 Project 이름만 계약번호 칸에 맞췄다(달린 SO·DR은 이미 그 번호를 씀, 끊어진 링크 0건): `PROJ-1G0-62006-001-001`→`-000-001`, `PROJ-1K0-02382-000-001`→`-001-001`, `PROJ-1K0-02383-000-001`→`-001-001`, `PROJ-1V1-17787-X-001`→`PROJ-1V1-17787-001-002`, `PROJ-1V2-17823-002-001`→`-000-001`, `PROJ-1V5-17802-001-001`→`-000-001`, `PROJ-3K0-01926-008-001`→`-001-001`, `PROJ-3K0-02183-000-001`→`-004-001`, `PROJ-X-01800-X-739`→`PROJ-3K0-01800-003-739`, `PROJ-X-99994-X-001`→`PROJ-1W0-99994-001-001` [source: session-project | as-of: 2026-12-03]
- 01926(Allen&Overy)은 SO·DR이 없어 계약번호 칸(001)을 기준으로 삼았다; 17787은 테스트 그룹이고 같은 번호 001 Project가 이미 있어 끝자리가 002가 됐다 [source: session-project | as-of: 2026-12-03]
- 각 Project에 변경 내역 댓글을 남기고 목록을 `backup-local/contract-name-fix-20261203/renames.json`에 두었다 [source: session-project | as-of: 2026-12-03]
- 남은 3건은 결정 대기였다(~2026-12-03 사용자 결정까지; 00149는 같은 날 121로 정정): `PROJ-3J0-00149-122-001`(Apple 39F HWT PH1; 계약번호 칸·One Clestra SO는 121, eClestra SO 2건은 122), `PROJ-3K0-99999-1000-001`·`PROJ-3K0-99999-1001-001`(MPR·계약번호·DR·SO 번호가 엇갈림; 99999 그룹은 따로 두기로 한 묶음) [source: session-project | as-of: 2026-12-03]

## MPR 변경 시 이름 연동 (보드 48, FB-00349 후속, 2026-12-03)
- [[session-design-request]]가 "Project의 mpr을 바꿔도 Project 이름이 따라가지 않는 문제"(보드 48)를 넘겼고, 사용자가 주제 48에 "진행해주세요"라고 남겼다 [source: session-project | as-of: 2026-12-03]
- 구현: MPR을 바꿔 저장하면 Project, Design Request(제출본 포함), 미제출 Sales Order 이름의 MPR 자리가 따라 바뀐다(계약번호 변경과 같은 코드). MPR 칸은 잠그지 않고 저장 시 자동으로 따라가게 했다(MPR 칸을 잠그지 않은 것은 ~2026-12-03 같은 날 화면 잠금 요청 전까지였다; 아래 "MPR 칸 잠금") [source: session-project | as-of: 2026-12-03]
- 제출된 Sales Order가 있으면 MPR 변경을 막는다 [source: session-project | as-of: 2026-12-03]
- 같이 고친 빈틈: 미제출 SO 이름을 바꿀 때 SO 번호 대장의 MPR·계약번호가 옛 값으로 남아 나중에 개정본이 새 일련번호를 받을 수 있었다(12-02 배포 이후 실제로 이 경로를 탄 건 없음) [source: session-project | as-of: 2026-12-03]
- 이름의 MPR 자리와 MPR 칸이 다른 Project는 19건이었다(DR 세션 집계는 21건). 18건(대부분 이관 때 이름에 `X`가 남은 13건, 그 외 `PROJ--02340--001`, `PROJ-1KO-02047-000-002`(영문 O), `PROJ-1K0-02266-000`, `PROJ-1K0-02387-001-426`, `PROJ-1V1-17421-000-001`)을 이름만 MPR 칸에 맞추려 했으나 권한 확인에서 막혀 사용자 확인을 기다렸다 [source: session-project | as-of: 2026-12-03]

## MPR 변경 연동 배포와 기존 18건 정정 (2026-12-03)
- MPR 변경 연동은 2026-12-03 약 10:30 KST 재시작으로 배포됐고, 위키 project 페이지에 "Changing the MPR" 소절이 추가됐다 [source: session-project | as-of: 2026-12-03]
- 사용자 결정(2026-12-03 04:56 UTC): "1. MPR칸을 기준으로 ID를 업데이트 해주세요. 2. … PROJ-3J0-00149-122-001 는 121이 맞겠어요. 3. 그대로 둘게요. 4. 커밋해주세요." [source: session-project | as-of: 2026-12-03]
- 18건의 ID를 MPR 칸에 맞춰 바꿨다; 이후 ID와 MPR 칸이 다른 Project는 그대로 두기로 한 99999 그룹 1건뿐이고, 옛 이름을 가리키는 SO·DR 링크는 0건이다 [source: session-project | as-of: 2026-12-03]
- 주요 rename: `PROJ--02340--001`→`PROJ-1K0-02340-000-001`, `PROJ-1K0-02266-000`→`PROJ-3K0-02266-001-001`, `PROJ-1K0-02387-001-426`→`PROJ-7K0-02387-001-426`, `PROJ-1KO-02047-000-002`(영문 O)→`PROJ-1K0-02047-000-002`, `PROJ-1V1-17421-000-001`→`PROJ-1V2-17421-000-001`, `PROJ-X-00531-000-001`→`PROJ-2J0-00531-000-001`, `PROJ-X-00539-000-001`→`PROJ-2J0-00539-000-001`; 나머지 11건은 `PROJ-X-…`의 X 자리에 MPR이 들어갔다 [source: session-project | as-of: 2026-12-03]
- `DR-1K0-02387-001-01`은 7K0으로 바꾸면 이미 있는 `DR-7K0-02387-001-01`과 겹쳐 Design Request 세션에 넘겼다 [source: session-project | as-of: 2026-12-03]
- `PROJ-3J0-00149-122-001`→`PROJ-3J0-00149-121-001`로 바꾸며 Draft SO는 `SO-3J0-00149-121-001-12067-01`로 따라갔고 취소된 SO `SO-3J0-00149-122--12067-00`은 규칙대로 번호를 유지했다 [source: session-project | as-of: 2026-12-03]
- MPR 변경 코드는 commit d49747a8(`project_naming.py`, `hooks.py`)로 커밋됐고, a4980cf6과 함께 원격 `zone-child-table-migration`에 올라갔다 [source: session-project | as-of: 2026-12-03]
- 2026-12-03 하루 Project 이름 변경 29건(오전 10, 오후 19)은 Clea 기록 규칙이 오기 전이라 Administrator 이름으로 남았다 [source: session-project | as-of: 2026-12-03]
- 18건 일괄 rename은 auto-mode 분류기가 "Destructive or Unwanted Actions"로 거부해 우회하지 않고 사용자 확인을 받은 뒤 실행했다 [source: session-project | as-of: 2026-12-03]

## MPR 칸 잠금 (2026-12-03)
- 사용자 요청: "프로젝트 생성 후 mpr 필드로 readonly 상태로 처리해주세요." [source: session-project | as-of: 2026-12-03]
- 저장됐고 MPR 값이 있는 Project에서 MPR 칸을 읽기 전용으로 보이게 했다(`project.js`만, 재시작 불필요). 새로 만드는 중에는 자유롭게 고를 수 있다 [source: session-project | as-of: 2026-12-03]
- MPR이 빈 Project(이관분 약 20건)는 저장 뒤에도 채울 수 있게 두고, 한 번 채워 저장하면 잠긴다 [source: session-project | as-of: 2026-12-03]
- 화면에서만 잠그고 서버 쪽 차단은 넣지 않았다; 필요하면 세션에 요청해 바꾸며 그때 이름 자동 변경이 따라간다. "Change MPR" 버튼+서버 차단 여부와 project.js 커밋 여부는 보드 97로 결정 대기였다(~2026-12-07까지) [source: session-project | as-of: 2026-12-03]
- 화면 잠금(`project.js`)은 2026-12-07 commit 60ba6331로 커밋됐고, 보드 97에는 계약번호처럼 "Change MPR" 버튼과 서버 쪽 차단을 둘지만 결정 대기로 남았다 [source: session-project | as-of: 2026-12-07]

## 병합 방법
- 병합은 `frappe.rename_doc(dt, old, new, merge=True, force=True)`로 Link·Dynamic Link·첨부를 옮긴 뒤 `frappe.delete_doc(old)`한다. 원본의 필드 값과 child table은 버려지므로 사전 diff(preflight)가 필요하다 [source: session-project | as-of: 2026-11-27]
- Project 이름 복사본(CSO 등의 project_name fetch 복사)은 병합 전에 동기 상태였던 행만 맞춘다. One Clestra 세션의 baseline(기존 불일치 47건)은 제외한다 [source: session-project | as-of: 2026-11-27]
- 승인(submitted)된 CSO의 project_name을 바꾸는 것은 결정되지 않아, APPLE 054 병합 때 바뀐 `SO-3K0-01693-054-076-01123-00`의 project_name을 'APPLE KOREA 아셈타워 39F'로 되돌렸다 [source: session-project | as-of: 2026-11-27]
- 2026-11-27 사용자 결정(모두 권장안 선택): APPLE 054는 병합하고 이름 'APPLE ASEM L39'를 유지, APPLE 047과 cluster 246은 따로 둔다, One Clestra SO의 이름 복사본은 새 이름으로 맞춘다, 커밋은 이 세션 변경분만 한다 [source: session-project | as-of: 2026-11-27]
- SO 이름 변경에 따라 SO Archive Index의 2026-12067 행 계약번호도 121로 바뀌었다(00149 Project `PROJ-3J0-00149-122-001` → `PROJ-3J0-00149-121-001`, Draft SO `SO-3J0-00149-121-001-12067-01`) [source: session-project | as-of: 2026-12-03]

## 중복 Project 병합·이름 정리 계획 (Photo 세션 → Project 세션 이관, 2026-11-26~27)
- 사진 앨범 연결 작업 중 [[session-photo]]가 [[session-one-clestra]]와 함께 중복 Project(예: MITSUBISHI vs MITSUBISHI (PRJ…), ROCHE/로슈)를 한 Project Group·Project로 합치고, 연도가 다르면 이름에 연도를 붙이는 계획(사용자 11-23 요청 "Claude 2023, Claude 2025")을 세웠다 [source: session-photo-part1 | as-of: 2026-11-26]
- 사용자가 One Clestra 세션에서 정한 병합 기준: Oracle DB는 수정하지 않고 원본으로 보존; mpr + job_id + contract_no가 다르면 병합하지 않아도 됨; job_id가 같으면 하나의 [[doctype-project-group]]으로 묶는다 [source: session-photo-part1 | as-of: 2026-11-27]
- 병합 조건(48묶음 계획): 회사, Job ID, contract_no, 이름 네 가지가 모두 같을 때만(이름 끝 "(PRJ…)"는 빼고 비교); 대부분 eClestra에서 손으로 만든 것과 One Clestra에서 이관된 것이 둘이 된 경우(예: "AKAMAI"와 "AKAMAI (PRJ202407-0023)", "ABL BIO"와 "ABL Bio (PRJ202401-0054)")이며 손으로 만든 쪽이 남는다 [source: session-photo-part1 | as-of: 2026-11-27]
- Job ID가 같아도 계약번호가 다르면 별도 계약이라 합치지 않는다(예: MITSUBISHI 2023 첫 계약 000과 2024 추가 계약 001) [source: session-photo-part1 | as-of: 2026-11-27]
- 이름 변경 계획(1,012건): "(PRJ…)" 꼬리를 지우고 연도(같은 해 여러 계약이면 계약번호도, 638건)를 붙이는 안이었고, 연도 출처는 951건 One Clestra 프로젝트 번호(PRJ연월), 61건 One Clestra SO 예상 현장일, 연도 불명 53건 제외였다 [source: session-photo-part1 | as-of: 2026-11-27]
- 2026-11-27 사용자 지시: 프로젝트 병합·이름 작업은 Project & Project Group 세션([[session-project]])이 처리하도록 넘긴다 [source: session-photo-part1 | as-of: 2026-11-27]
- 사용자의 "contract_no 뒤에 연도" 제안에 대해, ID를 바꾸면 모든 링크·URL이 바뀌고 선택 드롭다운은 이름을 보여 줘 여전히 구분이 안 된다는 이유로 "ID·이름은 그대로, 고르는 곳에서 이름 옆에 계약번호 · 연도 표시"가 추천됐다 [source: session-photo-part1 | as-of: 2026-11-27]
- 결정(2026-11-27, 사용자가 Project 세션에서): 이름 옆에 계약번호·연도를 표시하고 ID·이름은 바꾸지 않는다 → 1,012건 이름 변경은 하지 않았다 [source: session-photo-part1 | as-of: 2026-11-27]
- 결과(2026-11-27): 48묶음 중 47쌍을 rename_doc merge로 병합했고, cluster 246은 oc_proj_no가 PRJ201909-0017/-0018로 다른 Oracle 프로젝트라 보류했다; 매핑은 서버 backup-local의 project-merge-20261127 JSON에 남겼다 [source: session-photo-part1 | as-of: 2026-11-27]
- 병합된 47개 원본에는 사진·앨범 링크가 0건이라 끊긴 사진이 없었다 [source: session-photo-part1 | as-of: 2026-11-27]
- 결정: Project에 Oracle 원래 이름 칸(읽기 전용)을 만들어 8/16 Oracle 추출본으로 채운다 → 3,955건을 채웠다(그 시점 3,955건 중 796건은 이미 이름이 Oracle과 달랐다) [source: session-photo-part1 | as-of: 2026-11-27]
- 결정: 99999 그룹은 그대로 두고, ROCHE 02072와 02158은 따로 둔다 [source: session-photo-part1 | as-of: 2026-11-27]
- Project Connections에는 One Clestra SO가 보이지 않으며 사용자 지시도 보이지 않게 하는 것이었다; 2026-11-27 당시 Connections는 Clestra SO, Design Request, Photos뿐이었다(~2026-11-27 SO Scan 추가까지; 이후 Site·Specs도 추가) [source: session-photo-part1 | as-of: 2026-11-27]
- 새 칸 `Project.project_year`(Data 4자리, 읽기 전용): oc_proj_no가 `PRJYYYYMM-NNNN`이면 그 YYYY, 아니면 Project 등록 연도; 4,352건 모두 채웠고 새 Project는 `project_naming.autoname`이 생성 때 정한다(함수 `clestra_app.utils.project_naming.project_year(oc_proj_no, creation)`) [source: session-photo-part1 | as-of: 2026-11-27]
- 병합 주의(One Clestra 세션): ① `oc_proj_no`를 먼저 살아남는 문서로 옮기고 두 문서에 동시에 두지 않는다; ② rename/merge는 raw SQL이라 `project_name` fetch_from 복사본이 낡으므로 다시 맞춰야 한다; ③ `project_group_merge.py`의 `_canonical_project_name`은 contract_no를 0으로 채우지 않으므로(70행) 쓰지 않는다 [source: session-photo-part1 | as-of: 2026-11-26]
- project_name 복사본 위치와 건수(2026-11-26): CSO 875, DHS 632, DR 181, One Clestra SO 9,336, Inspection 181, Site Check 10, Packing QR 3; SO Archive Index는 스냅샷이라 Sales Order 세션에 묻는다 [source: session-photo-part1 | as-of: 2026-11-26]
- 이미 어긋난 복사본 47건(2026-11-27 기준값): DHS 19/639, Inspection 15/181, Design Request 4/188, One Clestra SO 4/9,336, Clestra SO 3/902, Site Check 2/11, Packing QR 0/4 — 이번 이름 작업과 무관해 건드리지 않기로 했다 [source: session-photo-part1 | as-of: 2026-11-27]
- 이름을 바꾸지 않기로 하면서 승인된 SO와 잠긴 DHS는 바뀐 것이 없고, 새로 이름이 바뀌는 것은 One Clestra SO 171행뿐이라 그 처리는 Project 세션이 따로 사용자에게 묻기로 했다 [source: session-photo-part1 | as-of: 2026-11-27]

## Activity 기록 목록·히트맵에 스케줄 표시 (2026-12-04)
- 사용자 질문: "Project 의 Activity 에 Work Schedule, 디자인팀 스케줄, 구미공장 스케줄이 반영될 수 있을까요?" [source: session-project | as-of: 2026-12-04]
- 먼저 Project 화면 아래 Activity(기록 목록)에 세 스케줄을 한 줄씩 넣었다: [[doctype-work-schedule]]는 실측일 한 줄과 설치 기간·팀·상태 한 줄, [[doctype-fabrication-schedule]]는 주차별 물량·구분·상태(Cancel 제외), [[doctype-production-schedule]](구미공장)는 주차·SO 번호·계획/실적 LM·Ex-work 날짜 [source: session-project | as-of: 2026-12-04]
- 기록 목록 줄은 Project를 열 때마다 스케줄에서 읽어 오는 표시라 Project에 저장되는 것은 없고, 읽기 권한이 있는 사람에게만 보인다(hooks.py 훅 한 줄 + `utils/project_dashboard.py` 함수) [source: session-project | as-of: 2026-12-04]
- 사용자가 "이 Activity dashboard를 말한 거였습니다"라고 해, Activity 히트맵에 세 스케줄을 칠하도록 바꿨다: Work Schedule은 실측일 하루와 설치 시작~종료일 매일, Fabrication·Production Schedule은 해당 주의 월~금; 칸 숫자는 그날 일정 수, 읽기 권한 있는 스케줄만 센다 [source: session-project | as-of: 2026-12-04]
- 히트맵 기간을 원래 지난 1년에서 6개월 전~6개월 뒤로 바꾸고, 쓰지 않는 Timesheet 집계를 뺐다 [source: session-project | as-of: 2026-12-04]
- 사용자 요청으로 스케줄별 색을 정했다: 공사(Work Schedule) 파랑, 디자인팀(Fabrication Schedule) 주황, 구미공장(Production Schedule) 초록; 같은 날 겹치면 칸을 세로로 나눠 각 색을 칠하고 범례는 히트맵 우측 하단에 둔다 [source: session-project | as-of: 2026-12-04]
- 팝오버: 공사 스케줄은 제목(문서 링크), Installation 시작일~종료일, PM 담당자(실측일 칸은 Site Measurement 날짜), 디자인팀은 주차·물량·상태, 구미공장은 SO 번호·계획/실적 LM·Ex-work 날짜만 보여 준다(사용자: "Installation Start ~ Installation End, PM담당자 는 공사 스케줄에서만 표시해주세요") [source: session-project | as-of: 2026-12-04]
- 사용자 "숫자 말풍선을 팝오버로 대체할게요 클릭 후 동작은 없애주세요"에 따라 기본 숫자 말풍선을 없애고 색칠된 칸에 마우스를 올리면 팝오버가 뜨게 했다(클릭 동작 없음, 안내 문구 "Hover over a coloured day to see the schedule") [source: session-project | as-of: 2026-12-04]
- 2026-12-04 시점 Fabrication Schedule 36건은 모두 Project 칸이 비어 있어 주황 칸이 나오지 않았고(Main 세션 담당), Production Schedule은 56행 중 SO가 적힌 25행만 그 SO의 Project에 나온다 [source: session-project | as-of: 2026-12-04]
- 변경 파일은 `utils/project_dashboard.py`, `project.js`, hooks.py 한 줄이며, 웹 워커만 다시 읽혀 반영했고 커밋은 하지 않았다(2026-12-04; 미커밋은 ~2026-12-07까지였다) [source: session-project | as-of: 2026-12-04]
- Activity 히트맵·기록 목록 일정 줄(`additional_timeline_content`)은 2026-12-07 커밋 60ba6331에 Work Schedule·OC Hardware Spec·MPR 잠금과 함께 들어갔다 [source: repo-git-log-part2 | as-of: 2026-12-07]
- Project Connections에 "Site" 묶음으로 [[doctype-work-schedule]]가 추가됐다 [source: session-project | as-of: 2026-12-04]

## Connections Specs 칸 (2026-12-07)
- 사용자 요청으로 Project Connections에 **Specs** 칸을 추가해 [[doctype-door-hardware-spec]] 문서 수를 뱃지로 보인다(DHS의 Project 칸으로 센다) [source: session-project | as-of: 2026-12-07]
- One Clestra SO의 하드웨어는 DHS 문서가 아니라 SO 안의 표 행이라 뱃지를 달 수 없어, 처음에는 Specs 칸에 리포트 "One Clestra Hardware" 링크(A안)를 두었고, 같은 날 사용자 결정으로 별도 문서 [[doctype-oc-hardware-spec]]로 바꿔 Specs 칸에 Door Hardware Spec과 OC Hardware Spec 두 뱃지가 나온다 [source: session-project | as-of: 2026-12-07]

## One Clestra 연결 (session-one-clestra)
- Project Connections 탭에 [[doctype-so-scan]]이 들어가 있고(2026-11-27 사용자 요청), [[doctype-oc-hardware-spec]]도 Project 단위로 묶인다. [source: session-one-clestra | as-of: 2026-12-07]
- 쌍둥이 Project가 99쌍 있다: 기본 이름과 "-001" 이름이 같은 job·계약번호·연도이며, "-001"은 대부분 06-10 One Clestra 이관 때 생겼다; 병합 여부는 Project 세션 또는 세용님 결정 사항이다. [source: session-one-clestra | as-of: 2026-12-14]
- job 99999는 서로 무관한 소규모 프로젝트를 묶는 번호라 이름·job 기반 자동 연결에서 job 단위로 고르지 않는다. [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-09 새 Project IGIS(job 02405, 이름 IGIS(Parc1_261210))가 생겨 같은 이름 IGIS 파일의 자동 연결이 모호해졌다. [source: session-one-clestra | as-of: 2026-12-14]

## One Clestra CR_PROJECT 동기화 규칙 (PROJECT_SYNC_NOTES.md)
- `oc_proj_no`(= CR_PROJECT.PROJ_NO)가 One Clestra → eClestra Project 동기화의 dedup 키이며, 절차·컬럼 매핑은 [[one-clestra-migration]]에 있다. [source: repo-docs | as-of: 2026-08-21]
- 증분 update는 status, contract_no, mpr, job_id(+project_group_id), project_name_region, notes, expected_start_date, expected_end_date만 바꾸고, project_name·company·customer/contractor 링크는 바꾸지 않는다. [source: repo-docs | as-of: 2026-08-21]
- 신규 insert 때 project_name이 겹치면 `(PROJ_NO)` 접미사를 붙이고, DIVISION_ID로 Company를 정한다. [source: repo-docs | as-of: 2026-08-21]
- One Clestra 상태 매핑: CONTRACT/QUOTATION 등 → Open, COMPLETE → Completed, CANCEL/DROP/LOST → Cancelled. [source: repo-docs | as-of: 2026-08-21]

## 변경 이력
- 2026-08-27 `c8472d36` contract_no를 서버에서 3자리 zero-pad한다(`pad_contract_no()`를 autoname 맨 앞과 doc_events Project validate에 등록; 숫자이면서 3자리 미만일 때만) — 이전엔 project.js 클라이언트만 패딩해 Oracle 동기화 insert 등에서 1자리 값이 남았다(라이브 135건) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-09-07 `940bc956` Customer Details 섹션에 다중 고객 표 `project_customers`(Table Custom Field → [[doctype-project-customer]])를 붙이고 코어 customer 라벨을 End Client로 바꿨다 — 시공/인테리어/PM이 각각 다른 회사인 경우가 흔해서 [source: repo-git-log-part1 | as-of: 2026-09-07]
- 2026-09-07 `9a1f76f9` Customer Details를 1단으로 하고 general_contractor를 섹션 맨 앞에, sales_order를 비워진 Project Group 섹션 자리로 옮겼다(코어 DocField라 field_order Property Setter `Project-main-field_order`) [source: repo-git-log-part1 | as-of: 2026-09-07]
- 2026-09-08 `69795685`·`a770132f` Project.sales_order를 hidden Property Setter로 숨겼고(값 4,236건 중 0건, 요청은 삭제였으나 코어 DocField), Connections는 Clestra Sales Order와 Design Request만 남겼다(project가 채워진 문서: CSO 262건, DR 46건) [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-08 `4220b0c3`·2026-09-09 `95c12d01` department(사용 0건)·priority(코어 기본값 Medium)·project_template(4,237건 중 사용 0건, Task 자동 생성 필드)도 hidden — Project hidden Property Setter는 department/priority/sales_order/project_template 4건; 이 배포는 Project 하위 Task를 쓰지 않는다 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-09 `f6ee56fb` Project.mpr 드롭다운을 세션 사용자 Company 국가의 거점 MPR이 위로 오게 정렬한다(거르지 않고 순서만; `COUNTRY_TO_MPR_SITE`가 발행국 라벨과 MPR Code.country_code 거점 라벨을 잇는다; 매핑 없는 회사는 기본 정렬) [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-09 `516f37bd` general_contractor 아래 담당자 3필드 contact_person(Link Contact, general_contractor에 연결된 연락처만)/email_address/mobile_number(fetch_from)를 Custom Field로 붙였다 — Design Request의 client_company + 담당자 3필드와 같은 이름·구성 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-15 `44552e55` 빈 contract_no를 같은 job_id 안 max+1로 자동 채번한다(첫 건 001, mpr 무관, 기존 문서 미변경)([[code-project-number]]) [source: repo-git-log-part1 | as-of: 2026-09-15]
- f1c6b852: `contract_no`(reqd)를 저장 전에 폼에 미리 채운다 — 서버 whitelist `next_contract_no(job_id, project_group_id)`가 `assign_contract_no`를 빈 _dict에 그대로 돌려 값만 꺼내고(규칙 단일화), 확정은 여전히 autoname; create 권한 검사(Guest 차단) [source: repo-git-log-part2 | as-of: 2026-09-18]
- f1c6b852: 클라이언트는 project_group_id/job_id 변경 시 미리보기를 채우되 사용자가 직접 넣은 값은 덮지 않는다(`__contract_no_auto` 플래그로 구분) — Project Group의 Job ID 미리보기와 같은 모양 [source: repo-git-log-part2 | as-of: 2026-09-18]
- 6934b256: Project rename 실패 시 절반만 반영된 채 커밋되던 문제를 savepoint로 막았다 — merge/retarget/move_projects 세 곳이 `frappe.rename_doc` 예외를 삼키고 커밋했는데, rename_doc은 본 행→자식표→Link 83곳→동적 링크→첨부·코멘트를 차례로 UPDATE하고 중간 문장이 잠금 대기 초과(1205)로 실패해도 MariaDB 트랜잭션은 살아 있다 [source: repo-git-log-part2 | as-of: 2026-09-21]
- 사고(6934b256 계기): 2026-09-21 ExxonMobil을 job 01800 그룹으로 옮기다 PROJ-X-99999-X-739 → PROJ-X-01800-X-739 이름은 바뀌었는데 `__global_search`는 옛 이름으로 남고 "renamed from" 기록도 없었다 [source: repo-git-log-part2 | as-of: 2026-09-21]
- a9c9614d: 그룹 이동 시 job_id 캐스케이드 — Project/DR/CSO 셋 다 이름에 job_id가 박혀 있어 `fetch_from(project_group_id.job_id)`로 값만 바뀌면 이름과 어긋났다(라이브 Project 3건·DR 1건·CSO 2건, 예: PROJ-1P0-60014-000-001인데 job_id=50018) [source: repo-git-log-part2 | as-of: 2026-09-23]
- a9c9614d: `guard_job_id_change`(validate) — 제출된 CSO가 달린 Project는 그룹 이동을 막는다(제출된 SO 번호 SO-{mpr}-{job_id}-…는 고객·공장에 이미 나간 값); 정상 경로는 Cancel → Amend; 훅 `propagate_job_id_change`가 Project·DR·CSO rename을 캐스케이드 [source: repo-git-log-part2 | as-of: 2026-09-23]
- 55721de2: 캐스케이드를 `rekey_project_name()`으로 추출(훅과 백필이 같은 경로) + 패치 `backfill_stale_project_job_id` — 이름의 job 세그먼트 != job_id인 Project를 전부 찾아 처리(이름이 어긋난 Project 3건 백필) [source: repo-git-log-part2 | as-of: 2026-09-23]
- 01cb96b3: a9c9614d 회귀로 신규 Project를 만들 때마다 "Job ID updated" 창이 뜨던 문제 수정 — on_update 시점엔 `doc.is_new()`가 False이고 `has_value_changed`는 이전 문서가 없으면 True라 가드가 신규 insert를 막지 못했다(2026-09-23 신고) [source: repo-git-log-part2 | as-of: 2026-09-23]
- 84593e5d: "Delivered Products" 탭 + 다중 선택 5칸을 Custom Field로 추가(Project는 코어 ERPNext 도크타입이라 project.json을 건드리지 않음) — Project References가 쓰는 child 도크타입 재사용, fieldname에 `delivered_` 접두(업스트림 필드 충돌 방지) [source: repo-git-log-part2 | as-of: 2026-11-23]
- f6714a63: 탭 라벨 지정(사용자 지정 2026-11-23) — 기존 필드 전부(83개)를 담는 탭은 "General", 납품 제품 탭은 "Details"; 맨 앞에 명시적 Tab Break "General"을 두어(insert_after 비움) Frappe 자동 Details 탭이 안 생기게 했다 [source: repo-git-log-part2 | as-of: 2026-11-23]
- 35e0eeb9: CSO 승인 시 Project 납품 제품(Delivered Products)에 Product Name이 추가된다(Product Type.product_name 대응) [source: repo-git-log-part2 | as-of: 2026-11-23]
- bc467622: `oc_project_name`(읽기 전용) — One Clestra(Oracle CR_PROJECT.PROJ_NM) 원래 이름, CR_PROJECT.csv를 oc_proj_no로 매칭해 3,955건 한 번 채움 [source: repo-git-log-part2 | as-of: 2026-11-27]
- bc467622: `project_year` + search_fields(project_name,contract_no,project_year,customer,status) — 이름은 그대로 두고 링크 드롭다운에서 이름 아래 계약번호·연도를 보인다(세용님 결정 11-27); 연도 = oc_proj_no의 PRJYYYY, 없으면 등록 연도, 새 Project는 autoname이 정한다 [source: repo-git-log-part2 | as-of: 2026-11-27]
- bc467622: project_group_merge `_canonical_project_name`의 병합 시 이름 훼손 결함 수정 [source: repo-git-log-part2 | as-of: 2026-11-27]
- 2026-11-27 `project_naming.clean_spaces`: 특수 공백(U+3000 전각·NBSP·탭) → 일반 띄어쓰기, 연속 공백 한 칸, 앞뒤 공백 제거 — Project validate 맨 앞에서 project_name·project_name_region 정리(일본어 입력기가 넣은 전각 공백이 K.K. 이름에 있었다); 기존 데이터 Group 46·Project 이름 72·지역 15 일회성 정리 [source: repo-git-log-part2 | as-of: 2026-11-27]
- e813390d: Project Match·앨범 Find Project 후보에 Project.project_year·contract_no를 보이고 같은 job 계약은 앨범 연도 가까운 쪽 우선 [source: repo-git-log-part2 | as-of: 2026-11-27]
- d8c2e99a: Details 탭에 Reference 4칸(Disclosure·Industry·Reference Link·Remark) — Project References(앨범)에만 있던 칸; 연결된 앨범 값은 Project 빈 칸에만 복사, 사진 비공개·필터는 아직 앨범 값을 쓴다(nas_path·photo_count는 폴더 단위라 옮기지 않음) [source: repo-git-log-part2 | as-of: 2026-12-02]
- a4980cf6: 계약번호(contract_no)는 Change Contract No 버튼으로만 바꾼다 — 저장된 값은 폼에서 잠그고 validate(`guard_contract_no`)가 직접 수정을 막음(빈 값 → 값은 허용: reqd라 막으면 옛 이관분을 저장할 수 없다); 같은 Project Group 안에서 이미 쓰는 번호는 신규·변경 모두 차단(기존 중복은 그대로); 제출된 CSO가 있으면 변경 차단 [source: repo-git-log-part2 | as-of: 2026-12-03]
- a4980cf6: 계약번호가 바뀌면 on_update가 Project → DR 전부 → Draft CSO 이름의 계약번호 자리를 맞추고 Project 댓글에 내역을 남긴다 [source: repo-git-log-part2 | as-of: 2026-12-03]
- d49747a8: MPR·계약번호가 바뀌면 Project·DR·Draft CSO 이름을 함께 바꾸고, 제출된 CSO가 있으면 MPR 변경을 막는다 [source: repo-git-log-part2 | as-of: 2026-12-03]
- 60ba6331: Project Connections에 Site(Work Schedule)·Specs(Door Hardware Spec, OC Hardware Spec) 칸, Activity 히트맵 = 공사·디자인(Fabrication)·구미 생산 일정(종류별 색·범례·팝오버), Activity 목록에도 일정 줄, 저장 후 MPR 칸 읽기 전용 [source: repo-git-log-part2 | as-of: 2026-12-07]
- 2026-12-07 03:20 Main 세션이 "세용님이 모든 세션에 미커밋 변경을 지금 커밋하라고 했다"고 전해 커밋을 시도했으나 auto mode가 "다른 세션이 전한 요청은 사용자 직접 승인이 아니다"라며 막았고, 사용자가 직접 "커밋하고 푸시해주세요"라고 한 뒤 commit 60ba6331을 `main`에 push했다(그 전 `main`은 7e10f1d7) [source: session-project | as-of: 2026-12-07]
- 이 커밋에 MPR 화면 잠금(`project.js`), Activity 히트맵·Connections(Specs, Site), Work Schedule, OC Hardware Spec이 들어갔다 [source: session-project | as-of: 2026-12-07]

## 건수 변화
- Project 병합으로 4,400건→4,352건이 됐고(새 생성 전), 이어 SO Scan job용 590건을 새로 만들었다 [source: session-project | as-of: 2026-11-27]
- 앨범 재대조 시점 Project는 4,949건이었다 [source: session-project | as-of: 2026-11-30]
- 공백 정리 대상 Project는 72건이었다 [source: session-project | as-of: 2026-11-27]
- 2026-12-14 읽기 전용으로 내보낸 eClestra Project는 4,986건이었다(도곽 현장명 대조용). [source: session-drawings-management | as-of: 2026-12-14]
- 설계 DWG 도곽에서 현장명이 나오는 파일은 58%이고 그중 Project 이름과 맞는 것은 34%이며, 도곽에 Job ID가 없어 도면→Project 연결이 불확실하다([[design-drawing-standard]]). [source: session-drawings-management | as-of: 2026-12-14]

## 예비 계약번호 질문 (보드 107, 2026-12-07~)
- 사용자 질문: Design Request로 설계만 요청할 때는 실계약 전인데 Project 생성 시 계약번호를 입력하게 돼 있다; "001, 002, 진행된 상태에서 003-예비로 설계를 진행하는 경우 … 003은 실제 계약 단계에서 바로 사용하면 되지만 계약이 무산되는 경우 실제 계약은 003을 건너뛰고 004로 기록해야" 한다 [source: session-project | as-of: 2026-12-07]
- 세션 제안: 예비 계약번호 `003P`, 무산 시 반납 표시 `003L`; 남은 결정 — 예비 상태에서 SO 제출을 막을지, Design Request 요청 종류가 "Design"이면 자동으로 예비로 할지 [source: session-project | as-of: 2026-12-07]

## 이후 상태 (2026-12-09~12-14)
- `utils/project_dashboard.py`의 'Cancelled' 필터 수정(88·173행 `ifnull(f.status, '') != 'Cancelled'`)은 2026-12-09부터 운영에 반영됐지만 2026-12-14까지 미커밋이다 [source: session-project | as-of: 2026-12-14]
- MPR 둘째 자리가 숫자인 Project 7건(보드 120): 테스트 3건 삭제 제안, SG UBS·Prudential·Protelindo(000)와 Paris BOSCH(110)의 맞는 MPR은 사용자 결정 대기 [source: session-project | as-of: 2026-12-14]
- 지켜야 할 규칙: 데이터 쓰기는 Clea로(`as_clea()`), sub item planned_qty는 내보내지 않는다, DHS는 hw_spec_code로 보인다 [source: session-project | as-of: 2026-12-14]
