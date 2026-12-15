---
name: doctype-selection-library-product-type
description: Selection Library Product Type. Selection Library 값이 적용되는 Product Type 행 — CSO의 CL/CH Type·Base Type 드롭다운을 제품별로 거르는 기준
aliases: ["Selection Library Product Type", "related_product_type", "제품 적용범위"]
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
- 2026-08-14 `92f81532`로 신설: Selection Library에 제품 적용범위(Product Type)를 두어 [[doctype-clestra-sales-order]] clch_type/base_type 드롭다운을 행의 finished_items([[doctype-sales-order-finished-items]]).product_type으로 거른다; 기존 related_product([[doctype-product-name]] 링크, [[doctype-project-references]]·[[doctype-so-archive-index]]와 공유 child)를 재사용하지 않고 별도 표로 만들었다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-26 `179d76f9` 2026-08-14에는 그리드 set_query에만 적용범위 필터가 붙고 CSO custom-subrow의 Ceiling & Base 모달은 opt_name + is_active만 써서 목록이 달랐다(~2026-08-26까지); 이제 모달 Link 2개도 같은 서버 쿼리 selection_library_by_product_type를 행 product_type과 함께 쓴다 — 예 product_type='Mplus (P94+)' → bead/KLP/KLP30/KLP85 for POD(KLP34=pleinAir, KLP35·KLP50=M1은 제외) [source: repo-git-log-part1 | as-of: 2026-08-26]
