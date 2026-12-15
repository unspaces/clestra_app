---
name: doctype-point-value
description: Point Value. 공장(Factory)별 VP 포인트 환산 단가(예: GUMI-DO-26-01=304); Quotation·Quotation Master의 vp_rate 원천
aliases: ["Point Value", "vp_rate", "GUMI-DO-26-01"]
metadata:
  type: doctype
---

## 변경 이력
- 2026-09-28 이전에 Point Value는 company 필드 대신 `set_warehouse`/`status` 구조로 개편돼 있었다; CQ는 문서 Factory(set_warehouse)+Active 기준, QM은 Active 최신 1건으로 조회(d4f70f44) [source: repo-git-log-part2 | as-of: 2026-09-28]
- d667da73: Quotation Master `vp_rate`가 Point Value Link가 됐다 — 기본 GUMI-DO-26-01(=304), Active만 선택 [source: repo-git-log-part2 | as-of: 2026-09-30]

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
