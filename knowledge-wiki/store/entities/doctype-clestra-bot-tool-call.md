---
name: doctype-clestra-bot-tool-call
description: Clestra Bot Tool Call. Clea 메시지가 실행한 도구 호출 기록(도구·입력·결과 행 수·소요 시간·허용/거부 상태). Clea가 무엇을 읽었는지 감사하는 근거
aliases: ["Clestra Bot Tool Call"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Bot Tool Call`는 Clestra Bot 모듈(폴더 `clestra_bot`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `hash` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 8개; 필수(*): `message` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-clestra-bot-conversation]]: `conversation` ("Conversation") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-clestra-bot-message]]: `message` ("Message") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: tool_name:Data, tool_input:JSON, row_count:Int, duration_ms:Int, error:Small Text [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `status` 값: Success / Denied / Error [source: repo-doctypes | as-of: 2026-12-14]
