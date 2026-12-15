---
name: doctype-kr-statement-format
description: accounting_kr 재무제표양식지정(KR Statement Format). 재무상태표·손익계산서·제조원가보고서의 행(계정 범위·수식) 정의; KR Financial Statement 보고서가 이 양식으로 조회한다
aliases: ["KR Statement Format", "KR Statement Format Row", "재무제표양식지정", "재무제표 양식"]
metadata:
  type: doctype
---
## 구조
- 양식마다 행(KR Statement Format Row: row_code, row_label, row_type, account_from/to, formula, negate, indent, bold)을 정의한다. [source: session-account | as-of: 2026-12-02]
- row_type은 Title(제목), Accounts(계정코드 범위 합계), Formula(다른 행을 더하고 빼는 수식), Net Income(당기순이익) 네 종류이다. [source: session-account | as-of: 2026-12-02]
- 구분은 재무상태표·손익계산서·제조원가보고서이다. [source: session-account | as-of: 2026-12-02]
- KR Financial Statement 보고서가 양식을 골라 조회한다(재무상태표는 종료일 잔액·이월 포함, 손익계산서는 기간 발생액). [source: session-account | as-of: 2026-12-02]
- 처음엔 틀만 있고 행이 비어 있었으며(~2026-12-02 02:47 UTC까지) 실제 행은 더존([[douzone-erp-iu]]) 계정과목([[doctype-kr-account]])·양식을 받아야 채울 수 있다. 표본 데이터에는 재무상태표·손익계산서 양식 2개를 넣었다. [source: session-account | as-of: 2026-12-02]
