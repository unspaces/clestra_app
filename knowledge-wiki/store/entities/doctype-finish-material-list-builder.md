---
name: doctype-finish-material-list-builder
description: Finish Material List Builder. 마감재 목록 템플릿(이름 + Finish Material Details 표)
aliases: ["Finish Material List Builder"]
metadata:
  type: doctype
---
## DocType 정의
- `Finish Material List Builder`는 Site Operations 모듈(폴더 `site_operations`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:finish_list_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Projects Manager, Projects User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 2개 [source: repo-doctypes | as-of: 2026-12-14]
- Table `finish_material` ("Finish Material") → [[doctype-finish-material-details]] (자식 표 필드 4개) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: finish_list_name:Data [source: repo-doctypes | as-of: 2026-12-14]
