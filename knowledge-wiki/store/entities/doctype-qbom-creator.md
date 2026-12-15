---
name: doctype-qbom-creator
description: QBOM Creator. 견적용 BOM(QBOM)을 만드는 제출형 문서(완제품·회사·통화·자재 행·VP)
aliases: ["QBOM Creator", "QBOM"]
metadata:
  type: doctype
---
## DocType 정의
- `QBOM Creator`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 제출형(is_submittable), 변경 이력 기록(track_changes) [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `prompt` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 26개; 필수(*): `item_code`, `company`, `currency`, `qty`, `rm_cost_as_per` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-currency]]: `currency` ("Currency"), `price_list_currency` ("Price List Currency") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Finished Good") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item-group]]: `item_group` ("Item Group") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-price-list]]: `buying_price_list` ("Price List") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project` ("Project") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-qbom-creator]]: `amended_from` ("Amended From") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `uom` ("UOM") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-vp-management]]: `vp_id` ("VP ID") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-warehouse]]: `default_warehouse` ("Default Source Warehouse") [source: repo-doctypes | as-of: 2026-12-14]
- Table `items` ("Items") → [[doctype-qbom-creator-item]] (자식 표 필드 23개, Link 대상 [[doctype-item]], [[doctype-item-group]], [[doctype-uom]], [[doctype-warehouse]]) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: item_name:Data, qbom_creator:HTML, plc_conversion_rate:Float, qty:Float, raw_material_cost:Currency, set_rate_based_on_warehouse:Check, remarks:Text Editor, error_log:Text, rate:Currency, amount:Currency, vp:Int, excluding_vp:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `rm_cost_as_per`(필수) 값: Valuation Rate / Last Purchase Rate / Price List; `status` 값: Draft / Submitted / In Progress / Completed / Failed / Cancelled [source: repo-doctypes | as-of: 2026-12-14]
- VP 관련 필드: `vp`("VP Rate"), `excluding_vp`, `vp_id`(VP Management) [source: repo-doctypes | as-of: 2026-12-14]
