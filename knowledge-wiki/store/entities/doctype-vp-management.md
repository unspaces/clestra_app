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

## 이름 규칙(autoname) 변경
- 2026-08-21 이전 autoname은 `expression:` 접두사를 썼는데 Frappe 코어 naming.py가 지원하지 않아 조용히 hash로 폴백되어 신규 VP가 랜덤 ID로 저장됐다(~2026-08-21까지) [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-21 `425e7e6f` autoname을 `format:VP-{product_name}-{YY}-{MM}`으로 고치고({YY}/{MM}은 현재 월), 기존 문서 7,556건 전량을 `VP-{product_name}-{생성 YY-MM}`으로 rename했다 [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-25 월 1회를 넘는 임포트에서 중복 오류가 나 `format:VP-{product_name}-{YY}-{MM}-{DD}`로 일자를 추가했다(DB DocType.autoname 동기 반영) [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-25 `0843a4ec` controller autoname `make_autoname('VP-.product_name.-.YY.-.MM.-.DD.-.##.')`로 같은 제품을 같은 날 다시 임포트해도 -01/-02… 순번이 붙는다; meta format autoname의 `{##}`는 전역 카운터로 동작해(-99부터 발번) 쓰지 않고 JSON/DB autoname은 일자 형식 폴백으로 남겼다 [source: repo-git-log-part1 | as-of: 2026-08-25]
- 이름 예: VP-KR-OPW-KR-AL-STD-TELE-26-08 [source: repo-git-log-part1 | as-of: 2026-08-23]

## 단위
- VP Table.unit이 EA가 아니면(M2/LM) VP는 단위당 요율이며 2026-08-25부터 CSO 금액에 면적·길이를 곱한다; 당시 VP Table 행 단위 분포 M2 138 / LM 327 / EA 156,973 [source: repo-git-log-part1 | as-of: 2026-08-25]
- PUNE 창고용 VP 가격표 매핑이 2026-08-25 추가됐다(Item Price currency='VP' 폴백) [source: repo-git-log-part1 | as-of: 2026-08-25]
