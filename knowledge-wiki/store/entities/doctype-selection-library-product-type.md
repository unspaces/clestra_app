---
name: doctype-selection-library-product-type
description: Selection Library Product Type. Selection Library 값이 적용되는 Product Type 행
aliases: ["Selection Library Product Type"]
metadata:
  type: doctype
---
## DocType 정의
- `Selection Library Product Type`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개; 필수(*): `product_type` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `product_type` ("Product Type") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-selection-library]](`related_product_type`) [source: repo-doctypes | as-of: 2026-12-14]

## 변경 이력
- 2026-08-14 `92f81532`로 신설: Selection Library에 제품 적용범위(Product Type)를 두어 CSO clch_type/base_type 드롭다운을 행의 finished_items.product_type으로 거른다; 기존 related_product(Product Name 링크, Project References·SO Archive Index와 공유 child)를 재사용하지 않고 별도 표로 만들었다 [source: repo-git-log-part1 | as-of: 2026-08-14]
