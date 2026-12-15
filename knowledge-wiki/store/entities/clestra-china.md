---
name: clestra-china
description: 중국 법인. 중국 영업과 태창 공장
aliases: ["Clestra China", "CHTC", "China", "Clestra Shanghai"]
metadata:
  type: company
---

## 이름 변경과 채번
- 회사명은 원래 "Clestra Shanghai"였고, 2026-07 Clestra China로 변경됐다; DB 데이터와 SO Archive는 Frappe rename이 자동 갱신했고, 코드 하드코딩(codification.py, project_billing_master.py)은 2026-07-20 커밋 `e9c07e15`에서 고쳤다 [source: repo-git-log-part1 | as-of: 2026-07-20]
- 2026-07-05 codification에 Clestra Shanghai serial prefix와 Shanghai↔Taicang 번호 pool 공유(POOL_GROUPS)를 추가했다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-20부터 codification.py의 COMPANY_SERIAL_PREFIX/COMPANY_COUNTRY/POOL_GROUPS에서 회사명이 'Clestra China'이며 serial prefix는 42, China↔[[taicang-factory]] pool을 공유한다 [source: repo-git-log-part1 | as-of: 2026-07-20]
- [[taicang-factory]]는 China/Singapore/HK 등 여러 판매 회사의 SO를 생산한다(PBM SO 선택 다이얼로그 회사 필터 해제 근거) [source: repo-git-log-part1 | as-of: 2026-08-13]
## 회계
- 중국 지사는 회계 프로그램으로 [[kingdee-k3]]를 쓰며, eClestra로 이관할 계획이다. [source: session-account | as-of: 2026-12-02]
