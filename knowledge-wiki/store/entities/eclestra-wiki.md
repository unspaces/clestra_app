---
name: eclestra-wiki
description: eClestra 안의 Frappe Wiki 앱으로 만든 4개 언어(한·영·중·일) 사용 안내 위키. 로그인 사용자 누구나 보며 wiki-kb만 System Manager 전용이고, 페이지는 Wiki 세션이 업무 세션의 요청을 받아 고친다
aliases: ["eClestra Wiki", "eClestra 위키", "위키", "Frappe Wiki", "wiki-kr", "wiki-en", "wiki-cn", "wiki-jp"]
metadata:
  type: system
---
## Current picture
- eClestra 위키는 Frappe Wiki 앱이며, 사이트 `eclestra`에 언어마다 Wiki Space 하나(wiki-kr, wiki-en, wiki-cn, wiki-jp)를 둔다. [source: session-wiki-old | as-of: 2026-11-26]
- 위키는 로그인해야 보이며(비로그인 요청은 301), 로그인한 사용자는 누구나(KC Auditor 포함) 게시된 위키를 볼 수 있어 민감한 화면은 예시 값으로 바꿔 찍는다. [source: session-formula-library-part2 | as-of: 2026-11-30] [source: session-wiki | as-of: 2026-12-03]
- 2026-12-15부터 비공개 지식 베이스 `wiki-kb/` 페이지는 System Manager에게만 보인다([[wiki-kb]]). [source: session-account | as-of: 2026-12-15]
- 페이지는 [[session-wiki]](frappe-bench-f6)가 다듬고, 업무 세션(Sales Order·Formula Library·Account·Project·PBM·QR 등)이 본문을 먼저 고치거나 수정을 요청한다. [source: session-sales-order | as-of: 2026-12-03]
- 위키 페이지·그림 변경은 DB와 public 파일이라 Git 추적 대상이 아니다. [source: session-wiki | as-of: 2026-11-27]
- 2026-12-03부터 위키 페이지·그림 수정은 [[clea]] 이름으로 기록된다. [source: session-wiki | as-of: 2026-12-03]
- QR Code 사이드바 그룹은 2026-12-10 기준 Item QR, Packing QR, receiving-packing, qr-lookup 순이다. [source: session-qr | as-of: 2026-12-10]
- Formula Library 페이지(`wiki-{lang}/formula-library`)는 2026-11-30 게시 뒤 전체 사용 안내로 넓혀졌다. [source: session-formula-library-part2 | as-of: 2026-11-30]
- 회계관리 7쪽(감사인용)과 팀 월간보고 페이지는 한국어로만 있다. [source: session-wiki | as-of: 2026-12-03]
- 스크린샷 기준: 기존 그림은 옛 색 그대로 두고 새로 찍거나 고치는 페이지부터 블루그레이 새 화면을 쓰며, 촬영 중에는 저장·갱신 요청을 막는다. [source: session-wiki | as-of: 2026-11-30] [source: session-wiki | as-of: 2026-12-03]
- 미결: "Leaf B에는 공급되지 않음" 문구 수정은 2026-12-04 기준 사용자 답 대기다. [source: session-formula-library-part2 | as-of: 2026-12-04]
- 미결: SO 3-8의 "문짝(Leaf)을 먼저 넣은 뒤 옵션을 넣으세요" 문장 4개 언어 수정이 2026-12-07 Wiki 세션에 요청됐다. [source: session-sales-order | as-of: 2026-12-07]
- 미결: wiki-manufacturing 사본 2개는 Wiki Space에 연결돼 있지 않아 오류 화면을 낸다. [source: session-pbm | as-of: 2026-12-09]
- 미결: 사이드바 묶음 "운영회의" 이름 변경은 [[doctype-monthly-business-review]] 결정 대기다. [source: session-wiki | as-of: 2026-12-03]
- 다른 절: 구조·작성 규칙, 스크린샷 작업, QR Code 그룹, Job ID, Sales Order, Formula Library, 회계관리, 운영회의, Project, PBM 세션 수정, hooks.py 자산과 wiki-kb, 렌더 확인, EXCOM AI 도입 계획. [source: session-wiki | as-of: 2026-12-03]

## 구조·작성 규칙
- eClestra Frappe Wiki는 사이트 `eclestra`에 언어마다 Wiki Space 하나(wiki-kr, wiki-en, wiki-cn, wiki-jp)를 둔다. [source: session-wiki-old | as-of: 2026-11-26]
- 위키는 4개 언어(한국어·영어·중국어·일본어) 본문을 따로 가지며, 페이지 수정은 [[session-wiki]](세션 이름 frappe-bench-f6)가 다듬는다 [source: session-sales-order | as-of: 2026-12-03]
- Wiki Page 필드는 title, route, content(markdown), published, allow_guest이고, 사이드바는 Wiki Space의 자식 표 `wiki_sidebars`(Wiki Group Item: parent_label, wiki_page, idx)다. 위키 이미지는 `public/files/wiki-…png`로 직접 복사하고 File 문서를 만든다. [source: session-qr | as-of: 2026-12-10]
- 위키 페이지는 로그인해야 볼 수 있다(비로그인 요청은 로그인 화면으로 301) [source: session-formula-library-part2 | as-of: 2026-11-30]
- `Wiki Page.verify_permission`은 Guest만 막으므로 로그인한 사용자는 누구나(KC Auditor 포함) 게시된 위키를 볼 수 있다; 그래서 민감한 화면(운영회의 숫자·이슈 등)은 예시 값으로 바꿔 찍는다. [source: session-wiki | as-of: 2026-12-03]
- 위키 페이지 수정은 bench console exec-runner 스크립트(파이썬 파일을 `bench --site eclestra console`에 넣어 실행)로 했다. [source: session-wiki-old | as-of: 2026-11-26]
- 위키 페이지·그림 변경은 DB와 public 파일이라 Git 추적 대상이 아니다. [source: session-wiki | as-of: 2026-11-27]
- 2026-12-03부터 Wiki 세션이 만들거나 고치는 위키 페이지·그림은 [[clea]] 이름으로 기록된다(`as_clea()`); 그 전에 만든 페이지의 owner는 Administrator로 남겼다. [source: session-wiki | as-of: 2026-12-03]
- 기술 용어·필드명·버튼명(Item QR, PBM, Submit/Approve, Generate Billing, Product Section 등)은 번역본에서도 원문을 유지한다. [source: session-wiki-old | as-of: 2026-11-26]
- CJK 마크다운에서 닫는 `**` 앞이 `）` 같은 문장부호이고 뒤가 글자이면 굵게가 깨져 `**`가 그대로 보인다. 괄호를 굵게 밖으로 빼서 고친다(12-10 중국어 packing-qr·item-qr 3곳 수정). [source: session-qr | as-of: 2026-12-10]
- CJK 문장부호에 붙은 `**…**`가 깨지는 곳(wiki-cn/item, wiki-jp/sales-order-creation-3)은 `<strong>`으로 고쳤다. [source: session-wiki | as-of: 2026-12-03]
- 위키 마크다운에 `<item>`처럼 꺾쇠로 감싼 글자를 그대로 쓰면 HTML 태그로 먹혀 사라지므로 백틱이나 `(Item code)` 같은 표기로 쓴다(SO 3-8 알림 문구 수정 때 확인). [source: session-wiki | as-of: 2026-12-10]
- Feedback 해결 시 What's New 항목을 4개 언어로 올리고 위키 페이지(예: FB-00359 → Revision No 페이지)로 연결한다 [source: session-sales-order | as-of: 2026-12-11]
- What's New 항목은 4개 언어로 만든다(예: FB-00357 항목) [source: session-sales-order | as-of: 2026-12-03]

## 스크린샷 작업 (Wiki 세션, 2026-11-26~12-03)
- 2026-11-27까지 Item QR 4개 언어에 스크린샷 6장씩이 들어갔다. [source: session-wiki | as-of: 2026-11-27]
- 2026-11-27 packing-qr 4개 언어의 상향식(Bottom-up) 포장 절을 11-26 재설계된 [[pack-page]]에 맞게 다시 썼다(Close/Reopen 폐지 → 라벨 인쇄 = 봉함, 담으면 자동 재오픈; 카메라 토글, 수량 −/+, 박스 복사, Select length / color, Extra(빌링 외 아이템), 인쇄된 박스는 삭제 대신 Cancelled, 팔레트 적재 화면); KR을 먼저 쓰고 EN/CN/JP는 번역. [source: session-wiki | as-of: 2026-11-27]
- packing-qr "### 2) 작업자 화면" 절에 /pack 스크린샷 4개 언어 × 3화면(문서 목록 → Package 목록 → Package 상세) = 12장(`wiki-packing-qr-{pick,doc,pkg}-{kr,en,cn,jp}.png`)을 넣었다; 촬영 문서는 Bottom-up `PPL-PROJ-1J0-30560-001-001-0106`(패키지 53개). [source: session-wiki | as-of: 2026-11-27]
- 같은 날 폼 스크린샷을 넣었다: project·item·design-request(각 1장, 4개 언어 공용), sales-order-creation-2~6(Hardwares, Items, Computation, Codes Sum, Print Settings 탭, 샘플 SO-1K0-02390), sales-order-approval(Draft + Submit 워크플로 버튼), item-price, door-hardware-spec(HW Spec Code·Spec Status·Provided By), sales-order-archive(SO Archive Index 리스트뷰). [source: session-wiki | as-of: 2026-11-27]
- 스크린샷 원칙: 공개 페이지(/pack)는 `?lang`으로 언어별 4벌, clestra.t로 번역되지 않는 데스크 폼(project/item/design_request)과 SO 폼은 영문 라벨 1벌을 4개 언어가 공용; Customer/SO/PBM처럼 clestra.t로 번역된 폼만 한/영 2벌이 필요하다. [source: session-wiki | as-of: 2026-11-27]
- 스크린샷 삽입 형식: `<img src="/files/{name}.png" class="screenshot" style="max-width:100%;">`; public 파일은 File 문서와 관계없이 `/files/`로 서빙된다. [source: session-wiki | as-of: 2026-11-27]
- 함정: 같은 내용의 File을 insert하면 content_hash로 물리 파일 하나를 공유해, KR 파일을 교체하다 EN 그림이 한글로 오염되고 공유되지 않은 URL은 404가 났다; 12개 물리 파일을 직접 쓰고 file_url을 맞춰 고쳤다(2026-11-27). [source: session-wiki | as-of: 2026-11-27]
- 개념 페이지(job-id, revision-no, project-codification, mpr-code, point-value)는 폼이 아니라 스크린샷을 보류했고, 사용자가 "여기까지 할게요"로 작업을 마쳤다(2026-11-27). [source: session-wiki | as-of: 2026-11-27]
- 스크린샷은 서버에서 playwright headless 브라우저로 Administrator 로그인 세션을 열어 찍었고(데스크 폼은 대시보드·사이드바를 숨기고 필드 영역만 자름, 탭은 하나씩 활성화), 방법은 세션 메모리에 정리됐다. [source: session-wiki | as-of: 2026-11-27]
- 운영 데이터 보호 촬영 원칙: 스크린샷을 찍는 동안 브라우저에서 저장·갱신 요청(폼 저장, 2차 수식 갱신, 변수 등록, Change/Approve 등)을 막고 실제 문서에서 Save/Yes/Change를 누르지 않는다; Project·회계관리·월간보고·SO 촬영 모두 실제로 나간 쓰기 요청은 0건이었다. [source: session-wiki | as-of: 2026-12-03]
- 블루그레이 테마 시험판 기간(2026-11-30, Administrator 등 일부 계정만)에는 Administrator로 찍으면 시험판이 나와 데스크 스크린샷을 보류했다; 전체 적용 뒤 기준은 "기존 스크린샷은 옛 색 그대로, 새로 찍거나 고치는 페이지부터 새 화면, 일괄 재촬영은 [[seyong]] 지시가 있을 때만"이다. [source: session-wiki | as-of: 2026-11-30]

## QR Code 사이드바 그룹 (2026-11-26 ~ 12-10)
- 4개 언어 모두 Project Billing Master 그룹 바로 뒤에 "QR Code" 사이드바 그룹을 새로 만들고 Item QR(신규)과 Packing QR(PBM 그룹에서 이동)을 넣었다. [source: session-wiki-old | as-of: 2026-11-26]
- Item QR 페이지(`wiki-*/item-qr`)는 [[doctype-item-qr]] 코드 기반으로 작성했고, Packing QR 페이지에는 "PBM 승인(Submit→Approve) 시 Item QR 자동 생성 + 불러올 때 없으면 자동 보강" 문장을 인트로와 Load Items 3단계에 넣었다. [source: session-wiki-old | as-of: 2026-11-26]
- 2026-11-26 Item QR 위키 4개 언어에 실제 데이터(PBM-TC-26-162) 스크린샷을 넣었다: Print (PBM Style) 탭, 하단 선택 바, Split Qty 창, 라벨 미리보기, 모바일 조회 페이지; KR 위키는 한글 화면, EN/CN/JP는 영문 화면. [source: session-wiki-old | as-of: 2026-11-26]
- 같은 날 Item QR 본문을 실제 쓰는 Print (PBM Style) 탭 기준으로 다시 쓰고, 틀린 `QRL-{PBM}` 이름 설명을 지웠다. [source: session-wiki-old | as-of: 2026-11-26]
- Packing QR 스크린샷은 보류했다: 작업자 화면(`/pack`)이 [[session-qr]]에서 하루 5번 커밋될 만큼 바뀌고 있었고, 위키에 적힌 Close / Reopen 버튼이 현재 화면에 없었다. [source: session-wiki-old | as-of: 2026-11-26]
- 2026-12-10 [[session-qr]]가 CHKK(받는 쪽, [[clestra-kk]])용 안내로 4개 언어 페이지 `wiki-{kr,en,jp,cn}/receiving-packing`(제목 "포장 라벨 읽는 법 (수령 현장)", "Reading Packing Labels (Receiving)", "梱包ラベルの読み方（受け取り側）", "包装标签的读法（收货方）")을 새로 만들었다: 구조, 팔레트·박스 라벨 표, 받을 때 확인할 것. [source: session-qr | as-of: 2026-12-10]
- 같은 날 [[seyong]] 요청("조회 목적의 QR 사용은 별도 wiki 페이지로 만드는게 나을 것 같아요")으로 `wiki-{lang}/qr-lookup`("QR로 조회하기", "Looking Up with QR", "QR で照会する", "扫码查询")을 분리해 만들었다: QR 종류별 표(Item QR, 박스, 팔레트 Taicang·구미)와 로그인 필요 여부, 찍는 법·화면 언어, 보기/수정 권한, 화면 설명, FAQ. [source: session-qr | as-of: 2026-12-10]
- qr-lookup의 규칙 요약: Item QR과 구미 팔레트 QR은 로그인 없이 열리고, Taicang 박스·팔레트 QR은 로그인이 필요하다. CHKK는 박스·팔레트를 보기만 하고 Taicang만 고칠 수 있다. [source: session-qr | as-of: 2026-12-10]
- 12-10 기준 QR Code 사이드바 그룹 순서는 Item QR, Packing QR, receiving-packing, qr-lookup이다. packing-qr 페이지의 팔레트 화면 설명 링크도 qr-lookup으로 바꿨다. [source: session-qr | as-of: 2026-12-10]

## Job ID 관련 페이지
- `wiki-kr/job-id` 페이지는 Job ID 표를 0 Korea, 1 China, 2 Hong Kong, 3 Japan, 5 India, 6 Singapore로 두고 France/USA 행을 지웠다(2026-11-26). [source: session-wiki-old | as-of: 2026-11-26]
- `wiki-{kr,en,cn,jp}/project-codification`의 "## 2. Job ID" 표를 옛 매핑(1 Japan/4 China/6 India)에서 새 매핑으로 바꾸고, 인라인 예시(`10001` = 중국 1번)와 Singapore 코드 예시(`1G0 - 30001 - …` → `1G0 - 60001 - …`)를 고쳤다; "## 5" Serial No 표는 별개 체계라 그대로 두었다. [source: session-wiki-old | as-of: 2026-11-26]
- Region 표의 "Shanghai (China)" 항목은 그대로 두었다. [source: session-wiki-old | as-of: 2026-11-26]
- 2026-11-27 `wiki-kr/job-id` 페이지를 새로 만들어 사이드바 Project 그룹(Project 바로 뒤)에 두었다: Job ID = 연속성 + 같은 잡(같은 사양) 식별, 출처 두 가지(① One Clestra 번호 계속 사용 — 진행 중 프로젝트는 이미 eClestra에 있어 Project 리스트뷰 필터로 조회 ② eClestra 자동 생성 규칙 — 신규는 반드시 자동 Job ID), "같은 건물 = 같은 사양" 해설과 공장·관련자에게 미리 공유하면 여러 건물을 Job ID 하나로 관리 가능, project·project-codification·one-clestra-so 페이지 링크([[code-job-id]]). [source: session-wiki | as-of: 2026-11-27]

## Sales Order 관련 위키 페이지 (4개 언어: kr, en, cn, jp)
- SO 작성 페이지(sales-order-creation-3, "3. Items")에 3-8 "옵션 입력 — 문틀 / 문짝" 절이 2026-12-03에 추가됐다(옵션을 Door 아래 입력, Product Section으로 자리 결정) [source: session-sales-order | as-of: 2026-12-03]
- 3-4 표는 옵션 단계를 1단 = Door 바로 아래 옵션, 2단 = Leaf 아래 옵션으로 설명하도록 2026-12-03 고쳐졌다 [source: session-sales-order | as-of: 2026-12-03]
- Item 페이지에 "Option 의 Product Section" 절과 "Door/Leaf 는 옵션 품목에만" 주의 문장이 2026-12-03 추가됐다 [source: session-sales-order | as-of: 2026-12-03]
- 옵션 자리 선택 창 그림은 `/files/wiki-so-option-place.png`이며, 품목 값을 바꾸지 않고 저장하지 않은 SO에서 찍었다 [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03 위키 본문의 선택지 이름 "Frame"을 "Door"로 모두 바꿨다. 남은 "Frame"은 3-4 표의 "Door Frame"과 영문 Item 문서의 "Frame option — under the Door"(위치 설명)뿐이다 [source: session-sales-order | as-of: 2026-12-03]
- SO 옵션 자리 위키(`sales-order-creation-3` 3-8, `item`) 검토: Sales Order 세션이 먼저 4개 언어 본문을 고치고 Wiki 세션이 그림·표·주의 문장을 다듬었다(보드 96 Done); 선택 창 그림 "Where does KR-OPT-108 go?"는 Product Section이 Door/Leaf인 품목이 하나도 없어(KR-OPT-108도 빈 값) 화면 응답만 바꿔 띄웠고 SO는 저장하지 않았다; Pair Door로 찍어 선택지가 Door / Leaf 1 / Leaf 2로 보인다. [source: session-wiki | as-of: 2026-12-03]
- 같은 날 Product Section 새 값 "Door/Leaf/Panel"(a460a77e) 줄을 3-8 표·본문과 item 표에 넣었다: Door 아래에서는 Door/Leaf와 같이 묻고 선택 창에 Panel은 없으며, Panel 아래에 넣으면 묻지 않고 그 Panel의 옵션으로 둔다; 옵션 품목에만 쓴다. 위키에 적힌 선택 창은 옵션 품목에 Door/Leaf(또는 Door/Leaf/Panel)를 지정해야 실제로 뜬다. [source: session-wiki | as-of: 2026-12-03]
- SO 작성 "3. Items"에 Door 색을 바꾸면 Leaf도 따라 바뀐다는 내용, "6. Print Settings"의 6-5에 Summary에는 Panel/Door/Leaf 색만 나온다는 내용을 넣도록 2026-12-03 Wiki 세션에 요청했다 [source: session-sales-order | as-of: 2026-12-03]
- 3-8의 "문짝(Leaf)을 먼저 넣은 뒤 옵션을 넣으세요" 문장은 2026-12-07 Leaf 추가 시 자동 이동 기능(7e10f1d7)으로 낡아 4개 언어 수정을 Wiki 세션에 요청했다 [source: session-sales-order | as-of: 2026-12-07]
- Revision No 페이지(wiki-en/kr/cn/jp/revision-no)의 Duplicate 절은 2026-12-11 "Duplicate — copying a Sales Order" 제목, 같은 프로젝트(기본)/다른 프로젝트 두 열 표(Serial No, Sub No, Revision No, Items·Zones, Door Hardware Specs)로 고쳐졌다. 그 전 내용은 "다른 프로젝트로 복제"와 "Sub No는 항상 새로 받음"을 전제로 했다 [source: session-sales-order | as-of: 2026-12-11]
- 고친 Revision No 페이지: 같은 프로젝트면 Sub No는 원본 그대로이며 필요하면 직접 고치라고 적고, Serial No는 어느 쪽이든 새로 받으며, 미리보기 문장은 다른 프로젝트를 고를 때로 한정했다(SO 세션은 한국어 페이지만 열어 확인) [source: session-sales-order | as-of: 2026-12-11]

## Formula Library 페이지 (2026-11-30 ~ 12-04)
- 2026-11-30 이전에는 Formula Library 전용 페이지나 Base Formula 설명 페이지가 없었다 [source: session-formula-library-part1 | as-of: 2026-11-30]
- 2026-11-30 [[seyong]] 요청으로 [[session-formula-library]]가 Wiki 세션에 Base Formula 페이지를 4개 언어로 요청했다: 위치는 사이드바 "Others" 그룹 selection-library 바로 뒤, 주소 `wiki-{en,kr,cn,jp}/formula-library`, 제목 "Formula Library — Base Formula" [source: session-formula-library-part1 | as-of: 2026-11-30]
- 그 페이지의 예시는 `COND(AL40T_INA_leaf_width)`만 쓰고(아직 연결 전인 `COND(leaf_width)-7`은 쓰지 않음), CN/JP 페이지도 영어 화면 기준으로 쓰며 스크린샷 때 실제 수식을 저장하지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-30]
- 2026-11-30 02:35 UTC [[session-wiki]](frappe-bench-f6)가 Base Formula 페이지 4개 언어(`wiki-{en,kr,cn,jp}/formula-library`)를 게시했다: 사이드바 Others 그룹, 제목 "Formula Library — Base Formula", 스크린샷 3장씩(2차 수식 폼·확인창·업데이트 버튼; KR은 한글 화면, 나머지는 영어 화면) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 반영된 보완: Derived Expression·Base Formula를 바꿔 저장하면 행이 다시 만들어짐, Yes 뒤 폼 다시 로드, FAQ "Base Formula를 지운 뒤에는 1차를 따라가지 않는다" [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-30 사용자 요청("Formula Library 사용 전체에 대해 사용법이 안내되어야 합니다")으로 같은 주소를 전체 안내 페이지로 넓혔다: 제목 "Formula Library", 순서 소개 → 폼 → Formula Type → 도어 속성 조건 → Formula Code Set → 변수 → 작성 도구 → Base Formula → Item 이름 변경 → FAQ 7개, 스크린샷 6장씩 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 변수 표는 FL 세션이 적은 목록이 아니라 코드의 변수 카탈로그(`get_variable_catalog`)를 기준으로 만들었다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- FL 세션이 영문 초안을 코드와 대조해 4건을 고치게 했다: Status는 표시용(선택·계산 영향 없음), PBM Only는 SO Leaf 치수 계산에서 제외·PBM은 계산, 미등록 변수 경고는 General(Variable Check 창+Register)과 Conditional(행별 경고, 버튼 없음) 구분, 견적은 견적 항목에서 고른 수식으로 계산 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 원래 공지 "Conditions can now use door attributes instead of item codes"는 What's New에서 찾지 못해 기능 설명은 코드와 작업 기록을 기준으로 했다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- Formula Library 페이지 그림은 KR 페이지가 `wiki-fl-*-kr.png`, EN/CN/JP가 `wiki-fl-*-en.png`를 쓰고, 2차 수식 폼 그림은 두 언어 화면이 같아 `wiki-fl-derived.png` 하나를 공용한다; 페이지는 selection-library 페이지를 복사해 만들고 사이드바 Others/기타/其他/その他 그룹에 넣었다. 보드 주제 61은 2026-11-30 Done. [source: session-wiki | as-of: 2026-11-30]
- Formula Library 폼은 로그인 사용자의 User.company(Clestra Korea면 한국어)로 화면 언어를 정하고 빌더 연산자 그룹 이름도 서버 `get_variable_catalog`가 같은 기준으로 주므로, 영어 화면은 두 응답을 영어용으로 바꿔 찍었다. [source: session-wiki | as-of: 2026-11-30]
- 2026-11-30 빌더 영어화 뒤 Wiki 세션이 영어 빌더 스크린샷 `/files/wiki-fl-builder-en.png`(EN/CN/JP 공용)를 Compare / Logic / Math / Value 화면으로 바꿨다(같은 파일 이름이라 브라우저 새로 고침이 필요할 수 있음) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-12-04 Wiki 세션이 `has_any`를 4개 언어 Formula Library 페이지에 반영했다(Clea로 저장): `door_leaf_thk` 안내 아래 예시와 `&` 금지 문단, Variables 절 Functions 목록에 `has_any`(Sales Order·PBM 전용, Quotation 불가) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 위키의 "Leaf B에는 공급되지 않음" 문구는 Door 행 직속 품목에만 해당하는 내용이라 오해 소지가 있다; 문구 수정은 2026-12-04 기준 사용자 답 대기 [source: session-formula-library-part2 | as-of: 2026-12-04]

## 회계관리(Accounting KR) 감사인용 한국어 페이지
- 2026-12-03 [[session-wiki]]가 [[kc-green-holdings]] 감사인 2명용으로 회계관리 한국어 위키 7쪽을 올렸다: wiki-kr/accounting-kr(개요와 메뉴), -voucher, -ledgers, -master, -funds, -assets, -closing. [source: session-account | as-of: 2026-12-03]
- 스크린샷은 표본 데이터로 찍고 각 쪽에 표본(가상 데이터)이라고 적었으며(세용님 지시 "가상 데이터라고 표시를 넣어주세요"), 개요 쪽에 "감사인(KC Auditor) 계정으로 할 수 있는 것" 절을 "읽기 + 수정" 기준으로 넣었다. [source: session-account | as-of: 2026-12-03]
- 회계관리 7쪽은 사이드바 "회계관리" 묶음에 들어가고 각 쪽 위에 7쪽 전체 링크가 있다; 그림 34장(`/files/wiki-akr-*.png`) 중 자료가 보이는 32장 오른쪽 아래에 빨간 "가상 데이터 (실제 회계 자료 아님)" 표시를 넣었고(메뉴 화면 2장 제외), 맨 위 안내는 "화면의 자료는 가상 데이터입니다"다. 표시는 위키 그림에만 있고 eClestra 회계관리 화면 자체에는 없다. [source: session-wiki | as-of: 2026-12-03]
- 회계관리 위키는 한국어만 만들었다(화면이 한국어 전용이고 모듈이 바뀌는 중이라 EN/CN/JP는 미룸); 감사인 독자에 맞춰 입력 방법보다 "어디서 무엇을 찾는지, 각 문서의 뜻" 중심으로 썼다; 자금계획대비실적·예적금대장·고정자산변동현황 설명은 화면 확대 없이 메뉴·코드 설명에 근거했다. 보드 89 Done. [source: session-wiki | as-of: 2026-12-03]
- [[session-account]]는 메뉴·전표 상태·마감 규칙·보고서 조건이 바뀌면 Wiki 세션에 알려 위키를 맞추게 한다. [source: session-account | as-of: 2026-12-03]

## 운영회의(팀 월간보고) 페이지
- 2026-12-03 `wiki-kr/team-monthly-report`(팀 월간보고 작성 방법, 독자 서울·구미 팀장이라 한국어만)를 새 사이드바 묶음 "운영회의"에 발행했다: 보고서 여는 법, 숫자 표(엑셀 붙여넣기·키보드 이동·줄 추가/삭제), Key Issues / Plans, 회의 화면 작성 현황·노란 표시, 작성자와 알림 메일, FAQ 4개; 그림 5장은 숫자·고객·이슈를 예시 값으로 바꾸고 빨간 "예시 값 (실제 자료 아님)" 표시를 넣었다(보드 93 Done). [source: session-wiki | as-of: 2026-12-03]
- 같은 날 "영업팀: Dealer 물량 자동 채우기" 절을 더했고(그림 없음), Operation Meeting → Monthly Business Review 이름 변경 뒤 본문 표기를 바꾸고 그림 5장을 다시 찍었다; 사이드바 묶음 이름은 "운영회의"로 남겼다(변경 여부는 [[doctype-monthly-business-review]] 결정 대기). [source: session-wiki | as-of: 2026-12-03]

## Project 관련 위키
- 2026-12-02 wiki-{en,kr,cn,jp}/project에 "Contract No" 절과 스크린샷 2장, project-codification §3·project-registration 표에 안내가 추가됐고, 2026-12-03 "Changing the MPR" 소절이 추가됐다 [source: session-project | as-of: 2026-12-03]
- project 페이지 Contract No 절 그림(`/files/wiki-project-contract-button.png`, `-dialog.png`)은 실제 Project `PROJ-3K0-02076-003-001`에서 창만 열고 Change는 누르지 않고 찍었다; 위키는 운영 배포 상태 기준이라 코드 커밋 전에 문구가 바뀌면 다시 맞춰야 했다(보드 88 Done). [source: session-wiki | as-of: 2026-12-02]
- 2026-12-03 MPR 소절("Project ID updated" 창 안내)은 Project 세션 재시작 완료 통보 전에 공개됐다(코드 문구만 확인). [source: session-wiki | as-of: 2026-12-03]

## PBM 세션의 위키 수정
- 2026-12-01 한국어 위키 `wiki-kr/hinge-auto-assignment`(Wiki Page u410r4m6pp)의 Taicang 절을 FB-00352 새 규칙(`hinge_num`·`hinge_type` 규칙, 빈 값의 영향, 자동으로 안 채워지는 옵션, 기존 PBM 절차)으로 다시 썼고 product_type·leaf_thk·빈 DHS 설명과 FL 표도 고쳤다; 다른 언어 페이지는 찾지 못했다 [source: session-pbm | as-of: 2026-12-01]
- 2026-12-09 FB-00358로 "modifying a completed BOM Creator document" 페이지 6곳(wiki-en/kr/cn/jp 4개와 wiki-manufacturing ko·cn 사본 2개)을 Clea 이름으로 고쳐 "세용님께 Draft 요청" 안내를 **Back to Draft** / **Draft로 되돌리기** 버튼 안내로 바꿨다(BOM이 남아 있으면 막히므로 2~4단계 먼저, Amend 권한 필요) [source: session-pbm | as-of: 2026-12-09]
- wiki-manufacturing 사본 2개는 수정 전부터 Wiki Space에 연결돼 있지 않아 "Wiki Page doesn't have a Wiki Space associated" 오류 화면을 낸다 [source: session-pbm | as-of: 2026-12-09]

## hooks.py의 위키 자산과 wiki-kb
- 위키·포털 페이지에는 `web_include_css` `clestra_wiki_v1.css`(넓은 이미지를 칼럼 안으로)와 `web_include_js` 4개(`image_annotator_v1.js`, `wiki_annotator_v1.js`, `wiki_mobile_sidebar_v2.js` 모바일 "Contents" 서랍, `wiki_image_zoom_v1.js` 이미지 탭 시 원본)가 붙는다 [source: repo-hooks | as-of: 2026-12-14]
- main 5e52238b(2026-12-14) hooks.py 원문에 page_renderer 항목은 이 자료에는 없음 [source: repo-hooks | as-of: 2026-12-14]
- 2026-12-15 Wiki 세션이 세용님 요청으로 hooks.py에 page_renderer 한 줄과 새 파일 `utils/kb_wiki.py`를 더해 비공개 지식 베이스 `wiki-kb/` 페이지를 System Manager에게만 보이게 했다([[wiki-kb]]); 2026-12-14 main 다음의 변경이며 웹 워커 무중단 재적재로 들어갔고, PBM 세션 등도 통보를 받았다. [source: session-sales-order | as-of: 2026-12-15] [source: session-account | as-of: 2026-12-15] [source: session-project | as-of: 2026-12-15] [source: session-pbm | as-of: 2026-12-15]

## 렌더 확인·저장소 관찰
- 위키는 로그인해야 보여 curl 렌더 확인은 빈 응답(301)이 나오므로, 콘솔의 `frappe.utils.md_to_html`이나 로그인 세션을 쓴 브라우저 검사로 확인한다; 위키 화면 DOM에는 그림이 두 번씩 들어 있어(DB N장, DOM 2N장) 정상이다. [source: session-wiki | as-of: 2026-12-10]
- 위키 페이지는 로그인이 필요해, 렌더 시험은 `frappe.local.request`를 werkzeug Request(Host 'eclestra')로 세운 뒤 `get_response_content(route)`로 한다 [source: session-pbm | as-of: 2026-12-09]
- 2026-12-03 저장소의 주인 없는 미커밋 파일 중 워크스페이스 JSON 36개(`eclestra_wiki.json` 포함)는 Wiki 세션 것이 아니었다; `eclestra_wiki.json` 차이는 수정 시각, 순서 번호 31.5→36, 빈 `parent_page` 추가뿐이라 12-02 누군가 사이드바 순서를 바꾸며 한꺼번에 export된 것으로 보았다. [source: session-wiki | as-of: 2026-12-03]

## AI 도입 계획에서의 위키 (EXCOM 덱, 2026-11)
- EXCOM 덱은 모든 직원이 자기 언어로 사용법을 묻는 용도로 4개 언어 eClestra 위키를 Clea의 데이터로 들었다([[ai-adoption]]). [source: artifact-ai-excom | as-of: 2026-11-17]
- 8주 AWS 파일럿 범위에 사내 위키 도우미가 들어 있다. [source: artifact-ai-excom | as-of: 2026-11-17]
