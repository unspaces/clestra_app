---
name: pack-page
description: eClestra 웹 페이지 /pack. Taicang 현장 작업자가 폰 카메라·손 스캐너로 바코드·QR을 찍어 상자(패키지)를 만들고 팔레트에 싣는 bottom-up 포장 화면으로, 현장 포장 데이터의 입구
aliases: ["/pack", "pack", "www/pack.html", "www/pack.py", "포장 화면", "pack 화면"]
metadata:
  type: module
---
## Current picture
- /pack은 `www/pack.html`·`www/pack.py`로 된 [[eclestra]] 웹 페이지이며 [[taicang-factory]] 포장 현장이 쓴다 [source: session-qr | as-of: 2026-12-10]
- 작업자는 데스크 화면을 열지 않고 /pack만 쓰며, 화면은 스캔마다 즉시 서버로 보내므로 두 사람이 같은 상자에 스캔하면 수량이 합산된다(같은 행 수량을 고치면 나중 사람이 이김) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 2026-11-26 재설계로 Close/Reopen 버튼이 없어졌고 라벨 인쇄가 곧 봉함(封包)이다; "New package → Scan item → 수량 → Close" 흐름은 ~2026-11-25까지였다 [source: session-wiki | as-of: 2026-11-27] [source: repo-git-log-part2 | as-of: 2026-11-25]
- 화면 언어: 중국어는 2026-11-09부터, 한국어는 2026-11-27 ko.csv 보강으로 완전, 일본어는 2026-12-10 17줄 보강(일부) [source: artifact-taicang-packing-reply | as-of: 2026-11-09] [source: session-wiki | as-of: 2026-11-27] [source: session-qr | as-of: 2026-12-10]
- 언어 결정 순서는 `?lang=` > 회사 country > User.language > en이다(Taicang/China 사용자 대부분이 en 계정이라 회사로 가름) [source: repo-git-log-part2 | as-of: 2026-11-09]
- 손 스캐너 입력은 `scanStream`이 60ms 미만 간격 키 입력을 묶어 120ms 멈추면 한 코드로 처리한다 [source: session-qr | as-of: 2026-12-10]
- 2026-12-10부터 "Scan pallet" 버튼과 팔레트 QR 자동 인식으로 손 스캐너로도 팔레트 적재를 할 수 있다(커밋 `37426b83`, [[alvin]] 요청) [source: session-qr | as-of: 2026-12-10]
- 2026-12-10부터 받는 쪽(CHKK, [[clestra-kk]])은 보기 전용이다: `package_api._check_write`가 그 Packing QR 쓰기 권한(Company 권한 포함)을 요구한다(커밋 `556ee75e`) [source: session-qr | as-of: 2026-12-10]
- Taicang 태블릿 중국어 입력기가 스캔 값을 깨뜨리는 문제는 웹에서 막을 수 없어, ASCII 밖 글자가 섞이면 영문 입력기로 바꾸라는 안내를 띄우고 현장에서 키보드를 영문으로 바꿔야 한다 [source: session-qr | as-of: 2026-12-10]
- 반영: `pack.html`은 no_cache 템플릿이라 바로 반영되고 `pack.py`·`package_api.py` 변경은 HUP가 필요하다; 12-10 마지막 화면 버전은 v26.12.10d [source: session-qr | as-of: 2026-12-10]
- 다른 절: 구조, 설계 원칙, 스캔 동작, QR URL 형식, 보기 전용 모드, 다국어, 반영 방식, 사용 지침(현장), 첫 로딩 실패 버그, 2026-11-26 재설계, 변경 이력, 태블릿 중국어 입력기 문제 [source: session-qr | as-of: 2026-12-10]

## 구조
- /pack은 `apps/clestra_app/clestra_app/www/pack.html`(화면·JS)과 `www/pack.py`(UI_STRINGS 등)로 된 [[eclestra]] 웹 페이지이며([[clestra-app]]), [[taicang-factory]] 포장 현장이 쓴다. [source: session-qr | as-of: 2026-12-10]
- 화면 문구 `UI_STRINGS`는 서버에서 `clestra_app/translations/<lang>.csv`로 번역된다(zh, ko; ja는 일부만). [source: session-qr | as-of: 2026-12-10]
- 템플릿만 바뀐 /pack 변경은 clear-cache만으로 반영된다. [source: session-qr | as-of: 2026-12-09]
- 같은 바코드가 여러 빌링 줄에 걸릴 때 /pack은 size로 줄을 구분한다. [source: session-qr | as-of: 2026-12-03]

## 설계 원칙 (Taicang 답장, 2026-11-09)
- 작업자 화면은 한 페이지 깊이, 큰 버튼, 폰 카메라로 쓰도록 만든 화면이며 작업자는 컴퓨터 지식이 필요한 데스크 화면을 열지 않는다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 작업자 화면은 폼을 열어 두지 않고 스캔마다 즉시 서버로 보내며 서버가 그 순간 상자를 다시 읽으므로, 두 사람이 같은 상자에 스캔하면 덮어쓰지 않고 수량이 합산된다; 단 같은 상자의 같은 행 수량을 두 사람이 고치면 나중 사람이 경고 없이 이긴다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 작업 순서: New package → Scan item → 수량 입력 → Close(상자당 QR 라벨 1장 인쇄)였다(~2026-11-25까지; 이후 Close/Reopen 폐지, 라벨 인쇄 = 봉함) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 2026-10-15 설계 기준: 스캔 창·버튼 크기·소리는 한 손으로 쓰는 저가 폰 기준이며, 현장 시험 피드백을 요청했다([[artifact-freddy-bottom-up-packing]]) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]

## 스캔 동작
- 손 스캐너(scan gun, [[honeywell-voyager-1472g]])는 HID 키보드로 `#manual-code`에 입력하며, `scanStream`은 60ms 미만 간격의 빠른 키 입력을 묶어 120ms 멈추면 한 코드로 처리한다. `handleCode(code)`는 `state.scanMode`('item'/'pallet')에 따라 나눈다. [source: session-qr | as-of: 2026-12-10]
- 12-10 커밋 `37426b83` 전에는 팔레트 QR을 카메라로만 찍을 수 있었다(~2026-12-10까지). [source: session-qr | as-of: 2026-12-10]
- 12-10부터 패키지 목록 화면에 "Scan pallet" 버튼(중국어 "扫描托盘", 한국어 "팔레트 스캔")이 있고, 누르고 팔레트 QR을 찍으면 그 팔레트에 싣는 모드가 되며 이어서 패키지 QR을 찍는다. [source: session-qr | as-of: 2026-12-10]
- 버튼 없이 스캔 창 어디서든 팔레트 QR(`/pallet` 경로 URL)을 찍어도 그 팔레트로 바뀐다. 다른 포장 명세서의 팔레트 QR은 "This pallet QR is for another packing list"로 거절한다. [source: session-qr | as-of: 2026-12-10]
- 팔레트보다 패키지 QR을 먼저 찍으면 "Scan the pallet QR first"가 뜬다. 팔레트 모드에서 Done을 누르면 "Pallet N" 화면이 열린다. [source: session-qr | as-of: 2026-12-10]
- 추가 번역(zh/ko): "Scan the pallet QR first" → 请先扫描托盘二维码 / 먼저 팔레트 QR을 스캔하세요, "This pallet QR is for another packing list" → 这个托盘二维码属于另一个装箱单 / 다른 포장 명세서의 팔레트 QR입니다, "Pallet {0} — scan the packages to load" → 托盘 {0} — 扫描要装上的包件 / 팔레트 {0} — 실을 패키지를 스캔하세요. [source: session-qr | as-of: 2026-12-10]
- 상자를 팔레트에 싣는 길은 두 가지다: 휴대폰 카메라(데스크 Packing QR([[doctype-packing-qr]])의 Scan Add에서 팔레트 선택 후 상자 라벨 스캔) 또는 손 스캐너(/pack에서 Scan pallet → 팔레트 QR → 상자 라벨). [source: session-qr | as-of: 2026-12-10]

## QR URL 형식
- 팔레트 QR URL은 `{site}/pallet?id={ppl}&pallet={n}`이고, /pallet은 Bottom-up 방식에서 `/pack?ppl=..&pallet=N`으로 넘긴다. [source: session-qr | as-of: 2026-12-10]
- 패키지 QR URL은 `{site}/pkg?t={package name}`이다. [source: session-qr | as-of: 2026-12-10]
- 패키지를 팔레트에 싣는 서버 기능은 `clestra_app.clestra_manufacturing.package_api.load_onto_pallet(package, pallet_no, packing_qr=None)`이다. [source: session-qr | as-of: 2026-12-10]

## 보기 전용 모드(12-10, 커밋 556ee75e)
- [[seyong]] 결정(12-10): 받는 쪽(CHKK, [[clestra-kk]])은 박스·팔레트 QR로 내용을 보기만 하고, 고치는 것은 그 Packing QR을 고칠 수 있는 사람(Taicang)만 한다. [source: session-qr | as-of: 2026-12-10]
- `pack.py` get_context: `context.read_only = bool(ppl) and not frappe.has_permission("Packing QR", "write", doc=ppl)`; read_only이면 `#pack-app`에 `data-ro`가 붙어 작업 버튼(.pk-actions, .pk-unload, #btn-new, #btn-scan-pallet)과 이름 편집이 숨겨진다. [source: session-qr | as-of: 2026-12-10]
- 서버 가드 `package_api._check_write(packing_qr)`가 create_package, copy_package, rename_package, `_editable`(add_item·set_item_qty), load_onto_pallet, delete_package에서 불리고, 권한이 없으면 "You can view this package but not change it."(PermissionError)를 낸다. print_package_label은 가드하지 않는다(K.K.는 프린터 선택에서 이미 실패). [source: session-qr | as-of: 2026-12-10]
- `frappe.has_permission("Packing QR", "write", doc=...)`는 DocPerm과 Company User Permission을 함께 본다. Packing Package([[doctype-packing-package]]).company는 Taicang이고 CHKK 사용자는 K.K. Company 권한만 있어 쓰기가 안 된다. Taicang 포장 사용자 3명은 Taicang Packing QR 4건 모두에 쓰기 권한이 있다. [source: session-qr | as-of: 2026-12-10]
- 확인 스크립트 `clestra_manufacturing/test_package_readonly.py`는 save·insert·db_set·delete_doc·commit·set_value를 모두 예외로 stub한 채, K.K. 사용자는 get_package만 되고 나머지는 PermissionError, 포장 사용자는 `_check_write` 통과를 검사한다. [source: session-qr | as-of: 2026-12-10]
- `52bb4d08`(v26.12.10d): 팔레트 화면에서 상자 줄(`.pk-line`)을 탭하면 그 상자를 연다(보기 전용 사용자도 내용 확인 가능). [source: session-qr | as-of: 2026-12-10]
- `translations/ja.csv`에 /pack 문구 17줄(예: Loaded=積載済, LABEL OUT OF DATE (reprint)=ラベルが古い(再印刷が必要), Pallet {0}=パレット {0})을 더해 일본어 화면을 보강했다. [source: session-qr | as-of: 2026-12-10]

## 다국어
- 2026-11-09부터 화면이 중국어로 나온다(이전에는 영어 전용) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- /pack은 Taicang 중국어 작업자용이라 중국어는 완전했고(zh.csv 139줄), 한국어는 상태만 한글이고 버튼은 영문이었다(~2026-11-27까지). [source: session-wiki | as-of: 2026-11-27]
- 2026-11-27 `translations/ko.csv`에 /pack 문구 78줄(72→150줄)을 더해 화면을 완전 한글화했다(Scan item→아이템 스캔, Print label→라벨 인쇄, New package→새 패키지, Load to pallet→팔레트에 적재, Closed→닫힘, Select length / color→길이 / 색 선택); 커밋 `29554354`(ko.csv만). [source: session-wiki | as-of: 2026-11-27] [source: repo-git-log-part2 | as-of: 2026-11-27]
- 화면 문구: `pack.py`의 `UI_STRINGS`(약 65개, JS 동적 문구)와 `pack.html`의 jinja `_()`; SUPPORTED_LANGS=(zh, ko, ja, en). [source: session-wiki | as-of: 2026-11-27]

## 반영 방식
- `www/pack.html`은 no_cache=1 템플릿이라 HUP 없이 바로 반영되고, `pack.py`(UI_STRINGS)와 `package_api.py` 변경은 HUP가 필요하다. [source: session-qr | as-of: 2026-12-10]
- 화면 오른쪽 위에 버전이 표시된다: v26.12.10 → v26.12.10b → v26.12.10d(12-10). [source: session-qr | as-of: 2026-12-10]
- `/pkg`·`/pallet` 리다이렉트는 `?lang` 파라미터를 버린다. [source: session-qr | as-of: 2026-12-10]

## 사용 지침(현장)
- 중복 기록된 상자 내용은 Freddy([[freddy]])가 /pack에서 실제로 없는 쪽 상자에서 빼면 Quantity check 초과가 사라진다. [source: session-qr | as-of: 2026-12-09]

## 첫 로딩 실패 버그 (Taicang 답장, 2026-11-09)
- /pack은 2026-10-19부터 2026-11-09 수정 전까지 한 버전만 있었고 첫 로딩마다 "Loading…"에서 멈췄다; 두 결함이 겹쳐 화면에도 브라우저 콘솔에도 오류가 나오지 않았고 캐시 삭제로는 고칠 수 없었다(그동안 Taicang은 손으로 포장) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]

## 2026-11-26 재설계 (Wiki 세션 관찰)
- 2026-11-26 packing 커밋 15개 이상으로 /pack UI가 크게 바뀌었다: Close/Reopen 버튼 폐지(라벨 인쇄 = 봉함 封包, 담으면 자동 재오픈), 스캔 패널 하단, 카메라 기본 꺼짐 + 토글, 수량 ± 버튼(모달), 박스 복사(Copy), LH/RH 라벨, 화면 버전 표시, Select length / color, Extra(빌링 외 아이템), 인쇄된 박스는 삭제 대신 Cancelled, 팔레트 적재 화면. [source: session-wiki | as-of: 2026-11-27]
- 11-26 시점 작업자 화면 버튼: Scan item · Load to pallet · Print label · Copy · + New package; 마지막 /pack 커밋은 11-26 03:07이었다. [source: session-wiki | as-of: 2026-11-27]

## 변경 이력 (repo-git-log-part2)
- ba057edc: /pack 중국어 지원 + 첫 로드에 한 번도 동작한 적 없던 boot 경쟁·CSRF 수정 — Freddy(Taicang) 2026-11 "Weblink is not easy to use for the workers in English"; /pack에는 중국어 문자열이 0개였다 [source: repo-git-log-part2 | as-of: 2026-11-09]
- ba057edc 언어 결정 `pack.py _resolve_lang`: `?lang=` > 회사 country > User.language > en — Taicang/China 사용자 23명 중 21명이 en/en-US라 계정 설정이 아니라 회사로 가른다; 번역 원본은 translations/zh.csv 하나 [source: repo-git-log-part2 | as-of: 2026-11-09]
- ff437e33: 작업자 화면에서 Package 라벨 인쇄(Print label 버튼) + 수량 프롬프트의 zone 표기를 "Zone 1"로(숫자만 붙어 "剩余 2 · 1"처럼 수량으로 읽혔다) [source: repo-git-log-part2 | as-of: 2026-11-09]
- 407a8d12: 팔레트 QR을 찍고 Package QR들을 연속 스캔해 적재하는 화면(s-pallet) 추가(Freddy 요청 흐름) — Package QR의 `.../pkg?t=토큰`에서 토큰만 뽑아 load_onto_pallet 호출; 기존엔 박스를 하나씩 열어 팔레트 번호를 손으로 입력했다 [source: repo-git-log-part2 | as-of: 2026-11-09]
- 2026-11-10 현장 편의 개선: 스캔 화면 수동 입력칸 자동 포커스(소프트 키보드), 새 包件 이름 기본값 = 마지막 박스 이름(대량 자재를 같은 이름으로 여러 박스), 수량창을 닫으면 포커스를 수동 입력칸으로 되돌림(블루투스 HID 스캐너 연속 스캔), 인쇄 전 Package 삭제 [source: repo-git-log-part2 | as-of: 2026-11-10]
- e83e360c: 같은 바코드가 길이·색이 다른 여러 라인에 걸리면 수량창에 선택 드롭다운(길이 · 색 · 구역 — 잔량) [source: repo-git-log-part2 | as-of: 2026-11-11]
- 2026-11-25 Freddy 현장 의견 반영: 같은 바코드 규격 선택 목록을 인쇄 순서(parent, idx)로 고정하고 지난 선택을 기억(resolve_scan get_all에 order_by가 없어 modified desc로 뒤집혀 있었다), 박스 화면에도 '새 包件' 버튼, Close/Reopen 폐지 [source: repo-git-log-part2 | as-of: 2026-11-25]
- 561ab999: Close/Reopen 핸들러를 걷을 때 함께 지워진 박스 복제 핸들러를 복구하고 버튼↔핸들러 짝 검사 테스트(test_pack_buttons.py)를 추가 [source: repo-git-log-part2 | as-of: 2026-11-25]
- 588c27b2: 스캔건(HID)으로 다시 쏠 때 앞 코드에 덧붙던 문제(123 + 456 = 123456, Freddy 2026-11-26) — `scanStream()`: 글자 간격 60ms 미만이면 기계 입력(묶음)으로 보고 끊기면 120ms 뒤 그 묶음만 보낸다(사람 손 입력은 Enter로); 수량창을 닫을 때 입력칸을 비운다 [source: repo-git-log-part2 | as-of: 2026-11-26]
- 761bbf98: `qtyGuard()` — 수량은 네 자리를 넘지 않으므로 넘으면 바코드로 보고 그 코드로 다시 연다(붙여넣기형 총·수량 입력 뒤 스캔 경로까지); 스캔 화면에 빌드 표시(v26.11.26b)로 태블릿이 새 화면을 받았는지 확인 [source: repo-git-log-part2 | as-of: 2026-11-26]
- e48bfc81: 수량칸을 type=number에서 text + inputmode=decimal로 — number는 유효하지 않은 글자를 화면에는 보이고 value는 빈 문자열이라 글자 섞인 QR 토큰이 '보이지만 안 읽혔다' [source: repo-git-log-part2 | as-of: 2026-11-26]
- 1e465153: 사용자 결정(2026-11-26) — 수량창이 떠 있을 때 들어온 코드 = 보이는 수량(기본 1)으로 앞 품목을 담고 새 품목 창을 연다(잘못 스캔인지 다음 품목인지 시스템은 구분할 수 없다; 잘못 담았으면 그 줄을 눌러 0); `nextCode()`는 앞 품목 저장을 await(같은 Package 동시 저장 시 TimestampMismatch) [source: repo-git-log-part2 | as-of: 2026-11-26]
- 2340c089: 수량창이 열리면 수량칸 자동 전체선택(Freddy 요청); 바코드가 수량칸에 들어오면 `qtyField`가 수량을 사람이 친 값으로 되돌린 뒤 넘긴다(안 되돌리면 앞 품목이 바코드 숫자만큼 담긴다), '사람이 친 수량'은 400ms 멈춘 값으로만 기억 [source: repo-git-log-part2 | as-of: 2026-11-26]
- 96e612e5/5852d6e7: 수량창 − / + 버튼(64px, 장갑 낀 손 기준) — 처음엔 touchstart 기본동작을 막아 포커스를 붙들었으나 모바일 브라우저가 뒤따르는 click을 내지 않아 안 눌렸다; touchstart preventDefault 금지(테스트로 검사) [source: repo-git-log-part2 | as-of: 2026-11-26]
- bb49f1f0/ccd9baf2: 스캔건이 기본이 되면서 스캔 화면을 아래쪽 패널로 내리고 카메라는 min(56vw, 360px), 카메라는 기본 꺼짐('打开相机' 버튼, 마지막 선택은 기기 localStorage), 카메라 실패가 스캔창을 닫지 않음(Freddy 2026-11-26) [source: repo-git-log-part2 | as-of: 2026-11-26]
- ccd9baf2 교훈: zh.csv 번역에서 쉼표가 든 원문은 따옴표로 묶어야 한다 — 안 묶으면 CSV가 중간에서 끊겨 번역이 조용히 안 먹는다 [source: repo-git-log-part2 | as-of: 2026-11-26]
- 37426b83: /pack 스캔창이 팔레트 QR(/pallet URL)을 알아보고 그 팔레트 적재 모드로 바꾼다 — 지금까진 폰 카메라 앱으로 열어야만 팔레트 화면에 들어갔다(Alvin([[alvin]]) 12-10 "only allow the camera"); 패키지 목록에 Scan pallet 버튼, 다른 포장명세서의 팔레트 QR은 거부 [source: repo-git-log-part2 | as-of: 2026-12-10]
- 18da0b80→4a4fea2e: 중국어 입력기가 스캔건 글자를 한자로 바꿔 QR이 안 읽히던 문제 — 스캔 칸 읽기 전용(keydown으로 직접 채움)을 시도했으나 Taicang 태블릿은 입력기가 키를 브라우저보다 먼저 가져가 막지 못해 되돌렸고, ASCII가 아닌 스캔은 처리하지 않고 영문 입력기로 바꾸라는 안내를 띄운다 [source: repo-git-log-part2 | as-of: 2026-12-10]
- 556ee75e: 박스·팔레트 QR로 들어온 받는 쪽(CHKK 등)은 보기 전용 — 쓰기 API가 ignore_permissions로 저장해 로그인한 누구나 남의 박스 수량·적재를 고칠 수 있었다; `package_api._check_write`가 그 Packing QR을 고칠 권한(Company 권한 포함)을 요구하고 /pack은 권한이 없으면 버튼을 숨긴다; 일본어 화면 문구 17개(ja.csv) [source: repo-git-log-part2 | as-of: 2026-12-10]
- 52bb4d08: 팔레트 화면에서 박스 줄을 누르면 그 박스 내용을 연다(받는 쪽이 팔레트 QR 하나로 내려가 볼 수 있게) [source: repo-git-log-part2 | as-of: 2026-12-10]

## 태블릿 중국어 입력기 문제(12-10)
- Taicang 태블릿(Android)의 중국어 입력기가 손 스캐너(HID)의 글자를 병음으로 조합해 한자로 바꿔, QR 하나가 `http`, 한자 섞인 조각 등 세 조각으로 깨져 들어오고 조각마다 "Packing Package … not found" 오류가 났다. [source: session-qr | as-of: 2026-12-10]
- 1차 수정 `18da0b80`(v26.12.10)은 스캔 입력칸을 읽기 전용으로 만들어 입력기를 피하려 했으나, 이 태블릿 입력기는 입력칸 설정과 관계없이 키를 브라우저보다 먼저 가져가 효과가 없었다(~2026-12-10까지). [source: session-qr | as-of: 2026-12-10]
- 2차 수정 `4a4fea2e`(v26.12.10b): 읽기 전용 처리를 되돌려 스캔 화면을 열면 키보드가 자동으로 올라오는 원래 동작으로 돌아갔고, 스캔 값에 ASCII 밖 글자(`/[^\x20-\x7e]/`)가 섞이면 처리하지 않고 "输入法现在是中文。请切换为英文后再扫描。"(영문 원문 "The keyboard is in Chinese mode. Switch it to English and scan again.")를 띄운다. [source: session-qr | as-of: 2026-12-10]
- 오류 창(bootstrap modal)이 닫히면 커서를 스캔 칸(`#manual-code`)으로 되돌린다(`hidden.bs.modal` 핸들러, `frappe.ready(boot)` 안에서 등록). [source: session-qr | as-of: 2026-12-10]
- 웹 쪽에서는 막을 수 없어 현장 조치가 필요하다: 태블릿 키보드를 영문으로(키보드의 中/英 탭 또는 설정 > 언어 및 입력에서 Gboard 같은 영문 키보드를 기본으로). [source: session-qr | as-of: 2026-12-10]
