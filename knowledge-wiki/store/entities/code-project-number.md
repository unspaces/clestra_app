---
name: code-project-number
description: 프로젝트 식별 체계(MPR + Job ID + Contract No)
aliases: ["Project No", "프로젝트 번호", "Contract No"]
metadata:
  type: code_scheme
---
## Project ID 형식
- 표준 Project ID는 `PROJ-{mpr}-{job}-{contract}-{NNN}` 5조각이고 마지막 조각이 serial이다 [source: session-project | as-of: 2026-11-27]
- serial 없는 4조각 이름(예: `PROJ-3K0-01693-047`)이 142건 있다. `_canonical_project_name`이 이를 rsplit해 contract_no를 serial로 오인해 `-047-047`처럼 붙이던 결함을 조각 수 검사로 막았다(commit bc467622, `project_group_merge.py`) [source: session-project | as-of: 2026-11-27]
- SO Scan job용으로 새로 만든 Project ID는 `PROJ-{mpr|X}-{job}-X-001` 형식이다(MPR 미상이면 X, 계약번호 없음은 X) [source: session-project | as-of: 2026-11-27]
- Project 이름이 다른 Project와 겹치면 새 쪽 이름 뒤에 " (job)"을 붙였다(590건 중 28건) [source: session-project | as-of: 2026-11-27]
- 관련 문서 이름 예: CSO `SO-3K0-01693-054-076-01123-00`, Packing QR `PPL-PROJ-1J0-30560-001-001-0106` [source: session-project | as-of: 2026-11-27]

## 연도·계약번호
- `contract_no`가 비어 있으면 `Project.autoname`의 `assign_contract_no`가 001부터 자동 번호를 매긴다 [source: session-project | as-of: 2026-11-27]
- `project_year`는 `oc_proj_no`가 `PRJ`+4자리로 시작하면 그 4자리, 아니면 생성 연도로 채운다 [source: session-project | as-of: 2026-11-27]
- 이름 표시는 rename 대신 이름 옆에 계약번호·연도를 보여 주는 방식으로 정했다(사용자 결정) [source: session-project | as-of: 2026-11-27]
- 같은 job에 MPR이 다른 Project가 있을 수 있다: job 02393 그룹 `KR-CIC-02393` 아래 `PROJ-1K0-02393-001-001`(계약 001)과 `PROJ-3K0-02393-002-001`(계약 002) [source: session-project | as-of: 2026-12-02]
- 계약번호를 바꿀 때 Project·DR·미제출 CSO 이름이 따라가게 하고, 제출된 CSO가 있으면 막는 "Change Contract No" 방식(3안)이 2026-12-02 결정됐다(상세: [[doctype-project]]) [source: session-project | as-of: 2026-12-02]

## 관련 문서 이름 규칙 (예시 기반)
- Design Request 이름: `DR-{mpr}-{job}-{contract}-{NN}` (예: `DR-3K0-02393-002-01`); tabSeries 키는 `DR-3K0-02393-002-` 형태다 [source: session-project | as-of: 2026-12-02]
- CSO 이름 예: `SO-3K0-02393-001-004-01298-00`, `SO-1K0-02393-001-004-01301-01` — 앞에 mpr·job·contract가 들어간다 [source: session-project | as-of: 2026-12-02]
- 취소된 CSO는 `rename_for_job_id` 규칙대로 Project rename 때 번호를 유지하고 Link만 새 이름으로 갱신된다 [source: session-project | as-of: 2026-12-02]

## 변경 이력: codification serial (repo-git-log-part1)
- 회사별 serial prefix·국가·번호 pool 공유는 `codification.py`의 COMPANY_SERIAL_PREFIX / COMPANY_COUNTRY / POOL_GROUPS 상수가 정한다 [source: repo-git-log-part1 | as-of: 2026-07-20]
- 2026-07-05 Clestra Shanghai serial prefix를 추가하고 Shanghai↔Taicang이 번호 pool을 공유하게 했다(POOL_GROUPS) [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-20 회사명 변경에 따라 'Clestra Shanghai' → 'Clestra China'로 고쳤다(serial prefix 42, China↔Taicang pool 공유) [source: repo-git-log-part1 | as-of: 2026-07-20]
- 2026-08 커밋에 나온 이름 예: PROJ-1G0-62004-000-001(Clestra Singapore 프로젝트), SO-1G0-62004-000--32190-00, SO-1W0-21060-000-001-21053-00(Clestra Hong Kong), SO-1K0-02376, PBM-KR-26-109 [source: repo-git-log-part1 | as-of: 2026-08-14]
- QR 스캔 페이지 헤더의 Order No는 `mpr-job-contract-sub-serial-rev` 순으로 표시한다 [source: repo-git-log-part1 | as-of: 2026-07-10]

## 사례: Netflix Seoul (02360/02373)
- 같은 고객 프로젝트가 목업·R200 건(job 02360)과 본물량 계약(job 02373)으로 다른 job 번호를 가진다: PROJ-1K0-02373-000-001, PROJ-1K0-02360-000-001/-002 ([[netflix-seoul]]) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 설계팀 엑셀의 Job ID 표기는 `1K0-02373-000-001-00`이고, 짧은 SO 표기는 SO-2373-01~06, SO-2360-001/-002다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 레거시 [[one-clestra]] SO 번호 형식 예: SOR202607-0040 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- NAS SO Scan 폴더 이름은 `<프로젝트명> (<job 번호 끝 4자리>)` 형식이다(예: Netflix Seoul (2360)) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- Packing QR 문서 이름 예: PPL-PROJ-1V4-11941-000-001-0101(Taicang) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
