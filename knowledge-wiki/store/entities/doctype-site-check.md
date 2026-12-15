---
name: doctype-site-check
description: Site Check. 착공 전(Pre-construction)·A/S(After-sales) 현장 점검 DocType(Site Operations 모듈, 제출형); 하자는 Site Check Defect 행에, 접수 건은 Service Request와 서로 연결
aliases: ["Site Check", "site_check", "현장 점검"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Site Check`는 Site Operations 모듈(폴더 `site_operations`)의 제출형(is_submittable) 커스텀 DocType이다; 이름 규칙 `Site Check-.proj_name.-.##`, title_field `proj` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Projects Manager, Projects User, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- repo-doctypes 요약의 필드 목록은 64개다(2026-11-26 기록의 89필드와 세는 기준이 다를 수 있음); 필수(*): `check_type`(Pre-construction / After-sales), `proj` → [[doctype-project]], `inspector` → [[doctype-user]] [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-service-request]]: `service_request`; [[doctype-clestra-sales-order]]: `clestra_sales_order`; [[doctype-user]]: `action_by`; [[doctype-company]]: `company` [source: repo-doctypes | as-of: 2026-12-14]
- Table `defects` → [[doctype-site-check-defect]] (20개 필드: zone, item_code → [[doctype-item]], defect_category(필수), door_hw_spec → [[doctype-door-hardware-spec]], glass_side, detail(필수), 사진 3장, 도면 파일·페이지·핀 X/Y %) [source: repo-doctypes | as-of: 2026-12-14]
- 체크 표: `product_type` → [[doctype-product-type-checklist]], `product_features` → [[doctype-product-features]], `door_type` → [[doctype-door-type]], `finish_material` → [[doctype-finish-material-details]] [source: repo-doctypes | as-of: 2026-12-14]
- 조치 필드: action_cause("Cause"), action_taken, action_date("Completed On"), action_by; 착공 전 정보: addr, estimated_construction_start/end, ceiling_height, handle_information, issue [source: repo-doctypes | as-of: 2026-12-14]
- 유리 체크: hole(타공), grooved, thk(일반강화), laminated(접합), low_iron(저철분), corrugated(모루), switchable, other_glass; 하드웨어 체크: master_key, stopper, security(출입통제), drop_seal, closer, white_board, manual_blind, auto_blind [source: repo-doctypes | as-of: 2026-12-14]
- 시공·반입 조건: 주간/야간·주중/주말 설치, 계단·엘리베이터·장비 사용, 양중 주간/야간, 입구 가로·세로, 바닥 가로·세로·높이, 대각 길이, protection_condition(보양 필요/불필요) [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-service-request]]의 `site_check`가 Site Check를 Link로 참조한다 [source: repo-doctypes | as-of: 2026-12-14]

## 구조 (DB 기준, 2026-11-26)
- Site Check는 module `Site Operations`, 89필드(DB 정본)이며 `action_*` 5개, `defects*` 3개, `check_type`, `clestra_sales_order`, `company`, `service_request`, `column_break_action` 등의 필드를 가진다 [source: session-formula-library-part1 | as-of: 2026-11-26]

## 변경 이력
- b2315b9a: Site Check에 `check_type`(Pre-construction/After-sales), service_request·clestra_sales_order 링크, defects(Site Check Defect) 카드 + Add Defect 단계 입력창(휴대폰 하자 입력), Mark on Drawing(PDF는 pdftoppm/DWG는 미리보기 → PNG 첨부, %좌표 핀), Action Taken 추가; 제출/취소가 Service Request의 status·completed_date를 갱신한다 [source: repo-git-log-part2 | as-of: 2026-11-26]
- 2026-11-26 [[session-eclestra-main]]이 새 doctype `Site Check Defect`·`Service Request`와 함께 Site Check를 reload_doc로 올렸다 [source: session-formula-library-part1 | as-of: 2026-11-26]

## 위험: 중복 doctype 폴더 (해소됨)
- `site_check` 폴더가 `clestra_app/site_operations/doctype/site_check/`(89필드, 정본)와 `clestra_app/clestra_app/doctype/site_check/`(76필드, stale) 두 곳에 있어, 모듈을 `clestra_app`으로 잘못 지정해 reload하면 13개 필드가 DB에서 삭제될 위험이 있었다(~2026-11-26 01:50 UTC 커밋 b2315b9a까지) [source: session-formula-library-part1 | as-of: 2026-11-26]
- stale JSON의 `modified`가 옛날이라 `import_file`이 건너뛰어 사고가 없었을 뿐이고, 누가 그 파일을 저장하면 다음 migrate에서 13필드가 날아갈 수 있어 `git rm` 정리를 권고했으며 2026-11-26 01:36 UTC 보고 때는 미처리였다(~2026-11-26 01:50 UTC까지) [source: session-formula-library-part1 | as-of: 2026-11-26]
- (해결 단계 보충) stale 폴더는 2026-11-26 01:50 UTC 커밋 `b2315b9a`(After-sales Site Check 기능 커밋)에서 지워졌다: 커밋 본문에 "쓰지 않는 clestra_app/doctype/site_check 중복 폴더 삭제(모듈 Clestra App, 그 경로로 reload 시 After-sales 13필드 삭제 위험)"가 있고 그 폴더의 site_check.js·json·py·test 4개 파일이 삭제됐다 — 13필드 삭제 위험은 이때부터 없다 [source: repo-git-log-part2 | as-of: 2026-11-26]
- 2026-12-14 repo head의 DocType 정의 목록에는 Site Check가 `site_operations` 폴더에만 나온다(이 목록에서 두 폴더에 중복된 것은 [[doctype-inspection-items]]·[[doctype-inspection-list-builder]]뿐) [source: repo-doctypes | as-of: 2026-12-14]
- 같은 위험 유형(clestra_app·site_operations 두 모듈 폴더에 같은 DocType 정의)은 repo head에서 Inspection Items·Inspection List Builder에 남아 있다(site_operations 쪽 JSON의 modified가 더 새것: 2024-11-01·2025-10-19 대 2024-09-25) [source: repo-code:clestra_app/doctype/inspection_items | as-of: 2026-12-14]
