---
name: claude-api
description: Anthropic Claude API. Clea 답변(Sonnet)과 Marketing Post 문구·사진 선택(Opus)에 쓰는 외부 LLM API
aliases: ["Claude API", "Claude", "Claude Opus 5.5", "Claude Sonnet 5.5", "claude-opus-5-5", "Anthropic"]
metadata:
  type: system
---
## 용도와 비용 (Clea 세션, 2026-12-11)
- [[doctype-marketing-post]]의 텍스트와 선택(프로젝트·사진 선택, 제목·캡션·해시태그·이미지 설명)은 Claude Code가 아니라 Claude API의 claude-opus-5-5가 처리한다; 이미지는 [[nano-banana]]가 만든다. [source: session-clea | as-of: 2026-12-11]
- Opus 5.5 단가 $4/$20 per MTok; Project Showcase(후보 20장) 게시물 하나에 입력 약 8.5k 토큰, 약 $0.07. [source: session-clea | as-of: 2026-12-11]
- [[clea]] 채팅 답변은 Claude Sonnet 5.5($2/$10 per MTok)를 쓰며, 마케팅 요청당 $0.004~0.03, 30개 답변 평균 $0.13이었다. [source: session-clea | as-of: 2026-12-11]
- Clea 봇 설정(Clestra Bot Settings)에 API 키가 저장되어 있고, 키는 접두어와 길이로만 확인한다. [source: session-clea | as-of: 2026-12-11]
