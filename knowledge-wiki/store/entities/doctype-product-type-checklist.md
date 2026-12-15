---
name: doctype-product-type-checklist
description: Product Type Checklist. 제품 계열 체크(BaYa·P61A·LOFT·M1·Mplus·BTJ6·pleinAir·OPW·기타) 자식 표
aliases: ["Product Type Checklist"]
metadata:
  type: doctype
---
## DocType 정의
- `Product Type Checklist`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 9개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: baya:Check, p61a:Check, loft:Check, m1:Check, mplus:Check, others:Text, btj6:Check, pleinair:Check, operable_wall:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-inspection]](`product_type`), [[doctype-site-check]](`product_type`) [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 참조하는 커스텀 DocType(1곳): [[doctype-product-options]](`product_option`) [source: repo-doctypes | as-of: 2026-12-14]
