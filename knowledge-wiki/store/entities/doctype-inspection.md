---
name: doctype-inspection
description: Inspection. 프로젝트 현장 검수 기록(검수 종류·검사자·시공팀·제품 타입·체크 항목, 제출형)
aliases: ["Inspection", "검수"]
metadata:
  type: doctype
---
## DocType 정의
- `Inspection`는 Site Operations 모듈(폴더 `site_operations`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 제출형(is_submittable) [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `{inspection_type}-{proj_name}-{##}` [source: repo-doctypes | as-of: 2026-12-14]
- title_field: `proj` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Administrator, Design Manager, Design User, Projects Manager, Projects User, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 11개; 필수(*): `proj`, `inspector`, `inspection_type` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-inspection]]: `amended_from` ("Amended From") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-inspection-list-builder]]: `inspection_type` ("Inspection Type") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `proj` ("Project") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-user]]: `inspector` ("Inspector") [source: repo-doctypes | as-of: 2026-12-14]
- Table `product_type` ("Product Type") → [[doctype-product-type-checklist]] (자식 표 필드 9개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `items` ("Items") → [[doctype-inspection-items]] (자식 표 필드 8개) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: proj_name:Data, issued_date:Date, inspector_name:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이름 형식 `{inspection_type}-{proj_name}-{##}` [source: repo-doctypes | as-of: 2026-12-14]
- `construction_team` 선택지는 시공팀 이름 5개와 기타다 [source: repo-doctypes | as-of: 2026-12-14]
