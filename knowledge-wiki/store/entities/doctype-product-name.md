---
name: doctype-product-name
description: Product Name. 제품명·제품 코드·naming series·표시 방식 마스터(제품 계열 이름)
aliases: ["Product Name"]
metadata:
  type: doctype
---
## DocType 정의
- `Product Name`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:naming_series` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: All, Projects Manager, Projects User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 4개; 필수(*): `product_name`, `naming_series`, `naming_preference` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: product_code:Data, product_name:Data, naming_series:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `naming_preference`(필수) 값: Product Code / Product Name / Product Code (Product Name) / Product Name (Product Code) [source: repo-doctypes | as-of: 2026-12-14]
- 이름은 `naming_series` 필드 값으로 정해진다(autoname `field:naming_series`) [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 참조하는 커스텀 DocType(6곳): [[doctype-ai-image-generation]](`product`), [[doctype-ai-image-product]](`product_name`), [[doctype-product-type]](`product_name`), [[doctype-product-type-multiselect]](`product_type`), [[doctype-product-type-table]](`product_type`), [[doctype-product-cover]](`product`) [source: repo-doctypes | as-of: 2026-12-14]
