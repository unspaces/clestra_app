---
name: artifact-ai-excom
description: EXCOM 발표 슬라이드 AI at Clestra(23장, 2026-11-17 수정). ChatGPT Business 구독 대신 Clea(로컬 LLM+eClestra)를 먼저 하자는 제안, 3년 비용 비교, 2027 로컬 AI 예산 ₩76.9M과 5개 결정 요청
aliases: ["AI at Clestra — EXCOM", "AI at Clestra", "EXCOM AI 발표", "AI EXCOM deck"]
metadata:
  type: document
---
## Current picture
- 23장짜리 EXCOM([[excom]]) 발표 슬라이드 "AI at Clestra — EXCOM"으로 마지막 수정일은 2026-11-17이며, 발표자는 IT의 Seyong Eom([[seyong]])이다 [source: artifact-ai-excom | as-of: 2026-11-17]
- 권고 경로는 "Clea first": 구독형 [[chatgpt-business]] 대신 로컬 LLM + eClestra인 [[clea]]를 먼저 하고, AI 친숙도는 지금 [[microsoft-copilot]] Copilot Chat으로 높인다 [source: artifact-ai-excom | as-of: 2026-11-17]
- 2027 로컬 AI 예산 ₩76,945천(약 ₩76.9M) = 개발 PC([[nvidia-dgx-spark]] 2대) ₩24,000천 + AWS 파일럿 ₩1,883천 + 로컬 AI 서버 ₩51,061천(파일럿 성공 시에만, Q2 2027 이후) [source: artifact-ai-excom | as-of: 2026-11-17]
- 파일럿은 AWS 서울 g6e.xlarge에서 업무 시간만 8주 ₩1,883천이며, 하루 앞선 [[artifact-ai-adoption-plan]]의 6~8주 약 ₩1.6M을 대체한다 [source: artifact-ai-excom | as-of: 2026-11-17] [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 3년 비용(80명, $20/좌석, $1=₩1,400): ChatGPT Business만 ₩80.6M, ChatGPT 먼저 후 Clea ₩177M, Clea 먼저 ₩79.4M [source: artifact-ai-excom | as-of: 2026-11-17]
- 파일럿 성공 기준: 주문 라인 추출 정확도 90%, 데이터 질문 답 정확도 85%, 주간 활성 사용자 15명 이상, 권한 위반 0건 — 미달이면 로컬 서버 예산을 쓰지 않는다 [source: artifact-ai-excom | as-of: 2026-11-17]
- 결정 요청 5개: 경로 선택(Clea first), ₩76.9M 예산 승인, Excel 이전을 전 디비전 KPI로(법인별 데이터 오너), Q4 2026 AI 사용 가이드라인 승인, IT 인력 검토 [source: artifact-ai-excom | as-of: 2026-11-17]
- 선택 권고: 파워 유저 최대 15명에게 ChatGPT Business 6개월(회사 데이터 금지, 종료일 고정) [source: artifact-ai-excom | as-of: 2026-11-17]
- CONFLICT: Defender 보안 운영 시작을 이 덱 메모는 10월로, 하루 앞선 덱은 11월로 적었다 [source: artifact-ai-excom | as-of: 2026-11-17] [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- EXCOM의 실제 결정 결과는 이 자료에는 없음 [source: artifact-ai-excom | as-of: 2026-11-17]
- 사용 근거(2026-09-29까지 운영 DB): 30일 활성 사용자 51명(그중 중국 17명), 편집의 51%가 Sales Order [source: artifact-ai-excom | as-of: 2026-11-17]
- 전체 도입 흐름은 [[ai-adoption]]에 모은다 [source: artifact-ai-excom | as-of: 2026-11-17]
- 이 노드의 다른 절: 문서 개요 / 2027년에 해야 할 네 가지 이유 / 두 가지 도입 방식 / 목표: Clea / Teams 목업 / 실제 예: KDV 원가표 / 팀별 쓰임 / ChatGPT Business 대 Clea / 3년 비용 비교 / ChatGPT 먼저의 숨은 비용 / 2027 로컬 AI 예산 / 파일럿 / 권고 / EXCOM 요청 결정 / 예상 질문 답 / 부록(로드맵, eClestra 사용 근거, 호스팅 선택지, 모델별 역할) [source: artifact-ai-excom | as-of: 2026-11-17]

## 문서 개요
- claude.ai 아티팩트 "AI at Clestra — EXCOM"은 23장짜리 발표 슬라이드이고 마지막 수정일은 2026-11-17이며, 표지는 "EXCOM · November 2026"이다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 발표자는 Seyong Eom(IT, Clestra Asia Division)([[seyong]], [[clestra-asia-division]])이고 청중은 [[excom]]이다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 부제: "Clea, the eClestra assistant: one AI for every Asia entity." [source: artifact-ai-excom | as-of: 2026-11-17]
- 배경: 9월에 회장(Chairman)이 IT에 Clestra가 AI를 어떻게 도입할지 발표하라고 요청했다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 핵심 주장: AI는 편의 도구만이 아니라 [[eclestra]]를 쓰기 쉽게 만드는 입구이고, 업무가 eClestra에 들어오면 실제 효율이 따라온다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 구성: 왜 지금·두 가지 도입 방식 → 목표 Clea와 예시 → ChatGPT Business 대 Clea 비교 → 비용·예산·위험 통제 → 권고·결정 요청 → 부록(로드맵, 사용 데이터, 호스팅 선택지, 모델). [source: artifact-ai-excom | as-of: 2026-11-17]
- 하루 앞선 [[artifact-ai-adoption-plan]](16장, 2026-11-16)과 같은 주제지만, 이 덱은 Clea 이름과 ChatGPT Business 비교·3년 비용·₩76.9M 예산·5개 결정 요청을 담는다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 전체 도입 흐름은 [[ai-adoption]] 노드에 모은다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 2027년에 해야 할 네 가지 이유
- 실무 수준: AI가 매일 쓸 만한 수준으로 찾고·요약하고·추출하며, 오픈 모델이 GPU 하나에서 돈다(2년 전에는 아니었다). [source: artifact-ai-excom | as-of: 2026-11-17]
- 더 빠르게: 검색 대신 질문하고, 초안·요약·오류 점검을 각 사용자 언어로 몇 초 만에 받는다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 아시아 동일 서비스: 한국·중국·홍콩·일본·싱가포르·인도에 한 도우미를 제공하며 빠지는 법인이 없다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 이미 사용 중: 직원들이 규칙 없이 개인 AI를 업무에 쓰고 있고, IT는 회사 메일함을 ChatGPT에 연결해 달라는 요청을 받았다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 두 가지 도입 방식
- Subscribe: [[chatgpt-business]] — 직원마다 기성 도우미, 사용자당 월 $20, 첫날부터 일반 능력이 강함, 사용자가 올린 파일로 일함, 중국 법인은 쓸 수 없음. [source: artifact-ai-excom | as-of: 2026-11-17]
- Build: 로컬 LLM + eClestra = [[clea]] — Teams와 eClestra 안의 자체 도우미, 자체 서버의 오픈 모델, 각 사용자 권한으로 실시간 eClestra 데이터를 쓰며 모든 법인에서 쓸 수 있다. [source: artifact-ai-excom | as-of: 2026-11-17]
- M365용 [[microsoft-copilot]], 가장 어려운 분석용 상용 API, 파일럿용 클라우드 GPU 서버는 별도 선택지가 아니라 두 방식의 구성 요소라고 정리했다. [source: artifact-ai-excom | as-of: 2026-11-17]
- ChatGPT Business 가격 기준은 표준 좌석·연간 결제(2026년 11월)다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 목표: Clea
- Search: 쉬운 말로 물으면 eClestra 데이터에서 빠르고 정확하게 답한다(보고서 내보내기 대신). [source: artifact-ai-excom | as-of: 2026-11-17]
- Generate: 요약, 경영진용 분석 보고서, 이미지와 짧은 동영상. [source: artifact-ai-excom | as-of: 2026-11-17]
- Assist: 주문 작성 때 품목 제안, 오류 점검, 사용자가 확인하는 기록 갱신. [source: artifact-ai-excom | as-of: 2026-11-17]
- "One assistant in Microsoft Teams and inside eClestra, for every entity, China included." [source: artifact-ai-excom | as-of: 2026-11-17]
- 흐름: 오늘(개인 Excel·메일) → Clea(채팅으로 묻고·올리고·갱신, 새 화면 학습 없음) → eClestra(Item·주문·새 eClestra 문서로 연결 저장) → 결과(완전하고 최신인 데이터로 분석·자동화·점검). [source: artifact-ai-excom | as-of: 2026-11-17]

## Teams 목업 (표본 데이터)
- 예시 질문은 고객 A의 이번 분기 미결 주문과 청구 예정이며, Clea는 Sales Order([[doctype-clestra-sales-order]])와 Project Billing Master([[doctype-project-billing-master]])에서 답하고 출처를 보인다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 예시 변경은 프로젝트 설치일 변경과 PM 통보이며, Clea는 Site Info 변경을 준비하되 사용자가 Confirm을 누르기 전에는 저장하지 않고, 확인 뒤 Teams로 PM에게 알린다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 내장 규칙 4개: 사용자가 이미 볼 수 있는 데이터만, 모든 답의 출처 표시, 확인 없이는 변경 없음, 중국 사용자에게도 eClestra 안의 같은 도우미. [source: artifact-ai-excom | as-of: 2026-11-17]
- 목업의 주문 번호·날짜는 실제가 아닌 표본 데이터다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 실제 예: KDV 원가표
- 2012년에 만든 KDV 유리 요소 VP 원가표 하나: Excel 시트 1장, KDV 제품 5개 나란히, 수식 316개, 자재 단가 수기 입력, 노무·간접비율은 다른 통합문서 2개에서 끌어옴. [source: artifact-ai-excom | as-of: 2026-11-17]
- Clea가 하는 3단계: 읽기(원가 라인·수식·비율을 찾고 옛 단가와 깨진 링크 표시) → 맞추기(각 라인을 eClestra Item과 현재 단가에 연결, 사용자 확인) → 저장([[doctype-vp-management]] 문서를 만들고 Item·Sales Order·Billing Master에 연결). [source: artifact-ai-excom | as-of: 2026-11-17]
- VP Management에는 이미 VP 문서 1,000개 이상이 있고, 그 뒤에 시스템 267개, 자재 단가 610개, VP 값 4,987개가 한 연결 구조로 있다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 출처 표기: VP sample sheet(KDV)와 VP Computation workbook. [source: artifact-ai-excom | as-of: 2026-11-17]
- 결론: 구독 AI는 eClestra 같은 시스템에 연결해야만 이 일을 할 수 있고, 그러면 eClestra가 일을 하고 데이터는 회사 밖으로 나간다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 슬라이드 8 한계 표(ChatGPT Business / Clea): 규모(올린 시트 1장 / VP Management의 VP 문서 전체), 부서 간(답이 한 사람 채팅에 남음 / 영업·설계·생산·청구가 승인·리비전 이력이 있는 같은 VP 문서를 씀), 데이터 연결(Item 코드·SO·Billing Master를 못 봐 2012년 단가 그대로 / 라인마다 Item 코드·현재 단가에 연결되고 SO·Billing Master로 흐름), 저장·기억(사람별·한도 있음, 두 사용자가 다른 결과를 얻을 수 있음 / 권한에 따른 전 법인 공유 최신 기록). [source: artifact-ai-excom | as-of: 2026-11-17]

## 팀별 쓰임 (슬라이드 9)
- Sales: CRM 봇(고객 이력, 미결 주문, 후속 조치) — Customer([[doctype-customer]]), Project([[doctype-project]]), Sales Order. [source: artifact-ai-excom | as-of: 2026-11-17]
- PM: 현장 정보 갱신과 팀 통보 — Project, 현장 정보. [source: artifact-ai-excom | as-of: 2026-11-17]
- Design: 과거 도면 찾기, 자동화할 반복 CAD 단계 기록 — Drawings, Design Request([[doctype-design-request]]), BOM; 설계자 PC에는 이미 RTX 5060 그래픽카드가 있다. [source: artifact-ai-excom | as-of: 2026-11-17]
- Order entry: 고객 PDF에서 주문 라인 초안, 오류 표시 — Sales Order, Item([[doctype-item]]). [source: artifact-ai-excom | as-of: 2026-11-17]
- Finance: 청구 마일스톤과 Billing Master 요약 — Project Billing Master. [source: artifact-ai-excom | as-of: 2026-11-17]
- Management: 법인 간 영업·프로젝트 분석 보고서 — 권한에 따라 전체. [source: artifact-ai-excom | as-of: 2026-11-17]
- Everyone: 자기 언어로 사용법 답변 — [[eclestra-wiki]](4개 언어). [source: artifact-ai-excom | as-of: 2026-11-17]

## ChatGPT Business 대 Clea (슬라이드 10~12)
- 배경(발표 메모): 중국 밖 전 직원에게 ChatGPT Business 좌석을 1년 주어 친숙도를 높인 뒤 Clea로 옮기자는 제안이 있었고, 덱은 1년 뒤 남는 것의 차이로 답했다; 1년 동안 ChatGPT로 일하는 습관이 굳으면 구독을 끊기 어려워진다고 우려했다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 사용자: ChatGPT는 약 80명, 중국 제외 / Clea는 중국 포함 전 법인. [source: artifact-ai-excom | as-of: 2026-11-17]
- 데이터 위치: OpenAI 서버 / 자체 인프라. 데이터 투입: 각자 파일 업로드 / 사용자 권한으로 eClestra 읽기. [source: artifact-ai-excom | as-of: 2026-11-17]
- 쌓이는 것: 사람별 채팅·업로드 파일 / 구조화된 eClestra 기록; 연결: 채팅마다 따로 / Project·Sales Order·Billing Master 연결. [source: artifact-ai-excom | as-of: 2026-11-17]
- eClestra 연결 시: ChatGPT는 읽는 기록마다 인프라 밖으로 나가고 외부 AI가 데이터를 바꾸거나 지울 수 있다 / Clea는 데이터가 안에 있고 삭제 권한이 없으며 모든 변경을 사용자가 확인하고 기록한다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 발표 메모는 편집 권한을 준 외부 AI가 조작된 고객 문서를 읽은 뒤 주문·청구 데이터를 바꾸거나 지울 수 있는 위험을 예로 들었다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 비용: 매년 사용자당 월 $20 / ₩76.9M 예산 안의 고정비. 나중에 떠나기: 이력이 eClestra로 안 옮겨져 어려움 / 떠날 것이 없음(eClestra 자체). [source: artifact-ai-excom | as-of: 2026-11-17]
- 1년 뒤 남는 것: ChatGPT 먼저면 사람별로 흩어진 채팅·업로드와 낡는 복사본, Item·BOM·주문 기록은 없음 / Clea 먼저면 사용자 소유 eClestra 문서, Item 기록 20,000개와 BOM 재사용(VP computation BOM 등), Project·SO·Billing Master 연결 유지. [source: artifact-ai-excom | as-of: 2026-11-17]
- 엔진 비교: ChatGPT = GPT(OpenAI)·ChatGPT 앱·사용자 업로드 / Clea = gpt-oss·Gemma·Qwen·Teams와 eClestra·실시간 eClestra. [source: artifact-ai-excom | as-of: 2026-11-17]
- OpenAI가 공개한 오픈 가중치 모델 gpt-oss(Apache 2.0)는 우리 GPU 하나에서 돈다; 조회·요약·추출은 오픈 모델로 충분하고 가장 어려운 작업은 API로 [[claude-api]]에 보낸다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 구매 전에 우리 데이터로 ChatGPT와 나란히 2주 데모를 하겠다고 제안했다("Proof, not promise"). [source: artifact-ai-excom | as-of: 2026-11-17]

## 3년 비용 비교 (슬라이드 13)
- ChatGPT Business만: ₩80.6M, 중국 미포함, 개인 채팅·eClestra 연결 없음. [source: artifact-ai-excom | as-of: 2026-11-17]
- ChatGPT 먼저 그다음 Clea: ₩177M, 2년차부터 중국 포함, 결과는 Clea와 같지만 1년 늦음. [source: artifact-ai-excom | as-of: 2026-11-17]
- Clea 먼저: ₩79.4M, 처음부터 중국 포함, 업무가 eClestra에 연결·최신 상태로 남음. [source: artifact-ai-excom | as-of: 2026-11-17]
- 가정: 80명, 좌석당 $20, $1 = ₩1,400; Clea는 2027 예산에 2~3년차 전력비를 더한 값이고 IT 시간과 API 사용료는 빠졌으며, ChatGPT 쪽은 교육비가 빠졌다. [source: artifact-ai-excom | as-of: 2026-11-17]

## ChatGPT 먼저의 숨은 비용 (슬라이드 14)
- 1년차 구독 80명 × $20 × 12개월 = ₩26.9M; 3개월 병행 운영 ₩6.7M; 재교육 80명 × 8시간 × ₩40,000 = ₩25.6M. [source: artifact-ai-excom | as-of: 2026-11-17]
- ChatGPT 작업 재입력 80명 × 5시간 × ₩40,000 = ₩16.0M; IT 재구축·정리 40일 × 8시간 × ₩40,000 = ₩12.8M. [source: artifact-ai-excom | as-of: 2026-11-17]
- eClestra 1년 지연: 주문 입력만 월 23시간 × 12 × ₩40,000 = ₩11.0M; 합계 ₩99.0M이고 중국은 어차피 Clea가 필요하다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 구독을 끊지 못하면 매년 약 ₩26.9M이 더 들고, Clea 예산은 어느 경우든 필요하다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 시간당 ₩40,000 인건비는 실제 수치로 바꿔야 할 가정이다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 2027 로컬 AI 예산 ₩76.9M (슬라이드 15)
- 개발 PC([[nvidia-dgx-spark]] 2대) ₩24,000천, Q1 2027. [source: artifact-ai-excom | as-of: 2026-11-17]
- 파일럿(AWS 서울 GPU 서버 g6e.xlarge, 8주, 업무 시간만) ₩1,883천, Q1 2027. [source: artifact-ai-excom | as-of: 2026-11-17]
- 로컬 AI 서버(GPU 2개, 워크스테이션, UPS, 전력) ₩51,061천, Q2 2027 이후, 파일럿 성공 시에만. [source: artifact-ai-excom | as-of: 2026-11-17]
- 합계 ₩76,945천이며 서버(전체의 약 2/3)는 파일럿 목표 달성 때만 쓴다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 서버 사양: RTX PRO 6000 Blackwell Max-Q 96GB 2개, 256GB RAM Threadripper PRO 워크스테이션, 2200VA UPS, 12개월 전력. [source: artifact-ai-excom | as-of: 2026-11-17]
- 예산은 100명 전원이 최대로 쓰는 기준으로 잡았고, 이유는 올해 Windows Pro와 Defender 라이선스에서 예정 외 비용이 났기 때문이다; 상용 AI 구독은 IT 예산에 따로 있다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 파일럿 (슬라이드 16)
- 범위: AWS 서울에서 8주, 고객 PDF → 주문 라인 초안, eClestra 데이터 질의, 사내 위키 도우미. [source: artifact-ai-excom | as-of: 2026-11-17]
- 성공 기준: 주문 라인 추출 정확도 90%, 데이터 질문 답 정확도 85%, 주간 활성 사용자 15명 이상, 권한 위반 0건. [source: artifact-ai-excom | as-of: 2026-11-17]
- "If the criteria are not met, the local server budget is not spent." [source: artifact-ai-excom | as-of: 2026-11-17]
- PDF와 실제 입력된 라인이 있는 과거 주문 105건으로 사용자에게 보이기 전에 추출 정확도를 잴 수 있다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 권고 (슬라이드 17)
- 1 지금: 전 직원에 Microsoft 365 Copilot Chat(추가 라이선스 비용 없음, 데이터는 우리 테넌트), AI 가이드라인과 짧은 교육. [source: artifact-ai-excom | as-of: 2026-11-17]
- 2 선택: 파워 유저 최대 15명에게 ChatGPT Business 6개월, 회사 데이터 금지, 종료일 고정. [source: artifact-ai-excom | as-of: 2026-11-17]
- 3 Q1 2027: 개발 PC로 10~20명에게 Clea 소프트 런칭, 각 팀의 Excel 업무가 eClestra로 들어오는 대로 전 법인으로 확대. [source: artifact-ai-excom | as-of: 2026-11-17]
- 4 Q2 2027: 측정된 결과로 전면 확대를 결정("on measured results, not on belief"). [source: artifact-ai-excom | as-of: 2026-11-17]

## EXCOM 요청 결정 (슬라이드 18, 원문)
- 1 "Choose the path: Clea first, with Copilot Chat now for AI familiarity" [source: artifact-ai-excom | as-of: 2026-11-17]
- 2 "Approve the 2027 local AI budget of ₩76.9M; the server only after a successful pilot" [source: artifact-ai-excom | as-of: 2026-11-17]
- 3 "Make moving Excel work into eClestra a KPI for every Division, with a data owner per entity" [source: artifact-ai-excom | as-of: 2026-11-17]
- 4 "Approve the AI usage guidelines for Q4 2026" [source: artifact-ai-excom | as-of: 2026-11-17]
- 5 "Review IT resourcing: one person runs security, eClestra and AI in sequence" [source: artifact-ai-excom | as-of: 2026-11-17]
- CONFLICT: 발표 메모: Defender 보안 운영이 10월에 시작됐고 IT 1명이라 이전·파일럿·Clea를 차례로 해야 하며, 외부·추가 지원이 있으면 빨라진다(하루 앞선 [[artifact-ai-adoption-plan]]은 Defender 시작을 11월로 적음). [source: artifact-ai-excom | as-of: 2026-11-17]
- 발표 메모: 설계자 PC의 CAD 작업 분석은 설계자 동의와 사전 고지가 필요하다. [source: artifact-ai-excom | as-of: 2026-11-17]
- EXCOM의 실제 결정 결과는 이 자료에는 없음. [source: artifact-ai-excom | as-of: 2026-11-17]

## 예상 질문 답 (슬라이드 19 메모)
- 마무리 문구: "Clea first. Pilot for 8 weeks. Invest only on measured results." [source: artifact-ai-excom | as-of: 2026-11-17]
- 늦었나: 큰 투자만 기다리고 가이드라인과 Copilot Chat은 이번 분기, 파일럿은 다음 분기에 시작한다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 오답: 주문 라인은 사람이 확인하는 초안이고 모든 답에 출처가 붙는다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 중국이 한국 단가를 보나: 아니다, Clea는 각 사용자가 eClestra에서 이미 볼 수 있는 것만 읽는다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 왜 서버를 지금 안 사나: 사용 데이터 없이 5천만 원을 먼저 쓰는 것은 위험이고 파일럿은 200만 원 미만이다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 부록 로드맵 (슬라이드 20)
- Q4 2026: 법인별 Excel 양식·승인 조사와 우선순위 / AI 사용 가이드라인, 전원 Copilot Chat. [source: artifact-ai-excom | as-of: 2026-11-17]
- Q1 2027: 첫 업무 흐름 eClestra 이전 / 개발 PC, AWS 8주 파일럿, Clea 소프트 런칭. [source: artifact-ai-excom | as-of: 2026-11-17]
- Q2 2027: 안정화·2차 이전 / 파일럿 검토, 로컬 서버 결정. [source: artifact-ai-excom | as-of: 2026-11-17]
- H2 2027: 범위 확대 / 전 법인 Clea 확대, CRM 봇, 설계자 PC 기록을 바탕으로 CAD 자동화 시작. [source: artifact-ai-excom | as-of: 2026-11-17]

## 부록 eClestra 사용 근거 (슬라이드 21)
- 출처는 eClestra 운영 DB, 2026-09-29까지 30일·90일 기준이다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 최근 30일 활성 사용자 51명(7개 법인·공장), 그중 1/3인 17명이 중국이다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 전체 편집의 51%가 Sales Order이고, 주문당 평균 40라인을 고객 PDF에서 손으로 입력한다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 신·구 시스템의 과거 주문 21,000건이 이미 검색 가능하고, 데이터 확인만을 위한 PDF·보고서 내보내기가 하루 65건이다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 부록 호스팅 선택지 (슬라이드 22)
- 상용 AI API: 성능 최고, 공급자 서버에서 처리, 중국 데이터에는 쓰지 않음, 사용량 비례 과금; 용도는 마스킹 데이터의 복잡한 분석만. [source: artifact-ai-excom | as-of: 2026-11-17]
- 클라우드 AI 서버(AWS): 중형 오픈 모델, 우리 AWS 계정에서 처리, GPU 2개 24시간 월 약 ₩4.7M, 3년 약 ₩168M; 용도는 8주 파일럿. [source: artifact-ai-excom | as-of: 2026-11-17]
- 로컬 AI 서버: 중형 오픈 모델, 사내 처리, 1회 ₩49.8M + 월 전력 약 ₩0.1M, 3년 약 ₩54M; 용도는 파일럿 뒤 주 플랫폼. [source: artifact-ai-excom | as-of: 2026-11-17]
- 계산 기준: AWS g6e.xlarge 서울 $2.288/시간, $1 = ₩1,400, 사내는 RTX PRO 6000 96GB 2개. [source: artifact-ai-excom | as-of: 2026-11-17]

## 부록 모델별 역할 (슬라이드 23)
- 일상 eClestra 업무: Google Gemma·Qwen 같은 오픈 모델을 자체 서버에서 [[ollama]] 또는 vLLM으로 돌리며, 표준 인터페이스라 더 나은 모델로 바꾸기 쉽다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 고성능 분석: API로 Claude(Opus), 마스킹·집계 데이터만 보내고 중국 법인 데이터는 보내지 않는다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 개발·시험: NVIDIA DGX Spark 워크스테이션 2대(각 128GB)로 우리 데이터에서 모델을 시험하고 외부 AI 에이전트 의존을 줄인다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 사무 업무: 기존 M365 보안 설정 아래 메일·문서·회의용 Microsoft Copilot. [source: artifact-ai-excom | as-of: 2026-11-17]
- 메모: Gemini는 클라우드 서비스이고 Gemma는 로컬에서 돌 수 있는 Google 오픈 모델이다. [source: artifact-ai-excom | as-of: 2026-11-17]
