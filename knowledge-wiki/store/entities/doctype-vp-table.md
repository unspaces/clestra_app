---
name: doctype-vp-table
description: VP Table. VP Management의 치수 구간별 VP 표 행(높이·폭 범위·패널 유형·VP·단위)
aliases: ["VP Table"]
metadata:
  type: doctype
---
## DocType 정의
- `VP Table`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 9개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `unit` ("Unit") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: height_from:Int, height_to:Int, width_from:Int, width_to:Int, vp:Int [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `panel_type` 값: ACCY_EA / ACCY_LM / ACCY_MH / DOOR / LEAF / GLASS PANEL / SOLID PANEL / CEILING; `dimension_rule`: HEIGHT / WIDTH / ALL / NONE; `include_in_lm_sum`: Y / N [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-vp-management]](`vp_table`) [source: repo-doctypes | as-of: 2026-12-14]
