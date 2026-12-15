---
name: doctype-kr-closing-data
description: accounting_kr 결산자료입력(KR Closing Data)과 기간비용(KR Prepaid Expense). 결산전표(결산자료·기간비용)를 자동 생성하는 입력 문서
aliases: ["KR Closing Data", "결산자료입력", "KR Prepaid Expense", "기간비용", "선급비용"]
metadata:
  type: doctype
---
## 구조
- KR Closing Data: closing_date, title, voucher + Row(item, debit_account, credit_account, amount, cost_center, remark). 저장 후 결산 전표([[doctype-kr-voucher]])를 생성한다([[accounting-kr]]). [source: session-account | as-of: 2026-12-02]
- KR Prepaid Expense: prepaid_account, expense_account, cost_center, start_date, end_date, amount. 기간비용 결산전표는 일할로 계산하며 `source_key="PREPAID|from|to"`로 중복을 막는다. [source: session-account | as-of: 2026-12-02]
- 결산 기능 묶음(closing.py): 역분개(`REV|name`), 차기이월([[doctype-kr-opening-balance]]), 외화평가(통화별 잔액×입력 환율 "USD=1380,…"), 기간비용, 결산자료 전표. [source: session-account | as-of: 2026-12-02]
- 표본 데이터에 선급보험료와 결산자료 1건이 들어 있다. [source: session-account | as-of: 2026-12-02]
