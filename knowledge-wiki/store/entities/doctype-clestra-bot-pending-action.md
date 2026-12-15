---
name: doctype-clestra-bot-pending-action
description: Clestra Bot Pending Action. Clea 채팅에서 승인 대기 중인 동작(마케팅 승인 카드 등)을 담는 DocType
aliases: ["Clestra Bot Pending Action"]
metadata:
  type: doctype
---
## 용도
- [[clea]]의 `clestra_bot/marketing.py`(캠페인·게시물·승인 카드)가 쓰는 DocType이며, 2026-12-15 인계 뒤에도 [[session-clea]]가 맡는다. [source: session-marketing | as-of: 2026-12-15]

## 구조 (2026-12-11 신설, Clea 세션)
- 위치 `clestra_bot/doctype/clestra_bot_pending_action/`; 필드: conversation(Link), message(Link), action(Select: Create Campaign / Create Post / Approve Post), status(Select: Pending / Done / Cancelled / Failed), summary(Small Text), payload(JSON), result_doctype(Link DocType), result_name(Dynamic Link), error. [source: session-clea | as-of: 2026-12-11]
- autoname은 hash이고 System Manager만 읽을 수 있다. [source: session-clea | as-of: 2026-12-11]
- Clea가 카드를 준비하면 해당 답변 메시지에 연결된 Pending 행이 생기고, 사용자가 Confirm하면 `marketing.apply`가 실행되어 Done(결과 링크) 또는 Failed(rollback 후 오류 기록)가 된다; Cancel은 Cancelled로 바꾼다. 본인 카드이고 Pending일 때만 처리된다. [source: session-clea | as-of: 2026-12-11]
- Approve Post 카드의 payload에는 게시물 `modified`가 들어 있어, 준비 뒤 게시물이 바뀌면 승인이 실행되지 않는다. [source: session-clea | as-of: 2026-12-11]
- 2026-12-12 이후 2026-12-14까지 Clea가 준비한 카드는 없었다. [source: session-clea | as-of: 2026-12-14]
- 2026-12-11 Clea 채팅에 마케팅 작업(캠페인·게시물 만들기, 게시물 승인=실제 게시)이 들어가며 이 확인 대기 문서가 생겼다; 사용자가 카드에서 Confirm을 눌러야 그 사용자 계정·권한으로 실행되고, 문서 권한은 System Manager에게만 있다. Clea는 이때부터 읽기 전용이 아니게 됐다 [source: session-project | as-of: 2026-12-11]
