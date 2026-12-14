# Project Billing Master (PBM)

> **요약** PBM은 승인된 [Clestra Sales Order](#sales-order)(CSO)의 행을 BOM 부품으로 전개(**Get BOM Items**)하고, 생산·청구용 집계표(**Generate Billing**)를 만드는 생산 측 핵심 문서다(모듈 `clestra_manufacturing`).
> 먼저 알 것: ① SO를 고치면 해당 PBM에서 Get BOM Items → Generate Billing을 다시 눌러야 반영된다. ② SO가 승인되면 미리보기 문서 **BMP**가 자동으로 생기고 PDF 메일이 나간다.
> ③ 치수·수량은 [Formula Library](#formula-library) 수식으로 계산되고, Item QR·포장([포장·QR·라벨](#packing-qr))은 PBM 행을 그대로 읽는다.

## PBM은 SO와 생산·포장 사이의 기준 문서다

- 품목·수량의 기준 문서다. 승인되면 잠기고 **Amend**로 개정하며, 새 revision이 QR 라벨을 다시 만든다.
- 이름: autoname `PBM-.company_abbr.-.YY.-.###` → `PBM-TC-26-200`(TC = Taicang), `PBM-KR-26-174`(KR = Korea), `PBM-IN-26-033`(IN = India).
- 미리보기 **Billing Master Preview(BMP)**: PBM 클래스를 상속한 문서. SO 승인 때 백그라운드로 생성된다. 예 `BMP-SG-26-440`, `BMP-KR-26-161`, `BMP-HK-26-377`.
- 담당 세션: "PBM (Project Billing Master)". PBM·BMP·BOM Creator override 영역을 소유한다([멀티 세션 운영 규칙](#session-protocol)).
- 사용자 요청·버그는 Feedback(`FB-xxxxx`)으로 들어온다. 승인 전에는 배포·커밋·회신하지 않는다.

```
CSO 제출(Zone 순 재정렬) → 승인(Approved) ──자동──▶ BMP 생성 + "BMP - Generated (PDF)" 메일
                                   │
                                   └─▶ PBM ─ Get BOM Items ─▶ detail_bom_items(BOM Details)
                                              └ Generate Billing ─▶ sub_items · door_cover · panel_cover
                                                                         │
                                  인쇄(Clestra PBM) · Item QR · Packing QR(/pack) · 수량 점검
```

## 공장마다 쓰는 방식이 다르다

| 항목 | Gumi(Korea) | Taicang | India |
|---|---|---|---|
| PBM 이름 | `PBM-KR-…` | `PBM-TC-…` | `PBM-IN-…` |
| Hinge Type 자동 입력 | Mplus 도어만 | product type 무관(2026-12-01부터) | Mplus 도어만 |
| hinge_num 자동 입력 | DHS·수식 기준(확인 필요) | Leaf 높이 > 2500 → 4, 그 외 3 | Korea와 같음(확인 필요) |
| Item QR 생성 대상 | Door Cover + `qr_print_include` Sub Items | 모든 섹션 | (확인 필요) |
| 포장 방식 | Top-down(PBM 기준 사전 계획) | Bottom-up(박스 → 팔레트) | (확인 필요) |
| PBM 출력물 바코드 | — | 품목 행마다 바코드(door·leaf·panel·sub-item) | — |

- BMP 알림 메일 조건은 Gumi 창고 기준이다(세부 조건 확인 필요).
- Clestra K.K.(일본) 오더는 Taicang에서 생산·포장한다. 일본 오더(2026-10-26 시작)는 PBM 제출·승인 → 라벨 → 인쇄·부착 순서로 진행한다.
- 포장 흐름 차이는 [포장·QR·라벨](#packing-qr)에 정리했다.

## 데이터 모델

### 헤더 필드 (PBM 74필드 중 주요)

| 필드 | 의미 | 비고 |
|---|---|---|
| `sales_order` | Link Clestra Sales Order | 원본 SO |
| `company`, `project` | 회사·프로젝트 | |
| `mpr`, `contract_no`, `job_id` | Project에서 fetch | `job_id`는 Link Job ID |
| `sub_no`, `serial_no`, `revision` | SO 이름 구성요소 | |
| `project_name`, `project_group_name` | fetch | |
| `ex_work_date`, `on_site_date`, `incoterms` | 일정·조건 | |
| `country`("Site Location"), `city` | 현장 위치 | |
| `sub_assembly_warehouse` | 하위 조립 창고 | |
| `docstatus`, `workflow_state` | 승인 상태 | [권한](#permissions) |

### 하위 표

| parentfield | 행 doctype | 화면 이름 | 용도 |
|---|---|---|---|
| `po_items` | Project Billing Master Item(136필드) | Manufacturing Items | SO 행과 1:1. `sales_order_item`으로 연결 |
| `detail_bom_items` | Project Billing Master Sub Item(235필드) | BOM Details | 행별 BOM 전개 결과. 정확한 부모를 유지 |
| `sub_items` | 〃 | BOM Items Summary | 같은 품목·같은 SIZE를 합친 인쇄용 집계 |
| `door_cover` | 〃 | Door Cover | 도어 표지 행 |
| `panel_cover` | 〃 | Panel Cover | 판넬 표지 행 |
| `prod_summary` | Product Cover | | Product Name 링크 |

- detail·sub_items·door_cover·panel_cover는 모두 `tabProject Billing Master Sub Item`이고 `parentfield`로 구분한다.
- `po_items`의 번호(`idx`)와 부모번호(`parent_row_no`)는 SO와 똑같이 맞춘다.

### po_items 주요 필드

| 구분 | 필드 |
|---|---|
| 연결 | `item_code`, `bom_no`, `sales_order_item`, `parent_row_no`, `fg_reference_id`, `manually_added` |
| 섹션 | `product_section`(Door / Leaf / Panel / Frame, SO에 "Door/Leaf" 추가됨) |
| 치수 | `width`, `ch`, `pw`, `ph`, `leaf_width`, `leaf_height`, `open_width`, `open_height`, `panel_trh`, `leaf_thk`, `size` |
| 하드웨어 | `hinge_type`, `hinge_num`, `door_hw_spec`, `door_closer`, `hw_options` |
| 체크 조건 | `equal_leaf_w`, `disassembled` |
| 기타 | `app_country`, `qty`, `qty_prefix`, `source_row_name`(QR·포장이 읽음) |

- `qty`, `qty_prefix`, `source_row_name`, 행 `name`은 /pack과 라벨이 읽는다. Sub Item 필드 변경이나 `reload_doc` 전에는 QR 세션에 먼저 알린다.

### 관련 doctype

- **Billing Master Preview** — `ProjectBillingMaster` 상속. 필드 `sales_order`, `preview_status`.
- **Sales Order Finished Items** — SO 행(`fg_reference_id`, `equal_leaf_w`, `zone_index`). `tabClestra Sales Order Finished Item`이라는 테이블은 없다.
- **BOM / BOM Item** — 체크 조건 필드, 치수 필드별 Formula Library Link 열([Formula Library](#formula-library)).
- **BOM Creator / BOM Creator Item** — clestra_app override(`overrides/bom_creator/bom_creator.py`). `fg_reference_id` 보유.
- **Item** — `item_code == name`(15,286건 모두 동일). `item_code`에는 인덱스가 없어 `frappe.db.get_value("Item", item_code, …)`로 조회한다([Item](#item)).
- **Door Hardware Spec(DHS)** — hinge_type / butt / pivot / door_leaf_thk 보유.
- PBM을 Link하는 곳: QR Item Lookup, Packing QR(`pbm_items`)([포장·QR·라벨](#packing-qr)).

## 업무 절차

### 기본 흐름

1. 영업이 CSO를 작성·제출한다. 제출할 때 한 번만 행을 Zone 순으로 재정렬한다([Clestra Sales Order](#sales-order)).
2. SO 승인 → `on_cso_workflow_change`가 BMP 생성 잡을 1회 등록 → BMP 생성(Clea 명의) → "BMP - Generated (PDF)" 메일(PDF 첨부).
3. 담당자가 PBM을 만들고 SO를 불러온다. 이때 Hinge Type·hinge_num 등 계산값이 채워지고, SO의 Visible 높이 값은 그대로 유지된다.
   - Door의 Ceiling Visible이 SO에서 비어 있으면 자동으로 채우지 않는다(사용자 결정). CSO의 Visible 높이 자동 채움은 CL & Base 모달에서만 한다.
4. **Get BOM Items** → 행마다 BOM을 전개해 `detail_bom_items`를 만든다. 취소·비활성 BOM은 활성 BOM으로 자동 교체된다.
5. 필요하면 저장한다. `before_save`는 비어 있는 hinge 값만 계산해 채운다. 그다음 Get BOM Items를 다시 누른다.
6. **Generate Billing** → `sub_items`, `door_cover`, `panel_cover` 생성 → 저장. 정렬이 필요하면 **Update Sorting**("Sub Items sorted successfully.").
7. 제출·승인 → 인쇄(Clestra PBM / EN / PBM Print) → Item QR 자동 생성 → 포장(Packing QR, /pack).

- 두 버튼은 저장 없이 문서 메서드를 실행한다. 결과는 사용자가 저장해야 남는다.

### 기존 PBM에 Hinge Type 채우기

1. Get BOM Items → 저장.
2. Door·Leaf 행의 Hinge Type 확인.
3. Get BOM Items → Generate Billing.

- 이미 입력된 Hinge Type은 저장해도 바뀌지 않는다. 다시 계산하려면 Door·Leaf 행 값을 모두 지우고 저장한다.

### SO를 고친 뒤

1. SO를 Amend(또는 승인 후 수정)한다.
2. 해당 PBM에서 Get BOM Items → Generate Billing을 다시 실행한다.
3. PBM 세션(또는 담당자)에 알린다. 이미 계산된 PBM 값은 다시 돌리기 전까지 바뀌지 않는다.

### 취소된 BOM Creator 되돌리기 (Back to Draft)

1. 취소(docstatus 2)된 BOM Creator에서 **Back to Draft / Draft로 되돌리기** 버튼을 누른다.
2. 같은 이름이 유지되고, BOM Creator Item도 docstatus 0, status Draft가 되며 댓글 "Cancelled → Draft"가 남는다.

- Amend 권한이 필요하다(`check_permission("amend")`).
- 이 문서로 만든 BOM이 남아 있으면(`frappe.db.exists("BOM", {"bom_creator": name})`) 막힌다.
- 버튼 라벨은 Clestra Korea 사용자에게만 한글이다. 위키 "완료된 BOM Creator 문서 수정하기"(Case 1 Draft로 되돌리기 / Case 2 Revise).

## Get BOM Items는 조건이 맞는 BOM 행만 가져온다

- 함수: `get_sub_assembly_items` 안의 `matches_bom_details`.
- SO에서 가져온 값(`imported_values_from_so`, `FRAME_MATCH_FIELDS`)을 BOM Item 값과 **쉼표로 나눈 집합**으로 비교한다.
- BOM 쪽 값이 빈 집합이면 통과한다.
- PBM 쪽 값이 비어 있으면 그 조건은 제한이 없다. 예: 빈 `hinge_type`은 모든 Hinge Type 변형을 포함한다.
- 예외: `door_closer`는 비어 있으면 "N"으로 취급한다.
- `NO_FILTER_FIELDS` 상수의 필드는 필터로 쓰지 않는다.

### 체크 조건: 0은 "조건 없음", 1은 "PBM도 1이어야 함"

- 상수 `BOM_CHECK_CONDITION_FIELDS = ("equal_leaf_w", "disassembled")`(FB-00363, 2026-12-14, 29a75f81).

```python
item_value_orig = bom_item_data.get(field_key)
if field_key in BOM_CHECK_CONDITION_FIELDS and not cint(item_value_orig):
    continue
```

| Leaf 행 | BOM 값 0 | BOM 값 1 |
|---|---|---|
| Equal W 켜짐 | 나옴 | 나옴 |
| Equal W 꺼짐 | 나옴 | 빠짐 |

- Equal Leaf Width(`equal_leaf_w`, SO의 **Equal W**)는 Leaf 폭만 정한다(Leaf 폭 = Door 폭 / 2). 이전에는 Pair 도어 Leaf의 BOM 부품을 모두 걸러냈다.

### Product Section 검사와 OSP

- 가드: `if not is_osp_field and sub_assembly_product_section != current_product_section: continue`.
- OSP(Option / Sub Contract / Price Study) 전개는 Section 검사를 건너뛴다. 부모 행의 `hw_options` / `sub_contract` / `price_study` CSV로 들어간다.
- 힌지·키퍼 같은 비OSP 하드웨어는 Section이 정확히 같아야 한다. "Door/Leaf"를 주면 BOM Items에서 빠진다.
- Item의 Product Section이 틀리면 엉뚱한 자리로 가거나 빠진다. 정리 작업은 [Item](#item) 참고.

### 활성 BOM 자동 교체

- `resolve_active_bom`: 행의 `bom_no`가 취소·비활성이면 최신 활성 BOM으로 조용히 바꾼다(상위·하위 모두).
- 시험할 때는 행의 `bom_no`가 아니라 엔진이 실제로 쓰는 BOM을 고쳐야 한다. 예: `BOM-KR-MP-AL-70FGDA-005` 취소 → `-006` 사용.

### 치수 계산

- 각 BOM 행의 치수는 BOM의 Formula Library Link로 `process_field`가 계산한다. 엔진 규칙은 [Formula Library](#formula-library).
- `process_field`는 수식이 없으면 None을 돌려준다(부모 값 상속 없음).
- 부모가 계산한 치수는 자식 계산 스코프로 넘어가지 않는다.

## 힌지는 저장·전개 때 자동으로 채워진다

- 함수 `_compute_door_hinge`(FB-00352, 8ca7678d).
- **Taicang hinge_num**: 하위 Leaf의 `leaf_height` > 2500 → 4, 그 외 3. DHS가 필요 없다.
- **Taicang hinge_type**: DHS의 `hinge_type`/`butt`/`pivot` + `leaf_thk`로 Formula Library "Hinge Type - Mplus"를 평가한다. 2026-12-01부터 product type 무관(`mplus_only=False`).
- **Korea·India**: 여전히 Mplus 도어만(`_HINGE_PRODUCT_TYPE`). 수식 스코프는 `HINGE_FORMULA_SCOPE`.
- 자동 입력이 안 되는 옵션: Custom, Concealed Hinge, CL-300 (Frame Fix), CL-400, M195 Pivot.
- 저장 시 `before_save` → `_recompute_hinge_num`이 Door·Leaf 행의 **빈 칸만** 채운다.
- 폼에서 `ch`, `door_hw_spec`, `panel_trh`를 바꾸면 `get_hinge_num`을 호출한다.
- Hinge Type 예: `CL-300AS`, `CL-300 (Frame Fix)`, `BUTT(4"x3")`, `CL-400`, `M195 Pivot`, `Concealed Hinge`, `Custom`.

| Hinge Type (PBM-TC-26-177 Single 도어) | CL-300 보강재 | CL-300AS 보강재 |
|---|---|---|
| 비어 있음 | 2 | 2 |
| CL-300 | 2 | 0 |
| CL-300AS | 0 | 2 |

- `_sync_door_cover_hinge`는 `(item_code, door_hw_spec)`로만 매핑한다. 높이가 달라도 마지막 도어 값이 모든 Door Cover 행에 들어간다(도면 힌지 그림 선택용). 고치지 않기로 했다(2026-12-03).
- 자세한 규칙: 위키 `eclestra.com/wiki-kr/hinge-auto-assignment`(한국어만).

## SIZE 문자열과 인쇄 SIZE 칸은 따로 만든다

### SIZE 문자열 (`_generate_size_string`)

| 섹션 | 표시 |
|---|---|
| Door | `W:` / `CH:` |
| Leaf | `LW:` / `LH:`(사용자 요청으로 정한 동작) |
| Panel | `W:` / `CH:` / `PW:` / `PH:` |
| 위 값이 하나도 없는 행 | `OW:` / `OH:`(open_width / open_height, FB-00355) → 그다음 W/CH |

- 집계 접두어 목록: `["W:", "CH:", "LW:", "LH:", "PW:", "PH:", "OW:", "OH:"]`(코드 두 곳). 같은 SIZE끼리 `sub_items`에서 합쳐진다.

### 인쇄 SIZE 칸 (FB-00356, 6836b9d3)

- SIZE 문자열이 아니라 숫자 칸을 순서대로 읽는다: width+ph → ch → width → pw → ph → leaf_width → leaf_height → **open_width → open_height**(추가) → 마지막으로 `manually_added` 행만 `size`.

```
{%- elif row.open_width -%}
    {%- set _ = size_values.append("{:g}".format(row.open_width)) -%}
{%- elif row.open_height -%}
    {%- set _ = size_values.append("{:g}".format(row.open_height)) -%}
```

## 인쇄 양식과 출력물

| 양식 | 용도 |
|---|---|
| Clestra PBM | 기본 PBM 인쇄 |
| Clestra PBM EN | 영어판 |
| PBM Print | 별도 양식 |
| Billing Master Preview | BMP 메일 PDF(DB 전용) |

- 확인 경로: `/app/print/Project Billing Master/<이름>`.
- Taicang PBM 출력물에는 품목 행(door, door leaf, panel, sub-item)마다 바코드가 찍힌다. 짧은 고유번호이며 포장 스캔에 쓴다([포장·QR·라벨](#packing-qr)).
- **"Print (PBM Style)"**은 PBM 인쇄 양식이 아니라 Item QR 문서의 라벨 인쇄 탭이다([포장·QR·라벨](#packing-qr)).
- SO 인쇄는 Zone별로, PBM 표는 번호순으로 나온다. 같은 행이 다르게 보일 수 있다(예: KR-MP-KT1DV 390/391/392/394). SO 인쇄 "No." 칸(FB-00354)이 PBM 번호와 같다.
- Standard 인쇄 양식은 JSON 파일과 DB `format_data` 양쪽에 있다. `doc.save`하면 파일이 재export된다. DB는 `frappe.db.set_value` + `frappe.clear_document_cache`로 고치고, 파일은 한 줄 diff로 맞춘다.

## BMP는 SO 승인 1회에 하나만 만든다

- 규칙(03e77778, 2026-12-03):
  - `on_cso_workflow_change`에서 `doc.flags.bmp_preview_queued`로 한 요청당 1회만 등록한다.
  - `generate_preview(sales_order)`는 whitelist가 아니다. `long` 큐에서 Clea로 실행하고 `flags.skip_missing_bom=True`.
  - 기존 BMP를 지운다(`_drop_old`, 롤백 후 실패 기록 전에도 다시 호출) → `get_sub_assembly_items()` → `generate_billing()`.
- 배경: 승인 1번에 BMP 6개가 생기고 4개는 바로 지워져 PDF 첨부가 실패했다. 남은 2개는 메일이 중복 발송됐다. 최근 30일 메일 실패 109건 중 104건이 이 원인이었다.
- 정리: 중복 BMP 596건 삭제, 승인 SO 19건 재생성, 오류 메일 104건 삭제.
- `revert_series_if_last`로 삭제 시 BMP 이름이 재사용된다.
- 2026-12-03 hooks.py가 33초간 비었을 때 BMP 메일 11통이 렌더 실패(`get_print_image` 미정의)했고 자동 재시도됐다([서버·배포 운영](#server-ops)).

## 버튼 속도는 2026-11-30에 정리했다

| 문서 | 버튼 | 전 | 후 |
|---|---|---|---|
| PBM-TC-26-112 | Get BOM Items | 4.4초 | 2.7초 |
| PBM-TC-26-112 | Generate Billing | 2.8초 | 1.9초 |
| PBM-KR-26-169 | Get BOM Items | 2.1초 | 1.3초 |
| PBM-KR-26-169 | Generate Billing | 1.3초 | 0.9초 |
| PBM-IN-26-033 | (버튼 구분 없음) | 약 8초 | 2.7초 |

- 2026-11-27 `run_doc_method_gz`: gzip 압축 doc 호출 + `load_doc_before_save` 경량 검사(modified·docstatus만).
  - 보안 시험: 비whitelist 403, 오래된 문서 417, 400MB 압축폭탄 417, guest 403, 취소 문서 417.
- 2026-11-30 d74c329e(Topic 52):
  - Item 조회를 `get_value("Item", item_code)`로 바꿨다.
  - OSP 품목명을 일괄 조회해 쿼리 281개를 없앴다.
  - `is_group`를 `get_cached_value`로 읽어 TC-26-112의 tabSingles 쿼리 373개를 없앴다.
  - 색상 조건 오류는 실행당 1회만 로그한다(Error Log 쓰기 484 → 3건/회).
  - JS: `.show()` → `css('display','')`, `grid.reset_grid()` 이중 그리기를 제거했다.
- 남은 부분(BOM Details 280행 그리기 0.3초, JSON 인코딩 0.6–0.8초)은 수용했다("지금 속도로 충분").

## 피드백(FB) 처리 이력

| FB | 날짜 | 내용 | 조치 |
|---|---|---|---|
| FB-00339 | 2026-11-27 | 오프셋 수식 드리프트 | Base Formula 도입([Formula Library](#formula-library)) |
| FB-00341 | 2026-11-10 ~ 12-04 | Leaf Glazing을 조건으로 | Leaf 속성 PBM 공급(f793b450), Resolved |
| FB-00344 | 2026-11 | Keeper 조건 설정 설명 | 사용자 미회신으로 Closed(Topic 28) |
| FB-00352 | 2026-12-01 | Taicang P95·C45 도어 Hinge Type 자동 | 8ca7678d |
| FB-00354 | 2026-12 | SO 인쇄 "No." 칸 | PBM 번호와 일치 |
| FB-00355 | 2026-12-03 | SIZE 문자열 OW/OH | 73329c41 |
| FB-00356 | 2026-12-03 | 인쇄 SIZE 칸 open 치수 | 6836b9d3 |
| FB-00358 | 2026-12-09 | 새 BOM Creator 저장 후 바로 제출 시 KeyError | `on_insert` → `after_insert`(ca64e8f0) |
| FB-00362 | 2026-12-14 | K.K. Job ID 변경 | 공장 PBM `job_id`는 자동 갱신 안 됨 → 사전 협조([Project](#project)) |
| FB-00363 | 2026-12-14 | Equal W Pair Leaf BOM 부품 누락 | 체크 조건 0 = 조건 없음(29a75f81) |

- FB-00358 원인: BOM Creator 훅을 `on_insert`로 잘못 지어 Frappe가 호출하지 않았다. 하위 `fg_reference_id`가 임시값으로 남아 BOM 생성 때 KeyError가 났다.
- FB-00363 회신(영어 2문장 관례): "I found that the Equal Leaf Width option ticked on the pair door leaves in the Sales Order was wrongly filtering out the leaf BOM items, and I fixed it so this option now only sets the leaf width. I regenerated PBM-TC-26-200, so please check the print again."
- What's New(4개 언어) 예: `h3k9a5i4h7`(FB-00363), `2peafjnitr`(FB-00356), `itlmeaoudk`(FB-00352).
- 처리 절차(In Progress → 원인·수정안 제시 → 승인 → 배포 → Resolved → What's New → 위키 확인)는 [멀티 세션 운영 규칙](#session-protocol).

## 대표 사례: PBM-TC-26-200

- 원본 SO: `SO-1G0-62027-001-001-32267-01`(끝 `-01`은 amend 차수).
- 2026-12-14 FB-00363 수정 후 재생성했다.
- 남은 문제: Pair 도어 2개의 Active Leaf(예 `TC-MP-ALAGDA40T`)에 `TC-OPT-012`·`TC-S-HW-145`·`TC-S-HW-221`이 두 번씩 들어 있고 Inactive Leaf(`TC-MP-ALAGDI40T`)에는 없다.
  - 결과: D70 도어클로저와 드롭씰 `TC-DROP-SEAL-ALAGD`(W:846)가 Leaf마다 2개로 잡힌다.
  - 원인: 프로그램이 아니라 입력 과정이다. 옵션 선택 창 기본값이 Leaf 1이고, Pair 2는 블록 복사로 만들었다. rev -01이 그대로 이어받았다.
  - Inactive Leaf에도 클로저·드롭씰이 필요한지는 요청자가 답해야 한다. Door에 이미 플러시볼트 + 드롭씰 키트(`TC-S-HW-169`)가 있다.
  - SO가 고쳐지면 Get BOM Items + Generate Billing을 다시 실행한다.
- 선택 창 개선안은 [Clestra Sales Order](#sales-order).

## 운영 메모

- 코드: `clestra_manufacturing/doctype/project_billing_master/project_billing_master.py`·`.js`, BMP `…/billing_master_preview/billing_master_preview.py`, 인쇄 양식 `…/print_format/clestra_pbm/`, `clestra_pbm_en/`, `pbm_print/`.
- 배포·재시작(gunicorn HUP, `bench restart`)은 [서버·배포 운영](#server-ops). RQ 잡은 잡마다 fork하므로 HUP만으로 BMP 생성에도 반영된다.
- 데이터 쓰기는 Clea 명의다(2026-12-03 규칙). 사전 통보 문구·피어 메시지 규칙은 [멀티 세션 운영 규칙](#session-protocol).
- 버튼 라벨 언어: `clestra.t(en, ko)` — `frappe.boot.clestra_is_korea`(User.company → Company.country)가 참이면 한글, 아니면 영어. 두 언어 동시 표기는 쓰지 않는다.
- 승인 전 편집본이 다른 세션 재시작으로 배포될 수 있다. 편집본은 작업 폴더에 두고 라이브 파일은 `git checkout`으로 원복, 승인 후 복사한다.
- 위험 변경 전 git 태그를 남긴다: `backup/pbm-before-gz-20261127`, `backup/pbm-before-speed-20261130`(a8218703), `backup/pbm-before-fb352-20261201`(5bcb09e9). 롤백 = `git revert <commit>` + 재시작.

### 시험 방법

- 메모리 내 재현 후 `frappe.db.rollback()`. `frappe.log_error`, `frappe.db.commit`, `frappe.enqueue`, `frappe.publish_realtime`을 패치한다.
- `tabError Log`, `tabData Import Log`, `__global_search`는 MyISAM이라 롤백으로 안 지워진다.
- 구/신 코드 비교: `git show HEAD:<file>` 소스를 `types.ModuleType`에 exec 후 `doc.__class__` 교체.
- 인쇄 렌더: `frappe.www.printview.get_rendered_template(doc, print_format=pf_doc, no_letterhead=1)`. `frappe.get_print`는 내부 commit하므로 라이브 문서에 임시 데이터를 넣고 쓰지 않는다.
- 임시 스크립트 이름을 앱·패키지명(`wiki.py` 등)으로 짓지 않는다.

### Frappe 함정

- `run_doc_method`에 docs를 보내면 `check_if_latest` → 취소 문서는 "Cannot edit cancelled document". Back to Draft 버튼은 dt/dn으로 호출한다.
- `on_insert`는 호출되지 않는다(`after_insert` 사용).
- `doc.db_set`은 같은 객체의 `on_change`를 실행한다.
- `frappe.enqueue(deduplicate=True, enqueue_after_commit=True)`는 한 요청 안의 여러 호출을 막지 못한다. 같은 RQ job id를 여러 번 넣으면 여러 번 실행된다.

## 위키 페이지 (PBM 그룹)

| route | 제목(KR) | 언어 |
|---|---|---|
| `adding-custom-items` | Custom Item 추가하기 | 4 |
| `modifying-a-completed-bom-creator-document` | 완료된 BOM Creator 문서 수정하기 | 4 |
| `door-detail-values-logic` | Door Detail 값 로직 | 4 |
| `hinge-auto-assignment` | Hinge 자동 지정 규칙 | KR만 |
| `pbm-approval-workflow` | PBM 승인 워크플로(자동 이메일 알림·수신자 표) | 4 |
| `pbm-recent-features` | PBM 최근 기능 | EN 사이드바(KR 확인 필요) |

- 구 wiki-manufacturing 사본(BOM Creator 문서 ko·cn)은 Wiki Space 미연결로 오류가 난다. 위키 전체 목록은 [기존 eClestra 위키](#wiki-existing).

## 결정 이력

- 2026-11-27 — PBM doc 호출 gzip 배포 — 대형 PBM 응답 속도.
- 2026-11-30 — 버튼 속도 개선 배포(d74c329e), 추가 제안(Topic 29) 닫음 — "느린 부분은 수용할 수준".
- 2026-11-30 — FB-00344(Keeper 조건 설명) Closed — 사용자 미회신. 지시: 잘못 설정한 조건은 반드시 설명할 것.
- 2026-12-01 — Taicang P95·C45 도어도 Hinge Type 자동 입력(8ca7678d) — FB-00352.
- 2026-12-03 — Door Cover 힌지 홀 수 불일치(Topic 84) 고치지 않음 — 실제 개수는 담당자 판단으로 입력.
- 2026-12-03 — SO 행 Zone 재정렬은 제출할 때 한 번(eb3e184c), PBM-KR-26-174 번호를 SO에 맞춰 재번호 — 사용자 선택.
- 2026-12-03 — BMP 중복 수정(03e77778), 중복 596건 삭제, 승인 SO 19건 재생성 — 메일 실패 104건 원인.
- 2026-12-03 — FB-00355(OW/OH), FB-00356(인쇄 SIZE 칸) 반영 — open 치수만 있는 행 표시.
- 2026-12-09 — BOM Creator Back to Draft 버튼(55b9f765), 라벨 한글은 Korea 사용자만(9c1a24ec), FB-00358(ca64e8f0) — 취소 문서 재사용.
- 2026-12-14 — 체크 조건 0 = 조건 없음(29a75f81) — FB-00363, Equal W는 Leaf 폭만 정한다.
- 2026-12-14 — equal_leaf_w BMP 12건은 재생성하지 않음 — 재생성하면 메일이 다시 나감.

## 미결 사항

- [ ] 2026-12-03 — BMP 메일을 "PBM 없는 SO만" 보내도록 조건 추가할지 — Waiting on Seyong. 12-04 ~ 12-13 하루 0~4통, PBM 있는 SO로 간 메일은 없었음 (보드 #100)
- [ ] 2026-12-14 — PBM-TC-26-200: SO 수정 후 BOM 다시 만들기 — Waiting on Others, 요청자 확인 대기 (보드 #123)
- [ ] 2026-12-14 — `equal_leaf_w=1`인 Draft PBM 3건(PBM-IN-26-032, PBM-IN-26-035, PBM-TC-26-045) Get BOM Items 재실행 — 각 담당자
- [ ] 2026-12-01 — Top Cover: 도어클로저 있는 CL-300AS 도어에 표준·CL-300AS 커버가 둘 다 나옴 — BOM 설정, Taicang 확인 필요
- [ ] 2026-12-01 — "Error evaluating width: name 'a' is not defined"(PBM-TC-26-177, Get BOM Items마다 2건) — 원인 수식 못 찾음
- [ ] 2026-12-03 — PBM-KR-26-157(Draft) 수동 추가 Leaf 행 width=100 → 재생성 시 `OW:-315` — 미조치
- [ ] 2026-11-30 — 6월 이후 PBM 21건의 모든 행 `app_country`가 비어 있음(19 Draft + PBM-TC-26-150, -157) — 정보만
- [ ] 상시 — PBM-TC-26-152 Leaf 방향 데이터 보정 — 명시적 승인 전 적용 금지
- [ ] 2026-12-04 — Doctype별 CSS 통일(CSO·PBM부터) — 진행/대기 (보드 #78)
- [ ] 2026-12-14 — PBM 컨트롤러 옆 백업 파일(`project_billing_master_optimized.py`, `_state_ver.py`, `old/*`) 정리 — 미결
- [ ] 2026-12-14 — 12-01 ~ 12-04 잘못된 Leaf 수식으로 계산된 PBM 재계산 — 제안 상태([Formula Library](#formula-library))

## 관련 페이지

- [Clestra Sales Order](#sales-order) — SO 행, Zone 정렬, 옵션 위치(Goes on), Equal Leaf W
- [Formula Library](#formula-library) — 치수·수량 수식, 엔진 규칙, 힌지 수식
- [포장·QR·라벨](#packing-qr) — Item QR, Print (PBM Style), Packing QR, 수량 점검
- [Item](#item) · [Item 속성·하드웨어 매핑](#item-attributes) — Product Section, exclude_from_cover, DHS
- [Project](#project) — Contract No·Job ID 변경과 PBM
- [전체 데이터 모델](#data-model) · [서버·배포 운영](#server-ops) · [멀티 세션 운영 규칙](#session-protocol)

## 출처

- 세션 "PBM (Project Billing Master)" — 2026-11-30 ~ 2026-12-14 원문(2026-08-27 ~ 11-29는 압축 요약으로 일부 보완)
- 세션 "Sales Order" — 2026-12-03 ~ 12-14 원문(OSP 전개, FB-00363, SO-32267 사례)
- 세션 "Project & Project Group" — 2026-11-27 ~ 12-14(Contract No 변경, FB-00362)
- 세션 "eClestra Main" — 2026-12-03 ~ 12-14(BMP 메일 실패 진단, hooks.py 사고)
- 세션 "Wiki" — 2026-07-30 ~ 12-14(PBM 그룹 위키 페이지)
- 저장소 스냅샷 `clestra_app` doctype JSON(PBM 74필드, 하위 표 필드 수)
- 아티팩트 "Reply to Freddy — QR Label feedback" — https://claude.ai/artifact/MbPjPgK4NS4g4SYFFTnEic (2026-10-13)
- 아티팩트 "Reply to Freddy — bottom-up packing implemented" — https://claude.ai/artifact/SPDKUDSyZEXbFhp5grL87y (2026-10-15)
- 아티팩트 "이번 주 세션 보드별 정하실 주제" — https://claude.ai/artifact/EfQY1qHnYkkKyPp1PYMMnd (2026-12-14)
