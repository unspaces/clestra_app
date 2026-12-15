---
name: doctype-project-group
description: Project Group. 같은 Job ID(5자리 job_id)의 Project를 묶는 상위 단위로, Job ID 자동 채번·국가 접두 규칙과 Project의 customer·company·job_id 값의 원천이다
aliases: ["Project Group", "프로젝트 그룹", "project_group"]
metadata:
  type: doctype
---
## Current picture
- Project Group은 같은 job_id의 Project를 묶는 상위 단위이며(2026-11-27 기준: job_id가 같으면 한 그룹), [[doctype-project]]의 customer·project_group_name·job_id·company가 여기서 read-only로 fetch된다 [source: session-photo-part1 | as-of: 2026-11-27] [source: session-project | as-of: 2026-11-27]
- 필수 칸은 company·project_group_name·customer이고, 운영 이름은 `{국가 prefix}-{그룹 이름}-{job_id}`(예 "KR-APPLE KOREA 아셈타워-01693")로 JSON autoname 식(`{job_id}-{그룹 이름}`)과 다르다 [source: repo-doctypes | as-of: 2026-12-14] [source: session-project | as-of: 2026-11-27]
- Job ID는 before_insert 훅 `assign_job_id_to_project_group`이 국가 첫 자리 + 4자리 순번으로 자동 부여한다(0 Korea, 1 China, 2 Hong Kong, 3 Japan, 5 India, 6 Singapore; [[code-job-id]]) [source: session-wiki-old | as-of: 2026-11-26] [source: repo-hooks | as-of: 2026-12-14]
- 새 그룹은 첫 저장 전까지 뒤 4자리만 고칠 수 있고 저장 뒤 잠긴다; 국가 접두·5자리 모양 검사는 신규(is_new)에만 적용된다(매 저장 검사는 ~2026-08-24까지) [source: session-project | as-of: 2026-12-14] [source: repo-git-log-part1 | as-of: 2026-08-24] [source: repo-git-log-part2 | as-of: 2026-09-28]
- `from_oracle_migration` 그룹은 국가 prefix·유일성 검사를 건너뛰고, 같은 job_id를 가진 기존 그룹을 새 번호로 밀어내며 알림을 보낸다 [source: session-project | as-of: 2026-11-27] [source: session-wiki-old | as-of: 2026-11-26]
- `job_id_pending`(2026-09-07~): 계약 미확정 그룹은 번호 발급을 미루고 이름 끝이 `X`가 되며, 저장 뒤에는 Issue Job ID 버튼만 번호를 채운다 [source: repo-git-log-part1 | as-of: 2026-09-07]
- `-X` 그룹은 2026-11-27 5개였고(~2026-12-07까지) 2026-12-07 KR-HERMES-X로 6건이 됐다; 관행 승인 여부는 결정 대기(보드 10) [source: session-project | as-of: 2026-11-27] [source: session-project | as-of: 2026-12-14]
- 2026-11-27 결정: 01693·02337 그룹 병합, 99999 그룹은 그대로; 같은 job_id·다른 회사 73개는 회사별 그룹으로 두자는 제안이 확인 대기다 [source: session-photo-part1 | as-of: 2026-11-27]
- 회사별 폴백 그룹(KR-CLESTRA OFFICE-99999, CN-CLESTRA OFFICE-19999 등)에 Job ID 없는 Project를 둔다(2026-08-21 정리) [source: repo-git-log-part1 | as-of: 2026-08-21]
- 그룹 이름의 특수 공백은 autoname·validate에서 정리된다(2026-11-27부터) [source: repo-git-log-part2 | as-of: 2026-11-27]
- FB-00362(K.K. Job ID 현지 번호 맞추기)는 공장 PBM까지 바뀌어야 해 공장 협의 뒤 재요청하도록 하고 닫았다 [source: session-project | as-of: 2026-12-14]
- 이 노드의 다른 절: DocType 정의 · 구조와 규칙 · job_id 채번·검증 코드 · Job ID 편집 규칙과 FB-00362 · hooks.py 연결 · 그룹 병합 결정 · 병합과 정리 이력 · 변경 이력 · 권한 배정 워크시트 [source: session-project | as-of: 2026-12-14]

## DocType 정의 (repo 기준)
- `Project Group`은 Clestra Project 모듈(폴더 `clestra_project`)의 커스텀 DocType이다; 이름 규칙 `expression:f"{doc.job_id}-{doc.project_group_name}"`, title_field `project_group_name` [source: repo-doctypes | as-of: 2026-12-14]
- JSON autoname 식은 `{job_id}-{그룹 이름}` 순서인데, 운영 이름 기록은 `{국가 prefix}-{그룹 이름}-{job_id}`(아래 구조와 규칙 절)로 순서·접두어가 다르다 — 실제 이름은 JSON autoname 식이 아닌 다른 경로로 정해지는 것으로 보이며, 그 코드는 이 자료에 없다 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Projects Manager, Projects User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 7개: company(필수) → [[doctype-company]], project_group_name(필수), job_id(Data), job_id_pending(Check "Job ID Pending"), abbr("Company Abbr."), building_address → [[doctype-address]]("Building"), customer(필수) → [[doctype-customer]] [source: repo-doctypes | as-of: 2026-12-14]
- Project Group을 Link로 참조: [[doctype-project-billing-master]]·[[doctype-billing-master-preview]](`project_group`), [[doctype-door-hardware-spec]](`project_group`) [source: repo-doctypes | as-of: 2026-12-14]

## 구조와 규칙
- Project Group 이름 형식 예: "KR-APPLE KOREA 아셈타워-01693", "KR-CGB 차병원 판교-02337" = {국가 prefix}-{그룹 이름}-{job_id} [source: session-project | as-of: 2026-11-27]
- [[doctype-project]]의 `customer`, `project_group_name`, `job_id`, `company`는 Project Group에서 `fetch_from project_group_id.*`로 가져오는 read-only 값이다 [source: session-project | as-of: 2026-11-27]
- `from_oracle_migration` 플래그가 켜진 그룹은 국가 prefix 검사와 유일성 검사를 건너뛴다 [source: session-project | as-of: 2026-11-27]
- `assign_job_id_to_project_group`은 같은 job_id를 가진 기존 그룹을 (전역으로) 다시 키잉(re-key)하므로, 그룹을 넣을 때마다 그 전에 다시 확인해야 한다 [source: session-project | as-of: 2026-11-27]
- autoname에서 `group_name()` 전에 `self.project_group_name = clean_spaces(self.project_group_name)`를 하고, `validate()` 시작에서도 같은 정리를 한다(commit 55598634) [source: session-project | as-of: 2026-11-27]
- job ID 없이 이름 끝이 `-X`인 그룹(job_id 발급 전 그룹) 관행이 있다. 2026-11-27 기준 5개(11-24에 만든 `KR-TOSS BANK-X` 포함)였고(~2026-12-07까지, 아래 6건 참조) 이 관행을 승인할지 결정 대기 중이다 [source: session-project | as-of: 2026-11-27]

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

## Job ID 편집 규칙과 FB-00362 (session-project, 2026-12-14)
- 새 Project Group은 처음 저장 전까지 Job ID 뒤 4자리를 고칠 수 있고(국가 첫 자리는 고정), 저장 뒤에는 화면에서 바꿀 수 없다 [source: session-project | as-of: 2026-12-14]
- FB-00362(K.K.)의 Job ID 현지 번호 맞추기 요청은 공장 PBM까지 바꿔야 하므로 공장 협의 뒤 재요청하도록 하고 Resolved로 닫았다(상세: [[code-job-id]]) [source: session-project | as-of: 2026-12-14]
- `-X` 그룹(job ID 미정)은 2026-12-07 KR-HERMES-X가 새로 생겨 6건이 됐고, 그대로 둘지 담당자에게 물을지 결정 대기(보드 10) [source: session-project | as-of: 2026-12-14]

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

## 병합과 정리 이력
- 01693과 02337 Project Group을 병합했고, 사용자가 남길 그룹으로 "KR-APPLE KOREA 아셈타워-01693"과 "KR-CGB 차병원 판교-02337"을 골랐다 [source: session-project | as-of: 2026-11-27]
- 전각 공백 등 정리로 Project Group 46건(ID rename 포함)과 지역 이름 15건을 고쳤다 [source: session-project | as-of: 2026-11-27]
- SO Scan job용으로 새 Project Group 590건을 만들었다(`from_oracle_migration` 경로, 고객 UNKNOWN MIGRATED) [source: session-project | as-of: 2026-11-27]
- 590건 생성 뒤 job 재키잉 부작용은 없었다(Administrator가 수정한 외부 그룹 2개는 01693/02337 병합 대상이었다) [source: session-project | as-of: 2026-11-27]
- commit bc467622에서 `utils/test_project_group_merge.py`가 새로 생겼다: frappe를 흉내 낸(stub) 순수 python3 assert 테스트이며, bench 안에서 실행하면 멈춘다(`if "frappe" in sys.modules: raise SystemExit`) [source: session-project | as-of: 2026-11-27]

## 변경 이력
- 2026-08-21 `83ead185` (Part A): KR-PSG Taicang-02381 그룹을 Clestra China / job 11993으로 고쳤다 — Oracle 원본(PRJ202608-0006)은 DIVISION_ID=CHSH, COUNTRY_CD=CN, MPR=1V3(Taicang)인데 company가 Clestra Korea였고, 원본이 2026-08-10 05:10 UTC에 JOB_ID 02381→11993으로 고쳐지기 전(02:00)에 eClestra 그룹이 만들어져 옛 값으로 굳었다 [source: repo-git-log-part1 | as-of: 2026-08-21]
- Project.company는 project_group_id.company에서 내려오는 read-only fetch라 Project 행을 직접 고치면 저장 한 번에 되돌아가므로 그룹을 고쳐야 한다 [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-21 `b12324d5` 야간 배치(analysis_scripts/07_apply_w4_projects.py)의 폴백 그룹 결함 3건을 고쳤다: (1) (job_id, company) 튜플 키 dict를 문자열 "99999"로 조회해 매 실행마다 폴백 그룹을 새로 만들었고, (2) 그 생성에 from_oracle_migration=True를 달아 기존 그룹 job_id를 밀어내는 경로를 탔다 — 약 두 달간 매일 밤 다른 그룹을 잠식했다 [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-21 `9c28e3e8` (Part B): KR 폴백 그룹에 섞인 오적재 Project 277건(전부 Oracle에 JOB_ID 없음)을 회사별 폴백 그룹으로 옮겨 company 불일치 277→0: PARIS-CLESTRA OFFICE-79999 141, CN-CLESTRA OFFICE-19999 101, SG-CLESTRA OFFICE-69999 26, KK-CLESTRA OFFICE-39999 5, HK-CLESTRA OFFICE-29999 4, KR-CLESTRA OFFICE-99999는 721→444; 이름도 PROJ-X-99999-X-NNN → PROJ-X-{code}9999-X-NNN [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-21 `922100f8` Part B 회귀: 회사별 폴백 번호(19999 등)가 max+1 채번(next_job_id)을 20000으로 밀어 China/Hong Kong/Japan/Singapore/France에서 "Job ID range exhausted"가 났고, project_group.js가 폼 로드 때 generate_next_job_id를 불러 해당 회사로는 화면에서 새 Project Group을 만들 수 없었다; 한국 99999는 `^0\d{4}$` 밖이라 무사했다 — 같은 날 수정 [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-24 `_enforce_job_id_country_prefix`가 매 저장마다 돌아 Project Group 2,436개 중 619개(25%; Hong Kong 234/244, K.K. 181/184)가 비고 한 줄만 고쳐도 "Job ID must start with 2" 등으로 저장 불가였다(570건 이관분, 49건은 규칙 이전 2025-12~2026-07 eClestra 생성분) [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-24 `ab25ed6e`부터 국가 접두 규칙은 eClestra 신규 생성분(is_new())에만 적용한다; One Clestra에서 발급된 Job ID(예: 홍콩 1xxxx)는 그대로 둔다 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-24 `59a4d6f9` 같은 계약이 Oracle 이관분과 손입력분으로 두 벌 있던 트윈 4쌍(ROLEX, GARENA, SANOFI 등)을 손입력본을 정본으로 접고 빈 그룹 4개를 정리했다 — 업무 문서(SO Archive Index/DHS/PBM)는 손입력본에, 이관분에는 One Clestra SO만 붙어 있었다 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-09-07 `7a51f24a`·`1524716f` job_id_pending 체크박스(Job ID 발급 유예): 계약 미확정 상태에서 도면 배포용 Design Request를 먼저 써야 할 때 그룹은 만들고 번호 발급만 미룬다 — next_job_id가 max+1이라 미리 발급하면 번호가 낭비된다; assign_job_id_to_project_group은 pending이면 채번을 건너뛰고, autoname의 group_name()은 빈 job_id를 "X"로 바꾼다(project_naming._coerce 재사용; pending 그룹 이름이 "IN-Foo-"로 끝나지 않게); Issue Job ID는 3단 rename [source: repo-git-log-part1 | as-of: 2026-09-07]
- 2026-09-07 `3a72c9cf`·`05e0b87f` 체크하면 job_id를 무조건 지운다(첫 클릭에 안 지워지던 경합 수정); 저장된 그룹에서는 job_id_pending을 숨기고 잠근다 — 저장 뒤에는 Issue Job ID 버튼만 번호를 채우고 플래그를 내린다 [source: repo-git-log-part1 | as-of: 2026-09-07]
- 2026-09-07 `1968acf5` Job ID preview가 회사 변경을 따라가지 않던 기존 버그(`__job_id_auto` 플래그를 set_value promise 뒤로)와 같은 (회사, 그룹명)의 pending 그룹을 두 개 만들 수 없던 이름 충돌을 고쳤다 [source: repo-git-log-part1 | as-of: 2026-09-07]
- 6934b256: Project Group merge/retarget/move_projects(project_group_merge.py)의 프로젝트 rename을 savepoint로 감싸 부분 커밋을 막았다(2026-09-21 ExxonMobil job 01800 이동 사고) [source: repo-git-log-part2 | as-of: 2026-09-21]
- a4702300: job_id를 5자리 숫자로 강제한다(모양 검사 `^[0-9]{5}$`를 앞자리 국가 코드 검사 전에) — 앞자리만 보고 통과시켜 "0669"(4자리, Korea 코드 "0"으로 시작)와 "1V1"(MPR 코드, China 코드 "1"로 시작)이 실제로 저장됐다: KR-지오다노-0669(2026-09-28), CN-VTB Bank Ph3-1V1(2026-08-21) [source: repo-git-log-part2 | as-of: 2026-09-28]
- a4702300: 필드 설명은 "마지막 4자리만 편집 가능"인데 입력칸은 마스크 없는 Data라 시퀀스 4자리만 치면 그대로 저장됐다; 검사는 `is_new()` 스코프만 — 매 저장마다 돌리면 기존 잘못된 건이 편집 불가가 된다(2026-07에 같은 이유로 619건이 잠겼던 전례) [source: repo-git-log-part2 | as-of: 2026-09-28]
- 7a4426b5: 사용자 확인(00669가 의도한 번호)에 따라 Job ID 0669 → 00669 정정 — KR-지오다노-0669 → KR-지오다노-00669, PROJ-3K0-0669-018-001 → PROJ-3K0-00669-018-001, DR-3K0-0669-018-02 → DR-3K0-00669-018-02(제출본); `codification._rekey_group_to_job_id`(그룹+Project) + DR/CSO `rename_for_job_id`를 그대로 썼다(issue_job_id와 같은 경로) [source: repo-git-log-part2 | as-of: 2026-09-28]
- 2026-11-27: Project Group autoname·validate가 `project_group_name`의 특수 공백을 정리한다(autoname이 validate보다 먼저 돌아 ID에도 정리된 이름이 들어감) [source: repo-git-log-part2 | as-of: 2026-11-27]

## 권한 배정 워크시트 (2026-07-31)
- 2026-07-31 [[artifact-permission-worksheet]]의 권한 배정 대상 문서(Project Group, job_id 단위)이며, 비제출형이라 Submit / Cancel / Revise 권한은 해당 없음(—)이다 [source: artifact-permission-worksheet | as-of: 2026-07-31]
