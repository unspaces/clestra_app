---
name: doctype-kr-voucher
description: accounting_kr의 전표(KR Voucher, 분개 라인 KR Voucher Line). 승인된 라인이 곧 장부가 되는 한국 회계의 핵심 DocType
aliases: ["KR Voucher", "KR Voucher Line", "전표", "전표입력", "분개 라인", "일반전표"]
metadata:
  type: doctype
---
## 구조
- [[accounting-kr]] 앱의 전표 DocType이며 자식 테이블 KR Voucher Line을 가진다. [source: session-account | as-of: 2026-12-02]
- KR Voucher Line 필드: dc, account, amount, partner([[doctype-kr-partner]]), remark_code, remark, is_auto_cash, mng_item_1..8 / mng_code_1..8 / mng_name_1..8, currency / exchange_rate / foreign_amount, budget_code, fund_item, settles_line. [source: session-account | as-of: 2026-12-02]
- 관리항목([[doctype-kr-management-item]]) 슬롯 i는 계정([[doctype-kr-account]])의 i번째 관리항목이며 validate_lines가 mng_item_i를 채운다(최대 8개). [source: session-account | as-of: 2026-12-02]
- `source_key`(Data, read_only, no_copy, search_index) 필드로 결산·상각 등 자동 생성 전표의 중복을 막는다(예: `DEPR|from|to`, `REV|name`, `PREPAID|from|to`). [source: session-account | as-of: 2026-12-02]
- 번호 규칙은 [[code-kr-voucher-number]]: 전표번호 `<abbr>-V<yyyymmdd>-00001`, 승인 시 회계번호 `<abbr>-A<yyyymmdd>-00001`. [source: session-account | as-of: 2026-12-02]

## 규칙
- 차변·대변 합계가 다르면 저장되지 않는다(set_totals). [source: session-account | as-of: 2026-12-02]
- 입금·출금 전표에는 현금 분개가 자동으로 들어간다(set_cash_line, is_auto_cash). [source: session-account | as-of: 2026-12-02]
- 계정에 연결한 관리항목은 차대필수·차변필수·대변필수·필수아님 설정대로 검사한다. [source: session-account | as-of: 2026-12-02]
- 미결(Pending) 전표를 승인하면 회계번호가 붙고 Approved가 되며, 승인해제하면 다시 미결이 된다. 승인 상태는 docstatus가 아니라 status 필드다. [source: session-account | as-of: 2026-12-02]
- 승인·승인해제는 [[role-kr-accounting-manager]]만 가능하다(_approval_guard). [source: session-account | as-of: 2026-12-02]
- 결의마감·승인마감된 날짜는 입력·승인이 막힌다(utils.check_not_closed, KR Voucher Closing; [[doctype-kr-fiscal-period]]). [source: session-account | as-of: 2026-12-02]
- 장부·보고서는 승인된 전표만 반영한다. [source: session-account | as-of: 2026-12-02]
- 전표 목록에서 여러 건을 체크해 일괄 승인·승인해제(`accounting_kr.api.approve_many`, KR Accounting Manager만)하며 이미 그 상태인 전표는 건너뛴다. [source: session-account | as-of: 2026-12-02]
- 회계환경설정([[doctype-kr-accounting-settings]])의 auto_approve(저장 즉시 승인, [[ecount]] 방식)가 추가되었으나 꺼져 있다. [source: session-account | as-of: 2026-12-02]

## 더존식 입력 화면 (kr_voucher.js)
- 관리항목 패널([[douzone-erp-iu]] 방식): 분개 라인을 선택하면 표 아래에 그 계정의 관리항목 입력란이 나오고, 필수 항목이 표시되며 거래처 같은 항목은 마스터에서 골라 코드와 이름이 함께 들어간다. [source: session-account | as-of: 2026-12-02]
- 적요 선택: 계정별적요(KR Account Remark)에 등록한 적요를 패널에서 고르면 적요코드와 적요가 채워진다. [source: session-account | as-of: 2026-12-02]
- 건별 반제: 반제 계정을 반대변으로 입력하면 반제 버튼이 나오고, 원인전표별 잔액을 보여 주며 일부 금액·여러 건을 반제할 수 있다. 잔액 초과와 계정 불일치는 서버(voucher_api.validate_settlement)에서도 막는다. [source: session-account | as-of: 2026-12-02]
- 단축키: F5 분개라인 추가, Alt+A 차액채움, Alt+S 전표추가(저장 후 새 전표), Alt+C 전표복사. 차액채움은 표 아래 버튼으로도 된다. [source: session-account | as-of: 2026-12-02]
- Frappe가 Alt+A를 저장 버튼에 자동 배정해 차액채움 때 저장이 함께 시도되던 문제를 document capture keydown으로 더존 단축키가 먼저 처리되게 고쳤다. [source: session-account | as-of: 2026-12-02]
- 전표복사: 전표 목록에서 한 건을 골라 오늘 일자의 새 전표로 복사한다. [source: session-account | as-of: 2026-12-02]
- 헤드리스 브라우저 검증에서 반제할 때마다 원인전표 잔액이 1,100 → 700 → 300으로 줄고 잔액보다 큰 금액은 거부되었다. [source: session-account | as-of: 2026-12-02]
- 미구현(2026-12-02 기준): 부가세·어음·자산·차입금 연동 보조창(5~7단계), 더존식 승인 옵션(회계번호 재채번, 번호 직접 지정, 일자 변경 승인). [source: session-account | as-of: 2026-12-02]

## 설계 (회계 계획 문서)
- 계획상([[artifact-accounting-plan]]) 헤더 필드는 회계단위, 작성부서·사원, 회계일자, 전표구분(대체·입금·출금), 전표유형, 상태(미결·승인), 회계번호, 승인자다. [source: artifact-accounting-plan | as-of: 2026-12-02]
- 계획상 분개 라인(KR Voucher Line)은 차대, 계정, 금액, 적요, 거래처, 관리항목 1~8(코드·내역), 외화·환율, 예산, 자금과목, 반제 원인 라인, 연동 문서를 담는다. [source: artifact-accounting-plan | as-of: 2026-12-02]
- 계획상 전표승인 화면은 일괄 선택, 승인·승인해제, 회계번호 재채번, 번호 지정, 일자 변경을 지원한다(2단계). [source: artifact-accounting-plan | as-of: 2026-12-02]

## 이카운트 방식 입력
- 이카운트([[ecount]]) 입력 화면(입금보고서, 지출결의서, 매출전표 I, 매입전표 I; Page `kr-fast-entry`)도 저장하면 같은 KR Voucher를 만든다. [source: session-account | as-of: 2026-12-02]

## 변경 이력 (repo-git-log-part2)
- c4ce093c: 전표입력 화면 — 분개 라인을 선택하면 그 계정의 관리항목을 아래 패널에서 입력(필수 표시), 적요 선택, 반제 계정은 원인전표 잔액을 조회해 일부·여러 건 반제(서버가 잔액 초과·계정 불일치 차단), 단축키 F5 라인 추가 / Alt+A 차액채움 / Alt+S 전표추가 / Alt+C 전표복사(Frappe가 Alt+A를 Save에 배정해 capture 단계에서 먼저 처리) [source: repo-git-log-part2 | as-of: 2026-12-02]
