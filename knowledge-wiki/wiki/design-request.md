# Design Request (DR) · 설계 업무 흐름

> **요약** Design Request(DR)는 영업이 Project를 기준으로 작성하는 설계 의뢰서다. 디자인팀이 처리하고, Approved가 되면 Clestra Sales Order(CSO) 작성으로 이어진다.
> 이름은 `DR-{mpr}-{job_id}-{contract_no}-##`이다. Project의 Job ID·계약번호·MPR이 바뀌면 DR 이름도 함께 바뀌며, 제출된 DR도 포함된다.
> 한국 설계 실무의 순서는 견적 표기 도면 → 설계 도면(PL/EL/DE/S-) → 선제작요청서·유리발주서(엑셀) → CSO·Door Hardware Spec(DHS)이다. DR 없이 진행되는 프로젝트도 있다. 예: Netflix Seoul은 DR이 0건이다.

## DR은 Project와 CSO 사이에 놓인 설계 의뢰 문서다

- 계층: Project Group(Job ID 1개) → Project(MPR + Contract No) → 거래 문서(DR, CSO, PBM, DHS 등). 상세는 [Project](#project)를 본다.
- 모듈은 Clestra Selling(`clestra_selling`)이고, submittable 문서다.
- Project 대시보드 Connections의 **Sales** 그룹에 Clestra Sales Order, SO Scan과 함께 표시된다.
- DR과 DHS 관련 Feedback은 `design_request` 세션으로 배정된다. Session Board 이름은 "Design Request"다. 운영 방식은 [멀티 세션 운영 규칙](#session-protocol)을 본다.
- 레거시 One Clestra SO 화면에도 Design Request 영역(Drawing Type, Type, Due date, Status)이 있었다. [One Clestra 레거시 이관](#one-clestra) 참고.
- 기존 eClestra 위키에 `design-request` 페이지가 4개 언어로 있다. 영문 폼 스크린샷 1벌을 공유하며, 샘플은 `DR-3K0-02135-006-01`이다. 목록은 [기존 eClestra 위키](#wiki-existing)를 본다.
- DR 데이터를 실제로 쓰는 단계는 [전체 업무 흐름](#flow)의 "설계 요청"이다. 순서는 Project 등록 → DR → CSO → PBM이다.

## 데이터 모델: 헤더 73필드와 제품 행 136필드

### 헤더 필드

| 필드 | 타입·값 | 비고 |
|---|---|---|
| `project` | Link Project, 필수 | 고르면 아래 세 필드를 fetch한다 |
| `mpr`, `job_id`, `contract_no` | Data, fetch_from project | Link가 아니다. Submitted DR은 다시 fetch하지 않는다 |
| `customer` | Link Customer | |
| `set_warehouse`, `shipping_method`, `sales_person` | CSO와 같은 구성 | Truck 자동 입력 기능이 있다 |
| `country`, `city` | Data | |
| `ex_work_date`, `on_site_date`, `due_date` | Date, 필수 | |
| `request_type` | Design / B/Q / B/Q + Design | |
| `drawing_type` | Floor Plan / Elevation / Detail / Others | Drawing Type 마스터를 쓴다 |
| `extra_features` | Additional Features multiselect | 값 예: Blind, Fabric |
| 통화 | 자동 입력 | 환율은 승인일 기준으로 확정한다(`exchange_rate_date`) |
| GC / End Client / Building 주소 | 주소 블록 | `end_client` read_only 해제가 제안돼 있다 |
| `print_attachments` | Table: Clestra Sales Order Attachment | CSO와 같은 child를 공유한다. `file_category` 열이 있다 |
| `so_status` | 연결된 CSO의 상태 | hooks가 갱신한다. backfill을 마쳤다 |

- 저장소 JSON에는 autoname이 없다. 이름은 운영 컨트롤러가 만든다(아래 "이름 규칙" 절).
- A1 분석 문서는 `panel_module_size`(1000 / Equal / Customize)를 DR 필드로 적고 있다. 판넬 높이·폭 공식은 Sales Order Formula가, BOM 전개는 [PBM](#pbm)이 맡는다.

### Child table

| Child | 필드 수 | 내용 |
|---|---|---|
| `dr_product_table` → Design Request Product | 136 | 색상 9종, clch / base / glass type, `door_hw_spec`, `door_item_code` / `leaf_item_code`, leaf 유리 두께 |
| Design Request Door | 18 | 도어 |
| Design Request Glass | 7 | 유리 |
| Design Request Paint | 8 | 도장 |
| Design Request Size | 7 | 치수 |

- Design Request Product는 Product Color, Selection Library, Door Hardware Spec, Item, Product Thickness를 Link한다.
- A1 분석 문서는 이 행을 "Design Request Finished Items"라고 부르고, "SO 품목과 거의 같은 필드"라고 적었다. 저장소 기준 이름은 Design Request Product다(확인 필요).
- 전체 관계도는 [전체 데이터 모델](#data-model)을 본다.

### 구현된 기능 (2026-12-14 기준, 커밋 완료)

| 기능 | 내용 |
|---|---|
| 목록 열 | Assigned To 열, SO Status 열(list script), `job_id` 열과 목록 필터(2026-12-03, `fc2a9e99`) |
| 알림·공유 | Approved가 되면 알림을 보내고, DocShare로 자동 공유한다 |
| 자동 입력 | Truck, 통화, GC / End Client / Building 주소 |
| 선택 필드 | `drawing_type`, 추가 기능 multiselect. 2026-12-03에 "Auto Blind"를 "Blind"로 바꿨고, 이 값을 쓰던 DR은 0건이었다 |
| 버튼 | Create > Sales Order |
| 파일 | 고아 파일 입양(orphan file adoption) |
| 이름 | `rename_for_job_id`. Project의 Job ID 변경을 따라간다 |
| SO 상태 | `so_status` 필드와 backfill. DR 대시보드 Status도 `DR.so_status`를 그대로 읽는다(보드 #35 Done) |

- 좁은 화면 주의: 화면 폭이 1366px 이하이면 Frappe가 목록 열을 4개로 줄인다. 이때 Job ID 열이 안 보일 수 있다.

### CSO와의 연동

- hooks: CSO `on_change` → `design_request.on_cso_change`, CSO `after_delete` → `design_request.on_cso_after_delete`. CSO의 상태를 DR의 `so_status`에 반영한다.
- `hooks.py`의 CSO `on_change` 목록은 여러 세션이 함께 쓴다. 순서는 `billing_master_preview.on_cso_workflow_change`, `design_request.on_cso_change`, `pcs.on_source_change`다. 기존 항목은 그대로 두고 목록 끝에만 추가한다.
- CSO 쪽에는 `get_items_from`(Select: Design Request), `source_design_request` 필드와 **Get Items from Design Request** 버튼이 있다. 버튼은 `get_design_request_data`와 `pull_design_request`를 호출한다. 상세는 [Clestra Sales Order](#sales-order)를 본다.

## 이름 규칙: `DR-{mpr}-{job_id}-{contract_no}-##`

| 구성 | 출처 | 예 |
|---|---|---|
| `mpr` | Project.mpr (fetch) | `1K0`, `3K0`, `7K0`, `1W0` |
| `job_id` | Project.job_id (fetch) | `02386` |
| `contract_no` | Project.contract_no (fetch) | `000`, `001` |
| `##` | 같은 이름 계열 안의 일련번호 | `-01`, `-02` |

- 예: `DR-1K0-02386-000-01`, `DR-3K0-02393-002-01`.
- 같은 이름 계열 안에서는 **작성 순서대로** `-01`, `-02`를 매긴다(2026-12-03 사용자 지시).
- 구성 요소가 비어 있으면 이름이 어긋난다. 예: `DR-X-02386-X-01`, 계약번호가 비어 `--`가 들어간 Draft 3건.
- Project ID 형식은 `PROJ-{mpr}-{job_id}-{contract_no}-###`이고, CSO는 `SO-{mpr}-{job}-{contract}-{sub}-{serial}-{rev}`다. 코드 체계 전체는 [코드·ID 체계](#codes)를 본다.
- `99999` 그룹은 테스트용이다. 이 그룹의 DR 5건은 사용자 결정에 따라 그대로 둔다.

## DR 이름은 Project를 따라 바뀐다

| 트리거 | 경로 | DR 영향 | 제약 |
|---|---|---|---|
| Job ID 변경 | `propagate_job_id_change` → `rekey_project_name` → `design_request.rename_for_job_id` | Job 자리 변경 | |
| 계약번호 변경 (2026-12-02, `a4980cf6`) | Project "Change Contract No" 버튼 → `utils/project_naming.py`의 `change_contract_no`, `propagate_contract_no_change`, `_rename_children_for_contract` | 그 Project의 DR 전부(제출본 포함) | 제출된 CSO가 있으면 막는다. Cancel + Amend가 필요하다 |
| MPR 변경 (2026-12-03, `d49747a8`) | `guard_mpr_change` + `propagate_id_change` | DR 전부(제출본 포함) | 제출된 CSO가 있으면 막는다 |

- 계약번호 변경 시 DR 처리 규칙. Project 세션 코드가 DR 세션의 규칙과 같다는 것을 확인했다.
  1. 이름에 옛 계약번호가 있는 DR만 바꾼다.
  2. 바꿀 이름이 이미 있으면 건너뛴다.
  3. DR의 `contract_no` 값을 함께 고치고 Comment를 남긴다.
  4. 다음 DR 번호가 겹치지 않도록 채번 카운터를 올린다.
- MPR 변경 처리에는 DR 쪽 새 함수가 필요 없었다. `design_request.*` 파일은 수정하지 않았다.
- `rename_doc(..., force=True)`는 File, DocShare, Comment 참조를 새 이름으로 옮긴다. 자체 commit은 하지 않으므로 rollback으로 dry-run할 수 있다.
- MPR 칸 잠금과 "Change MPR" 버튼 여부는 [Project](#project)에서 다룬다(보드 #97).
- 데이터 수정은 Clea 명의로 한다(`as_clea()`). 2026-12-03 이전에 한 이름 변경은 Administrator 명의로 남아 있다.

### 2026-12-03 이름 정리 (FB-00349 후속, 보드 #48)

| 이전 이름 | 새 이름 | 작성일 | 비고 |
|---|---|---|---|
| `DR-X-02386-X-01` | `DR-1K0-02386-000-01` | 09-23 | Approved |
| `DR-1K0-02387-001-01` | `DR-7K0-02387-001-02` | 09-28 | 사용자 지정. 기존 `-01`(09-29)보다 먼저 작성돼 번호가 작성 순서와 반대다 |
| `DR-1K0-02389-000-01` | `DR-1K0-02389-001-01` | 09-30 | |
| `DR-1K0-02389-001-01` | `DR-1K0-02389-001-02` | 10-16 | 먼저 작성된 문서에 `-01`을 주려고 밀어냈다 |
| `DR-1W0-11277-001-01` | `DR-1W0-11277-000-02` | 10-22 | 기존 `-01`(09-08)은 그대로 둔다 |

- 각 DR의 MPR·계약번호 칸도 Project 값으로 맞췄다. 첨부 파일, 공유, 댓글, 연결된 Sales Order는 새 이름으로 옮겨졌다.
- 그대로 둔 것: `99999` 그룹 5건, 취소본 2건, 계약번호가 비어 있는 Draft 3건.
- 원인은 FB-00349였다. 2026-11-04에 Project MPR이 3K0에서 1K0으로 바뀌었는데 이름이 따라가지 않았다. `DR-3K0-99999-1000-01`을 `DR-1K0-99999-1000-01`로 고쳤다.
- 이 정리로 Project 세션이 넘긴 충돌 건(`DR-1K0-02387-001-01` vs `DR-7K0-02387-001-01`)도 해소됐다.

## DR 작성·처리 절차

1. **Project 선택**: `mpr`, `job_id`, `contract_no`가 채워진다. Project가 없으면 [Project](#project)에서 먼저 만든다.
2. **헤더 입력**: `request_type`, `drawing_type`, `extra_features`, 날짜 3종(`ex_work_date`, `on_site_date`, `due_date`), 주소, 담당 영업.
3. **제품 행 입력**: `dr_product_table`에 제품·색상·유리·DHS를 넣는다. 도면과 의뢰 자료는 `print_attachments`에 `file_category`와 함께 붙인다.
4. **Submit**: 디자인팀이 처리한다. 운영 데이터에 보이는 상태는 Draft, Submitted, Approved, Completed, Cancelled다.
5. **Approved**: 알림이 가고 DocShare로 자동 공유된다.
6. **SO 작성**: DR에서 Create > Sales Order를 누르거나, CSO에서 Get Items from Design Request를 쓴다.
7. **상태 추적**: CSO가 저장되거나 삭제될 때마다 DR의 `so_status`가 갱신된다.

## 승인과 권한

- 권한 워크시트(2026-07-31)는 DR을 submittable 문서로 보고 "Clestra Sales Order와 같은 승인 기준"으로 초안을 잡았다. 같은 날 기준으로 **DR에는 운영 승인 프로세스가 적용되지 않았다.** 각 문서의 담당자·Role 배정 회신을 기다리고 있다.
- CSO 승인 워크플로(Draft → Submitted → Reviewed / Approved, Reject·Cancel)와 Role 배정은 [Clestra Sales Order](#sales-order)와 [계정·권한·HR](#permissions)에서 다룬다.
- 업무 Role은 Design Manager와 Design User다. 2026-11-30에 DR을 쓰는 Role들에 PCS 권한이 추가됐다(Quotation 세션).
- Role "Read Only API"는 DR을 read / report할 수 있다(2026-12-14). Company가 Clestra Korea로 제한된다.
- 권한은 Role Permission Manager(Custom DocPerm)에서만 바꾼다.
- 제안만 된 상태(보드 #36, On Hold): Create > Sales Order를 Approved일 때만 허용, Submitted 단계에서 공유.

## 실제 설계 업무 흐름: 견적 표기 도면에서 CSO까지

Netflix Seoul의 접수 폴더와 엑셀을 근거로 재구성한 한국 디자인팀의 실제 관행이다.

1. **의뢰**: 고객이나 인테리어사가 인테리어 CAD를 보낸다. 영업이 DR을 쓰거나 "설계 작업 요청서"(제품 Mplus, CH, 프레임·문짝·하드웨어, 유리)를 디자인팀에 보낸다.
2. **견적 표기 도면**: 영업이 인테리어 도면 위에 Clestra 견적 레이어로 제품·도어·PC를 표기한다(2023-03부터, Quotation 폴더). 작도 규칙은 [도면 작도 규칙](#drawings)을 본다.
3. **견적서**: 영업이 견적 엑셀을 작성한다. LM은 손으로 입력한다(P열). 상세는 [견적](#quotation)을 본다.
4. **1차 설계**: 수주 후 디자인팀이 견적 도면 위에 1차 평면(PL)·입면(EL)을 그린다.
5. **변경 접수**: 인테리어 변경을 받을 때마다 접수 폴더에 `YYMMDD(사유)` 하위 폴더를 만들고, 도면 revision을 올린다.
6. **SO 요청서**: 최종 평입면이 나오면 SO 요청서(PDF)를 받는다.
7. **선제작요청서·유리발주서**: 발주 차수마다 시트를 만들어 선제작요청서 엑셀을 쓰고, 유리발주서를 쓴다.
8. **CSO 입력**: 엑셀을 근거로 차수별 Zone으로 CSO를 입력하고 DHS를 지정한다. 엑셀 PDF를 SO에 첨부한다.
9. **실측**: 실측은 보통 세 번 한다. 실측마다 PC 타공·도어 변경 같은 이유로 revision을 만들고, 추가 차수 SO를 낸다.
10. **발송**: 최종 "발송" 도면을 배포한다.

### 디자인팀 산출물

| 산출물 | 형식 | 내용 | 쓰임 |
|---|---|---|---|
| 설계 도면 | DWG | PL(평면), EL(입면), DE(상세), S-(유리) | 생산·시공·유리 발주 근거 |
| SO 요청서 | PDF | 발주 요청. 예: Netflix 260701 | CSO 작성 시점 |
| 선제작요청서 | 엑셀, 시트 = 발주 차수 | TYPE / PART / NAME / CH / PH / UW / 층별 수량 / TOTAL / LM / Remark | CSO 입력의 실제 원천 |
| 유리발주서 | 엑셀 | Zone / Glass(t) / 가로(w) / 세로(h) / Q'ty | 유리 발주 |
| 도면물량 시트 | 엑셀 | KLS·KDV·KLP 개수 계산 | 물량 규칙은 [도면 작도 규칙](#drawings) |

- 엑셀 위치: NAS `SO Scan/디자인팀 자료/03. dwg(backup CD)-편집하지마세요(to 2019)/2021-2030/<연도>/<가나다>/<프로젝트>/작업/문서/*선제작*.xlsx`.
- 선제작요청서의 Door NAME 문법은 `[TAG] FRAME UNIT / LEAF <HAND>`다. Remark 문법은 `K: H: U.C: LH:`다. TAG는 DHS 코드 `SW-{S|P}-{TAG}`와 이어진다.
- 7월 이후 한국 SO 131건 중 35건에 선제작 PDF가 붙어 있다. 같은 기간 한국 SO 행은 2,431행(최상위 1,010, Leaf 173, OSP 1,212)이다.
- **CSO의 Zone은 공간이 아니라 발주 차수(batch)다.** 예: `6-9F TOTAL`(1차), 선제작2차-R2, add, PC add, 선제작3차(ASD), Inactive Leaf Only, 선제작4차(SEC), 8F.
- 선제작요청서를 CSO 안의 "엑셀처럼 작성하는 시트"로 옮기는 설계는 [Clestra Sales Order](#sales-order)를 본다(보드 #122). 엑셀을 DR·SO 초안으로 가져오는 자동화안은 [도면 자동화](#drawing-automation)를 본다.

## Netflix Seoul 예시 (`PROJ-1K0-02373-000-001`)

넷플릭스 센트로폴리스 6~9F 현장이다. 견적·설계·SO 매핑 검증의 기준 예시로 쓴다. DR은 0건이다.

### 기본 정보

| 항목 | 값 |
|---|---|
| Job | 02373 = 본 물량, 02360 = 목업(SO-2360-001, 2026-04-18 납품) + R200(SO-2360-002) |
| CH / PH | CH 2645(도면 메모 2650), PH 2620 = 유리 세로 |
| 색상 | c7099 |
| 엑셀 | `(선제작)Netflix Seoul.xlsx`. 머리글 Job ID `1K0-02373-000-001-00` |
| 유리 사양 | 프레임 12T + 10T, 문짝 6T + 6T |

### 접수 이력 (폴더 `YYMMDD(사유)`)

- 2025: 250801 설계 작업 요청(8~9F 선작업) → 251016 인테리어 CAD로 1차 평입면 → 251202 견적 표기 도면·견적.
- 2026 상반기: 260211 최종평면 접수 → 260407(목업) → 260511(54T/70T 도어 지정) → 260528(평입면변경) → 260615(평면변경) → 260624(최종평면) → 260629(6F변경).
- SO 단계: 260701(SO요청서) → 260702(최종평입면) → 260720(1차실측) → 260727(최종도면, PC타공).
- 이후 변경: 260819(양개도어변경) → 260827(2차실측) → 260923(3차실측) → 261008(6F솔리드도어추가) → 261012(6F 인액티브 문짝, 8층 유리변경 접수) → 261022(6F 그린룸 EL560) → 261125(8F·6F 변경, 최종 현장사진).
- 층마다 남은 PL revision 수: PL-06 17개, PL-07 11개, PL-08 17개, PL-09 10개.

### 선제작요청서 시트 → SO

| 엑셀 시트 | SO | 재현 |
|---|---|---|
| 선제작1차-R2최종 | One Clestra `SOR202607-0040`(= SO-2373-01) | 23/23행 |
| 2차(양개도어) | CSO `…-002-01190-01` | 10/10행 |
| 3차(ASD) | CSO `…-004-01243-01` | |
| 4차(SEC) | CSO `…-005-01258-00` | |

- 그 밖의 시트: 예상물량, 도면물량, 목업.
- 1차 수량: KLP30 105, KLS30 67, KDV 47, Curved R200 25, KABDV 99, KT1 90, ABM 3, PC 93, 도어 101. 층별 LM은 57.1 / 38.04 / 94.74 / 90.6이다.
- 02373의 SO 묶음 SO-2373-01~06: 1차, 2차, PC add, ASD add, ASD EL560, PC Skin.

### eClestra 레코드 (2026-12-14 기준)

CSO는 이름 뒷부분(sub-serial-rev)만 적는다.

| 구분 | 레코드 |
|---|---|
| CSO Approved (5) | `-002-01190-01`(46 items), `-003-01224-00`, `-004-01243-01`, `-005-01258-00`, `-006-01280-00` |
| CSO Cancelled (2) | `-002-01190-00`, `-004-01243-00` |
| One Clestra SO (4) | `SOR202607-0040`, `SOR202608-0051`, `SOR202604-0057`, `SOR202605-0150` |
| DHS | `NETFLIX SEOUL-SW-S-GEN-01`, `-SW-P-GEN-01`, `-SW-P-GEN-2000-01`(2026-08-14 생성, 사용처 없음), `-SW-S-ASD-01`, `-SW-S-SEC-01` |
| DR | 0건 |

- 02360과 02373은 같은 job의 중복 Project이지만 병합하지 않는다(2026-12-14 사용자 결정).
- 예산서(PCS 엑셀) "02360 000 - 복사본"(07-20)이 02373(08-03)으로 대체됐다. 둘 다 약 6억 원이다. 유리발주서 머리글에는 아직 "Netflix Seoul (2360)"이 남아 있다.
- 견적·도면 수치 대조는 [도면 작도 규칙](#drawings), 도면 태그 → SO 필드 매핑은 [도면 자동화](#drawing-automation)를 본다.

## Door Hardware Spec과의 관계

- DHS는 CSO 단계에서 지정한다. 2026년식 도어 태그의 FRAME / LEAF / UW / LH / UC / K / H가 DHS 필드에 거의 그대로 대응한다. 값 정규화는 필요하다(`54T N-FGD` vs `N54T FGD`).
- 이름은 `{project}-{hw_spec_code}-##`이고, 코드는 `SW-{S|P}-{TAG}`다(S = Single, P = Pair).
- `project_group` 필드(2026-11-27, FB-00166, `b682db0a`):
  - read-only Link다. fetch_from은 `project.project_group_id`이고 `in_standard_filter`가 켜져 있다.
  - 패치 `backfill_dhs_project_group`으로 640건을 채웠다. 불일치는 0건이었다.
  - Project가 다른 그룹으로 옮겨 가면, 그 DHS를 다시 저장할 때까지 이 값은 옛 그룹으로 남는다.
- 위키 "Door Hardware Spec" 페이지 4개 언어에 "Project Group으로 찾기" 절을 추가했다.

## 결정 이력

- 2026-11-27 — DHS에 read-only `project_group` 필드를 추가하고 목록 필터로만 쓴다. DHS 자체를 Project Group 기준으로 옮기지는 않는다 — CSO·PBM·이름이 모두 Project 기준이다. 같은 코드 중복 5건 중 2건은 내용이 다르다.
- 2026-12-02 — 계약번호를 바꾸면 Project, DR 전부(제출본 포함), Draft CSO 이름이 함께 바뀐다(`a4980cf6`) — 이름과 계약번호가 어긋나지 않게 하기 위해서다.
- 2026-12-03 — MPR 변경도 Project·DR·Draft CSO 이름에 연쇄 반영한다(`d49747a8`). 제출된 CSO가 있으면 막는다 — FB-00349가 원인이었다.
- 2026-12-03 — 같은 이름 계열의 DR은 작성 순서대로 `-01`, `-02`를 다시 매기고 5건의 이름을 바꿨다. `DR-1K0-02387-001-01`은 `DR-7K0-02387-001-02`로 바꿨다 — 사용자 지시.
- 2026-12-03 — DR 목록 열과 목록 필터에 `job_id`를 추가했다(`fc2a9e99`) — 사용자 요청.
- 2026-12-03 — Additional Features "Auto Blind"를 "Blind"로 바꿨다 — Photo 세션의 태그 정리에 맞췄다. DR 코드와 문서 영향은 없다.
- 2026-12-03 — 99999 테스트 그룹의 DR은 그대로 둔다 — 사용자 결정.
- 2026-12-14 — `PROJ-1K0-02360-000-001`과 `-002`는 병합하지 않는다 — 사용자 결정.

## 미결 사항

- [ ] 2026-07-31 — DR 운영 승인 프로세스 적용과 Role 배정 — 담당자 회신 대기 ([권한](#permissions))
- [ ] 2026-11-27 — DR 개선 제안 7건: ① Create > SO는 Approved일 때만 허용 ② Submitted 단계에서 공유 ③ DR `track_changes` ④ CSO 통화 규칙과 정렬 ⑤ `extra_features` 옛 텍스트 4건 정리 ⑥ `end_client` read_only 해제 ⑦ 같은 Project Group의 DHS를 CSO에서 고르기(SO 세션) — On Hold (보드 #36)
- [ ] 2026-12-03 — `DR-7K0-02387-001-02`(09-28)가 기존 `-01`(09-29)보다 먼저 작성돼 번호가 작성 순서와 반대다. 두 문서 번호를 서로 바꿀지 — 미정
- [ ] 2026-12-03 — 계약번호가 비어 이름에 `--`가 들어간 Draft DR 3건 — 그대로 둠
- [ ] 2026-12 — 임시 계약번호(P/L) 설계: DR `request_type`이 "Design"이면 자동으로 임시 번호를 줄지 — 미결정 ([Project](#project), 보드 #107)
- [ ] 2026-12-14 — Netflix 양개 2000 도어 힌지가 도면 태그는 H:PC, 엑셀·SO는 H:WC(Hinge-WC-A)다. DHS `-SW-P-GEN-2000-01`은 사용처가 없다 — 실무자 확인 대기, 변경하지 않음
- [ ] 2026-12-14 — Netflix 2차·3차에서 CDCM 키 실린더 흑색/표준 값이 DHS와 SO 사이에서 서로 바뀌어 있다 — 확인 필요
- [ ] 2026-12-14 — 02360/02373 표기 혼선(유리발주서 머리글 "2360") — 병합하지 않음, 표기만 남음
- [ ] 확인 필요 — DR 최초 설계 시기(2026-08-27~11-26) 기록을 읽지 못해, 위 필드 목록은 이후 보고와 저장소 JSON으로 재구성한 것이다

## 관련 페이지

- [Project · Project Group · Job ID](#project) — 이름 연쇄, 계약번호·MPR 규칙
- [Clestra Sales Order](#sales-order) — Get Items from Design Request, 승인 워크플로, 선제작 시트 설계
- [도면 작도 규칙](#drawings) — 견적 표기 도면, 설계 도면, 물량·유리 규칙
- [도면 자동화](#drawing-automation) — 목표 흐름, 엑셀 → DR/SO 초안 PoC
- [견적](#quotation) — 견적 엑셀, Clestra Quotation, PCS
- [계정·권한·HR](#permissions), [멀티 세션 운영 규칙](#session-protocol), [결정 로그](#decisions), [미결 사항](#open-issues)

## 출처

- "Design Request" 세션 — 2026-11-27 ~ 12-14(주로 peer 공지와 보드 기록). 2026-08-27 ~ 11-26은 읽지 못했다.
- "Project & Project Group" 세션 — 2026-11-27 ~ 12-14
- "Netflix Seoul 프로젝트 파일 검증" 세션 — 2026-12-14
- "Drawings management" 세션 — 2026-11-23 ~ 12-14
- "Sales Order" 세션 — 2026-12-03 ~ 12-14(이전 구간은 요약)
- "Wiki" 세션 — 2026-11-27 ~ 12-14(위키 페이지 목록)
- 저장소 `clestra_app` 코드(HEAD 2026-12-14) — DR doctype JSON과 hooks
- 아티팩트 "eClestra 도면 기반 견적·설계·SO 자동화 분석" — https://claude.ai/artifact/J616Wes64QbETGaamBYsTW (2026-12-14, 제안 다수 미수락)
- 아티팩트 "eClestra Permission Assignment Worksheet" — https://claude.ai/artifact/LR2UZmFakdXAxsFebqFR4b (2026-07-31)
- 아티팩트 "이번 주 세션 보드별 정하실 주제" — https://claude.ai/artifact/EfQY1qHnYkkKyPp1PYMMnd (2026-12-14)
