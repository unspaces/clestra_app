---
name: doctype-item-qr
description: Item QR. PBM 승인 시 자동 생성되는 생산팀용 품목 QR 라벨 생성·인쇄 문서(PBM당 1문서); Zebra 라벨 인쇄와 QR 스캔 조회 페이지의 기준
aliases: ["Item QR", "item_qr", "아이템 QR", "item-qr", "QR Item Lookup"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Item QR`은 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙(JSON autoname) `expression:"QRL-" + str(doc.pbm)`, title_field `pbm` [source: repo-doctypes | as-of: 2026-12-14]
- JSON autoname은 `expression:` 형식으로 `QRL-{PBM}` 이름을 뜻하지만, 실제 문서 이름은 g5gsgrfa7s 같은 무작위 이름이라는 2026-11-26 기록(아래 생성 규칙 절)과 다르다 — 그 기록 시점에는 JSON 값대로 이름이 정해지지 않았다; `expression:` 접두사가 Frappe 코어에서 지원되지 않아 hash로 폴백된 사례는 [[doctype-vp-management]]에 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 9개: tablet_ui(HTML), pbm_style_ui(HTML), pbm(필수) → [[doctype-project-billing-master]], project → [[doctype-project]], is_active, generated_on, generated_by → [[doctype-user]], deactivated_on, items(Table) [source: repo-doctypes | as-of: 2026-12-14]
- Table `items` → [[doctype-qr-item-detail]] (자식 표 24개 필드: print_no, group_label, qr_token(필수), pbm_child_name, item_code → [[doctype-item]], 품목·구역·색·치수·수량, 위치·도면 참조·층·그리드, 조립 순서·그룹·메모, qr_image, 인쇄 수·최근 인쇄, auto_position_data) [source: repo-doctypes | as-of: 2026-12-14]

## 생성 규칙
- Item QR은 [[doctype-project-billing-master]] 1건당 1문서이며 생산팀이 품목 QR 라벨을 생성·인쇄하는 데 쓴다. [source: session-wiki | as-of: 2026-11-27]
- PBM Submit → Approve(Approved) 시 자동 생성된다: PBM `on_update_after_submit`가 `ensure_all_item_qr_codes`를 백그라운드로 실행하므로 수동 생성 없이 바로 인쇄할 수 있다. [source: session-wiki | as-of: 2026-11-27]
- 대상 범위: Gumi는 Door Cover + `qr_print_include`가 켜진 Sub Item, Taicang은 전 섹션이다([[gumi-factory]], [[taicang-factory]]). [source: session-wiki | as-of: 2026-11-27]
- 처음 위키에는 문서 이름이 `QRL-{PBM}`이라고 썼으나 틀린 설명이었다(~2026-11-26까지); 실제 이름은 g5gsgrfa7s 같은 무작위 이름이다. [source: session-wiki-old | as-of: 2026-11-26]
- [[doctype-packing-qr]]에서 품목을 불러올 때 Item QR이 없으면 자동 보강한다. [source: session-wiki-old | as-of: 2026-11-26]

## 화면·인쇄
- 탭: Print(태블릿 카드), Print (PBM Style), Details; 라벨 인쇄(Print All/Selected, 행별 인쇄), 수동 QR 생성·Split·Relink, 스캔 시 `/qr_item` 조회 페이지. [source: session-wiki | as-of: 2026-11-27]
- Print(태블릿 카드) 탭은 2026-08부터 숨겨져 있고 실제로 쓰는 탭은 Print (PBM Style)이다. [source: session-wiki-old | as-of: 2026-11-26]
- Print (PBM Style) 절차: 행 선택 → 매수 −/+ → Leaf 라벨 → 선택 인쇄; 하단 선택 바, Split Qty 창, 라벨 미리보기가 있다. [source: session-wiki-old | as-of: 2026-11-26]
- Split은 Sub Item만 된다. [source: session-wiki-old | as-of: 2026-11-26]
- QR을 찍으면 모바일 조회 페이지(`www/qr_item.html`)가 뜬다. [source: session-wiki-old | as-of: 2026-11-26]
- 라벨 정확 규격(mm)은 `Label Print Settings`([[doctype-label-print-settings]])를 따른다고 위키에 썼다. [source: session-wiki | as-of: 2026-11-27]
- 데스크 화면 문구는 사용자 회사 국가에 따라 한글/영문으로 갈린다. [source: session-wiki-old | as-of: 2026-11-26]

## 조회 페이지(QR 세션, 2026-12-10)
- Item QR을 찍으면 열리는 `/qr_item` 조회 페이지는 로그인 없이(guest) 열리고 브라우저 언어로 보인다. [source: session-qr | as-of: 2026-12-10]
- 구미식 Top-down 팔레트 QR(`/pallet`)도 `api.pallet_lookup`(allow_guest)로 로그인 없이 열리지만, Taicang Bottom-up 팔레트는 /pack([[pack-page]])으로 넘어가 로그인이 필요하다. [source: session-qr | as-of: 2026-12-10]

## hooks.py 연결 (repo-hooks, main 5e52238b)
- hooks.py `doctype_css`로 Item QR 폼에 `public/css/item_qr.css`가 붙는다 [source: repo-hooks | as-of: 2026-12-14]
- patches.txt에 Item 쪽 QR 인쇄 예외 패치 `add_item_qr_print_exception`이 등록돼 있다 [source: repo-hooks | as-of: 2026-12-14]

## 변경 이력 (repo-git-log-part1)
- 2026-03-11 QR Code API(qr_code_api)와 QR Item Detail 자식 표(qr_item_detail)가 PBM·SO 업데이트와 함께 들어갔다 [source: repo-git-log-part1 | as-of: 2026-03-11]
- 2026-07-09 `1b77bdd0` QR Item Lookup을 Item QR로 rename했다(DB rename_doc, 6/146/146건 검증); 생산팀용 아이템 QR 스티커 문서이며 생산지원팀용은 [[doctype-packing-qr]] [source: repo-git-log-part1 | as-of: 2026-07-09]
- 2026-07-09 태블릿 인쇄 탭(Galaxy Tab S8+ 터치 UI): Print 탭을 기본 랜딩으로 했다(~2026-08까지, 이후 Print 탭은 숨김), 기존 필드는 Details 탭으로; 카드 그리드(QR 썸네일·코드·zone/size/qty·인쇄횟수), 탭 선택, 매수 스테퍼(1~99), 전체/선택 인쇄, zone 칩 필터·검색, PBM PDF 확인(Clestra PBM/EN), 하단 고정 선택 인쇄 바, 터치 타깃 48px 이상 [source: repo-git-log-part1 | as-of: 2026-07-09]
- 2026-07-09 Zebra ZT230 실인쇄 연결: `zebra_print.py`가 90x60mm ZPL(^BQ QR = 토큰 URL)을 만들어 [[clestra-server]] 릴레이로 POST(토큰 인증)한다; 태블릿 전체/선택 인쇄 = Zebra(확인 다이얼로그+매수), PC 버튼 = 기존 브라우저 인쇄([[packing-and-qr-labels]]) [source: repo-git-log-part1 | as-of: 2026-07-09]
- 2026-07-09 릴레이 URL·프린터 주소·인쇄 토큰은 처음 site_config에 두었고 "구미 이전 시 printer_ip만 변경"하는 구조였다; 같은 날 [[doctype-label-print-settings]]로 UI 설정화했다 [source: repo-git-log-part1 | as-of: 2026-07-09]
- 2026-07-10 태블릿 카드 v2: `get_tablet_data` API가 PBM 인쇄 포맷 순번을 이식(Door = hw_spec 그룹마다 리셋 + Leaf 세트, Sub = product_type·print_group마다 리셋)하고 Item 이미지·QR 토큰을 조인; Door(세트)/Panel/Sub(그룹) 섹션, 존별 개별 카드 = QR 인쇄 단위; 매핑이 없으면 'Generate Billing 실행' 안내 [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-10 인쇄 대상 플래그 qr_printable: Door/Leaf=1, Panel=0, Sub=Item.qr_print_include; 제외 카드는 음영·선택/스테퍼 차단, 전체 인쇄는 인쇄 가능 카드만 [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-10 QR 미생성 카드에 'QR 생성' 버튼(generate_qr_for_rows → ensure_item_qr_codes 재사용) [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-10 카드 레이아웃 v3~v7: 섹션 순서 Panel→Door→Sub, Door 카드는 product_keyword·handle_direct, Leaf에는 유리두께 (aT+bT), 40·50대 가독성용 글자 확대, 인쇄횟수 배지 제거(print_count 기록은 유지), 섹션 헤더 스틸블루(Panel #64748b / Door #1e3a5f / Sub #2d5b8e), 우측 컬럼 170px 고정 [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-10 Door 카드에 'Leaf 라벨' 체크: 체크한 경우에만 Leaf 라벨을 같이 인쇄한다(전체 인쇄도 Leaf 제외) [source: repo-git-log-part1 | as-of: 2026-07-10]
- 2026-07-14 QR Item Detail에 print_no/group_label 추가(get_tablet_data가 자동 동기화), qr_token은 리스트뷰에서 제외; items 헤더 Zone·PBM No·Section·Group·Item Name·Size·Qty·Color [source: repo-git-log-part1 | as-of: 2026-07-14]
- 2026-07-14 `preview_label`: 실제 인쇄 ZPL로 라벨 미리보기를 보여 준다; `relink_orphan_qr`로 끊긴 QR 139건을 복구했다(item_code+zone+size 재연결, 토큰 유지) [source: repo-git-log-part1 | as-of: 2026-07-14]
- 2026-07-16 'Print (PBM Style)' 탭 추가: PBM 인쇄물과 같은 No·Image·Description·Size·Qty·Color·Remark 흑백 표, Door/Panel/Sub 그룹과 인쇄 순번, 우측 매수 스테퍼·인쇄 버튼; 카드 탭과 데이터(frm._tqr_data)·선택·존필터 상태를 공유 [source: repo-git-log-part1 | as-of: 2026-07-16]
- 2026-07-16 PBM Style 그룹 라벨: Door = 'Door: {hw_spec_code}', Sub = 'Sub Item: {product_type} - {print_group}'; Door 행 Description은 product_keyword만; 행 탭 = 선택, No 탭 = 라벨 미리보기, Image 탭 = 확대; 사이즈는 W:.. CH:.. / (LW·LH 또는 PW·PH) 2행 [source: repo-git-log-part1 | as-of: 2026-07-16]

## 버그 수정 이력
- Remark에 `<br>`가 글자 그대로 보이고 Zebra 라벨에도 그대로 인쇄되던 문제(예: `U.C 10<br>K: 2*DV…`)를 2026-11-26 고쳤다: 화면은 줄바꿈, 라벨은 ` / `로 나온다(`item_qr.js`, `zebra_print.py`, bench restart). [source: session-wiki-old | as-of: 2026-11-26] [source: repo-git-log-part2 | as-of: 2026-12-03]
- QR 스캔 페이지의 Zone 수량이 `[object Object]`로 나오던 문제를 숫자로 나오게 고쳤다(`www/qr_item.html`). [source: session-wiki-old | as-of: 2026-11-26] [source: repo-git-log-part2 | as-of: 2026-12-03]
- 위 세 파일은 운영에 반영된 채 커밋되지 않은 상태였고(~2026-12-03까지), [[session-qr]]에 알려 겹침 없음 답을 받았다. [source: session-wiki-old | as-of: 2026-11-26]
- 세 파일(`item_qr.js`, `zebra_print.py`, `qr_item.html`)은 2026-12-03 00:21 UTC 주인인 frappe-bench-f6 세션(tmux `wiki`)이 커밋 `d176754e`로 커밋했다. [source: session-qr | as-of: 2026-12-03]
- 커밋은 세션 보드 주제 1에 남긴 Administrator 댓글 "커밋"에 따른 것이고 그때는 push하지 않았으나, 같은 날 05:03 UTC 확인 때 `d176754e`는 이미 원격 `origin/zone-child-table-migration`에 올라가 있었다. [source: session-wiki | as-of: 2026-12-03]
