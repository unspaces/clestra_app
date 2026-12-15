---
name: doctype-kr-management-item
description: accounting_kr 관리항목(KR Management Item)과 관리내역(KR Management Value). 더존식 계정별 보조 관리 차원(거래처·코스트센터 등)으로, 전표 라인 8개 슬롯과 관리항목별 손익 보고서의 기준
aliases: ["KR Management Item", "KR Management Value", "관리항목", "관리내역", "관리항목등록"]
metadata:
  type: doctype
---
## 구조
- 관리항목 코드는 A/B/C/D + 2자리로 검증한다. [source: session-account | as-of: 2026-12-02]
- 표준 관리항목은 A06(거래처([[doctype-kr-partner]]), system_item) 하나만 등록했고, 나머지 코드는 더존([[douzone-erp-iu]]) 실제 자료로 채우기로 했다. [source: session-account | as-of: 2026-12-02]
- KR Management Value의 이름은 `scoped_name(company, f"{management_item}-{value_code}")`이다. [source: session-account | as-of: 2026-12-02]
- 전표([[doctype-kr-voucher]]) 라인은 관리항목 1~8(mng_item/mng_code/mng_name)을 담아 더존 전표 한 줄(계정, 차대, 금액, 적요, 거래처, 관리항목 1~8)을 그대로 받을 수 있다. [source: session-account | as-of: 2026-12-02]
- 관리항목별·코스트센터별·프로젝트별 손익 보고서(KR Profit by Management Item, 피벗, 메뉴 3개가 `?management_item=`으로 공유)가 8개 슬롯을 union해 집계한다. [source: session-account | as-of: 2026-12-02]

## 설계 (회계 계획 문서)
- 계획상([[artifact-accounting-plan]]) KR Management Item(관리항목등록)은 A·B·C·D 타입 코드, 형태(일반·날짜·금액·수량·율), 코드 여부를 가진다. [source: artifact-accounting-plan | as-of: 2026-12-02]
- 계획상 KR Management Value(관리내역등록)는 사용자 정의 관리항목(A21~A25, D 타입)의 내역 코드를 담는다. [source: artifact-accounting-plan | as-of: 2026-12-02]
