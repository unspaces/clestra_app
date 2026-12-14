# One Clestra 레거시 이관 (Oracle CRM/ERP → eClestra)

> **요약** One Clestra는 2020 ~ 2026-06에 7개 회사가 쓰던 레거시 CRM/ERP(Windows 클라이언트 + WCF, Oracle DB)이다. 2026-08-16에 사용자 접속을 막고 08-17에 매일 이관(cron)을 멈췄다.
> **Oracle 원본은 절대 수정하지 않고 보존**한다(구미 서버 콜드 백업 + S3 아카이브). eClestra에서는 One Clestra SO, OC Hardware Spec, SO Scan, SO Archive Index로 조회한다.
> 목표는 "One Clestra SO를 Clestra Sales Order와 같은 형태로 쓰는 것"이다. 읽기 전용 웹 미러(oc-mirror)는 2026-12-14에 폐기했다.

## One Clestra는 무엇이었나

| 항목 | 내용 |
|---|---|
| 사용 기간 | 2020 ~ 2026-06 |
| 사용 회사 | China, Korea, Singapore, HK, Japan(K.K.), Taicang, India |
| 구조 | Windows 클라이언트 + WCF, Oracle 11.2.0.4, DB "CH", 스키마 `CH_CRM` / `CH_MES` |
| 서버 | gumi — 구미 공장의 Windows 서버(Tailscale로 접속). GPU가 없어 로컬 LLM 용도로는 쓸 수 없음 |
| 화면 표기 | 하단 `CH_CRM_MNG[PROD]`, `V.1.0.0.0`, "Clestra Hauserman Limited., Co" |
| 레거시 메뉴 | Master Data, Project, NCR, Quotation, PCS, Design Request, Sales Order, Libary |
| 데이터 규모 | JSONL 사본 193 테이블, 1.38M행. 신·구 시스템 합쳐 과거 오더 약 21,000건 검색 가능(2026-09 기준) |

- One Clestra 번호(Job ID 등)는 eClestra에서도 이어진다. 진행 중 프로젝트는 이미 eClestra에 등록돼 있으므로 Project 목록 필터로 찾는다(위키 `job-id`).
- 담당 세션: "One Clestra"(세션 목록 표기 "#2 One Clestra"). SO Scan(One Clestra 모듈)을 소유한다.

## eClestra 안의 One Clestra 결과물

| doctype / 화면 | 내용 | 규모·비고 |
|---|---|---|
| One Clestra SO | 레거시 수주서 사본. 이름 `SOR` + 연월 + 순번(예 `SOR202607-0040`) | 복사 불가. 회사별 필터. CSO 목록은 레거시 주문을 기본으로 숨김. Project Connections에는 표시 안 함 |
| One Clestra Signature | 레거시 서명 정보 | 2026-12-03부터 Custom DocPerm |
| OC Hardware Spec | OC SO의 하드웨어 행으로 만든 사양 문서. 이름 `OCHW-#####` | 2026-12-07 생성. 11,045행 → 5,377건 |
| SO Scan | NAS에 스캔된 과거 SO PDF를 Project와 매칭해 보여 줌 | 약 19,200건. Clestra Korea 직원 전용 |
| SO Archive Index | SO 번호 색인(`/app/so-archive-index/view/list`) | `job_id`·`mpr`·`contract_no`를 Data로 저장 |
| Workspace "One Clestra" | One Clestra SO·SO Scan 바로가기 | SO Scan 바로가기는 Selling 워크스페이스에도 있음(`daf37198`) |

### One Clestra SO 필드

| 영역 | 필드 |
|---|---|
| 헤더 | `job_id`, `contract_no`, `sub_no`, `serial_no`, `revision_no`, `crt_tmk`(작성 시각), `company` |
| 품목 `items_main` | `item_kinds` PANEL / DOOR / PS / SC, 색상 포함 |
| 구역 | `zones` |

- 예: Netflix Seoul(`PROJ-1K0-02373-000-001`)의 선제작 1차 시트 = One Clestra SO `SOR202607-0040`(엑셀 23/23행 재현). 이 Job에는 CSO 7건(승인 5, 취소 2), One Clestra SO 4건, SO Scan이 함께 있다. 다른 레거시 SO 예: `SOR202608-0051`, `SOR202604-0057`, `SOR202605-0150`.

### OC Hardware Spec 회사별 건수

| 회사 | 건수 |
|---|---|
| China | 2,075 |
| Korea | 1,729 |
| Singapore | 799 |
| HK | 437 |
| Japan | 337 |

- company별로 권한이 분리되고, KC Auditor는 export할 수 없다.
- Clea 허용 doctype 목록(allowlist)에 OC SO와 OC Hardware Spec이 들어 있다(2026-12-08).
- Project 대시보드 Connections의 Specs 그룹에 Door Hardware Spec과 함께 표시된다.

### Project에 남은 레거시 정보

| 필드 | 내용 |
|---|---|
| `oc_project_name` | Oracle(OC) 원래 프로젝트 이름. 3,955건 채움 |
| `project_year` | `oc_proj_no`가 `PRJYYYYMM-NNNN`이면 그 YYYY, 아니면 생성 연도. 4,352건 채움(SO Scan 기반 590건은 비어 있음) |
| Project Group `from_oracle_migration` | Oracle 이관 그룹 표시. 켜져 있으면 Job ID prefix·중복 검사를 생략 |

- 자세한 Project 구조는 [Project · Project Group · Job ID](#project).

## 레거시 번호 체계

| 번호 | 형식 | 예 |
|---|---|---|
| 프로젝트 Reg Number | `PRJYYYYMM-NNNN` | `PRJ202607-0053` |
| 레거시 Order No | `MPR Code.Job ID.Contract No.Sub No.Serial No-Revision` | `3K0.01985.003.001.01184-00 (CHKORGUMI)` |
| 프로젝트 목록 Job ID 열 | MPR + Job ID + Contract No를 붙인 11자리 | `3K001985003` |
| One Clestra SO(eClestra 사본) | `SOR` + 연월 + 순번 | `SOR202607-0040` |
| eClestra CSO | `SO-{mpr}-{job}-{contract}-{sub}-{serial}-{rev}` | `SO-3J0-00149-121-001-12067-01` |

- Order No 괄호 안의 `CHKORGUMI`는 회사·공장 표기로 보인다(확인 필요).
- eClestra 코드 체계 전체는 [코드·ID 체계](#codes).

### MPR 2번째 자리 = 공장 문자

| 문자 | 레거시 SO 화면 "Reference of MPR Code" | eClestra 해석 |
|---|---|---|
| K | Gumi | 구미(KR) |
| J | Japan | JP |
| V | Taicang | 태창(CN) |
| W | Hongkong | HK |
| G | Singapore | SG |
| F | USA | France — 두 출처가 다름(확인 필요) |
| P | (목록에 없음) | Pune(IN) |

- 첫 자리 관찰(레거시 프로젝트 목록 50건): `1K0`·`1P0`은 NEW - Partition, `3K0`은 대부분 AS - Partition / AS - Interior, `7K0`은 AS - Clean Room·AS - Partition(제천 제약 공장 건). eClestra 정의는 1 Partition-New, 2 Ceiling, 3 AS, 6 WC, 7 Dealer이다([코드·ID 체계](#codes)).

### 레거시 상태·구분 값

| 구분 | 값 |
|---|---|
| Status | `Win - Contract`(STATUS_ID WIN), `Running - Quotation` / `Running - Proposal` / `Running - Meeting`(RUNNING), `Sales Lead - Sales Lead` |
| New/AS | `NEW - Partition`, `AS - Partition`, `AS - Interior`, `AS - Clean Room` |
| Deal Type | Interior, End User, Dealer, General Contractor, Architectural Firm, PM, Others |
| SO 유형 | Sales Order / 설계요청 / Pre Sales Order |

## 레거시 화면 구조 (2026-07-30 캡처 사본)

레거시 화면을 HTML로 옮긴 사본(A13·A14)이 있다. 예시 데이터는 DOW CHEMICAL 건(Reg Number `PRJ202607-0053`)이다. eClestra Project / CSO / Project Group 설계 때 레거시 필드를 대조하는 참고 자료로 보인다(목적은 본문에 없음, 확인 필요).

### Project 화면

| 영역 | 필드 |
|---|---|
| 탭 | PROJECT LIST / PROJECT / PROJ INFO / CUSTOMER |
| 검색 조건 | Intake Date, Country, Client Type, Industry, New/AS, Project |
| 목록 열 | Top Display Flag, Reg Number, Date of Receipt, Sales, Job ID, Project Name, City, Contract Date, Channel, New/AS, Chance(%), Product, Q'ty(LM), Q'ty(SQM), Amount, Currency, AMOUNT_LOC_CURC, Margin, Status, STATUS_ID, Construction Date, Install Complete Date, Client Name, Contact Flag, Deal Type, Final Decision Maker, Remarks, Employee No |
| Project Information | Reg Number, Project Name(+English), Building, Contract/Completion/Construction Date, Contact Point, Industry, Country, City, Site Address, ZIP Code, New/AS, Date of Receipt, Expected order date, Chance(%), Status, Status Remarks, Channel, End User, Final Decision Maker, Environmental Certificate, Certificate Remarks, Remarks, Exposure Yes/No, Related Project, Display settings |
| Shipping Information | Consignee, Country, City, Address(Street), ZIP Code, Contact Point, Phone No, Mail Account, Incoterms, Requested EXW Date, Shipping Type, Remarks, Global Flag |
| 담당 | Sales, Main/Sub PM, Main/Sub Design, Main/Sub ID, CH Information |
| Client Info | Main + Sub 1~6: CLIENT_CD, Type, Client Name, Address, Title, Position, First/Last Name, Phone, Mobile, Mail Account |
| 수량 | Expected Qty / Quotation Qty / Contract Qty |

| 팝업 ID | 내용 |
|---|---|
| `PR0110P01` | ACHIEVEMENT(목표·달성률, 통화 일괄 변경) |
| `PR0120P02`, `CR0110P07` | JOB ID(Contract No, Job ID, MPR Code) |
| `PR0120P04` | Qty(Qty, Date, Quotation Date) |
| `PR0120P05` / `CR0110P04` | Client / Client Info |
| `PR0120P07` | Project |
| `CR0110P05` | Quotation Date, Confirm, Complete |
| `PR0120P01`, `CR0110P03` | (내용 미기록) |

### Sales Order 화면

| 탭·영역 | 필드 |
|---|---|
| 탭 | COVER PAGE / INFORMATION / ITEMS / COMPUTATION / REPORT / LIST |
| Cover Page | Project Manager, Sales, Factory, Work Scope, Shipping Type, Incoterms, MPR Code, Job ID, Contract No, Sub No, Revision, Serial No, Division, Cancel, SO Flag, Site(Address/Country/Building/City/Zip), Company, Remarks, 담당자 Name, Currency Factory, Division Currency, Ex. Rate, Con. Amount, Expected Q'ty, Currency Hedging, Point Val., On-site Date, Ex-Work Date, NCR No, Project No, Local proj. no. |
| Design Request 영역 | Drawing Type, Type, Due date, Status |
| Information(Site Info) | Blind, Profile length, Lifting Type, Floor finish, Lifting, Trucking Type, Wall Joint, Installation, Total QTY, CL/CH, Base, F/strip, Postcap, Rail Fixing Plate for P81, Main glass type, Touch Up Paint(0.5L/1L), Paint Color |
| Items(Zone List) | System, L/M, M2, Floor, ZONE_ID, Zone No, CH/UH, PH, Finish Type, Color, Ceiling Channel Type, Visible CL.CH. Height, Base Type, Visible Base Height, Glass Thk 1st/2nd, CRH, TRH, Note, `ALL_*_FLAG`(일괄 적용), `*_KEY_IN` |
| Panels 팝업 `SO0240P02` | 탭 Input / Panel / Door / Price Study / Sub Contract. Glass·Panel·Color Info, HARDWARE(Dummy for Pair, Lock, Key Cylinder, Master Key, Electric St/Mo, Hinge, Auto Drop-seal, Door closer, Mortise, Lockset Height, Handle, Flush Bolt, AL.extend strip, Door Glass THK), Keeper/Hinge Code, Active·Inactive Leaf(Fix Size / Equal Size), Transom / Frame / Leaf / Under-cut / Ceiling Visible / CRH / TRH, Hardware Code, Unit Price |
| Computation | H/W Code, Description, Cost, Cost Division, Factory Discount (%), Sale Price, Sale Price Division |
| Report | VP, Currency(FAC/DIV), Ex. Rate, 원가 합계, 서명란 FAC / Order 각각 Done By / Reviewed By / Approved By |
| List | Order List(Special Item, New, Edit, Copy and Revision, Cancel, Renumbering, Delete), Status(Refresh, View, Accept, Cancel), Request List |

- 용어: VP / Point Val.은 원가 포인트 값(eClestra VP Management와 같은 개념). CH/UH = 천장고/언더헤드, PH = 판넬 높이, CRH·TRH는 트랜섬 관련 높이로 보임(확인 필요).
- 주요 팝업: NCR List `SO0220P01`, MPR CODE `SO0220P02`(Client Management No., Country Code, Local Currency, MPR Code), S/O List `SO0220P03`, Zone Information `SO0230P01`, Calculation/Image/Formula `BM0210P02`, Zone `SO0240P01`, View V.P `SO0240P03`, Register Special Item `SO0240P08`, Zone copy `SO0240P10`, Change unit price `SO0240P11`, Copy Panel `SO0240P12`, Copy Element `SO0240P13`, Elements `SO0240P16`, Copy Sales Order `SO0210P01`(From/To, TO_PLANT), Renumbering `SO0210P03`(Job ID/Contract No/Sub No/Serial No/Revision 변경), Special Item `SO0210P04`, Accept `SO0210P07`(Process Type).

### 레거시 원가 코드 (Computation)

| 그룹 | 코드 | 설명 |
|---|---|---|
| A | AA10 / AA11 / AA60 | Fab / Plus Values / Total points |
| B | AB10 | Transport (Local trucking) |
| C | AC20, AC32, AC44, AC45, AC46, AC47 | Installation, Handling, Cleaning, Travelling Fees, Travelling time, Living allowances |
| D | AD01 ~ AD10, 각각 `_D`(by DIV.) / `_G`(by Factory) | Locks, Door closer, Auto drop seal, Sliding hardware, Glazing, Blind, Blind ACC'Y, Fabric or Film, Partition Accessories, ETC |

- Report 합계: G-Total Cost = 2(할인 후 Fab, AA10) + 3(Plus Values, AA11) + 4(Transport, AB10) + 5(Sub Cost, Group D).
- 예(DOW CHEMICAL, 노후 레버핸들 15개 교체): AA10 Fab 403,157 + AD01_D Locks 603,750 = 1,006,907 KRW, VP 304, 공장 Gumi, Ex-Work 2026-08-28, On-site 2026-08-29.
- eClestra 비용 코드와 같은 "AAnn" 체계지만 뜻이 다른 코드가 있다(예: 레거시 AC20 Installation ↔ eClestra AB20 시공) — 대조 필요(확인 필요). eClestra 쪽은 [견적·Quotation Master·PCS](#quotation).

### 레거시 업무 흐름 (화면 구성에서 추정)

1. Project 등록(Reg Number 부여) → Sales Lead → Running(Meeting/Proposal/Quotation) → Win - Contract.
2. JOB ID 팝업에서 MPR Code·Job ID·Contract No를 부여한다.
3. Sales Order(또는 설계요청 / Pre Sales Order) 작성: Cover Page → Information → Items(Zone → Panels/Elements) → Computation → Report.
4. List에서 Accept / Copy and Revision / Renumbering / Cancel.

## 이관 경과

1. 2026-06-10 — One Clestra → eClestra Project 이관. "-001" 쌍둥이 Project 99쌍이 생겼다(병합 미결).
2. 2026-07-31 — 읽기 전용 웹 미러(oc-mirror) 구축.
3. 2026-08-16 — 포트를 바꿔 One Clestra 사용자 접속 차단. 2026-08-17 — Oracle → eClestra 매일 cron 이관 중단.
4. 2026-11-12 ~ 11-27 — SO Scan 기반 신규 Project 590건 생성(customer `UNKNOWN MIGRATED`, 계약번호·연도 비움, MPR은 PDF에서 판독).
5. 2026-11-27 ~ 12-01 — SO Scan 구축.
6. 2026-12-01 — 미러 중지. 2026-12-02 — gumi 보존 계획 확정, S3 보관 승인.
7. 2026-12-07 — OC Hardware Spec 생성(Project 세션).
8. 2026-12-14 — 미러 폐기.

## 이관 원칙: Oracle은 고치지 않고, CSO처럼 쓴다

- 세용님 의도(2026-11-27): "Oracle DB를 수정할 생각은 없어요. 고유 데이터로 보존돼야 해요. One Clestra SO 정보를 Clestra Sales Order와 같은 동일한 형태로 사용할 수 있길 바라는 거에요." — Project에서 SO에 쓰인 하드웨어·제품 정보를 쉽게 찾는 것이 목적이다.
- `mpr` + `job_id` + `contract_no`가 다르면 병합하지 않는다. `job_id`가 같으면 Project Group으로 묶는다.
- gumi(Oracle 서버)에는 접속하지 않는다. 로컬 사본을 먼저 쓴다. `OracleServiceCH`는 DEMAND_START이며, gumi 작업은 사용자만 한다.
- 첨부 파일 이름은 `FILE_ID+SEQ.ext`이다. 매칭 순서: 정확히 일치 → 확장자 없이 → `FILE_ID+SEQ` 규칙.

### One Clestra SO → CSO 이관 계획 (보드 37 / Sales Order 49, 승인 대기)

1. 중복 주문 19건은 제외한다.
2. 2022-04 이전 주문은 스캔 기반 CSO로 만든다. 헤더는 파일·폴더 이름에서만 가져온다.
3. 애매한 PDF 1,007개는 검토 목록으로 보낸다.
4. 삭제된 주문 3건(`SOR202607-0070`, `SOR202608-0029`, `SOR202608-0030`)은 제외를 권고했다.
5. 연결되지 않은 BQ·유리 발주·요청 파일은 그대로 두고, 사용자가 Project를 직접 고른다.

### CSO와 OC SO를 함께 읽을 때 (Clea `project_specs` 규칙, 2026-12-08)

- `docstatus < 2`인 SO만, revision은 가장 높은 것만 쓴다.
- 같은 (job, contract, sub, serial)이면 CSO를 OC SO보다 우선한다.
- 색상은 행 color, 제품은 `item_type` + `product_type`. 상세는 [Clea·AI](#clea-ai).
- 한국 색상 상위 20(2020~2026, 527 프로젝트, 주문 2,777건 = One Clestra 2,648 + CSO 129)을 이 방식으로 뽑았다. 1위 TR-K(74 프로젝트), 7099(69), 9104(51), 9906(47), C9104(31). "C" 접두 색상코드의 의미는 확인 필요.

## SO Scan은 Korea 직원 전용이다

### 동기화

| 항목 | 값 |
|---|---|
| 원본 | NAS 공유 "Clestra Korea"의 `01. SO Scan` 폴더만(2026-12-14 전수 조사 19,623 파일, 대부분 PDF). 설계 폴더 `03. dwg(backup CD)`는 대상 아님 |
| 문서 수 | 19,211(2026-12-04 모듈 조사) / PDF 19,232(One Clestra 세션 기록) |
| 접속 | DSM FileStation API, 읽기 전용 NAS 계정. Project Photo의 `nas.py` 로그인(`open_original`, `_login`, `call`)을 공유 |
| 일정 | 매일 04:00 KST, nightly = `sync()` + `read_issued_dates()` |
| 큐 | `enqueue_sync`: queue long, timeout 4500, job_id `so_scan_sync`, deduplicate |
| 매칭 규칙 | Project Only / Sub No / Project Name 등. 동점 처리 수정 `af96d765`(sorted(cands)) |
| 미리보기 | 폼 안 iframe/img. 20MB가 넘으면 버튼으로 연다(`5754f148`). NAS 썸네일은 pdf·dwg·xlsx에 404 |

- 로그에서 "Job OK"보다 먼저 `{'files':...}` 요약 줄이 찍혀야 NAS에 실제로 닿은 것이다.
- `nas.py` 시그니처를 바꾸려면 Photo 세션이 One Clestra 세션에 먼저 알린다([프로젝트 사진](#project-photo)).

### 접근 제어 3종 세트

1. hooks의 `permission_query_conditions` / `has_permission`.
2. `_is_korea`: User.company = Clestra Korea이고 Company User Permission도 Korea여야 한다. Administrator는 예외.
3. SO Scan의 `company` 필드 `ignore_user_permissions=1`.

- 하나만 되돌려도 모든 파일이 노출될 수 있다. `so_scan.py`, `so_scan.json`, `hooks.py`는 함께 커밋한다. SO Scan 권한 hooks는 HUP 전 점검하는 필수 hook 목록에 있다.
- Clea는 `_is_korea` 예외가 아니다. Clea로 조회하면 0건이며, Clea에 Company User Permission을 주면 안 된다. 매일 새벽 동기화에는 영향이 없다.
- KC 감사인 2명은 Korea Company User Permission이 없어 0건으로 보인다.
- Frappe Connections 건수는 권한 hook을 무시하므로, Project 대시보드의 SO Scan 건수가 다른 디비전에도 보인다(보드 82 미결).
- 권한 전반은 [계정·권한·HR](#permissions).

## SO Archive Index

- 목록: `/app/so-archive-index/view/list`(위키 `sales-order-archive`, 4개 언어).
- `job_id`·`mpr`·`contract_no`를 Data로 저장해서 Project 쪽이 바뀌어도 자동 갱신되지 않는다.
- Change Contract No 버튼은 Draft CSO rename과 함께 SO Archive Index의 `mpr`/`contract_no`를 갱신한다. Job ID 변경 때는 갱신되지 않으므로 별도 처리가 필요하다([Project · Project Group · Job ID](#project)).
- 예: `PROJ-3J0-00149-122-001` → `-121-001` 정정 때 SO Archive Index 2026-12067의 계약번호를 121로 맞췄다(2026-12-03).

## 보존: gumi 콜드 백업 + S3

| 대상 | 규모 | 위치 |
|---|---|---|
| Oracle 콜드 백업 | 27파일, 10.4GB | gumi `D:\oracle_backup_20261201` |
| 첨부 `CRM_File` | 6,975파일, 14.7GB. DB 기록 6,982건 중 6,808건에 파일 있음 | gumi `E:\CRM_File` |
| JSONL 사본 | 193 테이블, 1.38M행, 122MB | eClestra 서버 |
| S3 아카이브 | 위 세 가지 | 버킷 `clestra-oneclestra-archive`, 서울 리전, GLACIER_IR, 약 $0.13/월 |

- 2026-12-02 세용님 지시로 gumi 사용 계획 주제(보드 38)를 닫고 S3 보관을 승인했다.
- **S3 사본을 해시로 검증할 때까지 gumi 포맷은 금지**한다.
- 2026-12-14 기준 S3 버킷이 아직 없다(사용자의 AWS 콘솔 작업 — 버킷 생성 + 정책 — 대기, 조회 시 404).

## 미러(oc-mirror) 폐기

| 날짜 | 내용 |
|---|---|
| 2026-07-31 | One Clestra 데이터를 읽기 전용으로 보여 주는 FastAPI 웹(`eclestra.com/oneclestra/`) 구축 |
| 2026-12-01 | 중지. P0 보안 패치를 적용하지 않았고, 2026-11-19 이후 로그인이 없었다 |
| 2026-12-14 | 폐기. 폴더 삭제, 백업 tar를 `/home/frappe/backup-local/oc-mirror-retired-20261214/`에 보관, nginx 블록 제거(`5e52238b`) |

- 남은 일: 사용자가 서버 tmux hub 창에서 sudo 2줄을 실행해야 한다(sudo 작업 원칙은 [서버·배포 운영](#server-ops)).

## 결정 이력

- 2026-06-10 — One Clestra → eClestra Project 이관 실행 — 쌍둥이 Project 99쌍 발생, 병합은 보류
- 2026-07-31 — oc-mirror(읽기 전용 웹) 구축 — 레거시 데이터 조회용
- 2026-08-16 — 포트 변경으로 One Clestra 사용자 접속 차단 — eClestra 전환
- 2026-08-17 — Oracle → eClestra 매일 cron 이관 중단 — eClestra가 원본이 됨
- 2026-11-27 — One Clestra SO를 CSO와 같은 형태로 쓰고 Oracle은 수정하지 않음, `job_id`가 같으면 Project Group으로 묶음 — 세용님 의도
- 2026-11-27 ~ 12-01 — SO Scan을 Korea 직원 전용으로 구축, hooks + `_is_korea` + `ignore_user_permissions`를 한 세트로 커밋 — 다른 회사 파일 노출 방지
- 2026-11-12 ~ 11-27 — SO Scan 기반 신규 Project 590건 생성 — SO Scan 문서를 Project에 연결
- 2026-12-01 — oc-mirror 중지 — P0 패치 없음, 11-19 이후 로그인 없음
- 2026-12-02 — gumi 보존 계획 확정, S3 보관 승인(Oracle 백업 + CRM_File + JSON 사본) — 세용님 지시, S3 검증 전까지 gumi 포맷 금지
- 2026-12-07 — OC Hardware Spec 5,377건 생성, company별 권한 분리 — Project에서 레거시 하드웨어 사양 조회
- 2026-12-08 — Clea `project_specs`: 같은 키면 CSO 우선, OC SO·OC Hardware Spec을 allowlist에 추가 — Clea가 프로젝트 사양을 정확히 답하도록
- 2026-12-14 — oc-mirror 폐기(`5e52238b`) — 사용 중단된 레거시 웹 제거

## 미결 사항

- [ ] 2026-06-10 — "-001" 쌍둥이 Project 99쌍 병합 여부 — 미결
- [ ] 2026-12 — One Clestra SO → CSO 이관 계획 승인 — 대기 (보드 #Sales Order 49 / #One Clestra 37)
- [ ] 2026-12-02 — S3 아카이브 버킷 생성(사용자 AWS 콘솔 작업) — 대기, 2026-12-14에도 404 (보드 #One Clestra 38)
- [ ] 2026-12-14 — 미러 정리 마지막 단계: 사용자가 sudo 2줄 실행 — 대기 (보드 #One Clestra)
- [ ] 2026-12-01 — 첨부 대조: 자료실 파일 134개의 위치 불명(DB 6,982건 중 6,808건만 파일 확인) — 확인 필요
- [ ] 2026-11-27 — SO Scan NAS 동기화 장애 원인 불명(2026-12-05·06은 정상) — 미해결
- [ ] 2026-12-03 — KC 감사인에게 Korea Company User Permission을 줄지(주면 SO Scan 전부 노출) — 사용자 결정 대기
- [ ] 2026-12 — SO Scan Connections 건수를 다른 디비전에 숨길지 — 미결 (보드 #Sales Order 82)
- [ ] 2026-12-04 — SO Scan을 Korea 전체 열람으로 할 때 다른 나라 파일의 쓰기 범위 — 미결 (보드 #topic 63)
- [ ] 2026-12 — SO Scan 신규 Project: 보류 Job 01745/02152/10839 이름, MPR 공란 20건(중국 4건은 1V1~1V6 필요, 01567 USA는 `3U0` 등록 필요), 590건 `project_year`를 SO Scan 발행일로 채울지 — 사용자 대기 (보드 #topic 53, #topic 77)
- [ ] 2026-07-31 — MPR 문자 F의 뜻(레거시 화면 USA vs eClestra France)과 `CHKORGUMI` 표기 의미 — 확인 필요

## 관련 페이지

- [Project · Project Group · Job ID](#project) — Job ID 연속성, Change Contract No, `from_oracle_migration`
- [Clestra Sales Order](#sales-order) — CSO 구조, 레거시 주문 숨김
- [코드·ID 체계](#codes) — MPR·Job ID·SO 번호
- [견적·Quotation Master·PCS](#quotation) — eClestra 비용 코드
- [프로젝트 사진](#project-photo) — 공용 NAS 연동 `nas.py`
- [계정·권한·HR](#permissions) — SO Scan·KC Auditor 권한
- [Clea·AI](#clea-ai) · [서버·배포 운영](#server-ops) · [데이터 모델](#data-model)
- [결정 로그](#decisions) · [미결 사항](#open-issues)

## 출처

- 아티팩트 A13 "ONE CLESTRA — Sales Order" — https://claude.ai/artifact/HmPdGr9YA2VP7wSDBfpLyV — 2026-07-31(화면 캡처 2026-07-30)
- 아티팩트 A14 "ONE CLESTRA — Project" — https://claude.ai/artifact/DqDfuJbuPYzTE3Ez2BoiQF — 2026-07-31(화면 캡처 2026-07-30)
- 아티팩트 A2 "이번 주 세션 보드별 정하실 주제" — https://claude.ai/artifact/EfQY1qHnYkkKyPp1PYMMnd — 2026-12-14
- 아티팩트 A6 "AI at Clestra — EXCOM" — https://claude.ai/artifact/HCnzNNVkhUXvEjGgc84exZ — 2026-11-17(과거 오더 건수, gumi 서버 GPU)
- 세션 "One Clestra" — 2026-08-21 ~ 2026-12-14(직접 열람 2026-12-01 ~ 12-14, 이전은 요약)
- 세션 "Project & Project Group" — 2026-11-12 ~ 2026-12-14(직접 열람 2026-11-27 ~)
- 세션 "Sales Order" — 2026-08-25 ~ 2026-12-14
- 세션 "Photo" — 2026-11-26 ~ 2026-12-14 · 세션 "Wiki" — 2026-07-30 ~ 2026-12-14
- 세션 "eClestra Main" — 2026-12-03 ~ 2026-12-14
- 세션 "Drawings management" — 2026-11-23 ~ 2026-12-14, 세션 "Netflix Seoul 프로젝트 파일 검증" — 2026-12-14(NAS 폴더 전수 조사, 선제작 엑셀 ↔ One Clestra SO 대조)
