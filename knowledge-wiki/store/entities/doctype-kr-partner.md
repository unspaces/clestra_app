---
name: doctype-kr-partner
description: accounting_kr 거래처(KR Partner). Clestra Customer와 분리된 회계용 거래처 마스터로, 더존 거래처를 그대로 받고 거래처원장·관리항목 A06의 기준이 된다
aliases: ["KR Partner", "거래처", "거래처정보관리", "거래처등록"]
metadata:
  type: doctype
---
## 구조
- [[accounting-kr]]의 거래처 마스터로, Clestra의 Customer([[doctype-customer]])와 섞지 않기 위해 따로 만들었다. [source: session-account | as-of: 2026-12-02]
- 이름은 회사별 `"<code> - <company abbr>"`이다(예: 표본 `T001 - KR`). [source: session-account | as-of: 2026-12-02]
- 표준 관리항목 A06(거래처, [[doctype-kr-management-item]])로 전표([[doctype-kr-voucher]]) 라인에 연결되어 거래처원장(KR Partner Ledger)과 계정별원장 거래처 필터에 쓰인다. [source: session-account | as-of: 2026-12-02]
- 이관 시 더존([[douzone-erp-iu]]) 거래처 마스터를 그대로 받을 수 있게 설계했다. [source: session-account | as-of: 2026-12-02]

## 설계 (회계 계획 문서)
- 더존 거래처는 매출처·매입처·금융기관·카드사·개인을 한 마스터에 담아 Clestra Customer 6,415건과 성격이 달라서, 거래처는 공유하지 않고 KR Partner를 따로 만들어 필요할 때만 Customer·Supplier에 연결하는 계획이다([[artifact-accounting-plan]]). [source: artifact-accounting-plan | as-of: 2026-12-02]
- 계획상 필드는 구분(주요·금융·개인·신용·기타), 사업자등록번호, 대표자, 업태·종목, 세금계산서 담당자, 계좌다. [source: artifact-accounting-plan | as-of: 2026-12-02]
