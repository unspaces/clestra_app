---
name: artifact-ai-adoption-plan
description: EXCOM 발표 슬라이드 Clestra AI Adoption Plan(16장, 2026-11-16 수정). 데이터 표준화를 먼저 하고 로컬 LLM 파일럿을 하자는 제안과 4개 결정 요청을 담은 문서
aliases: ["Clestra AI Adoption Plan", "AI Adoption at Clestra", "AI 도입 계획", "AI Adoption Plan"]
metadata:
  type: document
---
## Current picture
- 16장짜리 EXCOM([[excom]]) 발표 슬라이드로 마지막 수정일은 2026-11-16이며, 발표자는 IT의 Seyong Eom([[seyong]])이다 [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 핵심 주장은 "Standardize our data first, then put AI to work on it."이고, 계획은 Select → Standardize → Pilot → Expand 4단계다 [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 도구 역할 원칙: "Company data: eClestra bot. M365: Copilot. General tasks and agents: approved Claude or ChatGPT." [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 호스팅안: 개발 PC [[nvidia-dgx-spark]] 2대 ₩24M, AWS 서울 GPU 서버 클라우드 파일럿 6~8주 약 ₩1.6M, 오픈 모델은 [[ollama]]로 자체 서버에서 [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 대체된 값: 파일럿 기간·비용 6~8주 약 ₩1.6M은 다음 날 덱에서 AWS g6e.xlarge 8주 ₩1,883천으로 바뀌었다(~2026-11-17까지) [source: artifact-ai-adoption-plan | as-of: 2026-11-16] [source: artifact-ai-excom | as-of: 2026-11-17]
- 결정 요청 4개: AI 사용 가이드라인(Q4 2026), 데이터 표준화 디비전 KPI(Q1 2027부터), 로컬 LLM 개발·파일럿 예산(Q1 2027), 직원용 상용 AI는 견적·중국 대안을 갖고 다음 EXCOM에 — 1~3은 당일 승인 요청 [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 파일럿 성공 기준: 주문 PDF 추출 정확도 90%, 데이터 질문 정답률 85%, 주간 활성 사용자 15명 이상, 접근 권한 위반 0건; 미달 시 클라우드 파일럿을 멈춘다 [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- CONFLICT: Defender 보안 운영 시작을 이 덱은 11월로, 다음 날 [[artifact-ai-excom]] 메모는 10월로 적었다 [source: artifact-ai-adoption-plan | as-of: 2026-11-16] [source: artifact-ai-excom | as-of: 2026-11-17]
- EXCOM의 실제 결정 결과는 이 자료에는 없음 [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 다음 날 수정 덱은 [[artifact-ai-excom]](23장)이고, 전체 도입 흐름은 [[ai-adoption]]에 모은다 [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 이 노드의 다른 절: 문서 개요 / 왜 지금인가 / AI가 할 수 있는 것과 없는 것 / 목표: eClestra 봇 / 도구 역할 분담 / 장애 요인 / 선택지 비교 / 계획 4단계 / 호스팅안 / 로드맵 / 파일럿 성공 기준 / 성공 조건 / EXCOM 요청 결정 / 부록 FAQ 요지 [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 문서 개요
- claude.ai 아티팩트 "Clestra AI Adoption Plan"은 16장짜리 EXCOM 발표 슬라이드이고 마지막 수정일은 2026-11-16이다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 발표자는 Seyong Eom(IT, Clestra Hauserman Asia)([[seyong]])이고 청중은 [[excom]]이며, 표지 날짜는 "[Date]" 자리표시로 남아 있다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 핵심 문구: "Standardize our data first, then put AI to work on it." [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 발표 목적은 AI 도입 단계의 순서를 합의하고 마지막에 구체적 결정 3개를 승인받는 것이며, 약 25분 발표와 질의응답으로 잡았다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 구성: 왜 지금인가·할 수 있는 것과 없는 것 → 목표(eClestra 봇)·데모·도구 역할 → 장애 요인·선택지 비교 → 계획·호스팅·로드맵 → 성공 조건 → 결정 요청 → 부록 FAQ 2장. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 같은 발표자가 같은 주제로 다음 날 수정한 덱 [[artifact-ai-excom]](23장)이 있고, 두 덱은 파일럿 기간·예산·결정 항목이 다르다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 전체 도입 흐름은 [[ai-adoption]] 노드에 모은다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 왜 지금인가
- 몇 달 전 Copilot([[microsoft-copilot]])은 PDF도 잘 읽지 못했지만 이제 AI가 일상 업무를 분명히 개선할 수준이 되었다고 본다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 직원들은 이미 개인 AI를 업무에 쓰고 있고, 일부는 회사 메일함을 개인 AI에 연결해 달라고 요청했다; 회사 선택지가 없으면 회사 데이터가 개인 계정으로 간다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 구독형은 사용자마다 비용이 늘고, 데이터가 외부에서 처리되며, 글로벌 서비스가 중국에서 제한된다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 제안: 사용량과 지출이 커지기 전에 지금 자체 로컬 LLM을 도입해 데이터를 지키고 비용을 통제한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 발표 메모: 구독은 접근 문제만 풀고 데이터 보호는 풀지 못하며, 습관과 지출이 커지기 전에 방향을 정하는 것이 나중에 방향을 바꾸는 것보다 싸다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## AI가 할 수 있는 것과 없는 것
- 잘하는 것: 정보 찾기·요약, 문서·이미지·분석 초안, 반복 작업 병렬 처리, 전 국가 다국어, 조건부 CAD 작도 일부 자동화. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- CAD 예시 CadCraft(v0.9)는 AI가 형상을 제안하고 설계자가 수락하는 초기 도구로, AutoCAD 작업 흐름 밖에서 돌기 때문에 반복 단계를 먼저 정의해야 한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 한계: 주어진 데이터로만 일하므로 Excel·메일은 매번 올리거나 접근 권한을 줘야 하고, 그럴듯하지만 틀린 답을 낼 수 있어 사람이 확인해야 한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- eClestra에 있는 데이터는 권한에 맞게 봇이 늘 쓸 수 있으므로 표준화가 먼저라는 논리다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 목표: eClestra 봇
- 목표는 우리 데이터로 일하는 eClestra 봇: Find(고객·프로젝트·Sales Order 답변), Create(실데이터 기반 문서·이미지·분석 초안), Assist(주문 PDF → 주문 라인 초안 같은 일상 업무). [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 봇은 Microsoft Teams에서 중국 포함 모든 나라에 제공하고, 각 사용자가 이미 볼 수 있는 데이터만 보여준다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 첫 사용 사례는 Teams의 영업 CRM 봇이며, 발표 때는 약 3분짜리 녹화 데모를 틀고 라이브 데모는 질의응답에서 요청할 때만 한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 데모 질문 예: "Show me the open projects and order status for [customer name]." 답은 사용자 권한으로 eClestra 데이터에서 나온다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 장기 과제는 반복 단계가 확인된 뒤의 CAD 반복 작업 자동화다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 도구 역할 분담 (문서 원칙)
- "Company data: eClestra bot. M365: Copilot. General tasks and agents: approved Claude or ChatGPT." [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 일반 작업용 Claude([[claude-api]])·ChatGPT([[chatgpt-business]])는 우리 데이터로 학습하지 않는 회사 승인 비즈니스 플랜으로 쓰고, 개인 계정은 회사 데이터에 쓰지 않는다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- eClestra 봇은 다른 AI를 대체하지 않으며, 어떤 데이터가 어디로 갈 수 있는지는 사용 가이드라인이 정한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 장애 요인
- 데이터 비표준화: 대부분의 업무가 디비전·사람마다 다른 형식의 Excel과 메일에 있다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 직원 정착: 새 IT 서비스 시작을 어려워하는 사람이 많아 시간과 지원이 필요하다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 데이터 보안: Excel·PowerPoint를 외부 AI에 올리면 회사 데이터가 시스템 밖으로 나간다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 중국 접근: ChatGPT·Claude·Gemini 같은 주요 상용 AI는 중국에서 제한된다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 발표 메모는 가장 큰 장벽이 기술이 아니라 데이터라고 적었다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 선택지 비교 (슬라이드 8 표 요약)
- AI 구독: 사용자·월 단위 비용, 데이터를 매번 손으로 올림, 공급자 서버에서 처리, 중국 제한, 즉시 시작. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 외주 개발: 높은 비용에 변경마다 추가, 상세 사양이 먼저 필요, 보호 수준은 업체에 달림, 준비에 수개월. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- eClestra 안의 로컬 LLM: 사용자 수와 무관한 고정비, 최신 eClestra 데이터를 읽음, AI 회사로 보내지 않음, 중국도 같음, 6~8주에 파일럿. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 솔직한 절충: 열린 작업에서는 최상위 상용 AI보다 약하지만 우리 데이터의 정해진 작업에는 충분하며, 파일럿이 이를 측정한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 계획 4단계
- Select: 각 디비전이 먼저 옮길 Excel 기반 업무 흐름을 고른다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- Standardize: "Move them into eClestra with one form and one approval flow, as a division KPI." [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- Pilot: 그 데이터로 로컬 LLM을 6~8주 돌려 결과를 측정한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- Expand: 요약·인사이트를 더하고 결과를 보고 자체 서버를 결정한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- Sales Order([[doctype-clestra-sales-order]])는 이미 [[eclestra]]에 있어 표준화된 데이터로 무엇이 가능한지 보여주는 예로 제시됐다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 표준화는 AI 없이도 이득이라고 적었다: "one history of work, and one way to compare divisions." [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 호스팅안 (슬라이드 11)
- 1단계 개발: [[nvidia-dgx-spark]] 2대를 서비스 개발 PC로 들여(₩24M) 데이터를 안에 둔 채 봇과 모델을 만들고 시험한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 2단계 클라우드 파일럿: AWS 서울 GPU 서버로 업무 시간에 사용자에게 서비스하며 6~8주에 약 ₩1.6M. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 모델: Gemma·Qwen·Llama 같은 오픈 모델을 [[ollama]]로 자체 서버에서 돌린다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 무거운 분석: 학습하지 않는 비즈니스 API로 상용 모델을 쓰되 민감하지 않은 데이터만 보낸다; 상용 API는 중국에서 쓸 수 없어 중국은 로컬 모델에 의존한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 기존 [[gumi-server]]는 GPU가 없어 LLM을 쓸 만한 속도로 돌릴 수 없고, 운영 호스팅은 파일럿 뒤 실제 사용량을 보고 정한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 로드맵 (슬라이드 12)
- Q4 2026: 표준화 = 업무 흐름 조사·우선순위 / AI = AI 사용 가이드라인 공표. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- Q1 2027: 첫 업무 흐름을 eClestra로 / 개발 PC, 클라우드 파일럿 6~8주. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- Q2 2027: 안정화·2차 / 파일럿 평가, 운영 호스팅 결정. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- H2 2027: 더 많은 업무 흐름으로 확대 / 기능 확대, CAD 자동화 시작. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 파일럿 성공 기준
- 주문 PDF 추출 정확도 90%, 데이터 질문 정답률 85%, 주간 활성 사용자 15명 이상, 접근 권한 위반 0건. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 기준에 못 미치면 클라우드 파일럿을 멈추고 개발 PC는 개발·시험용으로 계속 쓴다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- CAD 자동화는 설계자 동의를 받아 설계 업무의 반복 단계를 확인한 뒤 시작하며 목표 시작은 H2 2027이다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 성공 조건 (역량)
- CONFLICT: IT는 1명이고 11월에 Defender 보안 운영이 시작되어, 표준화와 AI 파일럿은 병행하지 않고 차례로 진행한다; 장기적으로 추가 인력이나 외부 지원이 필요하다(다음 날 [[artifact-ai-excom]] 메모는 Defender 시작을 10월로 적음). [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- "IT builds the system; divisions own the content." 표준화는 각 디비전이 양식·절차에 합의할 때 성공한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 디비전마다 이름 있는 business owner가 없으면 IT 노력과 무관하게 표준화가 멈춘다고 적었다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## EXCOM 요청 결정 (원문)
- 1 "AI usage guideline" — Approved services, data that must not be entered, rules for connecting accounts — Q4 2026. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 2 "Data standardization as a division KPI" — One business owner per division to define forms and procedures — From Q1 2027. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 3 "Local LLM development and pilot budget" — 2 × NVIDIA DGX Spark development PCs ₩24M, plus about ₩1.6M for the cloud pilot — Q1 2027. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 4 "Commercial AI for staff" — Return with quotes and a China alternative before deciding — Next EXCOM. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 1~3은 당일 승인 요청이고, 4는 지금 결정이 아니라 수치를 가지고 다시 오겠다는 요청이다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- EXCOM의 실제 결정 결과는 이 자료에는 없음. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 부록 FAQ 요지
- 늦지 않았나: 가이드라인은 이번 분기, 개발과 파일럿은 Q1 2027에 시작한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 왜 표준화가 먼저인가: Excel·메일은 매번 올려야 하지만 eClestra 데이터는 늘 쓸 수 있다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 파일럿이 안 되면: 클라우드 파일럿을 멈추고 개발 PC는 개발·시험에 계속 쓴다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 오답 대응: AI는 초안만 준비하고 사람이 저장 전에 확인하며, 답에 출처 데이터를 보인다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 다른 디비전 데이터 열람: 봇은 각 사용자의 eClestra 접근 권한으로만 조회한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 지금 직원의 ChatGPT 사용: 규칙 없이 쓰는 것이 위험이며 가이드라인이 승인 서비스와 금지 데이터를 정한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- IT 1명으로 가능한가: 단계별로만 가능하고, 디비전이 양식을 소유해야 하며 나중에 추가 지원이 필요하다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
