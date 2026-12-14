# Clestra Sales Order (CSO)

> **요약** Clestra Sales Order(CSO, 수주서)는 eClestra 판매 측 핵심 문서이다. 품목 트리(Door / Leaf / Panel / 옵션), 색상, Zone, Door Hardware Spec(DHS), VP 기반 금액(Computation)을 담고, Approved가 되면 [PBM](#pbm)이 BOM 부품으로 전개한다.
> 이름은 `SO-{mpr}-{job_id}-{contract_no}-{sub_no}-{serial_no}-{revision_no}`이다. Amend하면 revision이 +1, 복제하면 00부터 시작한다.
> 옵션(OSP) 행의 자리는 Item의 `product_section`이 정한다(2026-12-03~). Pair Door는 Leaf 2장이고 `leaf_act_status`(Active/Inactive)로 구분한다.
> 환율은 Approved로 저장되는 순간 고정된다. SO를 고친 뒤에는 해당 PBM에서 Get BOM Items를 다시 돌려야 한다.

## CSO의 역할

```
Project ─┬─ Design Request ──(Get Items from Design Request)──┐
         └─ Door Hardware Spec ◄──── door_hw_spec ────────────┤
                                                              ▼
                     Clestra Sales Order (Draft → Submitted → Reviewed → Approved)
                       │ finished_items (트리) · zone_summary · Computation
                       ├─(on_change)→ PCS 금액 갱신, DR so_status 갱신
                       ├─(Approved)→ 환율 고정, BMP 자동 생성 + 메일
                       ▼
                     PBM (Get BOM Items → Generate Billing) → QR · Packing
```

- 담당 세션: "Sales Order"(2026-08-25~). 결정은 세용님이 한다.
- 2026-09-29까지 30/90일 사용 통계: 전체 편집의 51%가 Sales Order, 오더당 평균 40라인(고객 PDF·엑셀에서 수기 입력).
- 2026-12-14 기준 CSO 1,043건. 7월 이후 한국 SO 131건, 한국 행 2,431개(최상위 1,010, Leaf 173, OSP 1,212).
- 레거시 주문은 `One Clestra SO`(이름 `SOR202607-0040` 형식)로 따로 있다. 복사할 수 없고, CSO 목록에서는 기본으로 숨긴다 → [One Clestra 레거시 이관](#one-clestra).
- doctype은 `clestra_selling/doctype/clestra_sales_order`. repo JSON은 submittable이 아니지만 live는 Submit / Cancel / Amend를 쓴다 (확인 필요).

## 용어

| 용어 | 뜻 |
|---|---|
| Finished Items | CSO 품목 child table `Sales Order Finished Items`(필드 `finished_items`, 133필드). `tabClestra Sales Order Finished Item`이라는 테이블은 없다 |
| Door / Leaf | 문틀(indent 0) / 문짝(indent 1). Pair Door는 Leaf 1 / Leaf 2 |
| Active / Inactive Leaf | Pair Door의 주 / 보조 문짝. 필드 `leaf_act_status` |
| OSP | Option / Sub Contract / Price Study item_type의 통칭(코드 `_REORG_is_osp_type`) |
| Product Section | Item 필드. Door, Leaf, Door/Leaf, Door/Leaf/Panel, Panel. 옵션이 들어갈 자리를 정한다 |
| Zone | SO 안의 묶음. 실무에서는 공간이 아니라 **발주 차수**(예 "선제작2차-R2", "PC add") |
| DHS | Door Hardware Spec. 도어 하드웨어 사양 문서 |
| VP / Point Value | Value Point(원가 포인트)와 포인트 단가(`point_value`) |
| SO Computation | Cost Code별 원가·판매·할인 집계(`get_computation_data`) |
| BMP | Billing Master Preview. SO 승인 시 자동 생성되는 PBM 미리보기 |

## 이름·Revision·복제

- autoname `SO-{mpr}-{job_id}-{contract_no}-{sub_no}-{serial_no}-{revision_no}`. sub_no `###`, serial_no `#####`, revision_no `##`. 예: `SO-1G0-62027-001-001-32267-01`, `SO-1K0-02390-001-001-01289-00`.
- `mpr` / `job_id` / `contract_no`는 Project에서 fetch한 **Data** 필드이다(Link 아님). 각 자리의 뜻은 [코드·ID 체계](#codes).
- `revision_no`: Data, 길이 2, 기본값 "00", `no_copy=1`(FB-00361, 5f42b69f).
- Amend하면 `before_naming`에서 revision_no가 +1(예 -04 → -05).
- "Duplicate Sales Order" 대화상자(FB-00359 / 00360, 3a4f7c86, 2026-12-11). Target Project 기본값은 원래 Project.

| 항목 | 같은 Project로 복제 | 다른 Project로 복제 |
|---|---|---|
| Serial No | 새 번호 | 새 번호 |
| Sub No | 원래 번호 유지(손으로 수정 가능) | 새 번호 |
| Revision | 00 | 00 |
| 아이템·Zone | 복사 | 복사 |
| Door Hardware Spec | 재사용(복사 안 함) | 복사 |

- 미리보기 문장은 다른 Project로 복제할 때만 나온다.
- Project의 계약번호·MPR을 바꾸면 Draft CSO 이름이 따라 바뀐다. 제출된 CSO가 있으면 변경이 막히므로 Cancel + Amend가 필요하다 → [Project](#project).
- Job ID를 다시 매길 때(`_rekey_group_to_job_id`) SO 이름과 serial은 다시 쓰지 않는다.

## 데이터 모델

### 헤더 (repo 2026-05 기준선 + 세션 기록, live와 다를 수 있음)

| 그룹 | 필드 |
|---|---|
| 식별 | `project`, `project_name`, `mpr`, `job_id`, `contract_no`, `sub_no`, `serial_no`, `revision_no`, `company`, `company_abbr`, `date`(`transaction_date` 아님), `created_by` |
| 공장·거래 | `set_warehouse`("Factory", reqd), `shipping_method`(Sea / Air / Truck / Courier), `scope_of_supply`(Supply Ex-Work / Supply Transport / Supply + Supervisor / Supply + Erect), `incoterms`(DDP / Domestic / FOB / CFR …), `sales_status`(OIF / Panic / Pre Order) |
| 상대·현장 | `general_contractor`, `client_company`(Customer), `contact_person`, `building_name`, `country` / `city`(reqd), `zip_code`, `street_address` |
| 일정·담당 | `ex_work_date`, `on_site_date`, `project_manager`, `sales_person`(reqd), `agent_dealer`(Check) |
| 금액 | `factory_currency`, `local_currency`, `exchange_rate`, `exchange_rate_date`, `point_value`, `contract_amount`, `expected_qty_lm`, `default_select`(Link VP Rate, 기본 VP-25) |
| 합계 | `total_aa10_cost` / `_sales` / `_discount`, `total_manufacturer_dc`, `apply_factory_discount`(Button), `grand_total_vp`, `grand_total_lm`, `grand_total_square_m` |
| 하드웨어 | `hw_spec_mapping`(JSON), `add_door_hw_spec`(Button), `hw_check_1` ~ `hw_check_10` |
| 가져오기 | `get_items_from`(Select: Design Request), `source_design_request` |
| 인쇄 | `print_cover_page`, `print_computation`, `print_items`, `print_codes_sum`, `print_filter_product_type`, `print_filter_zone`, `zone_list_computation`, `zone_selected`, `print_attachments`(공유 child `Clestra Sales Order Attachment`, `file_category`) |
| 상태 | `workflow_state`, `notes` |

- 탭: Items / Hardwares / Computation / General / Codes Sum / Print Settings. 위키 "SO 작성 1~6"이 탭 순서대로 설명한다([기존 eClestra 위키](#wiki-existing)).

### Sales Order Finished Items (행)

| 그룹 | 필드 |
|---|---|
| 품목 | `item_code`, `item_name`, `item_type`(live), `product_type`(Link Selection Library), `product_section`(Door / Leaf / Panel / Option / Price Study / Sub Contract) |
| 트리 | `indent_level`, `fg_reference_id`, `parent_row_no`, `fg_item` |
| 치수 | `width`, `height`, `ch`, `ph`, `ceiling_visible`, `under_cut`, `depth`, `abl_a` / `abl_b`, `panel_crh` / `panel_trh`, `base_type`, `base_visible_h`, `clch_type` |
| Leaf | `leaf_item_code`, `leaf_width` / `leaf_height`, `fix_leaf_w`, `equal_leaf_w`, `leaf_thk`, `leaf_glass_a/b`, `leaf_b_item_code`, `leaf_b_*`, `leaf_open_w/h`, `leaf_act_status`, `leaf_b_act_status` |
| 하드웨어 | `door_hw_spec`(Link DHS), `keeper`, `hinge`, `handle_direct`(Link Selection Library), `keeper_glass_*`, `hinge_glass_*` |
| 색상 | `color`(Overall) + 상세 8종 `color_frame`, `color_transom`, `color_leaf`, `color_lipseal`, `color_panel`, `color_clch`, `color_base`, `color_junction`(Link Product Color), `finish`(Paint / Anodized / Wood Film / Others) |
| 유리 | `glass_type`, `glass_a`(Outer), `glass_b`(Inner) |
| 수량 | `planned_qty`, `lm`, `square_m`, `stock_uom` |
| 가격 | `calc_price`, `calc_price_unit`(EA / M2), `vp`, `vp_amount`, `price`, `use_vp`, `manufacturer_dc`(%) |
| 옵션 CSV | `hw_options`, `price_study`, `sub_contract` — 하위 OSP 행에서 파생, PBM이 부모 행 CSV로 읽음 |
| 기타 | `zone_name`(Link Zone), `project`, `remark`(생산·인쇄 지시), `note`(내부 메모) |

- `Sales Order Finished Items New`(62필드)라는 축약판이 repo에 있다. 사용 여부 확인 필요.

### Sales Order Zone / Zone

- `Sales Order Zone`(`zone_summary`): `project`, `zone_name`(Link Zone), `product_type`, `total_lm`, `total_square_m`, `zone_color_*` 8종, `zone_overall_color`, `ch`, `ph`, `clch_type`, `ceiling_visible`, `base_type`, `base_visible_h`.
- `Zone` doctype 이름: `{zone_name}-{project_name}-{product_type}-{so_ref}`. 계산 결과가 `frappe.db.set_value`로 Zone에도 반영된다(repo).
- `zone_color_*`는 인쇄와 PBM에서 쓰지 않는다. 색상은 행의 `color`를 쓴다(2026-12-08).

### Door Hardware Spec (DHS)

- 이름: 템플릿이면 `TPL-{template_name}`, 아니면 `{project_name}-{hw_spec_code}-##`. `hw_spec_code` = `SW-{S|P}-{TAG}`(S = Single, P = Pair). project + is_template 안에서 유일.
  - 예: `NETFLIX SEOUL-SW-S-GEN-01`, `-SW-P-GEN-01`, `-SW-S-ASD-01`, `-SW-S-SEC-01`, `CHUBB L16-18-SW-S-AGD (LH)-01`. Huons는 시트 날짜를 TAG로 썼다(`SW-S-[2026.12.03]`).
- `project_group`: read-only Link(fetch `project.project_group_id`). DHS를 Project Group 단위로 공유하기 위해 추가(FB-00166, b682db0a, 640건 backfill).
- 주요 필드: `is_template`, `template_name`, `load_from_template`, 공급 주체 `by_gumi` / `by_tc` / `by_local`, `door_open_type`, `door_leaf_thk`, `door_set_type`, `sliding_operation`, `mortise`, `handle`, `key_cylinder`, `door_closer`(+`door_closer_name`; "Y" = 영업이 도어클로저를 구매), `lockset_h`, `lockset_black_color`, `dummy`, `master_key`, `security_access_control`, `wiring`, `inactive_leaf`, `al_strip`, `auto_drop_seal`(CDCM / Athmer M1B / Other), `ads_inactive_leaf`, `hinge_type`(Butt / Pivot / Other) + 세부, `flush_bolt`, `astragal`, `fgd_info`, `fix_screw_cap`, `tape_seal_color`, `key_painted`, `blind`, `back_painted`, `note`.
- child: Door Hardware Spec Child, Door Summary(item_code · door_hw_spec_code · color).
- 2026년식 도어 태그(`FRAME / LEAF / UW / LH / UC / K / H`)가 DHS 필드에 거의 그대로 대응한다. 값 정규화가 필요하다(`54T N-FGD` vs `N54T FGD`) → [도면 자동화](#drawing-automation).
- 레거시 하드웨어는 `OC Hardware Spec`(`OCHW-#####`, 5,377건)에 있다 → [One Clestra 레거시 이관](#one-clestra).
- Selection Library 값 → 실제 하드웨어 Item 매핑은 [Item 속성·하드웨어 매핑](#item-attributes).

## 작성 절차

1. **헤더**: Project를 고르면 `mpr` / `job_id` / `contract_no`가 채워진다. Sub No와 Serial No로 이름이 정해지고 Revision은 00부터 시작한다.
2. **가져오기(선택)**: "Get Items from Design Request"(`get_design_request_data` / `pull_design_request`)로 DR 품목을 가져온다.
3. **Zone**: `create_zone_and_add_to_summary`로 Zone을 만든다. `get_zones_for_project`, `duplicate_zone_with_items`로 기존 Zone을 재사용·복제한다.
4. **품목 트리 입력**
   - Panel / Door를 최상위(indent 0)에 넣는다. 품목 검색 `search_item_by_name`은 `disabled=0`, `has_variants=0`, Factory(`set_warehouse`)의 회사로 거르고 검색어를 공백으로 나눠 AND 조건으로 찾는다.
   - Door 아래에 Leaf(indent 1)를 넣는다. Pair Door는 Leaf 2장. 옵션보다 Leaf를 먼저 넣는 것이 안전하다(Product Section 정리 전).
   - 옵션(OSP)은 Door 행 아래에 넣는다. 코드를 고르는 순간 Item의 `product_section`에 따라 자리가 정해진다(아래 표).
   - Leaf의 핸들 방향은 Door를 따른다(화면·서버 모두).
5. **색상**: `color`(Overall)를 고르면 상세 8종이 채워진다. Bulk Edit는 트리거 없이 바로 넣는다. Door 색상을 바꾸면 그 Leaf 행에도 전파된다(FB-00357, db77280d, 화면만 — 행 셀, Edit Detailed Colors, Bulk Edit). TBC는 배경색으로 표시된다.
6. **하드웨어**: `add_door_hw_spec`으로 DHS를 만들거나 연결한다. 행의 `door_hw_spec`, `keeper`, `hinge`를 지정한다.
7. **보조 기능**: `get_bundle_recommendations`(이력 기반 Item Bundle 추천), `get_painted_mismatches` / `check_painted_options`(Item `custom_painted` 도장 옵션 불일치 검사), `pair_door_leaf_gaps`.
8. **금액 확인**: Computation / Codes Sum 탭(`get_computation_data`, `get_codes_sum_data`, `get_hw_spec_summary`).
9. **제출**: 제출 검사 뒤 `reorder_items_hierarchically(by_zone=True)`가 행을 한 번 재정렬한다(아래 "Zone 정렬").
10. **승인**: Sales Order Approver가 Review / Approve. Approved로 저장되는 순간 환율이 고정되고 BMP가 생성된다.
11. **수정**: Approved SO는 Amend(revision +1). PBM이 이미 있으면 PBM 세션에 알리고 Get BOM Items를 다시 돌린다.

## 옵션(OSP) 자리는 product_section이 정한다

2026-12-03 도입(a6cbcbfc / 6b6e728c / a460a77e), 2026-12-07 보강(7e10f1d7). UI만 바뀌었고 저장 구조는 그대로라 PBM·QR·인쇄에 영향이 없다(PBM 확인). 이미 입력된 SO는 그대로 둔다.

| Item Product Section | 문짝 1장 | Pair Door (문짝 2장) |
|---|---|---|
| Leaf | Leaf 아래로 자동 이동 | "Goes on" 선택: Leaf 1 / Leaf 2 |
| Door/Leaf | 선택: Door / Leaf | 선택: Door / Leaf 1 / Leaf 2 |
| Door/Leaf/Panel | Door 아래면 Door/Leaf와 같음 | Panel 아래면 그 자리에 둠 |
| Door 또는 빈 값 | Door(문틀) 아래 그대로 | 그대로 |

- 대화창 제목 예: "Where does KR-OPT-108 go?", 필드 "Goes on". 원래 선택지 이름 "Frame"을 세용님 요청으로 "Door"로 바꿨다.
- 창을 닫으면 Door 아래에 남는다. Leaf 아래에 직접 넣은 옵션은 묻지 않고 그 자리에 둔다.
- 양쪽에 다 들어가는 옵션(예 KR-OPT-108)은 코드를 두 번 넣고 각각 Door와 Leaf를 고른다.
- Leaf가 없는 Door: "`(Item code)` goes on a Leaf. It will move under the Leaf when you add one to this Door." 경고 후, 첫 Leaf를 추가하면 그 아래로 자동 이동한다(Pair면 Leaf 1). 입력 순서와 무관하다.
- Door/Leaf, Door/Leaf/Panel은 여러 부위에 쓰는 **Option / Sub Contract / Price Study 전용**이다. 경첩·키퍼 같은 하드웨어에 주면 PBM BOM Items에서 빠진다(하드웨어는 부모와 Product Section이 같아야 남는다).
- 함수: `_fi_osp_place_options`, `_fi_place_osp_by_section`, `_fi_pull_leaf_options`, `_fi_move_osp_under`, `insert_below_leaf`, `_resolve_dim_rule` → `get_effective_dim_rules`(캐시 `_DIM_RULE_CACHE`). 테스트 `test_osp_place_options.js`.
- 배경: 해외 디비전이 "문틀 옵션은 Door 아래, 문짝 옵션은 Leaf 아래" 입력 방식을 이해하지 못했다. 이전 대안은 `-P` / `-D` / `-L` 코드를 따로 두는 방식이었다.

## Pair Door · Leaf 규칙

- Leaf는 `leaf_act_status`(Active / Inactive)로 구분한다. 규칙을 만들 때는 Leaf 순서가 아니라 이 상태를 쓴다. 분포: Active 2,966 / Inactive 138 / 미설정 460.
- 현재 옵션 선택 창은 "Leaf 1 / Leaf 2"만 보여 주고 기본값이 Leaf 1이다. 두 Leaf가 모두 Active이면 구분할 수 없다(아래 SO-32267 사례).
- `equal_leaf_w`(Equal W, 2026-08-21 추가): 켜면 Leaf 폭 = Door 폭 / 2. `fix_leaf_w`도 있다.
  - Equal Leaf W가 켜진 Pair Leaf의 BOM 부품이 PBM에서 모두 빠지던 문제는 FB-00363으로 고쳤다(29a75f81, 2026-12-14). 이 옵션은 이제 Leaf 폭만 정한다.
- 유리 A = Outer, B = Inner. `leaf_b_*`는 Pair의 두 번째 Leaf 값이다.
- Leaf 치수(leaf_width/height)는 Sales Order Formula가 Formula Library로 계산한다(`compute_leaf_dimensions`) → [Formula Library](#formula-library).

## 트리·수량 규칙

- `indent_level`: Door/Panel 0, Leaf 1, OSP 1 또는 2. 트리는 `fg_reference_id`로 묶는다.
- 집계에는 indent 0 행의 `planned_qty`와 LM만 센다. Leaf qty는 하위 수량이다. live에서 m2 필드는 쓰지 않는다(2026-12-08).
- repo 기준선의 `calculate_totals`: Item `include_lm`이면 `lm = width/1000 × qty`, `square_m = width×height/1,000,000 × qty`, Zone별 합산. live는 indent 0만 센다고 기록돼 있어 로직이 바뀐 것으로 보인다 (확인 필요).

### SO 데이터 해석 규칙 (2026-12-08, Project 세션·Clea `project_specs`와 합의)

- Live SO = `docstatus < 2`이고 그중 가장 높은 revision. 예외: `SO-3K0-02210-002-013-01169`는 -00과 -01이 모두 Approved.
- 같은 (job, contract, sub, serial)이면 CSO를 One Clestra SO보다 우선한다.
- 색상 = 행의 `color`(Panel / Door / Leaf 행). 상세 색상은 오래된 값일 수 있다. `TBC` = 미정.
- 제품 = `item_type` + `product_type`. `item_type`이 Option / Price Study / Sub Contract인 행은 뺀다.
- DHS는 `hw_spec_code` 기준, keeper/hinge 쌍으로 표시한다.
- 수량은 indent 0 행의 planned_qty와 LM만. "Never expose sub item planned_qty". Leaf는 `fg_reference_id`로 묶는다(6f947b09, a4a75b82).

## Zone 정렬과 인쇄

- 제출할 때 한 번만 행을 Zone 순으로 재정렬한다(2026-12-03, eb3e184c, 세용님 선택): Product Type 알파벳 → `zone_summary` 순(`zone_print_rank`) → 원래 idx. Zone이 인쇄되지 않는 행은 맨 뒤, 하위 행은 부모와 함께, 같은 Zone 안 순서는 유지. 행 name은 유지하고 idx·parent_row_no를 새로 매긴다. 이미 제출된 SO는 일괄 정렬하지 않는다.
- SO 인쇄는 Zone별, PBM 표는 번호순이라 다르게 보일 수 있다. SO 인쇄 "No." 칸이 PBM 번호와 일치한다(FB-00354).
- 인쇄 설정: 표지 / Computation / Items / Codes Sum, 제품·Zone 필터. `agent_dealer`가 켜지면 VP·금액을 숨긴다.
- Summary Zone 색은 Panel / Door / Leaf만 보인다. Price Study 등은 ITEMS에만 나온다.

## 가격·VP·Computation

repo 2026-05 기준선 로직이다. live와 다를 수 있다 (확인 필요).

### 행 단가 `get_calculated_price(item_code, product_section, height, width)`

1. Door / Leaf / Panel: VP Management(`product_name` = item_code)의 `vp_table`을 쓴다.
   - 첫 행 `dimension_rule`이 NONE이면 첫 행 vp.
   - ALL / HEIGHT / WIDTH이면 `height_from < H ≤ height_to`, `width_from < W ≤ width_to` 구간이 맞는 행의 vp. 이때 `use_vp=True`.
2. 그 밖의 section: Item `vp_rate` > 0이면 그 값, 아니면 Item `standard_rate`.
3. Item `include_lm`이면 단위 "/M2".
4. 오류는 Error Log "VP Price Calculation" 제목으로 남는다.

### VP 마스터

| doctype | 내용 |
|---|---|
| VP Management | `factory`(Gumi / Taichang), `loc_type`(DOM / DOM_LOC / DOM_NAT / OVS / OVS_INT / OVS_REG / GLB / REG / LOC), `start_date` / `end_date`, 표 `vp_bom`, `width_definition` / `height_definition`, `vp_matrix`, `vp_table`, `summary`, 비율 `mfg_rate`, `oh_rate`, `vp_rate`. 이름 `{product_name}-{YY}{MM}{DD}` |
| VP Rate | 회사·코드별 포인트 단가(`rate`). 이름 `{code}-{company_abbr}-{YY}-{MM}`. CSO `default_select`가 Link |

- VP Management 규모(2026-11): VP 문서 1,000건 이상, 시스템 267개, 자재 단가 610개, VP 값 4,987개.

### SO Computation `get_computation_data(doc)`

1. 행 금액 = `price × planned_qty`. Item `cost_code`별로 합산한다(AA10 제외).
2. `manufacturer_dc`(%)만큼 할인하고 sales = amount − dc.
3. AA10(Fab): Σ(vp × qty)를 계산하고 할인 후 `point_value`(VP 승수)를 곱한다.
4. 전체 집계와 product_type별 탭 집계를 함께 돌려준다.
5. live에는 인쇄 필터와 딜러 대체 VP 옵션이 있다. PCS는 둘 다 끄고 호출한다 → [견적·PCS](#quotation).

- 보고서 구조: A(AA10 Fab, AA11 Plus Values, AA60 Total points) · B(AB10 Transport) · C(AC20, AC32, AC44, AC45~47) · D(AD01~AD10, 각 `_D` by Division / `_G` by Factory). 코드별 뜻은 [코드·ID 체계](#codes).
- 레거시 One Clestra SO Report 순서: 1. Fabrication Cost(AA10) → 할인 % → 3. Plus Values(AA11) → 4. Transport(AB10) → 5. Sub Cost(Group D) → G-Total(2+3+4+5). 예: DOW CHEMICAL 건 AA10 403,157 + AD01_D 603,750 = 1,006,907 KRW, VP 304.

### 환율은 Approved 순간 고정된다 (`update_exchange_rate`)

- `factory_currency` = `local_currency`이면 1.
- 그 밖에는 Currency Exchange에서 오늘 이전 최신값을 쓴다. 없으면 1로 두고 경고한다.
- `workflow_state`가 Approved로 저장되는 순간 `exchange_rate_date`를 오늘로 두어 고정한다. 이후에는 바꾸지 않는다. Approved가 아니면 날짜를 비운다.
- 환율 원천: 매일 10:01(cron `1 10 * * *`) 한국은행 ECOS(USD, JPY 100엔, CNY, HKD → KRW) + APILayer(CNY 기준 HKD/USD/SGD/JPY/EUR). Currency Exchange 정밀도 3.
- 위키: `sales-order-currency`, `currency-exchange`, `exchange-rate-hedge`.

## 승인 워크플로

2026-07-31 권한 워크시트 기준 기본 Role이다(현행 세부 단계는 확인 필요).

| 현재 상태 | 동작 | 다음 상태 | 기본 Role |
|---|---|---|---|
| Draft | Submit | Submitted | Design User |
| Submitted | Review | Reviewed | Sales Order Approver |
| Submitted / Reviewed | Approve | Approved | Sales Order Approver |
| Submitted / Reviewed / Approved | Reject | Rejected | Design Manager |
| Approved | Cancel | Cancelled | Design Manager |

- 상태 색: Draft(0), Submitted · Reviewed · Approved(1), Rejected · Cancelled(2).
- Design Request도 같은 기준으로 초안을 만들었다 → [Design Request](#design-request).

## 다른 문서와의 연동

| 이벤트 | 동작 |
|---|---|
| CSO `on_change` | `pcs.on_source_change` → PCS 금액 갱신([견적·PCS](#quotation)) |
| CSO `on_change` / `after_delete` | `design_request.on_cso_change` / `on_cso_after_delete` → DR `so_status` 반영 |
| CSO `on_update` | drawing_converter `pipeline.py` 도면 처리 hook([도면 자동화](#drawing-automation)) |
| workflow → Approved | 환율 고정. `on_cso_workflow_change`가 BMP 생성 잡(`generate_preview`, long 큐)을 요청당 1회 등록 → Clea 명의로 BMP 생성 → 메일 "BMP - Generated (PDF)"(Gumi 창고 조건, PDF 첨부) |
| Project 계약번호·MPR 변경 | Draft CSO rename + SO Archive Index의 mpr/contract_no 갱신. 제출된 CSO가 있으면 차단 |

- BMP 중복 생성 사고: 승인 1번에 BMP 6개가 생기고 4개가 즉시 삭제돼 PDF 첨부 메일이 실패했다(30일 109건 중 104건). PBM 세션이 수정했다(03e77778, 2026-12-03: 중복 BMP 596건 삭제, 승인 SO 19건 재생성).

## SO → PBM 인계

- PBM은 Approved SO의 `finished_items`를 불러와 "Get BOM Items"로 BOM 부품을 전개한다. 상세는 [PBM](#pbm).
- PBM 행 번호(idx)·`parent_row_no`·Zone은 SO와 같게 맞춘다.
- OSP는 직접 부모 행의 `hw_options` / `sub_contract` / `price_study` CSV로 들어간다. OSP 전개는 Product Section 검사를 건너뛴다(`is_osp_field`).
- 경첩·키퍼 같은 OSP가 아닌 하드웨어는 Product Section이 부모와 같아야 BOM Items에 들어간다.
- PBM · QR · BOM은 각 행의 `color`를 쓴다.
- Ceiling Visible: SO에서 Door의 값이 비어 있으면 PBM이 자동으로 채우지 않고, 값이 있으면 유지한다. CSO의 Visible 높이 자동 채움은 CL & Base 모달에서만 한다.
- **SO를 고친 뒤**: 해당 PBM에서 Get BOM Items(+ Generate Billing)를 다시 돌린다. 그때 PBM 세션에 알린다.

## 선제작(Pre-production) 요청서 → CSO (설계 단계, 2026-12-14)

### 현재 방식

- 한국 디비전 디자인팀이 엑셀 선제작 요청서(시트 = 발주 차수)를 만들고 PDF로 SO에 붙인다. 7월 이후 한국 SO 131건 중 35건에 선제작 PDF가 있다.
- 엑셀 위치: NAS `/Clestra Korea/SO Scan/디자인팀 자료/03. dwg(backup CD)-편집하지마세요(to 2019)/2021-2030/<연도>/<가나다>/<폴더>/작업/문서/*선제작*.xlsx`.
- 헤더: TYPE / PART / NAME / CH / PH / UW / 층별 수량 / TOTAL / LM / Remark.
- 표준 예시: Netflix Seoul(`PROJ-1K0-02373-000-001`)

| 엑셀 시트 | SO | 재현 |
|---|---|---|
| 선제작1차-R2최종 | One Clestra SO `SOR202607-0040` | 23/23행 |
| 2차 양개도어 | `…-002-01190-01` | 10/10 |
| 3차 ASD | `…-004-01243-01` | |
| 4차 SEC | `…-005-01258-00` | |

- Netflix CSO 02373은 7건: Approved `-002-01190-01`(46 items), `-003-01224-00`, `-004-01243-01`, `-005-01258-00`, `-006-01280-00`, Cancelled `-002-01190-00`, `-004-01243-00`. 레거시 OC SO 4건(SOR202607-0040, SOR202608-0051, SOR202604-0057, SOR202605-0150). DR은 0건.
- 두 번째 예시: Huons `SO-7K0-01582-046-098-01315-00`(휴온스 제천 폴더).

### 설계안

1. **1단계 "엑셀 업로드"** (이후 시트 입력안으로 대체 제안)
   - Door NAME 문법 `[TAG] FRAME UNIT / LEAF <HAND>`, remark 문법 `K: H: U.C: LH:`를 파싱한다. NAME의 58%는 `KR-<family>-<token>`과 바로 일치한다.
   - 별칭(alias) 테이블 doctype을 두고, TAG로 DHS를 고른다.
2. **2단계 "HW Spec Item Rule"**: DHS 값으로 옵션·외주 행을 자동 생성한다(옵션·외주 행이 79행 중 57행, 72%인데 엑셀에는 없다).
   - 신규 DocType 필드: dhs field, match(equals / contains / is set), value, item, placement(Door / Active leaf / Each leaf / Inactive leaf, + inactive flag), qty per, component, kind(Supply / Prep), 조건 leaf thickness · product type.
   - 커버리지: OSP 1,771행 중 83%를 DHS 값 하나로 설명 가능. 큐레이션 규칙 17개를 SO 4건에 적용하면 맞음 49 / 과다 18 / 누락 7. 자동 추출 규칙만으로는 맞음 20 / 틀림 8 / 누락 22라 쓸 수 없다.
3. **시트 입력**(세용님 질문 "엑셀 파일을 업로드하는 방법 말고 엑셀 파일처럼 작성할 수 있게 CSO 기능을 추가할 수 있을까요?"에 대한 제안)
   - 같은 `finished_items` 위에 frappe-datatable 시트 화면을 얹는다. Zone마다 탭 하나.
   - 열: PART / NAME / CH / PH / UW / LH / 층별 수량 / TOTAL / LM / remark. Door 문법으로 입력하면 Door + Leaf가 생긴다. 엑셀 붙여넣기가 업로드를 대신한다.
4. **인쇄**: 층별 수량 필드와 새 "선제작요청서" print format으로 엑셀 PDF를 대체한다.

- 진행 순서 제안: 2단계 → 시트 → 인쇄. DHS에 "Not supplied" 필드 추가(2단계 선행).
- 도면에서 SO 품목을 자동으로 만드는 방안(설계팀 엑셀 → DR/SO 초안)은 [도면 자동화](#drawing-automation).

## 사례: SO-1G0-62027-001-001-32267-01 Pair Door 옵션 중복

- **현상**: Pair door 1(idx 46, TC-MP-P1B-P-C26-4054-P)의 Active Leaf(idx 55, TC-MP-ALAGDA40T)에 TC-OPT-012(클로저 홈), TC-S-HW-145(D70 클로저), TC-S-HW-221(드롭 실)이 2번씩 있고, Inactive Leaf(idx 62, TC-MP-ALAGDI40T)에는 하나도 없다. Pair door 2(idx 63, Leaf 72 / 79)도 같다.
- **원인**(프로그램 버그가 아니라 입력 과정):
  1. 2026-12-10 rev -00 작성자가 단일 문 블록을 복사하고 두 번째 Leaf를 추가했다.
  2. 두 Leaf가 모두 Active인 상태에서 다시 넣은 옵션 행이 기본값 Leaf 1로 갔다. 8분 뒤 Leaf 2가 Inactive로 바뀌었다.
  3. Door 2는 Door 1을 복사해 만들었다.
  4. rev -01(2026-12-14 amend)이 그대로 이어받았다. 11월 이후 SO 중 이런 모양은 이 두 문뿐이다.
- **영향**: PBM-TC-26-200에 D70 클로저와 드롭 실 TC-DROP-SEAL-ALAGD(W:846)가 Leaf마다 2배로 잡힌다.
- **결정할 것**: ① SO 수정 방법(요청자 amend 또는 승인 후 직접 수정) → 수정 후 PBM-TC-26-200 Get BOM Items + Generate Billing 재실행, PBM 세션 통보(PBM 보드 #123). ② 선택 창 개선: 각 Leaf에 Active/Inactive와 품목을 표시하고, 그 품목이 없는 Leaf를 기본값으로.
- **참고**: Inactive Leaf에도 클로저·드롭 실이 필요한지는 요청자가 알려줘야 한다. 그 Leaf BOM에는 이미 드롭 실이 있고, Door에 하부 플러시볼트 + 드롭실 키트(TC-S-HW-169)가 있다.

## 운영 메모

- SO 초안은 약 1.5초마다 자동 저장된다. 저장하지 않은 새 SO는 자동 저장되지 않으므로(`auto_save_now`가 `frm.is_new()`면 건너뜀) 시험에 안전하다.
- Headless 시험: 폼 스크립트는 함수 스코프에서 eval되므로 `(0,eval)(cur_frm.meta.__js)`로 전역화한다.
- 폼 JS는 저장 즉시 반영(developer_mode=1), .py는 HUP 또는 `bench restart` 필요 → [서버·배포 운영](#server-ops).
- SO Archive Index(`/app/so-archive-index`)는 mpr / contract_no / job_id를 Data로 복사해 둔다. Project 변경 때 별도 갱신이 필요하다.
- 한국 색상 상위 20(2020~2026, 527 프로젝트, 주문 2,777건 = One Clestra 2,648 + CSO 129): TR-K(74 프로젝트), 7099(69), 9104(51), 9906(47), C9104(31), 4003, R9003, J5018, R9016, 9123, C9123, C9906, K5025(행 수 최다 4,915), 72775, R9910, N20, 9126, C7100, 9902, C7099. "C" 접두 코드의 뜻은 모른다.
- 위키 수정은 Wiki 세션에 요청한다(예: SO 작성 "3. Items"의 3-8 항목, Item 문서의 "Option의 Product Section").

## 결정 이력

- 2026-08-21 — Equal Leaf W(`equal_leaf_w`) 추가 — Pair Leaf 폭 = Door 폭 / 2.
- 2026-12-03 — 옵션 자리를 Item `product_section`으로 자동 결정(UI만, 저장 구조 유지), 기존 SO는 그대로 — 해외 디비전이 문틀/문짝 입력 방식을 이해하지 못함.
- 2026-12-03 — Pair Door는 Leaf 1 / Leaf 2 중 선택, 선택지 "Frame" → "Door" — 세용님 요청.
- 2026-12-03 — Product Section 값 Door/Leaf/Panel 추가(Door 아래면 Door/Leaf처럼, Panel 아래면 그대로) — 세용님이 권장안 선택.
- 2026-12-03 — Door 색상 변경을 Leaf로 전파(FB-00357, 화면만) — 문짝 색상 누락 방지.
- 2026-12-03 — 제출 시 한 번 Zone 순 재정렬(eb3e184c) — 세용님 선택.
- 2026-12-07 — Leaf 없는 Door의 옵션은 첫 Leaf 추가 시 자동 이동(7e10f1d7) — 입력 순서 무관.
- 2026-12-08 — SO 데이터 해석 규칙(live = 최고 revision, 색상 = row color, 제품 = item_type + product_type) 확정 — Clea가 프로젝트 사양을 정확히 답하도록.
- 2026-12-11 — 같은 Project로 복제하면 Sub No 유지·DHS 재사용, 다른 Project면 새 Sub No·DHS 복사(FB-00359 / 00360, 3a4f7c86) — 사용자 요청 "Sub no를 빼주세요".
- 2026-12-11 — `revision_no` no_copy=1, 기본값 "00"(FB-00361, 5f42b69f) — 복제 시 revision 승계 방지.
- 2026-12-14 — 선제작 요청서는 "엑셀 업로드" 대신 CSO 안의 "엑셀처럼 작성하는 시트"로 가자고 제안 — 세용님 질문에 대한 답, 결정 전.

## 미결 사항

- [ ] 2026-12-14 — SO-1G0-62027-001-001-32267-01 Pair Door 옵션 중복: SO 수정 방법, 선택 창 개선 — Sales Order 보드 Waiting on Seyong, PBM 재생성은 Waiting on Others (보드 #123)
- [ ] 2026-12-14 — 선제작 시트 설계 결정 4건: ① 업로드 대신 시트 ② 층별 수량을 데이터로(이전 결정 "총수량 + remark" 변경) ③ 엑셀 PDF를 CSO 인쇄로 대체 ④ 구현 순서·착수 시점. 추가: DHS "Not supplied", 규칙 담당자, 한국 먼저 할지 — 대기 (보드 #122)
- [ ] 2026-12-14 — Netflix 2차 / 3차의 CDCM 키 실린더 흑색 / 표준 값이 DHS와 SO 사이에서 서로 바뀌어 있음 — 확인 필요(보고만 함)
- [ ] 2026-12-14 — Netflix 양개 2000 힌지 정본(도면 H:PC vs 엑셀·SO H:WC)과 미사용 DHS `NETFLIX SEOUL-SW-P-GEN-2000-01` — 실무자 확인 중
- [ ] 2026-12-11 — Product Section 정리: KR Sub Contract 266개 중 259개 비어 있음, TC Price Study 745개 중 742개 비어 있음, Option 품목(KR 132, TC 72)은 모두 채움. KR-OPT-108이 Panel로 지정된 의도 미확인 — 담당자 진행 중 (보드 #95)
- [ ] 2026-12 — Approved 42726-03의 Leaf 10행이 TBC 색상(Door SPBS04454, Taicang 건): Clea로 직접 고칠지 요청자에게 맡길지 — 미결 (보드 #99)
- [ ] 2026-12-03 — 오래된 미결 4건: ② 21077-02 ↔ DR-3W0-21075-001-01 연결 ③ KR-SC-256 ④ 42679-00의 LH Leaf(① 내용 미확인) — 미결 (보드 #24)
- [ ] 2026-12 — SO Scan Connections 건수를 다른 디비전에 숨길지(Frappe Connections 건수는 권한 hook 무시) — 미결 (보드 #82)
- [ ] 2026-12 — One Clestra SO → CSO 이관 계획 승인 — 미결 (보드 #49) → [One Clestra 레거시 이관](#one-clestra)
- [ ] 2026-12-04 — CSO item_type 구분 (보드 #76), Doctype별 CSS 통일(CSO·PBM부터) (보드 #78) — 진행/대기
- [ ] 2026-11-27 — DR 개선 제안 중 CSO 관련: CSO 통화 규칙 정렬, 같은 Project Group의 DHS를 CSO에서 고르기 — On Hold (보드 #36)
- [ ] 2026-12-14 — equal_leaf_w=1인 Draft PBM 3건(PBM-IN-26-032, PBM-IN-26-035, PBM-TC-26-045)은 담당자가 Get BOM Items를 다시 눌러야 FB-00363 수정이 반영됨 — 담당자 몫
- [ ] 2026-12-08 — "C" 접두 색상코드(C9104, C9123, C9906, C7100, C7099)의 의미 — 확인 필요

## 관련 페이지

- [견적·PCS](#quotation) — PCS가 읽는 SO 금액
- [Project · Project Group · Job ID](#project) — 계약번호·MPR 변경과 SO 이름
- [PBM](#pbm) — Get BOM Items, BMP
- [Design Request](#design-request) — Get Items from Design Request, so_status
- [코드·ID 체계](#codes) — SO 이름 자리, Cost Code
- [Item](#item), [Item 속성·하드웨어 매핑](#item-attributes) — Product Section, 하드웨어 Item
- [Formula Library](#formula-library) — Sales Order Formula, Leaf 치수
- [도면 자동화](#drawing-automation) — 도어 태그 → SO 필드 매핑
- [One Clestra 레거시 이관](#one-clestra) — One Clestra SO, SO Scan, OC Hardware Spec

## 출처

- "Sales Order" 세션 (2026-08-25 ~ 2026-12-14; 직접 열람 2026-12-03 ~ 12-14, 이전 구간은 12-03 / 12-07 / 12-11 / 12-14 요약)
- "PBM (Project Billing Master)" 세션 (2026-11-30 ~ 2026-12-14) — BMP, Zone 정렬, FB-00363, SO-32267 영향
- "Project & Project Group" 세션 (2026-11-27 ~ 2026-12-14) — Clea project_specs 규칙, 계약번호·MPR 연쇄
- "Quotation" 세션 (2026-11-30 ~ 2026-12-14) — PCS 연동
- "Design Request" 세션 (2026-11-27 ~ 2026-12-14), "Drawings management" 세션 (2026-11-23 ~ 2026-12-14), "Netflix Seoul 프로젝트 파일 검증" 세션 (2026-12-14) — DHS, Netflix SO
- "Wiki" 세션 (2026-07-30 ~ 2026-12-14) — 위키 SO 작성·revision-no 페이지
- "eClestra Main" 세션 (2026-12-03 ~ 2026-12-14) — BMP 메일 실패 진단
- GitHub `unspaces/clestra_app` (코드 기준 `9d1ae84`, 2026-05-15) — 필드, 가격·VP·Computation·환율 로직
- 아티팩트 "eClestra Permission Assignment Worksheet" — https://claude.ai/artifact/LR2UZmFakdXAxsFebqFR4b (2026-07-31)
- 아티팩트 "ONE CLESTRA — Sales Order" — https://claude.ai/artifact/HmPdGr9YA2VP7wSDBfpLyV (2026-07-31)
- 아티팩트 "eClestra 도면 기반 견적·설계·SO 자동화 분석" — https://claude.ai/artifact/J616Wes64QbETGaamBYsTW (2026-12-14)
- 아티팩트 "AI at Clestra — EXCOM" — https://claude.ai/artifact/HCnzNNVkhUXvEjGgc84exZ (2026-11-17) — 사용 통계
