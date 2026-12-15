---
name: doctype-point-value
description: Point Value. 공장(Factory)·거래 유형별 VP 포인트 환산 단가(예 GUMI-DO-26-01 = 304); Quotation·Quotation Master·Sales Order·Design Request의 vp_rate·point_value 원천
aliases: ["Point Value", "vp_rate", "point_value", "GUMI-DO-26-01"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Point Value`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; title_field `rate`, 이 자료에는 autoname이 없음 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Employee, Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 8개; 필수(*): `start_date`, `set_warehouse`, `trade_type` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-warehouse]]: `set_warehouse` ("Factory"); Link → [[doctype-user]]: `created_by` [source: repo-doctypes | as-of: 2026-12-14]
- `trade_type` 값: Domestic / Overseas / Domestic Dealer / Overseas Dealer; `status` 값: Active / Inactive / Scheduled / Expired [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: is_default:Check, rate:Float, start_date:Date, end_date:Date [source: repo-doctypes | as-of: 2026-12-14]

## 참조 (repo 기준)
- Point Value를 Link로 참조하는 커스텀 DocType(5곳): [[doctype-quotation-master]](`vp_rate`), [[doctype-clestra-quotation-item]](`vp_rate`), [[doctype-clestra-sales-order]](`point_value`, `alt_point_value`), [[doctype-design-request]](`point_value`) [source: repo-doctypes | as-of: 2026-12-14]

## 변경 이력
- 2026-08-28 trade_type에 Domestic Dealer / Overseas Dealer 옵션이 추가됐다(Desk 편집분을 2026-09-15 `8c43f763`이 기록) [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2026-08-28 `1de929e0` CSO 딜러 사본 인쇄(Dealer Copy)는 저장된 point_value 대신 alt_point_value(같은 공장 + Active Point Value만)로 Computation/Codes Sum을 다시 계산한다([[doctype-clestra-sales-order]]) [source: repo-git-log-part1 | as-of: 2026-08-28]
- 2026-09-28 이전에 Point Value는 company 필드 대신 `set_warehouse`/`status` 구조로 개편돼 있었다; CQ([[doctype-clestra-quotation]])는 문서 Factory(set_warehouse)+Active 기준, QM([[doctype-quotation-master]])은 Active 최신 1건으로 조회(d4f70f44) [source: repo-git-log-part2 | as-of: 2026-09-28]
- d667da73: Quotation Master `vp_rate`가 Point Value Link가 됐다 — 기본 GUMI-DO-26-01(=304), Active만 선택 [source: repo-git-log-part2 | as-of: 2026-09-30]
