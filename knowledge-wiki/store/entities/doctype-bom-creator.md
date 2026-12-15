---
name: doctype-bom-creator
description: ERPNext BOM Creator와 Clestra 포크(치수·하드웨어·유리 Custom Field, BOM Configurator 트리 UI). 도어·패널 BOM 작성 도구
aliases: ["BOM Creator", "bom_creator", "BOM Configurator", "bom_configurator"]
metadata:
  type: doctype
---

## door_frame CSV (Item 역전 계획, 2026-08-13)
- BOM / BOM Creator(Item)에는 door_frame Data CSV(도어 프레임 Item 코드 나열)가 있고 역전 전에는 pure 코드였다; D4 단계로 `{abbr}-pure`로 바꾸기로 결정했다(`patches/update_bom_door_frame_item_codes_260424.py::_rewrite_csv` 재사용) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 이 CSV의 런타임 소비자(비교에 쓰이는지, 표시용인지)가 확정되지 않아 BOM 리뷰어와 Formula 리뷰어 의견이 갈렸다; SOF leaf-dimension 경로는 이 CSV를 쓰지 않는다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 검증 쿼리: `door_frame REGEXP '(^|,)[[:space:]]*(KR|IN|TC|SPD)-'`로 prefixed 여부 확인(마이그 전 0행이 정상) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- `rebuild_from_bom_creator(purge_stale=True)`가 BOM Creator에서 SOF를 다시 만든다; auto_synced=0 수동 SOF는 purge 대상이 아니다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 변경 이력 (repo-git-log-part1)
- 2026-04-15 ERPNext BOM/BOM Creator/Item 보강이 Quotation Master 개편 커밋에 포함됐다 [source: repo-git-log-part1 | as-of: 2026-04-15]
- 2026-04-20 BOM Creator 아이템을 indent 레벨에 따라 들여써 표시하게 했다 [source: repo-git-log-part1 | as-of: 2026-04-20]
- 2026-05-13 `7a978b56` Wave Phase A+B+C: ERPNext 코어 안의 Clestra BOM Creator 포크를 clestra_app으로 옮겼다 — Phase A Custom Field 158개(`add_bom_creator_custom_fields`), Phase B .py override, Phase C .js override; ERPNext 쪽 파일은 upstream v15.29.0으로 복원 [source: repo-git-log-part1 | as-of: 2026-05-13]
- Phase A 중 BOM Creator 자체 필드 80개: 치수(width/ch/pw/ph/depth/leaf_*/abl_*), 하드웨어(hinge*/keeper*/key_cylinder/door_closer/astragal/flush_bolt/fix_screw_cap/tape_seal_color), 유리(glass_a/b) 등 [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-05-14 Wave 8에서 BOM Creator/Quick Entry 수정과 Property Setter 패치(`add_bom_creator_property_setters`)를 추가했다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- Wave 7 중복 다이얼로그 수정으로 clestra_app/public/js/bom_creator.js가 파일 첫머리에서 `frappe.ui.form.handlers["BOM Creator"] = {}`로 upstream 핸들러 체이닝을 끊는데, 이것이 bom_creator_indent.js의 refresh 핸들러까지 지워 items 그리드 들여쓰기 접두어가 사라졌고 2026-05-14 고쳤다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-07-05 bench update 뒤 BOM Creator 점검 메모(BOM_CREATOR_POST_UPDATE_NOTES.md)를 남겼다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-08-13 BOM Configurator: Conditions/Values 다이얼로그를 열기 전 해당 행을 DB에서 새로 읽어 병합한다 — Duplicate(Include Conditions) 직후 낡은 노드 데이터 때문에 복제 값이 빈 것처럼 보였다(복제 저장 자체는 정상) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 그 fresh 조회에서 `frappe.db.get_list`에 parent 대신 parent_doctype을 넘기도록 고쳤다(TypeError) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 BOM 트리 노드 툴바 버튼을 상시 표시하고 배경·테두리를 항상 그린다 [source: repo-git-log-part1 | as-of: 2026-08-13]

## 담당과 후속 변경 (session-pbm 노드에서 옮김)
- [[session-pbm]]이 BOM Creator 영역을 맡는다 [source: session-pbm | as-of: 2026-12-14]
- `55b9f765`·`9c1a24ec` (2026-12-09): 취소된 BOM Creator 문서에 "Back to Draft / Draft로 되돌리기" 버튼과 회사별 언어 표시를 넣었다 [source: session-pbm | as-of: 2026-12-09]
