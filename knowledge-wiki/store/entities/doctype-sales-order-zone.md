---
name: doctype-sales-order-zone
description: Sales Order Zone. CSO의 Zone 요약 행(제품 타입·LM·M²·부위별 색·CH/PH·CL/CH·베이스·할인)
aliases: ["Sales Order Zone"]
metadata:
  type: doctype
---
## DocType 정의
- `Sales Order Zone`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `hash` [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 23개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: `zone_color_frame`, `zone_color_transom`, `zone_color_leaf`, `zone_color_lipseal`, `zone_color_panel`, `zone_color_clch`, `zone_color_base`, `zone_color_junction` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `product_type` ("Product Type") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project` ("Project") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-selection-library]]: `clch_type` ("CL/CH Type"), `base_type` ("Base Type") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: total_lm:Float, total_square_m:Float, zone_name:Data, zone_overall_color:Data, ch:Data, ph:Data, ceiling_visible:Int, base_visible_h:Int, manufacturer_dc:Percent, project_name:Data, zone:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-clestra-sales-order]](`zone_summary`) [source: repo-doctypes | as-of: 2026-12-14]
