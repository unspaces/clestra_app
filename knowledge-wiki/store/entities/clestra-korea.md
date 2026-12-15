---
name: clestra-korea
description: 한국 법인 Clestra Korea(약어 KR, Clestra Asia 헤드쿼터). 영업·설계·PM과 구미 공장을 운영하며 eClestra 한국어 화면·SO Scan 열람·Item 카탈로그의 기준 회사
aliases: ["Clestra Korea", "클레스트라 코리아", "CHROK", "KR", "CH-KR", "Korea"]
metadata:
  type: company
---
## 조직
- 조직도 데이터(12b6a1bc, [[org-chart]]) 기준 CH-KR 대표는 KIM Jong Oh(~2026-12-31)이고 2027-01-01부터 [[jenny-lee]]다 [source: repo-git-log-part2 | as-of: 2026-11-26]

## 회계 (Account 세션)
- Clestra Asia 헤드쿼터인 한국은 회계 프로그램으로 [[ecount]](이카운트 ERP)를 쓰며, [[eclestra]]로 이관할 계획이다. [source: session-account | as-of: 2026-12-02]
- [[accounting-kr]]의 확인용 가상 표본 데이터가 Clestra Korea 회사(약어 KR, 예: 전표번호 `KR-V…`([[code-kr-voucher-number]]), 계정 `T0101 - KR`)에 들어 있다; 실제 계정과목표가 아니다. [source: session-account | as-of: 2026-12-02]
- Clestra Korea 회계환경설정의 화면 방식은 더존, 저장 즉시 승인은 꺼짐이다. [source: session-account | as-of: 2026-12-02]
- 회계관리 계획 9단계에서 Clestra Korea·Gumi([[gumi-factory]])에 실제 적용할 예정이다([[artifact-accounting-plan]]). [source: session-account | as-of: 2026-12-02]

## eClestra 화면 언어·권한 (hooks.py·PBM 세션)
- hooks.py `app_include_js`의 `clestra_kr_text_v1.js`(`clestra.t(en, ko)`)로 현장 화면 문구는 Korea 회사 사용자에게만 한글, 그 외에는 영어로 나온다 [source: repo-hooks | as-of: 2026-12-14]
- `clestra.t`는 `frappe.boot.clestra_is_korea`를 쓰며, 이 값은 `utils/boot.py`가 User.company → Company.country로 정한다 [source: session-pbm | as-of: 2026-12-09]
- 2026-12-09 기준 활성 사용자 중 회사 국가가 한국인 곳은 Clestra Korea(30명)뿐이다 [source: session-pbm | as-of: 2026-12-09]
- 2026-11-30 Formula Library 세션([[session-formula-library]]) 변경으로 수식 빌더([[formula-builder]]) 연산자 그룹 이름과 변수 툴팁은 Clestra Korea가 아닌 사용자에게 영어로 간다(`api/formula_helper.py`) [source: session-pbm | as-of: 2026-11-30]
- hooks.py `permission_query_conditions`·`has_permission`으로 [[doctype-so-scan]]은 Clestra Korea 직원만 본다(company 필드가 ignore_user_permissions라 훅을 빼면 모두에게 보인다) [source: repo-hooks | as-of: 2026-12-14]
- 2026-12-01 Sales Order 세션([[session-sales-order]]) 재시작으로 SO Scan 열람이 Clestra Korea 직원으로 제한됐다 [source: session-pbm | as-of: 2026-12-01]
- Item `before_insert` 훅 `item_rename.before_insert_remap_company`가 Gumi Factory 사용자가 만든 새 Item의 company를 Clestra Korea(카탈로그)로 보정한다([[gumi-factory]], [[code-item-code]]) [source: repo-hooks | as-of: 2026-12-14]
