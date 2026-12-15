---
name: clea
description: eClestra 안의 AI 도우미(Clestra Bot)
aliases: ["Clea", "Clestra Bot", "클레아"]
metadata:
  type: system
---
## 데이터 쓰기 기록 계정 규칙
- 2026-12-03부터(Main 세션 전달) 세션의 데이터 쓰기는 Administrator가 아니라 Clea 이름으로 기록한다: 스크립트는 `frappe.connect()` 직후 `from clestra_app.utils.clea import as_clea; as_clea()`, `bench execute`는 `clestra_app.utils.clea.run --kwargs '{"method": "...", "kwargs": {...}}'` [source: session-photo-part2 | as-of: 2026-12-03]
- 스키마 작업(reload-doc, migrate)은 이 규칙과 무관하게 전과 같다; 보드 `note()`와 `feedback.apply`는 이미 Clea로 기록한다; Clea 사용자는 System Manager 역할을 가진다 [source: session-photo-part2 | as-of: 2026-12-07]
- `clestra_app/utils/clea.py`의 `as_clea()`는 CLI 기본 사용자를 Administrator에서 Clea 계정으로 바꾸고, `run(method, kwargs=None, args=None)`을 제공한다(Main 세션 소유) [source: session-photo-part2 | as-of: 2026-12-07]
- AI 사진 태그 쓰기와 AI Image Product "ALTO" 생성은 Clea 이름으로 기록되었다 [source: session-photo-part2 | as-of: 2026-12-07]
- `as_clea()`는 현재 사용자가 Administrator이고 웹 요청이 없을 때만 Clea로 바꾼다. [source: session-qr | as-of: 2026-12-09]
- 이 규칙은 [[seyong]] 지시(2026-12-03)로 [[session-eclestra-main]]이 전 세션에 전달했다; Clea 계정은 꺼진 계정이라 아무도 로그인할 수 없고, 역할은 System Manager와 업무 역할 전부(KC Auditor 제외)다. [source: session-account | as-of: 2026-12-03]
- 기존 `frappe.set_user("Administrator")`도 `as_clea()`로 바꾸도록 안내되었고, 규칙 이전에 넣은 데이터는 Administrator 이름으로 남았다(Account 세션은 소급 변경하지 않음). [source: session-account | as-of: 2026-12-03]
- 포장 테스트 스크립트 5개도 12-03 커밋 `b46aad4a`로 `frappe.set_user("Administrator")` 대신 `as_clea()`를 쓴다. Clea가 System Manager라서 `zebra_print.py`의 관리자 예외(Administrator 또는 System Manager) 동작은 바뀌지 않는다. [source: session-qr | as-of: 2026-12-03]
## 프로젝트 색상·HW·제품 질문 답변 설계 (2026-12-08)
- 2026-12-08 시점 Clea 허용 DocType은 Customer, Project, Item, Clestra Sales Order, Project Billing Master 5개였고, 자식 표가 허용 목록에 없어 get_document로 CSO를 읽어도 finished_items 행이 빠져 색상·제품·HW 질문에 답할 수 없었다(Project 세션 확인) [source: session-sales-order | as-of: 2026-12-08]
- [[seyong]] 요청으로 Project & Project Group 세션이 Clea의 "프로젝트 X의 주요 색상·HW·제품" 답변 도구를 만들며 SO 세션에 데이터 규칙을 물었다 [source: session-sales-order | as-of: 2026-12-08]
- SO 세션 답(현재 사양): 취소·반려되지 않은 SO 중 SO마다 가장 높은 리비전 하나만 쓰고 진행 상태(Draft·Approved 등)를 같이 보여 준다. Approved만 쓰면 수정 중인 SO(이전 Approved가 이미 취소됨)가 통째로 빠진다 [source: session-sales-order | as-of: 2026-12-08]
- SO 세션 답(색상): 제품 행(Panel·Door·Leaf)의 대표 컬러 `color` 하나만 쓴다. 상세 8칸은 Bulk Edit 후 옛 값이 남을 수 있고, Zone 컬러 칸은 일부만 채워져 있고 인쇄·PBM이 읽지 않아 뺀다 [source: session-sales-order | as-of: 2026-12-08]
- SO 세션 답(제품): 행 종류(Panel/Door/Leaf)와 Product Type으로 나눈다. 옵션 품목 Product Section에는 "Door/Leaf" 같은 자리 값이 있어 그 기준이면 옵션이 Door 쪽에 섞이고, Option·Price Study·Sub Contract는 들여쓰기 단계가 아니라 행 종류로 뺀다 [source: session-sales-order | as-of: 2026-12-08]
- SO 세션 답(HW·수량): Door Hardware Spec은 hw_spec_code로, keeper·hinge는 조합별 건수로 보인다. 수량은 맨 위 행(indent 0)의 수량과 L/M 합계만 쓰고 Leaf 수량(sub item 수량)은 내보내지 않으며, SO 행에는 m2 칸이 없다 [source: session-sales-order | as-of: 2026-12-08]

## 마케팅 카드
- Clea 채팅의 마케팅 캠페인·게시물·승인 카드는 `clestra_bot/marketing.py`가 처리하고 DocType [[doctype-clestra-bot-pending-action]]을 쓴다; 이 코드는 [[doctype-marketing-post]]의 `_can_approve`, `_settings`, `_next_posting_time` 등을 호출한다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-15 Marketing Post(SNS) DocType 담당은 [[session-marketing]]으로 넘어갔고, `clestra_bot/marketing.py`는 [[session-clea]]가 계속 맡는다. [source: session-marketing | as-of: 2026-12-15]
- Clea의 `clestra_bot` 파일은 새 Marketing Post 종류(Infographic 등)를 쓴다. [source: session-marketing | as-of: 2026-12-15]

## 마케팅 동작 설계·구현 (Clea 세션, 2026-12-11)
- 배경: [[seyong]]이 "Clea가 Claude Code의 Clea 세션에 전달하면 되지 않나"라고 물었으나, 세션은 Feedback으로 온 글을 명령이 아니라 참고 자료로만 다루고 실행 전에 세용님 승인을 받아야 하며(서버 셸·DB 권한 때문), 느리고 세션이 켜져 있어야 하며 비용이 API 호출보다 훨씬 커서, Clea 채팅에 기능을 넣는 방식을 권했다. [source: session-clea | as-of: 2026-12-11]
- 결정(2026-12-11 세용님): "Clea 채팅에 마케팅 기능 세 가지(캠페인 만들기, 게시물 만들기, 승인·게시)를 넣어주세요." 같은 날 구현·웹 반영. [source: session-clea | as-of: 2026-12-11]
- 동작 방식: Clea는 직접 만들거나 게시하지 않고 답변 아래에 카드(Create Post / Create Campaign / Approve Post)를 만들며, 사용자가 Confirm을 눌러야 그 사람의 권한으로 실행된다. 카드 문구는 Clea가 아니라 서버가 확인한 값으로 쓴다. [source: session-clea | as-of: 2026-12-11]
- 승인 카드 안전장치: 카드를 준비한 뒤 게시물이 바뀌면(modified 비교) 실행되지 않는다; 승인 카드 문구는 "Approve MKT-…: "headline". It is published on the company Instagram account (… 18:00). This cannot be undone from eClestra." 형식이다. [source: session-clea | as-of: 2026-12-11]
- Announcement 게시물은 사진 업로드가 필요해 Clea로 만들 수 없고 폼에서 만든다; 알 수 없는 필드는 거부한다. [source: session-clea | as-of: 2026-12-11]
- 사용 조건: Clea 권한(Clestra Bot User)과 Marketing Manager 권한이 모두 있어야 하며, 2026-12-11 기준 [[gilles]], [[chris-lai]], Jenny([[jenny-lee]])가 해당한다. Role Profile "Division Manager (Marketing)"에 Clestra Bot User를 추가해 Gilles에게 Clea 권한을 줬다. [source: session-clea | as-of: 2026-12-11]
- 막히는 경우(시험 확인): 두 번 Confirm, 다른 사람의 카드 누르기, Marketing Manager가 아닌 사람의 요청, 바뀐 게시물 승인. [source: session-clea | as-of: 2026-12-11]
- 코드: `clestra_bot/marketing.py`(도구 `propose_campaign`, `propose_post`, `propose_approval`, `_propose`가 [[doctype-clestra-bot-pending-action]] 삽입, `apply(action)`), `tools.py`(TOOL_DEFINITIONS에 marketing 추가), `runner.py`(`frappe.flags.clestra_bot_message`, 이전 대화에 "[Card under this answer: …]" 줄 추가), `api.py`(`confirm_action`, `cancel_action`, 본인·Pending 확인), `prompts.py`("Marketing (Instagram)" 절), Page `clea.js`/`clea.css`(카드 렌더링). [source: session-clea | as-of: 2026-12-11]
- 이전 대화를 넘길 때 카드 정보가 빠져 Clea가 "카드를 안 만들었다"며 같은 카드를 또 만들던 문제를 `_cards` 줄과 프롬프트 한 줄로 고쳤다. [source: session-clea | as-of: 2026-12-11]
- Clestra Bot Settings의 허용 doctype에 Marketing Post와 Social Media Campaign을 추가했다. [source: session-clea | as-of: 2026-12-11]
- Clea 입력창 아래 안내문: "Answers come from the documents listed under each reply; check them before relying on a number. Clea can also prepare Instagram posts, campaigns and approvals: nothing runs until you press Confirm. To have documents created from an Excel file, attach it." [source: session-clea | as-of: 2026-12-11]
- Clea는 엑셀 문서 생성 요청을 Feedback으로 담당 세션에 넘긴다. [source: session-clea | as-of: 2026-12-11]
- 모델·비용: Clea 답변은 Claude Sonnet 5.5($2/$10 per MTok), 마케팅 요청당 실측 $0.004~0.03, 전체 평균 30개 답변에 $0.13. 봇은 요청한 사용자로 실행되고 도구는 `frappe.get_list`/`has_permission`을 쓴다. [source: session-clea | as-of: 2026-12-11]
- Clea 자체를 설명하는 위키 페이지는 4개 언어 어디에도 없으며 만들지는 세용님 결정 사항이다; Marketing Post 위키(EN·KR)에 "Ask Clea in a chat"(#ask-clea-in-a-chat) / "Clea 채팅으로 요청" 절이 생겼다. [source: session-clea | as-of: 2026-12-11]
- 2026-12-15 Marketing Post 담당이 [[session-marketing]]으로 넘어간 뒤에도 Clea 마케팅 카드와 Chris 요청 두 가지(카드에서 앨범 지정, 맞는 사진이 없으면 다른 나라 프로젝트로 바꾸지 않고 알리기)는 [[session-clea]]가 맡는다. [source: session-clea | as-of: 2026-12-15]

## 운영 규칙 (Clea 세션)
- 봇 테스트 스위트는 Settings를 덮어쓰고 커밋하므로 운영에서 실행하지 않는다. [source: session-clea | as-of: 2026-12-11]
- Clea 파일은 커밋할 때 봇 브랜치에도 같은 내용을 올린다(봇 브랜치를 merge·checkout·rebase하지 않고, 임시 index와 commit-tree로 해당 경로만; 11-27과 같은 방식). [source: session-clea | as-of: 2026-12-11]
- 키는 사용자가 화면에 직접 넣고, 채팅으로 받거나 출력하지 않는다(토큰은 접두어·길이만 확인). [source: session-clea | as-of: 2026-12-11]
- 시험 규칙: 사용자 없이 Gemini 크레딧을 쓰지 않는다; 시험에서 Instagram에 게시하거나 승인 카드를 Confirm하지 않는다; 승인자 알림은 끈다; File을 쓰는 저장은 `frappe.db.rollback()`으로 시험하지 않는다; 사용자가 쓴 내용을 덮어쓰지 않는다. [source: session-clea | as-of: 2026-12-11]

## 메일 (Clea 세션, 2026-12-15)
- eClestra 메일 서버는 mail.eclestra.com(mailcow)이며 eClestra 서버와 별도 서버이고, eClestra 서버를 거쳐서만 SSH로 들어갈 수 있다. [source: session-clea | as-of: 2026-12-15]
- Clea 메일 주소는 별도 메일함이 아니라 관리자 메일함으로 들어오는 별칭이며, eClestra의 Email Account "Clea Inbox"가 그 메일함을 읽어 회신을 Feedback으로 가져온다. 메일함 비밀번호를 바꾸면 Clea Inbox 비밀번호도 같이 바꿔야 회신이 계속 들어온다. [source: session-clea | as-of: 2026-12-15]
- 그 관리자 메일함은 2026-11-23에 만들어졌고, 비밀번호를 찾을 수 없으면 mailcow 관리 화면에서 새로 정할 수 있다(그때 Clea Inbox도 함께 변경); 세션은 비밀번호를 꺼내 주지 않고 사용자가 로그인 화면에 직접 넣게 했다. [source: session-clea | as-of: 2026-12-15]
- 기본 발신 Email Account는 Clea다. 2026-12-14 M365 계정 신청 메일 발신자를 "Seyong EOM"(SES 발신 전용 Email Account 추가)으로 바꿨다가, 세용님 요청으로 발신자는 Clea로 되돌리고 서명만 "Seyong EOM"으로 두었으며 그 Email Account는 지웠다. [source: session-clea | as-of: 2026-12-14]

## Drawings management 관련
- Item DXF 46개 private 전환과 `drawing_dxf` 연결 같은 데이터 수정은 Clea 이름으로 했다. [source: session-drawings-management | as-of: 2026-12-07]
- 2026-12-07 Clea 세션이 AI Image 도크타입 3개를 reload-doc하고 `ai_image_core.py` 변경으로 gunicorn HUP를 여러 번 보냈다(migrate·워커 재시작 없음). [source: session-drawings-management | as-of: 2026-12-07]
- 2026-12-07 Clea 세션이 세용님 요청으로 nginx 업로드 한도를 50MB에서 150MB로 올렸다(커밋 `f22c9320`, `/drawing-matcher/` location 포함). [source: session-drawings-management | as-of: 2026-12-07]

## Quotation 세션에서 본 Clea 계정
- Clea 사용자는 꺼져 있고(enabled=0), 회사가 없고 User Permission도 없으며, System Manager와 업무 역할을 가지되 KC Auditor는 없다. [source: session-quotation | as-of: 2026-12-09]
- `as_clea()`는 Administrator로 실행되는 CLI·스크립트만 Clea로 바꾸며, 웹 요청을 한 사용자는 그대로 둔다. [source: session-quotation | as-of: 2026-12-09]
- 2026-12-03부터 Quotation 세션은 문서를 만들거나 고칠 때 Administrator 대신 Clea 이름으로 남긴다(eClestra Main이 전한 규칙); `feedback.apply`와 `session_topic.note`는 이미 자동으로 Clea로 기록된다. [source: session-quotation | as-of: 2026-12-03]
- Clea 계정은 회사가 지정돼 있지 않고 회사 제한도 없어 PCS처럼 회사별로 나뉘는 문서를 모든 회사 것까지 다룰 수 있다. [source: session-quotation | as-of: 2026-12-03]
- 2026-12-04 Formula Library 세션 통보: 견적 수식(Quotation 카테고리)을 사람이 저장하면 Formula Library 세션에 검토 요청이 가지만, 스크립트로 `as_clea()` 저장하면 요청이 생기지 않는다. [source: session-quotation | as-of: 2026-12-04]

## Clea 시스템 계정 (eClestra Main, 2026-12-03)
- 2026-12-03 [[seyong]] 요청("eClestra 시스템 관리자로 Clea 계정을 만들고 … Clea 계정으로 처리해서 Administrator로 남지 않게")으로, 피드백 댓글 작성자로 쓰던 기존 Clea 계정을 System Manager로 바꿨다 [source: session-eclestra-main | as-of: 2026-12-03]
- System Manager만으로는 Item, Customer, BOM을 고칠 수 없어 자동 역할이 아닌 업무 역할을 모두 줬다(KC Auditor 제외, 합계 68개 역할, System User) [source: session-eclestra-main | as-of: 2026-12-03]
- 계정은 계속 꺼 두어(disabled) 로그인과 비밀번호 재설정이 모두 막혀 있고, Clea 메일함을 통해 관리자 계정을 가져갈 수 없다 [source: session-eclestra-main | as-of: 2026-12-03]
- User 폼 저장은 user_image의 /assets 경로 때문에 "URL must start with http://"로 실패해, Has Role 행을 직접 넣고 `clear_cache(user)`를 했다 [source: session-eclestra-main | as-of: 2026-12-03]
- 꺼진 사용자는 역할 기반 Notification에서 빠지지만 `set_user`는 꺼진 사용자로도 동작한다 [source: session-eclestra-main | as-of: 2026-12-03]
- 세션 데이터 수정 기록 규칙은 14개 세션 모두에 전달되고 공용 메모리 `feedback_edit_as_clea.md` 하나로 정리됐다(다른 세션이 만든 중복 메모리는 합쳐 지움) [source: session-eclestra-main | as-of: 2026-12-03]
- 예외: [[doctype-so-scan]]은 코드에서 Administrator만 예외로 두어 Clea로는 목록이 0건으로 보인다; 매일 새벽 동기화는 영향이 없고, 필요해지면 세용님 승인을 받아 Clea도 예외에 넣겠다고 One Clestra 세션이 알렸다 [source: session-eclestra-main | as-of: 2026-12-03]
- PBM 세션은 `utils/clea.py`의 `CLEA` 상수를 import해 쓴다 [source: session-eclestra-main | as-of: 2026-12-03]

## Formula Library에서의 Clea
- 2026-12-04부터 Formula Library 세션의 수식 수정(`A-COND(leaf_open_height)` 오타, `A-COND(leaf_width)` 행 순서, `has_any` 변환, `COND(width-30)` 수정)은 수정자 Clea로 기록된다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- Formula Library 검토 기능(`formula_review.queue_review`)은 Clea 사용자가 저장한 것은 검토 요청을 만들지 않는다(세션 자신의 수정이 다시 돌아오지 않게) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 검토 댓글은 `review_comment`가 Clea 이름으로 문서에 남긴다; 위키 세션도 Formula Library 페이지 `has_any` 반영을 Clea로 저장했다 [source: session-formula-library-part2 | as-of: 2026-12-04]
## README 기준 구조와 운영 (clestra_bot/README.md, 최종 커밋 2026-12-08)
- Clea는 사내 AI 어시스턴트로 직원이 자연어로 eClestra 데이터를 조회·요약한다. 화면 이름은 Clea, 코드·DocType·설정 이름은 `Clestra Bot`이며, 이 README 버전은 읽기 전용이고 `Clestra Bot User` 역할 사용자(와 Administrator)만 쓴다. 화면 `/app/clea`, 설정 `/app/clestra-bot-settings`. [source: repo-docs | as-of: 2026-12-08]
- 파일 역할: `access.py`(`ensure_bot_access`, 접근 판단 유일 지점), `api.py`(whitelist, `frappe.enqueue`만 하고 바로 반환), `runner.py`(백그라운드: 모델 호출 → 도구 실행 → 답변·기록·realtime·예산·반복 상한), `tools.py`(읽기 전용 도구 5개 JSON Schema), `guard.py`(허용 DocType·제외 필드·제외 Company·행 수 상한), `providers/anthropic_provider.py`(Anthropic Messages API, 프롬프트 캐싱), `prompts.py`, Desk 페이지 `page/clea/`. [source: repo-docs | as-of: 2026-12-08]
- `document_request.py`(2026-12-08): 📎로 첨부한 엑셀 + 요청 문장을 Feedback "Document Request"(inbox main = eClestra Main 세션)로 만들며 모델 호출은 없다. 그 세션이 기존 DocType·연결을 검토하고 세용님 승인 뒤에만 문서를 만든다. 파일은 대화에 private 첨부. [source: repo-docs | as-of: 2026-12-08]
- `project_specs.py`(2026-12-08): 읽기 도구 `project_specs(project)`가 프로젝트의 제품·색상·HW를 서버에서 묶어 요약하고 sub item 수량은 읽지도 않으며, One Clestra SO·OC Hardware Spec은 허용 목록에 있을 때만 쓴다. [source: repo-docs | as-of: 2026-12-08]
- 기록 DocType: `Clestra Bot Conversation`, `Clestra Bot Message`(토큰·추정 비용 포함), `Clestra Bot Tool Call`. 설정 하위 표: Clestra Bot Allowed DocType, Excluded Field, Excluded Company. 모듈 이름 "Clestra Bot". [source: repo-docs | as-of: 2026-12-08]
- 설정 항목: API Key(Password 필드라 암호화 저장, 코드는 `get_password`로만 읽음), Model(기본값 `claude-opus-5-5`), Price per million tokens(추정 비용용), Allowed DocTypes(비면 아무것도 조회 못 함, 자식 행을 보려면 자식 DocType도 추가), Excluded Fields(출력·필터·정렬·그룹 어디에도 못 씀), Excluded Companies(Company 링크가 있는 DocType만 걸러짐; Item·Customer 등은 허용 목록으로 통제), Enabled. [source: repo-docs | as-of: 2026-12-08]
- 답변은 `long` 큐 워커에서 만들어지므로 그 워커가 떠 있어야 하고, 조회 결과는 모델 제공자(Anthropic API)로 전송되며 무엇이 나갈 수 있는지는 허용·제외 세 목록이 정한다. [source: repo-docs | as-of: 2026-12-08]
- 사용자 추가: User Roles에 `Clestra Bot User` 체크(역할은 패치 `add_clestra_bot_user_role`이 만듦, Page `clea` roles에도 같은 역할). 조회는 요청 사용자 권한(get_list·has_permission·User Permission)으로 실행되어 그 사용자가 못 보는 문서는 Clea도 안 보여 준다. 월 예산은 모든 사용자가 함께 쓴다. [source: repo-docs | as-of: 2026-12-08]
- 제공자 추가는 `providers/`에 `Provider` 상속 어댑터를 넣고 `get_provider`·Settings 선택지에 등록하며, `TOOL_DEFINITIONS`(JSON Schema)와 `runner.py`는 바꾸지 않는다. [source: repo-docs | as-of: 2026-12-08]
- 되돌리기: 즉시 중지는 Settings Enabled 해제(모든 API·대기 작업 거부), 코드 제거는 커밋 revert + migrate + 재시작(기존 DocType·hooks.py를 건드리지 않음), 데이터까지 제거는 Clestra Bot DocType 7종·Page clea·Module Def 삭제(대화·비용 기록 삭제). [source: repo-docs | as-of: 2026-12-08]
- 테스트 `clestra_app.clestra_bot.tests.test_clestra_bot`은 Settings를 덮어쓰고 커밋하므로 테스트 사이트에서만 돌린다. [source: repo-docs | as-of: 2026-12-08]
- 2단계 설계(README 시점 미구현): 봇에게 쓰기 도구를 주지 않고 변경 "제안"만 만든다 — `Clestra Bot Pending Action`(대상·변경안 JSON·제안 시점 modified·상태 Pending/Applied/Rejected/Expired), 도구 `propose_change`(guard·쓰기 권한 확인 후 제안만 저장), 사용자 클릭으로만 부르는 `apply_pending_action`(modified 일치 확인 후 사용자 권한으로 저장), 삭제 도구는 어떤 단계에서도 만들지 않는다. [source: repo-docs | as-of: 2026-12-08]

## Clestra Bot 모듈 DocType (repo 기준, 2026-12-14)
- repo head의 Clestra Bot 모듈(폴더 `clestra_bot`)에는 DocType 7개가 있다: 기록용 [[doctype-clestra-bot-conversation]]·[[doctype-clestra-bot-message]]·[[doctype-clestra-bot-tool-call]](모두 autoname `hash`), 설정 [[doctype-clestra-bot-settings]](issingle), 설정 자식 표 [[doctype-clestra-bot-allowed-doctype]]·[[doctype-clestra-bot-excluded-field]]·[[doctype-clestra-bot-excluded-company]] [source: repo-doctypes | as-of: 2026-12-14]
- 비자식 Clestra Bot DocType 4개의 권한 역할은 모두 System Manager 하나다 [source: repo-doctypes | as-of: 2026-12-14]
- Clestra Bot Message(필드 15개)는 conversation(필수)→Clestra Bot Conversation, role(user/assistant), status(Queued/Running/Completed/Failed), 토큰 수(input/output/cache_write/cache_read), estimated_cost("Estimated Cost (USD)")를 가진다 [source: repo-doctypes | as-of: 2026-12-14]
- Clestra Bot Tool Call(필드 8개)은 message(필수)→Clestra Bot Message, conversation→Clestra Bot Conversation, status(Success/Denied/Error), tool_input(JSON), row_count, duration_ms를 가진다 [source: repo-doctypes | as-of: 2026-12-14]
- Clestra Bot Settings(필드 14개)는 enabled, provider(Select 값 Anthropic 하나), model(Select), api_key(Password 필드), max_rows_per_tool·max_tool_iterations(필수), monthly_budget, 토큰 단가 4개, 자식 표 allowed_doctypes·excluded_fields·excluded_companies를 가진다 [source: repo-doctypes | as-of: 2026-12-14]
- README 2단계 설계의 Clestra Bot Pending Action은 2026-12-14 repo head DocType 목록에 없음 [source: repo-doctypes | as-of: 2026-12-14]
- (해결 단계 보충) 없는 이유: Pending Action은 2026-12-11 Clea 세션이 마케팅 기능과 함께 운영에 올렸지만 커밋 승인 대기로 미커밋이라 repo head에 없다(2026-12-15까지 승인 대기, 보드 113) — [[doctype-clestra-bot-pending-action]] [source: session-clea | as-of: 2026-12-15]
- 2단계는 자료 기준으로 마케팅 범위로만 구현됐다: 도구 `propose_campaign`·`propose_post`·`propose_approval`이 Pending Action(action: Create Campaign / Create Post / Approve Post)을 만들고 사용자 Confirm 때 `marketing.apply`가 실행된다; README의 범용 `propose_change`·`apply_pending_action`이 구현됐다는 기록은 자료에 없다 [source: session-clea | as-of: 2026-12-11]

## Clea Page 역할 (2026-11-24)
- 2026-11-24 [[session-clea]]이 Clea `access.py`(커밋 dc3b04b8)를 웹 서버만 재시작(`supervisorctl restart frappe-bench-web:`)해 반영했다; Page `clea.json` 역할은 DB `tabHas Role`에 `['Administrator', 'Clestra Bot User']`로 JSON과 이미 일치해 reload-doc이 필요 없었다 [source: session-formula-library-part1 | as-of: 2026-11-24]
## project_specs 도구 (session-project, 2026-12-08)
- [[seyong]] 요청("프로젝트별로 주요 color나, hw, product(item.product_section) 등을 질문하는 내용은 project의 Sales Order에서 정보를 검색해야 해요")에 따라 Project 세션이 Sales Order 세션과 규칙을 정해 Clea 세션에 도구를 요청했고, Clea 세션이 `project_specs(project)`를 commit 6f947b09로 반영했다(봇 워커가 작업마다 새 코드를 읽어 HUP 불필요) [source: session-project | as-of: 2026-12-08]
- 확정 규칙: 취소·반려되지 않은 SO 전부(SO마다 workflow_state 표시, 리비전이 둘 다 살아 있으면 가장 높은 것), One Clestra SO는 같은 주문이 eClestra SO에 있으면 제외; 제품은 행의 품목 종류(Door/Panel)·product_type별 건수·수량·LM(Option·Price Study·Sub Contract 제외), OC SO는 panel_type과 시스템(MPLUS, M1 등)별; 색상은 행 대표 color 하나(TBC로 시작하면 "미정"); HW는 DHS hw_spec_code, keeper·hinge 조합별, 옛 프로젝트는 OC Hardware Spec [source: session-project | as-of: 2026-12-08]
- "sub item 수량은 절대 내보내지 않는다"를 못박아 전달했고, 사용자가 프로젝트 이름으로 물으면 먼저 Project를 찾고 여러 건이면 목록을 보여 고르게 한다 [source: session-project | as-of: 2026-12-08]
- 사용자는 product_section(Item 기준)으로 나누길 요청했지만, 옵션 품목 product_section에 "Door/Leaf" 같은 값이 있어 행의 품목 종류로 나누기로 했다(Sales Order 세션 권고) [source: session-project | as-of: 2026-12-08]
- 검증: `PROJ-1P0-50026-000-001`에서 살아 있는 SO 3건(Approved 2, Draft 1), Door 109행/수량 171, Leaf 87장, Panel 105행/수량 1,038/LM 429.0; Door LM이 행마다 반올림해 170.55로 나와 마지막에 한 번만 반올림하도록 고쳐(commit a4a75b82) 170.52가 됐다 [source: session-project | as-of: 2026-12-08]
- 리비전 예외 검증: `PROJ-3K0-02210-002-001`에서 -00과 -01이 둘 다 Approved인 SO(`SO-3K0-02210-002-013-01169`)는 최신 -01만 썼다 [source: session-project | as-of: 2026-12-08]
- Clea가 읽을 수 있는 문서 목록은 외부 AI 모델에 어떤 데이터를 보낼지 정하는 장치라 Clea 세션이 임의로 넣지 않고 사용자에게 물었다; 2026-12-08 One Clestra SO와 OC Hardware Spec이 목록에 들어가 옛 프로젝트 2,795건의 색상·제품·HW도 답하게 됐다(머리 칸은 일반 검색으로도 읽힘, 품목 행은 계속 닫힘) [source: session-project | as-of: 2026-12-08]

## 변경 이력 (repo-git-log-part2)
- 5dce8583: Clestra Bot 1단계(읽기 전용) 커밋 — 워커 2개로 증설 [source: repo-git-log-part2 | as-of: 2026-11-19]
- 43913a13: Clestra Bot 화면 이름을 Clea로, 주소를 /app/clea로 변경(브랜치 claude/focused-davinci-mznsx6의 봇 경로만 가져옴), 이전 Page clestra-bot 레코드는 패치 remove_clestra_bot_page로 삭제 [source: repo-git-log-part2 | as-of: 2026-11-19]
- 690aa5b7: 미결 Sales Order 기준을 `workflow_state=Draft`로 고정(사용자 기준: 미결 = Draft만) — 이전에는 모델이 Draft·Submitted·Reviewed를 미결로 셌다 [source: repo-git-log-part2 | as-of: 2026-11-19]
- bfd22774/5354b444: Settings의 model을 Data→Select(Anthropic 가격표 모델 15개, Mythos·퇴역 모델 제외)로 바꾸고 모델 변경 시 토큰 단가 4칸 자동 입력 — 단가표 MODEL_PRICES(2026-11-20 기준, 캐시 쓰기는 봇이 쓰는 5분 TTL 가격)는 Settings 폼 JS 한 곳 [source: repo-git-log-part2 | as-of: 2026-11-20]
- dc3b04b8: Clestra Bot User 역할이 있는 사용자도 Clea를 쓸 수 있다(패치 add_clestra_bot_user_role) [source: repo-git-log-part2 | as-of: 2026-11-24]
- 7b2ed18a/a66f89ec: Feedback 댓글란 대화에서 Clea가 댓글 작성자·알림 발신자가 된다(owner를 비활성 Website User Clea로 바꿈 — 타임라인이 owner를 표시해 Administrator로 보였다) [source: repo-git-log-part2 | as-of: 2026-11-24]
- 53090a2b/4c90066b: Clea 로고를 화면 제목·답변 아바타·Feedback 메일 서명에 사용; 같은 날 8a62fb16으로 빈 채팅 창 가운데의 로고는 뺐다(제목에 로고가 있음) [source: repo-git-log-part2 | as-of: 2026-11-24]
- 77fa00e8: 📎 엑셀 첨부 → 문서 생성 요청(Feedback Document Request) → eClestra Main 세션 검토 → 세용님 승인 후 생성 흐름 추가 [source: repo-git-log-part2 | as-of: 2026-12-08]
- 6f947b09: 읽기 도구 `project_specs` — 프로젝트별 제품·색상·HW 요약(CSO 최신 리비전, Leaf는 fg_reference_id, DHS는 hw_spec_code, sub item 수량 제외; One Clestra 데이터는 허용 목록에 있을 때만); a4a75b82로 LM·qty 합계를 끝에서 한 번만 반올림(행마다 반올림해 0.03 차이) [source: repo-git-log-part2 | as-of: 2026-12-08]

## PBM 세션에서의 Clea 기록 규칙 적용
- 예외: Email Queue 행은 Frappe 규칙상 Administrator만 지울 수 있어("Only Administrator can delete Email Queue") 2026-12-03 BMP 메일 104행 삭제는 Administrator로 했다 [source: session-pbm | as-of: 2026-12-03]
- PBM 세션은 이 규칙에 따라 2026-12-03 인쇄 양식 4개 DB 반영, 12-04 Manufacturing 워크스페이스 "Production Schedule" 바로가기 추가, 12-09 BOM Creator Draft 되돌림·위키 6쪽 수정, 12-14 PBM-TC-26-200 재생성을 Clea 이름으로 했다 [source: session-pbm | as-of: 2026-12-14]
- 같은 규칙을 담은 메모 파일 3개(`feedback_write_as_clea.md`, `feedback_edit_as_clea.md`, `feedback_data_writes_as_clea.md`)가 2026-12-03 여러 세션에서 동시에 만들어졌다 [source: session-pbm | as-of: 2026-12-03]

## 계정 요청 메일 발신자 (PBM 세션이 받은 통보)
- 2026-12-14 eClestra Main이 `m365_account_request.py` 2줄을 고쳐 계정 요청 메일 발신자를 Seyong EOM 계정으로 바꿨다가(~2026-12-14까지), 같은 날 사용자 요청으로 발신자를 다시 Clea로 돌리고 서명만 "Seyong EOM"으로 했다; 두 번 모두 웹 서버만 무중단 재적재(HUP)했다 [source: session-pbm | as-of: 2026-12-14]

## EXCOM AI 도입 제안에서의 Clea (2026-11)
- 2026-11-17 EXCOM 덱은 Clea를 "the eClestra assistant: one AI for every Asia entity"로 내세우고, 로컬 LLM + eClestra로 만드는 "Build" 선택지로 정의했다([[ai-adoption]], [[artifact-ai-excom]]). [source: artifact-ai-excom | as-of: 2026-11-17]
- 하루 앞선 2026-11-16 덱은 같은 구상을 이름 없이 "eClestra bot"(Find/Create/Assist, Teams, 첫 사례 영업 CRM 봇)으로 불렀다([[artifact-ai-adoption-plan]]). [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 제안된 Clea의 일: Search(쉬운 말 질의), Generate(요약·경영 보고서·이미지·짧은 동영상), Assist(품목 제안·오류 점검·사용자 확인 후 기록 갱신). [source: artifact-ai-excom | as-of: 2026-11-17]
- 제안된 위치: Microsoft Teams와 eClestra 안의 채팅 패널이며, 중국 사용자도 eClestra 안에서 같은 도우미를 쓴다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 내장 규칙: 사용자가 이미 볼 수 있는 데이터만 답하고, 출처를 보이며, Confirm 없이는 저장하지 않고, 삭제 권한이 없으며 모든 변경을 기록한다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 엔진 후보는 오픈 모델 gpt-oss·Gemma·Qwen이고, 가장 어려운 분석만 마스킹·집계 데이터로 [[claude-api]](Opus)에 보낸다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 제안된 일정: Q1 2027 [[nvidia-dgx-spark]] 개발 PC에서 10~20명 소프트 런칭, H2 2027 전 법인 확대와 CRM 봇. [source: artifact-ai-excom | as-of: 2026-11-17]
- 덱의 Clea는 오픈 모델 기반 로컬 LLM 구상이지만, 2026-12-11 시점 실제 Clea 채팅 답변은 [[claude-api]]의 Claude Sonnet 5.5를 쓴다. [source: session-clea | as-of: 2026-12-11]
