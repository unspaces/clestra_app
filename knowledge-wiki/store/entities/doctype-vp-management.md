---
name: doctype-vp-management
description: VP Management. 공장별 VP 관리
aliases: ["VP Management", "VP"]
metadata:
  type: doctype
---

## 변경 이력 (repo-git-log-part1)
- 2026-03-11 [[doctype-clestra-sales-order]] 항목에 VP 금액과 총계 계산이 들어갔다 [source: repo-git-log-part1 | as-of: 2026-03-11]
- 2026-07-05 Zone/VP Rate/Hardware Options/VP Management(구 모듈) doctype 폴더를 정리했다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-05 VP Management에 product_section/product_type/item_type 필드(fetch_from)를 추가하고 naming을 정비했다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-05 [[doctype-vp-matrix-import]]를 신설해 Excel에서 VP Management를 일괄 생성한다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-13 SO(clestra_sales_order)와 [[doctype-quotation-master]]의 VP Management 조회에 order_by='start_date desc, creation…'를 넣어 최신 start_date 레코드를 쓰게 했다(VP 조회 안정화) [source: repo-git-log-part1 | as-of: 2026-07-13]
