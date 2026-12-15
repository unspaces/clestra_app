---
name: one-clestra-migration
description: One Clestra(Oracle CRM/MES) 레거시 데이터를 eClestra Project·Customer·Contact·Sales Order로 옮기는 일회성 이관과 그 후속 동기화·결정 기록. CSO 이관 계획은 2026-12-15 기준 결정 대기
aliases: ["One Clestra 이관", "레거시 이관", "Oracle 이관", "CSO 이관"]
metadata:
  type: process
---
## Current picture
- 방향(2026-07-05 v1.2, 사용자 결정): 상시 연동(Federation) 대신 일회성 ETL 이관 후 [[one-clestra]] 폐기/Archive; 이관 대상은 Project, Customer, Sales Order [source: repo-docs | as-of: 2026-07-05]
- Project: 2026-06-10 W4 3,826행 최초 적재, 06-17 증분으로 3,849행이 되어 Oracle과 일치했고, dedup 키는 Custom Field `oc_proj_no`다 [source: repo-docs | as-of: 2026-08-21]
- Contact: 2026-08-17 담당자 7,956건을 만들었고(원천 CR_LIB_CLIENT), 미이관 65명 명세를 따로 남겼다 [source: repo-git-log-part1 | as-of: 2026-08-17]
- 이관 그룹은 `from_oracle_migration` 플래그로 국가 prefix·유일성 검사를 건너뛰며, job_id 충돌 때는 One Clestra 유입 job_id가 정본이다([[code-job-id]]) [source: session-wiki-old | as-of: 2026-11-26]
- CONFLICT: 매일 이관 cron은 2026-08-17 사용자 지시로 중단됐다는 기록과, 2026-09-08 커밋의 "07_apply_w4_projects.py는 매일 07:00 KST cron으로 돈다"는 기록이 맞서 있다 [source: session-one-clestra | as-of: 2026-08-17]
- CSO 이관 결정(2026-11-27): 레거시 주문 기본 숨김, 두 시스템 중복 19건 제외, 2022-04 이전 주문은 SO 스캔 기반 CSO, 모호한 PDF 1,007개는 검토 목록으로 [source: session-one-clestra | as-of: 2026-11-27]
- One Clestra SO는 복사할 수 없어야 한다(2026-12-01 결정) [source: session-one-clestra | as-of: 2026-12-01]
- 결정 대기: 1,007행 검토 목록, 이관 계획 승인, One Clestra에서 삭제된 3건 처리(보드 37 = Sales Order 주제 49)는 2026-12-15까지 결정이 없었다 [source: session-one-clestra | as-of: 2026-12-15]
- Project에서 One Clestra SO 하드웨어를 보는 목표는 [[doctype-oc-hardware-spec]](2026-12-07)으로 일부 구현됐다 [source: session-one-clestra | as-of: 2026-12-07]
- 원본 보존: Oracle 콜드 백업·첨부·JSON 사본은 [[gumi-server]]에 있고, [[aws-s3]] 보관 버킷은 2026-12-15 기준 만들어지지 않았다 [source: session-one-clestra | as-of: 2026-12-15]
- 다른 절: 개요와 방향, 스키마 분석 과제, Project 증분 동기화, Project 이관 후속, Job ID 충돌 처리, 변경 이력(커밋), SO 이관 목표와 사용자 결정, 원본 보존, 결정 대기 [source: session-one-clestra | as-of: 2026-12-15]

## 개요와 방향
- v1.2 방향 전환(사용자 결정): Federation B+C 하이브리드(상시 운영, v1.1) → 일회성 ETL 마이그레이션 후 [[one-clestra]] 폐기/Archive. [source: repo-docs | as-of: 2026-07-05]
- 이관 대상 확정: Project(→ 표준 Project), Customer(→ 표준 Customer), Sales Order(→ [[doctype-clestra-sales-order]]). [source: repo-docs | as-of: 2026-07-05]
- eClestra의 [[doctype-project]]는 [[one-clestra]]에서 이관한 것이라 One Clestra 이전(대략 2024년 이전) 옛 프로젝트는 없다 [source: session-project | as-of: 2026-11-30]
- 사용자는 2026-11-30 무렵 "최근 One Clestra Project 정보를 eClestra로 이관했습니다"라고 말했다 [source: session-project | as-of: 2026-11-30]

## 스키마 분석 과제(TASKS.md, 최종 커밋 2026-07-05)
- 분석 과제 0~7(환경 점검, Oracle 스키마 인벤토리 CH_CRM + CH_MES_V2, Oracle ERD(FK 부재로 빈약), AWS SCT 자동화율 추정, ERPNext MariaDB 인벤토리, 통합 방향 결정, Clestra Selling 모듈 실측, 최종 산출물 v1.2)이 모두 done이다. [source: repo-docs | as-of: 2026-07-05]
- 자식 doctype 재발견: 신설 4종을 가정했으나 실제로 Sales Order Finished Items(266행, [[doctype-sales-order-finished-items]]), Sales Order Zone(6행, [[doctype-sales-order-zone]]), Door Hardware Spec(199행 마스터, [[doctype-door-hardware-spec]]) 등이 이미 있어, 신설은 Sub Item용 `Clestra Sales Order Sub Item` 1개만 권장했다. [source: repo-docs | as-of: 2026-07-05]
- 이관 도구 후보는 Python ETL / Step Functions / Web UI / Data Import 4개이며 선택은 사용자가 명시적으로 보류했다(2026-07-05 시점). [source: repo-docs | as-of: 2026-07-05]
- 상시 운영비는 v1.1 Federation +$44/월에서 v1.2 +$0으로, 일정은 v1.1 11~13개월에서 v1.2 10~12개월로 바뀌었다. [source: repo-docs | as-of: 2026-07-05]
- 발견된 위험: 단일 Oracle 인스턴스(`db=CH`)에 두 스키마 공존, FK 거의 없음(CRM 2, MES 0)이라 무결성이 PL/SQL에 갇힘, 백업·임시 테이블 다수(`*_BK`, `*_TEMP_*`, `*_220623`, `*_230612`), Oracle 11g R2(2015 EOL), SO 자식 doctype 신설 여부 미결, 회사/국가/통화/사용자/Plant 매핑 표 5종 미작성. [source: repo-docs | as-of: 2026-07-05]
- eClestra `tabVersion`이 1.5GB라 RDS 정리를 권장했다. [source: repo-docs | as-of: 2026-07-05]
- 보안 권고(일반 서술): 분석용 자격증명 파일은 작업 후 삭제가 확인됐고, 작업 중 노출된 Oracle 계정 비밀번호 회전을 권고했으며, Oracle Instant Client(약 100MB) 유지 여부는 결정 대상이다. [source: repo-docs | as-of: 2026-07-05]
- 다음 행동(사용자 결정 후): A1 `CR_PROJECT`·`BM_CUSTOMER` 행 수와 `DIVISION_ID` 분포, A2 매핑 표 5종, A3 자식 doctype 디자인, A4 Project/Customer Custom Field 12종 신설, A5 데이터 품질 사전 검증 SQL, A6 마이그레이션 도구 선택. [source: repo-docs | as-of: 2026-07-05]

## Project 증분 동기화(PROJECT_SYNC_NOTES.md, 작성 2026-06-17, 최종 커밋 2026-08-21)
- 원천은 Oracle `CH_CRM.CR_PROJECT`(One Clestra CRM), 대상은 eClestra [[doctype-project]]이며 dedup 키는 Custom Field `oc_proj_no`(= PROJ_NO)다. [source: repo-docs | as-of: 2026-08-21]
- Project Group([[doctype-project-group]])은 JOB_ID로, Customer([[doctype-customer]])는 END_USER/CONTRACTOR로 매칭하거나 만든다. 최초 대량 적재(W4)는 `07_apply_w4_projects.py`다. [source: repo-docs | as-of: 2026-08-21]
- CR_PROJECT는 삭제가 거의 없고(2026-06-17 old-only 0), 삭제 동기화는 구현하지 않았다(Oracle에서 사라진 PROJ_NO는 수동 검토). [source: repo-docs | as-of: 2026-08-21]
- 1단계 신선도 확인·재추출: 읽기 전용 트랜잭션으로 `SELECT * FROM CH_CRM.CR_PROJECT`, `MAX(SUBSTR(NVL(UPD_TMK,CRT_TMK),1,8))`로 신선도를 보고 `outputs/full/CR_PROJECT_NEW.csv`로 받으며 기존 CR_PROJECT.csv는 baseline으로 둔다. 행 수는 줄바꿈 때문에 `wc -l`이 아니라 csv.DictReader로 센다. [source: repo-docs | as-of: 2026-08-21]
- 2단계 Pass A(`23_sync_project_updates.py`): baseline과 최신 CSV를 PROJ_NO로 비교해 실제 바뀐 소스 컬럼만, 현재 값과 다른 필드만 `set_value`한다(no-op write 방지, 수동 편집 필드 보존). [source: repo-docs | as-of: 2026-08-21]
- Pass A 매핑: STATUS→status(CONTRACT/QUOTATION…→Open, COMPLETE→Completed, CANCEL/DROP/LOST→Cancelled), CONTRACT_NO→contract_no, MPR_CD→mpr(MPR Code 마스터에 있을 때만), JOB_ID→job_id(+project_group_id 재연결), PROJ_NM_EN→project_name_region, REMARKS→notes, CTRT_DT|RECP_DT→expected_start_date, CMPL_DT|CONST_EXP_DT→expected_end_date. [source: repo-docs | as-of: 2026-08-21]
- project_name(타이틀)·company·customer/contractor 링크는 식별자·링크 안정성 때문에 Pass A 갱신 대상이 아니고, SITE_ADDR·BUILDING·FINAL_DECISION·CHANNEL 등 미매핑 컬럼 변경은 무시한다. [source: repo-docs | as-of: 2026-08-21]
- 3단계 Pass B(`07_apply_w4_projects.py`): `oc_proj_no`가 없는 행만 insert(기존은 skip), DIVISION_ID→Company, project_name 중복 시 `(PROJ_NO)` 접미사. Pass A를 CSV 교체 전에 먼저 돌린다(diff baseline 필요). [source: repo-docs | as-of: 2026-08-21]
- 검증: `oc_proj_no`가 있는 tabProject 수 = Oracle CR_PROJECT 수. [source: repo-docs | as-of: 2026-08-21]
- 이력: 2026-06-10 live 3,826행 최초 W4 적재, 2026-06-17 live 3,849행 증분(insert 23건 PRJ202606-*, update 1건 PRJ202605-0048 폴백 job 99999→01927)으로 Oracle과 일치. [source: repo-docs | as-of: 2026-08-21]
- TODO: 삭제 동기화 정책(Cancelled 처리냐 보존이냐), customer/contractor 재매칭 update, cron 자동화 시 1→2→3 순서와 신선도 가드(`MAX UPD_TMK > 직전 동기화일`). [source: repo-docs | as-of: 2026-08-21]

## Project 이관 후속 (session-project)
- One Clestra 원래 프로젝트 이름을 `oc_project_name` 필드에 `outputs/full/CR_PROJECT.csv`의 PROJ_NM으로 3,955행 채웠다 [source: session-project | as-of: 2026-11-27]
- One Clestra 이관 그룹은 `from_oracle_migration` 플래그로 국가 prefix·유일성 검사를 건너뛴다 [source: session-project | as-of: 2026-11-27]
- One Clestra SO 쪽 project_name 복사본은 병합 뒤 새 이름을 따르도록 맞췄다(사용자 선택 "새 이름으로 맞추기") [source: session-project | as-of: 2026-11-27]

## Job ID 충돌 처리 (Wiki 세션)
- 일일 Oracle sync(`daily_oracle_sync.py`)는 Project Group을 새로 만들지 않고 One Clestra SO(아카이브, [[doctype-one-clestra-so]])·SO Archive·project_name만 upsert한다(2026-11-26 확인). [source: session-wiki-old | as-of: 2026-11-26]
- Project Group을 넣는 재유입 스크립트는 `analysis_scripts/07_apply_w4_projects.py`이며, insert 두 곳(약 126행 fallback 그룹 99999, 약 190행 ensure_project_group) 모두 `from_oracle_migration = True`를 설정한다; 156행 insert는 Customer, 299행은 Project다. [source: session-wiki-old | as-of: 2026-11-26]
- `23_sync_project_updates.py`와 `daily_oracle_sync.py`는 Project Group을 만들지 않으므로 플래그 누락 경로가 없다. [source: session-wiki-old | as-of: 2026-11-26]
- 레거시 중복 job_id(99999×6, 11227×3 등)는 초기 일괄 이관이 `db_insert`로 validate를 우회해 넣었다; 앞으로 레거시 job_id를 가진 그룹을 일반 `.insert()`로 넣으려면 `from_oracle_migration=True`를 세팅해야 한다. [source: session-wiki-old | as-of: 2026-11-26]
- One Clestra 유입 job_id가 정본이고, 충돌한 eClestra 생성 그룹이 다음 번호로 밀리며 알림을 받는다([[code-job-id]]). [source: session-wiki-old | as-of: 2026-11-26]

## 변경 이력 (repo-git-log-part1, 2026-08~09)
- 2026-08-09 One Clestra 역분석 산출물 oc_forms/(269MB)는 저장소에서 .gitignore로 제외했다 [source: repo-git-log-part1 | as-of: 2026-08-09]
- 2026-08-17 담당자 이관 도구(`oc_contact_migration.py`, 예행 기본): Customer 이관 때 담당자·전화·이메일이 빠진 원인은 담당자가 회사 마스터 BM_CUSTOMER(3,720행)가 아니라 별도 테이블 CR_LIB_CLIENT(8,086행)에 있었기 때문이다 [source: repo-git-log-part1 | as-of: 2026-08-17]
- 회사 연결은 CR_LIB_CLIENT.CONTRACTOR(자유 텍스트) ↔ Customer.customer_name 이름 대조뿐이다(담당자 행에 회사 코드 없음); 정규화는 `\w + re.UNICODE`로 CJK를 글자로 두고 ㈱↔株式会社 같은 축약만 따로 편다([a-z0-9가-힣]로 자르면 일본·중국 회사명이 빈 문자열로 뭉쳤다) [source: repo-git-log-part1 | as-of: 2026-08-17]
- 2026-08-17 반영 완료: Contact 7,956건 생성(USE_FLAG=Y 8,027명 대상; Customer 연결 7,962 / 이메일 7,722 / 전화 6,442) [source: repo-git-log-part1 | as-of: 2026-08-17]
- 전화번호 처리 규칙: Frappe PHONE_NUMBER_PATTERN([0-9 +_-,.*#()] 20자 이내)에 안 맞는 950건은 허용 밖 글자를 걷고, 길면 끝 괄호(내선)를 떼고, 그래도 안 되면 원문을 `oc_raw_phone`에 남긴다; '~'와 '/'에서는 끊는다(예: 끝자리 범위를 '~'로 적은 번호를 이어 붙이면 없는 번호가 됨, 324건 원문 보존) [source: repo-git-log-part1 | as-of: 2026-08-17]
- 2026-08-17 미이관 담당자 65명 명세 CSV(`oc_contact_unmigrated.py`): CR_LIB_CLIENT의 DIVISION_ID/CRT_USER/CRT_TMK에 사유와 eClestra 후보 Customer를 붙이고, CRT_USER(이름·사번·로그인 ID 혼재)는 SM_USER로 이름을 풀며 UTF-8 BOM으로 쓴다; 65명 중 54명은 CRT_USER가 비어 소속(DIVISION)이 유일한 단서다 [source: repo-git-log-part1 | as-of: 2026-08-17]
- 2026-08-21 야간 Project 동기화 배치 `07_apply_w4_projects.py`가 약 두 달간 매일 밤 다른 Project Group을 잠식한 결함을 고쳤다([[doctype-project-group]]); 원본이 .gitignore(L60) 대상 analysis_scripts/에 있어 변경 기록이 없었으므로 수정 전후 사본을 oc_migration/analysis_scripts_snapshot/에 남겼다 [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-21 원칙 "운영 배치가 추적 밖에 있으면 안 된다"에 따라 analysis_scripts/를 git 추적으로 전환했다(27개 .py + PROJECT_SYNC_NOTES.md, 312K; 접속 정보는 모두 site_config/env 참조로 비밀값 없음 확인) [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-24 Oracle 이관 트윈과 손입력 Project가 겹친 4쌍은 손입력본을 정본으로 병합했다(merge_native_canonical_20260824.py) [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-26 CSO가 One Clestra 레거시 serial을 이어받던 동작(OC 주문을 eClestra에서 이어 쓰라는 취지)을 사용자 결정으로 폐지했다 — OC와 번호를 공유한 32099, OC가 따로 채번한 22041과 충돌한 사고 때문; 정합성 일일 스캔이 CSO↔OC 번호 충돌을 잡는다([[doctype-clestra-sales-order]]) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-27 CSO Sub No 자동 채번은 eClestra에 문서가 없는 OC 발행 sub도 센다(예 job 02276: OC에 001·002, eClestra 0건 → 003) [source: repo-git-log-part1 | as-of: 2026-08-27]
- CONFLICT: 2026-09-08 Customer Group 정리(Contractor → General Contractor, Others 삭제)에 맞춰 analysis_scripts 03/04/05/07 매핑도 고쳤다 — 07_apply_w4_projects.py는 매일 07:00 KST cron(run_daily_sync step 4)으로 돌아, 안 고치면 지운 그룹을 다시 만든다(session-one-clestra는 2026-08-17에 매일 이관 cron을 중단했다고 기록)([[doctype-customer]]) [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-09 Project 이관에서 나온 잘못된 MPR Code 000/001/110/113을 비활성화했다(Project 7건이 참조, [[doctype-mpr-code]]) [source: repo-git-log-part1 | as-of: 2026-09-09]

## SO 이관 목표와 사용자 결정 (session-one-clestra)
- CONFLICT: 2026-08-17까지 gumi([[gumi-server]]) Oracle DB에서 eClestra로 매일 데이터를 옮기는 cron job이 있었고, 사용자 요청으로 중단했다(2026-09-08 커밋 기록은 이와 달리 07_apply_w4_projects.py가 매일 07:00 KST cron으로 돈다고 적었다). [source: session-one-clestra | as-of: 2026-08-17]
- 2026-11-27 사용자 목표: One Clestra SO 정보를 [[doctype-clestra-sales-order]]와 같은 형태로 쓰고, One Clestra SO에 연결된 [[doctype-project]]에서 SO에 쓰인 하드웨어 정보를 열람하고 사용 제품을 쉽게 찾는 것. [source: session-one-clestra | as-of: 2026-11-27]
- 2026-11-27 사용자: Project에서 mpr + job_id + contract_no가 다르면 병합하지 않아도 되고, job_id가 같으면 [[doctype-project-group]]으로 묶여야 한다. [source: session-one-clestra | as-of: 2026-11-27]
- 결정: CSO 목록은 레거시(One Clestra) 주문을 기본으로 숨긴다(생성일 정렬 시 872건이 위에 안 보이는 문제에 대한 답). [source: session-one-clestra | as-of: 2026-11-27]
- 결정: 두 시스템에 모두 들어간 주문 19건은 제외하고, One Clestra 탭에 원본 내용을 붙이지 않는다. [source: session-one-clestra | as-of: 2026-11-27]
- 결정: 2022년 4월 이전 주문은 SO 스캔 문서([[doctype-so-scan]])를 기반으로 CSO를 만들고, 머리 정보(job, SO 번호, revision, Project)는 파일·폴더 이름에서만 가져온다. [source: session-one-clestra | as-of: 2026-11-27]
- 사용자: 100% SO Scan이 올라가지 않으면 사용자가 eClestra SO Scan 기능을 신뢰할 수 없다; 도면·요청서는 가급적 같은 폴더의 SO 번호에 맞는 CSO에 올리고, SO 폴더부터 한다. [source: session-one-clestra | as-of: 2026-11-27]
- 결정: 모호한 PDF 1,007개는 자동 생성하지 않고 검토 목록으로 보낸다. [source: session-one-clestra | as-of: 2026-11-27]
- 결정: One Clestra SO는 복사할 수 없어야 한다. [source: session-one-clestra | as-of: 2026-12-01]
- 11-30 JSONL 사본으로 약 350건의 주문을 채울 수 있을 것으로 보이나 비교하지 않았고, CSO 작업 승인 뒤에만 채운다. [source: session-one-clestra | as-of: 2026-12-01]
- [[gumi-server]]의 `E:\CRM_File` 첨부파일도 CSO 이관 때 첨부로 쓸 수 있다. [source: session-one-clestra | as-of: 2026-12-01]
- Project에서 One Clestra SO 하드웨어를 보는 목표는 2026-12-07 Project & Project Group 세션이 만든 [[doctype-oc-hardware-spec]](One Clestra SO HW 11,045행 → 5,377건, 회사별 구분)으로 일부 구현됐다. [source: session-one-clestra | as-of: 2026-12-07]

## 원본 보존
- 원본 보존: Oracle 콜드 백업·첨부·JSON 사본은 [[gumi-server]]에 있고 [[aws-s3]] 보관 버킷 생성을 기다린다(2026-12-15 기준 미생성). [source: session-one-clestra | as-of: 2026-12-15]

## 결정 대기
- One Clestra에서 삭제됐지만 eClestra에 남은 SOR202607-0070, SOR202608-0029, SOR202608-0030은 제외를 권장했다(사용자 결정 대기). [source: session-one-clestra | as-of: 2026-12-01]
- 1,007행 검토 목록 결정, 이관 계획 승인, 삭제된 3건 처리는 보드 37번(Waiting on Seyong, [[seyong]])에서 기다린다; 이관 계획 승인은 Sales Order 세션([[session-sales-order]]) 쪽 일이다. [source: session-one-clestra | as-of: 2026-12-01]
- 보드 37번은 Sales Order 세션 주제 49와 연동되며 2026-12-15까지 결정이 없었다(12-08 이후 변화 없음). [source: session-one-clestra | as-of: 2026-12-15]
