---
name: formula-builder
description: Formula Library 폼의 수식 작성 도구(조건·결과·수식 빌더, `/` 선택 창, 변수 검사, 변수 카탈로그). 사용자가 조건식을 손으로 쓰지 않고 골라 오타·미등록 변수를 줄이게 해 준다
aliases: ["조건 빌더", "결과 빌더", "수식 빌더", "Formula Builder", "Condition Builder", "변수 검사", "Variable Check", "get_variable_catalog", "formula_helper", "변수 카탈로그"]
metadata:
  type: module
---
## 구성
- [[doctype-formula-library]] 화면에는 조건·결과·수식 빌더, `/` 선택 창, 변수 검사 버튼, 저장 시 미등록 변수 경고와 Register 버튼이 있다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 빌더의 변수·함수 목록은 `apps/clestra_app/clestra_app/api/formula_helper.py`의 `get_variable_catalog`가 만든다(변수 이름과 공급 목록 포함) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 위키의 변수 표는 `get_variable_catalog(category="Size Calculation")` 결과를 기준으로 만들었다(PBM 32·Sales Order 32 변수) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 두 카탈로그의 차이(위키 초안 기준): `height`는 Sales Order 쪽에만 있고 `qty_custom`은 PBM 쪽에 있다(원문 일부 잘림) [source: session-formula-library-part2 | as-of: 2026-11-30]
- [[doctype-project-billing-master]]는 `formula_helper`를 import하지 않고, `formula_helper`가 PBM 상수를 읽기만 한다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- `/` 선택 창은 Condition 칸에서 `==`, `!=`, `in` 또는 따옴표 뒤에서 열리며 Item 코드만 검색한다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 미등록 변수 경고: General 수식은 Variable Check 창 + Register 버튼, Conditional 수식은 행별 경고 목록만(버튼 없음, 등록은 빌더의 + Variable) [source: session-formula-library-part2 | as-of: 2026-11-30]
- Base Formula가 있는 2차 수식에서는 조건 그리드 빌더(`studio_for_grid`)가 막힌다 [source: session-formula-library-part2 | as-of: 2026-11-30]

## 화면 언어
- 빌더의 연산자 그룹 이름(비교·논리·산술·값)과 변수 툴팁은 한글뿐이라 영어 화면 사용자에게도 한글로 나왔다(~2026-11-30까지) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-30 `formula_helper.py`에 `_EN` 사전(ko→en), `_en(text)`, `_localize(out)`를 넣어 `get_variable_catalog`의 두 반환값을 감쌌다; `User.company == "Clestra Korea"`([[clestra-korea]])면 그대로(한글), 아니면 Compare / Logic / Math / Value와 영어 툴팁(커밋 `200cceda`) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 배포 확인(2026-11-30): 영어 쪽은 서버에서 Clestra China([[clestra-china]]) 사용자로 `get_variable_catalog`를 호출해 확인했고(그 계정으로 브라우저 로그인은 안 함), 한글 쪽은 Administrator 브라우저에서 조건 빌더가 비교·논리·산술·값으로 나오는 것을 확인했다; 위키 영어 스크린샷은 Clestra Hong Kong([[clestra-hong-kong]]) 사용자 호출 결과를 playwright 응답으로 넣어 찍었다(저장 요청 0건) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 이 변경은 변수 이름·계산을 건드리지 않았다; Quotation 세션([[session-quotation]])이 수식 270건 전부에서 변경 전후 supplied 목록·변수 이름 차이 0, 영어 사용자 hint에 한글 0개를 확인했다 [source: session-formula-library-part2 | as-of: 2026-11-30]

## 함수 목록
- 2026-12-04 `has_any`가 `SAFE_FUNCTIONS`에 들어갔지만 견적(Quotation) 함수 목록과 Hinge 수식 범위 목록에서는 빠진다 [source: session-formula-library-part2 | as-of: 2026-12-04]

## 알려진 문구 문제
- 위키와 빌더 툴팁에 "Leaf B에는 공급되지 않음"이라고만 적혀 있어, 실제(Door 행 직속 품목만 Leaf A 속성을 봄)와 다르게 오해될 수 있다; 문구 수정 제안은 2026-12-04 기준 사용자 답 대기 [source: session-formula-library-part2 | as-of: 2026-12-04]
