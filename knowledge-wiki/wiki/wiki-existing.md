# 기존 eClestra 위키

> **요약** eClestra 위키는 직원용 **사용 설명서**다. Frappe Wiki 앱(`Wiki Space`/`Wiki Page`)으로 eClestra 안에 있고, 언어별 공간 4개(`wiki-kr`, `wiki-en`, `wiki-cn`, `wiki-jp`)로 나뉜다. 로그인한 사용자만 읽을 수 있다.
> **KR이 원본**이고 EN·CN·JP는 번역본이다. 일부 페이지는 의도적으로 KR 전용이다. 작성과 스크린샷은 Wiki 세션(`frappe-bench-f6`)이 맡고 DB에서만 고친다(git 대상 아님).
> 이 Knowledge Wiki는 세션·관리자용 지식 베이스다. 사용법은 eClestra 위키에, 규칙·결정·데이터 구조는 이 위키에 둔다.

## 두 위키의 역할이 다르다

| 항목 | eClestra 위키 | Knowledge Wiki(이 위키) |
|---|---|---|
| 독자 | eClestra 사용자(전 법인 직원, KC 감사인 포함) | 세용님, 개발·운영 세션 |
| 내용 | 화면 사용법(how-to), 스크린샷 | 규칙·계산·결정 이력·데이터 모델·운영 지식 |
| 위치 | eclestra.com `/wiki-kr/<page>` 등 | 저장소 `knowledge-wiki/` 정적 뷰어 |
| 언어 | KR 원본 + EN/CN/JP | 한국어 |
| 편집 | Wiki 세션이 `Wiki Page`를 콘솔 스크립트로 수정 | 마크다운 파일 |

- 이 위키의 주제 페이지는 해당 eClestra 위키 route를 텍스트로 적어 연결한다. 기능이 바뀌면 eClestra 위키 수정은 Wiki 세션에 요청한다([멀티 세션 운영 규칙](#session-protocol)).
- 페이지별 내용 요약은 각 주제 페이지에 있고, 여기에는 목록만 둔다.

## 구현: Frappe Wiki 앱

| DocType | 역할 | 주요 필드 |
|---|---|---|
| `Wiki Space` | 언어별 공간 | `route`, 사이드바 자식 표 `wiki_sidebars` |
| `Wiki Group Item` (자식) | 사이드바 항목 | `parent_label`(그룹명), `wiki_page`(Link), `idx`(순서), `hide_on_sidebar` |
| `Wiki Page` | 페이지 1개 | `route`(`wiki-{lang}/{slug}`), `title`, `content`(Markdown + 일부 HTML), `published`, `allow_guest` |
| `File` | 이미지 | 공개 파일 `/files/<name>.png` |

| 공간 | route | docname |
|---|---|---|
| KR | `wiki-kr` | `8140u67hul` |
| EN | `wiki-en` | `e354ta743t` |
| CN | `wiki-cn` | `gsm8ljdp3t` |
| JP | `wiki-jp` | `9h9olhkeb6` |

- Frappe v15 Wiki 앱 그대로다(커스텀 아님). Wiki Page docname은 무작위 해시다(예 KR `item-qr` = `mqjo7imfjg`, KR `hinge-auto-assignment` = `u410r4m6pp`, `project` KR/EN/CN/JP = `blbn7std6r`/`e36ab0n6g3`/`gsnnq14j38`/`9h9vl3h5m4`).
- 권한: `Wiki Page.verify_permission`은 Guest만 막는다. 로그인한 사용자는 누구나(KC Auditor 포함) 읽는다.
- eClestra 위키 Workspace 순서는 `eclestra_wiki.json`(clestra_app)에 있다.

## 페이지 목록 (wiki-kr 사이드바 기준, 2026-12-14)

언어: 4 = KR/EN/CN/JP 모두, KR = KR만, EN+KR = 두 언어만. 괄호 안 제목은 기록에서 정확한 제목을 확인하지 못한 추정이다. 주제 페이지는 이 Knowledge Wiki에서 내용을 다루는 곳이다.

### 시작하기 (EN: Getting Started)

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `home` | eClestra Wiki | 4 | 07-30 "이 Wiki를 만든 배경" 절 | [개요](#overview) |
| `what-is-eclestra` | eClestra란 무엇인가요? | 4 | 내용 미확인(확인 필요) | [개요](#overview) |
| `feedback` | 피드백 | 4 | Feedback 사용법으로 추정(확인 필요) | [멀티 세션](#session-protocol) |

### Customer

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `customer` | Customer | 4 | 이미지 11장(11-27) | — |
| `customer-edit-full-form` | (Customer 전체 폼 편집) | 4 | 이미지 6장 | — |

### Project

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `project` | Project | 4 | 12-02 Contract No 절, 12-03 MPR 바꾸기 절 | [Project](#project) |
| `job-id` | Job ID 구성과 사용 | KR | 08-06 작성, EN 사이드바에 없음 | [Project](#project) |
| `project-group-registration` | Project Group 등록 | 4 | | [Project](#project) |
| `project-registration` | Project 등록 | 4 | Contract No 절 안내 줄 | [Project](#project) |

### Sales Order

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `sales-order` | Sales Order | 4 | | [Sales Order](#sales-order) |
| `sales-order-listview` | (SO 목록 화면) | 4 | | [Sales Order](#sales-order) |
| `sales-order-creation` | Sales Order 작성 - 1. General | 4 | 이미지 13장 | [Sales Order](#sales-order) |
| `sales-order-creation-2-hardwares` | SO 작성 2. Hardwares | 4 | 11-27 스크린샷 | [Sales Order](#sales-order) |
| `sales-order-creation-3` | SO 작성 3. Items | 4 | 12-03·12-07 옵션 위치 규칙 | [Sales Order](#sales-order) |
| `sales-order-creation-4-computation` | SO 작성 4. Computation | 4 | | [Sales Order](#sales-order) |
| `sales-order-creation-5-codes-sum` | SO 작성 5. Codes Sum | 4 | | [Sales Order](#sales-order) |
| `sales-order-creation-6-print-settings` | SO 작성 6. Print Settings | 4 | 12-03 Summary Zone 색 | [Sales Order](#sales-order) |
| `sales-order-approval` | Sales Order 승인 워크플로 | 4 | | [Sales Order](#sales-order) |
| `revision-no` | Revision No | 4 | 12-11 "Sales Order 복제" 절(FB-00359) | [Sales Order](#sales-order) |
| `sales-order-notification` | Sales Order 이메일 알림 | 4 | | [Sales Order](#sales-order) |
| `sales-order-item-bundle` | Item Bundle 추천 | 4 | | [Sales Order](#sales-order) |
| `sales-order-archive` | SO Archive Index | 4 | | [Sales Order](#sales-order) |
| `sales-order-drawing` | 도면 첨부와 자동 연계 | 4 | | [도면 자동화](#drawing-automation) |
| `sales-order-currency` | 통화·환율 (Currency Exchange) | 4 | | [Sales Order](#sales-order) |

### One Clestra SO

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `one-clestra-so` | One Clestra SO | 4 | | [One Clestra](#one-clestra) |

### Project Billing Master

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `adding-custom-items` | Custom Item 추가하기 | 4 | 이미지 6장 | [PBM](#pbm) |
| `modifying-a-completed-bom-creator-document` | 완료된 BOM Creator 문서 수정하기 | 4 | Case 1 Draft로 되돌리기 / Case 2 Revise | [PBM](#pbm) |
| `door-detail-values-logic` | Door Detail 값 로직 | 4 | | [PBM](#pbm) |
| `hinge-auto-assignment` | Hinge 자동 지정 규칙 | KR | 의도적 KR 전용, 12-01 FB-00352 반영 | [PBM](#pbm) |
| `pbm-approval-workflow` | PBM 승인 워크플로 | 4 | 07-30 "자동 이메일 알림" 절 | [PBM](#pbm) |
| `pbm-recent-features` | (PBM 최근 기능) | EN 확인 | KR 존재 여부 확인 필요 | [PBM](#pbm) |

### QR Code (2026-08-07 신설)

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `item-qr` | Item QR | 4 | 11-26 Print (PBM Style) 중심 재작성 | [포장·QR](#packing-qr) |
| `packing-qr` | Packing QR | 4 | 08-07 PBM 그룹에서 이동, 11-27 `/pack` 재설계 반영 | [포장·QR](#packing-qr) |
| `receiving-packing` | 포장 라벨 읽는 법 (수령 현장) | 4 | | [포장·QR](#packing-qr) |
| `qr-lookup` | QR로 조회하기 | 4 | QR 종류·로그인 필요 여부 표 | [포장·QR](#packing-qr) |

### Design Request

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `design-request` | Design Request | 4 | 영문 폼 스크린샷 1벌 공유 | [Design Request](#design-request) |

### Item

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `item` | Item | 4 | 12-03 옵션 위치(Goes on) | [Item](#item) |
| `item-price` | Item Price | 4 | | [Item](#item) |
| `bulk-editing-items` | (Item 일괄 편집) | EN 확인 | 다른 언어 확인 필요 | [Item](#item) |

### VP

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `point-value` | Point Value | 4 | EN에서는 Others 그룹 | [견적](#quotation) |
| `vp_management` | VP Management | 4 | | [견적](#quotation) |
| `vp_matrix_import` | VP Matrix Import | 4 | | [견적](#quotation) |

### User

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `user-signature` | Signature 등록 | 4 | | [계정·권한](#permissions) |

### 기타 (EN: Others)

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `project-codification` | 프로젝트 및 Sales Order 코드 체계 | 4 | 언어 전환 링크, 08-07 Job ID 국가표 수정 | [코드·ID 체계](#codes) |
| `currency-exchange` | Currency Exchange | 4 | 07-30 환율 내용 병합 | [Sales Order](#sales-order) |
| `exchange-rate` | Exchange Rate | 4 | | [Sales Order](#sales-order) |
| `exchange-rate-hedge` | Exchange Rate Hedge | 4 | | [Sales Order](#sales-order) |
| `selection-library` | Selection Library | 4 | | [Item 속성](#item-attributes) |
| `formula-library` | Formula Library | 4 | 11-30 신설, 12-04 `has_any`. Teams에 공유돼 route 고정 | [Formula Library](#formula-library) |
| `product-thickness` | Product Thickness | 4 | | [Item 속성](#item-attributes) |
| `product-color` | Product Color | 4 | | [Item 속성](#item-attributes) |
| `mpr-code` | MPR Code | 4 | 개념 페이지, 스크린샷 보류 | [코드·ID 체계](#codes) |
| `door-hardware-spec` | Door Hardware Spec | 4 | 샘플 "CHUBB L16-18-SW-S-AGD (LH)-01" | [Item 속성](#item-attributes) |

### 운영회의 (KR 전용)

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `team-monthly-report` | (팀 월간 보고·운영회의) | KR | 12-03 신설, KR 팀장용. 그룹명은 옛 이름 "운영회의" | — |

### 회계관리 (KR 전용, 2026-12-03, KC 감사인용)

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `accounting-kr` | 회계관리 개요와 메뉴 | KR | 예시 데이터 스크린샷 34장(32장 배지) | [회계](#accounting) |
| `accounting-kr-voucher` | 전표 | KR | | [회계](#accounting) |
| `accounting-kr-ledgers` | 장부와 재무제표 | KR | | [회계](#accounting) |
| `accounting-kr-master` | 기준정보 | KR | | [회계](#accounting) |
| `accounting-kr-funds` | 지급·자금·예산 | KR | | [회계](#accounting) |
| `accounting-kr-assets` | 고정자산 | KR | | [회계](#accounting) |
| `accounting-kr-closing` | 결산 | KR | | [회계](#accounting) |

### Marketing

| route | 제목(KR) | 언어 | 상태·비고 | 주제 페이지 |
|---|---|---|---|---|
| `marketing-post` | Marketing Post | EN+KR | 12-10 신설, 12-11 Clea 채팅 절. CN·JP 미작성 | [마케팅](#marketing) |

### 사이드바에 없는 페이지 (11-27 조사, 정리 미정)

- 시공 순서로 보이는 `1-marking-out`, `2-installation-of-floor-ceiling-channels`, `3-fixing-of-the-floor-ceiling-channels`, `4-levelling-of-the-floor-channel-glass`, `5-assembling-of-vertical-posts`.
- `account-request`, `adding_custom_items`(밑줄 중복), `bom-creator-modify-completed`(-cn/-ko), `mplus-3017`, `new-wiki-page`, `wiki-en/kr`·`wiki-kr/en` 형태의 route.
- 옛 `wiki-manufacturing` 공간의 BOM Creator 사본(ko·cn)은 Wiki Space에 연결되지 않아 열면 오류가 난다.

## 페이지 작성·수정 절차

1. **KR을 먼저** 쓰거나 고친다. 기존 페이지는 콘솔 스크립트로 `Wiki Page.content`를 바꾼다.
   - 실행: `printf "exec(open('<script>').read(), globals())\nquit()\n" | bench --site eclestra console`
   - 스크립트는 몇 번 돌려도 같은 결과가 나오게(idempotent) 만든다.
   - 첫 줄은 `from clestra_app.utils.clea import as_clea; as_clea()`(2026-12-03부터 Clea 이름으로 기록, [Clea·AI](#clea-ai)).
2. 새 페이지는 `frappe.copy_doc`으로 비슷한 기존 페이지를 복사해 `route`·`title`·`content`를 바꾼다. 그다음 각 언어 Wiki Space의 `wiki_sidebars`에 `Wiki Group Item`을 원하는 그룹·`idx`로 넣는다.
3. 스크린샷을 찍는다(아래 규칙).
4. 이미지를 올린다: 같은 이름의 File을 먼저 지우고 공개 File로 올린다. 내용이 같은 PNG가 여럿이면 물리 파일을 공유해 404·깨진 링크가 생기므로, 이때는 `sites/eclestra/public/files/`에 직접 복사하고 `file_url`을 맞춘다.
5. 본문에 넣는다: 첫 `## ` 제목 앞(SO 페이지는 `## `/`#### ` 첫 등장 앞)에 `<img src="/files/{name}.png" class="screenshot" style="max-width:100%;">`. 모바일 화면은 `<img width=300>`.
6. EN·CN·JP 번역본을 같은 구조로 맞춘다. 2026-07-30에는 KR과 번역본의 구조 시그니처(H2/H3/표/이미지 수)를 비교해 맞췄다.
7. 렌더링을 확인한다: `frappe.utils.md_to_html`, 서버측 `get_response_content(route)`, 또는 headless 브라우저. 위키 DOM은 이미지를 두 번 렌더하므로 개수를 셀 때 주의한다.
8. Session Board(Wiki 보드)에 결과를 기록하고 세용님 댓글에 답한다.

- 위키 작업 자체는 DB 변경이라 커밋할 파일이 없다. 단 `/pack`·`/qr_item` 같은 화면을 함께 고쳤다면 그 파일은 git 대상이다.
- 다른 세션은 기능을 바꾸면 Wiki 세션에 4개 언어 본문 수정과 스크린샷을 요청한다(예: SO 작성 "3. Items"의 3-8 항목, Item 문서의 "Option의 Product Section").

## 작성 규칙

- KR이 원본이다. 번역할 때 기술 용어·필드명·버튼명은 영어로 둔다. 중국어·일본어 문장은 CN/JP 위키에만 쓴다.
- 의도적 KR 전용: `job-id`, `hinge-auto-assignment`(Korea 공장 규칙이라서, 확인 필요), `team-monthly-report`, `accounting-kr*`. EN+KR만: `marketing-post`.
- 공유된 주소(예 Teams에 공유한 `formula-library`)는 route를 바꾸지 않는다.
- Markdown 함정:
  - 닫는 `**`가 CJK 문장부호(예 `）`) 바로 뒤에 있고 그다음이 글자면 굵게가 깨진다. `<strong>`을 쓰거나 괄호를 밖으로 뺀다(wiki-cn `item`, wiki-jp `sales-order-creation-3`에서 고침).
  - `<item>`처럼 꺾쇠를 그대로 쓰면 HTML 태그가 된다. 백틱이나 `(Item code)`로 쓴다.
- 폼이 없는 개념 페이지(`job-id`, `revision-no`, `project-codification`, `mpr-code`, `point-value`)는 스크린샷을 보류했다.

## 스크린샷 규칙

**언어별 세트**

| 화면 종류 | 세트 | 이유 |
|---|---|---|
| `clestra.t` 폼(Customer, PBM 등) | KR 페이지는 한국어 화면, EN·CN·JP는 영어 화면 — 2벌 | `clestra.t(en, ko)`가 User.company 국가로 라벨을 바꾼다 |
| `clestra.t` 없는 폼(Project, Item, Design Request) | 영문 1벌(`wiki-{page}-form.png`)을 4개 언어가 공유 | 라벨이 항상 영어 |
| Sales Order 폼 | 1벌 공유 | 탭·그리드 라벨이 영어 |
| 공개 페이지(`/pack`, `/qr_item`) | `?lang=`으로 언어별 | 화면 자체가 다국어 |
| Formula Library | KR/EN 따로 | `T(ko,en)`과 서버 `get_variable_catalog`가 회사 기준으로 바뀜 |

**촬영 규격**

- headless Chromium(Playwright, bench `env/bin/python`), 공통 설정은 [서버·배포 운영](#server-ops)의 headless 검증. JP 화면용으로 Noto CJK 폰트를 추가했다.
- 데스크 폼: viewport 1400, DSR 2, `.form-dashboard`와 `.layout-side-section` 숨김, `.layout-main-section-wrapper` bbox를 높이 약 900으로 자른다.
- 도구: `shot_form2.py`(폼), `shot_sotab.py`(SO 탭, `cur_frm.layout.tabs.find(t=>t.df.fieldname===fn).set_active()`), `shot_region.py`(form 모드 / head 모드 — head는 제목·상태 배지·액션 버튼 포함). 공백·괄호가 있는 문서 URL은 `urllib.parse.quote`.
- 2026-11-30 블루그레이 테마 v2 이후에도 기존 스크린샷은 유지하고, 페이지를 고칠 때나 세용님이 지시할 때만 다시 찍는다.

**파일 이름**

| 대상 | 형식 |
|---|---|
| 공용 폼 | `wiki-{page}-form.png` |
| 언어별 화면(packing-qr 등) | `wiki-{page}-{shot}-{lang}.png` |
| Sales Order | `wiki-so-*.png` (예 `wiki-so-option-place.png`) |
| Formula Library | `wiki-fl-*-{en,kr}.png` (영어 빌더 `wiki-fl-builder-en.png`은 EN/CN/JP 공용) |
| 회계 / 월간보고 / 마케팅 | `wiki-akr-*.png` / `wiki-tmr-*.png` / `wiki-mkt-*.png` |
| Project Contract No | `wiki-project-contract-{button,dialog}.png` |

**마스킹** (원칙은 [보안 원칙](#security))

- 회계·마케팅 등 민감한 화면은 DOM 값을 예시 값으로 바꾸고 빨간 배지를 붙인다: "예시 값 (실제 자료 아님)" / "가상 데이터 (실제 회계 자료 아님)".
- 쓰기 요청은 가로챈다: `savedocs`, `submit`, `cancel`, `delete`, `run_doc_method`, `generate`, `approve`, `publish`, `send_report`, `back_to_review`, `update_derived_formulas`, `register_formula_variables`, `reload_from_previous`, `create_team_reports`.
- Marketing Post에서는 Approve/Publish/Generate/Regenerate를 누르지 않는다. Clea 채팅 카드는 Confirm하지 않고 Cancel하거나 화면에만 그려서 찍는다. Instagram Access Token은 넣지 않는다.
- 감사 계정으로 직접 로그인하지 않고 확인한다.

**촬영에 쓴 샘플 문서**: Project `PROJ-3K0-02135-006-001`, `PROJ-3K0-02076-003-001`(Contract No), Item `KR-MP-P1B-C26-DG-44-P`, Design Request `DR-3K0-02135-006-01`, SO `SO-1K0-02390-001-001-01289-00`(Approved), Draft SO `SO-1V4-15593-000-003-42521-00`, PBM `PBM-TC-26-162`(Item QR), 포장 `PPL-PROJ-1J0-30560-001-001-0106`(패키지 53개), Marketing `MKT-2026-0007`(Infographic).

## What's New와 연결된다

- DocType `Whats New`: 언어별 제목과 위키 링크 필드 `wiki_kr`, `wiki_en`, `wiki_cn`, `wiki_jp`. 언어 코드 매핑은 ko→kr, zh→cn, ja→jp. 2026-12-04 기준 23건.
  - 예: `klndg7i2c3` → `/wiki-*/sales-order-creation-3`.
- 알림(Notifications) 패널의 What's New 탭에 published 최신 20건이 나온다.
  - Frappe 기본 탭은 frappe.io에서 주 1회 Frappe·ERPNext·HRMS 영어 소식을 가져왔다. 2026-12-03에 eClestra Whats New로 바꿨다(`fc2dda54`).
  - `boot_session`은 `changelog_feed` 설정 전에 돌아 덮어써지므로 `extend_bootinfo = whats_new.boot_feed`로 구현했다.
- Feedback이 Resolved되면 담당 세션이 4개 언어 What's New와 위키 링크를 쓴다([멀티 세션 운영 규칙](#session-protocol)).

## 빠진 곳

- **Clea 페이지가 없다.** 4개 언어 어디에도 Clea 전용 위키 페이지가 없다. 새로 만들지 세용님 결정을 기다린다(12-11).
- `marketing-post`의 CN·JP 번역이 없다.
- CN·JP 사이드바 전체 목록은 확인하지 못했다. `pbm-recent-features`, `bulk-editing-items`는 EN에서만 확인했다.
- 사이드바 그룹명 "운영회의"가 바뀐 이름(Monthly Business Review)과 다르다.
- 사이드바 밖 옛 페이지 정리 여부가 정해지지 않았다.
- Formula Library 위키·빌더 툴팁의 "Leaf B에는 공급되지 않음" 문구를 "Door 행 직속 품목에서는 Leaf A 속성만 보인다"로 고치는 건 승인 대기(12-04).

## 결정 이력

- 2026-07-30 — KR과 번역본을 구조 시그니처로 맞추는 동기화 점검, `home`·`currency-exchange`·`pbm-approval-workflow`·`project-codification` 수정, `packing-qr` EN·CN·JP 신설 — 언어 간 내용 차이 제거
- 2026-07-30 — `hinge-auto-assignment`는 KR 전용 유지 — Korea 공장 규칙(확인 필요)
- 2026-08-06 — `job-id` 페이지 신설(KR) — One Clestra 번호를 이어 쓰는 규칙과 "같은 Job = 같은 사양" 안내
- 2026-08-07 — QR Code 사이드바 그룹 신설(`item-qr` 신규, `packing-qr` 이동) — QR 기능을 한곳에
- 2026-08-07 — `project-codification` Job ID 국가표에서 France·USA 제거, Singapore 6 추가 — 사용자 지시(코드에는 7·8 유지)
- 2026-11-26 — `item-qr`을 Print (PBM Style) 중심으로 재작성 — 실제 인쇄 화면과 맞춤
- 2026-11-27 — `clestra.t` 없는 폼은 영문 1벌을 4개 언어가 공유 — 라벨이 항상 영어
- 2026-11-27 — `/pack` 한국어 번역 78개 추가, KR 스크린샷 교체 — KR 화면이 영어로 보였음
- 2026-11-30 — `formula-library` 4개 언어 신설 — Teams에 공유할 설명서
- 2026-11-30 — 테마 v2 뒤에도 기존 스크린샷 유지, 고칠 때만 재촬영
- 2026-12-03 — 위키 수정 스크립트는 Clea 이름으로 저장 — 세션 데이터 수정 규칙
- 2026-12-03 — 알림 What's New 탭을 eClestra Whats New로 교체 — frappe.io 영어 소식은 사내에 쓸모 없음
- 2026-12-03 — `accounting-kr` 7개 페이지(KC 감사인용)와 `team-monthly-report`(KR 팀장용) 신설 — KR 전용
- 2026-12-10 — `marketing-post` EN·KR 신설, CN·JP는 나중
- 2026-12-11 — `revision-no`에 SO 복제 절, `marketing-post`에 Clea 채팅 절 추가

## 미결 사항

- [ ] 2026-12-11 — Clea 전용 위키 페이지 생성 여부 — 세용님 결정 대기 (Wiki 보드)
- [ ] 2026-12-10 — `marketing-post` CN·JP 번역 — 미작성
- [ ] 상시 — 사이드바 밖 옛 페이지(시공 1~5단계, `account-request`, `mplus-3017`, `new-wiki-page` 등)와 연결 안 된 `wiki-manufacturing` 사본 정리 — 미정
- [ ] 상시 — "운영회의" 그룹명을 Monthly Business Review로 바꿀지 — 확인 필요
- [ ] 상시 — CN·JP 사이드바 전체, `what-is-eclestra`·`feedback` 내용 — 확인 필요
- [ ] 2026-12-04 — Formula Library 위키 툴팁 문구 수정 — 승인 대기([Formula Library](#formula-library))

## 관련 페이지

- [멀티 세션 운영 규칙](#session-protocol) — Feedback → What's New, Wiki 세션에 요청하는 방법
- [보안 원칙](#security) — 스크린샷에서 가릴 것
- [서버·배포 운영](#server-ops) — headless 검증 설정
- [Clea·AI](#clea-ai) — Clea 페이지 공백
- [출처·커버리지](#sources)

## 출처

- Wiki 세션(주) — 2026-07-30, 08-06, 08-07, 2026-11-27 ~ 12-14
- Wiki 세션(보관됨) — 2026-08-07, 2026-11-26
- Photo 세션 — 2026-11-26 ~ 12-14 (Project Photo 경로 표시, 공동 운영 규칙)
- QR 세션 — 2026-11-30 ~ 12-14 (`receiving-packing`, `qr-lookup`, JP 공간 docname)
- PBM (Project Billing Master) 세션 — 2026-11-30 ~ 12-14 (BOM Creator 페이지 docname, `hinge-auto-assignment`)
- Formula Library 세션 — 2026-10-16 ~ 12-14 (`formula-library` 구성)
- eClestra Main 세션 — 2026-12-03 ~ 12-14 (What's New 탭)
- Sales Order 세션 — 2026-12-03 ~ 12-14 (위키 수정 요청)
