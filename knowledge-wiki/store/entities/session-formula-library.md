---
name: session-formula-library
description: Claude Code 작업 세션 "Formula Library". Formula Library 수식·조건식·변수 팔레트·린트와 FL Feedback을 맡은 워크스트림으로, Base Formula·has_any·문서 검토 기능을 만들고 사람이 저장한 수식을 검토한다
aliases: ["Formula Library 세션", "FL 세션"]
metadata:
  type: workstream
---
## Current picture
- 이 세션은 [[doctype-formula-library]] 하위 시스템(수식 코드, 조건식, door_frame·Leaf 속성 조건, BOM 수식, 변수 팔레트·린트)을 맡고, PBM 엔진 파일은 [[session-pbm]] 몫이라 읽기만 한다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 기록 범위: part1은 2026-11-09~11-30, part2는 2026-11-30~12-15다 [source: session-formula-library-part1 | as-of: 2026-11-30] [source: session-formula-library-part2 | as-of: 2026-12-15]
- 핵심 산출물: base_formula/derived_expression(FB-00339, 2026-11-27 배포, 29쌍 중 25건 변환, 커밋 b153764d), 2차 수식 동의 모델(f434f5d5)·빌더 영어화(200cceda, 11-30), has_any(62c42880)·문서 검토 기능(ed3d5dc3, 12-04) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04부터 사람이 저장한 FL 문서마다 검토 요청을 받아, 명백한 오류는 [[clea]]로 백업 후 고쳐 보고하고 결정이 필요한 것은 문서 댓글과 사용자 알림으로 처리한다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 작업 브랜치는 2026-12-07부터 `main`이다(그 전 zone-child-table-migration) [source: session-formula-library-part2 | as-of: 2026-12-07]
- 끝 상태(2026-12-15): Formula Library 쪽 미커밋 파일·열린 보드 토픽 없음; 다른 세션의 재시작 통보 확인과 매일 보드 점검만 한다 [source: session-formula-library-part2 | as-of: 2026-12-15]
- 사용자 응답 대기 제안: `width-30`(General)이 폭이 없을 때 빈 값이어야 하는지, "Leaf B에는 공급되지 않음" 문구 수정, 12-01~12-04 잘못 계산된 PBM·Sales Order 재계산 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 다른 절: 범위, 세션 규칙, 상시 업무, 주요 산출물(part1), 주요 산출물(part2), 주요 산출물(2026-12-04), 보드 토픽 상태, 브랜치·커밋 상태, 끝 시점 상태 [source: session-formula-library-part2 | as-of: 2026-12-15]

## 범위
- Formula Library 세션은 [[eclestra]]의 [[doctype-formula-library]] 하위 시스템(수식 코드, 조건식, door_frame·Leaf 속성 조건, BOM 수식, 수식 변수 팔레트·린트)을 맡는다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- part2는 2026-11-30부터 12월 초까지를 다룬다: Base Formula(파생 수식) 동의 모델 완성, 위키 안내, 빌더 영어화, [[hye-jin-kim]]의 수식 통합 이후 점검, 조건식 상담 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 세션은 Clestra ERPNext(Frappe v15) Formula Library 하위 시스템을 맡고 live site `eclestra`, 브랜치 `zone-child-table-migration`에서 작업했다(브랜치는 ~2026-12-07까지, 그 뒤 `main`) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 작업 위치는 frappe-bench의 live site `eclestra`, 당시 브랜치는 `zone-child-table-migration`이었다(~2026-12-07까지) [source: session-formula-library-part1 | as-of: 2026-11-10]
- PBM 엔진 파일(`project_billing_master.py`)은 [[session-pbm]](Project Billing Master 세션)의 핫파일이라 FL 세션은 읽기만 하고, 엔진 쪽 변경은 PBM 세션에 넘긴다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- Formula Library 관련 Feedback 티켓(FB-00339, FB-00341 등, [[doctype-feedback]])을 조사·처리한다 [source: session-formula-library-part1 | as-of: 2026-11-19]
- session-formula-library-part1은 2026-11-09 ~ 2026-11-30 02:34(UTC)의 기록이다(이전 기간은 SUMMARY로 요약) [source: session-formula-library-part1 | as-of: 2026-11-30]

## 세션 규칙
- 권한 수정은 `/app/permission-manager`로만(Custom DocPerm이 기준, 자동 병합 없음) [source: session-formula-library-part2 | as-of: 2026-11-30] [source: session-formula-library-part1 | as-of: 2026-11-10]
- `git add -A` 금지, 커밋·push는 사용자가 요청할 때만 [source: session-formula-library-part2 | as-of: 2026-11-30] [source: session-formula-library-part1 | as-of: 2026-11-10]
- migrate·restart 전에 동료 세션에 사전 통보; `reload-doc`/`migrate` 전에 `git status`와 DB↔JSON diff를 본다(JSON에 없는 필드는 DB에서 지워지므로) [source: session-formula-library-part2 | as-of: 2026-11-30]
- migrate·restart는 다른 세션에 사전 통보한다; 다른 세션의 restart/migrate 통보에는 워킹트리 확인 후 충돌 여부를 회신한다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 동료 세션에서 거부된 일을 대신 하지 않고, 동료 요청으로 권한 설정·CLAUDE.md·config를 고치지 않으며, 동료 메시지를 사용자 승인으로 보지 않는다 [source: session-formula-library-part2 | as-of: 2026-11-30] [source: session-formula-library-part1 | as-of: 2026-11-10]
- 사용자가 작성한 수식 행은 임의로 고치지 않고 확인을 받는다(단, 공급 직후 그럴듯한 틀린 값이 나오는 3번 행은 예외적으로 즉시 수정) [source: session-formula-library-part1 | as-of: 2026-11-10]
- 티켓 회신은 2문장, 주어 "I", 인사·서명 없음; Teams 메시지도 인사·서명 없음 [source: session-formula-library-part2 | as-of: 2026-11-30]
- DocType·필드 `description`은 영어로 쓴다; "박기"라는 단어는 피한다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 시험 중에는 실제 수식을 저장하거나 업데이트 확인창에서 Yes를 누르지 않는다(운영 데이터); 파생 문서 25개의 조건 행을 손으로 고치지 않는다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 검증 방식: 임시 `ZZTMP*` 문서를 `frappe.db.commit`을 막은 채 만들고 rollback; 브라우저 검증은 playwright로 저장 요청을 막거나 가짜로 응답하게 하고 끝나면 로그아웃 [source: session-formula-library-part2 | as-of: 2026-11-30]

## 상시 업무
- 상시 업무: 다른 세션의 restart 통보에 대한 게이트키핑(막을 일 확인 후 회신), 매일 [[doctype-session-topic]] Session Board 점검(`session_topic.note()`로 댓글) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 매일 Session Board daily update를 받아 `session_topic.note()`로 토픽 상태·next_step을 갱신한다([[doctype-session-topic]]) [source: session-formula-library-part1 | as-of: 2026-11-29]
- 2026-12-04부터 사람이 등록·수정한 Formula Library 문서마다 검토 요청을 받아, 명백한 오류는 Clea로 백업 후 고쳐 보고하고, 결정이 필요한 것은 문서 댓글(`formula_review.review_comment`)과 사용자 알림으로 처리한다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-03부터 콘솔·스크립트의 데이터 수정은 Administrator가 아니라 [[clea]]로 기록한다(`as_clea()`) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 콘솔 시험에서는 `frappe.log_error`를 무력화한다(Error Log가 MyISAM이라 rollback되지 않음); 파생 문서 조건 행은 손대지 않고 베이스를 고친다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 검토 요청 이벤트("Review Formula Library: <문서>")는 세션 메모리 `project_fl_review.md`(검토 체크리스트, 바로 고칠 것과 먼저 물을 것의 기준, 이름≠결과식은 문제 아님, `COND(width-30)` 이력)를 따르고, Session Board daily update는 `project_session_board.md`를 따라 `session_topic.note(..., comment=...)`로 답한다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- "값이 없으면 계산하지 않는다"는 규칙을 다른 문서에 일반 적용하기 전에는 먼저 묻는다(`COND(width-30)` 사례에서 성급히 쓴 메모리 규칙을 정정) [source: session-formula-library-part2 | as-of: 2026-12-04]

## 주요 산출물 (part1, 2026-11-09~11-30)
- Formula Library DocType에 변경 이력 추적(`track_changes=1`)을 켰다(이월된 사용자 요청, 커밋 85ff73b7 — part1 이전 기간 작업으로 11-10 SUMMARY에 완료로 기록; 이후 여러 동료 migrate·reload 뒤에도 DB·meta 모두 1로 유지됨을 확인) [source: session-formula-library-part1 | as-of: 2026-11-10]
- 결과식 허용 변수에 `open_width`/`open_height`를 추가해 저장 시 오탐 경고를 없앴다(커밋 4167d082) [source: session-formula-library-part1 | as-of: 2026-11-09]
- `COND (leaf_open_width)`가 `COND(leaf_width)`의 9개 속성 행과 1:1로 일치하고 `-271`만 붙은 형태임을 검증했다 [source: session-formula-library-part1 | as-of: 2026-11-09]
- Leaf Item 속성(`leaf_glazing` 등)을 수식 조건에서 쓰도록 PBM 세션에 공급 작업을 넘기고(PBM 커밋 f793b450), FL 쪽 변수 팔레트·린트를 반영했다(커밋 23ca2776) [source: session-formula-library-part1 | as-of: 2026-11-10]
- `COND (leaf_open_height)` 3번 행의 항상-참 버그(`== "All Glazed" or "Vision Light"`)를 `in [...]`로 직접 고쳤다(백업 보관 후) [source: session-formula-library-part1 | as-of: 2026-11-10]
- FB-00339(오프셋 문서 복제 문제)를 분석해 `base_formula` + `derived_expression` 템플릿 방식을 제안했다 [source: session-formula-library-part1 | as-of: 2026-11-19]
- FB-00341을 `Additional Details Required`로 바꾸고 미결 질문 2개를 요청자([[hye-jin-kim]])에게 돌렸다 [source: session-formula-library-part1 | as-of: 2026-11-19]
- 사용자 질문 "사용자에게 보낸 이메일의 회신은 어떻게 확인하나요?"에 Feedback 알림·메일 수신 구조와 수동 확인 경로를 답했다([[doctype-feedback]]) [source: session-formula-library-part1 | as-of: 2026-11-24]
- 2026-11-27 승인에 따라 Formula Library에 `base_formula`/`derived_expression`을 구현·배포하고(DocField 13→15) 오프셋 29쌍 중 25건을 파생 수식으로 변환했다; 3중 검증(수치 동치, PBM 하니스 336회 비교, Quotation 세션 스냅샷 대조) 모두 차이 0 [source: session-formula-library-part1 | as-of: 2026-11-27]
- 보류 4건 확인 메일을 작성자에게 보냈다(2026-11-27, 11-29까지 무응답) [source: session-formula-library-part1 | as-of: 2026-11-29]
- 2026-11-30 사용자 지시("50 커밋 진행해주세요")로 base_formula 구현을 커밋하고, Hye Jin Kim([[hye-jin-kim]]) 요청(“Conditions is required” 오류, 1차 수정 시 2차 업데이트 확인)에 대한 개선 3개 파일(`formula_library.py`, `.js`, `.json`)을 6개 세션 동의 후 배포해 `f434f5d5`로 커밋했다 [source: session-formula-library-part1 | as-of: 2026-11-30]
- 2026-11-30 사용자 지시로 Wiki 세션에 Base Formula 위키 페이지(4개 언어)를 요청하고 영문 초안의 기능 설명을 시험으로 확인했다([[eclestra-wiki]]) [source: session-formula-library-part1 | as-of: 2026-11-30]
- 동료 세션의 restart/reload/migrate 통보(2026-11-10~11-30 약 30건)를 게이트키핑하며 실제 위험(`site_check` 중복 폴더, MCP 자식 프로세스 미반영, 운영 DB에 쓰는 임시 스크립트, Patch Log 누락, SO Scan 권한 정본)을 잡았다([[server-operations]]) [source: session-formula-library-part1 | as-of: 2026-11-27]

## 주요 산출물 (part2, 2026-11-30~12-01)
- 토픽 50(이전에 미커밋이던 `formula_library.json`/`.py`의 base_formula 구현)을 커밋 `b153764d`로 커밋했다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- Base Formula가 있는 새 수식 저장 시 "Conditions is required" 오류를 고치고, 1차 수식 저장 뒤 2차 수식 업데이트를 묻는 동의 흐름을 넣었다(개선 3개 파일, 커밋 `f434f5d5`, 2026-11-30 02:28 UTC) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 수식 빌더의 연산자 그룹 이름·변수 툴팁을 Clestra Korea 외 사용자에게 영어로 보이게 `api/formula_helper.py`를 고치고 restart(02:52 UTC) 후 커밋 `200cceda`로 커밋했다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- [[session-wiki]]에 요청해 Formula Library 사용 안내 위키를 4개 언어(`wiki-{en,kr,cn,jp}/formula-library`)로 게시하게 했다; 처음엔 Base Formula 페이지, 이어 전체 사용법으로 확장 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 위키 영문 초안을 코드와 대조해 4건(Status, PBM Only, 미등록 변수 경고, 견적 수식 출처)을 바로잡게 했다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 사용자 요청으로 Base Formula 소개·변경 내용을 담은 영문 Teams 공지 문안을 썼다(인사·서명 없이) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-30 기준 Formula Library 작업 트리는 깨끗하고, 커밋은 `b153764d`, `f434f5d5`, `200cceda` 세 개다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- [[hye-jin-kim]]이 12-01에 leaf width 수식을 `A-COND(leaf_width)` 한 베이스로 통합한 뒤, 아스트라갈 행 순서 때문에 차감이 빠지는 문제를 찾아 보고했다(수식은 고치지 않음, 보드 토픽 85) [source: session-formula-library-part2 | as-of: 2026-12-01]
- 사용자의 조건식 질문(Half Glazing 행 순서)에 "위에서부터 처음 맞는 행" 규칙으로 행 순서를 바꾸라고 답하고 `penel_crh` 오타를 짚었다 [source: session-formula-library-part2 | as-of: 2026-12-04]

## 주요 산출물 (part2, 2026-12-04)
- `A-COND(leaf_open_height)` 오타(`penel_crh`→`panel_crh`)와 `A-COND(leaf_width)` 아스트라갈 행 순서·16행 40T 추가를 사용자 지시로 고쳤다(수정자 Clea, 백업 JSON 보관, 조합 비교 검증) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 수식 함수 `has_any`를 추가·배포(11:24 KST)하고 운영 베이스 5개 17행을 `has_any`로 변환, 파생 41개 갱신, PBM 메모리 시험으로 동작 확인(커밋 `62c42880`) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 사람이 Formula Library 문서를 등록·수정하면 이 세션으로 검토 요청이 오는 검토 기능(`formula_review.py`)을 만들어 배포(12:05 KST 무렵)하고 커밋 `ed3d5dc3`; 첫 실제 요청은 같은 날 [[hye-jin-kim]]의 `COND(width-30)` 저장이었다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 11-30 이후 수정된 조건식 문서 49개 중 베이스 7개(`A-COND` 4개, `A-COND(ph)`, `COND(((leaf_height+300)/1000)*1.1)*qty` 등)를 기준 검토해 공급되지 않는 변수·적용되지 않는 행이 없음을 확인했다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- FB-00341을 Resolved로 닫고 Leaf Glazing 조건 사용 가능·Half Glazing 도어의 Panel CRH 입력 확인을 회신했다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- [[session-wiki]]가 `has_any` 설명(예시, `&` 금지 문단, Sales Order·PBM 전용·Quotation 불가)을 4개 언어 위키에 반영했다 [source: session-formula-library-part2 | as-of: 2026-12-04]

## 보드 토픽 상태
- 세션 보드 토픽(part1): 18·19 작성자 메일 회신 대기(19 "기준식과 어긋난 문서 3건 맞추기"), 20 FB-00341 요청자 답변 대기, 50 formula_library 커밋(2026-11-30 Done) [source: session-formula-library-part1 | as-of: 2026-11-30]
- part1 끝 시점 상태: base_formula 구현·개선분 모두 커밋되어 Formula Library 미커밋 변경 없음; `COND(leaf_width)-7` 연결만 Hye Jin Kim([[hye-jin-kim]])의 10T 확인 대기; 보류 문서 질문·FB-00341 질문 무응답; 마지막 사용자 질문은 Confirm 창 한글 표시가 자동 번역인지 여부 [source: session-formula-library-part1 | as-of: 2026-11-30]
- 2026-11-30 기준: 50·57·17 Done; 18·19 Waiting on Others(Hye Jin Kim 회신 대기, 19는 "AL40T-80 C26, leaf_open_height-40" 2건으로 이름 변경); 58 "COND(leaf_width)-7 을 파생 수식으로 변환" Waiting on Seyong; 20(FB-00341) 요청자 답변 대기 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-12-01: [[hye-jin-kim]]이 직접 연결해 58·18을 Done으로 닫고, 19는 `COND (leaf_open_height)-40` 1건만 남겼으며, 새 토픽 85(`A-COND(leaf_width)` 아스트라갈 행 순서, Waiting on Seyong)를 올렸다 [source: session-formula-library-part2 | as-of: 2026-12-01]
- 2026-12-02 점검: 85·19·20 상태 그대로, 85는 [[hye-jin-kim]]에게 수정을 맡길지 세션이 고칠지 [[seyong]] 결정 대기 [source: session-formula-library-part2 | as-of: 2026-12-02]
- 2026-12-04: 85(아스트라갈 행 순서 수정·16행 40T 추가 후 Leaf B 오해 정정), 101(`COND(width-30)` 검토), 20(FB-00341 Resolved), 18·19·58 모두 Done; 열린 토픽 0 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04~12-14 매일 점검에서 열린 토픽 없음, 새로 올릴 작업 없음 [source: session-formula-library-part2 | as-of: 2026-12-14]

## 브랜치·커밋 상태
- 작업 브랜치는 `zone-child-table-migration`이었다(~2026-12-07까지); 2026-12-07부터 저장소가 `main`으로 바뀌어 그 브랜치에는 커밋하지 않는다 [source: session-formula-library-part2 | as-of: 2026-12-07]
- 2026-12-07 [[session-eclestra-main]]이 세용 요청으로 모든 세션에 미커밋 변경 커밋·`main` 푸시를 요청했다; FL 세션은 커밋할 것이 없었고 `62c42880`, `ed3d5dc3`은 이미 `origin/main`에 있었다 [source: session-formula-library-part2 | as-of: 2026-12-07]

## 끝 시점 상태 (2026-12-15)
- 2026-12-15 기준 Formula Library 쪽 미커밋 파일 없음, 열린 보드 토픽 없음; 세션은 다른 세션의 재시작 통보 확인과 매일 보드 점검만 하고 있다 [source: session-formula-library-part2 | as-of: 2026-12-15]
- 사용자 응답을 기다리는 제안(실행 안 함): `width-30`(General)이 폭이 없을 때 빈 값이어야 하는지(그렇다면 Conditional로 되돌림); 위키·빌더 툴팁의 "Leaf B에는 공급되지 않음" 문구 수정; 12-01~12-04에 잘못된 아스트라갈·Half Glazing 결과로 계산된 PBM·Sales Order 찾기·재계산 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-11 아티팩트 [[artifact-door-attribute-conditions]]와 [[artifact-formula-code-sets]]의 변경 감시 연결이 끊겼고, 진행 작업이 그 재게시에 의존하지 않아 다시 걸지 않았다 [source: session-formula-library-part2 | as-of: 2026-12-11]
- 2026-12-14 PBM 세션의 FB-00363 변경(`project_billing_master.py` 5줄) 통보 때 `has_any` import와 `safe_globals` 항목이 유지되는지 확인했다 [source: session-formula-library-part2 | as-of: 2026-12-14]
