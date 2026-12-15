---
name: doctype-kr-account
description: accounting_kr 계정등록(KR Account). 회사별 계정과목과 계정별 관리항목(최대 8개)을 정의하는 회계 마스터; 전표 라인의 관리항목 슬롯과 손익 구분이 여기서 정해진다
aliases: ["KR Account", "계정등록", "KR Account Management Item", "계정과목", "계정별 관리항목"]
metadata:
  type: doctype
---
## 구조
- [[accounting-kr]]의 계정 마스터이며 이름은 `"<code> - <company abbr>"`이다(예: 표본 `T0101 - KR`). [source: session-account | as-of: 2026-12-02]
- 자식 테이블 KR Account Management Item으로 계정별 관리항목을 최대 8개 연결하며, required 값은 A(차대필수)/D(차변필수)/C(대변필수)/X(필수아님)이다. [source: session-account | as-of: 2026-12-02]
- 계정의 i번째 관리항목이 [[doctype-kr-voucher]] 라인의 mng_item_i 슬롯이 된다. [source: session-account | as-of: 2026-12-02]
- 전표 검사 시 계정의 회사와 기표여부를 확인한다. [source: session-account | as-of: 2026-12-02]
- account_class로 손익 계정을 구분하며 재무제표의 Net Income 계산에 쓴다. [source: session-account | as-of: 2026-12-02]
- 계정별적요(KR Account Remark)에 적요코드·적요를 등록해 전표 입력 패널에서 고른다. [source: session-account | as-of: 2026-12-02]
- 실제 계정과목표는 더존([[douzone-erp-iu]]) 자료를 받아야 채울 수 있다. [source: session-account | as-of: 2026-12-02]

## 설계 (회계 계획 문서)
- 계획상([[artifact-accounting-plan]]) 계정등록 화면에 대응하며 필드는 코드(기본 5자리, 최대 10자리), 레벨(과목·항목·세목), 차대구분, 기표여부, 계정구분, 외화 여부, 연동항목, 건별반제, 자금계획, 관리항목 표(최대 8개, 필수 A·D·C·X)다. [source: artifact-accounting-plan | as-of: 2026-12-02]
- 작성부서-계정과목 연결과 코스트센터-계정과목 연결은 KR Account 안의 연결 표로 만드는 계획이다(1단계). [source: artifact-accounting-plan | as-of: 2026-12-02]
