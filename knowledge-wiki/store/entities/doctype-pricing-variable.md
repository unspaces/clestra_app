---
name: doctype-pricing-variable
description: Pricing Variable. 가격 계산 변수(이름·라벨·값·출처) 자식 표
aliases: ["Pricing Variable"]
metadata:
  type: doctype
---
## DocType 정의
- `Pricing Variable`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable), 변경 이력 기록(track_changes) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 5개; 필수(*): `variable_name`, `variable_value` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: variable_name:Data, variable_label:Data, variable_value:Float, description:Small Text [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `variable_source` 값: Manual / VP Management([[doctype-vp-management]]) / Estimate Direct Cost([[doctype-estimate-direct-cost]]) / Estimate Glass Costing([[doctype-estimate-glass-costing]]) / Calculated [source: repo-doctypes | as-of: 2026-12-14]
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
