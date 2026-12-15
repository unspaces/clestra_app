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
