# 포장·QR·라벨 (Item QR · Packing QR · Zebra)

> **요약** [PBM](#pbm) 행에서 세 단계의 QR을 만든다: 품목 단위 **Item QR**, 박스 단위 **Packing Package**, **팔레트 QR**. 포장 문서는 **Packing QR**(이름 `PPL-…`)이고 라벨은 Zebra 프린터로 찍는다.
> 먼저 알 것: ① Gumi는 **Top-down**(PBM 기준 사전 계획), Taicang은 **Bottom-up**(박스 → 팔레트)이다. 포장 문서마다 Packing Mode를 하나로 정하고 섞지 않는다.
> ② 작업자는 데스크 화면이 아니라 `/pack`만 쓴다. ③ 출하 전 **Check Qty vs Billing**으로 PBM 청구 수량과 포장 수량을 맞춘다.

## QR은 품목·박스·팔레트 세 단계다

| QR | 단위 | 스캔 주소 | 로그인 | 만드는 때 |
|---|---|---|---|---|
| Item QR | PBM 행(완제품 단위) | `/qr_item?token=<qr_token>` | 불필요 | PBM 승인 시 자동 |
| 품목 바코드(Taicang) | Item(1D 짧은 번호) | — | — | 품목당 1회 발급, 바뀌지 않음 |
| 박스 QR | Packing Package | `/pkg?t=<package name>` → /pack | 필요 | 박스 라벨 인쇄 |
| 팔레트 QR(Taicang) | Packing Pallet | `/pallet?id=<PPL>&pallet=<n>` → `/pack?ppl=…&pallet=N` | 필요 | "+ Pallet QR" |
| 팔레트 QR(Gumi) | 팔레트 번호 | `/pallet?id=<PPL>&pallet=<n>` | 불필요 | 팔레트 배정 |

- QR은 **완제품 단위**(도어 유닛, 도어 리프, 판넬, 각 sub-item 행)로만 만든다. 프로파일·브래킷·나사마다 라벨을 만들지 않는다(2026-10-13).
- 품목 바코드는 Item 코드를 직접 담지 않는다. Taicang Item 코드가 최대 93자 설명문이라 폰 카메라로 읽을 수 없어서, 짧은 번호(약 3배 잘 읽힘)를 쓴다. 미리 인쇄해 선반·빈에 붙여도 된다.
- 바코드 발급 범위: PBM에 쓰이는 품목 1,560개(2026-10-15). 전체 품목 발급은 요청 시.
- 담당 세션: "QR"(2026-11-05 시작). Packing QR, `/pack`, `zebra_print`, `package_api`를 소유한다. Taicang(Freddy 등)·CHKK 요청은 세용님이 Teams로 받아 전달한다.

## 데이터 모델

- 운영(live)과 저장소 스냅샷의 구조가 다르다. 아래 표는 운영 기준이고, 스냅샷 이름은 괄호로 적었다.

### Item QR — QR Item Lookup (+ QR Item Detail)

| 필드 | 의미 |
|---|---|
| `pbm` | Link PBM, unique(PBM 하나에 Item QR 문서 하나) |
| `project`, `is_active` | 프로젝트, 활성 여부(PBM 단위로 활성/비활성) |
| `generated_on` / `generated_by`, `deactivated_on` | 생성·비활성 기록 |
| `items` | QR Item Detail 행 |

- QR Item Detail 행: `qr_token`(10자 해시), `pbm_child_name`, `item_code`, `product_section` / `product_type`, `zone`, `color`, `size`, `qty`, 위치 정보(`product_position_desc`, `drawing_ref`, `floor_level`, `grid_ref`, `position_note`), `assembly_sequence` / `group` / `notes`, `qr_image`, `print_count`, `last_printed`.
- 문서 이름은 무작위 해시다. 스냅샷 autoname은 `format:QRL-{pbm}`이고, 2026-08-07 위키 초판도 "QRL-{PBM}"으로 잘못 적었다.

### Packing QR (포장 리스트, PPL)

| 필드 | 의미 |
|---|---|
| 이름 | `PPL-<project>-<####>` 예 `PPL-PROJ-1J0-30560-001-001-0106` |
| `company` | **공장** 회사(예 Taicang Factory). Project 회사(고객 법인, 예 Clestra K.K.)와 다르다 |
| Packing Mode | Top-down / Bottom-up |
| `pbm_items` | PBM 링크 하위 표("Add PBM"). 별도 `project_billing_master` 헤더 필드는 없다 |
| items 표 | 품목·수량·`pallet_no`(Top-down만 사용) |
| `pallets` | Packing Pallet 행: `pallet_no`, `shipment_no`, `label`, `pallet_size`, `qr_token`, `qr_image` |
| `pallet_qr_tokens` | JSON `{"N": {token, qr_image, label}}` |

- 스냅샷의 Project Packing List(`format:PPL-{project}-{####}`)와 이름 규칙이 같다(같은 doctype의 새 이름으로 보임, 확인 필요).
  - 스냅샷 필드: `customer`(fetch), `packing_date`, `status`(Draft / In Progress / Packed / Shipped / Delivered), `pallet_prefix`(예 `#KR-PG-` → `#KR-PG-1`…), `pallet_count`.
  - PBM 행 표(Packing List PBM Item): `project_billing_master`, `pbm_name`, door/leaf/panel/sub_items 수, assigned/unassigned 수.
  - 품목 행(Packing List Detail): `pallet_no`, `qty`, `item_code`, `parent_item_code`, `item_name`, `size`, `color`, `zone`, `handle_direct`, `product_section`, `product_keyword`, `pbm_name`, `source_table`, `item_qr_token`, `item_qr_image`.
- 2026-12-10 기준 Packing QR은 4건이고 모두 Taicang Bottom-up이다. 예: 0106 ↔ PBM-TC-26-162, 0105(2026-11-19 생성), 0104, 0100.

### Packing Package (박스)

- 문서 이름은 해시(예 10자리 hex). 번호 공백으로 삭제 여부를 알 수 없다.
- 표시 이름은 자유 입력(예 "FGD 908x2700, LH, 14F"). 박스 번호 배지(`PKG #53`)가 따로 있다.
- `company`(= Taicang), 품목 행 Packing Package Item(`item_code`, `qty` …), 버전 `v{ver}`, 상태(취소 여부), 팔레트 적재 정보.

### 프린터·라벨

- **Label Printer**: 회사별 프린터. "Clestra Korea"(Direct), "Taicang Factory"(Agent).
- 그 밖에 QR Label(400건), Label Print Job.
- QR Label, Packing Package, Packing QR, Print Group은 2026-12-03부터 Custom DocPerm이다. 권한은 `/app/permission-manager`에서만 바꾼다([계정·권한·HR](#permissions)).

## Item QR

### PBM 승인 때 자동으로 만들어진다

1. PBM Submit → Approve → `on_update_after_submit` → `ensure_all_item_qr_codes`(백그라운드).
2. 대상: **Gumi**는 Door Cover와 `qr_print_include` Sub Items, **Taicang**은 모든 섹션.
3. 행마다 `qr_token`과 URL `{site}/qr_item?token=…` QR 이미지(pyqrcode PNG → File)를 만든다.

- PBM을 고치면 **Amend** → 새 revision이 QR 라벨을 다시 만든다. PBM 재승인 없이 라벨만 다시 만드는 버튼은 없다(보드 #4 보류).
- QR이 생기려면 품목이 Item 마스터에 있어야 한다. 반복되는 특수 품목은 한 번 등록해 둔다.
- API(`qr_code_api`): `generate_qr_codes`, `regenerate_qr`, `deactivate_qr_codes`, `activate_qr_codes`, `get_qr_labels`(zone/section 필터), `increment_print_count(_bulk)`.

### 탭

| 탭 | 용도 |
|---|---|
| Print | 2026-08부터 숨김 |
| **Print (PBM Style)** | PBM 표 모양으로 행을 골라 Zebra 라벨 인쇄 |
| Details | 행 상세 |

### Print (PBM Style)로 라벨 찍기

1. 인쇄할 행을 선택한다.
2. 행별 매수를 −/+로 정한다.
3. Leaf 라벨을 고른다.
4. 라벨 미리보기로 확인한다.
5. 선택 인쇄 → 회사 프린터로 전송, `print_count` 증가.

- **Split(Split Qty)**은 Sub Items에만 있다. 나누는 규칙 세부는 확인 필요.
- PBM Remark의 `<br>` 줄바꿈: 화면은 줄바꿈으로 보이고(item_qr.js가 esc() 후 `<br>` 복원), Zebra 라벨은 " / "로 바뀐다(`zebra_print._zpl_text`).

### /qr_item 조회 페이지

- 로그인 없이(guest) 열린다. 언어는 `lang`(ko / ja / zh / en) 또는 브라우저 언어.
- Zone별 수량(zoneBreakdown)을 보여 준다.
- 노출 필드는 `qr_code_api.GUEST_SAFE_FIELDS`로 제한한다(품목·치수·색상·Zone·하드웨어·remark 등). 가격·공급사는 보이지 않는다.
- 비활성 QR은 "This QR code has been deactivated."를 돌려준다.
- 이미지 우선순위: File `QR-{item_code}.png` → `Item.image`.

## Gumi는 Top-down, Taicang은 Bottom-up

| 항목 | Top-down (Gumi) | Bottom-up (Taicang) |
|---|---|---|
| 배경 | Gumi와 함께 설계한 기존 흐름 | 2026-10-15 추가한 두 번째 모드 |
| 계획 | PBM 기준으로 미리 계획 | 계획 없음. 작업자가 박스를 만들고 스캔으로 기록 |
| 포장 단위 | 완제품 단위를 한 단위로 | 도어 유닛을 세트가 아니라 따로 |
| 기록 위치 | items 표 행 = PBM 자재 행 + `pallet_no` | Packing Package(박스) → 팔레트 적재 |
| 스캔 | Item QR | PBM 출력물 바코드 → 박스 QR → 팔레트 QR |
| 행 삭제 | 비활성. Assign Pallet → "— Unassigned —" | 수량 0 = 삭제 |
| 팔레트 QR | 로그인 없이 조회(`api.pallet_lookup`) | /pack으로 이동(로그인) |

- Taicang 새 포장 문서는 기본 Bottom-up이다(2026-11-09).
- Top-down에서 행 삭제는 그 자재 **전체 수량** 삭제였다. 그래서 막았다.

### Top-down 절차 (Gumi)

1. PBM 제출·승인 → Item QR 라벨 준비 → 인쇄·부착.
2. Packing QR 생성 → PBM 추가 → 품목 행 생성.
3. 팔레트 배정: `/scan?pallet=…`에서 품목 QR을 스캔(`add_item_to_pallet`: duplicate / conflict / not_found / success) 또는 데스크 **Assign Pallet**.
4. 팔레트 QR 스캔 → 적재 목록 표시.

### Bottom-up 절차 (Taicang)

**사무실 준비**(문서 소유자 1명)

1. Packing QR 생성.
2. **Add PBM**으로 PBM 연결.
3. Packing Mode = Bottom-up 확인.
4. 팔레트를 먼저 만든다: **+ Pallet QR**. 라벨 예 `#CU-04`, `#CUB-01`, 크기 예 `910*1370*3300`.

**작업자**(/pack, 폰·태블릿)

1. **New package** → 이름 입력(`create_package`).
2. PBM 출력물의 품목 바코드를 스캔한다. 각 품목 이름 아래 바코드가 있고 Door와 Leaf는 각자 바코드를 가진다.
3. 스캔마다 수량을 넣거나 반복 스캔한다(`add_item`, `set_item_qty`). 남은 수량은 다음 박스로 간다.
4. PBM에 없는 품목은 거부하지 않는다. 작업자 확인 후 포장하고 끝에 Extra item으로 보고된다.
5. 라벨 인쇄(`print_package_label`) → 박스가 봉인(封包)된다. 품목을 더하면 자동으로 다시 열린다.
6. **Scan pallet**(扫描托盘 / 팔레트 스캔) → 팔레트 QR 스캔 → 박스 라벨 스캔으로 적재(`load_onto_pallet`).

- 데스크 Packing QR의 **Scan Add**(`ppl_scan_add_item`)도 박스 라벨 `/pkg?t=`를 받아 적재한다(605f9dda).

**수정**

- 박스 QR 재스캔 → 품목 추가·변경·삭제(삭제 = 수량 0).
- 라벨에 버전 번호가 있다. 내용이 바뀌면 기존 라벨은 "LABEL OUT OF DATE (reprint)"가 되고, 재인쇄 라벨은 다음 버전이다. 같은 내용 재인쇄(찢어짐 등)는 버전이 그대로다.
- 인쇄된 박스는 지우지 않고 Cancelled로 둔다. 그 밖에 Copy(`copy_package`), 이름 변경(`rename_package`), 삭제(`delete_package`).

## /pack 작업자 화면

- 파일: `www/pack.html`(템플릿) + `pack.py`(`no_cache=1`, UI_STRINGS). 화면 하단 버전 예 `v26.11.26j`, `v26.12.10d`.
- 주소: `/pack`, `/pack?t=<package>`, `/pack?ppl=<ppl>&pallet=<n>`.
- 2026-11-26 재설계(34cfce79):
  - Close/Reopen 버튼을 없앴다. 라벨 인쇄 = 봉인, 품목 추가 = 자동 재개.
  - 카메라는 기본 꺼짐, 토글로 켠다.
  - 수량 −/+ 모달, 박스 Copy, 길이·색 선택, Extra items, Load to pallet 화면, LH/RH 구분.
- 언어 결정 순서: `?lang=` > 회사 국가 > `User.language` > en. 한국어 문자열 78개(29554354), 중국어는 2026-11-09부터.
- 일본어 용어(ja.csv): Loaded = 積載済, line qty {0} = 明細数量 {0}(프로젝트 전체 수량), billed {0} = ビリング数量 {0}. 오른쪽 큰 숫자가 박스 수량이다.

### 스캔 입력

- 스캔건은 HID 키보드로 `#manual-code`에 입력한다.
- `scanStream(el, onCode)`: keydown 간격 60ms 미만을 한 묶음으로, 120ms 무입력이면 확정. paste는 input 이벤트, Enter = manual-go. `handleCode`가 `scanMode`로 분기한다.
- 팔레트 모드 메시지: "Scan the pallet QR first", "This pallet QR is for another packing list", "Pallet {0} — scan the packages to load".
- 비ASCII 입력이면 경고음 + "The keyboard is in Chinese mode. Switch it to English and scan again."(4a4fea2e).

## 웹 라우트

| 경로 | 파라미터 | 용도 | 로그인 | 백엔드 |
|---|---|---|---|---|
| `/qr_item` | `token`, `lang` | Item QR 정보 | 불필요 | `qr_code_api.get_qr_item_info` |
| `/pack` | `t` 또는 `ppl`+`pallet` | 작업자 화면 | 필요 | `pack.py`, `package_api` |
| `/pkg` | `t` | 박스 QR → /pack | 필요 | |
| `/pallet` | `id`, `pallet` | 팔레트 QR | Gumi 불필요 / Taicang → /pack | `api.pallet_lookup` |
| `/packing_item` | `id` | 포장 품목 QR(스냅샷 구조) | 불필요 | `api.item_lookup` |
| `/scan` | `pallet` | 품목 → 팔레트 적재(Top-down) | 필요 | `api.add_item_to_pallet` |

- `www/` 라우트는 모두 no_cache, no_sitemap이다.

## Zebra 라벨

- ZPL로 출력한다. Taicang 프린터는 중국어 폰트를 지원하고, `item_name_cn`("Item Name (Chinese)")이 있으면 중국어로 찍는다.
- Taicang 라벨 규격: 90x60mm, 300dpi → 1080x720 dots. 2026-10-15 회신은 감열 203dpi 기준이었다(확인 필요).

| 라벨 | 구성 |
|---|---|
| 박스 | 검은 번호 배지, 제목, "v{ver} · N items · qty", 프로젝트명, 내용 최대 7줄 + "+N more", COLOR, PPL 문서번호, QR(`/pkg?t=`) |
| 팔레트 | 프로젝트명, 큰 팔레트 라벨(`#CU-04`), "Shipment #N", "N items"(Bottom-up은 0), QR(`/pallet?id=…&pallet=N`) |

- 라벨에 사진은 넣지 않는다. 감열 라벨에서 사진은 회색 블록이 되고 내용 목록 자리를 차지한다. 스캔 페이지가 폰에서 사진을 보여 준다.

### 프린터는 문서 회사와 사용자 회사로 정한다

- `_resolve_doc_printer(explicit_company, doc_company)` → `resolve_printer(company=None, user=None, enforce=True)`.
- 활성 Label Printer 중 사용자의 Company User Permission으로 거른다(관리자 = Administrator 또는 System Manager는 전부).
- 동률이면 사용자 기본 회사, 그래도 여럿이면 "Multiple printers available" 오류.
- 2026-12-10(71f1e3be): 사용자 회사 = `User.company`(frappe.defaults 아님), 포장 회사 = **Packing QR.company(공장)**. Project 회사(고객 법인)가 아니다.

## 출하 전 수량 점검 (Check Qty vs Billing)

- 출하 전 PBM 청구 수량과 실제 포장 수량을 비교한다. 경고만 하고 막지 않는다.
  1. 부족 포장(누락 자재 가능성)
  2. 초과 포장
  3. PBM에 없는 extra 품목
  4. 팔레트에 싣지 않은 박스

### Bottom-up 계산 (`_check_against_packages`)

- item_code 합계로 비교한다.
- **Billing** = `door_cover` + `panel_cover` + `sub_items` 행(sub_total·print_hide 행 제외) − "헤더"(자식이 있는 cover 행).
- **Packed** = 취소되지 않은 Packing Package들의 Packing Package Item qty 합.
- 헤더 판정은 `sub_items`뿐 아니라 **`detail_bom_items`**도 본다(fd429347, 2026-12-09).
  - 이유: `sub_items`는 같은 품목을 여러 부모에 걸쳐 합치며 대표 부모 하나만 남긴다. `detail_bom_items`는 정확한 부모를 유지한다.
  - 사례: `TC-MP-FGS70A-IG`(70FGS leaf를 부품으로 포장)가 Missing으로 잘못 나왔다. 영향은 QR 0105·0106뿐.

### 사례: Packing QR 0106 / PBM-TC-26-162 (2026-12-09 Freddy 점검)

| 구분 | 품목 | billing / packed | 원인·조치 |
|---|---|---|---|
| Missing | `TC-MP-FGS70A-IG` | 4 / 0 | 헤더 판정 버그 → fd429347 |
| Over | `TC-SCREW-M4x8 M/C-C2SG` | 7 / 14 | 박스 #60 "C2SG 1083*2294"와 #87 "accy box4"에 중복 입력 |
| Over | `TC-SCREW-M4x19 Flat Self-Drilling-C2SG` | 5 / 10 | 〃 → 2026-12-10 #87에서 제거(#60에만 남김) |

- "Check Qty vs Billing" 403과 권한 구멍(2026-11-11 ~ 11-27 노출)은 `on_trash`에 잘못 붙은 `@frappe.whitelist`를 `check_packed_vs_billing`으로 되돌려 고쳤다(47b564d6).

## 같은 문서를 여럿이 저장하면 덮어쓴다

- 데스크 폼: 두 번째 사람이 새로고침 없이 저장하면 첫 번째를 덮어쓴다. SAP·Odoo도 같고 계정 설정으로 해결되지 않는다.
- 작업자 화면: 폼을 열어 두지 않는다. 스캔마다 서버로 보내고 서버가 그 순간 박스를 다시 읽는다. 같은 박스에 동시에 스캔해도 수량이 **합산**된다.
- 예외: 같은 박스 같은 행의 수량 **정정**은 마지막 저장이 이긴다(경고 없음).

### Taicang 운영 규칙 (2026-11-09 요청)

1. 포장 문서당 소유자 1명: 생성, PBM 추가, 팔레트 생성, 데스크 저장을 전담한다.
2. 팀별로 자기 박스만 폰으로 작업한다(솔리드 판넬, 프로파일, 부속, 도어 리프 4팀 = 4세트 박스).
3. 데스크 품목 표로 포장하지 않는다.
4. 수량 정정 권한자를 정한다.

- 계기: `PPL-PROJ-1V4-11941-000-001-0101`에서 Top-down 방식 수기 행 추가와 두 사용자의 1분 간격 저장이 충돌했고, Package는 0건이었다. IT가 문서를 Bottom-up으로 바꾸고 "Top-down으로 되돌려 마무리" 또는 "지금 전환" 중 하나를 고르게 했다.
- 오류·로딩 실패는 즉시 Teams로(스크린샷 + 화면 이름) 보낸다. 이메일은 결정이 필요한 사항에만 쓴다.

## 사이즈 표기와 포장 리스트 인쇄

- `compute_detail_spec`(packing_size.py) 우선순위: Item `detail_spec` → screw → `LW*LH` → `W*CH` → `PW*PH` → 단일 값 → size 문자열의 첫 숫자(`_NUM_RE [\d.]+`).
- 포장 리스트 = 인쇄 양식 **"Clestra Packing QR"**. Bottom-up 분기: 팔레트 → 박스(`tr.pkq-pkg`) → 품목, 열 class `c-pkg / c-desc / c-size / c-qty / c-color`.
- 2026-12-10(890741c6): `.c-size`의 `white-space:nowrap`을 지웠다. 긴 사이즈("W:210, CH:2400, PW:200, PH:2344")가 Qty·Color 열을 덮었다.
- 인쇄 전 검사: "Pallet QR not generated yet. Use "+ Pallet QR" first."

## 수령 측(CHKK)은 보기 전용이다

- CHKK = Clestra K.K.(일본) 수령 사용자 그룹. 계정 10개, 일본어 화면.
- 2026-12-10(556ee75e, 52bb4d08)부터 /pack은 CHKK에게 보기 전용이다. 이전에는 로그인만 하면 누구나 Taicang 박스 수량 변경·적재 해제·삭제가 가능했다.
- 판정: `frappe.has_permission("Packing QR", "write", doc=name)`(DocPerm + Company User Permission). Packing Package.company = Taicang이라 K.K. 권한만 있으면 쓰기 불가.
- 서버 `package_api._check_write(packing_qr)` → "You can view this package but not change it." 적용 함수: `create_package`, `copy_package`, `rename_package`, `add_item`, `set_item_qty`, `load_onto_pallet`, `delete_package`.
- `print_package_label`에는 적용하지 않았다(K.K.는 프린터 결정에서 실패한다).
- 화면: `context.read_only` → `data-ro`로 `.pk-actions`, `.pk-unload`, `#btn-new`, `#btn-scan-pallet`을 숨긴다.
- Packing QR `on_trash`는 ignore_permissions + delete_permanently라 Deleted Document에 기록이 남지 않는다.

## 스캐너·태블릿 운영 메모

- 스캐너: Honeywell Voyager XP 1472g(2D). QR 심볼로지가 꺼져 있을 수 있다. 설정은 프로그래밍 바코드(Quick Start Guide / VG147X-UG) 또는 Windows EZConfig-Scanning으로 한다.
  - Default/Reset 바코드는 페어링과 Enter 접미사를 지우므로 스캔하지 않는다. 시험은 메모장에 팔레트 QR을 스캔해 본다.
- Android 중국어 IME가 HID 스캐너 입력을 병음·한자로 조합한다(readonly 필드에서도). 웹으로는 못 고치고 기기에서 IME를 영어로 바꾼다. 웹은 경고만 한다.
- 태블릿 그리드 체크박스(e1cee106): `.row-check`가 Sortable 핸들이라 touchmove가 클릭을 취소했다. `grid_sortable.option("fallbackTolerance", 8)`, 탭 영역 14x14 → 64x54(`grid_touch_check_v4.js`).
- 반영 규칙: `pack.html`은 즉시, `.py`는 gunicorn HUP, 번역·DocType JS는 clear-cache. `app_include_js`는 데스크에만 로드되고 /pack 같은 포털 페이지에는 안 들어간다. 절차는 [서버·배포 운영](#server-ops).
- 실제 라벨 인쇄 시험, 운영 Packing Package에 쓰기 시험은 하지 않는다. 시험 스크립트: test_scan_candidates, test_package_status, test_billing_line, test_package_label, test_copy_package, test_package_readonly.

## Freddy(Taicang) 회신 이력

| 날짜 | 채널 | 요지 |
|---|---|---|
| 2026-10-13 | 메일 | 완제품 단위 QR 유지, PBM은 Amend로 개정, 중국어 품명·포장 시 수량 입력 우선, 사진은 시험 |
| 2026-10-15 | 메일 | Bottom-up 구현 완료: PBM 바코드, 박스, extra, 팔레트, 버전, 수량 교차 확인. 사진 제외 |
| 2026-11-09 | 메일 | /pack "Loading…" 버그 수정, 0101 충돌, 운영 규칙 결정 요청, 오류는 Teams로 |
| 2026-12-09 ~ 12-10 | Teams | 0106 수량 점검 결과, 버그 3건 수정, 사이즈 열 겹침 수정 |

- 2026-11-09 "Loading…" 버그: 최초 로드마다 "Loading…"만 표시(결함 2개 중첩, 화면·콘솔 오류 없음). 2026-10-19부터 한 버전뿐이었고 위키 발송 이틀 전부터 깨져 있었다. 캐시 삭제로는 못 고쳤다.
- Teams 회신 예(2026-12-10):
  - "I fixed the display issue on the packing list: long sizes no longer overlap the Qty and Color columns. Please reload the print preview and print again."
  - "I fixed three issues on PPL-…-0106: the "Multiple printers available" error, pallet checkboxes not responding on the tablet, and the pallet QR being lost after saving. …"
- 회신 문체: 인사·서명 없이 주어 "I"(Teams). 메일 초안은 Outlook 붙여넣기용 아티팩트로 만든다.

## 위키 페이지 (QR Code 그룹)

| route | KR | EN | JP / CN |
|---|---|---|---|
| `item-qr` | Item QR | Item QR | 4개 언어 |
| `packing-qr` | Packing QR | Packing QR | 4개 언어 |
| `receiving-packing` | 포장 라벨 읽는 법 (수령 현장) | Reading Packing Labels (Receiving) | 梱包ラベルの読み方（受け取り側） / 包装标签的读法（收货方） |
| `qr-lookup` | QR로 조회하기 | Looking Up with QR | QR で照会する / 扫码查询 |

- 주소 형식 `eclestra.com/wiki-kr/packing-qr`(wiki-en / wiki-jp / wiki-cn 동일 route).
- QR Code 그룹은 2026-08-07에 만들었다(item-qr 신설, packing-qr을 PBM 그룹에서 이동).
- item-qr: 2026-11-26 Print (PBM Style) 중심으로 재작성, 스크린샷 6장/언어(PBM-TC-26-162).
- packing-qr: 2026-11-27 /pack 재설계 반영, 스크린샷 12장(PPL-…-0106, 박스 53개). Bottom-up 절: 0) 사무실 준비 → 1) PBM 출력물 바코드 → 2) 작업자 화면.
- qr-lookup: QR 종류 표(Item QR / 박스 / 팔레트(Taicang) / 팔레트(구미) + 로그인 필요 여부).

## 결정 이력

- 2026-10-13 — QR은 완제품 단위 유지(부품별 라벨 없음), 중국어 품명 라벨·포장 시 수량 입력을 우선 — 라벨 수가 관리 불가.
- 2026-10-15 — 기존 흐름을 바꾸지 않고 Bottom-up 모드 추가, 포장 문서별 모드 지정, 바코드는 짧은 고유번호, 라벨 사진 보류 — Taicang은 사전 계획대로 포장할 수 없음.
- 2026-11-09 — Taicang 새 포장 문서는 기본 Bottom-up, Top-down 행 삭제 비활성화(Assign Pallet → Unassigned) — 행 삭제가 전체 수량을 지움.
- 2026-11-26 — /pack 재설계(Close/Reopen 제거, 인쇄 = 봉인, 카메라 기본 꺼짐), 태블릿 ± 버튼 수정(5852d6e7) — 현장 사용성.
- 2026-11-26 — Item QR Remark `<br>`·Zone `[object Object]` 수정(d176754e, 2026-12-03 커밋) — 실제 인쇄 화면과 맞춤.
- 2026-11-27 — Check Qty vs Billing whitelist 복구(47b564d6) — 403과 권한 구멍.
- 2026-12-03 — 삭제 이력 조사(보드 #47) 진행 안 함, 개선 4건(보드 #4) 보류 — 사용자 결정.
- 2026-12-09 — 수량 점검 헤더 판정에 `detail_bom_items` 포함(fd429347) — 70FGS leaf가 Missing으로 잘못 표시.
- 2026-12-10 — 프린터 결정 기준을 Packing QR.company로(71f1e3be) — K.K. 프로젝트에서 "Multiple printers available".
- 2026-12-10 — 팔레트 QR 토큰 보존(d3821c86), 태블릿 체크박스(e1cee106), Scan pallet 버튼(37426b83), Scan Add가 박스 라벨 수용(605f9dda) — 0106 현장 문제.
- 2026-12-10 — CHKK는 /pack 보기 전용 + 수령 가이드 위키(556ee75e, 52bb4d08) — 수령 측이 공장 박스를 바꿀 수 있었음.
- 2026-12-10 — 포장 리스트 사이즈 열 줄바꿈 허용(890741c6), 스캔 비ASCII 경고(4a4fea2e) — 열 겹침, 중국어 IME.

## 미결 사항

- [ ] 2026-12-10 — Taicang 태블릿 스캔건 한자 깨짐: 기기 IME 영어 전환 확인 — Waiting on Others (보드 #116)
- [ ] 2026-12-03 — 보류 4건: PBM 재승인 없이 QR 라벨 다시 만들기 버튼, `_detail_print_maps` 역조회 수정, print_group 없는 품목 5개, 중복 qr_token 58건 — On Hold (보드 #4)
- [ ] 2026-12-10 — Honeywell 스캐너 QR 메모장 시험, 태블릿 체크박스 실기기 확인 — 현장 확인 대기
- [ ] 2026-12-10 — 0106 팔레트 1 라벨 `#CUB-01`·크기 `910*1370*3300`이 삭제·재생성으로 유실 — 현장 재입력
- [ ] 2026-12 — 카메라 기본 꺼짐이 공장에 맞는지, 박스 #32 `LH x2` 수기 수정 — 현장 피드백 대기(확인 필요)
- [ ] 2026-12-10 — CHKK 계정 1개가 한 번도 로그인하지 않음 — 안내 필요(확인 필요)
- [ ] 2026-11-09 — `PPL-…-0101` 마무리 방식(Top-down 복귀 vs 즉시 전환), Taicang 운영 규칙 4개 — Taicang 결정(현재 상태 확인 필요)
- [ ] 2026-10-15 — Item Name (Chinese) 입력, 전체 품목 바코드 발급 여부, 긴 문장형 Taicang Item 코드 정비 — Taicang 요청 상태
- [ ] 2026-12-14 — Split Qty 규칙, Zebra 인쇄 기초 설계(2026-11-05 ~ 11-29) 세부 미확인 — 확인 필요
- [ ] 2026-12-14 — 스냅샷 구조(Packing List Pallet vs PPL items + `pallet_no`, `/packing_item`, `/scan`)가 운영에서 아직 쓰이는지 — 확인 필요

## 관련 페이지

- [Project Billing Master (PBM)](#pbm) — Item QR·포장의 원본 행, Sub Item 필드 변경 약속
- [Clestra Sales Order](#sales-order) · [Project](#project) — Zone, 프로젝트 번호(PPL 이름)
- [Item](#item) — `item_name_cn`, `print_group`, `product_keyword`
- [계정·권한·HR](#permissions) — Custom DocPerm, Company User Permission
- [서버·배포 운영](#server-ops) · [멀티 세션 운영 규칙](#session-protocol) · [기존 eClestra 위키](#wiki-existing)

## 출처

- 세션 "QR" — 2026-11-30 ~ 2026-12-14 원문(2026-11-05 ~ 11-30 오전은 압축 요약만)
- 세션 "Wiki" — 2026-08-07, 2026-11-26 ~ 12-14(item-qr, packing-qr 위키, Item QR 버그 수정)
- 세션 "Project & Project Group" — 2026-11-12 ~ 11-27 요약(Check Qty vs Billing whitelist 수정)
- 세션 "Formula Library" — 2026-12-09 피어 공지(packing_qr.py 반영)
- 저장소 스냅샷 `clestra_app`(QR Item Lookup, Project Packing List doctype, www 라우트, `qr_code_api`)
- 아티팩트 "Reply to Freddy — QR Label feedback" — https://claude.ai/artifact/MbPjPgK4NS4g4SYFFTnEic (2026-10-13)
- 아티팩트 "Reply to Freddy — bottom-up packing implemented" — https://claude.ai/artifact/SPDKUDSyZEXbFhp5grL87y (2026-10-15)
- 아티팩트 "Taicang Packing Reply" — https://claude.ai/artifact/4GYjHzhSqMX4TPsGqEpSsd (2026-11-09)
- 아티팩트 "이번 주 세션 보드별 정하실 주제" — https://claude.ai/artifact/EfQY1qHnYkkKyPp1PYMMnd (2026-12-14)
