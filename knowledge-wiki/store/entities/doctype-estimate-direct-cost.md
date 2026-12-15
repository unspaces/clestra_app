---
name: doctype-estimate-direct-cost
description: Estimate Direct Cost(EDC). 견적 직접비(설치 인건비·물류·장비 운반·현장 자재·폐기물) 항목별 회사 단가(기본·지역) 마스터
aliases: ["Estimate Direct Cost", "EDC"]
metadata:
  type: doctype
---
## DocType 정의
- `Estimate Direct Cost`는 Clestra Quotation 모듈(폴더 `clestra_quotation`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `EDC-.expense_item.-.comp_abbr.-.YY.-.MM.-.#.` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 15개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `uom` ("Unit") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `labor_inst`: Protection Labor/Layout & Marking Labor/Glass Installation Labor/Misc. Product Installation/Partition Labor/Glass Clean; `logis_handling`: Vertical Lifting/Material Handling; `equip_freight`: Ladder Truck Freight/Sky Lift Freight/Forklift Freight/1-Ton Truck Freight/5-Ton Truck Freight [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `site_material`: Protection Materials/Misc. Materials Cost/Film Materials/Fabric Materials; `expense_item`: Protection Labor/Layout & Marking Labor/Glass Installation Labor/Misc. Product Installation/Partition Labor/Glass Clean; `waste_mngt`: General Waste Disposal/Industrial Waste Disposal [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: rate:Currency, remark:Small Text, reg_rate:Currency, comp_abbr:Data, qty:Int [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `expense_cat` 값: Labor & Installation / Logistics & Handling / Equipment & Freight / Site Materials / Waste Management [source: repo-doctypes | as-of: 2026-12-14]
- 항목 예: Protection Labor, Layout & Marking Labor, Glass Installation Labor, Partition Labor, Vertical Lifting, Ladder Truck/Sky Lift/Forklift/1-Ton/5-Ton Truck Freight, General/Industrial Waste Disposal [source: repo-doctypes | as-of: 2026-12-14]
- `cost_code` 값: AA10 / AC40 / AB44 / AC33 / AB30 / AC34 / AD43 / AD41 / AB52 / SP1 / AC35 / AD37 / AC36 / AD71 / AB20; 기본 단가(`rate`)와 지역 단가(`reg_rate`)를 둔다 [source: repo-doctypes | as-of: 2026-12-14]
