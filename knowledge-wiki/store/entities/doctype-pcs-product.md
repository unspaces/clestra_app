---
name: doctype-pcs-product
description: PCS Product. PCS의 파티션 타입별 수량 행(LM/M2, 이중·단판 유리·솔리드 LM, 도어 수)
aliases: ["PCS Product"]
metadata:
  type: doctype
---
## DocType 정의
- `PCS Product`는 Clestra Quotation 모듈(폴더 `clestra_quotation`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 9개; 필수(*): `product_type` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `product_type` ("Partition Type") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `uom`: LM/M2 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: total_qty:Float, double_glass:Float, single_glass:Float, solid_panel:Float, doors:Int, sliding_doors:Int, manual_qty:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-pcs]](`products`) [source: repo-doctypes | as-of: 2026-12-14]
