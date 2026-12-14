# 견적: Clestra Quotation · Quotation Master · PCS(예산서)

> **요약** 견적 영역은 견적서 `Clestra Quotation`, ID Code별 단가 마스터 `Quotation Master`, 프로젝트 예산 대비 실적 시트 `PCS`(Project Computation Sheet, 예산서) 세 문서로 이루어진다.
> 견적 단가는 Quotation Master의 Cost Code별 Formula Library 수식으로 계산하고, 마진을 붙여 1,000원 단위로 올린다. 견적 계수는 설치 1.15 · 유리 1.05 · 자재 1.2이다.
> 2026-12-13 기준 실사용은 아직 적다: Clestra Quotation 3건, Quotation Master 181건, PCS 0건. 실제 견적은 대부분 엑셀(Clestra Quotation 템플릿)로 만든다.
> PCS는 Project당 1건이고, 4단계(Initial → Agreed → Revised → Final)와 서명 5단계로 잠긴다. 금액은 견적과 [Clestra Sales Order](#sales-order)에서 자동으로 채워진다.

## 판매 흐름에서 견적의 자리

```
Opportunities (clestra_crm)        ← 영업 기회. 견적 전환 방식은 기록에 없음 (확인 필요)
   ↓
Clestra Quotation (견적서)          ← 단가: Quotation Master + Formula Library (+ VP Rate)
   ↓ (quotation 연결)
PCS (예산서, Project당 1건)          ← 견적 금액 + CSO 금액이 자동 반영
   ↓
Clestra Sales Order (수주서)        → PBM (생산)
```

- 담당 세션: "Quotation"(2026-11-30~). 결정은 세용님이 한다. 세션 보드에 결정 대기 주제가 가장 많이 쌓인 영역이다(2026-12-14 기준).
- 모듈 위치
  - `Clestra Quotation`, `Quotation Master`, `Quotation Value Settings`, `Estimate Direct Cost`, `Estimate Installation Cost`: `clestra_selling` 모듈(repo 기준).
  - `PCS`, `PCS Cost Code`: Clestra Quotation 모듈(`clestra_quotation/doctype/pcs`). 2026-11-30 신설(커밋 7e23f50a).
- 레거시 One Clestra에도 Quotation·PCS 메뉴가 있었다. 레거시 프로젝트 상태 흐름은 Sales Lead → Running(Meeting / Proposal / Quotation) → Win - Contract였다([One Clestra 레거시 이관](#one-clestra)).

## 용어

| 용어 | 뜻 |
|---|---|
| Clestra Quotation | ERPNext Quotation을 복제한 제출형 견적서 doctype |
| Quotation Master (QM, 견적 마스터) | ID Code별 견적 단가 마스터. Cost Code별 수식과 비율을 가진다 |
| ID Code | QM 검색 코드. 기본 코드 + 하이픈 + 변형(예 `PC-J6`, `WC-A`, `KVSC-N`). 견적 행에 ID Code가 없으면 PCS 예산에서 빠진다 |
| Cost Code | 원가 코드(AA10, AB20, AC40 …). 뜻은 [코드·ID 체계](#codes) |
| PCS / 예산서 | Project Computation Sheet. 프로젝트별 예산 대비 실적. 엑셀 PCS 예산서를 대체 |
| PCS Cost Code | PCS 전용 원가 코드 마스터(47행). 기존 Cost Code와 분리 |
| 견적 계수 | 설치 1.15, 유리 1.05, 자재 1.2 (live) |
| Wall LM | 견적 행의 벽 길이(`section_length`, m) |
| QVS | Quotation Value Settings. 마진·자재·유리·설치 비율 값 마스터 |

## Opportunity → 견적

- `Opportunities` doctype(`clestra_crm`, 34필드, repo 기준)이 영업 기회를 관리한다.
  - `status`: 1-Contact → 2-Meeting → 3-Specification → 4/5-Offer → 6-Verbal Approval → 7-Won / 8-Lost / 9-Postponed / 10-Canceled. 옛 단계는 "(OLD)" 표기로 남아 있다.
  - 주요 필드: `project_type`(After-sales Service / Construction / Core Business / … / Transform), `products`, `volume_lm` / `volume_m2` / `volume_pcs`, `sales_rep`, `amount`, `margin`, `success`(%), `job_number`, `bid_date`, `project_intake`, `fabrication_start/end_date`, `construction_start/completion_date`, `competitors`, `lost_against`, `lost_reason`, `customer`, `company`.
- Customer 대시보드 override(`utils/customer_dashboard.py`): Pre Sales 칸에 표준 Opportunity/Quotation 대신 `Opportunities`를 보여 준다.
- `Clestra Quotation.opportunity`는 표준 ERPNext `Opportunity`에 대한 Link이다. `Opportunities`(clestra_crm)와 어떻게 이어지는지, 실제 전환 절차는 세션 기록에 없다 (확인 필요).

## 데이터 모델

### Clestra Quotation

- 제출형(submittable). repo의 naming_series는 `SAL-QTN-.YYYY.-`이고, live 이름은 `QTN-26-09-28-1`, `QTN-26-09-22-1` 형식이다 (확인 필요).
- 견적에는 `project` 필드가 없다. Project와의 연결은 PCS의 `quotation` 필드로 한다.

| 그룹 | 필드 |
|---|---|
| 상대·기간 | `quotation_to` / `party_name`(Dynamic Link), `transaction_date`, `valid_till`, `company`, `currency` |
| 상태 | `status`: Draft / Open / Replied / Partially Ordered / Ordered / Lost / Cancelled. `lost_reasons`, `competitors` |
| 연결 | `opportunity`(Link Opportunity) |
| 조정 | `additional_discount_percentage`, `discount_amount`, `taxes` |
| 행 | `items` → `Clestra Quotation Item`(44필드) |

`Clestra Quotation Item` 주요 필드:

| 필드 | 뜻 |
|---|---|
| `quotation_master`, `item_code`, `vp_rate` | 단가 마스터(ID Code), 품목, VP Rate |
| `zone`, `zone_ch`, `zone_section` | Zone과 Zone CH |
| `section_length` | Wall LM |
| `door_group`, `door_part`, `qty_per_door` | 도어 세트. `door_part` = Frame / Active Leaf / Inactive Leaf / Hardware |
| `glass_type_a` / `glass_type_b` | 유리 A/B |
| `accy_consol`, `mgmt_fee_pct` | 부속 묶음, 관리비 % |
| `aa10_result` … `sp1_result` | Cost Code별 원가 결과 |

- 인쇄 서식: `Clestra Quotation EN`, `Clestra Quotation KR`(2026-10-13 작성).

### Quotation Master

- 이름: `QP-{id_code}-{YY}{MM}`. live 예: `QP-MP-<ID Code>-<YYMM>`, `QP-HW-BKS-MORTISE-2605`.
- live 181건, 마지막 수정 2026-10-19(2026-12-13 조회).

| 그룹 | 필드 |
|---|---|
| 기본 | `item_code`, `uom`, `company`, `is_active`, `is_default`, `id_code`, `door_set_type`(Single Door / Pair Door), `product_section` |
| 치수 | `ch`, `width`, `unit_type` / `height_type`(Link QVS), `stnd_ch`, `crh`, `trh` |
| 부속 품목 | clch / base / joint / leveler 품목과 각 VP, `item_vp`, `refresh_vp`(Button) |
| Cost Code 수식 | 코드마다 `{code}_formula`(Link Formula Library), `{code}_skip`, `{code}_result`, `{code}_formula_detail`, `{code}_calc` |
| 대상 코드 | AA10, AC40, AB20, AB44, AC33, AB30, AC34, AD43, AD41, AB52, SP1 |
| 비율 | `mat_margin`, `mat_rate`, `glass_rate`, `inst_rate`, `other_rate`, `vp_rate`, `buffer_rate`, `pm_reserve_rate`, `royalty_rate`, `ch_surcharge_rate` |
| 유리·설치 | 유리 A/B의 type / thk / cost / is_tempered, `is_double_partitions`, `inst_type`(Metro - New Installation / Dismantle / Reinstal), `inst_cost` |
| 결과 | `total_cost`, `base_total_cost`, `difference`, `margin_rate`, `target_price`, `quotation_desc`(Text Editor) |
| 표 | `cost_code_items`(Quotation Cost Code Item), `items`(QBOM Item) |

- `get_vp`: VP 조회 결과에 사유 메시지를 붙인다. 예 "VP 조회에 CH(높이)와 Width(폭) 값이 모두 필요합니다.", "VP Management가 없어 Standard Rate를 사용합니다." VP 조회 규칙은 [Clestra Sales Order](#sales-order)의 가격 절과 같다.

### 관련 마스터

| doctype | 내용 |
|---|---|
| Quotation Value Settings (QVS) | `category` = Material Margin / Material Rate / Glass Rate / Installation Rate, 값 `value`. door_set_type·door_open_type별 |
| Estimate Direct Cost (EDC) | `expense_item`별 `rate`. 수식에 `expense_rate`로 들어간다 |
| Estimate Installation Cost | 품목별 설치비 |
| Estimate Glass Costing | 공급사·유리 종류·두께별 유리 원가(`clestra_buying`) |
| Formula Library | Cost Code 수식 저장소. 견적은 Quotation Costing Template / Cost Code 수식을 쓴다 → [Formula Library](#formula-library) |

이름 형식은 [코드·ID 체계](#codes)에 모아 두었다.

### PCS (예산서)

- 이름 `PCS-.YY.-.####`(예 `PCS-26-0001`). `project`는 unique이고 set_only_once이다.

| 탭/표 | 내용 |
|---|---|
| Budget 탭 | `project`, `quotation`, surcharges(할증), `matrix_html`(엑셀형 시트), `notes` |
| Details 탭 | 제품·수량, customer, schedule, rates, company |
| 숨은 표 | `budgets`(PCS Budget), `costs`(PCS Cost), `products`(PCS Product) |

`PCS Cost Code`(47행):

- 엑셀 A21:B66의 46개 코드 + SV70. 활성 19개(엑셀에서 빨간색인 18개 + SV70).
- 필드: `code`, `description`, `guide`, `sort_order`, `is_active`, `source`, `so_codes`, `rate`, `threshold`, `rate_above`, `is_labor`, `sales_only`.
- 패치 `seed_pcs_cost_codes.py`로 채운다. 테스트 `test_pcs.py` 7개.
- 인쇄 서식 `pcs`: 46행, 금액 열이 4개를 넘으면 가로로 인쇄한다.

## 견적 작성 절차 (Clestra Quotation)

1. 견적 그리드에 행을 넣는다. 행마다 Quotation Master를 ID Code로 검색해 고르고 CH, width, qty, 유리를 입력한다.
2. Zone 구조 견적이면 Zone · Zone CH · Wall LM(`section_length`)을 넣고, 도어는 `door_group` + `door_part`(Frame / Active Leaf / Inactive Leaf / Hardware)로 세트를 만든다.
3. 서버 `get_row_total_rate`가 행 단가를 계산한다(아래 "단가 계산").
4. `normalize_items`가 판넬 면적을 계산한다: (Wall LM − Σ폭 × 수량) × CH, 소수 1자리 올림. 관리비는 `zone_fees()`.
5. 할인·조정(`additional_discount_percentage`, `discount_amount`)을 넣는다.
6. EN / KR 서식으로 인쇄한다.
7. 수주가 되면 Project에 PCS를 만들고 `quotation`에 이 견적을 연결한다.

## 단가 계산 (`get_row_total_rate`)

1. Quotation Master 값 전체를 context에 넣고, 행 입력값으로 덮어쓴다: `ch`, `width`, 유리 A(`glass_type`, `thk`, `glass_cost`). 유리 B는 `is_double_partitions`일 때만 쓰고 아니면 0.
2. 수식을 이 순서로 계산한다: aa10 → ab20 → ac40 → ab44 → ac33 → ab30 → ad43 → ad41 → ab52 → sp1.
   - 각 결과는 `{code}_result`로 다음 수식에서 참조할 수 있다.
   - 특수 비용 수식은 Estimate Direct Cost의 `rate`를 `expense_rate`로 받는다: ab44 = Glass Cleaning Fee, ac33 = Silicone & Caulking Works, ab30 = 1-Ton Truck Freight.
   - 수식에 "if"나 여러 줄이 있으면 `safe_exec`(`return` → `result =`), 아니면 `safe_eval`.
3. 목표 단가: `target_price = ceil((Σ결과 / (1 − mat_margin)) / 1000) × 1000` — 마진을 적용하고 1,000원 단위로 올린다.
4. 견적 계수(live): 설치 1.15, 유리 1.05, 자재 1.2.
5. 엔진은 `math`, `re`, `frappe`, `flt`, `safe_eval`, `safe_exec`만 import한다. `formula_helper`는 쓰지 않는다. `has_any()`는 견적 스코프에서 쓸 수 없다(SO·PBM 수식 전용).

- 위 1~3은 repo 기준선(2026-05) 로직이다. live와 다를 수 있다 (확인 필요).
- PCS 원가는 견적 엔진이 계산한 Formula Library 결과를 쓴다. 견적 수식을 바꾸면 승인 전 예산 금액도 다음 갱신 때 바뀐다.

### 엑셀 견적과의 관계

- 엑셀 견적서 구조: "SCHEDULE OF RATES" / "견 적 내 역 서" 섹션, Zone 헤더 → "Description / 품목". 층별 관리비 15%, 조정 예 −11% − 595,085원.
- 엑셀 면적 수식(Netflix 최종 견적): `ROUNDUP((LM − 편개도어×1.1 − 양개도어×1.5 − PC×0.3)×2.65, 1)`. 모듈 폭을 고정값으로 뺀다. eClestra `normalize_items`는 행의 실제 폭을 뺀다.
- 견적 LM은 견적 표기 도면의 `NOTE(신규)` 숫자와 항상 같다. 도면 ↔ 견적 대조 규칙은 [도면 자동화](#drawing-automation).
- 예: `QTN-26-09-28-1`(새 Zone/Wall LM 구조) — (Wall LM 8.0 − 도어 2.0) × 2.7 = 16.2 M2. `QTN-26-09-22-1`(APPLE)은 면적을 직접 입력한 옛 방식이다.

## PCS 업무 절차

1. **생성**: Project당 1건. `quotation`을 연결하면 견적 금액이 자동으로 채워진다.
   - `check_quotation`: 견적을 설정·변경하려면 그 견적의 읽기 권한이 있어야 한다.
   - `set_project_info`: project_no = mpr + job_id + contract_no.
2. **단계 진행**: Initial(Sales) → Agreed(PM) → Revised(횟수 무제한, Sales/PM) → Final(PM, 실제 원가 직접 입력).
   - `NEXT_STAGES`: Initial → Agreed, Agreed/Revised → Revised 또는 Final.
3. **서명**: `SIGN_STEPS` = prepared → checked → reviewed → approved → administration.
   - "approved" 서명이 되면 그 단계가 잠긴다. `reopen`은 System Manager만 한다.
   - 현재 Initial의 "prepared"만 `SALES_ROLES`(Sales Manager, Estimate Manager, System Manager)로 제한한다. 단계별 승인자 지정은 미결(보드 71), 구현 위치는 `sign()`.
4. **금액 확인**: 금액마다 출처 라벨(Quotation / SO / % / Manual)이 붙는다. `pinned=0`은 자동, `pinned=1`은 수동(굵게 표시).
5. **제외 행 확인**: ID Code가 없는 견적 행과 환율이 없는 SO는 "Not Included in the Budget"에 표시된다. 예: APPLE `QTN-26-09-22-1`은 3행, 약 94.14M KRW가 빠졌다.

### PCS 자동 갱신

- `Clestra Sales Order`와 `Clestra Quotation`의 `on_change` hook이 `pcs.on_source_change`를 부른다.
- Redis 키 `pcs_update_queued:{pcs}`(SET NX, ex=600)로 중복 실행을 하나로 합친 뒤 `update_pcs`가 돈다.
- 작업은 키를 먼저 지우고, `frappe.db.rollback()`으로 새 스냅샷을 읽은 뒤 갱신한다.
- `enqueue(deduplicate=True)`는 작업이 도는 중에 생긴 마지막 저장을 놓치므로 쓰지 않는다.

### PCS가 SO 금액을 읽는 규칙

- `get_computation_data`의 `sales`(공장 할인 후)를 쓴다. 공장 통화 × `exchange_rate_multiplier`로 바꾼다(1 공장 통화 = multiplier × 현지 통화).
- 인쇄 필터와 딜러 대체 VP 옵션은 끄고 호출한다.
- (sub_no, serial_no)별로 최신 revision만 쓴다. 첫 초안 SO는 무시하고, revision 초안은 포함한다. SO 초안은 약 1.5초마다 자동 저장된다.
- SO 금액을 언제부터 쓸지는 미결이다(보드 73, 권고: 프로젝트 전체가 발주된 뒤).

## PCS 계산 규칙 (한국 기준)

| 구분 | 규칙 |
|---|---|
| 비율 코드 | AB52 4%, SP1 2%, AE96 0.7%(총 매출 300M 이상이면 0.5%, Sales 역할만 수정) |
| 노무 코드 | AB20, AB44, AC33, AD71 |
| 할증 | 야간 50 / 50 / 100%, 지방 27%(10일 이상이면 25%). 야간 + 지방은 더한다(예 77%). 견적의 노무 금액에만 적용 |
| 세금 | VAT 10% |
| 상수 | `SALES_CODE = SV70`, `M2_PRODUCT_TYPES = ("Operable Wall",)` |

SO Computation 코드 → PCS 코드 매핑:

| PCS 코드 | SO 코드 |
|---|---|
| AA10 | AA10, AA11, AA60, AD01_G ~ AD10_G |
| AC34 | AD01_D ~ AD04_D, AD09_D, AD10_D |
| AC35 | AD08_D |
| AC36 | AD06_D, AD07_D |
| AC40 | AD05_D |

- 활성 견적 마스터에는 AC35, AD37, AD71이 없다. 비용이 있으면 직접 입력한다(AC35는 SO 금액이 있으면 자동).
- 해외 법인의 국가별 규칙은 아직 없다. 지금 규칙은 모두 한국 기준이다(보드 81).

### 검증 사례 `QTN-26-09-28-1`

- 이중 유리 76.7 LM, 솔리드 4.0 LM, 도어 13개, 합계 94.8 LM.
- Pair 도어 설치비를 0에서 195,500으로 정정했다.
- 견적 계수 포함 여부에 따른 차이(보드 72): AB20 12,069,122 vs 10,494,889, 원가 합계 70,435,314 vs 65,652,306.

## PCS 엑셀형 시트 (`clestra.pcs`, pcs.js)

- 46행 × 4단계를 한 화면에 보여 준다.
- 키: Enter / ↑↓ / Tab / Esc / Alt+↓.
- 엑셀 붙여넣기: "-" = 0, "(1,000)" = 음수, 빈칸 = 자동.
- `paint()`는 바뀐 셀만 다시 그린다.

## 권한

- PCS(2026-11-30): Design Manager/Master/User, Sales Manager/User, Sales Master Manager, Sales Order Approver, Projects Manager/User에 read, write, create, report, export, print, email. delete·share는 없다. System Manager는 전체, KC Auditor는 읽기 전용. Custom DocPerm 11행.
- Initial "prepared"를 Sales 역할로만 제한한 이유: 한국 PM 프로필에도 Sales User가 있어서 Sales Manager / Estimate Manager만 구분에 쓸 수 있다.
- Read Only API 역할(2026-12-14): Clestra Quotation, Quotation Master, PCS, Clestra Sales Order, Design Request, Door Hardware Spec 읽기·리포트만. Mac에서 도는 Netflix 검증 세션용이다.
- 회사 제한이 없는 계정 5개(China 1, Taicang 1, 회사 미지정 1, KC 감사인 2)는 모든 회사의 PCS 원가·마진, 견적, 견적 마스터를 읽을 수 있다(보드 79, 우선).
- 권한 변경 원칙은 [계정·권한·HR](#permissions).

## 운영 메모

- 견적 그리드 열 너비(`COL_RESIZE_CONFIG`): quotation_master 26%, section_length 8%, width 8%, qty 10%, glass_btn 7%, accy_consol 6%, rate 10%, amount 12%.
- Zone 마법사 코드는 `USE_ZONE_WIZARD` 플래그로 숨겨져 있다. 지우지 않는다.
- 견적 그리드 헤더가 어긋나는 문제는 테마가 아니라 `force_col_width`의 race이다(보드 75).
- 견적 행 단가는 Formula Library를 그때그때 계산한다. 수식을 바꾸면 기존 PCS 예산도 다음 갱신 때 바뀐다 → 수식 변경 전 Quotation 세션과 확인.
- Netflix Seoul 품목 중 Quotation Master에 있는 것: KDV(판넬), P1B-C26-4054(44)(단일 프레임), P1B-P-C26-4054(44)(양개 프레임), 54T FGD A/I, PC, KABDV, KT1DV, ABM30, ABL. 라운드 코드는 없다.
- 실제 Netflix 최종 견적은 엑셀 `Clestra Quotation (Netflix Korea_261021).xlsx`, 시트 "260710 저철분 (야간) (층별) (양개 제외)", 견적번호 CH-KR-26-0710, 합계 660,219,197, G-TOTAL 587,000,000 + 추가분 시트 "261021"(20,500,000).

## 결정 이력

- 2026-10-13 — Clestra Quotation EN / KR 인쇄 서식 작성 — 영문·국문 견적 발행.
- 2026-11-30 — PCS 신설(4단계, 서명 5단계) — 세용님 요청, 엑셀 예산서 대체.
- 2026-11-30 — PCS Cost Code를 별도 마스터로 둠 — 기존 Cost Code에 추가하면 SO Computation 인쇄에 행이 늘어난다.
- 2026-11-30 — PCS 권한을 영업·설계·PM 역할에 delete/share 없이 부여, Initial "prepared"만 Sales 역할로 제한 — 한국 PM 프로필에도 Sales User가 있어서.
- 2026-11-30 — PCS 자동 갱신을 Redis SET NX 합치기 방식으로 구현 — `enqueue(deduplicate)`는 작업 중 마지막 저장을 놓친다.
- 2026-11-30 — PCS의 SO 금액은 (sub_no, serial_no)별 최신 revision, 공장 할인 후 sales, 인쇄 필터·딜러 VP 끔 — 중복 revision과 표시용 옵션 제외.
- 2026-12-14 — Read Only API 역할 생성(견적·SO·설계 6개 doctype 읽기) — Netflix 검증 세션용.

## 미결 사항

Quotation 보드(2026-11-30 ~ 12-13, 모두 Waiting on Seyong):

- [ ] 2026-12-13 — ID Code 검색에서 정확히 일치하는 항목을 먼저 보여줄지("PC"가 8개 중 7번째) — 대기 (보드 #65)
- [ ] 2026-12-13 — 패널 마스터 43건을 M2 단위로 할지 — 대기 (보드 #66)
- [ ] 2026-12-13 — Door 마스터 40건 설명을 `W{width}mm` 형식으로 바꿀지 — 대기 (보드 #67)
- [ ] 2026-12-13 — 중복 `QP-HW-BKS-MORTISE-2605` / `-2610`이 둘 다 활성 — 대기 (보드 #68)
- [ ] 2026-12-13 — KR 인쇄에 공용 일정(schedule)을 넣을지 — 대기 (보드 #69)
- [ ] 2026-12-13 — Quotations workspace에 Formula Library 바로가기를 둘지 — 대기 (보드 #70)
- [ ] 2026-12-13 — **(우선)** PCS 단계별 승인자 지정, 구현 위치 `sign()` — 대기 (보드 #71)
- [ ] 2026-12-13 — PCS 원가에 견적 계수(설치 1.15 등)를 포함할지 — 대기 (보드 #72)
- [ ] 2026-12-13 — PCS가 SO 금액을 언제부터 쓸지(권고: 전체 발주 후) — 대기 (보드 #73)
- [ ] 2026-12-13 — 견적 그리드 헤더 어긋남(force_col_width race) — 대기 (보드 #75)
- [ ] 2026-12-13 — **(우선)** 회사 제한이 없는 계정 5개 처리 — 대기 (보드 #79)
- [ ] 2026-12-13 — `CHI-26/`와 `PCS-XXXX`의 의미, Formula Library 목록 누락 — 대기 (보드 #80)
- [ ] 2026-12-13 — 해외 PCS의 국가별 규칙 — 대기 (보드 #81)

그 밖:

- [ ] 2026-12-14 — 양개 프레임 `P1B-P-*` 마스터의 `door_set_type`이 "Single Door"로 들어 있음 — 확인 필요
- [ ] 2026-12-14 — 라운드 ID Code 추가(제안, 운영 미반영) — 세용님 결정 대기
  - `KDV-R200` Mplus Double Glazed Round Partition (R200), Nos, 751,000원(AA10 395,200 · AB20 100,000 · AD43 11,856 · AD41 11,856 · AB52 29,323 · SP1 16,756). 라운드 코너 1개 = 1 Nos, 폭 있는 Panel 행으로 Wall LM에서 뺀다.
  - `PC-R` Mplus Power Column Round Panel, 620,000원, 폭 300~650.
  - `KDV-R700`(선택, 단가 미정). "Minus Glass (M2)" 197,000원/M2는 최종 수량 0이라 만들지 않음.
  - 연결할 Item 코드는 API 권한(Item 403)으로 확인하지 못함 → 설계팀 확인 필요.
- [ ] 2026-12-14 — Netflix 최종 견적 기준 파일(261021 시트 + 추가분) — 영업 확인 필요
- [ ] 2026-12-13 — PCS 문서 0건, 견적 3건 — 실사용 전

이미 해결: `QTN-26-09-28-1` Zone A Leaf, Leaf 폭 3000 마스터, Pair 도어 설치비 0 → 195,500.

## 관련 페이지

- [Clestra Sales Order](#sales-order) — VP 가격, SO Computation, PCS로 가는 SO 금액
- [Project · Project Group · Job ID](#project) — PCS의 Project, project_no
- [코드·ID 체계](#codes) — Cost Code 뜻, PCS Cost Code, 문서 이름 형식
- [Formula Library](#formula-library) — Cost Code 수식
- [도면 자동화](#drawing-automation) — 견적 표기 도면, LM 규칙
- [계정·권한·HR](#permissions), [One Clestra 레거시 이관](#one-clestra), [미결 사항](#open-issues)

## 출처

- "Quotation" 세션 (2026-11-30 ~ 2026-12-14; 11-30 / 12-02 / 12-09 요약 포함)
- "Sales Order" 세션 (2026-08-25 ~ 2026-12-14, 직접 열람 12-03 ~ 12-14) — SO 금액, VP
- "Formula Library" 세션 (2026-10-16 ~ 2026-12-14) — 견적 수식 스코프, PCS 원가 연동
- "Drawings management" 세션 (2026-11-23 ~ 2026-12-14), "Netflix Seoul 프로젝트 파일 검증" 세션 (2026-12-14) — 엑셀 견적, 라운드 코드 제안
- "eClestra Main" 세션 (2026-12-03 ~ 2026-12-14) — Read Only API 역할
- 로컬 repo `clestra_app` (2026-05 기준선 및 HEAD 781fd30) — Opportunities, Clestra Quotation, Quotation Master, QVS, 단가 로직
- 아티팩트 "eClestra 도면 기반 견적·설계·SO 자동화 분석" — https://claude.ai/artifact/J616Wes64QbETGaamBYsTW (2026-12-14)
- 아티팩트 "이번 주 세션 보드별 정하실 주제" — https://claude.ai/artifact/EfQY1qHnYkkKyPp1PYMMnd (2026-12-14)
- 아티팩트 "ONE CLESTRA — Project" — https://claude.ai/artifact/DqDfuJbuPYzTE3Ez2BoiQF (2026-07-31)
