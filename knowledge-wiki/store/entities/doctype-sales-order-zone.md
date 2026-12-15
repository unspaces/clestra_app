---
name: doctype-sales-order-zone
description: Sales Order Zone. CSO의 zone_summary 자식 표(Zone 요약 행 — 제품 타입·LM·M²·부위별 색·CH/PH·CL/CH·베이스·할인)이며, 2026-04~07 독립 Zone DocType으로 옮겼다가 자식 표로 되돌린 이력이 있다
aliases: ["Sales Order Zone", "Zone", "zone", "존", "zone_summary"]
metadata:
  type: doctype
---
## DocType 정의
- `Sales Order Zone`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `hash` [source: repo-doctypes | as-of: 2026-12-14]

## 필드
- 필드 23개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-color]]: `zone_color_frame`, `zone_color_transom`, `zone_color_leaf`, `zone_color_lipseal`, `zone_color_panel`, `zone_color_clch`, `zone_color_base`, `zone_color_junction` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-type]]: `product_type` ("Product Type") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project` ("Project") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-selection-library]]: `clch_type` ("CL/CH Type"), `base_type` ("Base Type") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: total_lm:Float, total_square_m:Float, zone_name:Data, zone_overall_color:Data, ch:Data, ph:Data, ceiling_visible:Int, base_visible_h:Int, manufacturer_dc:Percent, project_name:Data, zone:Data [source: repo-doctypes | as-of: 2026-12-14]

## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-clestra-sales-order]](`zone_summary`) [source: repo-doctypes | as-of: 2026-12-14]
- 2026-12-14 repo head의 custom DocType 목록에는 독립 Zone DocType 정의가 없음; zone 관련 DocType은 CSO 자식 표 Sales Order Zone(이 노드, istable, autoname `hash`, 필드 23개)과 One Clestra SO Zone([[doctype-one-clestra-so-zone]], istable, 필드 39개)이다 [source: repo-doctypes | as-of: 2026-12-14]

## Zone 저장 방식과 변경 이력 (구 독립 Zone DocType 포함)
- 2026-04-10 `migrate_zone_summary_to_zone.py`로 Sales Order Zone 자식 표 데이터를 Zone doctype으로 옮기고 새 필드를 채웠다 [source: repo-git-log-part1 | as-of: 2026-04-10]
- 2026-04-15 Zone 필드를 조정했다(Quotation Pricing → Quotation Master 개편 커밋) [source: repo-git-log-part1 | as-of: 2026-04-15]
- 2026-04-20 CSO에서 새로 추가한 zone을 자동 선택하고 관련 필드를 새로 고친다 [source: repo-git-log-part1 | as-of: 2026-04-20]
- 2026-07-05 커밋 `66a0755f` "Zone child-table 이관": Zone/VP Rate/Hardware Options/VP Management(구 모듈) doctype 폴더를 정리하고 Zone 참조 잔존 필드 `zone_name`을 제거했다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-08-14 CSO zone_summary 행에도 clch_type/base_type 선택 시 Selection Library numeric_value가 자동 입력된다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 494510f7: 2026-10-06 기준 CSO의 Zone은 문서의 `zone_summary`(고유 id)에 속하고 Project와 무관하다(Zone이 Project 소속이던 시절의 Zone 비우기 코드를 제거) [source: repo-git-log-part2 | as-of: 2026-10-06]
