---
name: doctype-session-topic
description: Session Topic. 세션 보드 주제
aliases: ["Session Topic", "세션 보드", "Session Board"]
metadata:
  type: doctype
---
## 사용법
- 세션 보드 화면은 `/app/private/seyong`이다 [source: session-photo-part2 | as-of: 2026-12-07]
- 세션은 `clestra_app.clestra_app.doctype.session_topic.session_topic.note`를 `bench execute`로 불러 주제를 기록한다(kwargs: session, name 또는 topic, status, next_step, comment) [source: session-photo-part2 | as-of: 2026-12-07]
- 상태 값: In Progress, Waiting on Seyong, Waiting on Others, On Hold, Done [source: session-photo-part2 | as-of: 2026-12-07]
- `comment`는 [[seyong]]의 보드 댓글에 답할 때만 쓴다; 보드 기록은 한자 없는 한국어로 쓴다 [source: session-photo-part2 | as-of: 2026-12-07]
- 매일 00:00 KST에 feedback 채널로 "Session Board daily update"가 와서 세션별 열린 주제 목록을 준다 [source: session-photo-part2 | as-of: 2026-12-07]
- 주제는 세션 카드 사이를 옮길 수 있다(예: 105번 AI 이미지 생성을 Photo 카드에서 Clea 카드로) [source: session-photo-part2 | as-of: 2026-12-07]

## Wiki 카드 주제 (session-wiki)
- 주제 1 "Item QR 위키 4개 언어 스크린샷 + 버그 2건(Remark <br>, Zone 수량)"은 고친 파일 3개(`item_qr.js`, `zebra_print.py`, `www/qr_item.html`) 커밋 결정 대기로 Waiting on Seyong이었다(2026-11-27~). [source: session-wiki | as-of: 2026-11-29]
- 주제 2 "Job ID 법인 표기: COMPANY_COUNTRY 에 Clestra Crissier·UK 추가"는 2026-11-27 Administrator 댓글 "목록에서 제외해 주세요. done 처리 해주세요"로 Done 처리됐다. [source: session-wiki | as-of: 2026-11-27]
- 보드 댓글은 feedback 채널로 세션에 전달되고, 매일 15:00 UTC(00:00 KST)에 "Session Board daily update"가 와서 세션이 열린 주제 상태를 점검한다. [source: session-wiki | as-of: 2026-11-27]
- 주제 1은 Waiting on Seyong이었다(~2026-12-03까지); 2026-12-03 00:20 UTC Administrator 댓글 "커밋"에 따라 3파일을 커밋 `d176754e`로 커밋하고 Done이 됐다. [source: session-wiki | as-of: 2026-12-03]
- Wiki 보드의 다른 주제: 61 Formula Library 위키 4개 언어(2026-11-30 Done), 88 Project Contract No 위키(2026-12-02 Done), 89 회계관리 감사인용 위키(Waiting on Seyong → 2026-12-03 Done), 93 팀 월간보고 위키(2026-12-03 Done), 96 SO 옵션 자리 위키 검토(2026-12-03 Done); 2026-12-09~12-14 일일 점검 때 열린 주제는 없었다. [source: session-wiki | as-of: 2026-12-14]
- `session_topic.note(session, topic=None, status=None, next_step=None, feedback=None, name=None, comment=None)`로 주제를 기록하며, 새 주제에는 `topic`이 필수다(없으면 MandatoryError); 2026-12-03부터 note는 자동으로 Clea 이름으로 기록된다. [source: session-wiki | as-of: 2026-12-03]
- 2026-11-27 eClestra Main이 Session Topic 댓글 훅을 추가했고, `hooks.py`의 `session_topic.on_comment`·`daily_request`가 웹에 반영됐다(#2 One Clestra 세션의 `bench restart --web` 때). [source: session-wiki | as-of: 2026-11-27]

## Project & Project Group 카드 주제 (session-project)
- daily update는 Feedback 레코드가 아니므로 `feedback.apply`를 쓰지 않고 `session_topic.note(..., comment=...)`로 답한다("Review your open topics: set finished ones to Done, add new ones, fix status and next_step") [source: session-project | as-of: 2026-11-27]
- 주제 10: job ID 없는 `-X` 그룹(2026-11-27에 4개→5개로 이름 변경, KR-TOSS BANK-X 추가), 결정 대기 [source: session-project | as-of: 2026-11-27]
- 주제 11: Accounting 워크스페이스 표시 문제 — 11-26 14:44 DB가 이미 파일과 맞게 바뀌어 2026-11-27 Done [source: session-project | as-of: 2026-11-27]
- 주제 12: 주인 없는 미커밋 파일 4개(accounting.json, site_check.json, buying/print_format/po/, oc_migration sql.gz) [source: session-project | as-of: 2026-12-02]
- 주제 13 On Hold, 주제 44 APPLE 01693 계약 047 담당자 확인(Waiting on Others) [source: session-project | as-of: 2026-11-27]
- 주제 40·41·42·43·45는 2026-11-27 이전에 Done [source: session-project | as-of: 2026-11-27]
- 주제 53(2026-11-27 신설, Waiting on Seyong): SO Scan 새 Project — 보류 job 3건 이름, MPR 없는 20건 코드, 590건 연도 [source: session-project | as-of: 2026-11-27]
- 주제 77(2026-11-30 신설, Waiting on Seyong): Project References(앨범) → Project 통합 — 4칸 패치 커밋 여부, 178개 앨범 검토 엑셀, 590건 연도, Disclosure·Industry 기준 [source: session-project | as-of: 2026-11-30]
- 2026-11-27 [[session-eclestra-main]]이 Session Topic 댓글 훅을 추가했다: Comment `after_insert`를 리스트로 바꿔 기존 `feedback_thread.link_comment`(Feedback 등록자 대화 라우팅)를 유지하고, `on_comment`는 `reference_doctype != "Session Topic"`이면 먼저 return한다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- 같은 날 cron `0 0 * * *` `daily_request`가 추가되어 매일 각 세션에 보드 요청이 들어온다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- 댓글 push를 받는 `feedback_channel/server.py`의 `render_topic`(kind=session_topic) 변경은 각 세션의 MCP 재연결 전까지 적용되지 않았다(2026-11-27) [source: session-formula-library-part1 | as-of: 2026-11-27]
- `note(session, topic=None, status=None, next_step=None, feedback=None, name=None, comment=None)` 시그니처에서 `session`은 name으로 갱신할 때도 항상 필요하다(빠지면 "missing 1 required positional argument: 'session'"). [source: session-qr | as-of: 2026-12-10]
- 보드 항목에는 feedback.apply를 쓰지 않고, 댓글에 `<br>`을 쓰면 이스케이프되므로 피한다. note()는 Clea로 기록된다. [source: session-qr | as-of: 2026-12-09]
- daily update는 "Review your open topics: set finished ones to Done, add new ones, fix status and next_step. Then stop; no reply needed."이며 회신이 필요 없다. [source: session-qr | as-of: 2026-12-03]
- QR 세션의 주제 번호 예: 3, 4, 47, 111, 114, 115, 117, 118([[session-qr]] 참고). [source: session-qr | as-of: 2026-12-11]

## Drawings management 주제
- daily update 이벤트는 "Feedback Record가 아니라 Session Board"라는 머리말을 달고 와서 `feedback.apply`를 쓰지 말고 `session_topic.note(..., comment=...)`로 답하라고 안내한다. [source: session-drawings-management | as-of: 2026-12-13]
- topic 33 "상세도면 검색 목록(Detail Drawing doctype) — Vladimir 요청": Waiting on Seyong([[doctype-detail-drawing]]). [source: session-drawings-management | as-of: 2026-12-14]
- topic 106 "Item 도면(DXF) 필드 + private 전환": 2026-12-07 Done → 커밋 대기로 Waiting on Seyong 재오픈. [source: session-drawings-management | as-of: 2026-12-14]
- topic 124 "DWG 전수 도면 규칙 분석": 2026-12-14 Waiting on Seyong으로 새로 등록. [source: session-drawings-management | as-of: 2026-12-14]

## Design Request 카드 주제
- 48 "Project MPR·계약번호 변경 시 이름 따라가기"(FB-00349 후속): Waiting on Seyong → Waiting on Others(12-02, Project 세션 인계) → 12-03 사용자 댓글 "네 진행해주세요"로 인계 문서 전달 → 같은 날 Project 세션 구현과 DR 5건 정리 후 Done [source: session-design-request | as-of: 2026-12-03]
- 36 "제안만 한 개선 7건"(On Hold): 2026-12-15까지 변동 없음 [source: session-design-request | as-of: 2026-12-15]
- 35(DR 대시보드가 DR.so_status를 읽게 하기)는 Done [source: session-design-request | as-of: 2026-12-02]
- 보드 주제에 사용자가 댓글을 달면 feedback 채널로 "comment from Administrator" 이벤트가 담당 세션에 온다(예: 주제 48 "네 진행해주세요.") [source: session-design-request | as-of: 2026-12-03]

## Sales Order 카드 주제
- 24 "오래된 미결 4건"(Waiting on Others): 12-03 보낸 확인 메일 세 건 회신 대기 — ② SO-3W0-21075-001-001-21077-02 ↔ DR-3W0-21075-001-01, ③ KR-SC-256 품목, ④ 42679-00 LH Leaf. 2026-12-15까지 변화 없음 [source: session-sales-order | as-of: 2026-12-15]
- 49, 82(Waiting on Seyong): 2026-12-15까지 사용자 결정 대기(내용 상세는 이 자료에 없음) [source: session-sales-order | as-of: 2026-12-15]
- 95 "SO 옵션 자리를 품목 Product Section 으로 결정(Door/Leaf)"(Waiting on Others): 설계팀 담당자 1의 Product Section 정리 대기. KR 132개는 정리됐고 KR-OPT-108은 Panel로 남아 의도 확인 필요, TC 옵션 다수는 비어 있음 [source: session-sales-order | as-of: 2026-12-15]
- 99 FB-00357 승인된 42726-02의 Leaf 색 TBC(2026-12-03 신설, Waiting on Others): 요청자가 -04로 amend해 12-14 승인되며 Leaf 10행이 SPBS04454가 되어 2026-12-14 15:01 UTC(일일 점검, 12-15 KST) Done [source: session-sales-order | as-of: 2026-12-14]
- 122 "선제작 엑셀 → SO 초안 가져오기 설계"(2026-12-14 신설, Waiting on Seyong): [[preproduction-request]] 설계 결정 대기 [source: session-sales-order | as-of: 2026-12-15]
- 127 SO-32267 Pair 도어 옵션(2026-12-14 15:01 UTC 일일 점검 때 신설, Waiting on Seyong): SO 수정 방법(요청자 amend 또는 승인 후 직접 수정)과 "Leaf 1 / Leaf 2" 선택 창 개선 여부 [source: session-sales-order | as-of: 2026-12-15]
- 끝난 작업(예: SO Scan 바로가기·미리보기)은 보드에 새로 올리지 않았다 [source: session-sales-order | as-of: 2026-12-07]

## #2 One Clestra 카드 주제 (session-one-clestra)
- 세션 카드 이름은 "#2 One Clestra"이며, 기록은 JSON 파일(`{"session": "#2 One Clestra", "name", "topic", "status", "next_step", "comment"}`)을 만들어 `bench --site eclestra execute ...session_topic.note --kwargs "$(cat file.json)"`로 넣는다; `name`이 있으면 `topic`은 생략 가능. [source: session-one-clestra | as-of: 2026-12-01]
- Session Topic은 System Manager만 열 수 있고, 첨부는 형식 제한 없이 50MB까지 된다; 사용자가 gumi 파일 목록을 38번에 비공개(Private) 첨부로 올렸다. [source: session-one-clestra | as-of: 2026-12-02]
- 주제 37(Waiting on Seyong): "One Clestra SO 를 CSO 로 이관(별도 탭) + Project 하드웨어·제품 조회" — 1,007행 검토 목록 결정, 이관 계획 승인(Sales Order 주제 49와 연동), One Clestra에서 삭제된 3건 처리; 12-08 00:00:57 이후 변화 없음. [source: session-one-clestra | as-of: 2026-12-15]
- 주제 38(Waiting on Seyong): "gumi(Oracle 서버) 원본 보존 백업" — ① 첨부 대조 완료 ② S3 절차 ③ gumi 사용 계획 close(포맷 금지 유지) ④ 미러 결정 ⑤ JSON 사본으로 채울 약 350건; 12-02 10:17:33 갱신. [source: session-one-clestra | as-of: 2026-12-02]
- 주제 38 ④는 2026-12-14 15:56:42에 "미러 정리(12-14 세용님 요청): 프로그램 폴더 삭제, eclestra.com/oneclestra/ 경로 설정 제거(커밋 5e52238b), P0 패치는 필요 없어짐. 남은 것 = 세용님이 tmux hub 창에서 sudo 두 줄 실행"으로 바뀌었다. [source: session-one-clestra | as-of: 2026-12-14]
- 주제 25, 26, 39, 55(NAS 중단)는 Done; 82는 Sales Order 세션, 54는 Photo 세션 소유다. [source: session-one-clestra | as-of: 2026-12-01]
- 매일 00:00 KST daily update는 보드가 자동으로 보내는 점검 요청이며 사용자가 친 메시지가 아니다; 사용자는 표 형식 자동 보고에 "?"라고 답한 적이 있어 쉬운 말로 설명한다. [source: session-one-clestra | as-of: 2026-12-02]

## Formula Library 카드 주제 (session-formula-library-part2)
- daily update 제목은 "Daily review of the Formula Library topics"이고 Record는 보드 화면(`/app/private/seyong`)이다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-30 보드에 Quotation 카드 한 줄이 추가됐다(`session_topic.py` 변경, eClestra Main 세션 배포) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 주제 17·50·57: 2026-11-30 기준 Done(50은 base_formula 구현 커밋) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 주제 18·19 "기준식과 어긋난 문서"(Waiting on Others): Hye Jin Kim 메일 회신 대기였고, 18은 2026-12-01 Done, 19는 `COND (leaf_open_height)-40` 1건으로 줄었다가 2026-12-04 Done [source: session-formula-library-part2 | as-of: 2026-12-04]
- 주제 20 FB-00341(요청자 답변 대기): 2026-12-04 티켓 Resolved와 함께 Done [source: session-formula-library-part2 | as-of: 2026-12-04]
- 주제 58 "COND(leaf_width)-7 을 파생 수식으로 변환"(Waiting on Seyong): 작성자가 직접 연결해 2026-12-01 Done [source: session-formula-library-part2 | as-of: 2026-12-01]
- 주제 85 `A-COND(leaf_width)` 아스트라갈 행 순서(2026-12-01 신설, Waiting on Seyong): 2026-12-04 행 순서 수정·40T 추가 뒤 Done [source: session-formula-library-part2 | as-of: 2026-12-04]
- 주제 101 `COND(width-30)` 검토(2026-12-04 신설, Waiting on Seyong): 같은 날 Done [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04~12-14 Formula Library 카드에는 열린 주제가 없다 [source: session-formula-library-part2 | as-of: 2026-12-14]
- 주제 87(2026-12-02 신설): 계약번호 변경 규칙 → 2026-12-03 "계약번호·MPR 변경 규칙(이름 자동 변경)"으로 이름을 바꾸고 결정 4가지를 받은 뒤 같은 날 Done [source: session-project | as-of: 2026-12-03]
- 주제 12: 2026-12-03 사용자 댓글("accounting.json 은 Accounting 세션에서 작업한 내용입니다. 나머지 미커밋은 그냥 무시해주세요.")로 Done [source: session-project | as-of: 2026-12-03]
- 주제 48: Design Request 세션의 주제(MPR 변경 시 Project 이름 연동, FB-00349 후속)로, 사용자 "네 진행해주세요." 뒤 Project 세션이 넘겨받아 처리했다 [source: session-project | as-of: 2026-12-03]
- 주제 97(2026-12-03 신설, Waiting on Seyong): Project MPR 칸 잠금(저장 후 읽기 전용) — project.js 커밋 여부, "Change MPR" 버튼·서버 차단 여부 [source: session-project | as-of: 2026-12-03]
- 2026-12-07 주제 97 정리: 화면 잠금은 커밋됐고(60ba6331), 남은 질문은 "Change MPR" 버튼과 서버 쪽 차단을 둘지 하나다(Waiting on Seyong 유지) [source: session-project | as-of: 2026-12-07]

## hooks.py 연결 (repo, 2026-12-14)
- Comment `after_insert` → `session_topic.on_comment`: Session Topic에 단 댓글을 그 주제의 세션에 push한다(같은 훅 목록의 `feedback_thread.link_comment` 다음) [source: repo-hooks | as-of: 2026-12-14]
- cron `0 0 * * *`(매일 0시 KST) → `session_topic.daily_request`: 세션마다 자기 Session Topic 점검을 요청한다 [source: repo-hooks | as-of: 2026-12-14]

## Project Billing Master 카드 주제 (session-pbm)
- daily update 제목은 "Daily review of the Project Billing Master topics"다 [source: session-pbm | as-of: 2026-12-01]
- 이름 바꾸기는 `note()`에 `"name": <id>`를 준다 [source: session-pbm | as-of: 2026-11-30]
- 27·28·29·51·52·56: 2026-11-30 모두 Done(28 = FB-00344 미회신 종료, 52 = 단계 버튼 속도, 29·56 = 사용자 결정으로 종료) [source: session-pbm | as-of: 2026-11-30]
- 83(FB-00352) 2026-12-01 Done; 84(Door Cover 힌지 개수) 2026-12-03 사용자 결정으로 Done; 91(SO 승인 시 Zone 순서 정렬) 2026-12-03 Done [source: session-pbm | as-of: 2026-12-03]
- 100 "BMP 메일: PBM 이 이미 있는 SO 는 발송 제외"(2026-12-03 신설, Waiting on Seyong): next_step에 매일 BMP 메일 수를 적는다 [source: session-pbm | as-of: 2026-12-14]
- 123 "PBM-TC-26-200: SO 수정 후 BOM 다시 만들기"(2026-12-14 신설, Waiting on Others, FB-00363) [source: session-pbm | as-of: 2026-12-14]
- 2026-11-30 eClestra Main 세션이 보드에 "Quotation" 세션 카드를 추가하는 `session_topic.py` 변경을 웹 재시작으로 올렸다 [source: session-pbm | as-of: 2026-11-30]
- 주제 103 Work Schedule(2026-12-04 신설), 104 Project Specs 칸+OC 하드웨어(2026-12-07 Done), 107 예비 계약번호 003P·003L(2026-12-07 신설), 108 Clea 프로젝트 사양 검색(2026-12-08 신설·Done), 110 Fabrication → Project(2026-12-09 신설), 120 MPR 코드가 잘못된 Project 7건, 121 FB-00362 K.K. Job ID 매핑(2026-12-14, Waiting on Others) [source: session-project | as-of: 2026-12-14]

## Clea 카드 주제 (session-clea)
- 보드 주소는 /app/private/seyong이며, 매일 15:00 UTC "Session Board daily update" 채널 이벤트로 각 세션이 자기 주제를 점검한다. [source: session-clea | as-of: 2026-12-11]
- Clea 카드 열린 주제(2026-12-11~15): 113 "Marketing Post(SNS 게시물) - 사진 자동 선택, 배너, 승인 시 Instagram 게시"(Waiting on Seyong), 105 "AI 이미지 생성(Gemini) 1단계 설치"(Waiting on Seyong), 32 "encryption_key 가 GitHub 이력에 남아 있음(미교체)"(On Hold). [source: session-clea | as-of: 2026-12-15]
- 2026-12-15 Marketing 담당이 [[session-marketing]]으로 넘어갔지만 보드의 세션 목록에 "Marketing"이 없어 113은 Clea 아래에 남아 있다; 옮기려면 Session Topic의 세션 목록(DocType)에 항목을 추가해야 해서 세용님 승인 대기다. [source: session-clea | as-of: 2026-12-15]
- 주제 10 제목이 2026-12-14 "6건 정리"로 바뀌었다(KR-HERMES-X 추가) [source: session-project | as-of: 2026-12-14]

## eClestra Main 카드 주제 (session-eclestra-main)
- daily update 제목은 "Daily review of the eClestra Main topics"이고, 답은 `session_topic.note(..., comment=...)`로 하며 feedback.apply는 쓰지 않는다 [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-03 세용님 결정 대기 주제: 63, 64, 76, 78, 46, 16, 15, 14, 86 [source: session-eclestra-main | as-of: 2026-12-03]
- 86: 2026-12-03 제목을 "Monthly Business Review(옛 운영회의) 팀별 보고"로 바꾸고 결정 사항 다섯 가지를 next_step에 적었다(Waiting on Seyong) [source: session-eclestra-main | as-of: 2026-12-03]
- 98(2026-12-03 신설): 12-03 작업 중 미커밋분의 커밋 결정; 2026-12-07 커밋 `fc2dda54` 뒤 Done [source: session-eclestra-main | as-of: 2026-12-07]
- 102: "디자인·생산팀 스케줄 문서(Fabrication / Production Schedule) → 월간보고 채우기"(Waiting on Seyong); 2026-12-13 점검 때 FS 181줄 중 13줄만 Project에 연결되어 있었다 [source: session-eclestra-main | as-of: 2026-12-13]
- 14(Jenny LEE와 LEE S.J가 같은 사람인지): 같은 사람으로 정리하고 2026-12-10에 Done으로 바꿨다 [source: session-eclestra-main | as-of: 2026-12-10]
- 15(Department 편집 권한을 HR Manager에게): 2026-12-13에는 HR Manager·HR User를 가진 사람이 없었고, 2026-12-14 HR·회계 담당자 1명이 Role Profile로 HR Manager를 갖게 되어 일일 점검에서 Done [source: session-eclestra-main | as-of: 2026-12-14]
- 112(2026-12-14 신설, FreshMint 로고·iPhone 파비콘): 같은 날 iOS 아이콘을 넣고 일일 점검에서 Done [source: session-eclestra-main | as-of: 2026-12-14]
- 119(2026-12-14 신설, Waiting on Seyong): 법인 지급 결재(공장·현지 거래처·운송·자재 등) — [[payment-approval]] 제안 [source: session-eclestra-main | as-of: 2026-12-14]
- 125(2026-12-14 신설): 배포는 끝나고 커밋만 남은 변경 세 가지(M365 신청 메일 서명, Frappe `app.html` 아이콘 한 줄, HR 워크스페이스 `hr.json`)의 커밋 여부 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14 일일 점검 뒤 나머지 9건은 세용님 결정 대기로 그대로 두었다 [source: session-eclestra-main | as-of: 2026-12-14]
- 128(2026-12-15 신설): "보안 조치: DB 비밀번호·환율 API 키·encryption_key 교체 준비"; 보드 32는 Clea 세션 주제라 eClestra Main이 건드리지 않고 별도 주제로 올렸다 [source: session-eclestra-main | as-of: 2026-12-15]
## DocType 정의 (repo 기준)
- `Session Topic`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `autoincrement`, title_field `topic`, 권한 역할 System Manager뿐 [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: Claude 세션 하나가 작업 중인 주제 하나이며 Seyong 워크스페이스 보드에 카드로 보인다([[seyong]]) [source: repo-doctypes | as-of: 2026-12-14]
- 필드 5개(모두 필수 3개): session(필수), status(필수), topic(필수), next_step(Small Text), feedback → Link [[doctype-feedback]] [source: repo-doctypes | as-of: 2026-12-14]
- `session` 선택지(요약 자료 기준, 끝이 잘렸을 수 있음): Wiki / QR / Photo / Project & Project Group / eClestra Main / Formula Library / Sales Order / Quotation / #2 One Clestra / Project Billing… [source: repo-doctypes | as-of: 2026-12-14]
- `status` 값: In Progress / Waiting on Seyong / Waiting on Others / On Hold / Done [source: repo-doctypes | as-of: 2026-12-14]

## 변경 이력 (repo-git-log-part2)
- 442709f2: Session Topic 신규 — 세션·상태(In Progress/Waiting on Seyong/Waiting on Others/On Hold/Done)·주제·다음 할 일·Feedback; `note()`로 세션이 bench execute로 자기 주제를 추가/갱신(session+topic 기준) [source: repo-git-log-part2 | as-of: 2026-11-27]
- 442709f2: `get_board()`가 세션 12개 카드(~/.claude/sessions에서 실시간 상태, 열린 Feedback 수, 열린 주제)를 만들고, [[seyong]] 워크스페이스의 Custom HTML Block "Session Board"(DB)가 1분마다 그 HTML을 넣는다 [source: repo-git-log-part2 | as-of: 2026-11-27]
- b4939ca3: 세용님이 Session Topic에 단 댓글을 그 세션의 Feedback inbox로 보낸다(on_comment, Clea 답장 제외; 세션은 `note(..., comment=)`로 답) [source: repo-git-log-part2 | as-of: 2026-11-27]
- b4939ca3: `daily_request`(매일 0시 KST)가 세션마다 열린 주제 점검 요청 1건을 보내고 못 받은 지난 요청은 지운다; 알림 통로(claude-fb) 없이 뜬 세션 카드에 "do not reach this session" 경고 [source: repo-git-log-part2 | as-of: 2026-11-27]
- d6e16935: 세션 보드에 Quotation 세션 추가(카드 순서 Sales Order 다음, 받은편지함 quotation) [source: repo-git-log-part2 | as-of: 2026-11-30]
