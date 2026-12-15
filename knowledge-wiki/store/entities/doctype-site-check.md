---
name: doctype-site-check
description: Site Check. 현장 점검 DocType(Site Operations 모듈); 하자는 Site Check Defect, 후속 요청은 Service Request로 연결
aliases: ["Site Check", "Site Check Defect", "site_check"]
metadata:
  type: doctype
---
## 구조
- Site Check는 module `Site Operations`, 89필드(DB 정본)이며 `action_*` 5개, `defects*` 3개, `check_type`, `clestra_sales_order`, `company`, `service_request`, `column_break_action` 등의 필드를 가진다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- 2026-11-26 [[session-eclestra-main]]이 새 doctype `Site Check Defect`·`Service Request`와 함께 Site Check를 reload_doc로 올렸다 [source: session-formula-library-part1 | as-of: 2026-11-26]
## 위험: 중복 doctype 폴더
- `site_check` 폴더가 `clestra_app/site_operations/doctype/site_check/`(89필드, 정본)와 `clestra_app/clestra_app/doctype/site_check/`(76필드, stale) 두 곳에 있다; 모듈을 `clestra_app`으로 잘못 지정해 reload하면 13개 필드가 DB에서 삭제된다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- stale JSON의 `modified`가 옛날이라 `import_file`이 건너뛰어 지금까지 사고가 없었을 뿐이고, 누가 그 파일을 저장하면 다음 migrate에서 13필드가 날아갈 수 있다; `git rm` 정리를 권고했다(2026-11-26 기준 미처리) [source: session-formula-library-part1 | as-of: 2026-11-26]
