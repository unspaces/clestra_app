---
name: doctype-clestra-bot-message
description: Clestra Bot Message. Clea 대화의 메시지 1건(역할·상태·내용·출처·모델·토큰·비용). Clea 사용량·비용 집계의 원천
aliases: ["Clestra Bot Message"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Bot Message`는 Clestra Bot 모듈(폴더 `clestra_bot`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `hash` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 15개; 필수(*): `conversation`, `role` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-clestra-bot-conversation]]: `conversation` ("Conversation") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: content:Long Text, sources:JSON, error:Small Text, provider:Data, model:Data, stop_reason:Data, iterations:Int, input_tokens:Int, output_tokens:Int, cache_write_tokens:Int, cache_read_tokens:Int, estimated_cost:Float [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `role` 값: user / assistant; `status` 값: Queued / Running / Completed / Failed [source: repo-doctypes | as-of: 2026-12-14]
- 메시지마다 provider, model, stop_reason, 모델 호출 수(`iterations`), 입력·출력·캐시 쓰기·캐시 읽기 토큰과 추정 비용(USD)을 기록한다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 참조하는 커스텀 DocType(1곳): [[doctype-clestra-bot-tool-call]](`message`) [source: repo-doctypes | as-of: 2026-12-14]
