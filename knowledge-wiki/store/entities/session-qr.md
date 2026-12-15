---
name: session-qr
description: Claude Code 작업 세션 "QR". eClestra의 QR·포장 영역(Packing QR, Packing Package, QR Label, Print Group, Item QR, Zebra 라벨, /pack)을 맡아 Taicang 현장 요청을 진단·수정하고 다른 세션의 재시작 통보를 검토하는 세션
aliases: ["QR 세션", "QR", "QR [140a32]", "tmux qr"]
metadata:
  type: workstream
---
## Current picture
- QR 세션은 [[eclestra]] `clestra_app`의 QR·포장 영역([[doctype-packing-qr]], [[doctype-packing-package]], [[doctype-qr-label]], [[doctype-print-group]], [[doctype-item-qr]], Zebra 라벨, [[pack-page]])을 맡는다. [source: session-qr | as-of: 2026-12-09]
- 기록 기간은 2026-12-02 ~ 2026-12-15이며 실제 개발은 12-09~12-10에 몰려 있다. [source: session-qr | as-of: 2026-12-15]
- 12-10까지의 수정(프린터 회사 선택, 태블릿 체크박스, 팔레트 QR 소실, Scan pallet, Scan Add)은 모두 origin/main에 push됐다. [source: session-qr | as-of: 2026-12-10]
- 2026-12-14 기준 열린 QR 주제는 116(Taicang 태블릿 스캔 글자가 한자로 바뀜, Waiting on Others)과 4(개선 제안 4건, On Hold) 두 개다. [source: session-qr | as-of: 2026-12-14]
- 현장 확인 대기: Honeywell 1472g의 QR 읽기, 태블릿 체크박스 실기기 확인([[honeywell-voyager-1472g]]). [source: session-qr | as-of: 2026-12-10]
- 시험은 운영 DB에 쓰지 않게 모든 쓰기를 stub하고, ZPL 렌더링에 외부 서비스를 쓰지 않는다. [source: session-qr | as-of: 2026-12-10]
- 다른 절: 범위·기간, 통보 검토 역할, 주요 산출물(커밋), 12-10 추가 산출물, 세션 보드 주제 경과, 결정·작업 규칙, 상태, 미결. [source: session-qr | as-of: 2026-12-15]

## 범위·기간
- QR 세션은 [[eclestra]] `clestra_app`의 QR·포장 영역([[doctype-packing-qr]], [[doctype-packing-package]], [[doctype-qr-label]], [[doctype-print-group]], [[doctype-item-qr]], Zebra 라벨 인쇄, [[pack-page]])을 맡는 Claude Code 작업 세션이다(tmux 창 `qr`, 세션 보드 이름 "QR"). [source: session-qr | as-of: 2026-12-09]
- 사용자 [[seyong]](유일한 IT 담당)이 [[taicang-factory]] 현장([[freddy]], [[alvin]] 등)의 요청을 전달하고, 세션은 진단·수정·운영 반영과 Teams 형식 답장 초안을 맡는다. [source: session-qr | as-of: 2026-12-10]
- 이 자료가 다루는 기간은 2026-12-02 ~ 2026-12-15이다(실제 개발 작업은 12-09~12-10에 몰려 있고, 나머지는 통보 검토와 보드 갱신). [source: session-qr | as-of: 2026-12-15]
- 이 세션이 권한을 맡는 doctype은 Packing QR, Packing Package, QR Label, Print Group 네 개다(eClestra Main이 Custom DocPerm으로 바꾼 27개 중). [source: session-qr | as-of: 2026-12-03]
- Taicang 방문 체크리스트(2026-08-09)는 현장에서 막히면 폰 Tailscale → mosh/tmux(`ccs qr`) → AWS의 Claude Code로 묻도록 적었다(터미널은 영어 권장). [source: repo-docs | as-of: 2026-08-09]

## 통보 검토 역할
- 턴 대부분은 다른 세션(eClestra Main, Project & Project Group, Sales Order, [[session-pbm]], Formula Library, [[session-clea]])의 재시작·HUP·reload-doc 사전 통보를 검토하고, 막아야 할 때만 회신하는 일이다. [source: session-qr | as-of: 2026-12-09]
- 통보 검토 절차: 가장 최근 gunicorn·워커 시작 시각(epoch 정렬) 이후 바뀐 .py를 찾아 문법(ast) 검사, 돌고 있는 migrate·reload-doc·build·backup 확인, RQ 워커 유휴 확인, reload-doc이면 DB DocField와 JSON 필드 비교·행 수 확인, 훅이면 대상 함수가 있고 실행되는지 확인한다([[session-protocol]]). [source: session-qr | as-of: 2026-12-09]
- 통보 검토 대상은 위 세션들 외에 Photo(12-11 Project Match HUP)와 Wiki(12-15 page_renderer HUP) 세션까지 넓어졌다. [source: session-qr | as-of: 2026-12-15]

## 주요 산출물(커밋)
- `47b564d6`(11-27): Packing QR on_trash 권한 구멍을 막은 커밋. [source: session-qr | as-of: 2026-12-03]
- `5852d6e7`: 포장 v26.11.26j(포장 화면 ± 버튼 태블릿 수정), 12-03 기준 원격에 이미 올라가 있었다. [source: session-qr | as-of: 2026-12-03]
- `d176754e`(12-03 00:21 UTC): QR 파일 3개(`item_qr.js`, `zebra_print.py`, `qr_item.html`)를 주인인 frappe-bench-f6 세션(tmux `wiki`)이 커밋했다. 미커밋 `zebra_print.py`는 11-26 상태로 이미 운영에 반영돼 있었다. [source: session-qr | as-of: 2026-12-03]
- `b46aad4a`(12-03): 포장 테스트 스크립트 5개(test_scan_candidates, test_package_status, test_billing_line, test_package_label, test_copy_package)가 Administrator 대신 Clea로 기록하도록 바꿨다. [source: session-qr | as-of: 2026-12-03]
- `fd429347`(12-09): Packing QR Quantity check의 헤더(커버) 판정 버그 수정, 12-09 06:23 UTC HUP로 운영 반영, origin/main push. [source: session-qr | as-of: 2026-12-09]
- `71f1e3be`(12-10): 팔레트 라벨 인쇄 프린터를 Project 회사가 아니라 Packing QR의 company로 고르게 수정. [source: session-qr | as-of: 2026-12-10]
- `e1cee106`(12-10): 태블릿에서 그리드 체크박스 탭이 끌기로 처리되던 문제를 모든 표에서 고침(`grid_touch_check_v4.js`, Sortable `fallbackTolerance` 8). [source: session-qr | as-of: 2026-12-10]
- `d3821c86`(12-10): 저장할 때 팔레트 QR 정보가 지워지던 버그 수정과 확인 스크립트 `test_pallet_tokens.py` 추가. [source: session-qr | as-of: 2026-12-10]
- `37426b83`(12-10): /pack에서 손 스캐너로 팔레트 QR을 찍는 "Scan pallet" 기능. [source: session-qr | as-of: 2026-12-10]
- `605f9dda`(12-10): 데스크 Packing QR 폼 Scan Add가 패키지 QR을 받아 고른 팔레트에 상자를 싣도록 수정. [source: session-qr | as-of: 2026-12-10]
- 12-10 기준 커밋 71f1e3be, e1cee106, d3821c86, 37426b83, 605f9dda는 모두 origin/main에 push됐다. [source: session-qr | as-of: 2026-12-10]

## 12-10 추가 산출물(커밋·위키)
- `18da0b80`: /pack 스캔 입력칸을 읽기 전용으로 바꿔 입력기를 피하려 했다(v26.12.10). 실제 태블릿에서 효과가 없어 `4a4fea2e`에서 되돌렸다. [source: session-qr | as-of: 2026-12-10]
- `4a4fea2e`(v26.12.10b): 스캔 값에 ASCII가 아닌 글자가 섞이면 처리하지 않고 중국어 입력기 전환 안내를 띄운다. 오류 창을 닫으면 스캔 칸으로 포커스를 되돌리는 처리는 18da0b80에서 남겼다. [source: session-qr | as-of: 2026-12-10]
- `556ee75e`: CHKK 같은 받는 쪽은 박스·팔레트를 보기만 하도록 /pack 보기 전용 모드와 `package_api._check_write` 가드, 확인 스크립트 `test_package_readonly.py`를 넣었다. [source: session-qr | as-of: 2026-12-10]
- `52bb4d08`(v26.12.10d): 팔레트 화면에서 상자 줄을 탭하면 그 상자를 연다. [source: session-qr | as-of: 2026-12-10]
- `890741c6`: 인쇄 형식 "Clestra Packing QR"의 `.c-size`에서 `white-space: nowrap`을 빼 긴 Size가 Qty·Color 칸을 덮지 않게 했다. [source: session-qr | as-of: 2026-12-10]
- 위키(DB, Clea 기록): 4개 언어 `receiving-packing`("포장 라벨 읽는 법 (수령 현장)")과 `qr-lookup`("QR로 조회하기") 페이지를 새로 만들었다([[eclestra-wiki]]). [source: session-qr | as-of: 2026-12-10]

## 세션 보드 주제 경과(QR, 결정 포함)
- 3번 "Packing ± 버튼 태블릿 수정(v26.11.26j)": Freddy가 태블릿에서 버튼이 잘 눌린다고 확인해 12-03 Done으로 닫았다. [source: session-qr | as-of: 2026-12-03]
- 4번 "제안만 한 개선 4건": PBM 재승인 없이 QR 라벨 다시 만들기 버튼, `_detail_print_maps` 역조회, print_group 없는 품목 5개, 중복 qr_token 58건. 세용님이 12-03 보류(On Hold)로 결정했다. [source: session-qr | as-of: 2026-12-03]
- 47번 "Packing QR on_trash 권한 구멍 — 삭제 이력 조사 여부": 세용님이 12-03 "아니오 진행하지 않겠습니다"로 조사하지 않기로 결정해 Done으로 닫았다. 권한 구멍 자체는 11-27 커밋 `47b564d6`에서 막혔다. [source: session-qr | as-of: 2026-12-03]
- 111번: Freddy의 Quantity check 결과(PPL-PROJ-1J0-30560-001-001-0106) — 가짜 부족은 버그 수정, 남은 일은 중복 나사를 한 상자에서 빼는 것. 12-09 Waiting on Seyong으로 등록했다. [source: session-qr | as-of: 2026-12-09]
- 111번은 12-10 15:28에 중복 나사(M4x8·M4x19)가 상자 #87에서 빠져 #60에만 남게 되어 12-10 Done이 됐다(~2026-12-10까지 Waiting on Seyong). [source: session-qr | as-of: 2026-12-10]
- 114번: 프린터 오류·태블릿 체크박스·팔레트 QR 소실 수정, 12-10 Done. [source: session-qr | as-of: 2026-12-10]
- 115번: 손 스캐너로 팔레트 QR 스캔(/pack Scan pallet)과 데스크 Scan Add 패키지 QR 수용, 12-10 Done. 현장 손 스캐너가 QR을 읽는지는 현장 확인 필요로 함께 기록했다. [source: session-qr | as-of: 2026-12-10]
- 116번 "Taicang 태블릿: 스캔건 글자가 중국어 입력기를 거쳐 한자로 바뀜": 12-10 등록, Waiting on Others. 현장이 태블릿 입력기를 영문으로 바꾸고 다시 시험해야 하며, 12-14 기준 12-10 약 17:00 이후 /pack 포장 기록이 없어 재시험 전이다. [source: session-qr | as-of: 2026-12-14]
- 117번 CHKK 보기 전용 처리와 위키 안내, 118번 포장 명세서 인쇄 Size 칸 겹침 수정: 둘 다 12-10 Done. [source: session-qr | as-of: 2026-12-10]

## 결정·작업 규칙(세션 기억)
- 테스트는 운영 DB에 쓰지 않게 모든 쓰기를 stub한다. 실제 Packing Package 쓰기 API를 부르는 테스트는 롤백이 있어도 자동 모드 분류기가 거부했다(12-10). [source: session-qr | as-of: 2026-12-10]
- ZPL 렌더링에 외부 서비스(Labelary)를 쓰지 않는다(사용자·프로젝트 정보 외부 전송 금지). [source: session-qr | as-of: 2026-12-10]
- 인쇄 형식 렌더 원본은 `html`이 아니라 `format_data`이며(custom_format=0), developer_mode에서 표준 Print Format을 저장하면 JSON이 자동 export된다. [source: session-qr | as-of: 2026-12-10]
- UI에 보이는 doctype·필드 `description`은 영어로, 코드 주석은 한국어 가능. 회사 자동 채움은 `frappe.defaults`가 아니라 `User.company`를 쓴다. [source: session-qr | as-of: 2026-12-09]
- 커밋은 명시 경로로(`git -c core.fileMode=false commit -- <paths>`, 새 파일은 먼저 `git add -- <file>`), 남의 변경(예: hooks.py 파일 모드 100644→100755)은 커밋하지 않는다. [source: session-qr | as-of: 2026-12-10]
- 사용자가 켠 상시 모드: PONYTAIL MODE(full) — YAGNI → 코드베이스 재사용 → 표준 라이브러리 → 플랫폼 기능 → 설치된 의존성 → 한 줄 → 최소 코드 순, 버그는 근본 원인, 추가보다 삭제, 복잡한 로직엔 실행 가능한 확인 하나를 남김; "stop ponytail"/"normal mode"로만 끈다. auto mode(가능하면 Bash로 작업)도 켜져 있다. [source: session-qr | as-of: 2026-12-09]
- 자동 모드 분류기가 scratch venv의 `pip install imageio-ffmpeg`를 거부했다("Undermining Oversight"). 서버에 ffmpeg가 없어 현장 영상은 headless Chromium에서 canvas에 그린 뒤 화면 캡처로 프레임을 봤다. [source: session-qr | as-of: 2026-12-10]
- `git stash` 복원은 불완전하다는 메모가 있어, 고치기 전 코드로 시험할 때는 임시 커밋을 선호한다. [source: session-qr | as-of: 2026-12-10]
- Playwright 시험 스크립트는 scratchpad `pw/` 하위 폴더에 두고, 시험용 로그인 세션은 끝나면 `frappe.sessions.delete_session(sid, reason=...)`로 닫는다. [source: session-qr | as-of: 2026-12-10]

## 상태(자료 끝, 2026-12-15)
- 열린 QR 주제는 116(Waiting on Others, 현장 입력기 전환 후 재시험)과 4(On Hold) 두 개다. [source: session-qr | as-of: 2026-12-14]
- 12-11 이 세션은 연결이 자꾸 끊겨 "Taicang Packing Reply" 아티팩트([[artifact-taicang-packing-reply]]) 새 버전 구독을 멈췄다. [source: session-qr | as-of: 2026-12-11]

## 미결
- 현장 확인 대기: Honeywell 1472g의 QR 읽기(메모장 시험), 태블릿 체크박스 실기기 확인. [source: session-qr | as-of: 2026-12-10]
- 12-15 Wiki 세션의 `page_renderer` 훅(비공개 지식 베이스 wiki-kb를 System Manager에게만) 반영에 대해, 이 훅이 /pack, /pkg, /pallet, /qr_item과 QR 위키 페이지 열람에 영향을 줄 수 있어 반영 뒤 확인을 제안했다([[wiki-kb]]). [source: session-qr | as-of: 2026-12-15]
