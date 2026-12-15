---
name: doctype-clestra-bot-pending-action
description: Clestra Bot Pending Action. Clea 채팅에서 사용자 확인을 기다리는 동작(마케팅 캠페인·게시물 만들기, 게시물 승인 카드)을 담는 DocType. Clea가 처음으로 쓰기 동작을 하게 만든 장치이며 2026-12-14 repo에는 아직 커밋되지 않았다
aliases: ["Clestra Bot Pending Action", "clestra_bot_pending_action", "승인 카드", "Pending Action"]
metadata:
  type: doctype
---
## 용도
- [[clea]]의 `clestra_bot/marketing.py`(캠페인·게시물·승인 카드)가 쓰는 DocType이며, 2026-12-15 인계 뒤에도 [[session-clea]]가 맡는다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-11 Clea 채팅에 마케팅 작업(캠페인·게시물 만들기, 게시물 승인=실제 게시)이 들어가며 이 확인 대기 문서가 생겼다; 사용자가 카드에서 Confirm을 눌러야 그 사용자 계정·권한으로 실행되고, 문서 권한은 System Manager에게만 있다. Clea는 이때부터 읽기 전용이 아니게 됐다 [source: session-project | as-of: 2026-12-11]

## 구조 (2026-12-11 신설, Clea 세션)
- 위치 `clestra_bot/doctype/clestra_bot_pending_action/`; 필드: conversation(Link), message(Link), action(Select: Create Campaign / Create Post / Approve Post), status(Select: Pending / Done / Cancelled / Failed), summary(Small Text), payload(JSON), result_doctype(Link DocType), result_name(Dynamic Link), error. [source: session-clea | as-of: 2026-12-11]
- autoname은 hash이고 System Manager만 읽을 수 있다. [source: session-clea | as-of: 2026-12-11]

## 동작
- Clea가 카드를 준비하면 해당 답변 메시지에 연결된 Pending 행이 생기고, 사용자가 Confirm하면 `marketing.apply`가 실행되어 Done(결과 링크) 또는 Failed(rollback 후 오류 기록)가 된다; Cancel은 Cancelled로 바꾼다. 본인 카드이고 Pending일 때만 처리된다. [source: session-clea | as-of: 2026-12-11]
- Approve Post 카드의 payload에는 게시물 `modified`가 들어 있어, 준비 뒤 게시물이 바뀌면 승인이 실행되지 않는다. [source: session-clea | as-of: 2026-12-11]
- 2026-12-12 이후 2026-12-14까지 Clea가 준비한 카드는 없었다. [source: session-clea | as-of: 2026-12-14]

## 저장소 상태 (해결 단계 보충)
- 이 DocType은 운영 사이트에는 있으나 파일이 커밋되지 않아 2026-12-14 repo head에는 없다: Clea 세션의 커밋 대기 목록(Marketing 3~6차 + Clea 마케팅 기능)에 `clestra_bot/doctype/clestra_bot_pending_action/`, `clestra_bot/marketing.py` 등이 들어 있고 커밋은 사용자 승인 대기다 [source: session-clea | as-of: 2026-12-11]
- repo head(2026-12-14) `clestra_bot/doctype/`에는 allowed_doctype·conversation·excluded_company·excluded_field·message·settings·tool_call 7개만 있고 `marketing.py`도 없다 [source: repo-code:clestra_bot/doctype | as-of: 2026-12-14]
- 2026-12-15에도 보드 113의 "커밋 승인"은 세용님([[seyong]]) 답 대기(Waiting on Seyong)였다 [source: session-clea | as-of: 2026-12-15]
