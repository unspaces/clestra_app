---
name: doctype-kr-budget
description: accounting_kr 예산(KR Budget). 코스트센터·계정·월별 예산의 신청·배정·조정과 승인을 담고, 예실대비 보고서의 기준이 된다
aliases: ["KR Budget", "예산관리", "예산신청", "예산배정", "예산조정"]
metadata:
  type: doctype
---
## 구조
- [[accounting-kr]]의 예산 문서다; 필드: fiscal_period([[doctype-kr-fiscal-period]]), budget_kind(Request/Allocation/Adjustment), cost_center, title, budget_status(Pending/Approved), total + Row(account, month 1~12, amount). [source: session-account | as-of: 2026-12-02]
- 예산 = 승인된 배정 + 조정이며, 예실대비현황·예실대비손익계산서가 이를 실적과 비교한다. [source: session-account | as-of: 2026-12-02]
- 예산 승인은 전표 승인과 같은 [[role-kr-accounting-manager]] 역할이 필요하다. [source: session-account | as-of: 2026-12-02]
