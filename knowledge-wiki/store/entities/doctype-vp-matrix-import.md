---
name: doctype-vp-matrix-import
description: VP Matrix Import. Excel VP 매트릭스로 VP Management 레코드를 일괄 생성·교체하는 가져오기 DocType(2026-07-05 신설)
aliases: ["VP Matrix Import", "vp_matrix_import", "VP 매트릭스 가져오기"]
metadata:
  type: doctype
---

## 역할
- 2026-07-05 신설: Excel → [[doctype-vp-management]] 일괄 생성, 매핑 CSV(mapping/)로 값 정규화 [source: repo-git-log-part1 | as-of: 2026-07-05]

## 변경 이력
- 2026-07-13 `e4963386` Download Template 버튼: 지정 헤더로 된 빈 xlsx를 내려받는다(controller download_template) [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-13 Import Mode 3종(필수): "Update Existing (Replace)" / "Insert New Only" / "Replace All" — 이전의 무조건 삭제+재생성 대신 사용자가 삭제 범위를 미리 정한다 [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-13 공장(factory)별 naming series: `VP-IMP-TC` / `VP-IMP-GUMI` / `VP-IMP-PUNE`(JS가 factory에 따라 자동 설정) — [[taicang-factory]], [[gumi-factory]], [[pune-factory]] [source: repo-git-log-part1 | as-of: 2026-07-13]
- 사고(2026-08-19): Replace All purge가 (company, factory, start_date)만으로 전삭제해, Wall Cladding(019) 임포트가 2분 전 올린 Operable Wall(020) 84건을 지웠다 — "KR-OPW-KR-AL-STD-TELE 미존재" 문의의 원인 [source: repo-git-log-part1 | as-of: 2026-08-23]
- 2026-08-23 `441ac08a` Replace All purge 대상을 이번 파일의 product_type 집합에 속하는 문서(+product_name 없는 고아)로 한정했고, 020 재실행으로 OPW 84건을 복원했다(타 제품군 무손실 검증) [source: repo-git-log-part1 | as-of: 2026-08-23]
