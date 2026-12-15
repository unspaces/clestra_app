---
name: doctype-product-type-multiselect
description: Product Type Multiselect. 제품(Product Name)을 여러 개 고르는 자식 표
aliases: ["Product Type Multiselect"]
metadata:
  type: doctype
---
## DocType 정의
- `Product Type Multiselect`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-name]]: `product_type` ("Product Type") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이름과 라벨은 Product Type이지만 `product_type` 필드의 Link 대상은 Product Type이 아니라 Product Name이다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-project-references]](`product_type`), [[doctype-selection-library]](`related_product`), [[doctype-so-archive-index]](`product_type`) [source: repo-doctypes | as-of: 2026-12-14]
