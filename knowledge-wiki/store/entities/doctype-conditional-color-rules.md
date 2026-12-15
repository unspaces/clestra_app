---
name: doctype-conditional-color-rules
description: Conditional Color Rules. Product Color의 조건부 색상 규칙 행
aliases: ["Conditional Color Rules"]
metadata:
  type: doctype
---
## DocType 정의
- `Conditional Color Rules`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 5개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `value` ("Value") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: `result_color` ("Result Color") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: is_else:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 규칙은 `field_name`(Door Frame / Leaf Item Code / Sub Contract / Door Option)을 `condition`(= / Not Equal / In / Not In)으로 Item 값(`value`)과 비교해 `result_color`(Product Color)를 정하고, `is_else` 행이 그 밖의 경우다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-product-color]](`conditional_color_rule`) [source: repo-doctypes | as-of: 2026-12-14]
