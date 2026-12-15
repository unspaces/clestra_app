---
name: one-clestra-migration
description: One Clestra 레거시 데이터 eClestra 이관
aliases: ["One Clestra 이관", "레거시 이관"]
metadata:
  type: process
---
## Project 이관 관련 (session-project)
- eClestra의 [[doctype-project]]는 [[one-clestra]]에서 이관한 것이라 One Clestra 이전(대략 2024년 이전) 옛 프로젝트는 없다 [source: session-project | as-of: 2026-11-30]
- One Clestra 원래 프로젝트 이름을 `oc_project_name` 필드에 `outputs/full/CR_PROJECT.csv`의 PROJ_NM으로 3,955행 채웠다 [source: session-project | as-of: 2026-11-27]
- One Clestra 이관 그룹은 `from_oracle_migration` 플래그로 국가 prefix·유일성 검사를 건너뛴다 [source: session-project | as-of: 2026-11-27]
- One Clestra SO 쪽 project_name 복사본은 병합 뒤 새 이름을 따르도록 맞췄다(사용자 선택 "새 이름으로 맞추기") [source: session-project | as-of: 2026-11-27]
- 사용자는 2026-11-30 무렵 "최근 One Clestra Project 정보를 eClestra로 이관했습니다"라고 말했다 [source: session-project | as-of: 2026-11-30]

## Job ID 충돌 처리 (Wiki 세션)
- 일일 Oracle sync(`daily_oracle_sync.py`)는 Project Group을 새로 만들지 않고 One Clestra SO(아카이브)·SO Archive·project_name만 upsert한다(2026-11-26 확인). [source: session-wiki-old | as-of: 2026-11-26]
- Project Group을 넣는 재유입 스크립트는 `analysis_scripts/07_apply_w4_projects.py`이며, insert 두 곳(약 126행 fallback 그룹 99999, 약 190행 ensure_project_group) 모두 `from_oracle_migration = True`를 설정한다; 156행 insert는 Customer, 299행은 Project다. [source: session-wiki-old | as-of: 2026-11-26]
- `23_sync_project_updates.py`와 `daily_oracle_sync.py`는 Project Group을 만들지 않으므로 플래그 누락 경로가 없다. [source: session-wiki-old | as-of: 2026-11-26]
- 레거시 중복 job_id(99999×6, 11227×3 등)는 초기 일괄 이관이 `db_insert`로 validate를 우회해 넣었다; 앞으로 레거시 job_id를 가진 그룹을 일반 `.insert()`로 넣으려면 `from_oracle_migration=True`를 세팅해야 한다. [source: session-wiki-old | as-of: 2026-11-26]
- One Clestra 유입 job_id가 정본이고, 충돌한 eClestra 생성 그룹이 다음 번호로 밀리며 알림을 받는다([[code-job-id]]). [source: session-wiki-old | as-of: 2026-11-26]

## SO 이관 목표와 사용자 결정 (session-one-clestra)
- 2026-08-17까지 gumi Oracle DB에서 eClestra로 매일 데이터를 옮기는 cron job이 있었고, 사용자 요청으로 중단했다. [source: session-one-clestra | as-of: 2026-08-17]
- 2026-11-27 사용자 목표: One Clestra SO 정보를 [[doctype-clestra-sales-order]]와 같은 형태로 쓰고, One Clestra SO에 연결된 [[doctype-project]]에서 SO에 쓰인 하드웨어 정보를 열람하고 사용 제품을 쉽게 찾는 것. [source: session-one-clestra | as-of: 2026-11-27]
- 2026-11-27 사용자: Project에서 mpr + job_id + contract_no가 다르면 병합하지 않아도 되고, job_id가 같으면 [[doctype-project-group]]으로 묶여야 한다. [source: session-one-clestra | as-of: 2026-11-27]
- 결정: CSO 목록은 레거시(One Clestra) 주문을 기본으로 숨긴다(생성일 정렬 시 872건이 위에 안 보이는 문제에 대한 답). [source: session-one-clestra | as-of: 2026-11-27]
- 결정: 두 시스템에 모두 들어간 주문 19건은 제외하고, One Clestra 탭에 원본 내용을 붙이지 않는다. [source: session-one-clestra | as-of: 2026-11-27]
- 결정: 2022년 4월 이전 주문은 SO 스캔 문서를 기반으로 CSO를 만들고, 머리 정보(job, SO 번호, revision, Project)는 파일·폴더 이름에서만 가져온다. [source: session-one-clestra | as-of: 2026-11-27]
- 사용자: 100% SO Scan이 올라가지 않으면 사용자가 eClestra SO Scan 기능을 신뢰할 수 없다; 도면·요청서는 가급적 같은 폴더의 SO 번호에 맞는 CSO에 올리고, SO 폴더부터 한다. [source: session-one-clestra | as-of: 2026-11-27]
- 결정: 모호한 PDF 1,007개는 자동 생성하지 않고 검토 목록으로 보낸다. [source: session-one-clestra | as-of: 2026-11-27]
- 결정: One Clestra SO는 복사할 수 없어야 한다. [source: session-one-clestra | as-of: 2026-12-01]
- One Clestra에서 삭제됐지만 eClestra에 남은 SOR202607-0070, SOR202608-0029, SOR202608-0030은 제외를 권장했다(사용자 결정 대기). [source: session-one-clestra | as-of: 2026-12-01]
- 11-30 JSONL 사본으로 약 350건의 주문을 채울 수 있을 것으로 보이나 비교하지 않았고, CSO 작업 승인 뒤에만 채운다. [source: session-one-clestra | as-of: 2026-12-01]
- `E:\CRM_File` 첨부파일도 CSO 이관 때 첨부로 쓸 수 있다. [source: session-one-clestra | as-of: 2026-12-01]
- 1,007행 검토 목록 결정, 이관 계획 승인, 삭제된 3건 처리는 보드 37번(Waiting on Seyong)에서 기다린다; 이관 계획 승인은 Sales Order 세션 쪽 일이다. [source: session-one-clestra | as-of: 2026-12-01]
- 보드 37번은 Sales Order 세션 주제 49와 연동되며 2026-12-15까지 결정이 없었다(12-08 이후 변화 없음). [source: session-one-clestra | as-of: 2026-12-15]
- Project에서 One Clestra SO 하드웨어를 보는 목표는 2026-12-07 Project & Project Group 세션이 만든 [[doctype-oc-hardware-spec]](One Clestra SO HW 11,045행 → 5,377건, 회사별 구분)으로 일부 구현됐다. [source: session-one-clestra | as-of: 2026-12-07]
- 원본 보존: Oracle 콜드 백업·첨부·JSON 사본은 [[gumi-server]]에 있고 [[aws-s3]] 보관 버킷 생성을 기다린다(2026-12-15 기준 미생성). [source: session-one-clestra | as-of: 2026-12-15]
