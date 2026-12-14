# Item 속성·하드웨어 매핑

> **요약** 제품 속성(색상, 두께, 유리, 하드웨어, 도어 프레임 사양 등)은 ERPNext Item Variant가 아니라 **Item Custom Field + Link 마스터**(Product Color, Selection Library, Product Thickness 등)로 표현한다.
> 먼저 알아 둘 것: ① 도어 프레임 Item의 속성(Product Type, Frame Code, Applicable Leaf Thickness …)이 Formula Library 조건식의 변수다 — 값이 비면 치수가 빈다. ② 조건식은 위에서부터 처음 맞는 행이 이기고, 값은 Item 폼과 글자 그대로 같아야 한다. ③ Selection Library 하드웨어 값 → 실제 Item 연결(Item Mapping)은 Korea 187종 중 27종만 후보가 하나다(2026-09-28).

## 속성은 Item 필드와 Link 마스터로 나뉜다

| 속성 | Item 필드 | 마스터(Link 대상) | 주로 쓰는 문서 |
|---|---|---|---|
| 색상 | `color` | Product Color | CSO 행 색상 9종, Zone, PBM, DR, DHS Child |
| Leaf 두께 / 유리 두께 | `leaf_thk` | Product Thickness | CSO `glass_a`·`glass_b`, PBM, DR |
| Leaf 재질 / Active 상태 | `leaf_material`, `leaf_act_status` | Selection Library | CSO 행(fetch), Formula Leaf 변수 |
| 하드웨어·유리 종류·힌지·키퍼 | – (주문 행·DHS에 있음) | Selection Library | CSO 행, DHS, BOM Creator, PBM |
| 옵션 이름 | – | Hardware Options | CSO 행 `hw_options` / `price_study` / `sub_contract`(Data로 저장) |
| 인쇄 그룹 | `print_group`, `multiple_print_groups` | Print Group / Multiple Print Group | PBM·SO 인쇄 |
| 제품 라인 | `product_type`(Select 25종) | – (CSO 행 `product_type`은 Selection Library, 제품 라인 마스터는 Product Name) | Formula 조건, SO 집계 |
| 도어 프레임 사양 | `door_set_type`, `door_open_type`(repo) + live 필드 `frame_code`, `door_leaf_thk`, `frame_hinge_type`, `transom` | – | Formula 조건 변수 |

- 제품 라인 표기가 세 곳에 있다: Item `product_type` Select, Selection Library `opt_name = Product Type`, doctype `Product Name`. 조건식에서는 Item 값(예 `"Mplus (P94+)"`)을 쓴다.
- Item 필드 전체 목록은 [Item](#item).

## 속성 마스터 목록

| DocType | 이름 규칙 | 핵심 필드 | 쓰는 곳 |
|---|---|---|---|
| Product Color | `field:color` | color(Color Code, unique), is_active, color_name·billing_color(Link Color), is_conditional, conditional_color_rule, formula(Code, read-only) | 12개 DocType + Item.color + BOM Creator `color`·`leaf_color` |
| Conditional Color Rules (T) | – | field_name, condition, value(Link Item), result_color(Link Product Color), is_else | Product Color |
| Selection Library | `field:opt_value` (검색 opt_value, opt_value_kr) | opt_name(분류), opt_value·opt_value_kr(unique), numeric_value, is_active, project_only, related_product(Product Type Multiselect); live: Item Mapping 표 | 13개 DocType + Item + BOM Creator |
| Product Thickness | `field:thk` | type(Panel Glass / Leaf Glass / Leaf / Panel & Leaf Glass / Glass PO (KR)), thk(unique), is_active | CSO·DR·PBM 행, Item.leaf_thk |
| Hardware Options | `field:name1` | name1(unique), description, is_active, type(Door Option / Sub Contract / Price Study) | CSO 옵션 선택 |
| Print Group | `field:cat_name` | cat_name(unique), product_type(hidden) | Item, Multiple Print Group |
| Multiple Print Group (T) | – | product_type, group_name(Link Print Group, 필수), group_order, door_set_type, door_open_type | Item.multiple_print_groups |
| Product Name | `field:naming_series` | product_code, product_name(unique), naming_series(unique), naming_preference(Product Code / Product Name / Product Code (Product Name) / Product Name (Product Code)) | Product Cover(PBM), Product Type Multiselect/Table |
| Product Type Multiselect / Product Type Table (T) | – | product_type → Link Product Name | Selection Library.related_product, Project References |
| Panel Type | `field:panel_type` | panel_type | Project References(Panel Type Multiselect) |
| Door Combi | hash | door_combi | Project References(Door Combi Multiselect) |
| Additional Features | `field:option` | option | Project References(Additional Features Multiselect) |
| Color Multiselect (T) | – | Link Color | Project References |
| Applicable Country Multiselect (T) | – | Link Country | 적용 국가 선택 |
| Door Type (T) | – | single_door, pair_door, sliding_door, others | Site Check 체크리스트(Item의 도어 구분과 별개) |
| Product Features (T) | – | offset / center / single / double_glazing, others | Site Check |
| Product Type Checklist (T) | – | baya, p61a, loft, m1, mplus, btj6, pleinair, operable_wall, others | Site Check, Inspection, Product Options |
| Product Options (T) | – | product_option → Link Product Type Checklist | |
| Finish Material Details (T) / Finish Material List Builder | – / `field:finish_list_name` | 마감재 목록 | Site Check |
| MPR Code | `field:mpr` | order_type, country_code, local_currency(라벨 Region), mpr(read-only, unique) | Project.mpr. 코드 규칙은 [코드·ID 체계](#codes), [Project](#project) |
| Costing Rate | `format:{type}-{rate}-{start_date}` | factory(Gumi / Taichang), type(VP / MFG / Overhead), rate, start/end_date, status | 원가 비율 |
| Option Master | – | 7필드(내용 확인 필요) | Clestra Selling |
| Formula Code Set, Formula Variable (live) | – | Item 코드 묶음, 등록 변수 | [Formula Library](#formula-library) |
| Item Bundle (live, 759건), Item BOM Alias (live), Cost Code (live) | – | 확인 필요 | SO 묶음 추천(`get_bundle_recommendations`), BOM 별칭, 원가 코드 |

- (T) = child table. MPR Code는 Clestra App과 Clestra Manufacturing 두 모듈에 같은 이름 폴더가 있다(live는 Manufacturing 사용).
- 2026-12-03부터 Additional Features, Door Combi, Panel Type, Print Group, Formula Code Set, Formula Variable, Item BOM Alias, Option Master, Costing Rate, Finish Material List Builder 등 27개 doctype은 Custom DocPerm으로 관리한다 → 권한은 `/app/permission-manager`에서만 바꾼다([계정·권한](#permissions)).

## Selection Library는 opt_name으로 나뉜 통합 선택값 마스터다

- opt_name 값: Product Type, Glass Type, Glass Type (KR), Door Closer, Handle Direction, Hinge & Keeper, Hinge, Keeper, Hinge Type, Number of Hinge Holes, Leaf Material, Leaf Active Status, Auto Drop Seal, Astragal, Flush Bolt, FGD, Tape & Seal Color, Fixing Screw Cap, YesNo, CL CH Type, Base Type, HW Mortise, HW Handle, HW Key Cylinder, door_hw_values.
- 문서 이름 = `opt_value`(전사 unique) → 같은 글자의 값을 두 분류에 둘 수 없다. 한글 표기는 `opt_value_kr`(역시 unique).
- Link하는 곳:

| 문서 | Selection Library 필드 |
|---|---|
| Sales Order Finished Items (CSO 행) | product_type, keeper, hinge, handle_direct, glass_type |
| Door Hardware Spec | mortise, handle, key_cylinder, door_closer, fgd_info, tape_seal_color, fix_screw_cap |
| BOM Creator / BOM Creator Item (Custom Field) | hinge_type, hinge_num, leaf_act_status, astragal, auto_drop_seal, tape_seal_color, fix_screw_cap, fgd_info, door_closer, key_cylinder |
| Item | leaf_act_status, leaf_material |
| Zone / Sales Order Zone | product_type 등 |
| 그 밖 | PBM Item·Sub Item, Design Request Product, Quotation Master, Clestra Quotation Item, Estimate Glass Costing·Glass Blind PO(glass_type) |

- 힌지 종류 값 예(PBM·BOM Creator): `CL-300AS`, `CL-300 (Frame Fix)`, `BUTT(4"x3")`, `CL-400`, `M195 Pivot`, `Concealed Hinge`, `Custom`. 자동 지정 규칙은 [PBM](#pbm).
- **Item Mapping**(live): 각 Selection Library 문서의 표에서 하드웨어 선택값을 실제 Item 코드에 연결한다. 확정은 이 표에서만 한다(아래 매핑 절).

## Product Color는 조건부 색상 규칙을 공식으로 컴파일한다

- `is_conditional = 1`이면 `conditional_color_rule` 행을 `before_save`에서 Python 코드(`formula`, read-only)로 만든다. else 규칙만 있으면 `return <else 값>`.

| Conditional Color Rules 필드 | 값 |
|---|---|
| field_name | Door Frame / Leaf Item Code / Sub Contract / Door Option |
| condition | `=` / Not Equal / In / Not In |
| value | Link Item (예: 도어 프레임 Item이 X면) |
| result_color | Link Product Color (색상 Y) |
| is_else | else 행 |

- 규칙 값이 Item 코드이므로 Item 코드가 바뀌면 조건부 Product Color를 다시 저장해야 한다(2026-08 역전 계획 6단계: 15건 재저장).
- 없는 색상 코드는 어느 문서에서든 저장 시 자동 생성된다([Item](#item)).
- CSO 행 색상 필드: `color`(Overall) + `color_frame`, `color_transom`, `color_leaf`, `color_lipseal`, `color_panel`, `color_clch`, `color_base`, `color_junction`. PBM·QR·BOM은 행의 `color`만 쓴다([Clestra Sales Order](#sales-order)).
- 권한: Manufacturing / Design Manager = 읽기·쓰기·생성·삭제, User = 읽기·쓰기·생성.

## 도어 프레임 속성이 Formula 조건 변수다

PBM과 Sales Order Formula는 최상위 Door 행의 `door_frame` Item에서 속성을 읽는다(`FRAME_ATTRIBUTE_FIELDS` / `get_frame_attributes(door_frame)`, 커밋 27484d5).

| Item 필드(폼 라벨) | 조건식 변수 | 값 예 | 테스트 방법 |
|---|---|---|---|
| Product Type | `product_type` | `"Mplus (P94+)"`, `"ALTO"`, `"M1 (P94)"`, `"Align (P95)"` | `==`, `in [...]` |
| Door Set Type | `door_set_type` | Single, Pair | `==` |
| Frame Code | `frame_code` | C26, C32, C42 | `in ["C26", "C32"]` |
| Applicable Leaf Thickness | `door_leaf_thk` | 40T, 43T, 44T, 45T, 54T, 70T (복수 값) | `"40T" in door_leaf_thk`, `has_any(...)` |
| Frame Hinge Type | `frame_hinge_type` | Butt, Pivot, Floor | `==` |
| Door Open Type | `door_open_type` | Swing, Sliding | `==` |
| Transom | `transom` | `"Full height"`, `"Double glazing transom"` … | `==` |

| Leaf 속성(Leaf Item) | 변수 | 값 예 |
|---|---|---|
| Leaf Thickness | `leaf_thk` | 40T, 44T, 54T |
| Leaf Active Status | `leaf_act_status` | Active, Inactive |
| Leaf Material | `leaf_material` | AL 등 |
| Leaf Glazing | `leaf_glazing` | All Glazed, Vision Light, Half Glazing, Flush Glazing |

- Leaf 변수는 `sales_order_formula.LEAF_ATTRIBUTE_FIELDS` + `leaf_item_code`. PBM(f793b450)과 SOF가 공급한다(2026-11-10, FB-00341).
- PBM에서 Pair 도어의 Leaf A·B는 각자 행이며 자기 Item의 Leaf 속성을 받는다. **Door 행 바로 아래 BOM 품목은 Leaf A 속성만 본다.**
- 주문 행에서 오는 조건 변수: `door_frame`, `astragal`(Y/N, 양개 맞댐재 — Item 속성 아님), `leaf_item_code`, `sub_contract`. 크기 변수(width, ch, leaf_width …)는 [Formula Library](#formula-library).
- Leaf 재질은 도어 속성이 아니다 → AL Leaf는 별도 공식(`COND (AL40T_…)`, `COND (AL44T_…)`)을 쓰고 BOM이 어느 공식을 쓸지 정한다.
- 프레임 코드 끝 `-B` / `-P`: B = 잼 공제 6mm(`width-44*2-6`), P = 7mm(`width-44*2-7`); Butt / Pivot 힌지 계열과 대응.

## 조건식 4규칙 (Door Attribute Conditions)

1. **값은 Item 폼과 정확히 같게**(대소문자·공백 포함). `"Mplus (P94+)"`는 맞고 `"MPLUS"`는 안 맞는다.
2. **Applicable Leaf Thickness는 복수 값 → `in`으로 테스트**. `door_leaf_thk == "40T"`는 "40T, 54T" 프레임에서 절대 참이 안 된다. 여러 후보는 `has_any(door_leaf_thk, ["40T", "43T", "44T"])`(2026-12-04 추가, PBM·SOF에서만; 견적·힌지 공식 불가).
3. **첫 번째로 일치하는 행이 쓰인다 → 좁은 행을 넓은 행 위에.** 예: 40T 프레임은 "40–45T" 행과 "40T with astragal Y" 행 모두 일치 → 40–45T가 위면 astragal 행은 실행되지 않는다.
4. **비어 있는 속성은 아무것과도 일치하지 않는다** → Frame Code나 Leaf Thk가 빈 Item은 치수가 비게 된다.

- 함정: `door_leaf_thk & {...}`(집합 연산)는 저장 시 `&`가 `and`로 바뀌어 항상 참 → 금지. `leaf_glazing == "All Glazed" or "Vision Light"`는 항상 참 → `leaf_glazing in ["All Glazed", "Vision Light"]`.
- 매칭 행이 없는 조합은 빈 값이다(Mplus Pair C42, M1 C26, FGD / AL / Wood 프레임 등). "의도된 폴백 없음" — 사용자 확정.
- 효과 예: `COND (AL40T_AC_leaf_width)` 66행 → 속성 조건 11행, 예 `product_type in ["Mplus (P94+)", "ALTO"] and door_set_type == "Pair" and frame_code in ["C26","C32"] and "40T" in door_leaf_thk and astragal == "Y"`.
- 2026-09-15 속성 조건으로 바꾼 공식(Clestra Korea만, Taicang 공식은 유지): `COND (leaf_width)`, `COND (AL40T_AC_leaf_width)`, `COND (AL40T_INA_leaf_width)`, `COND (AL44T_AC_leaf_width)`, `COND (AL44T_INA_leaf_width)`. 이후 2026-12-01 `A-COND(...)` 베이스로 통합됐다([Formula Library](#formula-library)).

## Formula Code Set은 속성으로 표현할 수 없을 때만 쓴다

- Formula Code Set = 같은 규칙을 따르는 door frame Item 코드 묶음. 조건에 `door_frame in {LEAF_H_42}`처럼 세트 이름을 쓴다(조건에서만 펼쳐짐).
- 이름 읽는 법: `LEAF_W_` / `LEAF_H_` = 계산 치수, `_GIVEN_` = 사용자 입력값 통과, `SGL` / `PAIR`, `B` / `P` = 잼 공제 6 / 7mm, `TC_` = Taicang 전용.
- 2026-09-10 도입 결과: 조건 행 2,242 → 561, 공식 74개 재작성(KR 50, TC 24), 세트 82개, 10,560개 입력 조합에서 이전 버전과 차이 0. 공식 이름·BOM 링크·Sales Order Formula 무변경, 이전 버전 74개 보관.
- 현재 우선순위: **도어 속성 조건 → (불가하면) Code Set → (한 프레임 예외) 리터럴**. 세부는 [Formula Library](#formula-library).

## 새 도어 프레임을 추가하는 절차

1. Item을 만든다: company, 코드(계열 규칙은 [Item](#item)), `product_section = Door`, Product Type, Door Set Type, Door Open Type.
2. 도어 속성을 모두 채운다: Frame Code, Applicable Leaf Thickness(해당 두께 전부), Frame Hinge Type, Transom. 값은 기존 Item과 글자 그대로 맞춘다. → 속성 조건 행이 자동으로 이 프레임을 잡는다.
3. 공식이 Code Set을 쓰면 **공식이 아니라 Formula Code Set**을 열어 해당 세트(예 `LEAF_H_42`)에 코드를 넣고 저장한다 → 그 세트를 쓰는 모든 공식이 즉시 재빌드된다. 프레임은 보통 치수(leaf width, leaf height, open width)마다 세트 하나씩에 속하므로 치수마다 반복한다.
4. 이 프레임만의 예외는 행에 리터럴 `door_frame == "KR-MP-C2SG-3M"`으로 쓰고 속성 행보다 위에 둔다. 리터럴·세트·속성 조건은 한 공식에 섞어도 된다.
5. 짝이 되는 Leaf Item에 `leaf_thk`, `leaf_act_status`, `leaf_material`, Leaf Glazing을 채운다.
6. BOM / BOM Creator의 치수 Link 열에 공식을 지정하고, PBM Get BOM Items 또는 SO에서 Leaf 치수가 나오는지 확인한다. 이미 계산된 PBM·SO 값은 Get BOM Items를 다시 돌리기 전까지 바뀌지 않는다([PBM](#pbm)).
7. 도면이 있으면 Item의 "Drawing (DXF)" 필드로 올린다(사이드바 첨부 금지 → public이 됨).

## Korea 하드웨어 Item 매핑 (Selection Library → Item, 2026-09-28)

- 대상: DHS에서 실제 쓰이는 Clestra Korea 하드웨어 **187종**, DHS 사용 합계 **2,103**건.
- 분류: 후보 1개(그대로 둘 만함) **27** / 후보 여럿(골라야 함) **113** / 후보 없음(직접 입력) **47**.

| 하드웨어 필드 | 종 수 | 후보 1 / 여럿 / 없음 | DHS 사용 합 |
|---|---|---|---|
| Mortise | 63 | 14 / 36 / 13 | 427 |
| Handle | 65 | 5 / 41 / 19 | 441 |
| Key Cylinder | 34 | 6 / 22 / 6 | 248 |
| Door Closer | 14 | 1 / 10 / 3 | 178 |
| Auto Drop Seal | 5 | 1 / 2 / 2 | 456 |
| Tape & Seal Color | 3 | 0 / 2 / 1 | 183 |
| Fixing Screw Cap | 3 | 0 / 0 / 3 | 170 |

| 많이 쓰는 값 | DHS 사용 | 후보 Item |
|---|---|---|
| Auto Drop Seal "Athmer M1B" | 428 | `KR-SC-060` Auto drop seal - Athmer M1B (2024.01) (by FAC) |
| Mortise "BKS B-1314(B/S=30)" | 121 | `KR-SC-124` |
| Handle "lever Handle" | 108 | 없음(일반명) |
| Fixing Screw Cap "Standard" | 98 | 없음 |
| Door Closer "GEZE Boxer" | 63 | `KR-SC-183`(for KR) / `KR-SC-087`(for Overseas) |
| Mortise "ECO510(B/S=35)" | – | `KR-SC-251`(후보 1개) |

- 후보 점수: 값 이름에서 뽑은 브랜드·모델 토큰과 백셋(B/S) 일치도. B/S 불일치 감점, `(Outdated)` 감점, Item Price가 있으면 가점. 브랜드·모델이 하나도 안 겹치면 후보 없음(`lever Handle`, `Pull Handle`, `Standard` 같은 일반명).
- 품명 꼬리표: `(by FAC)` 공장 공급 / `(by DIV)` 지사 공급(레거시 원가 코드 `AD01_G` / `AD01_D` 구분과 같은 것으로 보임, 확인 필요), `(for KR)` / `(for Overseas)`.

### 매핑 확정 절차

1. 검토 페이지(아티팩트)에서 후보를 본다. 체크 표시는 브라우저 localStorage에만 저장되는 진행 표시다.
2. 확정은 ERPNext의 해당 Selection Library 문서 **Item Mapping** 표에서 한다.
3. 후보가 1개여도 확인한다: `Dead Lock` → `KR-OPT-031`(cut-out 비용 항목), `Miwa Electric Mortise` → ASSA ABLOY EL460은 오매핑 사례.

- 활용 방향: DHS 값으로 옵션·외주 행을 자동 생성하는 "HW Spec Item Rule"(설계안)이 이 매핑을 전제로 한다([Clestra Sales Order](#sales-order)).

## Item 속성 채움률 (Item Attribute Coverage, 2026-10-02)

전 Division · 활성 Item 기준. Item 검색(속성 필터) 안내 메일용으로 집계했다.

| Item Type | Items | 속성(필터) | 값이 있는 Item |
|---|---|---|---|
| Door | 1,181 | Set Type | 998 (85%) |
| | | Open Type | 928 (79%) |
| | | Door Leaf Thk | 789 (67%) |
| | | Frame Hinge Type | 782 (66%) |
| | | Transom | 770 (65%) |
| | | Frame Code | 667 (56%) |
| | | Handle Direction | 0 (0%) |
| Leaf | 1,080 | Leaf Thk | 764 (71%) |
| | | Active Status | 754 (70%) |
| | | Leaf Material | 572 (53%) |
| Panel | 3,227 | Panel Set Type | 12 (0.4%) |

- Frame Code 56%, Door Leaf Thk 67% → 속성이 빈 도어 Item은 속성 조건 공식에서 치수가 빈다(규칙 4).
- Handle Direction 0%, Panel Set Type 0.4%는 사실상 비어 있어 필터로 쓸 수 없다.

## 결정 이력

- 2026-09-10 — Formula Code Set 도입, 74개 공식 재작성(결과 동일) — 프레임 추가를 공식 수정 없이 세트 편집 한 번으로.
- 2026-09-10 — 발견된 기존 공식 오류 5건은 계산값이 바뀌므로 자동 수정하지 않고 결정 대기.
- 2026-09-15 — Clestra Korea Leaf 폭 공식 5개를 도어 속성 조건으로 전환, Taicang 공식은 유지 — 코드 목록 관리 부담 제거.
- 2026-10 (일자 확인 필요) — 조건을 Item 코드 대신 도어 속성으로 작성(27484d5) — 코드셋 관리 부담.
- 2026-11-10 — Leaf 속성(leaf_glazing 등)을 PBM·SOF 조건 변수로 공급(f793b450) — FB-00341(Leaf Glazing을 조건으로).
- 2026-12-04 — `has_any` 함수 추가, 실수식 17행 변환 — 복수 값 두께 조건 단순화.

## 미결 사항

- [ ] 2026-09-28 — Korea 하드웨어 매핑: 후보 여럿 113종 선택, 후보 없음 47종 직접 지정, 오매핑(`Dead Lock`, `Miwa Electric Mortise`) 정정 — 이후 진행 상황 확인 필요
- [ ] 2026-10-02 — 도어 Frame Code 44%·Door Leaf Thk 33% 미입력, Handle Direction 0%, Panel Set Type 0.4% — 채움 담당·범위 미정
- [ ] 2026-09-10 — 공식 오류 5건(빈 leaf_width 가드 누락 등) 결정 대기 — [Formula Library](#formula-library) 참고
- [ ] 2026-12-14 — Item 도어 속성 필드(`frame_code` 등)·Selection Library Item Mapping·Formula Code Set은 live에만 있음 — repo 반영 여부 확인 필요
- [ ] 2026-12-14 — MPR Code 등 같은 이름 DocType 폴더 중복 — 정리 필요([전체 데이터 모델](#data-model))
- [ ] 2026-12-14 — Option Master, Item Bundle, Item BOM Alias, Cost Code의 필드·용도 — 확인 필요

## 관련 페이지

- [Item](#item) · [Formula Library](#formula-library) · [PBM](#pbm) · [Clestra Sales Order](#sales-order) · [Design Request](#design-request) · [코드·ID 체계](#codes) · [전체 데이터 모델](#data-model)

## 출처

- 아티팩트 "Door Attribute Conditions" (2026-09-15) — https://claude.ai/artifact/2bFhntbKfaJYiAtQfepNy6
- 아티팩트 "Formula Code Sets" (2026-09-10) — https://claude.ai/artifact/M6AF1e2guyqSnrKZkgp5GF
- 아티팩트 "Korea 하드웨어 Item 매핑 검토" (2026-09-28) — https://claude.ai/artifact/2Uuxodr8vZ7cNWvL65TnvE
- 아티팩트 "Item Attribute Coverage" (2026-10-02) — https://claude.ai/artifact/1ujzkEdaFcan5YWmAc2nT3
- 아티팩트 "item_reversal_plan.md" (2026-08-13) — https://claude.ai/artifact/LYJrJ9qRAmPv8g7SEt83S6
- 세션 "Formula Library" (2026-10-16 ~ 12-14; 09-04 ~ 10-15 미열람)
- 세션 "PBM (Project Billing Master)" (2026-11-30 ~ 12-14)
- 세션 "Sales Order" (2026-08-25 ~ 12-14, 직접 열람 12-03 ~ 12-14)
- 코드: repo `clestra_app` (코드 기준선 2026-05-15) — `clestra_app/doctype/product_color`, `selection_library`, `product_thickness`, `hardware_options`, `print_group`, `product_name` 등 DocType JSON, `patches/add_bom_creator_custom_fields.py`
