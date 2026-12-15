---
name: doctype-panel-cover
description: Panel Cover. 패널 커버(표지) 행 — 제품 타입·치수·베이스 타입·설치 방식·색을 담는 자식 표
aliases: ["Panel Cover"]
metadata:
  type: doctype
---
## DocType 정의
- `Panel Cover`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 32개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_name` ("Item Name"), `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: `color` ("Color") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `uom` ("Unit of Measure") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `base_type_synops`: Conti Base (Flush Type)/Synops Base; `base_type_p85a`: New/Old [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: qty:Float, width:Int, ch:Int, ph:Int, uh:Int, base_visible_h:Int, ceiling_visible:Int, under_cut:Int, panel_crh:Int, panel_trh:Int, abl_a:Int, abl_b:Int, top:Int, conti_base:Int, lm:Int, print_hide:Check, add_desc:Data, product_keyword:Data, show_qty_bracket:Check, pw:Int, panel_install_std:Check, panel_install_free_stand:Check, panel_install_gap_15:Check, panel_install_bi_block:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `product_type` Select 값: BTJ6 / M1(P94) / M82(LOFT) / Mplus / P61A / P85A / P85A(Bi-Block) / pleinAir / Synops [source: repo-doctypes | as-of: 2026-12-14]
- 설치 방식 체크: Standard / Free Standing / GAP 15 / Bi-Block; `handle_direct` 값: RH / LH / RHR / LHR [source: repo-doctypes | as-of: 2026-12-14]
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
