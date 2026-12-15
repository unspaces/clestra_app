---
name: doctype-product-features
description: Product Features. 현장 점검용 제품 특징 체크(Offset/Center/Single/Double Glazing·기타) 자식 표
aliases: ["Product Features"]
metadata:
  type: doctype
---
## DocType 정의
- `Product Features`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 5개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: offset_glazing:Check, center_glazing:Check, single_glazing:Check, double_glazing:Check, others:Text [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-site-check]](`product_features`) [source: repo-doctypes | as-of: 2026-12-14]
