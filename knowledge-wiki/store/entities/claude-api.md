---
name: claude-api
description: Anthropic Claude API. Clea 답변(Sonnet), Marketing Post 문구·사진 선택(Opus), AI 사진 태그 시험(Haiku)에 쓰는 외부 LLM API
aliases: ["Claude API", "Claude", "Claude Opus 5.5", "Claude Sonnet 5.5", "claude-opus-5-5", "Haiku 5.5", "claude-haiku-5-5", "Anthropic"]
metadata:
  type: system
---
## 용도와 비용 (Clea 세션, 2026-12-11)
- [[doctype-marketing-post]]의 텍스트와 선택(프로젝트·사진 선택, 제목·캡션·해시태그·이미지 설명)은 Claude Code가 아니라 Claude API의 claude-opus-5-5가 처리한다; 이미지는 [[nano-banana]]가 만든다. [source: session-clea | as-of: 2026-12-11]
- Opus 5.5 단가 $4/$20 per MTok; Project Showcase(후보 20장) 게시물 하나에 입력 약 8.5k 토큰, 약 $0.07. [source: session-clea | as-of: 2026-12-11]
- [[clea]] 채팅 답변은 Claude Sonnet 5.5($2/$10 per MTok)를 쓰며, 마케팅 요청당 $0.004~0.03, 30개 답변 평균 $0.13이었다. [source: session-clea | as-of: 2026-12-11]
- Clea 봇 설정(Clestra Bot Settings, [[doctype-clestra-bot-settings]])에 API 키가 저장되어 있고, 키는 접두어와 길이로만 확인한다. [source: session-clea | as-of: 2026-12-11]

## AI 도입 계획에서의 역할 (EXCOM 덱, 2026-11)
- 2026-11-16 덱([[artifact-ai-adoption-plan]])은 무거운 분석에 학습하지 않는 비즈니스 API의 상용 모델을 쓰되 민감하지 않은 데이터만 보내고, 상용 API는 중국에서 쓸 수 없다고 했다([[ai-adoption]]). [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 2026-11-17 덱([[artifact-ai-excom]], [[excom]])은 고성능 분석용으로 API를 통한 Claude(Opus)를 지정하고, 마스킹·집계 데이터만 보내며 중국 법인 데이터는 보내지 않는다고 했다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 같은 덱은 Clea의 일상 업무는 오픈 모델이 맡고 가장 어려운 추론만 Claude API로 보낸다고 했으며, 3년 비용 비교의 Clea 금액에는 API 사용료가 빠져 있다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 일반 작업·에이전트용으로는 회사 승인 비즈니스 플랜의 Claude 또는 ChatGPT([[chatgpt-business]])를 쓰는 역할 분담이 제안됐다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
