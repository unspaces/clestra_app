---
name: artifact-one-clestra-sales-order
description: claude.ai 아티팩트 "ONE CLESTRA — Sales Order". 레거시 One Clestra CRM의 Sales Order 화면(Cover Page·Information·Items·Computation·Report·List와 팝업)을 텍스트로 옮긴 화면 캡처(2026-07-31); 옛 SO 화면 필드·원가 그룹·화면 코드의 기준 자료
aliases: ["ONE CLESTRA — Sales Order", "One Clestra Sales Order 화면", "One Clestra SO 화면", "ONE CLESTRA Sales Order screen"]
metadata:
  type: document
---
## Current picture
- 레거시 [[one-clestra]] CRM(WinForms) Sales Order 화면(Cover Page·Information·Items·Computation·Report·List와 팝업)을 텍스트로 옮긴 아티팩트이며, 마지막 수정 2026-07-31이다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- eClestra의 대응 문서는 [[doctype-clestra-sales-order]], 이관 사본은 [[doctype-one-clestra-so]]이다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 문서 종류는 Sales Order / 설계요청 / Pre Sales Order 중에서 고른다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 주문 번호 `3K0.01985.003.001.01184-00 (CHKORGUMI)` = MPR Code · Job ID · Contract No · Sub No · Serial No · Revision, 괄호는 공장 코드다([[code-project-number]]) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- MPR Code 안내: K - Gumi, J - Japan, V - Taicang, W - Hongkong, G - Singapore, F - USA([[code-mpr]]) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- COMPUTATION 원가 그룹: A(AA10 Fab, AA11 Plus Values, AA60 Total points), B(AB10 Transport), C(AC20 Installation 등 시공·출장), D(AD01~AD10 부자재, 각각 `_D` by DIV.·`_G` by Factory) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- REPORT 원가 요약은 1.Fabrication Cost(AA10), 할인(%), 3.Plus Values(AA11), 4.Transport(AB10), 5.Sub Cost(Group D)이고 G-Total Cost는 (2+3+4+5)이다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 서명란은 FAC와 Order 각각 Done By, Reviewed By, Approved By이다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 화면 예시는 DOW CHEMICAL(PRJ202607-0053, 구미 공장, KRW)이며 원가 합계 1,006,907.20 KRW(AA10 403,157.2 + AD01_D 603,750)이다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 다른 절: 문서 정보, 메뉴·탭, 팝업 화면 코드, 주문 번호, INFORMATION 탭 필드, ITEMS 탭 (Zone·Panel), COMPUTATION 탭 (원가 그룹), REPORT 탭, 화면 예시 (DOW CHEMICAL) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]

## 문서 정보
- 레거시 [[one-clestra]] CRM(WinForms)의 "Sales Order > Cover Page" 화면을 텍스트로 옮긴 아티팩트이며, 마지막 수정일 2026-07-31, 화면 시각 2026-07-30 10:43이다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 바닥글: 버전 V.1.0.0.0, "Clestra Hauserman Limited., Co"([[clestra]]), 운영(PROD) 접속, 사용자 표시 엄세용([[seyong]]) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 같은 시기 Project 화면 캡처는 [[artifact-one-clestra-project]]이고, eClestra의 대응 문서는 [[doctype-clestra-sales-order]], 이관 사본은 [[doctype-one-clestra-so]]이다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
## 메뉴·탭
- 왼쪽 메뉴: Master Data, Project, NCR, Quotation, PCS, Design Request, Sales Order, Libary(원문 철자) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Sales Order 탭: COVER PAGE, INFORMATION, ITEMS, COMPUTATION, REPORT, LIST [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 문서 종류 선택: Sales Order / 설계요청 / Pre Sales Order [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Order List 버튼: Special Item, New, Edit, Copy and Revision, Cancel, Renumbering, Delete; Status 버튼: Refresh, View, Accept, Cancel; Request List(설계요청 목록)도 같은 버튼을 가진다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
## 팝업 화면 코드
- NCR List SO0220P01, MPR CODE SO0220P02(Client Management No., Country Code, Local Currency, MPR Code), S/O List SO0220P03, Zone Information SO0230P01(Ceiling Height, Zone Name, Product Type) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- BM0210P02(Calculation, Image, Formula), Zone SO0240P01, Panels SO0240P02, View V.P SO0240P03(Code/Wording, Height, Width, System, Panel Type로 품목 검색), Register Special Item SO0240P08 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Zone copy SO0240P10, Change unit price SO0240P11, Copy Panel SO0240P12, Copy Element SO0240P13, Elements SO0240P16(탭 Option, PS, SC, Panel) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Copy Sales Order SO0210P01(From/To: MPR Code, Job ID, Contract No, Sub No, Serial No, Revision No, Factory, Division, Type, TO_PLANT), Sales order renumbering SO0210P03(Current No → Change No), Special Item SO0210P04(Factory, Search Date), SO0210P05, Accept SO0210P07(Process Type, Sales Order Infomation, Create) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
## 주문 번호
- Order 표기 `3K0.01985.003.001.01184-00 (CHKORGUMI)` = MPR Code 3K0 · Job ID 01985 · Contract No 003 · Sub No 001 · Serial No 01184 · Revision 00, 괄호는 공장 코드([[code-project-number]]) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 화면 안내 "Reference of MPR Code: K - Gumi, J - Japan, V - Taicang, W - Hongkong, G - Singapore, F - USA"([[code-mpr]]) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
## INFORMATION 탭 필드
- 묶음: WORK SCOPE, SALES ORDER NO(S/O Search), SITE, Client, Attachments, Note, QTY AND COST, SCHEDULE, Project([[doctype-project]]), DESIGN REQUEST, ORDER STATUS [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Work scope: Project Manager, Sales, Factory, Work Scope, Shipping Type, Incoterms [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Sales Order No: MPR Code, Job ID, Contract No, Sub No, Revision, Serial No, Division, Factory, Cancel, SO Flag [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Site: Site Address, Country, Building, City, Zip Code; Client: Company, Remarks, Mobile, E-mail, Name [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Qty and cost: Currency Factory, Division Currency, Ex. Rate, Con. Amount, Expected Q'ty, Currency Hedging, Point Val.; Schedule: On-site Date, Ex-Work Date [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Project: NCR No, Contract No, Sub No, Job ID, Serial No, MPR Code, Project No(Local proj. no); Design Request([[doctype-design-request]]): Name, Drawing Type, Type, Due date, Status [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- OTHER_INFO(Site Info): Blind, Profile length, Lifting Type, Floor finish, Lifting, Trucking Type, Wall Joint, Installation, Total QTY; Paint Color 항목 1. CL/CH, 2. Base, 3. F/strip, Postcap, 4. Rail Fixing Plate for P81, 5. Main glass type, 6. Touch Up Paint(0.5L/1L) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
## ITEMS 탭 (Zone·Panel)
- Zone 그리드 열: System, L/M, M2, Floor, ZONE_ID, Zone No, CH/UH, PH, Finish Type, Color, Ceiling Channel Type, Visible CL.CH. Height, Base Type, Visible Base Height, Glass Thk 1st/2nd, CRH, TRH, Note, ALL_*_FLAG, *_KEY_IN 플래그([[doctype-one-clestra-so-zone]]) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Zone 화면 항목: Color, CH/UH, CL/CH Type, BASE Type, Glass Thk 1st/2nd, PH, CRH, TRH, Finish, Ceiling visible H., Base visible H., Panel, JUNCTION, TRANSOM, LEAF, FRAME, LIP SEAL [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Panels 화면 탭: Panel, Door, Price Study, Sub Contract; 정보 묶음 Glass Info., Panel Info., HARDWARE, KEEPER ACCY, HINGE ACCY, Active Leaf / Inactive Leaf, Color Info. [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Door HARDWARE 항목: Dummy for Pair, AL.case for Lock, Key Cylinder, Master Key, Electric St/Mo, Hinge, Auto Drop-seal, Door closer, Etc, Mortise, Lockset Height, Handle, Flush Bolt, AL.extend strip, Door Glass THK; Keeper Code, Hinge Code [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Door 치수 항목: Transom, Frame, Leaf, Fix Size / Equal Size (Width), Leaf Glass (THK), Glass Type, Under-cut, Ceiling Visible, CRH, TRH [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Register Special Item 항목: Image, Height, Width, Hardware Code, Accounting, Wording, Code, Unit, Unit Price, Type, Kinds [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- ITEMS 탭 버튼: Zone List(Copy, Change Unit Price, Glass Height), Special Item, View V.P, Main Elements·Sub Elements 각각 Add/Copy/Delete [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Panels 화면 버튼 View V.P, New, Save, Apply, Add Sub; 입력 항목 Type, System, Floor, CH/UH, CH, PH, Width, V.P, Wording, Q'ty, Unit, Item Group, Color, Ref., Code, Panel Type, Item Note, 1st/2nd Thk, CRH, TRH [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Zone copy(SO0240P10) 화면: Saved Zone Info / Copied Zone, Saved Panels info / Copied Zone's Elements 두 쌍의 그리드(열에 GLASS_THK_1ST/2ND, PANEL_CRH, PANEL_TRH 포함) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
## COMPUTATION 탭 (원가 그룹)
- 열: H/W Code, Description, Cost, Cost Division, Factory Discount (%), Sale Price, Sale Price Division; 합계 Total L/M, Total M2, Total V.P, Point Val. [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Group A: AA10 Fab, AA11 Plus Values, AA60 Total points [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Group B: AB10 Transport (Local trucking) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Group C: AC20 Installation, AC32 Handling, AC44 Cleaning, AC45 Travelling Fees, AC46 Travelling time, AC47 Living allowances [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Group D(20행): AD01 Locks, AD02 Door closer, AD03 Auto drop seal, AD04 Sliding hardware, AD05 Glazing, AD06 Blind, AD07 Blind ACC'Y, AD08 Fabric or Film, AD09 Partition Accessories, AD10 ETC — 각각 `_D`(-by DIV.)와 `_G`(-by Factory) 두 줄 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
## REPORT 탭
- 원가 요약: VP, Currency(FAC/DIV), Ex. Rate, 1.Fabrication Cost (AA10), 할인(%), 3. Plus Values Cost (AA11), 4. Transport Cost (AB10), 5. Sub Cost (Group D), G-Total Cost (2+3+4+5) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 머리 정보: Salesman, CLIENT INFO, PM, FACTORY, W-SCOPE, SHIPPING / INCOTERMS, SITE INFO, EXPECTED DATE(Exwork, On Site) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Zone 표 머리: FL, No., L/M, ㎡, CH/UH, PH, CL/CH(TYPE, V.H), BASE(TYPE, V.H), Fab.Info, COLOR(CL/CH, BASE, PANEL, JUNCTION(F/STRIP), DOOR TRANSOM, FRAME, LEAF, LIP SEAL); 'RETURN', 'CANCEL' 표시 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 서명란: FAC와 Order 각각 Done By, Reviewed By, Approved By(Name, Date) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
## 화면 예시 (DOW CHEMICAL)
- Project DOW CHEMICAL, Local proj. no PRJ202607-0053, 상태 On-going, 2026-07-29, 공장 구미([[gumi-factory]]), Sales 이수진(Jenny Sujin LEE, [[jenny-lee]]), 대한민국 서울 현장, 통화 KRW, 환율 1 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 내용: "1. Dow chemical - Acc'y 발주 건", "2. Domus lever handle 15개 - 노후로 인한교체 건"; Ex-Work 2026-08-28, On-site 2026-08-29 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Client 회사 (주)디에프디자인, 현장 건물 아이파크타워(서울 강남구 삼성동); REPORT 머리의 Salesman 표기는 "Jenny Sujin LEE", FACTORY Gumi, SITE INFO Korea, SEOUL [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- Zone 행: System M1, Floor 4, Zone 1, CH/UH 2,715, PH 2,715, PAINT, CL/CH KLP35(보이는 높이 20), Base KLS35(26), 색 TR-K, STD [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 원가: Point Val.(V.P) 304, AA10 Fab 403,157.2, AD01_D Locks -by DIV. 603,750, 합계 1,006,907.20 KRW [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
