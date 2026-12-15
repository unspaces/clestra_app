---
name: doctype-product-type
description: Product Type. 제품 타입 마스터; Item.product_type 등 여러 필드가 Link로 참조
aliases: ["Product Type", "제품 타입"]
metadata:
  type: doctype
---
## DocType 정의
- `Product Type`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 변경 이력 기록(track_changes) [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:type_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: All, Design Manager, Manufacturing Manager, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 4개; 필수(*): `type_name` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-name]]: `product_name` ("Product Name") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: type_name:Data, is_active:Check, description:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- DocType 설명(원문 한국어): 제품 타입 마스터. Item.product_type([[doctype-item]])을 비롯한 8개 필드가 이 마스터를 Link로 참조한다 [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: 타입을 추가하려면 레코드를 1건 만들면 되고, 이름을 바꾸려면 Rename하면 참조하는 모든 문서가 자동 갱신된다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 참조하는 커스텀 DocType(20곳): [[doctype-fabrication-schedule]](`product_type`), [[doctype-multiple-print-group]](`product_type`), [[doctype-print-group]](`product_type`), [[doctype-glass-blind-purchase-order]](`product_type`), [[doctype-opportunities]](`products`), [[doctype-service-request]](`product_type`), [[doctype-project-billing-master-sub-item]](`product_type`), [[doctype-selection-library-product-type]](`product_type`), [[doctype-vp-management]](`product_type`), [[doctype-pcs-cost]](`product_type`), [[doctype-pcs-product]](`product_type`), [[doctype-clestra-quotation-item]](`product_type`), [[doctype-clestra-sales-order]](`zone_product_type`), [[doctype-clestra-sales-order]](`product_type`), [[doctype-clestra-sales-order]](`print_filter_product_type`), [[doctype-design-request-finished-items]](`product_type`), [[doctype-design-request-product]](`prod_type`), [[doctype-sales-order-finished-items]](`product_type`), [[doctype-sales-order-finished-items-new]](`product_type`), [[doctype-sales-order-zone]](`product_type`) [source: repo-doctypes | as-of: 2026-12-14]
