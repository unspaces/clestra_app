---
name: eclestra-wiki
description: eClestra 안의 Frappe Wiki 앱 위키(다국어 사용 안내)
aliases: ["eClestra Wiki", "Wiki", "위키", "Frappe Wiki"]
metadata:
  type: system
---
## 구조 (Wiki 세션 기준)
- eClestra Frappe Wiki는 사이트 `eclestra`에 언어마다 Wiki Space 하나(wiki-kr, wiki-en, wiki-cn, wiki-jp)를 둔다. [source: session-wiki-old | as-of: 2026-11-26]
- 위키 페이지 수정은 bench console exec-runner 스크립트(파이썬 파일을 `bench --site eclestra console`에 넣어 실행)로 했다. [source: session-wiki-old | as-of: 2026-11-26]
- 기술 용어·필드명·버튼명(Item QR, PBM, Submit/Approve, Generate Billing, Product Section 등)은 번역본에서도 원문을 유지한다. [source: session-wiki-old | as-of: 2026-11-26]

## QR Code 사이드바 그룹 (2026-11-26~27)
- 4개 언어 모두 Project Billing Master 그룹 바로 뒤에 "QR Code" 사이드바 그룹을 새로 만들고 Item QR(신규)과 Packing QR(PBM 그룹에서 이동)을 넣었다. [source: session-wiki-old | as-of: 2026-11-26]
- Item QR 페이지(`wiki-*/item-qr`)는 [[doctype-item-qr]] 코드 기반으로 작성했고, Packing QR 페이지에는 "PBM 승인(Submit→Approve) 시 Item QR 자동 생성 + 불러올 때 없으면 자동 보강" 문장을 인트로와 Load Items 3단계에 넣었다. [source: session-wiki-old | as-of: 2026-11-26]
- 2026-11-26 Item QR 위키 4개 언어에 실제 데이터(PBM-TC-26-162) 스크린샷을 넣었다: Print (PBM Style) 탭, 하단 선택 바, Split Qty 창, 라벨 미리보기, 모바일 조회 페이지; KR 위키는 한글 화면, EN/CN/JP는 영문 화면. [source: session-wiki-old | as-of: 2026-11-26]
- 같은 날 Item QR 본문을 실제 쓰는 Print (PBM Style) 탭 기준으로 다시 쓰고, 틀린 `QRL-{PBM}` 이름 설명을 지웠다. [source: session-wiki-old | as-of: 2026-11-26]
- 2026-12-10 [[session-qr]]가 CHKK(받는 쪽, [[clestra-kk]])용 안내로 4개 언어 페이지 `wiki-{kr,en,jp,cn}/receiving-packing`(제목 "포장 라벨 읽는 법 (수령 현장)", "Reading Packing Labels (Receiving)", "梱包ラベルの読み方（受け取り側）", "包装标签的读法（收货方）")을 새로 만들었다: 구조, 팔레트·박스 라벨 표, 받을 때 확인할 것. [source: session-qr | as-of: 2026-12-10]
- 같은 날 [[seyong]] 요청("조회 목적의 QR 사용은 별도 wiki 페이지로 만드는게 나을 것 같아요")으로 `wiki-{lang}/qr-lookup`("QR로 조회하기", "Looking Up with QR", "QR で照会する", "扫码查询")을 분리해 만들었다: QR 종류별 표(Item QR, 박스, 팔레트 Taicang·구미)와 로그인 필요 여부, 찍는 법·화면 언어, 보기/수정 권한, 화면 설명, FAQ. [source: session-qr | as-of: 2026-12-10]
- qr-lookup의 규칙 요약: Item QR과 구미 팔레트 QR은 로그인 없이 열리고, Taicang 박스·팔레트 QR은 로그인이 필요하다. CHKK는 박스·팔레트를 보기만 하고 Taicang만 고칠 수 있다. [source: session-qr | as-of: 2026-12-10]
- 12-10 기준 QR Code 사이드바 그룹 순서는 Item QR, Packing QR, receiving-packing, qr-lookup이다. packing-qr 페이지의 팔레트 화면 설명 링크도 qr-lookup으로 바꿨다. [source: session-qr | as-of: 2026-12-10]
- Wiki Page 필드는 title, route, content(markdown), published, allow_guest이고, 사이드바는 Wiki Space의 자식 표 `wiki_sidebars`(Wiki Group Item: parent_label, wiki_page, idx)다. 위키 이미지는 `public/files/wiki-…png`로 직접 복사하고 File 문서를 만든다. [source: session-qr | as-of: 2026-12-10]
- CJK 마크다운에서 닫는 `**` 앞이 `）` 같은 문장부호이고 뒤가 글자이면 굵게가 깨져 `**`가 그대로 보인다. 괄호를 굵게 밖으로 빼서 고친다(12-10 중국어 packing-qr·item-qr 3곳 수정). [source: session-qr | as-of: 2026-12-10]
- Packing QR 스크린샷은 보류했다: 작업자 화면(`/pack`)이 [[session-qr]]에서 하루 5번 커밋될 만큼 바뀌고 있었고, 위키에 적힌 Close / Reopen 버튼이 현재 화면에 없었다. [source: session-wiki-old | as-of: 2026-11-26]

## Job ID 관련 페이지
- `wiki-kr/job-id` 페이지는 Job ID 표를 0 Korea, 1 China, 2 Hong Kong, 3 Japan, 5 India, 6 Singapore로 두고 France/USA 행을 지웠다(2026-11-26). [source: session-wiki-old | as-of: 2026-11-26]
- `wiki-{kr,en,cn,jp}/project-codification`의 "## 2. Job ID" 표를 옛 매핑(1 Japan/4 China/6 India)에서 새 매핑으로 바꾸고, 인라인 예시(`10001` = 중국 1번)와 Singapore 코드 예시(`1G0 - 30001 - …` → `1G0 - 60001 - …`)를 고쳤다; "## 5" Serial No 표는 별개 체계라 그대로 두었다. [source: session-wiki-old | as-of: 2026-11-26]
- Region 표의 "Shanghai (China)" 항목은 그대로 두었다. [source: session-wiki-old | as-of: 2026-11-26]

## Sales Order 관련 위키 페이지 (4개 언어: kr, en, cn, jp)
- 위키는 4개 언어(한국어·영어·중국어·일본어) 본문을 따로 가지며, 페이지 수정은 [[session-wiki]](세션 이름 frappe-bench-f6)가 다듬는다 [source: session-sales-order | as-of: 2026-12-03]
- SO 작성 페이지(sales-order-creation-3, "3. Items")에 3-8 "옵션 입력 — 문틀 / 문짝" 절이 2026-12-03에 추가됐다(옵션을 Door 아래 입력, Product Section으로 자리 결정) [source: session-sales-order | as-of: 2026-12-03]
- 3-4 표는 옵션 단계를 1단 = Door 바로 아래 옵션, 2단 = Leaf 아래 옵션으로 설명하도록 2026-12-03 고쳐졌다 [source: session-sales-order | as-of: 2026-12-03]
- Item 페이지에 "Option 의 Product Section" 절과 "Door/Leaf 는 옵션 품목에만" 주의 문장이 2026-12-03 추가됐다 [source: session-sales-order | as-of: 2026-12-03]
- 옵션 자리 선택 창 그림은 `/files/wiki-so-option-place.png`이며, 품목 값을 바꾸지 않고 저장하지 않은 SO에서 찍었다 [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03 위키 본문의 선택지 이름 "Frame"을 "Door"로 모두 바꿨다. 남은 "Frame"은 3-4 표의 "Door Frame"과 영문 Item 문서의 "Frame option — under the Door"(위치 설명)뿐이다 [source: session-sales-order | as-of: 2026-12-03]
- SO 작성 "3. Items"에 Door 색을 바꾸면 Leaf도 따라 바뀐다는 내용, "6. Print Settings"의 6-5에 Summary에는 Panel/Door/Leaf 색만 나온다는 내용을 넣도록 2026-12-03 Wiki 세션에 요청했다 [source: session-sales-order | as-of: 2026-12-03]
- 3-8의 "문짝(Leaf)을 먼저 넣은 뒤 옵션을 넣으세요" 문장은 2026-12-07 Leaf 추가 시 자동 이동 기능(7e10f1d7)으로 낡아 4개 언어 수정을 Wiki 세션에 요청했다 [source: session-sales-order | as-of: 2026-12-07]
- Revision No 페이지(wiki-en/kr/cn/jp/revision-no)의 Duplicate 절은 2026-12-11 "Duplicate — copying a Sales Order" 제목, 같은 프로젝트(기본)/다른 프로젝트 두 열 표(Serial No, Sub No, Revision No, Items·Zones, Door Hardware Specs)로 고쳐졌다. 그 전 내용은 "다른 프로젝트로 복제"와 "Sub No는 항상 새로 받음"을 전제로 했다 [source: session-sales-order | as-of: 2026-12-11]
- Feedback 해결 시 What's New 항목을 4개 언어로 올리고 위키 페이지(예: FB-00359 → Revision No 페이지)로 연결한다 [source: session-sales-order | as-of: 2026-12-11]
- 2026-12-15 Wiki 세션이 `hooks.py` 한 줄과 `utils/kb_wiki.py`를 더해 비공개 지식 베이스를 System Manager에게만 보이게 했다(웹 워커 무중단 재시작) [source: session-sales-order | as-of: 2026-12-15]
- What's New 항목은 4개 언어로 만든다(예: FB-00357 항목) [source: session-sales-order | as-of: 2026-12-03]
- 2026-11-30 이전에는 Formula Library 전용 페이지나 Base Formula 설명 페이지가 없었다 [source: session-formula-library-part1 | as-of: 2026-11-30]
- 2026-11-30 [[seyong]] 요청으로 [[session-formula-library]]가 Wiki 세션에 Base Formula 페이지를 4개 언어로 요청했다: 위치는 사이드바 "Others" 그룹 selection-library 바로 뒤, 주소 `wiki-{en,kr,cn,jp}/formula-library`, 제목 "Formula Library — Base Formula" [source: session-formula-library-part1 | as-of: 2026-11-30]
- 그 페이지의 예시는 `COND(AL40T_INA_leaf_width)`만 쓰고(아직 연결 전인 `COND(leaf_width)-7`은 쓰지 않음), CN/JP 페이지도 영어 화면 기준으로 쓰며 스크린샷 때 실제 수식을 저장하지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-30]
- 2026-11-30 02:35 UTC [[session-wiki]](frappe-bench-f6)가 Base Formula 페이지 4개 언어(`wiki-{en,kr,cn,jp}/formula-library`)를 게시했다: 사이드바 Others 그룹, 제목 "Formula Library — Base Formula", 스크린샷 3장씩(2차 수식 폼·확인창·업데이트 버튼; KR은 한글 화면, 나머지는 영어 화면) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 반영된 보완: Derived Expression·Base Formula를 바꿔 저장하면 행이 다시 만들어짐, Yes 뒤 폼 다시 로드, FAQ "Base Formula를 지운 뒤에는 1차를 따라가지 않는다" [source: session-formula-library-part2 | as-of: 2026-11-30]
- 위키 페이지는 로그인해야 볼 수 있다(비로그인 요청은 로그인 화면으로 301) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-30 사용자 요청("Formula Library 사용 전체에 대해 사용법이 안내되어야 합니다")으로 같은 주소를 전체 안내 페이지로 넓혔다: 제목 "Formula Library", 순서 소개 → 폼 → Formula Type → 도어 속성 조건 → Formula Code Set → 변수 → 작성 도구 → Base Formula → Item 이름 변경 → FAQ 7개, 스크린샷 6장씩 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 변수 표는 FL 세션이 적은 목록이 아니라 코드의 변수 카탈로그(`get_variable_catalog`)를 기준으로 만들었다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- FL 세션이 영문 초안을 코드와 대조해 4건을 고치게 했다: Status는 표시용(선택·계산 영향 없음), PBM Only는 SO Leaf 치수 계산에서 제외·PBM은 계산, 미등록 변수 경고는 General(Variable Check 창+Register)과 Conditional(행별 경고, 버튼 없음) 구분, 견적은 견적 항목에서 고른 수식으로 계산 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 원래 공지 "Conditions can now use door attributes instead of item codes"는 What's New에서 찾지 못해 기능 설명은 코드와 작업 기록을 기준으로 했다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-30 빌더 영어화 뒤 Wiki 세션이 영어 빌더 스크린샷 `/files/wiki-fl-builder-en.png`(EN/CN/JP 공용)를 Compare / Logic / Math / Value 화면으로 바꿨다(같은 파일 이름이라 브라우저 새로 고침이 필요할 수 있음) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-12-04 Wiki 세션이 `has_any`를 4개 언어 Formula Library 페이지에 반영했다(Clea로 저장): `door_leaf_thk` 안내 아래 예시와 `&` 금지 문단, Variables 절 Functions 목록에 `has_any`(Sales Order·PBM 전용, Quotation 불가) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 위키의 "Leaf B에는 공급되지 않음" 문구는 Door 행 직속 품목에만 해당하는 내용이라 오해 소지가 있다; 문구 수정은 2026-12-04 기준 사용자 답 대기 [source: session-formula-library-part2 | as-of: 2026-12-04]

## 회계관리(Accounting KR) 감사인용 한국어 페이지 (Account 세션 관찰)
- 2026-12-03 [[session-wiki]]가 [[kc-green-holdings]] 감사인 2명용으로 회계관리 한국어 위키 7쪽을 올렸다: wiki-kr/accounting-kr(개요와 메뉴), -voucher, -ledgers, -master, -funds, -assets, -closing. [source: session-account | as-of: 2026-12-03]
- 스크린샷은 표본 데이터로 찍고 각 쪽에 표본(가상 데이터)이라고 적었으며(세용님 지시 "가상 데이터라고 표시를 넣어주세요"), 개요 쪽에 "감사인(KC Auditor) 계정으로 할 수 있는 것" 절을 "읽기 + 수정" 기준으로 넣었다. [source: session-account | as-of: 2026-12-03]
- [[session-account]]는 메뉴·전표 상태·마감 규칙·보고서 조건이 바뀌면 Wiki 세션에 알려 위키를 맞추게 한다. [source: session-account | as-of: 2026-12-03]
- 2026-12-15 Wiki 세션이 hooks.py에 page_renderer 한 줄과 새 파일 `utils/kb_wiki.py`를 더해 비공개 지식 베이스(wiki-kb)를 System Manager에게만 보이게 했다(세용님 요청). [source: session-account | as-of: 2026-12-15]
