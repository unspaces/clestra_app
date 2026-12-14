# 용어집 (약어·코드·제품·회사)

> **요약** eClestra 업무 기록에 나오는 약어, DocType, 제품·블록 코드, 회사·공장 이름, 한국어 현장 용어를 한 표로 모았다(2026-12-14 기준).
> 영문·약어·코드는 알파벳순, 한국어 용어는 가나다순이다. 뜻이 확실하지 않은 것은 "(확인 필요)"로 남겼다.
> ID 형식은 [코드·ID 체계](#codes), 업무 순서는 [전체 업무 흐름](#flow)에서 함께 보면 된다.

## 읽는 법
- **관련 페이지**에는 그 용어를 가장 자세히 다루는 페이지를 적었다.
- 같은 말이 여러 뜻으로 쓰이면 한 행에 모두 적었다(예: `WC`, `Zone`).
- 필드 이름·ID·경로는 `code`로 표기했다.

## 영문·약어·코드 (A–Z)

| 용어 | 뜻 | 관련 페이지 |
|---|---|---|
| `-CLESTRA-견적-` | 영업이 인테리어 CAD 위에 견적 내용을 표기하는 레이어. 2023-03부터 412개 프로젝트에서 사용 | [도면 작도 규칙](#drawings) |
| `-X` 그룹 | Job ID가 아직 배정되지 않은 Project Group(예 `KR-TOSS BANK-X`), 5개 남음 | [Project](#project) |
| A-COND(...) | 2026-12-01 하나로 합친 베이스 Conditional 수식 이름(예 `A-COND(leaf_width)`, `A-COND(ph)`) | [Formula Library](#formula-library) |
| AA10 | Cost Code "공장(Fab)". CSO에서는 Σ(VP × 수량) × `point_value` | [견적·PCS](#quotation), [Sales Order](#sales-order) |
| AB20 / AB30 / AB44 / AB52 | Cost Code: 설치 / 운송 / 청소 / PM | [견적·PCS](#quotation) |
| ABL / ABM | 마감·탑채널 부속. ABL Top Channel은 3000, ABM30은 끝 마감 | [도면 작도 규칙](#drawings) |
| AC33 / AC34 / AC40 | Cost Code: 코킹 / HW / 유리 | [견적·PCS](#quotation) |
| Accounting KR (`accounting_kr`) | 한국 회계 앱. `KR ` 접두 DocType 26개, 더존 용어를 라벨로 씀. 1차 대상 KC그린홀딩스 | [회계](#accounting) |
| Active / Inactive Leaf | 양개(Pair) 도어의 주 문짝 / 보조 문짝. 행 필드 `leaf_act_status` | [Sales Order](#sales-order) |
| AD01_G / AD01_D | 레거시 원가 코드. by Factory / by DIV. 하드웨어 공급 구분과 같은 뜻으로 보임(확인 필요) | [Item 속성](#item-attributes) |
| AD41 / AD43 | Cost Code: 예비비 / 폐기물 | [견적·PCS](#quotation) |
| ALTO | 제품 라인(`product_type`) 중 하나 | [Item](#item) |
| Amend | 제출 문서 개정. CSO는 revision +1, PBM은 Amend 후 QR 라벨 재생성 | [Sales Order](#sales-order), [PBM](#pbm) |
| `as_clea()` | 콘솔·스크립트 작업자를 Clea로 바꾸는 함수(Administrator일 때만) | [Clea·AI](#clea-ai) |
| Astragal | 양개 도어 맞댐재 여부(Y/N). Item 속성이 아니라 주문 행에서 온다 | [Formula Library](#formula-library) |
| B / P 프레임 | 도어 프레임 코드 끝 `-B`/`-P`. 잼 공제 6mm / 7mm, Butt / Pivot 힌지에 대응 | [Item 속성](#item-attributes) |
| BMP (Billing Master Preview) | CSO가 Approved되면 자동 생성되는 PBM 미리보기(예 `BMP-KR-26-161`). "BMP - Generated (PDF)" 메일 발송 | [PBM](#pbm) |
| BOM / BOM Creator | 품목 구성표. 치수 필드마다 Formula Library Link 열(17개)이 있다. BOM Creator는 Clestra override 사용 | [PBM](#pbm) |
| Bottom-up | 태창 포장 방식. 작업자가 박스(Package)를 만들고 스캔한 뒤 팔레트에 적재 | [포장·QR](#packing-qr) |
| BTJ6 / SGP / LOFT | 기타 제품·블록 계열 | [도면 작도 규칙](#drawings) |
| CFD (Condition Formula Detail) | Formula Library의 Conditions 표(child). 위에서부터 처음 맞는 행이 이긴다 | [Formula Library](#formula-library) |
| CH | Ceiling Height(천장고). 견적 면적 계산과 SO 행의 기본 치수 | [도면 작도 규칙](#drawings) |
| CHKK | Clestra K.K.의 생산 디비전 코드이자 수령 측 사용자 그룹(일본어 UI, `/pack` 보기 전용) | [포장·QR](#packing-qr) |
| CHROK / CHTC / CHHK / CHINDIA | 생산 디비전 코드: Clestra Korea / Taicang / 홍콩·싱가포르 / 인도. 프랑스는 CIC FRANCE | [코드·ID 체계](#codes) |
| Check Qty vs Billing | Packing QR에서 PBM 청구 수량과 포장 수량을 비교하는 버튼(경고만, 차단 없음) | [포장·QR](#packing-qr) |
| Clea | eClestra AI 비서(Clestra Bot)이자 시스템 계정(로그인 비활성). 2026-12-03부터 데이터 쓰기 명의, 기본 발신 메일 | [Clea·AI](#clea-ai) |
| Clestra Asia Division | 아시아 법인을 묶는 조직 단위. eClestra IT 담당 소속 | [개요](#overview) |
| Clestra China / Taicang Factory | 중국 법인과 태창 공장. MPR `1V1`~`1V7`, 회사 약어 `TC`, Bottom-up 포장 | [개요](#overview) |
| Clestra Commercial Invoice | 상업 송장 DocType. 사용 흐름은 기록에 없음(확인 필요) | [전체 업무 흐름](#flow) |
| Clestra Hauserman | 레거시 ONE CLESTRA 화면에 찍힌 회사명 계열 | [One Clestra](#one-clestra) |
| Clestra Hong Kong / Singapore | 홍콩·싱가포르 법인. MPR `1W0` / `1G0`, 디비전 CHHK | [개요](#overview) |
| Clestra Illkirch / Paris | 프랑스(CH-FRANCE CIC, `1F0`) 매핑 후보. 어느 쪽인지 미결 | [미결 사항](#open-issues) |
| Clestra India / Pune Factory | 인도 법인·푸네 공장. MPR `1P0`, Item 접두어 `IN-` | [개요](#overview) |
| Clestra K.K. | 일본 법인. MPR `1J0`, Job ID prefix 3 | [개요](#overview) |
| Clestra Korea | 한국 법인. MPR `1K0`·`7K0`, 회사 약어 `KR` | [개요](#overview) |
| Clestra Quotation | 견적 DocType(예 `QTN-26-09-28-1`). 인쇄 Clestra Quotation EN/KR | [견적·PCS](#quotation) |
| `clestra.t` | 데스크 폼 라벨을 한/영으로 바꾸는 JS 함수 `clestra.t(en, ko)` | [기존 eClestra 위키](#wiki-existing) |
| clestra-server | 원격 GPU·분석 서버. Drawing Matcher 매칭과 DWG 전수 분석에 사용 | [도면 자동화](#drawing-automation) |
| Contract No | 같은 Job ID 안의 계약 순번(3자리, 예 `001`). 자동 배정 후 잠김 | [Project](#project) |
| Copilot | M365 업무용 AI. 회사 데이터는 Clea, M365 업무는 Copilot으로 역할 분담 | [Clea·AI](#clea-ai) |
| Cost Code | 원가 코드 체계(AA10~SP1). 견적, SO Computation, PCS가 공통으로 씀 | [견적·PCS](#quotation) |
| CRH / TRH | 판넬 관련 높이(`panel_crh`, `panel_trh`). 정확한 뜻은 확인 필요 | [Formula Library](#formula-library) |
| CSO (Clestra Sales Order) | 수주서 DocType. `SO-{mpr}-{job}-{contract}-{sub}-{serial}-{rev}` | [Sales Order](#sales-order) |
| Custom DocPerm | 2026-12-03부터 Clestra DocType 27개의 권한은 Role Permission Manager에서만 바꾼다 | [권한](#permissions) |
| DE / EL / PL / S- | 설계 도면 파일 접두어: 상세 / 입면 / 평면(`PL-NN(YYMMDD)`) / 유리 | [도면 작도 규칙](#drawings) |
| Detail Drawing / Detail Code | 해외 영업이 요청한 상세도면 목록과 코드(예 `+D-FPDU-C26-FGD54N-001`). DocType 안 검토 중 | [도면 작도 규칙](#drawings) |
| `developer_mode=1` | DocType·Workspace 저장 시 앱 폴더로 JSON이 export되는 서버 설정 | [서버·배포 운영](#server-ops) |
| DHS (Door Hardware Spec) | 도어 하드웨어 사양 문서. `SW-{S\|P}-{TAG}`(S Single, P Pair) | [Sales Order](#sales-order) |
| Disclosure | 앨범·Project 공개 여부: Visible / Hidden / 빈 값 | [프로젝트 사진](#project-photo) |
| Dispatch / Remote Control 세션 | 세용님 Mac 쪽 작업을 하위 세션에 넘기는 오케스트레이터 / Mac에서 도는 세션 | [멀티 세션 운영 규칙](#session-protocol) |
| Document Request | Clea에 Excel/CSV를 첨부해 문서 생성을 요청하는 Feedback 유형 | [Clea·AI](#clea-ai) |
| Door / Leaf | 문틀(행 indent 0) / 문짝(indent 1). Pair Door는 Leaf 2장 | [Sales Order](#sales-order) |
| DR (Design Request) | 설계 의뢰서. `DR-{mpr}-{job}-{contract}-##` | [Design Request](#design-request) |
| Drawing Matcher | 벡터 도면(DXF/SVG/PDF/DWG) 안에서 부품을 찾는 도구(2026-11-19) | [도면 자동화](#drawing-automation) |
| Drawing Takeoff Rule / Drawing Import | 도면 → 견적·SO 자동화를 위해 제안된 DocType(미구현) | [도면 자동화](#drawing-automation) |
| DV / SVo / SVc / J6 | 판넬 Infill 약어: 복층 유리 / 단판 계열 / 단판 계열 / J6 계열 | [도면 작도 규칙](#drawings) |
| eClestra | Frappe/ERPNext 기반 Clestra 사내 ERP(`eclestra.com`) | [개요](#overview) |
| ECOS / APILayer | 환율 출처(한국은행 ECOS, APILayer). 매일 10:01 갱신 | [데이터 모델](#data-model) |
| Equal W (`equal_leaf_w`) | 켜면 Leaf 폭 = Door 폭 / 2. BOM Item Check 조건으로도 쓰임 | [PBM](#pbm) |
| `exclude_from_cover` | Item 필드. 1이면 Door Cover에서 빠지고 Sub Items로 간다 | [PBM](#pbm) |
| Fabrication / Production Schedule | 월간 보고용 생산 스케줄(2026-12-04) | [PBM](#pbm) |
| FB (Feedback) | 사용자 요청·버그 티켓 `FB-xxxxx`. 페이지별 담당 세션 inbox로 간다 | [멀티 세션 운영 규칙](#session-protocol) |
| FGD / ASD | 문짝 계열(예 `54T FGD`, A/I = Active/Inactive) / 스틸 도어 | [도면 작도 규칙](#drawings) |
| FL (Formula Library) | 치수·수량·원가 수식 저장 DocType. `formula_type` General / Conditional / Value | [Formula Library](#formula-library) |
| Formula Code Set | Item 코드 목록을 `{SET_NAME}` 토큰으로 조건에 쓰는 방식. 지금은 도어 속성 조건이 우선 | [Formula Library](#formula-library) |
| Formula Variable | 수식에 쓸 수 있도록 등록한 변수. 오타 변수는 Register하지 말 것 | [Formula Library](#formula-library) |
| FreshMint | 2026-12-09 교체한 eClestra 로고·파비콘 | [서버·배포 운영](#server-ops) |
| FSDU / FPDU / SDU / PDU | 도어 프레임 약어: Frame Single/Pair Door Unit, Single/Pair Door Unit | [도면 작도 규칙](#drawings) |
| Generate Billing | PBM 버튼. sub_items(같은 품목·SIZE 합산), door_cover, panel_cover 생성 | [PBM](#pbm) |
| Get BOM Items | PBM 버튼(`get_sub_assembly_items`). SO 행마다 BOM을 찾아 하위 부품 전개 | [PBM](#pbm) |
| GH | Glass Height(유리 높이) | [도면 작도 규칙](#drawings) |
| Glass Blind Purchase Order | 유리·블라인드 발주 DocType(`PO-{order_item_code}-{abbr}-{YY}-###`) | [전체 업무 흐름](#flow) |
| gumi (서버) | 레거시 One Clestra Oracle이 있던 구미 공장 Windows 서버 | [One Clestra](#one-clestra) |
| Gumi Factory (구미 공장) | 한국 공장. MPR 2번째 글자 `K`, Top-down 포장 | [포장·QR](#packing-qr) |
| `has_any()` | 후보 값 중 하나라도 있으면 True인 수식 함수(2026-12-04). PBM·SOF 전용 | [Formula Library](#formula-library) |
| Hinge Type / `hinge_num` | 힌지 종류(CL-300AS, BUTT, M195 Pivot 등)와 개수. DHS·FL로 자동 채움 | [PBM](#pbm) |
| HR Archive | 2026-12-14 옛 HR 화면을 옮긴 숨김 워크스페이스. HR 업무는 M365로 | [서버·배포 운영](#server-ops) |
| HUP | gunicorn master에 SIGHUP을 보내는 무중단 재적재. `.py` 반영 표준. 전 세션 사전 통보 필요 | [서버·배포 운영](#server-ops) |
| HW Spec Item Rule | DHS 값 → 옵션 품목 자동 생성 규칙(설계안) | [Sales Order](#sales-order) |
| ID Code | Quotation Master 검색 코드(예 `PC`). 없으면 PCS 예산에서 빠진다 | [견적·PCS](#quotation) |
| Item QR | 품목 단위 QR. PBM 승인 시 자동 생성, `/qr_item`은 로그인 없이 열림 | [포장·QR](#packing-qr) |
| Job ID | 국가 prefix 1자리 + 번호 = 5자리 프로젝트 번호(예 `02373`). Project Group당 1개 | [Project](#project), [코드·ID 체계](#codes) |
| KAB / KABDV | 벽체 끝 마감재 | [도면 작도 규칙](#drawings) |
| KC Auditor | 모회사 감사인 역할. 읽기 중심, 사진 원본은 받을 수 없음 | [권한](#permissions) |
| KC그린홀딩스 (KC Green Holdings) | 모회사. 회계관리 1차 적용 대상, 현재 더존 ERP-iU 사용 | [회계](#accounting) |
| KDV | Mplus 복층유리(Double Glazed) 파티션 판넬 | [도면 작도 규칙](#drawings) |
| KLP / KLS | 프로파일 계열(KLP30, KLS30, 표준 길이 3250 또는 3000) | [도면 작도 규칙](#drawings) |
| KR Voucher | `accounting_kr` 전표. 상태 미결 → 승인, 승인 전표가 곧 장부 | [회계](#accounting) |
| KT1 / KT1DV / T2 / T3 | T자·조인트 접합재 | [도면 작도 규칙](#drawings) |
| Label Printer | 회사(공장)별 Zebra 프린터 설정. 방식 Direct / Agent | [포장·QR](#packing-qr) |
| LH / LW | Leaf Height / Leaf Width. SIZE 문자열 접두어 `LH:`·`LW:` | [PBM](#pbm) |
| LM | Linear Meter. 파티션 길이(m). 견적 면적 = (LM − 공제) × CH | [견적·PCS](#quotation) |
| M1 / `[M1]` | 2016~2019 블록 패밀리(벽 89mm). 제품 라인 `M1 (P94)` | [도면 작도 규칙](#drawings) |
| M365 | Microsoft 365. HR 업무·메일. 외부 관리 업체 Ocineo에 요청 메일을 보냄 | [서버·배포 운영](#server-ops) |
| Marketing Post / Campaign | Instagram 게시물 초안·승인 DocType. 캠페인 09:00, 게시 18:00(KST) | [마케팅](#marketing) |
| MBR (Monthly Business Review) | 운영회의(Operation Meeting)의 새 이름(2026-12-03, 예 `OM-2026-12`) | [기존 eClestra 위키](#wiki-existing) |
| Mplus / `[M+]` | 2021~ 현행 블록 패밀리(벽 83mm). 제품 라인 `Mplus (P94+)` | [도면 작도 규칙](#drawings) |
| MPR | 주문유형 + 국가·공장 + 지역 3자리 코드(예 `1K0`, `3J0`, `1V7`) | [코드·ID 체계](#codes) |
| NCR | 레거시 메뉴·SO 필드(NCR No). 의미 확인 필요 | [One Clestra](#one-clestra) |
| NOTE(신규) | 견적 도면에 적는 층별 LM 숫자. 견적서 LM과 같다 | [도면 작도 규칙](#drawings) |
| oc-mirror | One Clestra 데이터를 읽기 전용으로 보여 주던 웹. 2026-12-14 폐기 | [One Clestra](#one-clestra) |
| OC SO / One Clestra SO | 레거시에서 이관한 수주서(예 `SOR202607-0040`). 복사 불가 | [One Clestra](#one-clestra) |
| Ocineo | M365를 관리하는 외부 업체 | [서버·배포 운영](#server-ops) |
| One Clestra (ONE CLESTRA) | 2020~2026-06에 쓴 Oracle 기반 레거시 CRM/ERP | [One Clestra](#one-clestra) |
| Opportunities | `clestra_crm` 영업 기회 DocType. 상태 1-Contact ~ 10-Canceled | [견적·PCS](#quotation) |
| OSP | Option / Sub Contract / Price Study 품목 유형의 통칭 | [Sales Order](#sales-order) |
| OW / OH | Open Width / Open Height. SIZE 접두어 `OW:`·`OH:` | [PBM](#pbm) |
| P81 / `[P81]` | 2014~2016 블록 패밀리. 제품 라인 `pleinAir (P81)` | [도면 작도 규칙](#drawings) |
| Packing Package | 박스 단위 레코드. 이름은 해시, 박스 QR `/pkg?t=` | [포장·QR](#packing-qr) |
| Packing Pallet | 팔레트. `pallet_no`·`shipment_no`·라벨·크기, 팔레트 QR `/pallet?id=&pallet=` | [포장·QR](#packing-qr) |
| Packing QR (PPL) | 프로젝트 단위 포장 문서 `PPL-PROJ-<project>-<seq>`. Packing Mode Top-down / Bottom-up | [포장·QR](#packing-qr) |
| Pair Door | 양개 도어. Leaf 2장(Active / Inactive) | [Sales Order](#sales-order) |
| Payment Approval | 지급 결재 기능. 결재만 하는 1단계로 제안 중 | [회계](#accounting) |
| PBM (Project Billing Master) | 생산 BOM·청구 기준 문서(`PBM-{abbr}-{YY}-{###}`, 예 `PBM-TC-26-200`) | [PBM](#pbm) |
| PBM Only | FL 체크. 켜면 SO Leaf 치수 계산에서 빠지고 PBM에서만 씀 | [Formula Library](#formula-library) |
| PC | Power Column(전원 기둥) 판넬. 도어 옆에 배치, 폭은 블록 이름에(PC300) | [도면 작도 규칙](#drawings) |
| PCS (Project Computation Sheet) | 프로젝트 예산서 `PCS-YY-####`. Initial → Agreed → Revised → Final | [견적·PCS](#quotation) |
| PCS Cost Code | PCS 전용 원가 코드 마스터(47행) | [견적·PCS](#quotation) |
| PH / PW | Panel Height / Panel Width | [도면 작도 규칙](#drawings) |
| `point_value` | CSO의 포인트 단가. VP Rate에서 온다 | [Sales Order](#sales-order) |
| Print Group | Item 인쇄(표지·요약) 그룹 | [Item](#item) |
| Product Color | 색상 코드 마스터. 조건부 색상 규칙 지원 | [Item](#item) |
| Product Section | Item 구분 Door / Leaf / Door/Leaf / Panel 등. 옵션 행이 들어갈 자리를 정한다 | [Item 속성](#item-attributes) |
| `product_type` | 제품 라인(26종 Select). 예 `Mplus (P94+)`, `ALTO`, `Align (P95)` | [Item 속성](#item-attributes) |
| Production Order No | 생산 오더 번호 DocType | [PBM](#pbm) |
| Project | 계약 단위 문서 `PROJ-{mpr}-{job}-{contract}-###` | [Project](#project) |
| Project Group | 고객 + 현장 묶음. Job ID 1개 | [Project](#project) |
| Project Match | 사진 앨범마다 Project를 지정하는 화면 `/app/project-match` | [프로젝트 사진](#project-photo) |
| Project Photo | NAS 사진 1장 = 문서 1개. 원본은 NAS, 썸네일은 서버 캐시 | [프로젝트 사진](#project-photo) |
| Project References | 사진 앨범 DocType(앨범 = NAS 폴더 하나) | [프로젝트 사진](#project-photo) |
| QBOM Creator | 견적용 BOM 생성 DocType | [견적·PCS](#quotation) |
| QM / Quotation Master | 견적 단가 마스터 `QP-{id_code}-{YYMM}`(181건). Cost Code별 FL 수식 보유 | [견적·PCS](#quotation) |
| QRL (QR Item Lookup) | repo의 QR 조회 DocType(autoname `QRL-{pbm}`). 실제 Item QR 문서 이름은 해시 | [포장·QR](#packing-qr) |
| Read Only API | 2026-12-14 만든 읽기 전용 역할(견적·SO·설계 6개 DocType) | [권한](#permissions) |
| Reg Number | 레거시 프로젝트 등록번호 `PRJYYYYMM-NNNN` | [One Clestra](#one-clestra) |
| `restricted` | Project Photo 숨김 플래그. 권한 훅으로만 숨긴다 | [프로젝트 사진](#project-photo) |
| Revision No | CSO 이름 끝 2자리. Amend 때 +1 | [Sales Order](#sales-order) |
| RQ (RQ 워커) | Frappe 백그라운드 작업 큐. 작업마다 fork해 새 코드를 바로 읽는다 | [서버·배포 운영](#server-ops) |
| Selection Library | 유리·힌지·키퍼·도어클로저 등 선택값 마스터. Item Mapping 표로 실제 Item과 연결 | [Item 속성](#item-attributes) |
| Session Board / Session Topic | 세션별 미결 주제 보드(`/app/private/seyong`). 번호로 부른다(예 #122) | [멀티 세션 운영 규칙](#session-protocol) |
| SO Computation | CSO의 Cost Code별 원가·판매·할인 집계. PCS의 SO 금액 출처 | [Sales Order](#sales-order) |
| SO Scan | NAS에 스캔된 과거 SO PDF를 Project와 매칭해 보여 주는 DocType. Clestra Korea 전용 | [One Clestra](#one-clestra) |
| SOF (Sales Order Formula) | SO 품목의 Leaf 치수를 FL로 계산하는 설정(`field:item_code`) | [Formula Library](#formula-library) |
| SP1 | Cost Code "로열티" | [견적·PCS](#quotation) |
| Sub No / Serial No | CSO 이름 구성요소(Sub No 3자리, Serial No 5자리) | [Sales Order](#sales-order) |
| Top-down | 구미 포장 방식. billing master 품목을 팔레트 번호에 직접 배정 | [포장·QR](#packing-qr) |
| UC | Under Cut(`under_cut`) | [도면 작도 규칙](#drawings) |
| UW | Unit Width(모듈·도어 폭). 선제작요청서 열 | [도면 작도 규칙](#drawings) |
| VP (Value Point) | 공장 원가·가격 포인트. VP Management 표(치수 구간)에서 찾는다 | [Sales Order](#sales-order) |
| VP Rate | 회사·코드별 포인트 단가 마스터 `{code}-{abbr}-{YY}-{MM}` | [Sales Order](#sales-order) |
| WC / WC-A | 도면 코드에서는 화이트보드 계열, MPR 첫 자리 `6`에서는 Wall Cladding | [도면 작도 규칙](#drawings), [코드·ID 체계](#codes) |
| What's New | 사용자 공지 DocType. EN·KR·CN·JP 4개 언어로 등록 | [멀티 세션 운영 규칙](#session-protocol) |
| Wiki Space / Wiki Page | 기존 eClestra 위키의 언어별 공간(`wiki-kr` 등)과 페이지 | [기존 eClestra 위키](#wiki-existing) |
| Xero / M18 / Tally / Kingdee K3 | 현지 회계 프로그램: 일본 / 홍콩·싱가포르 / 인도 / 중국 | [회계](#accounting) |
| Zebra | 라벨 프린터(ZPL, 90x60mm, 300dpi) | [포장·QR](#packing-qr) |
| Zone | CSO에서는 발주 차수 묶음(예 선제작2차-R2), 마스터 `Zone`에서는 층·구역 기본값 | [Sales Order](#sales-order) |

## 한국어 용어 (가나다)

| 용어 | 뜻 | 관련 페이지 |
|---|---|---|
| 건별반제 | 더존 회계 용어. 원인 전표를 골라 채권·채무를 지우는 처리(일부 반제 포함) | [회계](#accounting) |
| 견적 표기 도면 | 영업이 인테리어 CAD에 Clestra 레이어로 제품·도어·PC를 표기한 DWG | [도면 작도 규칙](#drawings) |
| 견적내역서 / SCHEDULE OF RATES | 아직 주로 쓰는 엑셀 견적서 양식 | [견적·PCS](#quotation) |
| 관리항목 | 더존 용어. 계정당 최대 8개 붙는 보조 분류(거래처·부서 등) | [회계](#accounting) |
| 권한 세탁 | 다른 세션이 거부당한 작업을 대신 해 달라는 요청. 금지 | [멀티 세션 운영 규칙](#session-protocol) |
| 더존 ERP-iU | KC그린홀딩스가 지금 쓰는 회계 프로그램 | [회계](#accounting) |
| 도곽 | 도면 테두리 정보 블록(Title block, `CLESTRA FORM`). 현장명·축척·CH는 있지만 Job ID는 없다 | [도면 작도 규칙](#drawings) |
| 라운드 코드 | 곡면 파티션(Round / Curved R200)용 Quotation Master 코드. 코드 체계 제안 중 | [도면 작도 규칙](#drawings) |
| 레거시 7개 회사 | One Clestra의 회사: China, Korea, Singapore, HK, Japan(K.K.), Taicang, India | [One Clestra](#one-clestra) |
| 문짝 / 문틀 | Leaf / Door(프레임) | [Sales Order](#sales-order) |
| 물량 산출 (Takeoff) | 도면에서 LM·도어·PC·유리 수량을 읽어 내는 작업. libredwg 0.15 사용 | [도면 자동화](#drawing-automation) |
| 미결 / 승인 | KR Voucher 전표 상태. 승인 전표만 장부에 반영 | [회계](#accounting) |
| "발송" 도면 | 최종 배포본 도면. 도어 태그는 이 버전에만 들어간다(Netflix 기준) | [도면 작도 규칙](#drawings) |
| 블록 패밀리 | 도면 블록 세대: `[M+]`, `[M1]`, `[P81]` 등 | [도면 작도 규칙](#drawings) |
| 사업장 / 회계단위 | 더존 용어. 사업자등록번호 단위 / 본점·지점 단위 | [회계](#accounting) |
| 사전 통보 | HUP·migrate·restart 전에 다른 세션 모두에게 보내는 메시지 | [멀티 세션 운영 규칙](#session-protocol) |
| 선제작 (Pre-production) | 실측 전에 먼저 생산하는 발주 | [Sales Order](#sales-order) |
| 선제작요청서 | 디자인팀 엑셀(차수별 시트, TYPE/PART/NAME/CH/PH/UW/TOTAL/LM/Remark). 한국 SO 입력의 실제 원천 | [도면 작도 규칙](#drawings), [Sales Order](#sales-order) |
| 세용님 | eClestra 변경을 결정·승인하는 담당(IT, Clestra Asia Division). Session Board 주인 | [개요](#overview) |
| 실측 | 현장 치수 측정. 보통 3번, 실측마다 revision과 추가 차수 SO가 생긴다 | [도면 작도 규칙](#drawings) |
| 양개 | Pair Door(문짝 2장). 도면 블록 `_CL DOOR(1600)`, `_CL DOOR(2000)` | [Sales Order](#sales-order) |
| 예산서 | PCS(Project Computation Sheet)의 한국어 이름 | [견적·PCS](#quotation) |
| 유리발주서 | 디자인팀 엑셀(Zone/Glass(t)/가로/세로/Q'ty) | [도면 작도 규칙](#drawings) |
| 이카운트 | Clestra Korea·구미가 지금 쓰는 회계 프로그램 | [회계](#accounting) |
| 접수 폴더 | 프로젝트 폴더 안 `YYMMDD(사유)` 하위 폴더. 변경 접수 이력 | [도면 작도 규칙](#drawings) |
| 차수 | 발주 회차(1차, 2차, R2 등). CSO의 Zone이 곧 차수 | [Sales Order](#sales-order) |
| 코어 수정 목록 | Frappe/ERPNext 코어 파일을 직접 고친 목록. 업데이트 후 다시 적용 | [서버·배포 운영](#server-ops) |
| 피어 메시지 | 다른 Claude 세션이 보낸 메시지. 사용자 승인이 아니다 | [멀티 세션 운영 규칙](#session-protocol) |

## 관련 페이지
- [코드·ID 체계](#codes) · [전체 업무 흐름](#flow) · [개요](#overview)
- [Item](#item) · [Item 속성](#item-attributes) · [전체 데이터 모델](#data-model)
- [결정 로그](#decisions) · [미결 사항](#open-issues)

## 출처
- 세션 "Wiki" (2026-07-30 ~ 12-14), "Photo" (11-26 ~ 12-14)
- 세션 "eClestra Main" (2026-12-03 ~ 12-14), "Account", "Clea" (2026-11~12)
- 세션 "Sales Order" (2026-08-25 ~ 12-14), "Quotation" (11-30 ~ 12-14), "One Clestra" (08-21 ~ 12-14)
- 세션 "PBM (Project Billing Master)", "QR", "Formula Library" (2026-10 ~ 12-14)
- 세션 "Drawings management", "Drawing list automation setup", "vector drawing matcher", "Design Request", "Netflix Seoul 프로젝트 파일 검증" (2026-11 ~ 12-14)
- 세션 "Project & Project Group" (2026-11-12 ~ 12-14)
- 아티팩트 "eClestra 도면 기반 견적·설계·SO 자동화 분석" — https://claude.ai/artifact/J616Wes64QbETGaamBYsTW
- 아티팩트 "Door Attribute Conditions" — https://claude.ai/artifact/2bFhntbKfaJYiAtQfepNy6 · "Formula Code Sets" — https://claude.ai/artifact/M6AF1e2guyqSnrKZkgp5GF
- 아티팩트 "Korea 하드웨어 Item 매핑 검토" — https://claude.ai/artifact/2Uuxodr8vZ7cNWvL65TnvE
- 아티팩트 "ONE CLESTRA — Sales Order" — https://claude.ai/artifact/HmPdGr9YA2VP7wSDBfpLyV · "ONE CLESTRA — Project" — https://claude.ai/artifact/DqDfuJbuPYzTE3Ez2BoiQF
- 아티팩트 "eClestra 회계관리 구축 계획 (한국 · KC그린홀딩스 1차)" — https://claude.ai/artifact/5vVGnShotXRvRogDoCcpj9
- 아티팩트 "Clestra AI Adoption Plan" — https://claude.ai/artifact/FQHXJ1oGkp1eUjvifCYLSv
- GitHub `unspaces/clestra_app` `main` (코드 기준 `9d1ae84`)
