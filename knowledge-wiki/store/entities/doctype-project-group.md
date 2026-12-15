---
name: doctype-project-group
description: Project Group. 프로젝트 묶음(Job ID 계층)
aliases: ["Project Group"]
metadata:
  type: doctype
---
## 구조와 규칙
- Project Group 이름 형식 예: "KR-APPLE KOREA 아셈타워-01693", "KR-CGB 차병원 판교-02337" = {국가 prefix}-{그룹 이름}-{job_id} [source: session-project | as-of: 2026-11-27]
- [[doctype-project]]의 `customer`, `project_group_name`, `job_id`, `company`는 Project Group에서 `fetch_from project_group_id.*`로 가져오는 read-only 값이다 [source: session-project | as-of: 2026-11-27]
- `from_oracle_migration` 플래그가 켜진 그룹은 국가 prefix 검사와 유일성 검사를 건너뛴다 [source: session-project | as-of: 2026-11-27]
- `assign_job_id_to_project_group`은 같은 job_id를 가진 기존 그룹을 (전역으로) 다시 키잉(re-key)하므로, 그룹을 넣을 때마다 그 전에 다시 확인해야 한다 [source: session-project | as-of: 2026-11-27]
- autoname에서 `group_name()` 전에 `self.project_group_name = clean_spaces(self.project_group_name)`를 하고, `validate()` 시작에서도 같은 정리를 한다(commit 55598634) [source: session-project | as-of: 2026-11-27]
- job ID 없이 이름 끝이 `-X`인 그룹(job_id 발급 전 그룹) 관행이 있다. 2026-11-27 기준 5개(11-24에 만든 `KR-TOSS BANK-X` 포함)이며 이 관행을 승인할지 결정 대기 중이다 [source: session-project | as-of: 2026-11-27]

## job_id 채번·검증 코드 (Wiki 세션)
- before_insert 훅 `assign_job_id_to_project_group`, validate에서 `_enforce_unique_job_id`와 `_enforce_job_id_country_prefix`를 부른다([[code-job-id]]). [source: session-wiki-old | as-of: 2026-11-26]
- `assign_job_id_to_project_group`(2026-11-26 최종): `from_oracle_migration`이면 같은 job_id를 가진 기존 그룹을 `reassign_native_group_job_id`로 밀어내고 자기 값 유지; 그 외에는 값이 있고 비어 있는 번호면 유지, 비었거나 이미 쓰인 번호면 `next_job_id`로 재예약. [source: session-wiki-old | as-of: 2026-11-26]
- `_enforce_unique_job_id`는 새 그룹에만 적용되고 from_oracle_migration은 면제하며 "Job ID {0} is already used by Project Group {1}"로 막는다. [source: session-wiki-old | as-of: 2026-11-26]
- `_enforce_job_id_country_prefix`: job_id 첫 자리가 회사 국가 코드와 다르면 "Job ID must start with {0} for {1} — only the last 4 digits are editable."로 막는다(from_oracle_migration·빈 값 면제). [source: session-wiki-old | as-of: 2026-11-26]
- `reassign_native_group_job_id(pg_name, oracle_job_id)`: 새 번호로 job_id를 바꾸고 그룹 이름을 `{abbr}-{project_group_name}-{new_jid}`로 rename(project_group_id 링크 자동 캐스케이드), tabProject job_id 갱신, 자식 Project를 `_canonical_project_name`(project_group_merge.py)으로 재키잉, 알림 발송. [source: session-wiki-old | as-of: 2026-11-26]
- `_notify_job_id_reassigned`: Notification Log(type Alert, 제목 "Job ID reassigned: {old} → {new}", document_type Project Group)를 그룹 소유자와 지정 관리자 1명에게 보낸다. [source: session-wiki-old | as-of: 2026-11-26]
- self-check: native 02377 → oracle 그룹이 02377 가져감 → native는 02378로 밀림 + 알림 2건 → PASS, 테스트 데이터 정리, Korea 다음 번호는 02377 그대로. [source: session-wiki-old | as-of: 2026-11-26]
- Property Setter(job_id): `read_only`=0, `read_only_depends_on`=`eval:!doc.__islocal` → 새 폼에서만 편집, 저장 뒤 잠금. [source: session-wiki-old | as-of: 2026-11-26]
- JS: `job_id` 핸들러가 `frm.__job_id_auto = false`로 바꿔 사용자 편집값을 `refill_job_id_if_auto`가 덮어쓰지 않는다. [source: session-wiki-old | as-of: 2026-11-26]
- 검증: 커스텀 `09981`(prefix 0, 빈 번호) 저장됨, Korea 회사에 `39981` 차단됨. [source: session-wiki-old | as-of: 2026-11-26]
- job_id description(Property Setter, 2026-11-26 최종): "5-digit chronological project number. Auto-assigned when you create a Project Group; the leading country digit is fixed and only the last 4 digits are editable (leave as-is to use the next available number). Format: [Country digit][4-digit sequence]. Country (Division) codes: 0 — Korea 0XXXX, 1 — China 1XXXX, 2 — Hong Kong 2XXXX, 3 — Japan 3XXXX, 5 — India 5XXXX, 6 — Singapore 6XXXX". [source: session-wiki-old | as-of: 2026-11-26]
- Project Group은 customer가 필수다(통합 테스트에서 MandatoryError로 확인). [source: session-wiki-old | as-of: 2026-11-26]

## 병합과 정리 이력
- 01693과 02337 Project Group을 병합했고, 사용자가 남길 그룹으로 "KR-APPLE KOREA 아셈타워-01693"과 "KR-CGB 차병원 판교-02337"을 골랐다 [source: session-project | as-of: 2026-11-27]
- 전각 공백 등 정리로 Project Group 46건(ID rename 포함)과 지역 이름 15건을 고쳤다 [source: session-project | as-of: 2026-11-27]
- SO Scan job용으로 새 Project Group 590건을 만들었다(`from_oracle_migration` 경로, 고객 UNKNOWN MIGRATED) [source: session-project | as-of: 2026-11-27]
- 590건 생성 뒤 job 재키잉 부작용은 없었다(Administrator가 수정한 외부 그룹 2개는 01693/02337 병합 대상이었다) [source: session-project | as-of: 2026-11-27]

## 변경 이력
- 6934b256: Project Group merge/retarget/move_projects(project_group_merge.py)의 프로젝트 rename을 savepoint로 감싸 부분 커밋을 막았다(2026-09-21 ExxonMobil job 01800 이동 사고) [source: repo-git-log-part2 | as-of: 2026-09-21]
- a4702300: job_id를 5자리 숫자로 강제한다(모양 검사 `^[0-9]{5}$`를 앞자리 국가 코드 검사 전에) — 앞자리만 보고 통과시켜 "0669"(4자리, Korea 코드 "0"으로 시작)와 "1V1"(MPR 코드, China 코드 "1"로 시작)이 실제로 저장됐다: KR-지오다노-0669(2026-09-28), CN-VTB Bank Ph3-1V1(2026-08-21) [source: repo-git-log-part2 | as-of: 2026-09-28]
- a4702300: 필드 설명은 "마지막 4자리만 편집 가능"인데 입력칸은 마스크 없는 Data라 시퀀스 4자리만 치면 그대로 저장됐다; 검사는 `is_new()` 스코프만 — 매 저장마다 돌리면 기존 잘못된 건이 편집 불가가 된다(2026-07에 같은 이유로 619건이 잠겼던 전례) [source: repo-git-log-part2 | as-of: 2026-09-28]
- 7a4426b5: 사용자 확인(00669가 의도한 번호)에 따라 Job ID 0669 → 00669 정정 — KR-지오다노-0669 → KR-지오다노-00669, PROJ-3K0-0669-018-001 → PROJ-3K0-00669-018-001, DR-3K0-0669-018-02 → DR-3K0-00669-018-02(제출본); `codification._rekey_group_to_job_id`(그룹+Project) + DR/CSO `rename_for_job_id`를 그대로 썼다(issue_job_id와 같은 경로) [source: repo-git-log-part2 | as-of: 2026-09-28]

## hooks.py 연결 (repo, 2026-12-14 기준)
- `before_insert` → `clestra_app.utils.codification.assign_job_id_to_project_group`: Project Group을 만들 때 국가 코드 규칙대로 다음 Job ID를 자동 부여한다(비어 있을 때만, 주석 기준) — [[code-job-id]] [source: repo-hooks | as-of: 2026-12-14]
- Job ID 수기 입력은 2026-07-20에 한 번 적용했다가 2026-07-21 자동 생성으로 원복했다 [source: repo-hooks | as-of: 2026-12-14]
- hooks.py 주석의 수기 입력 전환 절차: 이 "Project Group" 훅을 주석 처리하고, project_group.json의 job_id에서 read_only를 없애고 `"reqd": 1`, `"set_only_once": 1`을 더하며(unique는 유지) description을 수기 입력 안내로 바꾼다 [source: repo-hooks | as-of: 2026-12-14]
- 관련 패치: `make_project_group_id_required`, `backfill_dhs_project_group`, `fix_giordano_job_id_0669`, `backfill_stale_project_job_id` [source: repo-hooks | as-of: 2026-12-14]

## 그룹 병합 결정 (2026-11-27, Photo 세션 경유)
- 기준(사용자, One Clestra 세션): job_id가 같으면 하나의 Project Group으로 묶는다 [source: session-photo-part1 | as-of: 2026-11-27]
- 같은 (job, 회사)인데 그룹이 둘로 나뉜 01693(KR-Apple 11F / KR-APPLE KOREA 아셈타워)과 02337(KR-CGB 차병원 R&D / KR-CGB 차병원 판교)은 그룹만 합치기로 했고(사용자 지시 "01693, 02337 그룹 합쳐주세요"), 2026-11-27 Project 세션이 합쳤다 [source: session-photo-part1 | as-of: 2026-11-27]
- APPLE 01693 Project끼리의 병합은 8/24 질문("한 층에 계약이 여러 개 붙는 게 정상인지, SO 가 잘못 연결된 건지") 답이 올 때까지 보류다 [source: session-photo-part1 | as-of: 2026-11-27]
- job_id가 같고 회사가 다른 73개는 회사별 별도 그룹으로 두자는 제안이 있었다(사용자 확인 대기) [source: session-photo-part1 | as-of: 2026-11-27]
- 결정: 99999 그룹은 그대로 둔다 [source: session-photo-part1 | as-of: 2026-11-27]
## Job ID 편집 규칙과 FB-00362 (session-project, 2026-12-14)
- 새 Project Group은 처음 저장 전까지 Job ID 뒤 4자리를 고칠 수 있고(국가 첫 자리는 고정), 저장 뒤에는 화면에서 바꿀 수 없다 [source: session-project | as-of: 2026-12-14]
- FB-00362(K.K.)의 Job ID 현지 번호 맞추기 요청은 공장 PBM까지 바꿔야 하므로 공장 협의 뒤 재요청하도록 하고 Resolved로 닫았다(상세: [[code-job-id]]) [source: session-project | as-of: 2026-12-14]
