---
name: doctype-vp-bom
description: VP BOM. VP Management의 원가 품목 행(재료비/인건비·품목·수식)
aliases: ["VP BOM"]
metadata:
  type: doctype
---
## DocType 정의
- `VP BOM`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 5개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-formula-library]]: `formula` ("Formula") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `cost_type`: Material Cost/Labor Cost [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: item_name:Data, description:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-vp-management]](`vp_bom`) [source: repo-doctypes | as-of: 2026-12-14]
