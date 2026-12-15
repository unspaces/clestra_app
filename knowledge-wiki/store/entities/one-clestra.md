---
name: one-clestra
description: 2020~2026에 쓴 레거시 CRM/ERP(Oracle·WinForms). 2026-08 사용이 막히고 데이터는 eClestra로 이관·원본 보존되며, 옛 주문·첨부·하드웨어 조회의 원천이다
aliases: ["One Clestra", "ONE CLESTRA", "원클레스트라", "OC", "One Clestra Oracle", "레거시 One Clestra"]
metadata:
  type: system
---
## Current picture
- One Clestra 데이터는 [[gumi-server]]의 Oracle DB(서비스 이름 CH)에 있고, 주요 스키마는 CH_CRM(CRM·SO·첨부 기록)과 CH_MES(MES)다. [source: session-one-clestra | as-of: 2026-12-01]
- 사용자 접근은 2026-08-16부터 막기로 했고(08-14 결정), 매일 eClestra로 옮기던 cron은 08-17 중단 요청됐으며, 2026-12-01 Oracle DB를 내리고 OracleServiceCH를 수동 시작으로 바꿨다. [source: session-one-clestra | as-of: 2026-08-14] [source: session-one-clestra | as-of: 2026-12-01]
- 원칙(2026-11-27 사용자): Oracle DB는 수정하지 않고 고유 데이터로 보존한다. [source: session-one-clestra | as-of: 2026-11-27]
- 백업: 2026-11-30 JSONL 사본(193개 표 1,382,954행, 122MB), 2026-12-01 콜드 백업(파일 27개, [[gumi-server]]); S3 보관([[aws-s3]])은 승인됐으나 버킷이 없어 대기 중이다. [source: session-one-clestra | as-of: 2026-11-30] [source: session-one-clestra | as-of: 2026-12-15]
- 첨부 원본은 gumi의 `E:\CRM_File`(6,975개, 14.7GB)이며, DB 첨부 기록 6,982건 중 6,808건은 파일이 있고 174건은 없다. [source: session-one-clestra | as-of: 2026-12-02]
- eClestra 안의 `One Clestra SO`(9,338건, 2026-11-27)는 복사·새로 만들기가 막힌 원본 보관본이고 회사별로 나뉘어 보인다([[doctype-one-clestra-so]]). [source: session-formula-library-part1 | as-of: 2026-11-27] [source: session-one-clestra | as-of: 2026-12-07]
- 읽기 전용 웹 미러 [[oc-mirror]]는 2026-12-01 꺼졌고 2026-12-14 정리됐다(P0 패치 불필요). [source: session-one-clestra | as-of: 2026-12-14]
- CONFLICT: One Clestra SO 필드 수가 2026-11-27 관찰은 60필드, 2026-12-14 repo 목록은 44개다(세는 기준이 다를 수 있음). [source: session-formula-library-part1 | as-of: 2026-11-27] [source: repo-doctypes | as-of: 2026-12-14]
- CONFLICT: One Clestra SO 데이터 시작 시점이 "2022년 4월부터(그 이전은 스캔만)"와 "2020년분 45건 포함"으로 같은 자료 안에서 어긋난다. [source: session-sales-order | as-of: 2026-12-08]
- 보안: 사용자 비밀번호가 되돌릴 수 있게 암호화돼 있고 그 키가 클라이언트 코드에 있어, Oracle 백업·JSON 사본·디컴파일 자료는 민감 자료(공개 금지)로 다룬다. [source: session-one-clestra | as-of: 2026-12-14]
- 다른 절: 구성, 화면 구조(Project·Sales Order), 데이터 구조·시간대, SO 데이터 범위, eClestra 안의 사본, 첨부파일, 보존 원칙, 보안, 사용 중단 경과, 변경 이력, 백업·사본, 미러와 감사 도구. [source: session-one-clestra | as-of: 2026-12-14]

## 구성
- One Clestra 데이터는 [[gumi-server]]의 Oracle DB(DB·서비스 이름 CH, 포트 1529, Windows x64, AL32UTF8)에 있다. [source: session-one-clestra | as-of: 2026-12-01]
- 주요 스키마는 CH_CRM(CRM·SO·첨부 기록)과 CH_MES(MES)이다. [source: session-one-clestra | as-of: 2026-12-01]
- 클라이언트는 WinForms 프로그램이며 서버 측 WCF 프로그램이 gumi에만 있을 수 있다; 디컴파일한 폼 소스는 eClestra 서버 frappe-bench의 `oc_forms/src`에 있다. [source: session-one-clestra | as-of: 2026-12-01]
- 브라우저용 읽기 전용 화면 [[oc-mirror]]가 2026-07-31부터 `eclestra.com/oneclestra/`에서 돌았다(2026-12-01 정지). [source: session-one-clestra | as-of: 2026-12-02]

## Project 화면 (화면 캡처 아티팩트 기준)
- One Clestra 메뉴는 Master Data, Project, NCR, Quotation, PCS, Design Request, Sales Order, Libary로 되어 있다. 화면 상세는 [[artifact-one-clestra-project]] [source: artifact-one-clestra-project | as-of: 2026-07-31]
- One Clestra Project의 등록 번호(Reg Number)는 `PRJ<YYYYMM>-<NNNN>`이고, Job ID는 MPR+job+계약번호를 붙인 11자리(예: 3K001985003)다([[code-job-id]]) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Project 상태는 Sales Lead → Running(Meeting/Quotation/Proposal) → Win(Contract) 단계 표기를 쓴다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Project마다 Expected/Quotation/Contract 수량을 Main·Sub 1~6으로, 고객을 Main·Sub 1~6 슬롯으로 두고, 고객 슬롯마다 Sales Order/설계요청/Pre Sales Order 사용 여부를 고른다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Project에 Shipping Information(Consignee, Incoterms, Requested EXW Date, Shipping Type, Global Flag)과 CH Information(Sales, Main/Sub PM, Main/Sub Design, Main/Sub ID)이 있다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 2026-07-30 시점에도 One Clestra에 새 Project(PRJ202607-0055 등)가 접수되고 있었다 [source: artifact-one-clestra-project | as-of: 2026-07-31]

## Sales Order 화면 (화면 캡처 아티팩트 기준)
- One Clestra SO 화면은 COVER PAGE, INFORMATION, ITEMS, COMPUTATION, REPORT, LIST 탭과 SO02xxPxx 코드의 팝업들로 되어 있다. 상세는 [[artifact-one-clestra-sales-order]] [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 문서 종류는 Sales Order / 설계요청 / Pre Sales Order 셋이며 Order List에 Copy and Revision, Renumbering, Accept 동작이 있었다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 원가는 H/W Code 그룹 A(Fab·Plus Values·Total points), B(Transport), C(설치·취급·청소·출장), D(하드웨어·유리·블라인드·필름·액세서리, 각 by DIV./by Factory)로 집계했다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- SO는 Zone(층·시스템·CH/UH·PH·색·CL/CH·Base·유리 두께) 아래 Panel·Door·Price Study·Sub Contract 요소로 구성되고, Door에는 하드웨어 항목(Mortise, Handle, Key Cylinder, Door closer, Auto Drop-seal, Hinge, Flush Bolt 등)이 있었다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]

## 데이터 구조·시간대
- SO_HDR, SO_ITEMS_ZONE, CR_DELETE_HIST의 CRT_TMK는 UTC, CON_TMK는 KST이며 다른 시간 칼럼은 개별 확인이 필요하다. [source: session-one-clestra | as-of: 2026-12-01]
- One Clestra SO 번호 형식은 `SOR<YYYYMM>-<NNNN>`(예: SOR202607-0070)이며, SOR202204-* 번호는 첫 일괄 적재로 보여 번호로 작성일을 알 수 없다. [source: session-one-clestra | as-of: 2026-12-01]
- One Clestra에서 생성된 SO PDF는 우측 상단에 "2024-05-10 11:32" 형식으로 생성 날짜가 찍힌다. [source: session-one-clestra | as-of: 2026-12-01]
- CR_DELETE_HIST에 삭제 이력이 있으며, SOR202607-0070, SOR202608-0029, SOR202608-0030은 One Clestra에서 삭제됐지만 eClestra에 남아 있다(제외 권장). [source: session-one-clestra | as-of: 2026-12-01]
- 이름은 조회인데 데이터를 바꾸는 프로시저 10개(8개 DML+COMMIT, 1개 AQ dequeue+COMMIT, 1개 dynamic SQL)가 있다. [source: session-one-clestra | as-of: 2026-12-01]
- `SP_BAK_SRC` 프로시저는 PL/SQL 소스 백업(DB_SRC, SRC_BAK)을 쓸 수 있고 코드에 `E:\Upload_Files\` 경로를 쓴다; 실행된 적이 있다면 10-16 이전 소스가 남았을 수 있으나 미확인. [source: session-one-clestra | as-of: 2026-12-01]
- 사본과 보이는 소스에서 예약 작업(DBMS_JOB·DBMS_SCHEDULER)은 찾지 못했다. [source: session-one-clestra | as-of: 2026-12-01]
- 10-16 컴파일 흔적: 7개 프로그램이 INVALID이고 DDL 시각이 10-16 22:27 KST 무렵이다; 감사 중 자동 재컴파일이 가장 유력하나 증명되지 않았고 사용자에게 보고됐다. [source: session-one-clestra | as-of: 2026-12-01]

## SO 데이터 범위 (Sales Order 세션)
- CONFLICT: One Clestra SO 데이터는 2022년 4월부터 있고, 그 이전 주문은 스캔 이미지만 있다([[doctype-so-scan]]) [source: session-sales-order | as-of: 2026-12-08]
- CONFLICT: 같은 날 컬러 집계는 One Clestra SO를 2020년부터 셌고 2020년분은 주문 45건·프로젝트 20개뿐이라 일부만 있는 데이터로 보았다(앞 줄의 "2022년 4월 이전은 스캔만"과 같은 자료 안에서 어긋남) [source: session-sales-order | as-of: 2026-12-08]
- Clestra Korea 발주 One Clestra SO는 2020년~2026년 6월 2,648건(주문마다 마지막 리비전 기준)이다 [source: session-sales-order | as-of: 2026-12-08]
- One Clestra SO 표는 items_main(code, wording, height, width, qty, keeper_code, hinge_code 등)과 zones를 가진다 [source: session-sales-order | as-of: 2026-12-14]
- 2026-12-07 One Clestra SO의 하드웨어 행을 문서로 만든 읽기 전용 [[doctype-oc-hardware-spec]]이 생겼다 [source: session-sales-order | as-of: 2026-12-07]

## eClestra 안의 사본: One Clestra SO doctype
- CONFLICT: eClestra의 `One Clestra SO` doctype은 JSON 60필드 = DB 60필드, 레코드 9,338건이다(2026-11-27) [source: session-formula-library-part1 | as-of: 2026-11-27]
- 2026-11-27 [[session-one-clestra]]가 `One Clestra SO`의 복사·새로 만들기를 막았다: `allow_copy: 1`(Hide Copy), `in_create: 1`(UI 전용) + 서버 `before_insert` 차단 [source: session-formula-library-part1 | as-of: 2026-11-27]
- `before_insert` 통과 플래그 `flags.from_oracle`을 세우는 곳은 `daily_oracle_sync.py` 하나뿐이고, 다른 OC SO 적재 스크립트(`oc_so_backfill.py`, `oc_signature.py`, `codes_sum.py`)는 자식표를 raw SQL로 넣어 `before_insert`를 타지 않는다; 막히는 것은 UI·Data Import 경로뿐이다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- One Clestra SO는 회사별로 나뉘어 보이며(예: 중국 법인 직원은 중국 주문만), 자식 표 One Clestra SO HW에 하드웨어 행 11,045개가 있다(2026-12-07 [[doctype-oc-hardware-spec]] 생성 원천). [source: session-one-clestra | as-of: 2026-12-07]
- eClestra에는 One Clestra Signature doctype도 있으며 KC Auditor 읽기 대상이다([[role-kc-auditor]]). [source: session-one-clestra | as-of: 2026-12-03]
- SO Scan 행은 `one_clestra_so`·`clestra_sales_order` 필드로 One Clestra SO·CSO에 연결된다([[doctype-so-scan]]). [source: session-one-clestra | as-of: 2026-12-14]

## eClestra 안의 사본: One Clestra 모듈 DocType (repo 기준, 2026-12-14)
- repo head의 One Clestra 모듈(폴더 `one_clestra`)에는 DocType 7개가 있다: [[doctype-one-clestra-so]], [[doctype-oc-hardware-spec]], [[doctype-one-clestra-signature]], [[doctype-so-scan]]과 자식 표 [[doctype-one-clestra-so-approval]], [[doctype-one-clestra-so-codes-sum]], [[doctype-oc-hardware-spec-so]] [source: repo-doctypes | as-of: 2026-12-14]
- One Clestra SO DocType 정의: track_changes, autoname `field:so_no`, 제목 필드 project_name, 권한 역할 Design Manager, Design User, Sales Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- CONFLICT: repo head DocType 목록이 센 One Clestra SO 필드 수는 44개다(2026-11-27 관찰 "JSON 60필드"와는 세는 기준이 다를 수 있음) [source: repo-doctypes | as-of: 2026-12-14]
- One Clestra SO의 원천 칼럼은 대부분 Data 필드(mpr_code, job_id, contract_no, sub_no, serial_no, revision_no, salesman, pm, factory, w_scope, shipping_incoterms 등)이고 Link 필드는 company(→[[doctype-company]]), currency_fac·currency_div(→[[doctype-currency]]) 3개다 [source: repo-doctypes | as-of: 2026-12-14]
- One Clestra SO 자식 표 8개: zones→[[doctype-one-clestra-so-zone]], items_main→[[doctype-one-clestra-so-item-main]], items_sub→[[doctype-one-clestra-so-item-sub]], boq→[[doctype-one-clestra-so-boq]], computation→[[doctype-one-clestra-so-computation]], hardware→[[doctype-one-clestra-so-hw]], codes_sum→[[doctype-one-clestra-so-codes-sum]], approvals→[[doctype-one-clestra-so-approval]] [source: repo-doctypes | as-of: 2026-12-14]
- 이 가운데 Zone·Item Main·Item Sub·BOQ·Computation·HW 자식 표 6개는 One Clestra가 아니라 Clestra Selling 모듈(폴더 `clestra_selling`)에 정의돼 있다 [source: repo-doctypes | as-of: 2026-12-14]
- One Clestra Signature: track_changes, autoname `field:ehr_cd`(직원 코드), 제목 필드 ehr_name, 권한 역할 All, System Manager, user→[[doctype-user]] Link와 서명 이미지(signature) 필드를 가진다 [source: repo-doctypes | as-of: 2026-12-14]
- One Clestra SO Approval 자식 표(필드 9개)는 결재 유형·순번·직원 코드·결재자·승인/완료 플래그·서명 이미지를 담는다 [source: repo-doctypes | as-of: 2026-12-14]
- One Clestra SO Codes Sum 자식 표(필드 12개)는 code, wording, accounting_id, height, width, qty, lm, m2, pts_unit, total_pts, price_unit, total_price를 담는다 [source: repo-doctypes | as-of: 2026-12-14]

## 첨부파일
- CH_CRM.SM_FILE_INFO는 7,342행: 내용이 DB에 있는 것 243, 서버 파일 이름만 있는 것 6,982, 둘 다 없는 것 117. [source: session-one-clestra | as-of: 2026-12-01]
- 서버 파일 이름만 있는 6,982건의 폴더: SO_ATTACHED 4,176, DR_ATTACHED 2,726(이름 2,725), PROJECT_ATTACHED 53, 폴더 없음 17, PCS 7, COLLECTION\... 2, COMMU 1; 서로 다른 파일 6,981개. [source: session-one-clestra | as-of: 2026-12-01]
- 6,982건 모두 USE_FLAG='Y', 기록된 크기는 0, 등록 시기 2019~2026년. [source: session-one-clestra | as-of: 2026-12-01]
- CR_LIBRARY(자료실)에 파일 이름 134개가 더 있다. [source: session-one-clestra | as-of: 2026-12-01]
- CH_MES.SM_FILE_INFO는 3,046행 중 3,037행의 내용이 DB에 있다. [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-01 개수 비교: DB 기록 6,982건은 서로 다른 파일 6,981개(DR_ATTACHED 이름 하나가 두 번)라 `E:\CRM_File` 6,975개와의 차이는 6개이고, 어떤 폴더 묶음도 6,975가 되지 않아 이름 대조로만 누락·초과를 알 수 있었다; eClestra 서버에는 이 첨부의 사본이 없었다. [source: session-one-clestra | as-of: 2026-12-01]
- 첨부 원본 폴더는 [[gumi-server]]의 `E:\CRM_File`이다; PL/SQL에서 추정했던 `E:\Upload_Files`는 틀린 추정이었다. [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-02 이름 대조: `E:\CRM_File`이 첨부 폴더가 맞다; 파일 6,975개·14.7GB, 해시 누락 없음; 자료실 134개 모두 `LIBRARY` 폴더에 있다. [source: session-one-clestra | as-of: 2026-12-02]
- 같은 대조에서 DB 첨부 기록 6,982건 중 6,808건은 파일이 있고(그중 50건은 이름만 다름: 확장자 누락 49, 번호 오기 1), 174건은 파일이 없다(이름이 이어 붙은 깨진 기록 12, 폴더 정보 없음 17 포함; 업로드 실패나 삭제로 추정). [source: session-one-clestra | as-of: 2026-12-02]
- DB 기록이 없는 파일 33개도 함께 보존한다. [source: session-one-clestra | as-of: 2026-12-02]
- 서버의 첨부 파일 이름 규칙은 `FILE_ID+SEQ.ext`이다; SVR_FILE_NAME은 확장자 누락·이름 이어 붙음·번호 오기가 있어 정확 일치 → 확장자 제외 → FILE_ID+SEQ 규칙의 3단계로 맞춘다. [source: session-one-clestra | as-of: 2026-12-02]
- 대조 결과 파일 `crm_compare_20261202.tsv`의 상태 값: missing, no_extension_in_db, id_seq_rule, unclaimed. [source: session-one-clestra | as-of: 2026-12-02]

## 보존 원칙 (사용자 결정)
- 2026-11-27 사용자: "Oracle DB를 수정할 생각은 없어요. 고유 데이터로 보존돼야 해요." [source: session-one-clestra | as-of: 2026-11-27]
- One Clestra SO는 eClestra에서 복사할 수 없어야 한다. [source: session-one-clestra | as-of: 2026-12-01]
- 읽기 전용 GET_ 호출도 재컴파일을 일으킬 수 있어 expdp를 쓰지 않고, 상태 확인을 위해 Oracle에 접속하지 않으며, 로컬 사본을 먼저 쓴다. [source: session-one-clestra | as-of: 2026-12-01]
- 열린 1529 포트는 리스너일 수 있어 DB 가동의 증거가 아니다. [source: session-one-clestra | as-of: 2026-12-01]
- 예전에 CH_CRM으로 Oracle을 읽을 때는 thick 모드가 필요했다: `LD_LIBRARY_PATH`에 Instant Client 19.25 경로, 미러 venv의 python(`-I`), `config.dsn()`; DPI-1047 오류는 `LD_LIBRARY_PATH` 누락 때문이며 자격 증명은 출력하지 않는다. [source: session-one-clestra | as-of: 2026-12-01]

## 보안 관련 (일반 서술)
- One Clestra 사용자 비밀번호는 되돌릴 수 있는 방식으로 암호화되어 있고 그 키가 클라이언트 코드에 있어, Oracle 백업·JSON 사본·디컴파일 자료는 민감 자료로 다룬다(공개 금지). [source: session-one-clestra | as-of: 2026-12-14]
- CR_DELETE_HIST 비고와 첨부 경로 칼럼에 직원 이름 등 개인 정보가 있어 보고에 옮기지 않는다. [source: session-one-clestra | as-of: 2026-12-01]

## 사용 중단 경과
- 2026-08-14 사용자는 8/16부터 One Clestra 사용자 접근을 막기로 하고 gumi 포트 설정 변경으로 차단을 요청했다. [source: session-one-clestra | as-of: 2026-08-14]
- 2026-08-17 사용자는 매일 gumi Oracle DB에서 eClestra로 데이터를 옮기던 cron job의 중단을 요청했다. [source: session-one-clestra | as-of: 2026-08-17]
- 11-30 JSONL 사본 기준 8/16 이후 값이 있는 타임스탬프 칼럼은 없다(타임스탬프 없는 변경은 확인 불가). [source: session-one-clestra | as-of: 2026-11-30]
- 2026-12-01 14:28 KST 무렵 Oracle DB를 `shutdown immediate`로 내리고 OracleServiceCH를 수동 시작으로 바꿨다(콜드 백업). [source: session-one-clestra | as-of: 2026-12-01]

## 변경 이력 (repo-git-log-part2)
- 2026-11-27 One Clestra SO는 원본 보관본으로 복사·새로 만들기가 막혔고, Oracle 일일 동기화(daily_oracle_sync)는 멈춰 있다(3bf009de 기준) [source: repo-git-log-part2 | as-of: 2026-11-27]
- 5e52238b: 읽기 전용 웹 미러([[oc-mirror]])는 2026-12-01부터 꺼졌고 2026-12-14 nginx 경로까지 제거됐다 [source: repo-git-log-part2 | as-of: 2026-12-14]

## 백업·사본
- 2026-11-30 JSONL 사본: 193개 표 1,382,954행 + 사전 뷰 20개 + PL/SQL 소스, 파일 214개 122MB, `backup.py`로 만들고 `verify.py`로 검증(`bad: []`). eClestra 서버 `oc_audit/oracle_backup/20261130/`(폴더 700, 파일 600). [source: session-one-clestra | as-of: 2026-11-30]
- 2026-12-01 콜드 백업(파일 27개)은 [[gumi-server]] 노드에, S3 보관은 [[aws-s3]] 노드에 정리. [source: session-one-clestra | as-of: 2026-12-01]
- JSONL 사본의 행은 dict가 아니라 머리 줄 뒤에 리스트로 저장돼 있어 비교 스크립트는 그 형식으로 읽어야 한다. [source: session-one-clestra | as-of: 2026-12-02]
- 첨부 기대 목록 `expected_attachments_20261201.tsv`: 7,116행(SM_FILE_INFO 6,982 + CR_LIBRARY 134), 칼럼 source, file_id, seq, folder, server_name; 소문자 (folder, name)로 대조한다. [source: session-one-clestra | as-of: 2026-12-01]

## 미러와 감사 도구
- 읽기 전용 웹 미러 [[oc-mirror]]는 2026-12-14 정리됐고 P0 패치는 필요 없어졌다. [source: session-one-clestra | as-of: 2026-12-14]
- `oc_audit`(감사·백업 검사·S3 도구)와 `oc_forms`(디컴파일 화면 자료)는 CSO 이관·S3 보관용으로 남겼다([[one-clestra-migration]]); `oracle_backup/backup.py`를 다시 돌리려면 oracledb가 든 venv를 새로 만들어야 한다. [source: session-one-clestra | as-of: 2026-12-14]
- 첨부 검토 목록: `oc_audit/work/so_scan/`의 so_scan_review_20261127.xlsx(1,007행), so_scan_name_review_20261127.xlsx, so_scan_new_projects_20261127.xlsx. [source: session-one-clestra | as-of: 2026-11-27]
