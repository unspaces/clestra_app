# Item (품목 마스터)

> **요약** Item은 ERPNext 표준 Item에 Clestra Custom Field를 붙여 쓰는 제품·부품 마스터다. 회사(Company)별로 분리되며 문서 이름은 `{company_abbr}-{item_code}`(예 `KR-MP-P1B-P-C26-DG-44-B`)다.
> 먼저 알아 둘 것: ① `item_code`는 unique가 아니고(회사 간 중복 허용), 2026-12 live에서는 `item_code == name`(접두어 포함)이다. ② `product_section`이 Sales Order 옵션 자리와 PBM BOM 전개를 정한다. ③ Item 코드를 바꾸면 같은 회사의 Formula Library 공식 안 코드도 바뀐다. 수동 SQL로 코드를 바꾸면 공식이 깨진다.
> ERPNext 품목 변형(Item Variant / Item Attribute)은 쓰지 않는다. 속성은 Custom Field와 Link 마스터로 표현한다([Item 속성·하드웨어 매핑](#item-attributes)).

## Item은 회사별로 나뉜 제품·부품 마스터다

- 쓰는 곳: [Clestra Sales Order](#sales-order) 행, [Design Request](#design-request) 행, [PBM](#pbm) 전개, BOM / BOM Creator, [Formula Library](#formula-library) 조건식, [견적](#quotation)(Quotation Master, QBOM), VP Management, [QR·포장](#packing-qr). repo JSON 기준 21개 DocType이 Item을 Link한다([전체 데이터 모델](#data-model)).
- 규모(시점별):

| 시점 | 건수 | 근거 |
|---|---|---|
| 2026-05-10 | 11,713 (모두 `company` 보유) | Custom Field 이관 패치 주석 |
| 2026-08-13 | 14,058 (정상 13,360 + 비정상 698) | item_code 역전 계획의 live 실측 |
| 2026-12-07 | 15,301 (Item 목록 전체) | Drawing (DXF) 필터 집계 |
| 2026-12 | 15,286 (모두 `item_code == name`) | PBM 세션 확인 |
| 2026-11 | "약 2만 건" | AI 발표 자료(어림값) |

- 회사 약어(접두어): `KR` = Clestra Korea(Gumi), `TC` = Taicang Factory, `IN` = India. `SPD-` 접두어도 관찰됨(어느 회사인지 확인 필요). 회사·약어 체계는 [코드·ID 체계](#codes) 참고.
- 변형(variant)을 쓰지 않는다: CSO 품목 검색 `search_item_by_name`은 `has_variants = 0`, `disabled = 0`, Factory(`set_warehouse`)의 company로 거르고, 검색어를 공백으로 나눠 AND 조건으로 찾는다.

## 문서 이름은 `{company_abbr}-{item_code}`이고 item_code는 unique가 아니다

| 항목 | 규칙 |
|---|---|
| docname | `{company_abbr}-{item_code}` (예 `KR-SC-124`, `KR-MP-P1B-C26-4054-B`, `TC-MP-FGS70A-IG`) |
| `item_code` unique | Property Setter `Item.item_code.unique = 0`. 2026-05 기준 의도된 회사 간 중복 88건 |
| `company` | Link Company, 필수, 목록·표준 필터, Quick Entry. 신규 Item은 로그인 User의 `company`가 기본값(`public/js/item.js`) |
| `company_abbr` | `company.abbr` fetch, hidden. 접두어 원천 |
| live 불변식(2026-12) | `Item.name == Item.item_code == {abbr}-{pure_code}`. 15,286건 모두 성립. `utils/item_rename.py`의 autoname이 둘을 같이 설정 |
| 조회 | `item_code` 열에는 인덱스가 없다 → `frappe.db.get_value("Item", <code>, …)`처럼 name으로 조회 |
| 목록 화면 | `item_list.js`: name 열·Status 열 숨김, 열 너비 item_name 50% / item_code 25% / company 15% |

- pure code = 접두어를 뺀 원래 코드(예 `SC-124`). 2026-08 이전 Formula 리터럴과 PBM CSV(`hw_options`, `sub_contract`, `price_study`)는 pure 코드로 저장돼 있었다.

### 이름 체계 변경 이력

| 순서 | 변경 | 패치 / 근거 |
|---|---|---|
| 1 | 초기 autoname `format:{item_code}-{company_abbr}`(접미어, 예 `X-TC`). 롤백 중 `name = item_code`로 생긴 Item에 접미어 복원 | `rename_items_append_company_abbr`(patches.txt 등록) |
| 2 | 이중 접미어(`X-TC-TC`) 되돌림 | `revert_double_abbr_items` |
| 3 | 접미어 → 접두어 `{company_abbr}-{item_code}` 전환. ERPNext rename 훅이 바꾸는 item_name·item_code는 스냅샷 후 복원 | `rename_items_abbr_prefix` (일자 확인 필요) |
| 4 | item_name 정리: rename 때 붙은 `-{abbr}` 제거, KR Finished Product 품명의 제품 접두어(`Mplus-` 등) 제거 | `strip_abbr_from_item_name`, `strip_product_prefix_from_item_name` |
| 5 | 2026-04-24 KR 코드 85건 신 체계로 변경(예 `MP-DGPDU-C26N-B` → `MP-P1B-P-C26-DG-44-B`) + BOM door_frame·Formula Library 코드 일괄 갱신 | `update_item_code_260424`, `update_bom_door_frame_item_codes_260424`, `update_formula_library_item_codes_260424` |
| 6 | 2026-05-07 ALTO(`AT-*`) 56건 변경(KR 네임스페이스) | `update_item_code_ALTO_260507`, `update_bom_door_frame_item_codes_ALTO_260507` |
| 7 | 2026-08-13 `item_code := name`(접두어 포함) 통일 결정 | 아래 절 |

- 1~4번의 순서와 일자는 패치 내용으로 추정한 것이다(확인 필요). 1번 외 패치는 patches.txt에 등록돼 있지 않은 일회성 패치다. 재실행하지 않는다.

## item_code := name 역전: 2026-08 계획, 2026-12 live에서 성립

- 계획 문서: "item_reversal_plan.md"(2026-08-13, 검토용·미실행 상태로 작성, 사람 GO 게이트 3개).
- 2026-12 기준 상태: PBM 세션이 live Item 15,286건 모두 `item_code == name`임을 확인했다 → 계획의 목표 불변식은 성립. 실행 일자·실제 적용 단계는 확인 필요. repo 스냅샷(코드 2026-05-15)의 `after_rename_item`은 아직 역전 이전(접두어 제거) 동작이다.
- 채택 이유: PBM과 Formula 두 서브시스템이 접두어 붙은 리터럴을 요구하고, 그래야 당시 깨져 있던 sub_contract SO 경로가 고쳐진다. "Formula Library는 pure 코드 유지" 가정은 기각.
- 규모(2026-08-13 live 실측): 정상 13,360 + 비정상 698 = non-collider 376(`rename_doc` + Link 캐스케이드) + collider 322(목표 이름을 다른 Item이 이미 가짐 → rename 금지, `item_code := name`만). 일괄 SQL 대상 13,682행, 코드 변경 14건, 데이터 7단계, 롤백 = 전체 복원.

### 계획된 코드 변경

| 위치 | 변경 |
|---|---|
| `utils/item_rename.py::autoname` | `doc.name = doc.item_code = target` |
| `after_rename_item` | `{abbr}-` 제거·복원 블록 삭제(코어 `item.py`의 `item_code = new_name`을 매번 pure로 되돌려 불변식을 깨던 원인), `tabItem Price.item_code_display` UPDATE 삭제, `frappe.flags.in_migrate`면 즉시 return |
| Formula 리터럴 전파 | `old_item_code` 스냅샷 + 따옴표 고정 정규식 `(door_frame\|leaf_item_code\|sub_contract)\s*[=!]=\s*["']literal["']`로만 치환. raw REPLACE 금지(`FLM-ETC` ⊂ `FLM-ETCH` 부분 문자열 문제) |
| autoname Property Setter 2개 | `expression:` 유지. `field:item_code`로 되돌리면 validate가 name을 item_code로 복사해 rename 흐름이 죽는다 |
| Resolver | `sales_order_formula._resolve_item_code` → passthrough. `project_billing_master.resolve_item_code_from_name`은 동작 무변경 |
| Item Price | `item_code_display` 필드·`overrides/item_price.py`·hooks override 삭제, `overrides/importer_patch.py` 삭제(Data Import의 Item Link 검증이 표준 name-only로 복귀), `item_price_list.js` WIDTHS 키 → `item_code`(누락 시 2026-08-04 'Sub Contra'/Rate 소실 회귀 재현) |

### 데이터 단계(한 patch, migrate 중 raw SQL만)

1. 376건 rename(`expected_name` 기준, 단순 CONCAT 금지).
2. PBM Item CSV(`hw_options`, `sub_contract`, `price_study`) pure → `{abbr}-pure` 결정론 매핑. company 판별: Taicang Factory가 아니면 Clestra Korea, 매핑 실패 시 그대로 통과.
3. `UPDATE tabItem SET item_code = name WHERE item_code != name`.
4. Formula Library / Condition Formula Detail 리터럴 pure → 접두어(astragal 제외; door_frame 72개 FL 행 + CFD, sub_contract 1 FL + 1 CFD).
5. BOM / BOM Creator `door_frame` Data CSV(조건부, 런타임 소비자 확인 필요).
6. 조건부 Product Color 15건 재저장.
7. Sales Order Formula 34건 재저장 + docname 어긋난 것 `rename_doc` + `rebuild_from_bom_creator(purge_stale=True)`.

- `doc.save()` 금지: `on_update` → `rename_on_item_code_change` 캐스케이드 사고.
- 배포: `bench migrate` → `bench restart`(순서 필수). 롤백: 코드 revert + DB 복원 + migrate + restart + `ensure_custom_permissions` 재실행. 서버 절차는 [서버·배포 운영](#server-ops).
- 검증(하드 게이트): `SELECT COUNT(*) FROM tabItem WHERE item_code != name` = 0, BOM Item / BOM Creator Item / Sales Order Item / Item Price / BOM의 끊어진 Link = 0, `tabSales Order Formula`의 `name != item_code` = 0.

## Custom Field 전체

repo 기준 Custom Field 38개(레이아웃 4개 포함) + Property Setter 1개. 2026-05-10에 erpnext `item.json` 직접 수정분을 `patches/add_item_custom_fields.py`로 옮겼다. 괄호 숫자는 이관 시점(2026-05)에 값이 있던 Item 수.

| fieldname | 라벨 | 타입 · options/Link | 용도 |
|---|---|---|---|
| `company` | Company | Link Company, 필수 | 회사 분리 (11,713) |
| `company_abbr` | Company Abbr | Data, hidden, fetch `company.abbr` | docname 접두어 |
| `old_item_code` | Old Item Code | Data, read-only (item_code 뒤) | rename 직전 코드 스냅샷(before_rename 훅). `update_item_code_260424`가 처음 생성 |
| `product_section` | Product Section | Select Door / Leaf / Panel (live에 Door/Leaf, Door/Leaf/Panel 추가), 표준 필터 | 품목 구분. SO 옵션 자리·BOM 전개 기준 (2,134) |
| `product_name` | Product Name | Select BaYa / BTJ6 / P61A / Fizz Box / M1 / M82 / P85 / Mplus / P81 / P85A / P85SY / P86A | 제품명 구분. doctype `Product Name`과 별개 (1,985) |
| `product_type` | Product Type | Select 25종: Align (P95), ALTO, Baya Slim (91), BTJ6, BTJ6 CR, CLESLINE50 CR, CP86 CR, DO1, Fizz Box - Crystal/London/Modern, Lignage, Loft (M82), M1 (P94), Merchendising, Mplus (P94+), Operable Wall, P61A, P85 Synops, P85A, P86A, P89L (Clean Room), pleinAir (P81), SYSTEMAGE, Wall Cladding | 제품 라인. 도어 속성 조건 변수 (830) |
| `door_open_type` | Door Open Type | Select Swing / Sliding (Door일 때) | 도어 속성 |
| `door_set_type` | Door Set Type | Select Single / Pair (Door일 때) | 도어 속성 |
| `handle_direct` | Handle Direction | Select RH / LH / RHR / LHR | 핸들 방향 (Door 채움률 0%) |
| `panel_set_type` | Panel Set Type | Select Single / Double (Panel일 때) | (Panel 채움률 0.4%) |
| `leaf_act_status` | Leaf Active Status | Link Selection Library (Leaf일 때) | Active / Inactive. CSO 행이 fetch |
| `leaf_thk` | Leaf Thickness | Link Product Thickness (Leaf일 때) | Leaf 속성 변수 |
| `leaf_material` | Leaf Material | Link Selection Library (Leaf일 때) | Leaf 속성 변수 |
| `color` | Color | Link Product Color | 기본 색상 (1,116) |
| `product_keyword` | Product Keyword | Data, 표준 필터 | 패킹·QR에 표시하는 키워드 |
| `print_hide` | Print Hide | Check, 기본 0 | 인쇄 숨김 (725) |
| `show_qty_bracket` | Show Qty. in Brackets | Check, 기본 0 | 인쇄 수량 괄호 표시 |
| `use_multiple_print_groups` | Use Multiple Print Groups | Check, 기본 0 | 다중 인쇄 그룹 사용 (659) |
| `print_group` | Print Group Name | Link Print Group (단일 그룹일 때) | 인쇄 그룹 (787) |
| `print_order` | Print Group Order | Int (단일 그룹일 때) | 그룹 내 순서 (799) |
| `multiple_print_groups` | Multiple Print Groups | Table Multiple Print Group (다중일 때) | product_type · door_set_type · door_open_type별 그룹·순서 |
| `exclude_from_cover` | Exclude From PBM Cover | Check, 기본 1 (item_group = Finished Product일 때) | 1이면 PBM Door Cover에서 빠지고 Sub Items로 감 (2,599) |
| `image_caption` | Image Caption (English) | Data | 이미지 캡션 |
| `image_caption_kr` / `image_caption_cn` | Image Caption (Korean / Chinese) | Data | 캡션 KR / CN |
| `item_name_cn` | Item Name (Chinese) | Data, 전역 검색, 굵게, Quick Entry | Taicang 라벨·포장 인쇄 때 우선 사용 |
| `app_country` | Applicable Country | Data | 적용 국가(PBM 행에도 `app_country`). 사용 규칙 확인 필요 |
| `supported_product_types` / `unsupported_product_types` | Supported / Unsupported Product Types | Data | 호환 제품 라인. 사용처 확인 필요 |
| `supported_product_sections` | Supported Product Sections | Data | 호환 섹션. 사용처 확인 필요 |
| `include_lm` | Include in LM | Check, 기본 0 | 켜면 SO LM·㎡ 합산 대상, 단가 단위 /M2 |
| `cost_code` | Cost Code | Data | SO Computation 원가 코드 집계 키 |
| `vp_rate` | VP Rate | Currency (재고 품목일 때) | Door/Leaf/Panel 외 품목의 VP (665) |
| `dimension_rule` | Dimension Rule | Select HEIGHT / WIDTH / ALL / NONE (stock_uom 뒤) | VP 치수 규칙. 패치 `add_item_dimension_rule_from_vp`가 VP Management `vp_table` 첫 행 값으로 채움 |
| `drawing_dxf` (live) | Drawing (DXF) | Attach, private, `.dxf`만 (image 뒤, Cost Code 위에 표시) | 2026-12-07 구현, 미커밋 |
| `custom_painted` (live) | 확인 필요 | 확인 필요 | 도장 옵션 불일치 검사(`get_painted_mismatches`, `check_painted_options`) |
| `frame_code` (live) | Frame Code | 확인 필요 | 도어 속성 C26 / C32 / C42 … |
| `door_leaf_thk` (live) | Applicable Leaf Thickness | 복수 값 | 도어 속성 40T, 44T, 54T, 70T … |
| `frame_hinge_type` (live) | Frame Hinge Type | Butt / Pivot / Floor | 도어 속성 |
| `transom` (live) | Transom | Full height / Double glazing transom … | 도어 속성 |
| `leaf_glazing` (live) | Leaf Glazing (확인 필요) | All Glazed / Vision Light / Half Glazing / Flush Glazing | Leaf 속성 변수 |

- 레이아웃 필드: `print_section`(Print Group Settings), `section_break_htcg`, `column_break_oqdz`, `image_captions_section`.
- 도어·Leaf 속성이 공식에서 어떻게 쓰이는지는 [Item 속성·하드웨어 매핑](#item-attributes).
- Custom Field는 hooks `fixtures`가 아니라 패치로만 관리한다. 새 필드는 패치를 추가한다([전체 데이터 모델](#data-model)).

## product_section이 SO 옵션 자리와 BOM 전개를 정한다

| Item에 줄 값 | 이 값을 주는 품목 | SO 옵션 행에서 일어나는 일 |
|---|---|---|
| Door | 도어 프레임(문틀), 문틀 전용 옵션·하드웨어 | Door 아래 그대로 |
| Leaf | 문짝, 문짝 전용 옵션·하드웨어 | Leaf 아래로 자동 이동(Pair면 Leaf 1 / Leaf 2 선택 창) |
| Panel | 판넬 | – |
| Door/Leaf (live) | 문틀·문짝 어느 쪽에도 붙는 Option / Sub Contract / Price Study | "Goes on" 선택 창(Door / Leaf) |
| Door/Leaf/Panel (live) | 판넬에도 붙는 옵션 | Door 아래면 Door/Leaf와 같고, Panel 아래면 그 자리 |
| 빈 값 | 분류 안 된 품목 | Door 아래 그대로 |

- 옵션(OSP: Option / Sub Contract / Price Study) 코드를 SO 행에 고르는 순간 자리가 정해진다(2026-12-03, UI만, 저장 구조 무변경). 세부 동작·함수는 [Clestra Sales Order](#sales-order).
- **Door/Leaf, Door/Leaf/Panel은 여러 부위에 쓰는 Option / Sub Contract / Price Study 품목에만 준다.** 경첩·키퍼 같은 하드웨어는 부모(Door 또는 Leaf)와 같은 값이어야 한다. PBM BOM 전개는 비OSP 하드웨어의 Section이 부모와 정확히 같을 때만 넣는다(`is_osp_field` 예외) → 하드웨어에 "Door/Leaf"를 주면 BOM Items에서 빠진다([PBM](#pbm)).
- Item 위키(`wiki-{lang}/item`)에 "Option의 Product Section" 절이 있다(2026-12-03).
- Product Section 데이터 정리 담당: Clestra Korea 데이터 담당자(2026-12-03 결정).

## Drawing (DXF): 부품 도면은 Item 필드에 private으로 붙인다

- live에만 있는 Attach 필드 `drawing_dxf`. 별도 doctype을 만들지 않았다(개정 이력·다대다·승인 요구가 아직 없음).
- 패치 `add_item_drawing_dxf`: Item에 붙은 `.dxf` File을 private으로 바꾸고 가장 최근 파일을 `drawing_dxf`에 연결, `File.attached_to_field` 설정.
- 2026-12-07 집계: set 46(Gumi `KR-` 반제품 프로파일·실·도어 프레임) / not set 15,255. 목록 Filter "Drawing (DXF)" is set / not set으로 거른다.
- **사이드바 첨부로 올리면 public이 된다**(Item `make_attachments_public = 1`). 반드시 필드로 올린다. private 기본값은 클라이언트 설정일 뿐 서버가 강제하지 않는다.
- Item DXF 이름(예 `MP-FPDU-C26`, `MP-FSDU-C32`)은 상세도면 Detail Code(`+D-FPDU-C26-FGD54N-…`)와 같은 체계다. 도면 활용은 [도면 자동화](#drawing-automation).

## 가격: Door/Leaf/Panel은 VP Management, 그 밖은 vp_rate → standard_rate

SO 행 단가 `get_calculated_price(item_code, product_section, height, width)` 규칙(repo 2026-05 기준선, live와 다를 수 있음):

| 행 section | 단가 원천 |
|---|---|
| Door / Leaf / Panel | VP Management(`product_name` = item_code)의 `vp_table`. 첫 행 `dimension_rule`이 NONE이면 첫 행 vp, ALL / HEIGHT / WIDTH면 `height_from < H ≤ height_to`, `width_from < W ≤ width_to` 구간 행의 vp (`use_vp = True`) |
| 그 밖(Option 등) | `Item.vp_rate > 0`이면 그 값을 VP로, 아니면 `Item.standard_rate` |

- `include_lm`이 켜진 품목은 단가 단위 "/M2", SO에서 `lm = width/1000 × qty`, `square_m = width × height / 1,000,000 × qty`.
- `cost_code`: SO Computation이 `price × planned_qty`를 `Item.cost_code`별로 합산(AA10 제외, AA10은 Σ vp × qty × `point_value`).
- Quotation Master `get_vp`도 같은 로직이며 사유 메시지를 남긴다(예 "VP Management가 없어 Standard Rate를 사용합니다.").
- VP·원가 코드 체계는 [견적](#quotation), SO 계산은 [Clestra Sales Order](#sales-order).

## Product Color는 저장 시 자동 생성된다

- `clestra_app/__init__.py`가 `product_color.py`를 import하면서 `Document._validate_links`를 monkey-patch한다. **모든 DocType(child 포함)의 Product Color Link 필드**에 없는 값이 오면 Product Color 문서를 만들고 "Product Color 'X' has been created automatically."를 띄운 뒤 링크 검증을 통과시킨다.
- `flags.ignore_links`이거나 저장 문서가 Product Color 자신이면 건너뛴다.
- hooks가 아니라 import 시 패치인 이유: `before_validate` 훅보다 링크 검증이 먼저 실행된다.
- 조건부 색상 규칙은 [Item 속성·하드웨어 매핑](#item-attributes).

## Item 이름을 바꾸면 Formula Library 공식이 함께 바뀐다

- `hooks.doc_events["Item"]`: `before_rename` → `before_rename_item`(현재 item_code를 `old_item_code`에 저장), `after_rename` → `after_rename_item`.
- repo 버전 `after_rename_item`: 새 이름에서 `{abbr}-`를 떼 pure 코드를 구하고, **같은 company**의 `Formula Library.formula`와 `Condition Formula Detail.condition / result_formula` 안 옛 코드를 REPLACE한다. company가 없는 Item은 건너뛴다.
- 역전 계획에서 이 치환은 따옴표 고정 정규식으로 바꾸기로 했다(위 절). live 적용 여부는 확인 필요.
- 공식이 Item 코드를 문자열로 참조하므로 **SQL로 item_code만 바꾸면 공식이 깨진다**. 코드 변경은 rename(또는 같은 회사 공식을 함께 고치는 패치)으로 한다.
- Formula Code Set에 들어 있는 코드가 rename 때 갱신되는지는 확인 필요. 공식 자체는 [Formula Library](#formula-library).

## 이미지와 QR

- 이미지: 표준 `Item.image`. 일회성 패치 `set_item_image_from_tc_files`(이름이 `-TC`로 끝나는 private 파일을 Item.image로), `make_item_image_files_public`.
- QR 조회 화면의 품목 이미지 우선순위: File `QR-{item_code}.png` → `Item.image`.
- child doctype `Item Image`(is_active, is_default, attach_image, top_caption, bottom_caption, image_preview, image_name)는 repo의 어떤 DocType도 Table로 참조하지 않는다(live Custom Field 여부 확인 필요).
- **Item QR은 Item 마스터가 아니라 PBM 행 단위다**: PBM 승인 시 자동 생성, `/qr_item?token=…`(게스트) 조회. Bottom-up 포장의 품목 바코드는 Item 코드가 아니라 품목당 한 번 발급되는 짧은 고유 번호다(Taicang item code가 최대 93자라 폰 카메라로 못 읽음; 2026-10-15 발급 범위 = billing master에 쓰이는 1,560개). 상세는 [포장·QR·라벨](#packing-qr).

## 코드 계열 예

| 계열 | 뜻 | 예 |
|---|---|---|
| `KR-MP-*` | Mplus 품목(프레임·Leaf·판넬·부품) | `KR-MP-P1B-C26-4054-B`, `KR-MP-KT1DV`, `KR-MP-ALDGAGDA40T` |
| `KR-SC-###` | 하드웨어 Sub Contract 품목(가격 있음) | `KR-SC-060` Athmer M1B, `KR-SC-124` BKS B-1314 |
| `KR-PS-###` | 부자재 | |
| `KR-OPT-###` | 옵션·추가 비용 | `KR-OPT-031` Dead lock mortise cut-out, `KR-OPT-108` |
| `KR-HANDLE-*`, `KR-MORTISE-*`, `KR-CLOSER-*` | 하드웨어 | |
| `KR-M1-3M-*`, `KR-SEAL-MP-*`, `KR-MZ*`, `KR-PIECE-MP-*` | 테이프, 유리 실, MZ 계열, Mplus 부품 | `KR-SEAL-MP-10T` |
| `TC-*` | Taicang 품목. 설명문형 코드가 많다 | `TC-MP-FGS70A-IG`, `TC-SCREW-M4x8 M/C-C2SG` |

- 도어 프레임 끝 `-B` / `-P`: Butt / Pivot 힌지 계열. 공식상 B = 잼 공제 6mm, P = 7mm(`width-44*2-6` vs `width-44*2-7`). Pair 프레임은 `P1B-P-…`(예 `KR-MP-P1B-P-C32-44-P`).
- Leaf 코드 끝 `A` / `I` = Active / Inactive(예 `ALDGAGDA40T` / `ALDGAGDI40T`).
- 하드웨어 품명 꼬리표: `(by FAC)` 공장 공급 / `(by DIV)` 지사 공급, `(for KR)` / `(for Overseas)`. 매핑 규칙은 [Item 속성·하드웨어 매핑](#item-attributes).

## 속성 채움률이 낮은 필드는 검색 필터로 못 쓴다

- 2026-10-02 활성 Item 기준: Door 1,181건(Set Type 85% … Frame Code 56%, Handle Direction 0%), Leaf 1,080건(Leaf Thk 71%, Active Status 70%, Leaf Material 53%), Panel 3,227건(Panel Set Type 0.4%). 전체 표는 [Item 속성·하드웨어 매핑](#item-attributes).
- 비어 있는 도어 속성은 공식 조건과 일치하지 않아 치수가 비게 된다 → 새 도어 Item은 속성을 반드시 채운다.

## 운영 메모

- 권한(`utils/custom_permissions.py`, `after_migrate`마다 재적용): Item에 Maintenance User / Manufacturing User / Design Manager / Design User = 읽기·쓰기·생성·삭제. 역할 체계는 [계정·권한](#permissions).
- Read Only API 역할(2026-12-14 생성)은 Item을 읽을 수 없다(403).
- Item 일괄 편집 위키 `bulk-editing-items`는 EN 사이드바에만 확인됨. Item 관련 위키: `wiki-{lang}/item`, `item-price`, `item-qr`, `selection-library`, `product-color`, `product-thickness`([기존 eClestra 위키](#wiki-existing)).
- 위키 스크린샷 샘플 Item: `KR-MP-P1B-C26-DG-44-P`. Item 폼에는 `clestra.t` 한글 라벨이 없어 영문 스크린샷 1벌을 4개 언어가 공유한다.
- 데이터 일괄 수정은 Clea 명의로 한다([멀티 세션 운영 규칙](#session-protocol)).

## 결정 이력

- (일자 확인 필요) — Item docname을 `{item_code}-{abbr}`에서 `{abbr}-{item_code}`로 전환 — 다회사 운영, 접두어로 회사 구분.
- 2026-04-24 — KR Item 85건 코드 체계 변경 + BOM door_frame·Formula Library 일괄 갱신 — 신 코드 체계(`MP-P1B-…`).
- 2026-05-07 — ALTO(`AT-*`) 56건 코드 변경 — 같은 이유.
- 2026-05-10 — Item Custom Field를 erpnext `item.json` 직접 수정에서 패치로 이관, `item_code` unique 해제 — 코어 복원 + 회사별 Item 분리(중복 88건).
- 2026-08-13 — `item_code = name = {abbr}-{pure}` 전면 통일, BOM door_frame CSV 마이그(D4) 실행, drawing_annotation 회사 간 템플릿 재사용 유지 — PBM·Formula가 접두어 리터럴을 요구, sub_contract SO 경로 수정.
- 2026-10-15 — Bottom-up 품목 바코드는 Item 코드가 아니라 짧은 고유 번호 — 긴 Taicang 코드는 폰으로 판독 불가.
- 2026-12-03 — SO 옵션 자리를 `Item.product_section`으로 자동 결정(UI만, 기존 SO 유지) — 해외 디비전이 문틀/문짝 입력 방식을 이해하지 못함. 이전 대안(-P/-D/-L 코드 분리)은 채택 안 함.
- 2026-12-07 — Item DXF는 별도 doctype 없이 Attach 필드 "Drawing (DXF)" + private — 세용님 지시, 개정·승인 요구 없음.
- 미상 — Product Color 자동 생성을 `_validate_links` monkey-patch로 구현 — 링크 검증이 `before_validate`보다 먼저 실행.

## 미결 사항

- [ ] 2026-12-07 — Item DXF 변경 3개 파일(`patches/add_item_drawing_dxf.py`, `public/js/item.js`, `patches.txt`) 미커밋 — Waiting on Seyong (보드 #drawings-management, topic 106)
- [ ] 2026-12-07 — 유리 실 6종(`KR-SEAL-MP-1076T`, `10T`, `1276T`, `12T`, `MPSVC-10T`, `MPSVC-12T`)이 같은 DXF 하나를 공유 — 업로더 확인 필요
- [ ] 2026-12-07 — DXF private은 클라이언트 기본값뿐, 사이드바 첨부는 public — 서버 강제 미정
- [ ] 2026-12-14 — 역전 계획의 실행 일자·`after_rename` 정규식 치환 적용 여부 — live 코드 확인 필요
- [ ] 2026-12-14 — repo의 `Item Image` child doctype 참조처 없음 — live Custom Field 여부 확인 필요
- [ ] 2026-12-03 — Product Section 값 정리(Door/Leaf 등 다부위 값은 옵션 품목에만) — 담당 Clestra Korea 데이터 담당자, 진행 상황 확인 필요
- [ ] 2026-10-15 — Taicang 팀의 `item_name_cn` 입력, 전체 품목 바코드 발급 여부, 긴 문장형 Taicang item code 정비 — 요청 상태 (보드 #qr)
- [ ] 2026-10-02 — Handle Direction 0%, Panel Set Type 0.4% — 채울지 결정 필요
- [ ] 2026-12-14 — `app_country`, `supported_*` 필드 사용처 — 확인 필요

## 관련 페이지

- [Item 속성·하드웨어 매핑](#item-attributes) · [Formula Library](#formula-library) · [Clestra Sales Order](#sales-order) · [PBM](#pbm) · [견적](#quotation) · [도면 자동화](#drawing-automation) · [포장·QR·라벨](#packing-qr) · [코드·ID 체계](#codes) · [전체 데이터 모델](#data-model)

## 출처

- 코드: repo `clestra_app` (HEAD 781fd30, 2026-12-14; 코드 기준선 9d1ae84, 2026-05-15) — `patches/add_item_custom_fields.py`, `add_item_dimension_rule_from_vp.py`, `rename_items_*.py`, `revert_double_abbr_items.py`, `strip_*_from_item_name.py`, `update_item_code_*.py`, `utils/item_rename.py`, `public/js/item.js`, `item_list.js`, `__init__.py`, `hooks.py`
- 세션 "Sales Order" (2026-08-25 ~ 12-14, 직접 열람 12-03 ~ 12-14)
- 세션 "PBM (Project Billing Master)" (2026-11-30 ~ 12-14)
- 세션 "Formula Library" (2026-10-16 ~ 12-14)
- 세션 "Drawings management" (2026-11-23 ~ 12-14)
- 세션 "QR" (2026-11-30 ~ 12-14), "Wiki" (2026-07-30 ~ 12-14)
- 아티팩트 "item_reversal_plan.md" (2026-08-13) — https://claude.ai/artifact/LYJrJ9qRAmPv8g7SEt83S6
- 아티팩트 "Item Attribute Coverage" (2026-10-02) — https://claude.ai/artifact/1ujzkEdaFcan5YWmAc2nT3
- 아티팩트 "Korea 하드웨어 Item 매핑 검토" (2026-09-28) — https://claude.ai/artifact/2Uuxodr8vZ7cNWvL65TnvE
- 아티팩트 "Formula Code Sets" (2026-09-10) — https://claude.ai/artifact/M6AF1e2guyqSnrKZkgp5GF
- 아티팩트 "Reply to Freddy — bottom-up packing implemented" (2026-10-15) — https://claude.ai/artifact/SPDKUDSyZEXbFhp5grL87y
- 아티팩트 "AI at Clestra — EXCOM" (2026-11-17) — https://claude.ai/artifact/HCnzNNVkhUXvEjGgc84exZ
