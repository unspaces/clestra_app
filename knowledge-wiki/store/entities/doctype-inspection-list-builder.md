---
name: doctype-inspection-list-builder
description: Inspection List Builder. 검수 종류(자재 검수·최종 검수)별 체크 항목 템플릿; Inspection이 inspection_type으로 링크하며 두 모듈 폴더에 정의가 따로 있다
aliases: ["Inspection List Builder"]
metadata:
  type: doctype
---
## DocType 정의
- 정의(clestra_app 모듈 폴더): `Inspection List Builder`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 정의(clestra_app 모듈 폴더): 이름 규칙(autoname): `inspection_type` [source: repo-doctypes | as-of: 2026-12-14]
- 정의(clestra_app 모듈 폴더): title_field: `inspection_type` [source: repo-doctypes | as-of: 2026-12-14]
- 정의(clestra_app 모듈 폴더): 권한 역할: Maintenance Manager, Maintenance User, Sales Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 정의(site_operations 모듈 폴더): `Inspection List Builder`는 Site Operations 모듈(폴더 `site_operations`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 정의(site_operations 모듈 폴더): 이름 규칙(autoname): `inspection_type` [source: repo-doctypes | as-of: 2026-12-14]
- 정의(site_operations 모듈 폴더): title_field: `inspection_type` [source: repo-doctypes | as-of: 2026-12-14]
- 정의(site_operations 모듈 폴더): 권한 역할: Projects Manager, Projects User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 같은 이름의 DocType 정의가 두 모듈 폴더(`clestra_app`, `site_operations`)에 따로 있고 필드·선택지·권한이 다르다 [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- (clestra_app 정의) 필드 2개; 필수(*): `inspection_type` [source: repo-doctypes | as-of: 2026-12-14]
- (clestra_app 정의) Table `inspection_object` ("Objectives") → [[doctype-inspection-execution-items]] (이 자료에는 자식 표 정의 없음) [source: repo-doctypes | as-of: 2026-12-14]
- (clestra_app 정의) Select 값 — `inspection_type`: Material Insp./Final Insp. [source: repo-doctypes | as-of: 2026-12-14]
- (site_operations 정의) 필드 2개; 필수(*): `inspection_type` [source: repo-doctypes | as-of: 2026-12-14]
- (site_operations 정의) Table `inspection_object` ("Objectives") → [[doctype-inspection-items]] (자식 표 필드 8개) [source: repo-doctypes | as-of: 2026-12-14]
- (site_operations 정의) Select 값 — `inspection_type`: Material Insp/Final Insp/Material Insp (ENG)/Final Insp (ENG) [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 DocType을 Link로 참조하는 커스텀 DocType(1곳): [[doctype-inspection]](`inspection_type`) [source: repo-doctypes | as-of: 2026-12-14]
