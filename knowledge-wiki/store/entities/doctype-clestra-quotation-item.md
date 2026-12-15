---
name: doctype-clestra-quotation-item
description: Clestra Quotation Item. Clestra Quotation의 견적 품목 행(ID Code=Quotation Master·VP·유리·원가 코드별 결과·Zone·도어 세트·관리비). 견적 금액과 PCS 원가가 이 행에서 계산된다
aliases: ["Clestra Quotation Item", "견적 행", "clestra_quotation_item"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Quotation Item`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]

## 필드
- 필드 47개; 필수(*): `qty` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-point-value]]: `vp_rate` ("Point Value") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `product_type` ("Product Type") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-quotation-master]]: `quotation_master` ("ID Code") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-selection-library]]: `glass_type_a` ("Glass Type A"), `glass_type_b` ("Glass Type B") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `uom` ("Unit") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `glass_thk_a`: 5/6/8/10/12; `glass_thk_b`: 5/6/8/10/12 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: item_name:Data, rate:Float, amount:Currency, base_amount:Currency, ch:Int, width:Int, tempered_glass_a:Check, glass_cost_a:Currency, glass_cost_b:Currency, glass_btn:Button, is_double_partitions:Check, qty:Float, aa10_result:Currency, ac40_result:Currency, ab20_result:Currency, ab44_result:Currency, ac33_result:Currency, ab30_result:Currency, ac34_result:Currency, ad43_result:Currency, ad41_result:Currency, ab52_result:Currency, sp1_result:Currency, tempered_glass_b:Check, item_description:Text Editor [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: master_rate:Currency, zone:Data, accy_consol:Check, on_hold:Check, print_hide_rate:Check, zone_section:Data, door_group:Data, section_length:Float, id_code:Data, zone_ch:Int, mgmt_fee_pct:Percent, qty_per_door:Float [source: repo-doctypes | as-of: 2026-12-14]

## 구조와 쓰임
- 원가 코드별 결과 칸: AA10 (Factory), AC40 (Glass), AB20 (Install), AB44 (Cleaning), AC33 (Caulking), AB30 (Transp.), AC34 (HW), AD43 (Waste), AD41 (Contingency), AB52 (PM), SP1 (Royalty) [source: repo-doctypes | as-of: 2026-12-14]
- `door_part` 값: Frame / Active Leaf / Inactive Leaf / Hardware; Zone·Zone CH·벽 LM·도어 세트·관리비(%)·도어당 수량 칸이 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-clestra-quotation]](`items`) [source: repo-doctypes | as-of: 2026-12-14]

## 변경 이력
- 2026-02-11 `c810c42d` ClestraQuotationItem import 경로를 `clestra_app`에서 `clestra_selling`으로 고쳤다(이때 이미 clestra_selling 모듈 소속) [source: repo-git-log-part1 | as-of: 2026-02-11]
- 필드 추가 이력(zone·uom·accy_consol, on_hold·print_hide_rate, door_part, id_code, mgmt_fee_pct 등)은 [[doctype-clestra-quotation]]의 변경 이력에 있다 [source: repo-git-log-part2 | as-of: 2026-10-13]
