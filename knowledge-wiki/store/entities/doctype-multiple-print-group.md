---
name: doctype-multiple-print-group
description: Multiple Print Group. 제품 타입·인쇄 그룹·순서·도어 세트/개폐 방식 조합 행(인쇄 그룹 지정용 자식 표)
aliases: ["Multiple Print Group"]
metadata:
  type: doctype
---
## DocType 정의
- `Multiple Print Group`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 5개; 필수(*): `group_name` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-print-group]]: `group_name` ("Group Name") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `product_type` ("Product Type") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `door_set_type`: Single/Pair; `door_open_type`: Swing/Sliding [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: group_order:Int [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
