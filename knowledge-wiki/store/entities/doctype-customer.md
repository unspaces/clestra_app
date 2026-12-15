---
name: doctype-customer
description: ERPNext Customer. 고객 마스터; Clestra는 폼 JS·대시보드·커스텀 필드를 clestra_app에서 덧붙인다
aliases: ["Customer", "고객"]
metadata:
  type: doctype
---

## hooks.py 연결 (2026-12-14 main 5e52238b 기준)
- `doctype_js`로 Customer 폼에 `public/js/customer.js`가 붙는다 [source: repo-hooks | as-of: 2026-12-14]
- `override_doctype_dashboards`의 `utils.customer_dashboard.get_dashboard_data`가 ERPNext `customer_dashboard.py`를 대신해 Customer 폼 대시보드를 바꾼다 [source: repo-hooks | as-of: 2026-12-14]
- patches.txt의 Customer 관련 패치: `add_customer_custom_fields`, `set_project_customer_fetch_from_group`, `add_project_customers_table`, `reorder_project_customer_details`, `fix_customer_type_and_groups`, `drop_others_customer_group` [source: repo-hooks | as-of: 2026-12-14]

## 변경 이력: customer_type·Customer Group 정리 (repo-git-log-part1)
- 2026-09-08 `9babe16e` customer_type을 Company로 고정하고 숨겼다(Property Setter 3종: default=Company + hidden + read_only; 서버 훅 없음 — customer_type을 쓰는 코드는 이관 스크립트 03/04/05/07뿐이고 모두 "Company"를 넣는다); 이 배포의 고객은 모두 법인이라 Individual 2건·Holding 1건을 Company로 맞췄다 [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-08 `9babe16e` Customer Group에 Multi National Company / Local을 추가했다(트리 doctype이라 lft/rgt 유지를 위해 doc.insert()) [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-08 `4220b0c3` 사용된 적 없는 Customer Group을 삭제했다(커밋 제목 '8건', 본문 목록: Acoustic Consultant / QS Consultant / Engineering Service / Environmental Service / EPC / EPCM / Government / Non Profit / Furniture) — Customer Group을 가리키는 모든 Link를 확인한 뒤 [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-08 `c211cbe9` Customer Group 'Contractor'(643건)를 'General Contractor'(188건)로 합쳐 General Contractor 831건이 됐다; Contractor를 쓰는 곳은 tabCustomer.customer_group 하나뿐이라 그 컬럼만 UPDATE; 신규 고객을 'Contractor'로 만들던 analysis_scripts/07_apply_w4_projects.py도 고쳤다 [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-08 `cff65bc9` Customer Group 'Others'(1,471건)는 '분류 안 함'이라 값을 비우고 그룹을 삭제했다(customer_group은 reqd=0·default 없음, Selling Settings 기본값은 Commercial); 지운 그룹을 다시 만들지 않게 analysis_scripts 03/04/05/07 매핑도 정리 — 07은 매일 07:00 KST cron(run_daily_sync step 4)으로 돈다 [source: repo-git-log-part1 | as-of: 2026-09-08]
- 2026-09-08 `6ac479c5` [[doctype-project]].customer는 발주처(End Client)이고 Design Request([[doctype-design-request]])의 client는 시공사(GC)라 서로 다른 값이다 [source: repo-git-log-part1 | as-of: 2026-09-08]
## 권한 배정 워크시트 (2026-07-31)
- 2026-07-31 [[artifact-permission-worksheet]]의 권한 배정 대상 문서 5개 중 하나이며, 비제출형(Non-submittable)이라 Submit / Cancel / Revise 권한은 해당 없음(—)으로 Read·Write·Create·Print·Export만 User/Role별로 배정받는다 [source: artifact-permission-worksheet | as-of: 2026-07-31]
