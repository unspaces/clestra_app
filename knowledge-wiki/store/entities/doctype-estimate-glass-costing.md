---
name: doctype-estimate-glass-costing
description: Estimate Glass Costing. 공급사·유리 종류·두께·가공 조건별 견적 유리 단가 마스터
aliases: ["Estimate Glass Costing"]
metadata:
  type: doctype
---
## DocType 정의
- `Estimate Glass Costing`는 Clestra Quotation 모듈(폴더 `clestra_quotation`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `format:{supplier_name_abbr}-{glass_type}-{thk}T-{YY}{MM}` [source: repo-doctypes | as-of: 2026-12-14]
- title_field: `glass_type` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 20개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-selection-library]]: `glass_type` ("Glass Type") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-supplier]]: `supplier` ("Supplier") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: is_curved:Check, has_grooving:Check, width:Int, height:Int, rate:Currency, is_tempered:Check, is_low_iron:Check, is_magic:Check, is_border_painted:Check, is_default:Check, is_active:Check, is_back_painted:Check, supplier_name_abbr:Data, is_clear:Check, is_laminated:Check, is_non_tempered:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이름 형식 `{supplier_name_abbr}-{glass_type}-{thk}T-{YY}{MM}`; `thk` 값: 5 / 6 / 8 / 10 / 12 [source: repo-doctypes | as-of: 2026-12-14]
- 가공·종류 체크: Curved, Grooving, Tempered, Non-Tempered, Low-Iron, Magic Glass, Border Painted, Back-Painted, Clear, Laminated [source: repo-doctypes | as-of: 2026-12-14]
