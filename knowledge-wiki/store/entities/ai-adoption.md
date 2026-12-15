---
name: ai-adoption
description: Clestra 아시아의 AI 도입 추진(데이터 표준화, 로컬 LLM 파일럿, Clea, 사용 가이드라인, 예산). IT가 2026-11 EXCOM에 제안한 전사 계획
aliases: ["AI 도입", "AI adoption", "AI 도입 추진", "Clea first", "로컬 LLM", "local LLM", "Local AI", "로컬 AI 서버", "Local AI server", "AI usage guideline", "AI 사용 가이드라인"]
metadata:
  type: process
---
## 출발점
- 2026년 9월 회장(Chairman)이 IT에 Clestra가 AI를 어떻게 도입할지 발표하라고 요청했다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 제안자는 IT의 [[seyong]]이고, 2026-11 [[excom]] 발표용 덱이 둘 있다: [[artifact-ai-adoption-plan]](2026-11-16)과 [[artifact-ai-excom]](2026-11-17). [source: artifact-ai-excom | as-of: 2026-11-17]
- 직원들이 규칙 없이 개인 AI를 업무에 쓰고 있고 회사 메일함을 ChatGPT에 연결해 달라는 요청이 IT에 왔다는 점이 도입 이유로 제시됐다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 2026-11-17 덱 메모에 따르면 중국 밖 전 직원에게 [[chatgpt-business]] 좌석을 1년 주어 친숙도를 높인 뒤 Clea로 옮기자는 다른 제안이 있었고, IT는 "Clea first"로 답했다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 기본 방향
- 2026-11-16 덱의 방향은 "Standardize our data first, then put AI to work on it."이었다: Select → Standardize → Pilot → Expand. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 2026-11-17 덱의 방향은 "Clea first"였다: 구독형 [[chatgpt-business]] 대신 로컬 LLM + eClestra인 [[clea]]를 먼저 하고, AI 친숙도는 [[microsoft-copilot]] Copilot Chat으로 지금 높인다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 두 덱 모두 AI가 [[eclestra]]에 있는 데이터로 일해야 하며 Excel 업무를 eClestra로 옮기는 것을 디비전 KPI로 삼자고 했다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 도구 역할 원칙: "Company data: eClestra bot. M365: Copilot. General tasks and agents: approved Claude or ChatGPT." [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 중국은 주요 상용 AI(ChatGPT·Claude·Gemini)가 제한되어 로컬 LLM이 같은 서비스를 주는 수단으로 제시됐다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 호스팅과 모델
- 개발 환경은 [[nvidia-dgx-spark]] 2대(₩24M)다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 파일럿은 AWS 서울 GPU 서버에서 업무 시간에만 돌며, 기간·비용은 6~8주 약 ₩1.6M였다(~2026-11-17까지). [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 2026-11-17 덱부터 파일럿은 AWS 서울 g6e.xlarge, 업무 시간만, 8주 ₩1,883천이다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 로컬 AI 서버(RTX PRO 6000 Blackwell Max-Q 96GB 2개, Threadripper PRO 256GB, UPS)는 ₩51,061천이며 파일럿 성공 시 Q2 2027 이후에만 산다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 일상 업무는 Gemma·Qwen(덱에 따라 Llama·gpt-oss 포함) 오픈 모델을 [[ollama]] 또는 vLLM으로 돌리고, 가장 어려운 분석만 마스킹·집계 데이터로 [[claude-api]](Opus)에 보내며 중국 법인 데이터는 보내지 않는다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 기존 [[gumi-server]]는 GPU가 없어 LLM 운영 후보에서 빠졌다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 예산
- 2026-11-16 덱의 예산 요청은 개발 PC ₩24M + 클라우드 파일럿 약 ₩1.6M였다(~2026-11-17까지). [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 2026-11-17 덱의 2027 로컬 AI 예산은 ₩76.9M(₩76,945천: 개발 PC 24,000 + 파일럿 1,883 + 서버 51,061)이고 서버는 파일럿 성공 뒤에만 쓴다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 3년 비용 비교(80명, $20/좌석, $1=₩1,400): ChatGPT Business만 ₩80.6M, ChatGPT 먼저 후 Clea ₩177M, Clea 먼저 ₩79.4M. [source: artifact-ai-excom | as-of: 2026-11-17]

## 파일럿 성공 기준
- 주문 PDF(주문 라인) 추출 정확도 90%, 데이터 질문 정답률 85%, 주간 활성 사용자 15명 이상, 권한 위반 0건. [source: artifact-ai-excom | as-of: 2026-11-17]
- 2026-11-17 덱의 파일럿 범위: 고객 PDF → 주문 라인 초안, eClestra 데이터 질의, 사내 위키 도우미. [source: artifact-ai-excom | as-of: 2026-11-17]
- 기준 미달 시(2026-11-16 덱): 클라우드 파일럿을 멈추고 개발 PC는 개발·시험용으로 계속 쓴다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 기준 미달 시(2026-11-17 덱): 로컬 서버 예산을 쓰지 않는다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 로드맵 (2026-11-17 덱)
- Q4 2026: 법인별 Excel 양식·승인 조사, AI 사용 가이드라인, 전원 Copilot Chat. [source: artifact-ai-excom | as-of: 2026-11-17]
- Q1 2027: 첫 업무 흐름 eClestra 이전, 개발 PC, AWS 8주 파일럿, 10~20명 Clea 소프트 런칭. [source: artifact-ai-excom | as-of: 2026-11-17]
- Q2 2027: 파일럿 검토와 로컬 서버 결정, 2차 이전. [source: artifact-ai-excom | as-of: 2026-11-17]
- H2 2027: 전 법인 Clea 확대, CRM 봇, CAD 자동화 시작. [source: artifact-ai-excom | as-of: 2026-11-17]

## 요청 결정과 상태
- 2026-11-16 덱의 요청: AI 사용 가이드라인(Q4 2026), 데이터 표준화 디비전 KPI(Q1 2027부터), 로컬 LLM 개발·파일럿 예산(Q1 2027), 직원용 상용 AI는 견적·중국 대안을 갖고 다음 EXCOM에. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 2026-11-17 덱의 요청: Clea first 경로 선택, ₩76.9M 예산 승인, Excel 이전을 전 디비전 KPI로·법인별 데이터 오너, Q4 2026 AI 사용 가이드라인 승인, IT 인력 검토. [source: artifact-ai-excom | as-of: 2026-11-17]
- 2026-11-17 덱의 선택 권고에는 파워 유저 최대 15명 ChatGPT Business 6개월(회사 데이터 금지, 종료일 고정)이 들어 있다. [source: artifact-ai-excom | as-of: 2026-11-17]
- EXCOM 결정 결과는 이 자료에는 없음. [source: artifact-ai-excom | as-of: 2026-11-17]

## 제약
- IT는 1명이며 Defender 보안 운영 때문에 표준화·이전·파일럿·Clea를 병행하지 않고 차례로 진행해야 한다. [source: artifact-ai-excom | as-of: 2026-11-17]
- CONFLICT: Defender 보안 운영 시작 시점을 2026-11-16 덱은 11월로 적었다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- CONFLICT: Defender 보안 운영 시작 시점을 2026-11-17 덱 메모는 10월로 적었다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 설계자 PC의 반복 CAD 작업 기록·분석은 설계자 동의와 사전 고지가 필요하다. [source: artifact-ai-excom | as-of: 2026-11-17]
