---
name: doctype-clestra-bot-conversation
description: Clestra Bot Conversation. Clea(Clestra Bot) 대화 1건. 메시지·도구 호출·승인 대기 카드가 이 대화에 매달린다
aliases: ["Clestra Bot Conversation"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Bot Conversation`는 Clestra Bot 모듈(폴더 `clestra_bot`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `hash` [source: repo-doctypes | as-of: 2026-12-14]
- title_field: `title` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: title:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 DocType을 Link로 참조하는 커스텀 DocType(2곳): [[doctype-clestra-bot-message]](`conversation`), [[doctype-clestra-bot-tool-call]](`conversation`) [source: repo-doctypes | as-of: 2026-12-14]
