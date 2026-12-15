---
name: doctype-condition-formula-detail
description: Condition Formula Detail. Formula Library 조건부 수식의 조건·결과 수식 행
aliases: ["Condition Formula Detail"]
metadata:
  type: doctype
---
## DocType 정의
- `Condition Formula Detail`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 4개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: condition:Small Text, result_formula:Small Text, else_condition:Check, description:Small Text [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 조건부 수식은 행마다 `condition`과 `result_formula`를 두고, `else_condition`이 체크된 행이 나머지 경우를 맡는다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-formula-library]](`conditions`) [source: repo-doctypes | as-of: 2026-12-14]
