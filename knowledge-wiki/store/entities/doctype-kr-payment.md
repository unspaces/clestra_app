---
name: doctype-kr-payment
description: accounting_kr 지급내역입력(KR Payment)과 지급조건(KR Payment Term). 미지급 건 지급 전표 생성
aliases: ["KR Payment", "KR Payment Term", "지급내역입력", "지급조건등록", "지급관리"]
metadata:
  type: doctype
---
## 구조
- KR Payment: payment_date, deposit_account, payment_status(Draft/Posted), voucher, total + Row(partner, account, origin_voucher, origin_line, due_date, open_amount, pay_amount). [source: session-account | as-of: 2026-12-02]
- 지급일 기준 미지급 건(voucher_api.open_items)을 불러와 Dr AP(settles_line) / Cr 예금 전표를 만든다. [source: session-account | as-of: 2026-12-02]
- KR Payment Term: partner, months_after, pay_day, pay_method, deposit_account. [source: session-account | as-of: 2026-12-02]
- 지급이체파일생성은 은행별 파일 규격이 필요해 회색 메뉴로 남았다. [source: session-account | as-of: 2026-12-02]
