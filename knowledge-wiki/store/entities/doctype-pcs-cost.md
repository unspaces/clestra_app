---
name: doctype-pcs-cost
description: PCS Cost. PCS의 원가 행(예산·파티션 타입·원가 코드·출처·금액)
aliases: ["PCS Cost"]
metadata:
  type: doctype
---
## DocType 정의
- `PCS Cost`는 Clestra Quotation 모듈(폴더 `clestra_quotation`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 9개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-pcs-cost-code]]: `cost_code` ("Cost Code") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `product_type` ("Partition Type") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: budget:Data, pinned:Check, amount:Currency, quotation_amount:Currency, so_amount:Currency, remark:Small Text [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `source` 값: Quotation / Sales Order / % of Sales / Manual; `pinned`로 고정하고 견적 금액·SO 금액을 함께 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-pcs]](`costs`) [source: repo-doctypes | as-of: 2026-12-14]
