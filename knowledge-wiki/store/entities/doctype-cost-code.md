---
name: doctype-cost-code
description: Cost Code. 원가 코드 마스터(cost_group A~D). Item.cost_code와 CSO Computation 탭 보고 구조의 기준(2026-07-15 신설)
aliases: ["Cost Code", "cost_code", "원가 코드"]
metadata:
  type: doctype
---

## 구조
- 2026-07-15 커밋 `0ce8679d`로 신설: 필드 code / cost_group(A~D) / description / sort_order [source: repo-git-log-part1 | as-of: 2026-07-15]
- CSO Computation 탭의 report_structure 30개를 시드 데이터로 넣었다(patches/setup_cost_code_master.py) [source: repo-git-log-part1 | as-of: 2026-07-15]
- [[doctype-item]]의 `cost_code` Custom Field가 Data에서 Link(Cost Code)로 바뀌었다(값 501건 보존, orphan 0); 필드 description에 A~D 분류 영문 안내가 있다 [source: repo-git-log-part1 | as-of: 2026-07-15]
- 권한 규칙은 custom_permissions에 Cost Code 항목으로 추가됐다 [source: repo-git-log-part1 | as-of: 2026-07-15]

## 사고
- Cost Code 작업 중 report_structure 헬퍼 분리로 `get_computation_data`의 whitelist가 빠져 [[doctype-clestra-sales-order]] Computation 탭이 'Method Not Allowed'로 막혔고 2026-07-16 복구했다 [source: repo-git-log-part1 | as-of: 2026-07-16]
