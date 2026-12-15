---
name: doctype-cost-code
description: Cost Code. 원가 코드 마스터(cost_group A~D). Item.cost_code와 CSO Computation 탭 보고 구조의 기준(2026-07-15 신설)
aliases: ["Cost Code", "cost_code", "원가 코드"]
metadata:
  type: doctype
---

## 구조
- 2026-07-15 커밋 `0ce8679d`로 신설: 필드 code / cost_group(A~D) / description / sort_order [source: repo-git-log-part1 | as-of: 2026-07-15]
- CSO([[doctype-clestra-sales-order]]) Computation 탭의 report_structure 30개를 시드 데이터로 넣었다(patches/setup_cost_code_master.py) [source: repo-git-log-part1 | as-of: 2026-07-15]
- [[doctype-item]]의 `cost_code` Custom Field가 Data에서 Link(Cost Code)로 바뀌었다(값 501건 보존, orphan 0); 필드 description에 A~D 분류 영문 안내가 있다 [source: repo-git-log-part1 | as-of: 2026-07-15]
- 권한 규칙은 custom_permissions에 Cost Code 항목으로 추가됐다 [source: repo-git-log-part1 | as-of: 2026-07-15]
- 2026-12-14 repo 정의: Clestra Selling 모듈(폴더 `clestra_selling`), 플래그 track_changes, 이름 규칙 `field:code`, 필드 4개 code(필수 "Cost Code")·cost_group(A / B / C / D)·description·sort_order [source: repo-doctypes | as-of: 2026-12-14]
- 2026-12-14 repo 정의의 권한 역할: Design Manager, Design User, Item Manager, Manufacturing Manager, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명(원문 한국어): Clestra Sales Order Computation 탭(A~D 그룹)에서 사용하는 원가 분류 코드이고 Item.cost_code가 이 마스터를 참조한다 [source: repo-doctypes | as-of: 2026-12-14]
- 견적 쪽 원가 코드 선택지(Quotation Cost Code Item([[doctype-quotation-cost-code-item]])·Quotation Costing Template Item([[doctype-quotation-costing-template-item]])·Estimate Direct Cost([[doctype-estimate-direct-cost]]))는 Cost Code Link가 아니라 Select 고정 목록 AA10 / AC40 / AB20 / AB44 / AC33 / AC35 / AC36 / AB30 / AC34 / AD37 / AD43 / AD41 / AD71 / AB52 / SP1이다 [source: repo-doctypes | as-of: 2026-12-14]
- 견적 품목의 원가 코드별 결과 칸 라벨: AA10 (Factory), AC40 (Glass), AB20 (Install), AB44 (Cleaning), AC33 (Caulking), AB30 (Transp.), AC34 (HW), AD43 (Waste), AD41 (Contingency), AB52 (PM), SP1 (Royalty) — [[doctype-clestra-quotation-item]] [source: repo-doctypes | as-of: 2026-12-14]

## One Clestra의 원가 코드 (레거시 화면)
- One Clestra SO COMPUTATION 탭의 H/W Code는 Group A(AA10 Fab, AA11 Plus Values, AA60 Total points), B(AB10 Transport (Local trucking)), C(AC20 Installation, AC32 Handling, AC44 Cleaning, AC45 Travelling Fees, AC46 Travelling time, AC47 Living allowances), D(AD01 Locks ~ AD10 ETC, 각 `_D` -by DIV. / `_G` -by Factory)였다([[artifact-one-clestra-sales-order]]) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 각 코드 행은 Cost, Cost Division, Factory Discount (%), Sale Price, Sale Price Division 값을 가졌다 [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]

## 사고
- Cost Code 작업 중 report_structure 헬퍼 분리로 `get_computation_data`의 whitelist가 빠져 [[doctype-clestra-sales-order]] Computation 탭이 'Method Not Allowed'로 막혔고 2026-07-16 복구했다 [source: repo-git-log-part1 | as-of: 2026-07-16]

## 변경 이력 (repo-git-log-part1, 2026-08~09)
- 2026-08-26 CSO 인쇄 Amount에서 cost_code가 없어 그룹 A~D 어디에도 안 든 금액을 '5. Sub Cost (Group D)'에 합산하게 됐다(당시 미분류 32품목 모두 Sub Contract) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-26 Manufacturing Manager·Item Manager 권한이 Desk에서 추가됐다(2026-09-15 `8c43f763`이 JSON으로 기록) [source: repo-git-log-part1 | as-of: 2026-09-15]
