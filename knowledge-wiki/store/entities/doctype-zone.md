---
name: doctype-zone
description: Zone. 판매 주문·견적의 구역(zone) 단위. Sales Order Zone 자식 표와 Zone doctype 사이를 오간 이력이 있다
aliases: ["Zone", "zone", "Sales Order Zone", "존"]
metadata:
  type: doctype
---

## 변경 이력 (repo-git-log-part1)
- 2026-04-10 `migrate_zone_summary_to_zone.py`로 Sales Order Zone 자식 표 데이터를 Zone doctype으로 옮기고 새 필드를 채웠다 [source: repo-git-log-part1 | as-of: 2026-04-10]
- 2026-04-15 Zone 필드를 조정했다(Quotation Pricing → Quotation Master 개편 커밋) [source: repo-git-log-part1 | as-of: 2026-04-15]
- 2026-07-05 커밋 `66a0755f` "Zone child-table 이관": Zone/VP Rate/Hardware Options/VP Management(구 모듈) doctype 폴더를 정리하고 Zone 참조 잔존 필드 `zone_name`을 제거했다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-04-20 CSO에서 새로 추가한 zone을 자동 선택하고 관련 필드를 새로 고친다 [source: repo-git-log-part1 | as-of: 2026-04-20]
- 2026-08-14 CSO zone_summary 행에도 clch_type/base_type 선택 시 Selection Library numeric_value가 자동 입력된다 [source: repo-git-log-part1 | as-of: 2026-08-14]

## 변경 이력 (repo-git-log-part2)
- 494510f7: 2026-10-06 기준 CSO의 Zone은 문서의 `zone_summary`(고유 id)에 속하고 Project와 무관하다(Zone이 Project 소속이던 시절의 Zone 비우기 코드를 제거) [source: repo-git-log-part2 | as-of: 2026-10-06]
