---
name: doctype-qr-label
description: QR Label. PBM 행(완제품·인쇄 단위)마다 만드는 품목 QR 라벨 공유 원시 객체(토큰 = 문서 이름); Packing QR·Item QR·Zebra 인쇄·스캔 페이지가 함께 쓴다(QR 세션 담당)
aliases: ["QR Label", "QR 라벨", "qr_label", "qr_token", "품목 QR 라벨"]
metadata:
  type: doctype
---
## 역할
- QR Label은 [[session-qr]]이 권한을 맡는 네 doctype(Packing QR, Packing Package, QR Label, Print Group — [[doctype-packing-qr]]·[[doctype-packing-package]]·[[doctype-print-group]]) 중 하나다. [source: session-qr | as-of: 2026-12-03]
- 품목 QR 라벨은 `token=` 파라미터가 들어간 URL이며, 데스크 Packing QR의 Scan Add는 이 토큰으로 품목을 찾는다. [source: session-qr | as-of: 2026-12-10]

## DocType 정의 (repo 기준)
- `QR Label`은 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `field:qr_token`, title_field `item_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 29개; 필수(*): `qr_token`; Link → [[doctype-project-billing-master]]: `pbm`; [[doctype-project]]: `project`; [[doctype-item]]: `item_code` [source: repo-doctypes | as-of: 2026-12-14]
- Table `bundles` → [[doctype-qr-label-bundle]] (자식 표 3개 필드: bundle_no, qty, zone) [source: repo-doctypes | as-of: 2026-12-14]
- 원본 추적 필드: pbm_child_name("PBM Row"), source_table, source_row_name; 품목 필드: item_name, product_section, product_type, product_keyword, handle_direct("Opening Side"), zone, color, size, qty [source: repo-doctypes | as-of: 2026-12-14]
- 인쇄·위치 필드: is_active, print_count, last_printed, qr_image, print_no, group_label, product_position_desc, drawing_ref, floor_level, grid_ref, position_note, auto_position_data(JSON) [source: repo-doctypes | as-of: 2026-12-14]

## 권한
- 12-03 Custom DocPerm 전환 때 기존 권한이 그대로 복사되고 읽기 전용 KC Auditor([[role-kc-auditor]]) 한 줄만 더해졌다. 이후 권한은 Role Permission Manager에서만 바꾼다. [source: session-qr | as-of: 2026-12-03]

## 변경 이력 (repo-git-log-part2)
- 033e8bf5: QR Label 신규 doctype — 공유 원시객체, 토큰=문서명, 입도=인쇄단위(cover 행); 이미 토큰이 있는 cover 행은 재사용해 배포된 인쇄물 바코드를 유지한다 [source: repo-git-log-part2 | as-of: 2026-10-19]
- 73588e99: `QR Label.name = qr_token`이라 같은 토큰을 든 행이 둘 이상이면 두 번째 라벨 insert가 DuplicateEntryError로 터져 Load Items / QR 생성 전체가 멈췄다 — 생성 길목 `_ensure_one_label`에서 토큰이 다른 행에 이미 쓰였으면 새로 발급; 토큰 복제 경로는 문서 Duplicate/Amend(자식 행이 qr_token째 복사)와 update_sorting 집계 분할 [source: repo-git-log-part2 | as-of: 2026-11-19]
- 73588e99 검증: PBM-TC-26-162 라벨 145건 생성, 행↔라벨 1:1, 중복 토큰 0; 남은 58건(141/150/157, KR-155)은 해당 PBM에서 Load Items 할 때 해소 [source: repo-git-log-part2 | as-of: 2026-11-19]

## 이력 (Formula Library 세션 관찰)
- part1 이전 기간(2026-11-10 SUMMARY가 요약, 정확한 날짜 미상)에 `qr_label/`·`qr_label_bundle/` doctype 폴더는 워킹트리에서 미추적 상태였지만 DB에는 이미 설치돼 있었다(Quotation 세션이 DB DocField와 대조해 차이 0 확인; FL 세션의 migrate 위험 경고는 불필요했다) [source: session-formula-library-part1 | as-of: 2026-11-10]
- CONFLICT: 같은 SUMMARY의 별도 기록(qr_label 건이 아님): FL 세션이 Quotation 세션의 `git mv` + migrate 전에 stale HEAD 때문에 커밋 85ff73b7(Formula Library track_changes)이 되돌려질 위험을 경고했고, 그 세션이 "이동을 전부 되돌렸다(커밋 69508a2f)"고 적혀 있다 — repo 기록의 69508a2f는 견적 doctype 6종 git mv 커밋이라 서술이 어긋난다([[doctype-clestra-quotation]]) [source: session-formula-library-part1 | as-of: 2026-11-10]
- CONFLICT: repo 기록의 커밋 69508a2f(2026-10-01 01:43 UTC)는 이동을 되돌린 커밋이 아니라, 견적 도크타입 6종 폴더를 `clestra_quotation/doctype/`로 git mv(이력 보존)하고 JSON module을 지정한 커밋이다(변경 파일에 `formula_library.json`도 들어 있음) [source: repo-git-log-part2 | as-of: 2026-10-01]

## 미결: 알려진 데이터 문제(보류)
- 중복 qr_token 58건이 있다는 점과 "PBM 재승인 없이 QR 라벨 다시 만들기 버튼" 제안이 세션 보드 4번(제안만 한 개선 4건)에 들어 있고, 12-03 세용님([[seyong]])이 보류했다. [source: session-qr | as-of: 2026-12-03]
