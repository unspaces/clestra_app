---
name: doctype-kr-opening-balance
description: accounting_kr 초기이월입력(KR Opening Balance). 회계기수별 계정(거래처)별 기초 잔액; 장부 = 승인 전표 + 이 잔액이고 차기이월이 다음 기수 것을 만든다
aliases: ["KR Opening Balance", "초기이월입력", "초기이월", "기초잔액"]
metadata:
  type: doctype
---
## 구조
- 회계기수([[doctype-kr-fiscal-period]])별 기초 잔액을 계정(선택적으로 거래처)별로 넣고, 장부의 이월 금액에 합산된다. [source: session-account | as-of: 2026-12-02]
- 장부 = 승인된 KR Voucher Line([[doctype-kr-voucher]]) + KR Opening Balance. [source: session-account | as-of: 2026-12-02]
- 차기이월(closing.carry_forward)은 다음 기수의 KR Opening Balance를 생성하고 손익은 retained_earnings_account로 넘긴다. [source: session-account | as-of: 2026-12-02]
- 이월과 당기 금액이 시산표·원장·거래처원장에서 같은 값으로 나오는지 selfcheck로 검증했다. [source: session-account | as-of: 2026-12-02]
