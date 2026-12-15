---
name: code-project-number
description: 프로젝트·주문 식별 체계(MPR + Job ID + Contract No, CSO는 + Sub No + Serial No + Revision). Project·DR·CSO·Packing QR 문서 이름이 이 조각으로 만들어져 번호 변경이 이름 변경으로 이어진다
aliases: ["Project No", "프로젝트 번호", "Contract No", "계약번호", "contract_no", "Project ID", "Serial No", "serial_no", "Sub No", "SO 번호", "Order No", "Project Codification Asia", "codification"]
metadata:
  type: code_scheme
---
## Current picture
- 이름 조각 순서: CSO `SO-{mpr}-{job}-{contract}-{sub}-{serial}-{rev}`, Project `PROJ-{mpr}-{job}-{contract}-###` [source: session-project | as-of: 2026-12-14]
- Design Request 이름: `DR-{mpr}-{job}-{contract}-{NN}`; 빈 세그먼트는 X로 채운다 [source: repo-git-log-part1 | as-of: 2026-09-07]
- 앞 조각의 뜻은 [[code-mpr]](3자리)와 [[code-job-id]](5자리)에 있다 [source: session-project | as-of: 2026-12-02]
- 계약번호: 빈 contract_no는 같은 job_id 안에서 max+1(첫 건 001), 서버에서 3자리 zero-pad [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2026-12-03부터 MPR·계약번호가 바뀌면 Project·DR·Draft CSO 이름이 따라 바뀌고, 제출된 CSO가 있으면 변경이 막힌다; 계약번호는 같은 Project Group 안에서 중복 불가 [source: repo-git-log-part2 | as-of: 2026-12-03]
- Serial No는 CSO `before_insert`에서 회사(발행국)+공장 기준 다음 가용 번호로 자동 부여된다 [source: repo-hooks | as-of: 2026-12-14]
- One Clestra 레거시 serial 승계는 2026-08-26에 꺼졌고, 신규·복제 문서는 항상 새 Serial No를 받는다 [source: repo-git-log-part1 | as-of: 2026-08-26]
- CONFLICT: hooks.py 기록은 "Revision(같은 job_id+contract+sub)은 원 주문 serial 재사용"이라 하고, 코드는 `amended_from`이 있는 개정본에만 재사용한다(아래 Sub No·Serial No·Revision 절) [source: repo-code:utils/codification.py | as-of: 2026-12-14]
- Sub No는 같은 (MPR, Job, Contract)에서 One Clestra 발행분까지 센 다음 번호로 자동 채운다 [source: repo-git-log-part1 | as-of: 2026-09-02]
- 매일 `notify_serial_integrity`가 CSO ↔ Serial No 정합성을 검사한다 [source: repo-hooks | as-of: 2026-12-14]
- 결정 대기: 미계약 설계 건용 예비 계약번호 `NNNP`/`NNNL` 안(보드 107) [source: session-project | as-of: 2026-12-07]
- 다른 절: 이름 형식 · 계약번호와 연도 · Sub No·Serial No·Revision · 이름 따라가기 · 변경 이력: codification serial · One Clestra 번호 · 사례: Netflix Seoul · 제안: 예비 계약번호 [source: session-project | as-of: 2026-12-14]

## 이름 형식
- CSO 이름: `SO-{mpr}-{job}-{contract}-{sub}-{serial}-{rev}`; Project ID: `PROJ-{mpr}-{job}-{contract}-###` [source: session-project | as-of: 2026-12-14]
- 표준 Project ID는 `PROJ-{mpr}-{job}-{contract}-{NNN}` 5조각이고 마지막 조각이 serial이다 [source: session-project | as-of: 2026-11-27]
- MPR 둘째 글자 = 국가·공장(K 구미/KR, V Taicang/CN, W HK, G SG, J JP, P Pune, F France) — F의 뜻은 One Clestra 안내와 다르다([[code-mpr]] CONFLICT) [source: session-project | as-of: 2026-12-14]
- Design Request 이름: `DR-{mpr}-{job}-{contract}-{NN}` (예: `DR-3K0-02393-002-01`); tabSeries 키는 `DR-3K0-02393-002-` 형태다 [source: session-project | as-of: 2026-12-02]
- CSO 이름 예: `SO-3K0-02393-001-004-01298-00`, `SO-1K0-02393-001-004-01301-01` — 앞에 mpr·job·contract가 들어간다 [source: session-project | as-of: 2026-12-02]
- 관련 문서 이름 예: CSO `SO-3K0-01693-054-076-01123-00`, Packing QR `PPL-PROJ-1J0-30560-001-001-0106` [source: session-project | as-of: 2026-11-27]
- Packing QR 문서 이름 예: PPL-PROJ-1V4-11941-000-001-0101(Taicang) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 2026-08 커밋에 나온 이름 예: PROJ-1G0-62004-000-001(Clestra Singapore 프로젝트), SO-1G0-62004-000--32190-00, SO-1W0-21060-000-001-21053-00(Clestra Hong Kong), SO-1K0-02376, PBM-KR-26-109 [source: repo-git-log-part1 | as-of: 2026-08-14]
- SO 이름 예(PBM 자료): SO-1W0-11165-001-002-21085-01, SO-3K0-02133-025-044-01304-00, SO-7K0-01944-005-011-01305-00, SO-1G0-62027-001-001-32267-01; BMP 이름 예: BMP-KR-26-284, BMP-HK-26-359, BMP-SG-26-440 [source: session-pbm | as-of: 2026-12-14]
- QR 스캔 페이지 헤더의 Order No는 `mpr-job-contract-sub-serial-rev` 순으로 표시한다 [source: repo-git-log-part1 | as-of: 2026-07-10]
- serial 없는 4조각 이름(예: `PROJ-3K0-01693-047`)이 142건 있다. `_canonical_project_name`이 이를 rsplit해 contract_no를 serial로 오인해 `-047-047`처럼 붙이던 결함을 조각 수 검사로 막았다(commit bc467622, `project_group_merge.py`) [source: session-project | as-of: 2026-11-27]
- [[doctype-so-scan]] job용으로 새로 만든 Project ID는 `PROJ-{mpr|X}-{job}-X-001` 형식이다(MPR 미상이면 X, 계약번호 없음은 X) [source: session-project | as-of: 2026-11-27]
- Project 이름이 다른 Project와 겹치면 새 쪽 이름 뒤에 " (job)"을 붙였다(590건 중 28건) [source: session-project | as-of: 2026-11-27]

## 계약번호와 연도
- `contract_no`가 비어 있으면 `Project.autoname`의 `assign_contract_no`가 001부터 자동 번호를 매긴다 [source: session-project | as-of: 2026-11-27]
- 2026-08-27 `c8472d36` Project.contract_no를 서버에서 3자리로 zero-pad한다(`pad_contract_no()`: 숫자이면서 3자리 미만일 때만 zfill(3); autoname 맨 앞 + doc_events Project validate) — 이전엔 project.js 클라이언트 validate만 패딩해 Oracle 동기화 insert 같은 경로에서 1자리 값이 남았다(라이브 135건 보정) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-09-15 `44552e55` 빈 contract_no를 같은 job_id 안에서 max+1로 채운다(첫 건 001, mpr은 보지 않음, autoname 안에서 — 이름 `PROJ-{mpr}-{job_id}-{contract_no}-###`의 세그먼트라서; 기존 문서는 건드리지 않음); '가장 최근 생성 +1'이 아니라 max+1인 이유는 라이브 계약번호가 중간부터 시작하고 구멍이 있어서(job 01872는 007~041 중 32개만 사용) [source: repo-git-log-part1 | as-of: 2026-09-15]
- 같은 job에 MPR이 다른 Project가 있을 수 있다: job 02393 그룹 `KR-CIC-02393` 아래 `PROJ-1K0-02393-001-001`(계약 001)과 `PROJ-3K0-02393-002-001`(계약 002) [source: session-project | as-of: 2026-12-02]
- `project_year`는 `oc_proj_no`가 `PRJ`+4자리로 시작하면 그 4자리, 아니면 생성 연도로 채운다 [source: session-project | as-of: 2026-11-27]
- 이름 표시는 rename 대신 이름 옆에 계약번호·연도를 보여 주는 방식으로 정했다(사용자 결정) [source: session-project | as-of: 2026-11-27]

## Sub No·Serial No·Revision
- 회사별 serial prefix·국가·번호 pool 공유는 `codification.py`의 COMPANY_SERIAL_PREFIX / COMPANY_COUNTRY / POOL_GROUPS 상수가 정한다 [source: repo-git-log-part1 | as-of: 2026-07-20]
- CSO `before_insert` 훅 `codification.assign_serial_to_sales_order`가 회사(발행국)+공장 기준 다음 가용 Serial No를 지정한다("Project Codification Asia"); SO autoname에 serial_no가 포함되므로 이름 생성 전에 정한다 [source: repo-hooks | as-of: 2026-12-14]
- CONFLICT: Revision(같은 job_id + contract + sub)은 원 주문의 serial을 재사용한다 [source: repo-hooks | as-of: 2026-12-14]
- CONFLICT: 코드 기준 정밀화: 원 주문 serial 재사용은 `amended_from`이 있는 개정본(Amend)에만 적용된다 — `_find_revision_row`는 amended_from이 없으면 None을 돌려주고, 개정 판정(`_is_revision_of`)은 MPR+Job ID+Contract+Sub 일치다 [source: repo-code:utils/codification.py | as-of: 2026-12-14]
- 신규·복제(Duplicate) 문서는 MPR+Job+Contract+Sub가 같아도 새 serial을 받고, 문서에 이미 들어 있는(손입력·복제) serial도 같은 해 다른 주문이 점유 중이면 버리고 자동 재부여한다 [source: repo-code:utils/codification.py | as-of: 2026-12-14]
- 2026-08-26 이전에는 CSO의 MPR+Job+Contract+Sub가 같으면 [[one-clestra]] 레거시 행의 serial을 이어받았다(~2026-08-26까지); 2026-08-26 `e811a3ad`로 승계를 끄고(사용자 결정 2026-08-26) 신규·복제 문서는 항상 새 Serial No를 받으며 amended_from 개정본만 원본 슬롯을 쓴다 — 근거 사고 serial 31082, 32099(32201로 재발행), 22041(22045로 재채번) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 개정본 이름의 revision_no는 `before_naming`에서 원본+1(두 자리)로 올리고, 복제 문서는 revision_no가 no_copy·기본값 `00`이라 00부터 시작한다(FB-00361, 2026-12-11 `5f42b69f`) [source: repo-code:clestra_selling/doctype/clestra_sales_order/clestra_sales_order.py | as-of: 2026-12-14]
- 2026-08-27 `1d5f8af9` CSO Sub No는 같은 (MPR, Job, Contract)에서 One Clestra 발행분까지 센 다음 번호로 자동 채운다(취소·반려분도 사용으로 셈, 기본 001); 2026-09-02 `3f12a35f`부터 Duplicate도 키가 겹치면 Sub No를 재발행한다 [source: repo-git-log-part1 | as-of: 2026-09-02]
- `after_insert` `bind_serial_to_sales_order`가 Serial No 레지스트리 행에 SO 스냅샷을 남기고 바인딩해 고유성을 강제하며, `on_trash` `release_serial_on_trash`는 다른 revision이 없으면 serial을 Available로 해제하고 있으면 최신 revision으로 다시 지정한다 [source: repo-hooks | as-of: 2026-12-14]
- 매일(`daily`) `codification.notify_serial_integrity`가 CSO ↔ Serial No 정합성을 검사한다; serial 32099·22041 불일치가 몇 주 뒤 사용자 제보로 발견된 것이 계기다 [source: repo-hooks | as-of: 2026-12-14]

## 이름 따라가기 (rename)
- 2026-08-26 `2a4543d0` 제출된 CSO는 이름 키 필드(mpr/job_id/contract_no/sub_no)를 바꿀 수 없고(Amend로), Draft는 필드에 맞춰 이름이 rename된다; 매일 CSO↔레지스트리·CSO↔One Clestra 번호 충돌을 스캔한다(`535baed9`) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-09-07 `2b44dce8` Design Request 이름의 빈 세그먼트는 Project와 같이 X로 채운다(DR-1V4-X-061-01; 이전엔 DR-1V4--061-01처럼 하이픈이 겹쳤다; project_naming._coerce 재사용) [source: repo-git-log-part1 | as-of: 2026-09-07]
- 계약번호를 바꿀 때 Project·DR·미제출 CSO 이름이 따라가게 하고, 제출된 CSO가 있으면 막는 "Change Contract No" 방식(3안)이 2026-12-02 결정됐다(상세: [[doctype-project]]) [source: session-project | as-of: 2026-12-02]
- 2026-12-03부터 Project의 MPR·계약번호가 바뀌면 Project·Design Request·Draft CSO 이름의 해당 자리가 함께 바뀌고(제출된 CSO가 있으면 MPR·계약번호 변경 차단), 계약번호는 같은 Project Group 안에서 중복될 수 없다(a4980cf6, d49747a8) [source: repo-git-log-part2 | as-of: 2026-12-03]
- Project의 MPR·contract_no가 바뀌면 `propagate_id_change`가 Project·DR·Draft CSO 이름의 그 자리를 맞추고, 제출된 CSO가 있으면 `guard_mpr_change`가 MPR 변경을 막는다 [source: repo-hooks | as-of: 2026-12-14]
- 취소된 CSO는 `rename_for_job_id` 규칙대로 Project rename 때 번호를 유지하고 Link만 새 이름으로 갱신된다 [source: session-project | as-of: 2026-12-02]

## 변경 이력: codification serial
- 2026-07-05 Clestra Shanghai serial prefix를 추가하고 Shanghai↔Taicang이 번호 pool을 공유하게 했다(POOL_GROUPS) [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-20 회사명 변경에 따라 'Clestra Shanghai' → 'Clestra China'([[clestra-china]])로 고쳤다(serial prefix 42, China↔Taicang pool 공유) [source: repo-git-log-part1 | as-of: 2026-07-20]

## One Clestra 번호
- 레거시 [[one-clestra]] Project 등록 번호(Reg Number)는 `PRJ<YYYYMM>-<NNNN>` 형식이다(예: PRJ202607-0053, PRJ202606-0073)([[artifact-one-clestra-project]]) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- One Clestra SO의 Order 번호는 `<MPR Code>.<Job ID>.<Contract No>.<Sub No>.<Serial No>-<Revision>` 뒤에 공장 코드를 괄호로 붙인다: 예 `3K0.01985.003.001.01184-00 (CHKORGUMI)`(MPR 3K0, Job ID 01985, Contract 003, Sub 001, Serial 01184, Revision 00)([[artifact-one-clestra-sales-order]]) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- SO 화면에서 번호 조각(MPR Code, Job ID, Contract No, Sub No, Serial No, Revision)은 따로 입력·표시되고, "Sales order renumbering"(SO0210P03) 팝업으로 Job ID·Contract No·Sub No·Serial No·Revision을 바꿀 수 있었다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 레거시 [[one-clestra]] SO 번호 형식 예: SOR202607-0040 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 사례: Netflix Seoul (02360/02373)
- 같은 고객 프로젝트가 목업·R200 건(job 02360)과 본물량 계약(job 02373)으로 다른 job 번호를 가진다: PROJ-1K0-02373-000-001, PROJ-1K0-02360-000-001/-002 ([[netflix-seoul]]) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 설계팀 엑셀의 Job ID 표기는 `1K0-02373-000-001-00`이고, 짧은 SO 표기는 SO-2373-01~06, SO-2360-001/-002다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- NAS SO Scan 폴더 이름은 `<프로젝트명> (<job 번호 끝 4자리>)` 형식이다(예: Netflix Seoul (2360)) [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 제안: 예비 계약번호 (2026-12-07)
- 설계만 먼저 진행하는 미계약 건을 위해 예비 계약번호 `NNNP`(예: 003P)를 쓰고, 계약이 무산되면 `NNNL`(예: 003L)로 반납 표시해 실계약은 다음 번호(004)로 가는 안을 [[session-project]]가 제안했다(보드 107, 사용자 결정 대기) [source: session-project | as-of: 2026-12-07]
