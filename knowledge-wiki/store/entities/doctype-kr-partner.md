---
name: doctype-kr-partner
description: accounting_kr 거래처(KR Partner). Clestra Customer와 분리된 회계용 거래처 마스터
aliases: ["KR Partner", "거래처", "거래처정보관리", "거래처등록"]
metadata:
  type: doctype
---
## 구조
- [[accounting-kr]]의 거래처 마스터로, Clestra의 Customer와 섞지 않기 위해 따로 만들었다. [source: session-account | as-of: 2026-12-02]
- 이름은 회사별 `"<code> - <company abbr>"`이다(예: 표본 `T001 - KR`). [source: session-account | as-of: 2026-12-02]
- 표준 관리항목 A06(거래처)로 전표 라인에 연결되어 거래처원장(KR Partner Ledger)과 계정별원장 거래처 필터에 쓰인다. [source: session-account | as-of: 2026-12-02]
- 이관 시 더존 거래처 마스터를 그대로 받을 수 있게 설계했다. [source: session-account | as-of: 2026-12-02]
