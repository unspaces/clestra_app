---
name: doctype-service-request
description: Service Request. 현장 서비스 요청 DocType(2026-11-26 신규, Clestra CRM 모듈)
aliases: ["Service Request", "service_request"]
metadata:
  type: doctype
---
## 이력
- 2026-11-26 [[session-eclestra-main]]이 새 doctype으로 reload_doc해 올렸다(처음엔 Site Operations 모듈) [source: session-formula-library-part1 | as-of: 2026-11-26]
- 같은 날 통화(currency) 수정이 배포됐고, `git mv`로 Site Operations에서 Clestra CRM 모듈로 옮겼다; DocType과 Print Format `Service Request` 둘 다 `module=Clestra CRM`이 되었다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- 2026-11-26 기준 필드 54개(JSON = DB) [source: session-formula-library-part1 | as-of: 2026-11-26]
- [[doctype-site-check]]에 `service_request` 링크 필드가 있다 [source: session-formula-library-part1 | as-of: 2026-11-26]
