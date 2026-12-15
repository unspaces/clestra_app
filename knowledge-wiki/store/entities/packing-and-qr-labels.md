---
name: packing-and-qr-labels
description: 포장·QR·라벨(Zebra) 업무 흐름 — 완제품 단위 품목 QR, 구미 Top-down·Taicang Bottom-up 두 포장 모드, Zebra 라벨 인쇄와 관련 DocType·화면을 묶는 프로세스 노드
aliases: ["포장", "Packing", "포장·QR·라벨", "Zebra 라벨", "Bottom-up 포장", "상향식 포장", "Top-down 포장"]
metadata:
  type: process
---
## Current picture
- 구성: 포장 명세서 [[doctype-packing-qr]](PPL-), 상자 [[doctype-packing-package]], 품목 라벨 [[doctype-qr-label]], [[doctype-print-group]], [[doctype-item-qr]], [[doctype-label-printer]]; 작업자 화면 [[pack-page]], 담당 세션 [[session-qr]] [source: session-qr | as-of: 2026-12-10]
- QR은 완제품 단위(door unit, door leaf, panel, 각 sub-item line)로 만들고 프로파일·브래킷·나사 같은 소형 부품에는 찍지 않는다 [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 포장 모드는 문서마다 하나: [[gumi-factory]]는 billing master에서 미리 계획하는 Top-down, [[taicang-factory]]는 품목 바코드 → 패키지 → 팔레트의 Bottom-up(2026-10-15부터) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 대체된 결정: Freddy의 3단계 모델을 채택하지 않기로 한 2026-10-13 답장은 2026-10-15 Taicang용 Bottom-up 모드 추가로 바뀌었다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- Taicang 새 Packing QR은 2026-11-09부터 Bottom-up으로 시딩된다; 그 전에는 기본값 Top-down 때문에 상향식 포장이 한 번도 켜지지 않았다 [source: repo-git-log-part2 | as-of: 2026-11-09]
- 12-10 기준 상자를 팔레트에 싣는 경로는 데스크 Scan Add(폰 카메라)와 /pack(손 스캐너) 두 가지다 [source: session-qr | as-of: 2026-12-10]
- 포장이 끝나면 Packing QR의 Quantity check가 PBM 청구 수량과 상자 수량을 품목 코드별로 비교한다 [source: session-qr | as-of: 2026-12-09]
- 팔레트 라벨은 12-10부터 Packing QR company의 Label Printer로 나간다 [source: session-qr | as-of: 2026-12-10]
- 라벨 하드웨어: Zebra ZT230, ZPL, 기본 90x60mm @203dpi, 한글은 NanumGothic TTF [source: repo-git-log-part1 | as-of: 2026-07-10]
- 라벨에 사진은 넣지 않는다(2026-10-15 결정; 사진은 스캔 페이지에서 본다) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 현장 화면 문구는 사용자 회사의 country로 갈린다: 구미(Korea) 사용자는 한글, 그 외 공장은 영어 [source: repo-git-log-part2 | as-of: 2026-11-05]
- 태블릿: 12-10 `e1cee106`로 모든 그리드 끌기 허용 오차를 8px로 올렸고, 실제 태블릿 확인은 남아 있다 [source: session-qr | as-of: 2026-12-10]
- PBM 세션과의 약속: PBM Sub Item 필드 변경·reload_doc 전에 QR 세션에 미리 알린다(/pack과 라벨이 `qty`, `qty_prefix`, `source_row_name`을 읽는다) [source: session-pbm | as-of: 2026-11-30]
- 다른 절: 구성 요소, QR 단위·현장 포장 흐름, 포장 모드 2가지, Bottom-up(Taicang) 포장 흐름, 라벨 내용·가독성, 태블릿 사용성, hooks.py 연결, 변경 이력(팀별 문서와 Zebra 라벨·QR 스캔 페이지·part2), PBM 세션과의 약속 [source: session-qr | as-of: 2026-12-10]

## 구성 요소(2026-12 기준, QR 세션)
- 포장·QR 영역 doctype: [[doctype-packing-qr]](포장 명세서, PPL-), [[doctype-packing-package]](상자), [[doctype-qr-label]], [[doctype-print-group]], [[doctype-item-qr]], [[doctype-label-printer]]; 작업자 화면은 [[pack-page]]이고 담당 세션은 [[session-qr]]이다. [source: session-qr | as-of: 2026-12-10]
- 라벨 인쇄 코드는 `clestra_manufacturing/zebra_print.py`, Item QR 화면·인쇄는 `item_qr.js`·`qr_item.html`이다. [source: session-qr | as-of: 2026-12-03]
- 라벨 Size 칸 계산 `packing_size.py`의 `compute_detail_spec(...)` 우선순위: item detail_spec → 나사(screw) → LW*LH → W*CH → PW*PH → 단일 값 → size 문자열의 첫 숫자(`_NUM_RE = [\d.]+`). [source: session-qr | as-of: 2026-12-09]
- 폭·높이 값이 없는 행은 size 문자열의 첫 숫자를 라벨 Size로 쓴다. 그래서 OW·OH가 함께 있는 행은 라벨 Size에 첫 숫자인 OW만 나온다. [source: session-qr | as-of: 2026-12-03]

## QR 단위·현장 포장 흐름 (Freddy 피드백 답장, 2026-10)
- QR은 완제품 단위(door unit, door leaf, panel, 각 sub-item line)로 생성하고, 원자재 프로파일·브래킷·나사 같은 소형 부품에는 QR을 찍지 않는다(라벨 수 관리 불가 때문). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- [[freddy]]가 제안한 3단계 모델(부품 바코드 → 패키지 → 팔레트)은 채택하지 않고, 완제품 단위 QR + 팔레트 스캔 + 포장 시 수량 입력 흐름으로 현장 요구를 해결하기로 했었다(~2026-10-15까지). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 2026-10-15부터 [[taicang-factory]]에는 Freddy가 설명한 bottom-up 흐름(품목 바코드 → 패키지 → 팔레트)이 기존 흐름과 별개인 두 번째 모드로 구현됐고([[artifact-freddy-bottom-up-packing]]), [[gumi-factory]]는 기존 계획형 흐름을 그대로 쓴다(아래 "포장 모드 2가지" 절) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 2026-10-13 시점 시스템은 작업자가 품목 QR을 스캔해 팔레트에 배정할 수 있다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 계획: 스캔·포장 시 수량 입력 추가 — 품목 스캔 후 이 팔레트에 넣는 개수를 입력하고, 남은 수량은 다음 팔레트에 쓸 수 있게 남긴다(~2026-10-15까지 계획이었다). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 2026-10-15 완료 보고: Taicang bottom-up 흐름에서 품목 바코드를 스캔할 때마다 이 패키지에 넣을 개수를 묻고(직접 입력 또는 반복 스캔) 남은 수량은 다음 패키지에 남는다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- Packing QR에서 품목을 수동 추가·스캔할 수 있으나, QR 생성에는 품목이 [[doctype-item]] 마스터에 있어야 한다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 반복 품목은 Item에 한 번 등록하고, 일회성 품목용 가벼운 수동 옵션은 수요가 잦으면 검토한다(2026-10-13 미결이었다, ~2026-10-15까지). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 2026-10-15부터 Taicang 흐름에서는 billing master에 없는 특수·일회성 품목도 거부하지 않고 작업자 확인 후 포장하며 마지막에 extra item으로 따로 보고한다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- PBM([[doctype-project-billing-master]]) 승인 후 잠기며, 변경이 필요하면 PBM을 Amend → 새 revision → QR 라벨 재생성 순으로 처리한다(따로 다시 만들 것 없음). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 표준 흐름: PBM 제출·승인 → 라벨 준비 → 인쇄·부착; 10월 26일 시작 일본 주문에 이 흐름을 그대로 쓰도록 안내했다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]

## 포장 모드 2가지: Top-down(구미)·Bottom-up(Taicang) (2026-10-15~)
- 기존(top-down) 흐름은 [[gumi-factory]]와 함께 설계했으며 billing master에서 미리 포장을 계획하고 완제품 단위를 한 단위로 포장한다; 포장 문서마다 Packing Mode를 하나로 정한다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- Bottom-up 바코드: billing master 출력물의 모든 품목 행(door, door leaf, panel, 각 sub-item line)에 품목당 한 번 발급되는 짧은 고유 번호 바코드가 찍히며, 프로젝트·문서와 무관해 미리 인쇄해 선반·통에 붙일 수 있다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- Bottom-up 작업: 폰에서 패키지 생성·자유 이름 → 품목 바코드 스캔마다 수량 입력(남은 수량 유지) → 패키지 닫기 시 QR 라벨(패키지 번호, 이름, 내용·수량, 가능하면 중국어 품명) 자동 생성 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 패키지 QR 재스캔으로 내용을 고치면 라벨 버전이 올라가고(옛 라벨 식별), 같은 내용 재인쇄는 버전을 유지한다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 출하 전 수량 대조 버튼은 부족 포장, 초과 포장, billing 밖 extra item, 팔레트 미적재 패키지를 경고만 하고 막지 않는다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 2026-11-09부터 top-down 문서에서 행 삭제를 막았다(행 삭제가 그 자재의 전체 수량을 지웠기 때문); 팔레트에서 빼려면 Assign Pallet → "— Unassigned —"를 쓴다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- Bottom-up에서는 패키지가 별도 레코드라 품목 제거 = 수량 0이고, 작업자 화면은 스캔마다 즉시 서버에 보내 같은 상자에 두 사람이 스캔해도 수량이 합산된다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 동시 편집 규칙: 두 사람이 같은 데스크 문서를 열고 새로고침 없이 저장하면 나중 저장이 덮어쓰며(SAP·Odoo와 같음), 같은 상자의 같은 행 수량을 두 사람이 고치면 나중 사람이 경고 없이 이긴다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- Bottom-up 사무실 준비: Packing Mode를 Bottom-up으로 설정하고 Pallet을 먼저 만든다; Top-down으로 되돌리면 Check Qty vs Billing이 top-down 기준으로 맞게 동작한다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]

## Bottom-up(Taicang) 포장 흐름 (2026-12 기준)
- [[taicang-factory]]는 포장할 때 바코드를 찍어 상자([[doctype-packing-package]])를 만들고, 상자를 팔레트에 싣는 Bottom-up 방식을 쓴다. 이때 Packing QR Items 표 품목에는 pallet_no가 배정되지 않는다. [source: session-qr | as-of: 2026-12-10]
- 상자를 팔레트에 싣는 방법: 휴대폰 카메라로 데스크 Packing QR의 Scan Add에서 팔레트를 고르고 상자 라벨을 찍거나, 손 스캐너로 [[pack-page]]에서 Scan pallet → 팔레트 QR → 상자 라벨 순으로 찍는다(12-10부터). [source: session-qr | as-of: 2026-12-10]
- 포장이 끝나면 Packing QR의 Quantity check가 PBM 청구 수량과 상자에 담긴 수량을 품목 코드별로 비교해 부족·초과를 보여 준다. [source: session-qr | as-of: 2026-12-09]
- 팔레트 라벨은 Packing QR Pallets 표에서 팔레트를 골라 Print를 누르면 Packing QR company의 Label Printer로 나간다(12-10부터, [[doctype-label-printer]]). [source: session-qr | as-of: 2026-12-10]

## 라벨 내용·가독성
- 라벨 이름은 제품명에 type / floor 정보를 붙인 것이다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 라벨에 중국어 품명 인쇄 가능: [[taicang-factory]] 프린터가 중국어 글꼴을 지원하고, Item의 "Item Name (Chinese)" 필드 값이 라벨에 찍힌다(현장 팀이 값을 채워야 함). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 라벨에 프로파일 이미지 추가는 감열 라벨 해상도 한계로 효과를 시험해 보기로 했고, 스캔 페이지는 품목 이미지를 보여 준다(~2026-10-15까지 시험 예정이었다). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 2026-10-15 결정: 라벨 사진은 당분간 넣지 않는다(203 dpi 감열 라벨에서 회색 덩어리로 나오고 내용 목록 공간을 차지함); 라벨에는 내용 목록을 두고 사진은 스캔 페이지에서 본다 — Taicang이 라벨을 써 본 뒤 원하면 다시 검토 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 2026-10-13 우선순위: (a) 라벨 중국어 품명, (b) 포장 시 수량 입력. [source: artifact-freddy-qr-label | as-of: 2026-10-13]

## 태블릿 사용성
- 포장 화면 ± 버튼 태블릿 수정은 v26.11.26j(커밋 `5852d6e7`)로 반영됐고 12-03 Freddy가 확인했다. [source: session-qr | as-of: 2026-12-03]
- Frappe 그리드의 행 체크박스 칸(`.row-check`)은 행 끌기 손잡이(Sortable `.sortable-handle`, sortablejs 1.15.0)이기도 해서, 기본 `fallbackTolerance` 0에서는 탭 중 1~2px만 움직여도 끌기가 시작돼 체크가 무시됐다(~2026-12-10까지). [source: session-qr | as-of: 2026-12-10]
- 12-10 커밋 `e1cee106`부터 `public/js/grid_touch_check_v4.js`가 `grid-make-sortable` 이벤트에서 모든 그리드의 `fallbackTolerance`를 8px로 설정해, [[eclestra]] 모든 표에서 손가락 떨림을 끌기로 보지 않는다. 행 끌어 순서 바꾸기는 그대로 된다. [source: session-qr | as-of: 2026-12-10]
- 같은 파일은 체크박스 탭 영역을 칸 전체(14x14 → 64x54)로 넓힌다(hooks.py `app_include_js` 주석). [source: session-qr | as-of: 2026-12-10]
- 실제 태블릿에서의 확인은 12-10 기준 남아 있다(터치 에뮬레이션으로만 확인). [source: session-qr | as-of: 2026-12-10]

## hooks.py 연결 (2026-12-14 main 5e52238b 기준)
- `jinja.methods`의 `barcode_print.item_barcode_svg`·`item_barcode_value`는 아이템 Code128 바코드(SVG data URI)를 PBM 인쇄물 'Code' 칸에 넣어 현장 스캔 포장에 쓴다 [source: repo-hooks | as-of: 2026-12-14]
- `doctype_css`로 Item QR 화면에 `public/css/item_qr.css`를 붙인다 [source: repo-hooks | as-of: 2026-12-14]
- patches.txt의 포장·라벨 관련 패치: `add_item_qr_print_exception`, `seed_label_printers` [source: repo-hooks | as-of: 2026-12-14]

## 변경 이력: 팀별 문서와 Zebra 라벨 (repo-git-log-part1)
- 2026-07-09 팀별 대칭 명명: 생산팀 = [[doctype-item-qr]](아이템 QR 스티커, 구 QR Item Lookup), 생산지원팀 = [[doctype-packing-qr]](패킹리스트+팔레트 QR, 구 Project Packing List) [source: repo-git-log-part1 | as-of: 2026-07-09]
- 2026-07-09 Zebra ZT230 라벨 프린터 실인쇄를 연결했다: eClestra가 ZPL을 만들어 [[clestra-server]] 릴레이에 토큰 인증으로 POST하면 릴레이가 프린터로 보낸다 [source: repo-git-log-part1 | as-of: 2026-07-09]
- 라벨 기본 규격은 90x60mm @203dpi이며, 이전 브라우저 인쇄의 40x40mm 하드코딩은 2026-07-09 제거돼 PC 인쇄도 같은 규격을 쓴다([[doctype-label-print-settings]]) [source: repo-git-log-part1 | as-of: 2026-07-09]
- 2026-07-10 ZPL 라벨 양식을 Door/Sub로 분리: Door 라벨 = product_keyword / Leaf 키워드 / door_set_type·handle_direct / size / QTY / remark / QR; Sub 라벨 = [print_group] / item_name / image_caption / size·color / QTY / remark / QR(이미지 없음) [source: repo-git-log-part1 | as-of: 2026-07-10]
- print_group이 detail 행에 없으면 Item 마스터 값으로 폴백하고, Leaf 키워드는 parent_row_no로 조인한다 [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-10 ZPL v3: Door/Leaf 라벨이 서로의 키워드·유리를 상호 표기하고 푸터는 project_name + PBM 번호; ZT230에 NanumGothic(OFL) 폰트를 올려 ^A@ TTF 렌더로 한글을 인쇄한다(ASCII 폴딩 해제) [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-10 ZPL v4: 제목 2줄은 전체 폭, QR 좌측에 ^GB 격자 표(Door: W·CH·Leaf 치수·Handle·Qty·Remark / Leaf: Leaf W·Leaf H·Handle·Qty·Remark); 제목 좌측에 검정바탕 흰숫자 No(인쇄 포맷 순번) [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-14 ZPL TTF 폰트 width=0으로 바꿔 글자가 가로로 늘어나던 문제(미리보기·실인쇄 공통)를 고쳤다 [source: repo-git-log-part1 | as-of: 2026-07-14]
- 실데이터 드라이런 예: Door 'MP(C42)+L:83t GOALF+Single RH', Sub 'KLP30' [source: repo-git-log-part1 | as-of: 2026-07-10]

## 변경 이력: QR 스캔 페이지 (www/qr_item.html, repo-git-log-part1)
- 2026-07-10 스캔 페이지 개편: 로고(/files/logo-clestra.png)를 헤더 밖 흰 바로 분리, 헤더는 스틸 블루 그라데이션, 프로젝트명 대형 + 문서번호·Order No(mpr-job-contract-sub-serial-rev, 라벨 텍스트 없이 값만) [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-10 Zone&Location 섹션을 Item Information 위로, 키워드 최상단, Handle은 우측 컬럼, size 텍스트 대신 치수 칩 2행(W·CH / LW·LH), 섹션배지·BOM·조립 섹션 indent_level 표시 제거 [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-10 현장 가독성을 위해 폰트를 2배로 키웠다가 1.5배, 최종 약 1.3배로 낮췄다 [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-10 브라우저 언어(Accept-Language)를 자동 감지해 표시 언어를 고른다(qr_item.py) [source: repo-git-log-part1 | as-of: 2026-07-10]

## 변경 이력 (repo-git-log-part2)
- 033e8bf5: QR 서브시스템을 공유 원시객체 [[doctype-qr-label]](토큰=문서명)로 재구축하고 Taicang 공장용 상향식(bottom-up) 포장 계층(바코드→Package→Pallet)을 추가했다 [source: repo-git-log-part2 | as-of: 2026-10-19]
- 033e8bf5: QR Label / QR Label Bundle([[doctype-qr-label-bundle]]) 신규 doctype, 입도=인쇄단위(cover 행); `qr_label_api`(ensure_qr_labels/ensure_all_qr_labels/save_label_bundles)는 cover 행에 토큰이 이미 있으면 재사용한다 — 배포된 인쇄물 바코드가 무효화되지 않도록; 소비처(qr_code_api, zebra_print, packing_qr, item_qr.js, qr_item.html) 재배선 [source: repo-git-log-part2 | as-of: 2026-10-19]
- 033e8bf5: Packing QR에 `packing_mode`(Top-down 기본 / Bottom-up) 추가 [source: repo-git-log-part2 | as-of: 2026-10-19]
- ddb2d102: 현장 화면 문구를 사용자 회사의 country로 분기한다(`clestra.t(en, ko)` / `clestra.is_korea()`, boot_session이 User.company → Company.country로 `bootinfo["clestra_is_korea"]` 노출) — 구미(Korea) 사용자에게만 한글, 그 외 공장(Taicang 등)엔 영어; QR 문구 영문화 [source: repo-git-log-part2 | as-of: 2026-11-05]
- ddb2d102 이유: `__()` 번역으로는 못 가른다 — 소스가 한글이면 번역 없는 언어가 한글로 폴백하고, 영어로 바꾸면 language=en-US인 구미 사용자 26명에게 한글이 안 나온다 [source: repo-git-log-part2 | as-of: 2026-11-05]
- c9cd4dae: Taicang 신규 Packing QR 문서를 Bottom-up으로 시딩하고 자재 행 삭제를 막았다 — [[freddy]](Taicang) 2026-11 피드백 확인 결과 상향식 포장은 구현돼 있었으나 한 번도 켜진 적이 없었다(Taicang Packing QR 2건 전부 Top-down, Packing Package 0건, Item Barcode 1,561건 발급 완료) [source: repo-git-log-part2 | as-of: 2026-11-09]
- c9cd4dae 원인: packing_mode 기본값(Top-down, 구미 기준)을 Taicang도 그대로 물고 생성돼 데스크의 'Open Packing App' 버튼(Bottom-up 조건)이 뜨지 않았고 작업자가 /pack([[pack-page]])에 닿을 길이 없어 바코드가 포장에 쓰이지 않았다 [source: repo-git-log-part2 | as-of: 2026-11-09]
- ed88ec32: 취소된 PBM이 빌링 수량을 두 배로 만들던 문제 — PROJ-1V4-11941에서 PBM-TC-26-141 취소 → 150 재발행인데 Packing QR의 PBM 표에 둘 다 남아 빌링 집계가 정확히 두 배(778 = 389 × 2), /pack의 "billed N"으로 나가 현장이 실제로 두 배를 담았다; 공용 헬퍼 `_live_pbms()`(docstatus<2만)와 `get_pbm_list()` 취소본 제외 [source: repo-git-log-part2 | as-of: 2026-11-09]

## PBM 세션과의 약속
- QR 세션([[session-qr]])은 [[doctype-project-billing-master]] Sub Item의 필드 변경이나 reload_doc 전에 미리 알려 달라고 했다 — /pack과 라벨이 `qty`, `qty_prefix`, `source_row_name`을 읽으므로 행 이름도 유지돼야 한다 [source: session-pbm | as-of: 2026-11-30]
- 2026-12-09 QR 세션이 `packing_qr.py`(포장 QR 수량 확인에서 문짝 헤더 판정 수정)와 page `fabrication_project_match`([[fabrication-project-match]])를 웹 HUP로 반영한다고 통보했다 [source: session-pbm | as-of: 2026-12-09]
- 2026-11-30 시점 QR 세션(`zebra_print.py`, `item_qr.js`, `qr_item.html`)에 커밋되지 않은 변경이 있어 다른 세션의 재시작 때 함께 올라갈 수 있었다 [source: session-pbm | as-of: 2026-11-30]
