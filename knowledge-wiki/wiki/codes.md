# 코드·ID 체계

> **요약** eClestra의 번호는 모두 `MPR - Job ID - Contract No - Sub No - Serial No - Revision` 한 줄기에서 나온다. Project는 앞의 세 자리(`PROJ-{mpr}-{job_id}-{contract_no}-###`), Sales Order는 여섯 자리 전부(`SO-…`), Design Request는 세 자리 + 순번(`DR-…-nn`)을 쓴다.
> Job ID 첫 자리는 국가(0 KR, 1 CN, 2 HK, 3 JP, 5 IN, 6 SG, 7 FR, 8 US), MPR은 주문유형(숫자) + 공장·국가(문자) + 지역(숫자)이다.
> Item 이름은 `{company_abbr}-{코드}`(예 `KR-SC-124`)이고, 원가는 AA10 같은 Cost Code로 집계한다(SO Computation · Quotation Master · PCS 47코드).
> 이 페이지는 코드 사전이다. 규칙의 동작(자동 부여·잠금·변경 연쇄)은 각 담당 페이지에 있다.

## 번호 한 줄 읽기

예: `SO-1G0-62027-001-001-32267-01`

| 자리 | 값 | 뜻 | 형식 | 담당 페이지 |
|---|---|---|---|---|
| 접두어 | `SO` | Clestra Sales Order | | [Sales Order](#sales-order) |
| MPR | `1G0` | 1 = Partition-New, G = Singapore, 0 = 지역 없음 | 3자리 | 아래 MPR 절 |
| Job ID | `62027` | 6 = Singapore + 번호 | 5자리 | [Project](#project) |
| Contract No | `001` | Job 안 계약 순번 | 3자리 zero-pad | [Project](#project) |
| Sub No | `001` | Project 안 SO 묶음 번호 | `###`, 000부터 | [Sales Order](#sales-order) |
| Serial No | `32267` | 주문 일련번호 | `#####` | [Sales Order](#sales-order) |
| Revision No | `01` | Amend 차수 | `##`, 00부터 | [Sales Order](#sales-order) |

- Project No = mpr + job_id + contract_no(PCS `set_project_info`).
- 위키 표기: `MPR - Job ID - Contract - Sub No - Serial No - Rev-No`, 예 `3K0 - 00001 - 001 - 002 - 01003 - 00`.
- 엑셀·도면 머리글의 짧은 표기: `1K0-02373-000-001-00`(MPR-Job-Contract-Sub-Rev).
- 레거시 One Clestra 표기는 점(.)으로 구분했다: `3K0.01985.003.001.01184-00` → 아래 "레거시 번호".

## Job ID

- 국가 prefix 1자리 + 번호 4자리 = 5자리. doctype `Job ID`(autoname `field:job_id`). 국가 prefix는 강제되고 뒤 4자리만 편집할 수 있다.
- 비워 두면 prefix별 최대값 + 1로 자동 배정한다. 배정·변경 규칙은 [Project](#project).

| prefix | 국가 | 예 |
|---|---|---|
| 0 | KR (한국) | `02373`(Netflix Seoul), `01693`(APPLE) |
| 1 | CN (중국) | `15593`(`SO-1V4-15593-…`) |
| 2 | HK (홍콩) | |
| 3 | JP (일본) | `30563`(Uber Japan) |
| 5 | IN (인도) | |
| 6 | SG (싱가포르) | `60001`, `62027` |
| 7 | FR (프랑스) | 코드에만 있음 |
| 8 | US (미국) | 코드에만 있음 |

- 위키 Job ID 표에는 0 · 1 · 2 · 3 · 5 · 6만 있다(2026-08-07, 사용자 지시로 France·USA를 표에서 뺌). 코드에는 7 · 8이 남아 있다. prefix 4는 기록에 없다.
- Clestra Crissier / UK는 Job ID 대상에서 뺐다(2026-11-27, Wiki 보드 2).
- 의미: 같은 Job = 같은 사양(CH, Color). One Clestra 번호를 이어 쓴다.
- `-X` 그룹(예 `KR-TOSS BANK-X`): Job ID 미배정 Project Group, 5개(보드 10).
- K.K.(일본) 그룹 일부는 0 prefix로 배정돼 현지 ID(3 prefix)로 재매핑 요청이 있다(FB-00362, 예 `1J0-00556-00` → `1J0-30556-00`) → [Project](#project).

## MPR 코드

`MPR Code` doctype(autoname `field:mpr`, live 39건). 필드 `order_type`, `country_code`, `local_currency`(라벨 "Region"), `mpr`(read-only, unique).

### 1번째 자리 = 주문 유형

| 숫자 | 주문 유형 |
|---|---|
| 1 | Partition - New |
| 2 | Ceiling |
| 3 | AS (After Sales) |
| 6 | WC (Wall Cladding) |
| 7 | Dealer |

- `order_type` 선택지에는 Clean Room, Interior도 있다. 이 둘의 숫자는 기록에 없다 (확인 필요).
- 레거시 Project 목록 관찰(50건): `1K0`·`1P0` = NEW - Partition, `3K0` = 대부분 AS - Partition / AS - Interior, `7K0` = AS - Clean Room · AS - Partition(제천 제약 공장 건). 7 = Dealer(`7K0` = KOREA-DEALER)와 맞지 않는 관찰이다 (확인 필요).

### 2번째 자리 = 공장·국가

| 문자 | 공장·국가 | 회사 |
|---|---|---|
| K | Gumi (KR) | Clestra Korea |
| V | Taicang (CN) | Clestra China |
| W | Hong Kong | Clestra Hong Kong |
| G | Singapore | Clestra Singapore |
| J | Japan | Clestra K.K. |
| P | Pune (India) | Clestra India |
| F | France (CIC) | Clestra Illkirch 또는 Clestra Paris (미결) |

- `country_code` 선택지: Gumi / Pune / Taicang / Japan / HongKong / Singapore / France / USA / Germany.
- 레거시 One Clestra SO 화면의 "Reference of MPR Code"는 F를 **USA**로 적었다(K Gumi, J Japan, V Taicang, W Hongkong, G Singapore, F USA). eClestra의 `1F0` = CH-FRANCE CIC와 다르다 (확인 필요). USA 01567 건에는 `3U0` 등록이 필요하다고 기록돼 있다.
- 2번째 자리가 숫자인 비정상 MPR(`000` / `001` / `110` / `113`) Project 7건이 있다(보드 120).

### 3번째 자리 = 지역(Region)

- `0` = Without Region.
- 중국 도시별 1~6. 선택지: Shanghai / Beijing / Other Cities in China / BOYA Project / Guangzhou / Shenzen / Greenfloor Project. 숫자와 선택지의 대응은 확인 필요.
- `7` = Oversea Project(2026-12-02, FB-00353). 이때 `1V7`, `2V7`을 만들었다.

### 영업 지역(Region) ↔ 기본 MPR

| Region | 기본 MPR | eClestra Company |
|---|---|---|
| KOREA | `1K0` | Clestra Korea |
| KOREA-DEALER | `7K0` | Clestra Korea |
| CH-HK | `1W0` | Clestra Hong Kong |
| CH-SGP | `1G0` | Clestra Singapore |
| CH-KK | `1J0` | Clestra K.K. |
| CH-PUNE | `1P0` | Clestra India |
| CH-TAICANG | `1V1` ~ `1V7` | Clestra China |
| CH-FRANCE CIC | `1F0` | Illkirch / Paris (미결) |

- 미등록: `1V0`, `3U0`.
- Project 분포(2026-12-11, MPR 2번째 글자 기준): K 1,637 · V 1,054(모두 China) · W HK 455 + Korea 81 · G Singapore 477 + HK 34 + Korea 33 · J K.K. 385 + Korea 41 · P India 21 + Korea 18 · F France · 숫자 MPR 7 · MPR 없음 735(그중 Korea 443).
- 회사와 MPR 글자가 다르면 MPR을 따른다(예: Clestra Hong Kong 소속 G Project 34건은 SG로 본다).

### MPR과 함께 쓰는 다른 국가·공장 코드

| 코드 | 쓰는 곳 | 값 |
|---|---|---|
| `DIVISION_MPR` | 사진 Project Match 후보 거르기 | KR = K, HK = V·W, JP = J, SG = G, CN = V |
| `DIVISION_OF` | 생산 division | Clestra Korea → CHROK, K.K. → CHKK, Hong Kong · Singapore → CHHK, India · Pune Factory → CHINDIA, China · Taicang Factory → CHTC, 그 밖 CIC FRANCE |
| Project References `division` | 사진 앨범 | KR / CN / JP / HK / SG / EU |
| VP Management `factory` | VP 원가 | Gumi / Taichang |
| VP Management `loc_type` | VP 적용 범위 | DOM / DOM_LOC / DOM_NAT / OVS / OVS_INT / OVS_REG / GLB / REG / LOC |

## Contract No · Sub No · Serial No · Revision

| 자리 | 형식 | 규칙 요약 | 담당 |
|---|---|---|---|
| Contract No | 3자리 zero-pad(`000`, `001`, `121`) | Job 안 최대값 + 1, 취소 문서도 셈, 저장 후 잠금. 새 그룹 첫 계약 `001`. 레거시 이관분은 `000`도 있음 | [Project](#project) |
| 임시 계약번호(설계안) | `003P`(표시 전용), `003L`, `003L2` | P = 임시, L = Lost로 번호 반환. X/C/D/V는 피함(보드 107, 미결정) | [Project](#project) |
| Sub No | `###`, 000부터 | 같은 Project 복제 시 유지, 다른 Project면 새 번호 | [Sales Order](#sales-order) |
| Serial No | `#####` | 복제하면 항상 새 번호. 회사별 serial prefix가 따로 있다(위키 표 예: K.K. = 11, China = 42) | [Sales Order](#sales-order) |
| Revision No | `##`, 기본 "00" | Amend 시 +1, 복제 시 00, `no_copy=1` | [Sales Order](#sales-order) |

- serial 예: Korea `01289`, `01190`, `01315` · Singapore `32267` · China `42521`.

## 문서 ID 형식

Frappe naming 표기(`.YY.`, `###`)는 그대로 옮겼다. "repo"는 repo JSON 기준이라 live와 다를 수 있다.

### Project · 영업

| 문서 | 형식 | 예 | 담당 |
|---|---|---|---|
| Project | `PROJ-{mpr}-{job_id}-{contract_no}-###`(빈 값은 `X`) | `PROJ-1K0-02373-000-001`, `PROJ-X-…-X-001` | [Project](#project) |
| 구 Project | `PRO-.{division}.-.YY.-.###` | 192건이 구 이름 유지 | [Project](#project) |
| Project Group | repo `{job_id}-{project_group_name}`. live는 회사 약어 접두(확인 필요) | `KR-APPLE KOREA 아셈타워-01693`, `KK-1J0-30563` | [Project](#project) |
| Work Schedule | `WS-.YY.-.####` | | [Project](#project) |
| Clestra Quotation | repo `SAL-QTN-.YYYY.-`, live 예 `QTN-26-09-28-1`(확인 필요) | `QTN-26-09-22-1` | [견적](#quotation) |
| Quotation Master | `QP-{id_code}-{YY}{MM}` | `QP-HW-BKS-MORTISE-2605`, `QP-MP-<ID>-<YYMM>` | [견적](#quotation) |
| Quotation Value Settings | `QVS-.door_set_type..door_open_type..category.-.YY.-.##` | | [견적](#quotation) |
| Estimate Direct Cost | `EDC-.expense_item.-.comp_abbr.-.YY.-.MM.-.#.` | | [견적](#quotation) |
| Estimate Installation Cost | `EST-INST-{item_code}-{YY}-{MM}` | | [견적](#quotation) |
| Estimate Glass Costing | `{supplier_name_abbr}-{glass_type}-{thk}T-{YY}{MM}` | | [견적](#quotation) |
| PCS | `PCS-.YY.-.####` | `PCS-26-0001` | [견적](#quotation) |
| Clestra Sales Order | `SO-{mpr}-{job_id}-{contract_no}-{sub_no}-{serial_no}-{revision_no}` | `SO-1K0-02390-001-001-01289-00` | [Sales Order](#sales-order) |
| Door Hardware Spec | `{project_name}-{hw_spec_code}-##`, 템플릿 `TPL-{template_name}` | `NETFLIX SEOUL-SW-S-GEN-01` | [Sales Order](#sales-order) |
| Zone | `{zone_name}-{project_name}-{product_type}-{so_ref}` | | [Sales Order](#sales-order) |
| VP Management | `{product_name}-{YY}{MM}{DD}` | | [Sales Order](#sales-order) |
| VP Rate | `{code}-{company_abbr}-{YY}-{MM}` | CSO 기본 `VP-25` | [Sales Order](#sales-order) |
| SO Archive Index | 확인 필요(기록 예 `2026-12067`) | | [Sales Order](#sales-order) |

### 설계 · 생산 · 출하

| 문서 | 형식 | 예 | 담당 |
|---|---|---|---|
| Design Request | `DR-{mpr}-{job_id}-{contract_no}-{nn}`(같은 계열은 작성 순서대로 -01, -02) | `DR-1K0-02386-000-01`, `DR-3K0-02393-002-01` | [Design Request](#design-request) |
| Detail Drawing 코드 | `+D-{프레임}-{…}-###`, PDF 파일명 = 코드 + `.pdf` | `+D-FPDU-C26-FGD54N-001` | [도면 자동화](#drawing-automation) |
| 도면 파일 | `PL-NN(YYMMDD)`, `EL-`, `DE-`, `S-`; 접수 폴더 `YYMMDD(사유)` | `PL-06(261022)-발송R` | [도면 작도 규칙](#drawings) |
| PBM | `PBM-.company_abbr.-.YY.-.###` | `PBM-TC-26-200`, `PBM-KR-26-174`, `PBM-IN-26-033` | [PBM](#pbm) |
| Billing Master Preview | `BMP-{company_abbr}-{YY}-{###}`(예에서 추정) | `BMP-SG-26-440`, `BMP-KR-26-161`, `BMP-HK-26-377` | [PBM](#pbm) |
| QR Item Lookup | repo `QRL-{pbm}` | | [포장·QR](#packing-qr) |
| Item QR | 무작위 해시(위키 초판의 "QRL-{PBM}" 표기는 잘못) | | [포장·QR](#packing-qr) |
| QR token | 10자 해시, URL `/qr_item?token=…` | | [포장·QR](#packing-qr) |
| Packing QR (PPL) | `PPL-{project}-{####}` | `PPL-PROJ-1J0-30560-001-001-0106` | [포장·QR](#packing-qr) |
| Packing Package(박스) | 해시(10자리 hex), URL `/pkg?t=…` | | [포장·QR](#packing-qr) |
| Packing List Pallet | `PLT-.#####`(구 구조) | | [포장·QR](#packing-qr) |
| 팔레트 라벨 | `pallet_prefix` + 번호 | `#KR-PG-1`, `#CU-04`, `#CUB-01` | [포장·QR](#packing-qr) |
| Production Order No | 해시(필드 country, factory, 2digits, 3digits, po_no) | | [데이터 모델](#data-model) |
| Glass Blind Purchase Order | `PO-.order_item_code.-.company_abbr.-.YY.-.###` | | [데이터 모델](#data-model) |
| Site Check | `Site Check-.proj_name.-.##` | | [데이터 모델](#data-model) |
| Inspection | `{inspection_type}-{proj_name}-{##}` | | [데이터 모델](#data-model) |

### 레거시 · 운영

| 문서 | 형식 | 예 | 담당 |
|---|---|---|---|
| One Clestra SO | `SOR{YYYYMM}-{####}` | `SOR202607-0040` | [One Clestra](#one-clestra) |
| OC Hardware Spec | `OCHW-#####` | | [One Clestra](#one-clestra) |
| Feedback | `FB-#####` | `FB-00363` | 아래 Feedback 절 |
| Session Topic | 정수(전체 보드 공통) | `122` | 아래 보드 절 |
| Marketing Post | `MKT-YYYY-####` | `MKT-2026-0001` | [마케팅](#marketing) |
| Monthly Business Review | `OM-YYYY-MM` | `OM-2026-12` | [기존 eClestra 위키](#wiki-existing) |
| M365 Account Request | `M365-#####` | `M365-00001` | [계정·권한·HR](#permissions) |
| Project Photo, Wiki Page, What's New, Clestra Bot Pending Action | 무작위 해시 | `s579u1hgm3` | 각 페이지 |

## 회사 약어와 Item 이름

| 약어 | 회사 | 쓰이는 곳 |
|---|---|---|
| `KR` | Clestra Korea | Item `KR-…`, `PBM-KR`, `BMP-KR`, Project Group `KR-…`, 팔레트 `#KR-PG-` |
| `TC` | Taicang Factory | Item `TC-…`, `PBM-TC` |
| `IN` | India(Clestra India / Pune Factory 중 어느 쪽인지 확인 필요) | Item `IN-…`, `PBM-IN` |
| `SG` | Clestra Singapore | `BMP-SG` |
| `HK` | Clestra Hong Kong | `BMP-HK` |
| `KK` | Clestra K.K.(확인 필요) | Project Group `KK-1J0-30563` |
| `SPD` | 확인 필요 | Item `SPD-…` |

- 회사 목록(아티팩트 기준): KC그린홀딩스(모회사), Clestra Korea, Gumi Factory, Taicang Factory, Clestra China, Clestra K.K., Clestra Hong Kong, Clestra Singapore, Clestra India, Pune Factory, Clestra Illkirch / Paris, Clestra Hauserman Asia(Clestra Asia Division).

### Item 이름 = `{company_abbr}-{코드}`

- 불변식: `Item.name == Item.item_code == {company_abbr}-{pure_code}`(2026-08-13 결정). PBM 세션 확인으로 live Item 15,286건 모두 `item_code == name`이다.
- repo 기준선(2026-05)은 docname만 접두어가 붙고 `item_code`는 pure 코드였다(`rename_items_append_company_abbr`). 회사별 같은 코드를 허용하려고 `Item.item_code.unique = 0`(의도된 중복 88건).
- Item을 rename하면 같은 회사 Formula Library · Condition Formula Detail 안의 코드 문자열도 바뀐다. SQL로 직접 바꾸면 수식이 깨진다 → [Item](#item).

| 코드 계열 | 뜻 |
|---|---|
| `KR-MP-…`, `TC-MP-…` | Mplus 제품(프레임·Leaf·판넬). 예 `KR-MP-P1B-C26-4054-B`, `TC-MP-ALAGDA40T` |
| `KR-SC-###` | 하드웨어 Sub Contract 품목(가격 있음). 예 `KR-SC-124` |
| `KR-OPT-###`, `TC-OPT-###` | 옵션·추가 비용. 예 `KR-OPT-108`, `TC-OPT-012` |
| `KR-PS-###` | 부자재(Price Study) |
| `TC-S-HW-###` | Taicang 하드웨어. 예 `TC-S-HW-145` |
| `KR-HANDLE-*`, `KR-MORTISE-*`, `KR-CLOSER-*`, `KR-M1-3M-*`, `KR-MZ*`, `KR-PIECE-MP-*` | 하드웨어·테이프·Mplus 부품 |

- 프레임 끝 `-B` / `-P`: B는 잼 공제 6mm, P는 7mm(Butt hinge / Pivot hinge와 대응).
- 도어 프레임 약어: SDU(Single Door Unit), PDU(Pair Door Unit), FSDU / FPDU(Frame Single / Pair Door Unit). 예 `P1B-P-C26-4054` = Pair 프레임.
- 이름 꼬리표: `(by FAC)` / `(by DIV)` = 공장 공급 / 지사 공급(Cost Code `_G` / `_D`와 같은 구분으로 보임, 확인 필요), `(for KR)` / `(for Overseas)`.
- 코드 체계 변경: 2026-04-24 KR 85건(예 `MP-DGPDU-C26N-B` → `MP-P1B-P-C26-DG-44-B`), 2026-05-07 ALTO(`AT-*`) 56건.

## 원가 코드 (Cost Code)

같은 "AAnn" 체계를 세 곳에서 쓴다. 쓰는 곳마다 뜻이 다른 코드가 있다(아래 주의).

### SO Computation 코드 (레거시 One Clestra와 같은 구성)

| 그룹 | 코드 | 뜻 |
|---|---|---|
| A | AA10 | Fab(Fabrication Cost). Σ(vp × qty) × point_value |
| A | AA11 | Plus Values |
| A | AA60 | Total points |
| B | AB10 | Transport(Local trucking) |
| C | AC20 / AC32 / AC44 | Installation / Handling / Cleaning |
| C | AC45 / AC46 / AC47 | Travelling Fees / Travelling time / Living allowances |
| D | AD01 ~ AD10 | Locks, Door closer, Auto drop seal, Sliding hardware, Glazing, Blind, Blind ACC'Y, Fabric or Film, Partition Accessories, ETC(목록 순서대로) |

- D 그룹은 코드마다 `_D`(by Division) / `_G`(by Factory)가 있다(예 `AD01_D`, `AD01_G`).
- 계산 방법은 [Sales Order](#sales-order)의 Computation 절.

### 견적(Quotation Master) 코드

| 코드 | 뜻 | 비고 |
|---|---|---|
| AA10 | 공장(Fab) | |
| AB20 | 설치(시공) | PCS 노무 코드 |
| AC40 | 유리 | |
| AB44 | 청소(Glass Cleaning Fee) | Estimate Direct Cost rate 사용, PCS 노무 |
| AC33 | 코킹(Silicone & Caulking Works) | Estimate Direct Cost rate 사용, PCS 노무 |
| AB30 | 운송(1-Ton Truck Freight) | Estimate Direct Cost rate 사용 |
| AC34 | HW(하드웨어) | |
| AD43 | 폐기물 | |
| AD41 | 예비비 | |
| AB52 | PM | PCS 4% |
| SP1 | 로열티 | PCS 2% |

- 계산 순서: aa10 → ab20 → ac40 → ab44 → ac33 → ab30 → ad43 → ad41 → ab52 → sp1 → [견적](#quotation).
- **주의**: 레거시·SO 체계의 AB10(Transport) · AC20(Installation)과 견적 체계의 AB30(운송) · AB20(설치)은 뜻이 겹친다. 일부 코드의 뜻이 체계마다 다를 수 있다 (확인 필요).

### PCS Cost Code (47행)

- 엑셀 예산서 A21:B66의 46개 코드 + SV70. 활성 19개(빨간 18개 + SV70). 전체 46개 목록은 기록에 없다.
- 기록에 나온 코드:

| 코드 | 역할 |
|---|---|
| AA10 | Fab. SO의 AA10, AA11, AA60, AD01_G ~ AD10_G를 모음 |
| AB20, AB44, AC33, AD71 | 노무 코드(야간·지방 할증 대상) |
| AB52 / SP1 | 비율 4% / 2% |
| AC34 / AC35 / AC36 / AC40 | SO D그룹 `_D` 코드를 모음(HW / Fabric·Film / Blind / Glazing) |
| AD37, AD71, AC35 | 활성 견적 마스터에 없음 → 직접 입력 |
| AE96 | 0.7%(총 매출 300M 이상 0.5%), Sales 역할만 수정. 뜻은 기록에 없음 |
| SV70 | `SALES_CODE`(매출) |

- SO → PCS 매핑과 계산 규칙은 [견적·PCS](#quotation).

## 그 밖의 코드

| 코드 | 형식·값 | 담당 |
|---|---|---|
| DHS `hw_spec_code` | `SW-{S\|P}-{TAG}`(S = Single, P = Pair). TAG 예 GEN, ASD, SEC, `GEN-2000` | [Sales Order](#sales-order) |
| 도어 태그 접두어 | `[GEN]`, `[GEN-1600]`, `[GEN-2000]`, `[ASD-SEC]`, `[SEC-6F그린룸]`, `[D1]`. 손잡이 `<LH>` / `<RH>` / `<RHR>` | [도면 작도 규칙](#drawings) |
| Product Section | Door, Leaf, Panel, Door/Leaf, Door/Leaf/Panel (+ SO 행의 Option / Price Study / Sub Contract) | [Sales Order](#sales-order) |
| Leaf 상태 | `leaf_act_status` = Active / Inactive | [Sales Order](#sales-order) |
| 유리 A / B | A = Outer, B = Inner | [Sales Order](#sales-order) |
| PBM SIZE 접두어 | `W:` Width, `CH:` Ceiling Height, `LW:` / `LH:` Leaf, `PW:` / `PH:` Panel, `OW:` / `OH:` Open | [PBM](#pbm) |
| 색상 코드 | Product Color 코드(예 `7099`, `9104`, `TR-K`, `K5025`). `TBC` = 미정. `C` 접두(예 `C9104`)의 뜻은 모름 | [Sales Order](#sales-order) |
| Opportunities status | 1-Contact, 2-Meeting, 3-Specification, 4/5-Offer, 6-Verbal Approval, 7-Won, 8-Lost, 9-Postponed, 10-Canceled | [견적](#quotation) |
| QM ID Code | 기본 코드 + `-` + 변형(예 `PC-J6`, `WC-A`, `KVSC-N`) | [견적](#quotation) |
| Formula Code Set | `{SET_NAME}`(예 `{LEAF_H_42}`). `LEAF_W_` / `LEAF_H_`, `_GIVEN_`, `SGL` / `PAIR`, `B` / `P`, `TC_` | [Formula Library](#formula-library) |

## Feedback 번호 (FB-xxxxx)

- `Feedback` doctype의 요청·버그 티켓 번호, `FB-` + 5자리. 상태 New → In Progress → (Additional Details Required) → Waiting for Approval → Resolved. `eclestra_page`로 담당 세션 inbox가 정해진다. 처리 절차는 [멀티 세션 운영 규칙](#session-protocol).

| 번호 | 내용 | 결과 | 담당 |
|---|---|---|---|
| FB-00166 | DHS에 Project Group 필드 | b682db0a, 640건 backfill | [Sales Order](#sales-order) |
| FB-00339 | Formula Library 1차·2차 수식(`base_formula`, `{BASE}`) | 2026-11-27 배포 | [Formula Library](#formula-library) |
| FB-00341 | Leaf Glazing 등 Leaf 속성을 수식 조건으로 | 2026-12-04 Resolved | [Formula Library](#formula-library) |
| FB-00344 | Keeper 조건 설정 설명 | 2026-11-30 Closed(미회신) | [PBM](#pbm) |
| FB-00349 | MPR · 계약번호 변경 시 DR 이름 따라가기 | 2026-12-03 Done | [Design Request](#design-request) |
| FB-00352 | Taicang P95 · C45 도어 Hinge Type 자동 채움 | 8ca7678d | [PBM](#pbm) |
| FB-00353 | MPR Region 7 = Oversea Project, `1V7` / `2V7` | 2026-12-02 | 이 페이지 |
| FB-00354 | SO 인쇄 "No." 칸 = PBM 번호 | | [Sales Order](#sales-order) |
| FB-00355 | PBM SIZE에 OW / OH 표시 | 73329c41 | [PBM](#pbm) |
| FB-00356 | PBM 인쇄 SIZE 칸 | 6836b9d3 | [PBM](#pbm) |
| FB-00357 | Door 색상 → Leaf 전파 | db77280d, 2026-12-03 | [Sales Order](#sales-order) |
| FB-00358 | BOM Creator `after_insert` 수정 | ca64e8f0, 2026-12-09 | [PBM](#pbm) |
| FB-00359 / 00360 | Duplicate SO: Sub No 유지 · DHS 재사용 | 3a4f7c86, 2026-12-11 | [Sales Order](#sales-order) |
| FB-00361 | `revision_no` no_copy, 기본 "00" | 5f42b69f, 2026-12-11 | [Sales Order](#sales-order) |
| FB-00362 | K.K. Job ID를 현지 ID로 | 2026-12-14 Resolved(공장 협조 후 재요청) | [Project](#project) |
| FB-00363 | Equal Leaf W Pair Leaf의 PBM 부품 누락 | 29a75f81, 2026-12-14 | [PBM](#pbm) |

## Session Board 주제 번호

- `Session Topic` doctype의 정수 id이다. 번호는 모든 보드(세션)에 공통이고, `eclestra.com/app/session-topic/<번호>`로 연다. 보드 화면은 `eclestra.com/app/private/seyong`.
- 상태: In Progress / Waiting on Seyong / Waiting on Others / On Hold / Done. 매일 00:00 KST에 각 세션이 열린 주제를 점검한다. 2026-12-04 기준 99건.
- 아래는 위키 원천 기록에 나온 번호의 색인이다. 상태와 다음 단계는 담당 페이지에 있다.

| 번호 | 보드 | 주제 | 담당 |
|---|---|---|---|
| 1 | Wiki | Item QR 수정 커밋 | [포장·QR](#packing-qr) |
| 2 | Wiki | Job ID 대상에서 Crissier / UK 제외 | 이 페이지 |
| 3, 4, 47, 111, 116 | QR | 태블릿 ± 버튼, QR 개선 4건, 삭제 이력, 중복 입력, 태블릿 한자 깨짐 | [포장·QR](#packing-qr) |
| 5, 6, 9, 62, 92 | Photo | AI 태그 검토·권한, 앨범 연결, Disclosure 숨김, KC 원본 차단 | [프로젝트 사진](#project-photo) |
| 10, 13, 14, 44, 53, 77, 87, 97, 103, 107, 110, 120, 121 | Project & Project Group | `-X` 그룹, Industry, 영업 이니셜, contract 047 중복, SO Scan 신규 Project, 레퍼런스, MPR 기준 정정, MPR 잠금, Work Schedule, 임시 계약번호, Fabrication 연결, 숫자 MPR, K.K. 재매핑 | [Project](#project) |
| 15, 16 | Main 등 | Department 편집 권한, Site Check 권한 | [계정·권한·HR](#permissions) |
| 24, 95, 99, 122 | Sales Order | 오래된 미결 4건, Product Section 정리, Leaf TBC 색상, 선제작 시트 | [Sales Order](#sales-order) |
| 76 | Main 등 | CSO item_type 구분 | [Sales Order](#sales-order) |
| 28, 29, 52, 84, 100, 123 | PBM | Keeper 설명, 추가 제안, 버튼 속도, Door Cover 힌지 홀, BMP 메일 조건, PBM-TC-26-200 재생성 | [PBM](#pbm) |
| 32, 54 | Main / Photo | encryption_key 이력, NAS CVE 점검 | [보안 원칙](#security) |
| 33, 106 | Drawings management | Detail Drawing, Item DXF 미커밋 | [도면 자동화](#drawing-automation) |
| 35, 36, 48 | Design Request | so_status, 개선 제안 7건, DR 이름 따라가기 | [Design Request](#design-request) |
| 37, 38, 49, 63, 82 | One Clestra 등 | CSO 이관 계획, gumi 보존, 이관 승인, SO Scan 쓰기 범위, Connections 건수 | [One Clestra](#one-clestra) |
| 61 | Wiki | Formula Library 위키 | [Formula Library](#formula-library) |
| 64 | Main 등 | Project Disclosure 기준 | [Project](#project) |
| 65 ~ 73, 75, 79, 80, 81 | Quotation | 견적 마스터·PCS 결정 주제 | [견적](#quotation) |
| 78, 112 | Main | Doctype별 CSS 통일, iPhone 파비콘 | [서버·배포 운영](#server-ops) |
| 89, 119 | Wiki / Main | accounting-kr 위키, Payment Approval | [회계](#accounting) |
| 93 | Wiki | 팀 월간 보고 위키 | [기존 eClestra 위키](#wiki-existing) |
| 105 | Clea | AI Image Generation 이관 | [Clea·AI](#clea-ai) |
| 113 | Clea | Chris 피드백 반영 | [마케팅](#marketing) |

## 레거시 One Clestra 번호

| 항목 | 형식 | 예 |
|---|---|---|
| 프로젝트 등록번호(Reg Number) | `PRJYYYYMM-NNNN` | `PRJ202607-0053`. eClestra `project_year`의 원천 |
| 주문 번호(Order No) | `MPR.JobID.Contract.Sub.Serial-Rev` | `3K0.01985.003.001.01184-00 (CHKORGUMI)` — 괄호는 회사·공장 표기로 보임 (확인 필요) |
| 프로젝트 목록의 Job ID | MPR + Job ID + Contract No, 11자리 | `3K001985003` |
| 수주서 | `SOR{YYYYMM}-{####}` | `SOR202607-0040` |
| 프로젝트 상태 | Sales Lead → Running(Meeting / Proposal / Quotation) → Win - Contract | |
| SO 유형 | Sales Order / 설계요청 / Pre Sales Order | |

- 레거시 화면·팝업 구성은 [One Clestra 레거시 이관](#one-clestra).

## 결정 이력

- 2026-04-24 — KR Item 코드 85건을 새 체계로 변경(예 `MP-DGPDU-C26N-B` → `MP-P1B-P-C26-DG-44-B`), BOM · Formula Library 일괄 갱신 — 신규 코드 체계.
- 2026-05-07 — ALTO(`AT-*`) Item 코드 56건 변경 — 같은 이유.
- 2026-05-10 — `Item.item_code` unique 해제 — 회사별 Item 분리.
- 2026-08-07 — 위키 Job ID 국가표에서 France · USA 제거, Singapore 6 추가 — 사용자 지시(코드에는 7 · 8 유지).
- 2026-08-13 — Item 코드 prefix 전면 통일 `item_code = name = {abbr}-{pure}` — PBM · Formula가 prefixed 리터럴을 요구하고, 깨져 있던 sub_contract SO 경로를 고치기 위해.
- 2026-11-27 — Clestra Crissier / UK는 Job ID 대상에서 제외 — 사용자 결정(Wiki 보드 2).
- 2026-12-02 — MPR Region 7 = Oversea Project 추가, `1V7` / `2V7` 생성(FB-00353) — 해외 프로젝트 구분.
- 2026-12-03 — Project ID를 MPR 칸 기준으로 정정(10 + 18건 rename) — 보드 87 결정.
- 2026-12-03 — 같은 이름 계열 DR은 작성 순서대로 -01, -02를 다시 매김(5건 rename) — 사용자 지시.
- 일자 확인 필요 — Project 이름을 `PRO-{division}-YY-###`에서 `PROJ-{mpr}-{job}-{contract}-###`로 변경(구 192건 유지) — MPR · Job · Contract 기반 ID 통일.

## 미결 사항

- [ ] 2026-12-14 — MPR 2번째 글자 F: eClestra는 France(CIC), 레거시 화면은 USA — 확인 필요
- [ ] 2026-12-14 — MPR 1번째 자리: Clean Room · Interior의 숫자, 레거시 `7K0` = AS - Clean Room 관찰과 7 = Dealer의 관계 — 확인 필요
- [ ] 2026-12-14 — Region 숫자 1~6과 중국 도시 선택지의 대응 — 확인 필요
- [ ] 2026-12 — 미등록 MPR `1V0`, `3U0` 등록 — 확인 필요 (보드 #53)
- [ ] 2026-12 — 2번째 자리가 숫자인 MPR Project 7건 — 미결 (보드 #120)
- [ ] 2026-12 — Job ID 미배정 `-X` 그룹 5개 — 미결 (보드 #10)
- [ ] 2026-12-14 — K.K. Job ID 재매핑 12건 — Waiting on Others (보드 #121)
- [ ] 2026-12 — 임시 계약번호 P / L 표기 — 미결정 (보드 #107)
- [ ] 2026-12-13 — `CHI-26/`와 `PCS-XXXX`의 의미 — 대기 (보드 #80)
- [ ] 2026-12-14 — Project Group live autoname, Clestra Quotation live naming, SO Archive Index 이름 형식, QRL / 해시 중 Item QR 실제 이름 — 확인 필요
- [ ] 2026-12-14 — 회사 약어 `KK`, `SPD`, `IN`의 정확한 회사 — 확인 필요
- [ ] 2026-12-14 — PCS Cost Code 46개 전체 목록과 AE96의 뜻, 레거시 AC20 / AB10과 견적 AB20 / AB30의 뜻 차이 — 확인 필요
- [ ] 2026-12-08 — 색상 코드 `C` 접두의 뜻 — 확인 필요

## 관련 페이지

- [Project · Project Group · Job ID](#project) — Job ID 배정, 계약번호 잠금, MPR 변경 연쇄
- [Clestra Sales Order](#sales-order) — SO 이름, revision, Computation
- [견적·PCS](#quotation) — Quotation Master 코드, PCS 매핑
- [Design Request](#design-request), [PBM](#pbm), [포장·QR](#packing-qr)
- [Item](#item) — Item 이름과 rename 규칙
- [용어집](#glossary), [데이터 모델](#data-model), [One Clestra 레거시 이관](#one-clestra)

## 출처

- "Project & Project Group" 세션 (2026-11-12 ~ 2026-12-14) — Job ID prefix, MPR 구조, 문서 ID 형식
- "Sales Order" 세션 (2026-08-25 ~ 2026-12-14), "Quotation" 세션 (2026-11-30 ~ 2026-12-14) — SO 이름, Cost Code, PCS Cost Code
- "Wiki" 세션 (2026-07-30 ~ 2026-12-14) — project-codification, job-id 위키 페이지
- "Photo" 세션 (2026-11-26 ~ 2026-12-14) — MPR 분포, `DIVISION_MPR`
- "eClestra Main" 세션 (2026-12-03 ~ 2026-12-14) — 회사 / MPR 표, `DIVISION_OF`, Feedback · Session Topic
- "PBM (Project Billing Master)" 세션, "QR" 세션 (2026-11-30 ~ 2026-12-14) — PBM · BMP · PPL 이름, SIZE 접두어, Item 이름 확인
- "Formula Library" 세션 (2026-10-16 ~ 2026-12-14) — FB-00339 / 00341
- "Drawings management" 세션 (2026-11-23 ~ 2026-12-14), "Design Request" 세션 (2026-11-27 ~ 2026-12-14) — DR 이름, 도어 태그, 견적 원가 코드
- GitHub `unspaces/clestra_app` (코드 기준 `9d1ae84`) — doctype autoname, MPR Code 선택지, Item 패치
- 아티팩트 "ONE CLESTRA — Sales Order" — https://claude.ai/artifact/HmPdGr9YA2VP7wSDBfpLyV (2026-07-31)
- 아티팩트 "ONE CLESTRA — Project" — https://claude.ai/artifact/DqDfuJbuPYzTE3Ez2BoiQF (2026-07-31)
- 아티팩트 "item_reversal_plan.md" — https://claude.ai/artifact/LYJrJ9qRAmPv8g7SEt83S6 (2026-08-13)
- 아티팩트 "Korea 하드웨어 Item 매핑 검토" — https://claude.ai/artifact/2Uuxodr8vZ7cNWvL65TnvE (2026-09-28)
- 아티팩트 "Formula Code Sets" — https://claude.ai/artifact/M6AF1e2guyqSnrKZkgp5GF (2026-09-10)
