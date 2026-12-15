---
name: artifact-one-clestra-project
description: claude.ai 아티팩트 "ONE CLESTRA — Project". 레거시 One Clestra CRM의 Project 목록·상세 화면을 그대로 옮긴 화면 캡처(2026-07-31); Project 화면 필드·팝업·상태 값의 기준 자료
aliases: ["ONE CLESTRA — Project", "One Clestra Project 화면", "ONE CLESTRA Project screen"]
metadata:
  type: document
---
## Current picture
- 레거시 [[one-clestra]] CRM(WinForms) Project 화면을 텍스트로 옮긴 아티팩트이며, 마지막 수정 2026-07-31, 화면 시각 2026-07-30 10:43이다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Reg Number 형식은 `PRJ<YYYYMM>-<NNNN>`이다(예: PRJ202607-0055) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Job ID는 MPR 3자리 + job 5자리 + 계약번호 3자리의 11자리다(예: 3K001985003)([[code-job-id]], [[code-mpr]]) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Order 표기는 `<MPR>.<job>.<contract>.<sub>.<serial>-<rev>`에 공장 코드를 괄호로 붙인다(예: `3K0.01985.003.001.01184-00 (CHKORGUMI)`)([[code-project-number]]) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Status는 "단계 - 세부" 형식이다(Win - Contract, Running - Quotation/Meeting/Proposal, Sales Lead - Sales Lead) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Job ID 앞 3자리와 New/AS의 대응: NEW - Partition은 1K0·1P0(계약번호 자리 000)과 3K0 1건, AS는 3K0, Dealer(CH SPACE) 건은 7K0이다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 목록의 Product, 수량(LM·SQM), Amount, Currency, Margin 열은 표시된 행 모두 비어 있다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 상세의 고객 슬롯은 Main + Sub 1~6이고, 슬롯마다 "Sales Order / 설계요청 / Pre Sales Order" 중 어느 문서에 쓸지 고른다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 콤보 칸에는 이름형 코드(`CONTRACT`)와 무작위형 10자 코드가 섞여 있고, 고르지 않은 칸은 `NONE`, 빈 날짜는 `00010101`이다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 같은 시기 Sales Order 화면 캡처는 [[artifact-one-clestra-sales-order]], 브라우저용 읽기 전용 화면은 [[oc-mirror]]다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31] [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 다른 절: 문서 정보, 메뉴 구조, Project List (목록), Project 상세 (PROJECT / PROJ INFO), 팝업 화면 코드 [source: artifact-one-clestra-project | as-of: 2026-07-31]

## 문서 정보
- 레거시 [[one-clestra]] CRM(WinForms)의 "Project > Project List" 화면을 텍스트로 옮긴 아티팩트이며, 마지막 수정일은 2026-07-31, 화면 시각은 2026-07-30 10:43이다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 화면 바닥글: 버전 V.1.0.0.0, 회사 "Clestra Hauserman Limited., Co"([[clestra]]), 운영(PROD) 접속, 사용자 표시 엄세용([[seyong]]); 버튼 Log Out, Change Password, Screenshot [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 바닥글의 접속 대상 표시는 `CH_CRM_MNG[PROD]`이고, 창 머리에 "메뉴 숨기기"와 "화면 리스트" 단추가 있다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 같은 날(2026-07-31) 만든 브라우저용 읽기 전용 화면 [[oc-mirror]]와 같은 시기의 자료다 [source: artifact-one-clestra-project | as-of: 2026-07-31]

## 메뉴 구조
- 왼쪽 메뉴: Master Data, Project, NCR, Quotation, PCS, Design Request, Sales Order, Libary(원문 철자) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 화면 위에 현재 Project(예: DOW CHEMICAL)와 Order(예: `3K0.01985.003.001.01184-00 (CHKORGUMI)`)가 표시된다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Project 화면의 탭: PROJECT LIST, PROJECT, PROJ INFO, CUSTOMER [source: artifact-one-clestra-project | as-of: 2026-07-31]

## Project List (목록)
- 검색 조건: Intake Date, Country, Client Type, Industry, New/AS, Project [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 목록 열: Top Display Flag, Reg Number, Date of Receipt, Sales, Job ID, Project Name, City, Contract Date, Channel, New/AS, Chance(%), Product, Q'ty(LM), Q'ty(SQM), Amount, Currency, AMOUNT_LOC_CURC, Margin, Status, STATUS_ID, Construction Date, Install Complete Date, Client Name, Contact Flag, Deal Type, Final Decision Maker, Remarks, Employee No [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Reg Number 형식은 `PRJ<YYYYMM>-<NNNN>`이다(예: PRJ202607-0055, PRJ202605-0039) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Job ID([[code-job-id]]) 열은 MPR 3자리 + job 5자리 + 계약번호 3자리를 붙인 11자리다(예: 3K001985003 = 3K0 / 01985 / 003, 1P060018000, 7K001582045). 아직 Job ID가 없는 프로젝트는 빈칸이다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Order 표기는 `<MPR>.<job>.<contract>.<sub>.<serial>-<rev>` 형태에 공장 코드를 괄호로 붙인다(예: `3K0.01985.003.001.01184-00 (CHKORGUMI)`, DOW CHEMICAL의 Job ID 3K001985003과 대응)([[code-project-number]]) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Status 표기는 "단계 - 세부" 형식이다: Win - Contract(STATUS_ID WIN), Running - Quotation / Running - Meeting / Running - Proposal(RUNNING), Sales Lead - Sales Lead(STATUS_ID는 무작위형 코드) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- New/AS 값 예: NEW - Partition, AS - Partition, AS - Interior, AS - Clean Room [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Deal Type 값 예: Interior, Dealer, General Contractor, End User, Architectural Firm, PM, Others [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Channel 값 예: End User. Chance(%) 값 예: 50%, 100% [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Employee No는 한국 사용자는 A로, 인도 사용자는 I로 시작하는 코드다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 목록에서 Product, 수량(LM·SQM), Amount, Currency, Margin 열은 표시된 행 모두 비어 있다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 2026-05-27~2026-07-30 접수분 약 50행이 보이며, Sales 담당으로 Sun Geun KIM, Eun Ju CHO, Jenny Sujin LEE([[jenny-lee]]), Kil Woo KIM, Hyun Bin JUN, Jae Uk KIM, Dae Chun YUN([[dae-chun-yun]]), "India user"가 나온다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 고객 프로젝트 예: SYNOPSYS, DOW CHEMICAL, NAVER, ExxonMobil, SAMSUNG GLOBAL RESEARCH, KRAFTON, 대신증권, Astra Zeneca(INDIA, Mumbai), 휴온스·휴메딕스(충북 제천, Clean Room), 비티젠, AMAZON(AWS), ETRI, 하나은행, JP Morgan, MetLife, 라인게임즈, BLIZZARD, 스타벅스 지원센터 등 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 인도 건(Astra Zeneca Mumbai, PRJ202607-0017)은 Client Name이 "Pune factory"로 되어 있다([[pune-factory]]) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 목록은 열 머리글을 끌어 묶기(group by)를 지원한다("Drag a column header here to group by that column") [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Job ID 앞 3자리(MPR)와 New/AS 값의 대응(Job ID가 있는 36행): NEW - Partition은 1K0 5건·1P0 3건(계약번호 자리 000, 예 1K002370000 MetLife)과 3K0 1건(SAP LABS 3K001897012), AS - Partition/Interior는 3K0 24건, Deal Type Dealer(CH SPACE) 건 3건은 7K0(휴온스·휴메딕스 AS - Clean Room, 비티젠 AS - Partition)이다([[code-mpr]]) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 행별 기타 값 예: Remarks에 층·작업 메모(L8, 28F, "25F Partition dismantling", "5F office N Upgrade"), Contact Flag에 B(BLIZZARD), Final Decision Maker에 End User(CH SPACE 딜러 건)가 들어 있다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 상당수 행은 Construction Date와 Install Complete Date가 접수일(Date of Receipt)과 같은 날로 채워져 있다(예: PRJ202607-0049 NAVER GF 16F 2026-07-27) [source: artifact-one-clestra-project | as-of: 2026-07-31]

## Project 상세 (PROJECT / PROJ INFO)
- 상세 탭: Project Information, Shipping Information, Related Project, Display settings(또는 Exposure Yes/No), CH Information, Client Info [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 수량 블록: Expected Qty, Quotation Qty, Contract Qty를 Main과 Sub 1~6으로 나눠 입력한다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Project Information 필드: Reg Number, Project Name, Project Name (English), Contract Date, Completion Date, Construction Date, Contact Point, Phone No, Mobile, Remarks, Status Remarks, End User, New/AS, Industry, Building, ZIP Code, Country, City, Site Address, Status, Chance(%), Channel, Final Decision Maker, Date of Receipt, Expected order date, Environmental Certificate, Certificate Remarks [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Shipping Information 필드: Consignee, Country, City, Address(Street), ZIP Code, Contact Point, Phone No, Mail Account, Incoterms, Requested EXW Date, Shipping Type, Remarks, Global Flag [source: artifact-one-clestra-project | as-of: 2026-07-31]
- CH Information(Clestra 담당자) 필드: Sales(+Mobile, Mail Account), Main PM, Sub PM, Main Design, Sub Design, Main ID, Sub ID, Top Display Flag [source: artifact-one-clestra-project | as-of: 2026-07-31]
- Client Info는 Main + Sub 1~6 고객 슬롯이며 각 슬롯에 CLIENT_CD, Type, Client Name, Address(Street), Title, Position, First Name, Last Name, Phone No, Mobile, Mail Account가 있다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 각 고객 슬롯에 "Sales Order / 설계요청 / Pre Sales Order" 선택이 있어(설계요청: [[doctype-design-request]] 참조), 그 고객을 어느 문서에 쓸지 정한다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 예: DOW CHEMICAL 프로젝트(PRJ202607-0053, 건물 아이파크타워, SEOUL, Status CONTRACT, 접수 2026-07-29, 시공 2026-08-29, 완료 2026-08-31)의 고객 슬롯은 DF Design(General Contractor)이다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- 상세 화면 콤보 칸에는 이름형 코드(Status `CONTRACT`, `AS_SALES`)와 무작위형 10자 코드(`L32E17ZBN8`, `Q7TD311U0H`)가 함께 보이고, 고르지 않은 칸은 `NONE`, 빈 날짜 칸은 `00010101`로 표시된다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- DOW CHEMICAL 예에서 Main과 Sub 고객 슬롯 여러 개가 같은 DF Design 담당자(직위 대리)로 반복 채워져 있다 [source: artifact-one-clestra-project | as-of: 2026-07-31]

## 팝업 화면 코드
- PR0110P01 ACHIEVEMENT: 기준 통화(Standard currency unit), 일괄 변경(Change Currency Unit, Exchange Rate, Change all currency units), Goal, Achievement rate, Sum [source: artifact-one-clestra-project | as-of: 2026-07-31]
- PR0120P01(목록 팝업), PR0120P02 JOB ID(Contract No, Job ID, MPR Code; Reset/Save), PR0120P04 Qty(Qty, Date, Quotation Date), PR0120P05 Client(Type, Display; Sales Order/설계요청/Pre Sales Order 선택), PR0120P07 Project [source: artifact-one-clestra-project | as-of: 2026-07-31]
- CR0110P03, CR0110P04 Client Info(List, Company name, Type, Select), CR0110P05(Quotation Date, Confirm, Complete, Add; Save/Edit/New), CR0110P07 JOB ID(MPR Code, Job ID, Contract No; Save) [source: artifact-one-clestra-project | as-of: 2026-07-31]
