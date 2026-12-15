---
name: doctype-kr-fiscal-period
description: accounting_kr 회계기수(KR Fiscal Period)와 전표마감(KR Voucher Closing); 초기이월·예산·차기이월의 기준 단위이고 마감한 날짜의 전표 입력·승인을 막는다
aliases: ["KR Fiscal Period", "회계기수", "KR Voucher Closing", "전표마감", "결의마감", "승인마감"]
metadata:
  type: doctype
---
## 구조
- 회계기수는 초기이월([[doctype-kr-opening-balance]])·예산([[doctype-kr-budget]])·차기이월의 기준 단위다([[accounting-kr]]). [source: session-account | as-of: 2026-12-02]
- KR Voucher Closing으로 결의마감·승인마감을 걸면 그 날짜의 전표([[doctype-kr-voucher]]) 입력·승인이 막힌다(utils.closing_level, check_not_closed). [source: session-account | as-of: 2026-12-02]
- 차기이월 버튼은 kr_fiscal_period.js에 둔다. [source: session-account | as-of: 2026-12-02]
- 예산 보고서는 회계기수가 비어 있으면 열리지 않아 오늘이 속한 기수를 자동으로 채운다. [source: session-account | as-of: 2026-12-02]
