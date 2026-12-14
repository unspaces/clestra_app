# 전체 데이터 모델 (clestra_app)

> **요약** eClestra는 Frappe v15 / ERPNext 위의 앱 `clestra_app`(사이트 `eclestra`)이다. 이 페이지는 모듈, 커스텀 DocType 전체 목록, Link 관계, 문서 ID, hooks, 웹 라우트, API, 패치를 한곳에 모은 참조표다.
> 먼저 알아 둘 것: ① 목록의 기준은 **repo 스냅샷(코드 기준선 2026-05-15)** 이다. live bench는 그 뒤 수백 커밋이 더 있어 DocType이 훨씬 많다(아래 "live에만 있는 DocType"). ② 핵심 축은 Item ↔ 속성 마스터 ↔ Project(Project Group · Job ID · MPR) ↔ Clestra Sales Order → PBM → QR·포장이다. ③ Custom Field·Property Setter는 fixtures가 아니라 패치로만 관리한다.

## 이 페이지의 기준: repo 스냅샷과 live bench는 다르다

| 구분 | 내용 |
|---|---|
| repo 스냅샷 | 커밋 32개(2026-02-06 "Complete Snapshot" ~ 2026-12-14). HEAD 781fd30(2026-12-14)은 위키 뷰어 추가뿐이고, **마지막 코드 커밋은 9d1ae84(2026-05-15, ERPNext Wave 14)** |
| live bench | `/home/frappe/frappe-bench/apps/clestra_app`, 브랜치 `main`(2026-12-07부터). 그 전 실제 작업은 `zone-child-table-migration` 브랜치(main보다 674커밋 앞섬, 지금은 동결) |
| GitHub | 12-07 이전 GitHub `main`은 04-23, 서버 `main`은 05-15에 멈춰 있었다. 12-07에 서버 브랜치를 `main`(7e10f1d7)으로 바꾸고 push |
| 표기 | 이 페이지에서 "(live)"는 세션 기록으로만 확인한 live 전용 사항. 필드 수·autoname은 repo JSON 기준 |

- repo에만 기대면 틀리는 대표 예: CSO는 repo에서 submittable이 아니지만 live는 Submit / Cancel / Amend + 승인 워크플로를 쓴다. Item은 repo의 rename 훅이 접두어를 떼지만 live는 `item_code == name`이다([Item](#item)).
- 개발 규칙(브랜치, 커밋, reload-doc)은 [서버·배포 운영](#server-ops), [멀티 세션 운영 규칙](#session-protocol).

## 모듈

| 모듈 | repo 폴더 | 역할 · 대표 DocType |
|---|---|---|
| Clestra App | `clestra_app/clestra_app` | 공통 마스터·기타 46개: Product Color, Formula Library, Print Group, Zone, VP Rate, QBOM Creator, Project References, Site Check(중복), MPR Code(중복). live: Project Photo, Formula Code Set, Session Topic, Whats New |
| Clestra Selling | `clestra_selling` | 영업 20개: Clestra Sales Order, Design Request, Door Hardware Spec, Clestra Quotation, Quotation Master. live: Item Bundle, Sales Order Formula, Cost Code |
| Clestra Manufacturing | `clestra_manufacturing` | 생산 24개: Project Billing Master, QR Item Lookup, Project Packing List, Selection Library, VP Management, MPR Code. live: QR Label, Packing Package, Label Printer |
| Clestra Project | `clestra_project` | Job ID, Project Group |
| Clestra Buying | `clestra_buying` | Glass Blind Purchase Order, Estimate Glass Costing |
| Clestra CRM | `clestra_crm` | Opportunities |
| Site Operations | `site_operations` | Site Check, Inspection, Inspection List Builder, Finish Material List Builder |
| Items | `items` | Sub Item |
| Clestra Quotation (live) | `clestra_quotation` | PCS, PCS Cost Code. Quotation 세션 기록상 Clestra Quotation·Quotation Master도 이 모듈(확인 필요) |
| One Clestra (live) | `one_clestra` | SO Scan, One Clestra SO, OC Hardware Spec, One Clestra Signature |
| Clestra Bot (live) | – | Clea 채팅: Conversation, Message, Tool Call, Settings, Pending Action |
| Accounting KR (live) | – | 한국 회계 DocType 26개(`KR ` 접두어) — [회계](#accounting) |

- `google_api` 폴더에는 `google_api.py`만 있고 DocType JSON은 없다.
- 같은 이름 DocType 폴더가 두 모듈에 있다: **MPR Code**(Clestra App + Clestra Manufacturing; live는 Manufacturing 사용), **VP Management**(Clestra App은 submittable), **Site Check**, **Inspection Items**, **Inspection List Builder**(Clestra App + Site Operations). 정리 필요.

## 핵심 축과 흐름

```
Company ─┬─ Project Group ─(job_id)─ Job ID
         │      └─(project_group_id)─ Project ─(mpr)─ MPR Code
         │                              ├─ Design Request ─ Design Request Product
         │                              ├─ Clestra Sales Order ─ Sales Order Finished Items / Sales Order Zone ─ Zone
         │                              ├─ Door Hardware Spec
         │                              └─ Project Billing Master (sales_order) ─ PBM Item / Sub Item / Product Cover
         │                                    ├─ QR Item Lookup (pbm) ─ QR Item Detail
         │                                    └─ Project Packing List (pbm_items) ─ Packing List Detail / Pallet
         └─ Item (company 필수) ─ Product Color · Print Group · Selection Library · Product Thickness
```

- 업무 순서: 마스터(Item, 속성) → [Project](#project) → [Design Request](#design-request) → [Clestra Sales Order](#sales-order) → [PBM](#pbm) → [포장·QR·라벨](#packing-qr). 전체 흐름은 [전체 업무 흐름](#flow).
- ERPNext 표준 Item Variant는 쓰지 않는다. 속성은 Custom Field + Link 마스터([Item 속성·하드웨어 매핑](#item-attributes)).

## Link 관계 (피참조 횟수 순)

repo DocType JSON의 Link 필드를 다시 센 값(Custom Field 제외).

| 피참조 DocType | 참조 수 | 참조하는 DocType |
|---|---|---|
| Item | 21 | CSO 행(Sales Order Finished Items, …New), Design Request Product, PBM Item, PBM Sub Item, Panel Cover, Door Summary, QR Item Detail, Packing List Item, Conditional Color Rules, Quotation Master, QBOM Creator / Creator Item / Explosion Item / Item, Clestra Quotation Item / Child, VP Management, VP BOM, VP Summary, VP Caculated Data |
| Company | 19 | CSO, Clestra Quotation, Design Request, PBM, Project Group, Formula Library, Quotation Master, Quotation Value Settings, VP Management, VP Rate, Project References, QBOM Creator, Opportunities, Company Multiselect, Estimate Direct Cost, Estimate Glass Costing, Glass Blind PO, Inspection, Site Check |
| Project | 17 | CSO, CSO 행(+New), Sales Order Zone, Zone, Design Request, Door Hardware Spec(+Child), PBM, QR Item Lookup, Project Packing List, Packing List Pallet, Production Order No, QBOM Creator, Glass Blind PO, Inspection, Site Check |
| Selection Library | 13 | CSO, CSO 행(+New), Sales Order Zone, Zone, Design Request Product, Door Hardware Spec, PBM Item, PBM Sub Item, Quotation Master, Clestra Quotation Item, Estimate Glass Costing, Glass Blind PO |
| Product Color | 12 | CSO 행(+New), Sales Order Zone, Zone, Design Request Product, Door Hardware Spec Child, Door Summary, Panel Cover, PBM Item, PBM Sub Item, Conditional Color Rules, Product Color Multiselect |
| UOM | 10 | CSO 행(+New), PBM Item / Sub Item, Panel Cover, Quotation Master, QBOM Creator / Creator Item / Item, Estimate Direct Cost |
| Warehouse | 8 | CSO(`set_warehouse` = Factory), Design Request, PBM, PBM Item / Sub Item, QBOM Creator / Creator Item / Item |
| User | 8 | CSO, Design Request, PBM, QR Item Lookup, Glass Blind PO, Inspection, Opportunities, Site Check |
| Zone | 6 | CSO, CSO 행(+New), Sales Order Zone, PBM Item, Glass Purchase Order Table |
| Door Hardware Spec | 6 | CSO 행, Design Request Product, Door Hardware Spec(템플릿), Door Summary, PBM Item, PBM Sub Item |
| Customer / Currency | 5 / 5 | CSO, Design Request, Opportunities, Project Group, Project Packing List / CSO, Clestra Quotation, Design Request, Opportunities, QBOM Creator |
| Country / Product Thickness | 4 / 4 | CSO, Design Request, PBM, Applicable Country Multiselect / CSO 행, Design Request Product, PBM Item, PBM Sub Item |
| Project Billing Master | 3 | QR Item Lookup(unique), Packing List PBM Item, Packing List Item |
| Formula Library | 3 | Quotation Master, Quotation Cost Code Item, VP BOM (+ BOM / BOM Creator 치수 Custom Field 17개) |
| Clestra Sales Order / Job ID | 2 / 2 | PBM, Zone / PBM, Project Group |

- **Data + fetch_from(Link 아님)**: CSO·DR의 `mpr`, `job_id`, `contract_no`. Project의 `mpr`(Link MPR Code), `project_group_id`(Link Project Group), `job_id`(fetch)는 Custom Field라 위 표에 없다.
- PBM Item의 `sales_order`는 **표준 Sales Order**를 가리킨다(CSO는 PBM 헤더 `sales_order`).
- `job_id` 복사본(자동 갱신 안 되는 곳 포함) 목록과 Job ID 변경 주의는 [Project](#project).

## 주요 문서 ID 형식

| 문서 | 형식 | 예 |
|---|---|---|
| Item | `{company_abbr}-{item_code}` | `KR-MP-P1B-P-C26-DG-44-B` |
| Project | `PROJ-{mpr}-{job_id}-{contract_no}-###` (훅 `utils.project_naming.autoname`, 빈 값 `X`) | `PROJ-1K0-02373-000-001` |
| Project Group | repo `format:{job_id}-{project_group_name}` / live 회사 접두 형식 | `KR-CIC-02393` |
| Clestra Sales Order | `SO-{mpr}-{job_id}-{contract_no}-{sub_no ###}-{serial_no #####}-{revision_no ##}` | `SO-3J0-00149-121-001-12067-01` |
| Design Request | (live) `DR-{mpr}-{job}-{contract}-{nn}` | `DR-1K0-02386-000-01` |
| Project Billing Master / BMP | `PBM-.company_abbr.-.YY.-.###` / `BMP-…` | `PBM-TC-26-200`, `BMP-KR-26-161` |
| Door Hardware Spec | `{project}-{hw_spec_code}-##`, 템플릿 `TPL-{template_name}` | `NETFLIX SEOUL-SW-S-GEN-01` |
| Zone | `format:{zone_name}-{project_name}-{product_type}-{so_ref}` | |
| QR Item Lookup | repo `format:QRL-{pbm}` / live 해시 | |
| Project Packing List (live Packing QR) | `PPL-{project}-{####}` | `PPL-PROJ-1J0-30560-001-001-0106` |
| Packing List Pallet | `PLT-.#####` | |
| Quotation Master / Clestra Quotation | `QP-{id_code}-{YY}{MM}` / `naming_series:` | `QP-MP-<ID>-YYMM`, `QTN-26-09-28-1` |
| VP Management / VP Rate | `{product_name}-{YY}{MM}{DD}` / `{code}-{company_abbr}-{YY}-{MM}` | |
| Glass Blind PO | `PO-.order_item_code.-.company_abbr.-.YY.-.###` | |
| Site Check / Inspection | `Site Check-.proj_name.-.##` / `{inspection_type}-{proj_name}-{##}` | |
| (live) OC Hardware Spec / Work Schedule / PCS | `OCHW-#####` / `WS-.YY.-.####` / `PCS-.YY.-.####` | |

- 각 코드 구성 요소(MPR, Job ID 국가 prefix, Sub/Serial/Revision)의 뜻은 [코드·ID 체계](#codes).
- `format:` autoname에 `#`을 쓰면 모든 DocType이 `tabSeries` 카운터 하나(key `''`)를 공유한다. 자기 카운터가 필요하면 `PREFIX-.YYYY.-.#####` 형식을 쓴다.

## 커스텀 DocType 전체 목록 (repo JSON 103개)

표기: T = child table, S = submittable, Tree = 트리. 필드 수는 레이아웃 필드 포함. autoname이 빈 칸이면 hash 또는 컨트롤러 autoname.

### Clestra App (46)

| DocType | 구분 | autoname | 필드 | 주요 Link / [Table] |
|---|---|---|---|---|
| Additional Features | | `field:option` | 1 | |
| Additional Features Multiselect | T | | 1 | Additional Features |
| Applicable Country Multiselect | T | | 1 | Country |
| Color Multiselect | T | | 1 | Color |
| Condition Formula Detail | T | | 4 | Formula Library 조건 행 |
| Conditional Color Rules | T | | 5 | Item, Product Color |
| Costing Rate | | `format:{type}-{rate}-{start_date}` | 9 | |
| Door Combi | | | 1 | |
| Door Combi Multiselect | T | | 1 | Door Combi |
| Door Type | T | | 5 | Site Check 체크리스트 |
| Final Product | Tree | | 10 | Final Product, [Sub Assembly] (초기 설계용, 확인 필요) |
| Finish Material Details | T | | 6 | |
| Formula Library | | `field:formula_name` | 12 | Company, [Condition Formula Detail] |
| Hardware Options | | `field:name1` | 4 | |
| Inspection Items | T | | 15 | (Site Operations와 중복) |
| Inspection List Builder | | `inspection_type` | 4 | [Inspection Execution Items] (중복) |
| Inspection list | | | 3 | |
| Item Image | T | | 8 | 참조처 없음 |
| MPR Code | | `field:mpr` | 7 | (Manufacturing과 중복) |
| Multiple Print Group | T | | 5 | Print Group |
| Panel Type | | `field:panel_type` | 1 | |
| Panel Type Multiselect | T | | 1 | Panel Type |
| Pricing Variable | T | | 7 | |
| Print Group | | `field:cat_name` | 2 | |
| Product Color | | `field:color` | 7 | Color, [Conditional Color Rules] |
| Product Color Multiselect | T | | 1 | Product Color |
| Product Features | T | | 6 | |
| Product Name | | `field:naming_series` | 5 | |
| Product Options | T | | 1 | Product Type Checklist |
| Product Thickness | | `field:thk` | 3 | |
| Product Type Checklist | T | | 10 | |
| Product Type Multiselect | T | | 1 | Product Name |
| Product Type Table | T | | 1 | Product Name |
| Project References | | `field:proj_name` | 21 | Company, [Door Combi / Color / Panel Type / Additional Features / Product Type Multiselect] |
| Project Summary Table | T | | 11 | |
| QBOM Creator | S | `prompt` | 40 | Item, Item Group, Project, Price List, VP Management, [QBOM Creator Item] |
| QBOM Creator Item | T | | 31 | Item, Item Group, Warehouse, UOM |
| QBOM Explosion Item | T | | 12 | Item |
| QBOM Item | T | | 32 | Item, Quotation Master |
| RPS | | | 3 | 사내 이벤트 기록 |
| RPS Mania | | `RPSMANIA-.category.-.name1.-.##.` | 4 | 사내 이벤트 |
| Site Check | S | `Site Check-.proj_name.-.##` | 76 | Project, 체크리스트 child 4종 (중복) |
| Sub Assembly | T | | 6 | Final Product |
| VP Management | S | `format:{product_name}-{YY}{MM}{DD}` | 19 | [VP BOM], [VP Dimension Definition], [VP Caculated Data] (중복) |
| VP Rate | | `format:{code}-{company_abbr}-{YY}-{MM}` | 11 | Company |
| Zone | | `format:{zone_name}-{project_name}-{product_type}-{so_ref}` | 36 | Project, Selection Library, Clestra Sales Order, Product Color |

### Clestra Selling (20)

| DocType | 구분 | autoname | 필드 | 주요 Link / [Table] |
|---|---|---|---|---|
| Clestra Quotation | S | `naming_series:` | 122 | Price List, Tax Category, Incoterm, [Clestra Quotation Item], [Sales Taxes and Charges] … |
| Clestra Quotation Child | T | | 6 | Item |
| Clestra Quotation Item | T | | 44 | Item, Quotation Master, VP Rate, Selection Library |
| Clestra Sales Order | (live S) | `format: SO-{mpr}-{job_id}-{contract_no}-{sub_no}-{serial_no}-{revision_no}` | 153 | Project, Selection Library, VP Rate, Customer, Zone, [Sales Order Finished Items], [Sales Order Zone] |
| Design Request | | (live `DR-…`) | 73 | Project, Customer, [Design Request Product] |
| Design Request Door | T | | 18 | |
| Design Request Glass | T | | 7 | |
| Design Request Paint | T | | 8 | |
| Design Request Product | T | | 136 | Product Color, Selection Library, Door Hardware Spec, Item, Product Thickness |
| Design Request Size | T | | 7 | |
| Door Hardware Spec | | `format:{project}-{hw_spec_code}-{##}` | 84 | Door Hardware Spec(템플릿), Project, Selection Library |
| Estimate Direct Cost | | `EDC-.expense_item.-.comp_abbr.-.YY.-.MM.-.#.` | 18 | Company, UOM |
| Estimate Installation Cost | | `format:EST-INST-{item_code}-{YY}-{MM}` | 8 | |
| Option Master | | | 7 | |
| Quotation Cost Code Item | T | | 4 | Formula Library |
| Quotation Master | | `format:QP-{id_code}-{YY}{MM}` | 157 | Item, Formula Library, Selection Library, Quotation Value Settings, [Quotation Cost Code Item], [QBOM Item], [Clestra Quotation Child] |
| Quotation Value Settings | | `QVS-.door_set_type..door_open_type..category.-.YY.-.##` | 12 | Company |
| Sales Order Finished Items | T | | 133 | Item, Selection Library, Door Hardware Spec, Product Thickness, Zone, Project, Product Color |
| Sales Order Finished Items New | T | | 62 | 축약 신규 버전(사용 여부 확인 필요) |
| Sales Order Zone | T | `hash` | 28 | Project, Zone, Product Color, Selection Library |

### Clestra Manufacturing (24)

| DocType | 구분 | autoname | 필드 | 주요 Link / [Table] |
|---|---|---|---|---|
| Door Hardware Spec Child | T | | 87 | Product Color, Project |
| Door Summary | T | | 77 | Item, Door Hardware Spec, Product Color |
| Grid Test | | | 1 | [Project Billing Master Sub Item] (시험용) |
| MPR Code | | `field:mpr` | 7 | live 사용본 |
| Packing List Detail | T | | 19 | Data만 (item_qr_token, pallet_no …) |
| Packing List Item | T | | 10 | Item, Project Billing Master |
| Packing List PBM Item | T | | 8 | Project Billing Master |
| Packing List Pallet | | `format:PLT-.#####` | 17 | Project Packing List, Project, [Packing List Item] (구 구조로 보임) |
| Panel Cover | T | | 39 | Product Color, Item, UOM |
| Product Cover | T | | 29 | Product Name |
| Production Order No | | | 10 | Project |
| Project Billing Master | | `PBM-.company_abbr.-.YY.-.###` | 74 | Company, Project, Job ID, Clestra Sales Order, [PBM Item], [PBM Sub Item], [Product Cover] |
| Project Billing Master Item | T | | 136 | Item, BOM, Sales Order, Material Request, Product Color, Selection Library, Product Thickness, Zone … |
| Project Billing Master Sub Item | T | | 235 | Item, BOM, Supplier, Purchase Order, Product Color, Selection Library, Item Group … |
| Project Packing List | | `format:PPL-{project}-{####}` | 25 | Project, Customer, [Packing List PBM Item], [Packing List Detail] |
| QR Item Detail | T | | 22 | Item |
| QR Item Lookup | | `format:QRL-{pbm}` | 10 | Project Billing Master(unique), Project, [QR Item Detail] |
| Selection Library | | `field:opt_value` | 7 | [Product Type Multiselect] |
| VP BOM | T | | 5 | Item, Formula Library |
| VP Caculated Data | T S | | 12 | Item |
| VP Dimension Definition | T | | 25 | |
| VP Management | | `format:{product_name}-{YY}{MM}{DD}` | 33 | Item, Company, [VP BOM], [VP Dimension Definition], [VP Caculated Data], [VP Summary], [VP Table] |
| VP Summary | T | | 11 | Item |
| VP Table | T | | 9 | |

### Clestra Project (2) · Clestra Buying (3) · Clestra CRM (2) · Items (1) · Site Operations (5)

| DocType | 모듈 | 구분 | autoname | 주요 Link / [Table] |
|---|---|---|---|---|
| Job ID | Clestra Project | | `field:job_id` | 필드 1개(job_id) |
| Project Group | Clestra Project | | `format:{job_id}-{project_group_name}` | Company, Job ID, Address, Customer |
| Estimate Glass Costing | Clestra Buying | | `format:{supplier_name_abbr}-{glass_type}-{thk}T-{YY}{MM}` | Supplier, Selection Library, Company |
| Glass Blind Purchase Order | Clestra Buying | | `PO-.order_item_code.-.company_abbr.-.YY.-.###` | Project, Supplier, Selection Library, [Glass Purchase Order Table] |
| Glass Purchase Order Table | Clestra Buying | T | | Zone |
| Company Multiselect | Clestra CRM | T | | Company |
| Opportunities | Clestra CRM | | | Customer, User, Currency, [Company Multiselect] (34필드) |
| Sub Item | Items | | | Sales Order Item(표준 SO 하위품목) |
| Finish Material List Builder | Site Operations | | `field:finish_list_name` | [Finish Material Details] |
| Inspection | Site Operations | S | `{inspection_type}-{proj_name}-{##}` | Project, Inspection List Builder, [Product Type Checklist], [Inspection Items] |
| Inspection Items | Site Operations | T | | |
| Inspection List Builder | Site Operations | | `inspection_type` | [Inspection Items] |
| Site Check | Site Operations | S | `Site Check-.proj_name.-.##` | Project, [Product Type Checklist], [Product Features], [Door Type], [Finish Material Details] |

- 각 DocType의 필드 설명은 담당 페이지에 있다: [Item 속성·하드웨어 매핑](#item-attributes)(속성 마스터), [Clestra Sales Order](#sales-order), [Design Request](#design-request), [PBM](#pbm), [포장·QR·라벨](#packing-qr), [견적](#quotation), [Formula Library](#formula-library), [Project](#project).

## live에만 있는 DocType

세션 기록으로 확인한 것. repo에는 JSON이 없다.

| 영역 | DocType | 비고 |
|---|---|---|
| 운영·협업 | Feedback(`FB-#####`), Session Topic, Whats New | 요청 티켓·세션 보드·변경 소식([멀티 세션 운영 규칙](#session-protocol)) |
| 프로젝트 | Work Schedule(`WS-.YY.-.####`, 41건), Fabrication Schedule, Production Schedule | [Project](#project) |
| One Clestra 이관 | One Clestra SO(`SOR…`), OC Hardware Spec(`OCHW-#####`, 5,377건), SO Scan(19,211건), SO Archive Index, One Clestra Signature | [One Clestra 레거시 이관](#one-clestra) |
| 영업·견적 | PCS, PCS Cost Code(47행), Sales Order Formula(`field:item_code`), Item Bundle(759건), Cost Code, Exchange Rate Hedge, Clestra Commercial Invoice, Service Request | [견적](#quotation), [Clestra Sales Order](#sales-order) |
| 수식 | Formula Code Set, Formula Variable | [Formula Library](#formula-library) |
| 생산·포장 | Billing Master Preview(BMP, PBM 하위 클래스), Packing QR(`PPL-PROJ-…`), Packing Package(+ Packing Package Item), Packing Pallet(T), QR Label(400건), Label Printer, Label Print Job, Item BOM Alias | [PBM](#pbm), [포장·QR·라벨](#packing-qr) |
| 설계·도면 | Drawing Type, Detail Drawing(PR #1, 병합 확인 필요), Part Drawing / Assembly Drawing / Matched Part Instance(Drawing Matcher 브랜치), Drawing Annotation(확인 필요) | [도면 자동화](#drawing-automation) |
| 사진 | Project Photo(30,312장) | [프로젝트 사진](#project-photo) |
| Clea·AI | Clestra Bot Conversation / Message / Tool Call / Settings(Single) / Pending Action, AI Image Generation / AI Image Result 등 3개 | [Clea·AI](#clea-ai) |
| 마케팅 | Marketing Post, Marketing Post Slide(T), Marketing Settings, Social Media Campaign, Marketing User, Instagram Settings(Single) | [마케팅](#marketing) |
| IT·조직 | M365 Account Request, Department Member(확인 필요), Worldcup Nickname / Bet / Chat | [계정·권한·HR](#permissions) |
| 회계 | Accounting KR 26개(KR Accounting Settings, KR Account, KR Voucher / KR Voucher Line, KR Partner …) | [회계](#accounting) |

### repo와 live가 다른 기존 DocType

| DocType | repo | live |
|---|---|---|
| Item | rename 훅이 `{abbr}-` 제거 | `item_code == name`(15,286건), Custom Field `drawing_dxf`, `custom_painted`, 도어 속성(`frame_code`, `door_leaf_thk`, `frame_hinge_type`, `transom`), `leaf_glazing` |
| Clestra Sales Order | submittable 아님 | Submit / Cancel / Amend, 워크플로 Draft → Approved, Amend 시 revision +1 |
| Sales Order Finished Items | `product_section`에 Option / Price Study / Sub Contract | `item_type` 필드 추가 |
| Design Request | autoname 없음, child Design Request Product | `DR-…` 이름, "Design Request Finished Items" 언급(확인 필요) |
| Project Group | `{job_id}-{project_group_name}` | 회사 접두 이름, `from_oracle_migration` |
| Project | Custom Field 17개 | + `oc_project_name`, `project_year`, `disclosure`, `industry`, `reference_link`, `reference_remark` |
| MPR Code | Region 8종 | + "Oversea Project"(코드 3번째 자리 7) |
| Door Hardware Spec | – | Project Group 필드(2026-11-27) |
| Formula Library | 12필드 | 15필드: `pbm_only`, `base_formula`, `derived_expression`, `track_changes = 1` |
| QR Item Lookup | `QRL-{pbm}` | 이름은 해시 |
| Project Packing List | PPL + Packing List Pallet | Packing QR + Packing Package + Packing Pallet(Bottom-up 모드) — 이름 변경 여부 확인 필요 |
| Clestra Quotation | Clestra Selling 모듈 | Clestra Quotation 모듈(확인 필요), 행에 `zone`, `zone_ch`, `section_length`, `door_group`, `door_part` 등 |
| BOM Item | – | Check 조건 필드 `equal_leaf_w`, `disassembled` |
| Glass Blind PO | – | `job_id` fetch |

- live 전용 코드: `utils/codification.py`(Job ID 배정), `utils/project_naming.py`(계약번호 자동 부여·잠금), `utils/clea.py`(Clea 명의 쓰기), `utils/boot.py`(`clestra_is_korea`), `formula_review.py`, `api/formula_helper.py`, `package_api.py`, `pack.py`, `zebra_print.py`, `packing_qr.py`, `drawing_converter`, 모듈 `one_clestra`.
- 권한: 2026-12-03부터 Clestra DocType 27개가 Custom DocPerm으로 바뀌었다 → `/app/permission-manager`에서만 변경. 새 DocType을 만들면 KC Auditor 행을 추가한다([계정·권한·HR](#permissions)).

## 표준 DocType 확장 (Custom Field · Property Setter)

| 대상 | 내용 | 패치 |
|---|---|---|
| Item | Custom Field 38개 + `item_code.unique = 0` — [Item](#item) | `add_item_custom_fields`, `add_item_dimension_rule_from_vp` |
| Project | Custom Field 17개(`project_group_id`, `mpr`, `job_id`, `contract_no` …) — [Project](#project) | `add_project_custom_fields`, `set_project_job_id_fetch_from` |
| BOM Creator / BOM Creator Item | Custom Field 80 / 78개: 치수 필드 17개 → Link Formula Library, 하드웨어 → Link Selection Library, `color`·`leaf_color` → Product Color, `hw_options`·`price_study`·`sub_contract`·`leaf_item_code` → Link Item, `door_frame` Data(CSV, 길이 500), `indent_level`, `qty_prefix`/`suffix`, `exclude_fields`, `bom_no` | `add_bom_creator_custom_fields`, `add_bom_creator_property_setters` |
| Customer | `organizational_structure`, `activity`, `company`; `customer_type`에 Holding / Joint Venture | `add_customer_custom_fields` |
| Quotation Item | 19개(`floor`, `height`, `is_sub_item`, `parent_item`, `glass_*` …) | `add_uom_pp_qi_custom_fields` |
| UOM, Production Plan | UOM description, Production Plan 트리 필드 | `add_uom_pp_qi_custom_fields` |
| Address, Event, Country, User, Color | `search_address`·`address_type`; Event 옵션; Country `clestra_code`, `is_clestra`; User `full_name_region`, `company`, `signature`; Color `allow_rename`, naming_rule "Set by user" | `add_frappe_core_custom_fields`, `add_frappe_core_property_setters` |
| Task, Supplier, Currency Exchange | Task.status에 Template; `supplier_name_abbr`; Currency Exchange `source`, 정밀도 3 | `add_task_template_status_option`, `add_supplier_name_abbr`, `add_currency_exchange_source_field` |

- hooks에 `fixtures`가 선언돼 있지 않다 → 새 Custom Field는 패치를 추가해 관리한다.

## hooks.py (repo, 325줄)

| 항목 | 내용 |
|---|---|
| `app_include_css` | clestra_app_v3, clestra_sales_order_v15, frappe_overrides_v3, grid_overrides_v15 |
| `app_include_js` | quick_entry_custom_v6, list_filter_patch_v1, draggable_dialog_v1, link_field_autoopen_v2, copy_doc_autoname_v1, formatters_qty_uom_v1, remove_grid_filter_row_v3 (live: + `clestra_kr_text_v1.js` 등) |
| `doctype_js` | Project [project.js, project_merge.js], Customer, Item, BOM Creator |
| `doctype_list_js` / `doctype_css` | Currency Exchange, Project, Item / Project Billing Master, QR Item Lookup |
| `doc_events` | Item `before_rename` / `after_rename` → `utils.item_rename`; Project `autoname` → `utils.project_naming.autoname` |
| `after_migrate` | `utils.custom_permissions.ensure_custom_permissions`, `utils.workspace_overrides.apply_workspace_overrides` |
| `scheduler_events` | cron `1 10 * * *`: `currency_exchange.update_exchange_rates`(한국은행 ECOS: USD, JPY(100엔), CNY, HKD → KRW), `update_cny_based_rates`(CNY 기준 HKD/USD/SGD/JPY/EUR); daily: erpnext `asset_maintenance_log` 오타 우회 |
| `override_doctype_class` | BOM Creator, BOM Creator Item → `clestra_app.overrides.bom_creator` |
| `override_whitelisted_methods` | BOM Creator RPC 11개: get_children, add_item, add_sub_assembly, duplicate, delete_node, delete_node_origin, edit_qty, edit_conditions, edit_values, get_item_details, get_bom_details |
| `override_doctype_dashboards` | Customer → `utils.customer_dashboard`: Pre Sales = Opportunities, Orders = Sales Order만, Projects에 Project Group 추가, Payments·Pricing·Subscriptions 제거 |

- Product Color 자동 생성은 hooks가 아니라 `clestra_app/__init__.py` import 시 monkey-patch다([Item](#item)).
- live에서 세션 기록으로 확인된 추가 동작: CSO 워크플로 변경 → BMP 생성 잡(`on_cso_workflow_change`), PBM `on_update_after_submit` → Item QR 생성(`ensure_all_item_qr_codes`), Formula Library `on_update` → 검토 큐(`formula_review.queue_review`), Project `guard_mpr_change` / `guard_contract_no`.
- `after_migrate`의 두 보정:
  - `custom_permissions.py`: `bench migrate`가 DocType JSON으로 DocPerm을 재생성해 UI 권한이 사라지는 문제를 막으려고 `CUSTOM_PERMISSIONS`를 매번 재적용(Currency Exchange, Project, Supplier, Customer, Item, Company, Color, Currency, Event / Page / Web Page). 수동: `bench --site <site> execute clestra_app.utils.custom_permissions.ensure_custom_permissions`.
  - `workspace_overrides.py`: ERPNext/Frappe Workspace 20개(Buying, Selling, Stock, Projects, CRM, Home, Accounting, Manufacturing …)를 `fixtures/workspaces/` JSON으로 덮어씀. 추출 `export_workspace`. FIXTURE_DIR이 live bench 절대경로로 하드코딩돼 있다.

## 웹 라우트

| 경로 | 파라미터 | 용도 | 로그인 | 백엔드 |
|---|---|---|---|---|
| `/qr_item` | token, lang(ko/ja/zh/en) | 품목 QR 정보 | 불필요 | `qr_code_api.get_qr_item_info` |
| `/packing_item` | id | 패킹 품목 QR | 불필요 | `api.item_lookup`(Packing List Detail.item_qr_token) |
| `/pallet` | id(PPL), pallet(번호) | 팔레트 QR(Gumi Top-down). live Bottom-up은 `/pack?ppl=…&pallet=N`으로 이동 | 불필요(Top-down) | `api.pallet_lookup` |
| `/scan` | pallet | 품목을 팔레트에 적재하는 스캐너 | 필요 | `api.add_item_to_pallet`(duplicate / conflict / not_found / success) |
| `/pack` (live) | t, ppl, pallet, lang | 공장 작업자 포장 화면 | 필요 | `pack.py`, `package_api` |
| `/pkg` (live) | t | 박스 QR | 필요 | → `/pack` |
| `/wiki-{kr,en,cn,jp}/…` (live) | | 사내 위키 4개 언어 | 페이지별 | Wiki 앱 — [기존 eClestra 위키](#wiki-existing) |

- repo `www/` 페이지는 모두 `no_cache`, `no_sitemap`. 게스트 QR 페이지는 `GUEST_SAFE_FIELDS`만 노출(가격·공급사 비노출), 비활성 QR Lookup이면 "This QR code has been deactivated." 반환([포장·QR·라벨](#packing-qr)).
- 데스크 페이지(Page): email_signature, giveaway_event, rps_result, yearly_calendar(사내용). live: `/app/fabrication-project-match`, `/app/project-match`.

## Whitelisted API (repo)

| 파일 | 수 | 주요 함수 |
|---|---|---|
| `overrides/bom_creator/bom_creator.py` | 13 | BOM Creator RPC(위 override 11개 포함) |
| `clestra_manufacturing/qr_code_api.py` | 12 | generate_qr_codes, regenerate_qr, get_qr_item_info(guest), deactivate / activate_qr_codes, get_qr_labels, get_position_suggestions, get_qr_position_data, increment_print_count(_bulk), resolve_item_codes, get_detail_image(guest) |
| `clestra_sales_order.py` | 10 | duplicate_sales_order, calculate_and_get_row_values, search_item_by_name, get_calculated_price, get_computation_data, get_codes_sum_data, get_hw_spec_summary, create_zone_and_add_to_summary, get_zones_for_project, duplicate_zone_with_items |
| `qbom_creator.py` | 8 | |
| `project_billing_master.py` | 7 | |
| `quotation_master.py` / `project_packing_list.py` | 4 / 4 | |
| `clestra_quotation.py` / `api.py` | 3 / 3 | api: pallet_lookup(guest), item_lookup(guest), add_item_to_pallet |
| `utils/currency_exchange.py`, `project_references.py`, `formula_library.py`, `controllers/calculation.py` | 각 2 | |
| 그 밖 | 각 1 | vp_management, production_order_no, packing_list_pallet, sub_item, final_product, google_api, controllers(add_sub_items, add_item_price), Page(yearly_calendar 2, rps_result 2, email_signature) |

- `utils/qr_generator.generate_qr_code`: pyqrcode PNG를 File로 저장(QR Lookup·Packing 공용).
- live 추가 예: `get_outdated_formulas`, `update_derived_formulas`(Formula Library), `run_doc_method_gz`(PBM gzip 호출), `session_topic.note`, `feedback.apply`.

## 패치

- `patches.txt` `[post_model_sync]` 등록 15개: `rename_items_append_company_abbr`, `add_item_dimension_rule_from_vp`, `add_currency_exchange_source_field`, `add_project_custom_fields`, `add_supplier_name_abbr`, `add_customer_custom_fields`, `add_item_custom_fields`, `add_uom_pp_qi_custom_fields`, `add_frappe_core_custom_fields`, `add_frappe_core_property_setters`, `add_task_template_status_option`, `add_bom_creator_custom_fields`, `add_bom_creator_property_setters`, `set_project_job_id_fetch_from`, `update_project_naming_series`.
- 미등록 일회성 패치(재실행 주의): `update_item_code_260424`, `update_item_code_ALTO_260507`, `update_bom_door_frame_item_codes_260424`, `update_bom_door_frame_item_codes_ALTO_260507`, `update_formula_library_item_codes_260424`, `rename_items_abbr_prefix`, `revert_double_abbr_items`, `strip_abbr_from_item_name`, `strip_product_prefix_from_item_name`, `set_item_image_from_tc_files`, `make_item_image_files_public`, `migrate_zone_summary_to_zone`(zone summary → Zone 이관), `dhs_link_migration`(설명 없음).
- `update_project_naming_series`: 구 `PRO-.{division}.-.YY.-.###` → `PROJ-…`(구 이름 192건은 유지).
- live 추가 예: `add_item_drawing_dxf`(미커밋). 패치 파일을 지울 때는 patches.txt 행도 같은 커밋에서 지운다(새 사이트 migrate의 ModuleNotFoundError 방지).

## UPSTREAM_DRIFT: 코어 직접 수정을 clestra_app으로 되돌린 기록

`clestra_app/UPSTREAM_DRIFT.md`(451줄)는 Frappe/ERPNext 코어를 직접 고친 부분을 앱으로 옮긴 "upstream restoration" 작업을 Wave 단위로 기록한다.

| 일자 | Wave / 작업 | 내용 |
|---|---|---|
| 2026-04-24 | Currency Exchange · Customer 대시보드 | erpnext 직접 수정 → scheduler_events, override_doctype_dashboards |
| 2026-05-10 | Item | erpnext `item.json` / `item.js` / `item_list.js` 수정 → Custom Field 패치 + `public/js` |
| 2026-05-13 | Frappe 코어 10 DocType, ERPNext Group A·B, Workspace 15개, BOM Creator Phase A~C | Custom Field·Property Setter·클래스 override로 이관. BOM Creator 7단계 이관 체크리스트(Property Setter 목록 SQL 포함) |
| 2026-05-14 | Wave 8~13 | 폼 코어 JS → `copy_doc_autoname`, `remove_grid_filter_row`, `formatters_qty_uom`; Frappe SCSS/CSS → `app_include_css`; utils.js Item link_formatter 복원; hooks·footer·대시보드 차트 |
| 2026-05-15 | Wave 14 | erpnext `.gitignore` 복원(마지막 Wave) |

- 남겨 둔 drift: `FetchFromControl.vue`(버그 수정이라 유지, `.ellipsis` 2줄 처리만 제거), erpnext `bom_configurator.bundle.js`(+1,117줄, apps.txt 순서 frappe → clestra_app → erpnext 필요), Frappe `tree.js` / `treeview.js` / `treeview.py` / `tree.scss`, `standard.json` website theme, erpnext hooks의 `asset_maintenance_log` 오타 우회, `project_summary` 차트 `is_public`.
- `utils.js`의 indent 접두 표시는 DocType별 핸들러로 대체: PBM `apply_po_items_indent_display`, `bom_creator_indent.js`, CSO 클래스 기반.
- 이후(live) 코어 수정 2곳이 다시 생겼다: frappe `www/app.html`, erpnext `hooks.py`(로고, 커밋 cca48c0c) → Frappe/ERPNext 업데이트 때마다 재적용 필요([서버·배포 운영](#server-ops)).

## 스키마를 바꿀 때 지킬 것

- 전체 `bench migrate` 대신 대상만 `bench --site eclestra reload-doc <app> doctype <name>`(자식 표 먼저). reload-doc·migrate는 JSON에 없는 DB 필드를 지우므로 사전에 `git status` + DB↔JSON 필드 비교.
- reload 뒤 `ensure_custom_permissions` 재실행. 새 필드·DocType은 bootinfo 캐시 키 삭제, hooks.py 변경은 app_hooks 캐시 키 삭제 + HUP.
- developer_mode = 1이라 DocType·Report·Workspace 저장 시 JSON이 앱 폴더로 export된다(코어 앱 파일도 바뀔 수 있음).
- 새 Custom Field는 패치로, 필드 description은 영어로. 세부 절차는 [서버·배포 운영](#server-ops).

## 결정 이력

- 2026-04-24 — Currency Exchange 자동화·Customer 대시보드를 erpnext 직접 수정에서 clestra_app으로 이관 — 코어 복원.
- 2026-05-10 — Item Custom Field를 패치로 이관, `item_code` unique 해제 — 코어 복원 + 회사별 Item.
- 2026-05-13 — BOM Creator / BOM Creator Item 클래스·RPC를 override로 이관 — 코어 수정 제거.
- 2026-05-14 ~ 05-15 — Frappe CSS/JS drift를 `app_include_css/js`로 이관(Wave 12~14) — 같은 이유.
- 2026-12-03 — Clestra DocType 27개 권한을 Custom DocPerm으로 전환, KC Auditor 역할 생성 — 모회사 감사인 읽기 권한.
- 2026-12-07 — 작업 브랜치를 `main`으로 통일, `zone-child-table-migration` 동결 — GitHub main이 실제 상태와 어긋남.

## 미결 사항

- [ ] 2026-12-14 — repo 스냅샷(코드 2026-05-15)이 live와 크게 다름 — 문서·분석은 live `main` 기준 확인 필요
- [ ] 2026-12-14 — 같은 이름 DocType 폴더 중복(MPR Code, VP Management, Site Check, Inspection Items, Inspection List Builder) — 정리 필요
- [ ] 2026-12-14 — 구/신 구조 병존: Sales Order Finished Items vs …New, Packing List Pallet vs PPL `items` + `pallet_no`, Project Packing List vs Packing QR — 사용 여부 확인 필요
- [ ] 2026-12-14 — 컨트롤러 백업 파일 공존(`clestra_sales_order 251202.py`, `project_billing_master_optimized.py`, `_state_ver.py`, `old/*`) — 정리 필요
- [ ] 2026-12-14 — `Item Image` child DocType 참조처 없음 — live Custom Field 여부 확인 필요
- [ ] 2026-12-14 — `workspace_overrides.FIXTURE_DIR` 절대경로 하드코딩 — 다른 bench 경로에서 동작 안 함
- [ ] 2026-12-14 — 일부 소스 파일·저장소 이력에 외부 서비스 자격 증명이 남아 있음 — 담당자 확인 필요([보안 원칙](#security))
- [ ] 2026-12-14 — `dhs_link_migration` 등 설명 없는 미등록 패치 — 용도 확인 필요
- [ ] 상시 — 코어 수정 2곳(frappe `www/app.html`, erpnext `hooks.py`) 업그레이드 때 재적용 — [서버·배포 운영](#server-ops)

## 관련 페이지

- [Item](#item) · [Item 속성·하드웨어 매핑](#item-attributes) · [코드·ID 체계](#codes) · [Project](#project) · [Clestra Sales Order](#sales-order) · [PBM](#pbm) · [포장·QR·라벨](#packing-qr) · [Formula Library](#formula-library) · [서버·배포 운영](#server-ops) · [계정·권한·HR](#permissions)

## 출처

- 코드: repo `clestra_app` (HEAD 781fd30, 2026-12-14; 코드 기준선 9d1ae84, 2026-05-15; 커밋 2026-02-06 ~) — `modules.txt`, `hooks.py`, DocType JSON 103개, `patches/*.py`, `patches.txt`, `utils/*.py`, `api.py`, `www/*.py`, `clestra_manufacturing/qr_code_api.py`, `UPSTREAM_DRIFT.md`. Link 관계 표는 DocType JSON에서 2026-12-14에 다시 집계
- 세션 "Project & Project Group" (2026-11-27 ~ 12-14)
- 세션 "eClestra Main" (2026-12-03 ~ 12-14) — 모듈 인벤토리(12-04), Git 이력
- 세션 "PBM (Project Billing Master)" (2026-11-30 ~ 12-14), "QR" (2026-11-30 ~ 12-14), "Formula Library" (2026-10-16 ~ 12-14)
- 세션 "Sales Order" (2026-08-25 ~ 12-14), "Quotation" (2026-11-30 ~ 12-14), "One Clestra" (2026-08-21 ~ 12-14)
- 세션 "Drawings management" (2026-11-23 ~ 12-14), "Wiki" (2026-07-30 ~ 12-14), "Photo" (2026-11-26 ~ 12-14), "Clea" (2026-12-11 ~ 12-14)
- 아티팩트 "item_reversal_plan.md" (2026-08-13) — https://claude.ai/artifact/LYJrJ9qRAmPv8g7SEt83S6
- 아티팩트 "eClestra 도면 기반 견적·설계·SO 자동화 분석" (2026-12-14) — https://claude.ai/artifact/J616Wes64QbETGaamBYsTW
- 아티팩트 "eClestra 회계관리 구축 계획 (한국 · KC그린홀딩스 1차)" (2026-12-02) — https://claude.ai/artifact/5vVGnShotXRvRogDoCcpj9
