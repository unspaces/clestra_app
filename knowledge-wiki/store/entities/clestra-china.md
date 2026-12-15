---
name: clestra-china
description: 중국 법인 Clestra China(옛 Clestra Shanghai). 중국 판매 회사로 Taicang 공장과 SO serial 번호 pool을 공유하고, 중국의 AI 서비스 제한이 AI 도입 계획의 제약이 된다
aliases: ["Clestra China", "CHTC", "China", "Clestra Shanghai", "Shanghai", "CHSH", "CN"]
metadata:
  type: company
---
## 이름 변경과 채번
- 회사명은 원래 "Clestra Shanghai"였고, 2026-07 Clestra China로 변경됐다; DB 데이터와 SO Archive는 Frappe rename이 자동 갱신했고, 코드 하드코딩(codification.py, project_billing_master.py)은 2026-07-20 커밋 `e9c07e15`에서 고쳤다 [source: repo-git-log-part1 | as-of: 2026-07-20]
- 2026-07-05 codification([[code-project-number]])에 Clestra Shanghai serial prefix와 Shanghai↔Taicang 번호 pool 공유(POOL_GROUPS)를 추가했다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-20부터 codification.py의 COMPANY_SERIAL_PREFIX/COMPANY_COUNTRY/POOL_GROUPS에서 회사명이 'Clestra China'이며 serial prefix는 42, China↔[[taicang-factory]] pool을 공유한다 [source: repo-git-log-part1 | as-of: 2026-07-20]

## 생산 관계
- [[taicang-factory]]는 China/Singapore/HK 등 여러 판매 회사의 SO를 생산한다(PBM SO 선택 다이얼로그 회사 필터 해제 근거) [source: repo-git-log-part1 | as-of: 2026-08-13]

## 회계
- 중국 지사는 회계 프로그램으로 [[kingdee-k3]]를 쓰며, [[eclestra]]로 이관할 계획이다. [source: session-account | as-of: 2026-12-02]

## AI 사용 제약 (EXCOM 덱, 2026-11)
- ChatGPT·Claude·Gemini 같은 주요 상용 AI 서비스는 중국에서 제한되어, AI 도입 계획은 로컬 LLM으로 중국에도 같은 서비스를 주는 것을 이유로 들었다([[ai-adoption]]). [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- [[chatgpt-business]]는 중국 법인이 쓸 수 없고, [[claude-api]]로는 중국 법인 데이터를 보내지 않는다는 원칙이 제안됐다. [source: artifact-ai-excom | as-of: 2026-11-17]
- eClestra 운영 DB(2026-09-29까지 30일) 기준 활성 사용자 51명 중 17명(1/3)이 중국이다. [source: artifact-ai-excom | as-of: 2026-11-17]
- [[clea]]는 각 사용자가 이미 볼 수 있는 데이터만 읽으므로 중국 사용자가 한국 단가를 보지 못한다는 답이 준비됐다. [source: artifact-ai-excom | as-of: 2026-11-17]
