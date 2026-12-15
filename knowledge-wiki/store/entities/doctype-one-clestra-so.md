---
name: doctype-one-clestra-so
description: One Clestra SO. One Clestra에서 이관한 레거시 Sales Order(머리글 + Zone·품목·BOQ·원가·하드웨어·코드 합계·결재 표)
aliases: ["One Clestra SO", "OC SO"]
metadata:
  type: doctype
---
## DocType 정의
- `One Clestra SO`는 One Clestra 모듈(폴더 `one_clestra`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 변경 이력 기록(track_changes) [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:so_no` [source: repo-doctypes | as-of: 2026-12-14]
- title_field: `project_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Sales Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 44개; 필수(*): `so_no` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-currency]]: `currency_fac` ("Currency FAC"), `currency_div` ("Currency DIV") [source: repo-doctypes | as-of: 2026-12-14]
- Table `zones` ("Zones") → [[doctype-one-clestra-so-zone]] (자식 표 필드 39개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `items_main` ("Items Main") → [[doctype-one-clestra-so-item-main]] (자식 표 필드 54개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `items_sub` ("Items Sub") → [[doctype-one-clestra-so-item-sub]] (자식 표 필드 37개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `boq` ("BOQ") → [[doctype-one-clestra-so-boq]] (자식 표 필드 55개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `computation` ("Computation") → [[doctype-one-clestra-so-computation]] (자식 표 필드 18개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `hardware` ("Hardware") → [[doctype-one-clestra-so-hw]] (자식 표 필드 84개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `codes_sum` ("Codes Sum") → [[doctype-one-clestra-so-codes-sum]] (자식 표 필드 12개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `approvals` ("Approvals") → [[doctype-one-clestra-so-approval]] (자식 표 필드 9개) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: so_no:Data, project_name:Data, local_project_no:Data, city:Data, mpr_code:Data, job_id:Data, contract_no:Data, sub_no:Data, serial_no:Data, revision_no:Data, salesman:Data, pm:Data, factory:Data, w_scope:Data, shipping_incoterms:Data, expected_exwork:Date, expected_onsite:Date, client_info:Small Text, site_info:Small Text, attachment:Small Text, vp:Data, ex_rate:Float, fab_cost:Currency, discount_cost:Currency, plus_values:Currency [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: transport_cost:Currency, sub_cost:Currency, g_total:Currency, system:Data, mplus_total_lm:Float, mplus_total_m2:Float, note:Text Editor, oc_migrated_at:Datetime [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이름은 One Clestra SO 번호(`so_no`)다; MPR·Job ID·Contract·Sub·Serial·Revision 번호와 영업·PM·공장·인코텀즈·예상 출고/현장 도착일을 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 원가 칸: Fabrication Cost (AA10), Discount Cost, Plus Values Cost (AA11), Transport Cost (AB10), Sub Cost (Group D), G-Total Cost; Mplus 총 LM·M2 [source: repo-doctypes | as-of: 2026-12-14]
- `oc_migrated_at`에 이관 시각을 기록한다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 참조하는 커스텀 DocType(5곳): [[doctype-clestra-commercial-invoice]](`one_clestra_so`), [[doctype-so-archive-index]](`one_clestra`), [[doctype-oc-hardware-spec]](`latest_so`), [[doctype-oc-hardware-spec-so]](`one_clestra_so`), [[doctype-so-scan]](`one_clestra_so`) [source: repo-doctypes | as-of: 2026-12-14]
