---
name: doctype-service-request
description: Service Request(서비스 요청). 영업이 접수하는 현장 A/S·고객 요청 DocType(2026-11-26 신규, Clestra CRM 모듈) — 하자 분류·조치 부서·조치 비용을 기록하고 Site Check와 서로 연결된다
aliases: ["Service Request", "service_request", "서비스 요청", "서비스 의뢰서"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Service Request`는 Clestra CRM 모듈(폴더 `clestra_crm`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `SR-.YY.-.####`, title_field `project_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Projects Manager, Projects User, Sales Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- repo-doctypes 요약의 필드 목록은 39개다(2026-11-26 기록의 54개와 세는 기준이 다를 수 있음); 필수(*): `project`, `received_date`, `request_type`, `defect_category`, `description` [source: repo-doctypes | as-of: 2026-12-14]
- 2026-11-26 기준 필드 54개(JSON = DB) [source: session-formula-library-part1 | as-of: 2026-11-26]
- Link → [[doctype-project]]: `project`; [[doctype-clestra-sales-order]]: `clestra_sales_order`; [[doctype-customer]]: `customer`; [[doctype-product-type]]: `product_type`; [[doctype-company]]: `company`; [[doctype-currency]]: `currency`; [[doctype-site-check]]: `site_check`; [[doctype-user]]: `received_by`, `assigned_to`("Action Person") [source: repo-doctypes | as-of: 2026-12-14]
- `request_type` 값: Complaint / Customer Request; `priority`: Normal / Urgent; `status`: Open / In Progress / Completed / Cancelled [source: repo-doctypes | as-of: 2026-12-14]
- `defect_category` 값: Door / Panel / Profile / Hardware / Auto Drop Seal / Glass / Blind / Others; `warranty_status`: In Warranty / Expired; `billable` 체크 [source: repo-doctypes | as-of: 2026-12-14]
- `action_department` 값: PM / Design / Quality Assurance / Support / Sales / ID / Gumi [source: repo-doctypes | as-of: 2026-12-14]
- 접수 정보: job_id, site_address, received_date, occurred_date, contact_person, contact_phone, requested_date, asap, description, 사진 3장(photo_1~3), completed_date [source: repo-doctypes | as-of: 2026-12-14]
- 조치 비용 칸: factory_transfer_cost(공장 이전가), transport_cost, installation_cost, hardware_cost, waste_cost, cleaning_cost(청소/실리콘), glass_cost, other_cost(장비 등), total_cost [source: repo-doctypes | as-of: 2026-12-14]

## 연결
- [[doctype-site-check]]에 `service_request` 링크 필드가 있다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- 이 DocType을 Link로 참조: [[doctype-site-check]](`service_request`), [[doctype-work-schedule]](`service_request`) [source: repo-doctypes | as-of: 2026-12-14]
- Site Check 제출/취소가 Service Request의 status·completed_date를 갱신한다(b2315b9a) [source: repo-git-log-part2 | as-of: 2026-11-26]

## 이력
- b2315b9a: Service Request 신규(naming `SR-.YY.-.####`, 처음 모듈 Site Operations) — 영업 접수: Project/CSO에서 고객·연락처·주소·제품 자동, 요구/불만·일반/중요·하자 항목·하자이행기간·수금, Cost 탭(8항목 합계), Create Site Check 버튼 [source: repo-git-log-part2 | as-of: 2026-11-26]
- 2026-11-26 [[session-eclestra-main]]이 새 doctype으로 reload_doc해 올렸다(모듈은 처음에 Site Operations였다, ~2026-11-26 같은 날 Clestra CRM으로 옮길 때까지) [source: session-formula-library-part1 | as-of: 2026-11-26]
- b98eb6a9: 인쇄 양식(종이 서비스 의뢰서 G-100-06 구성)을 기본 인쇄로 지정 — 1. Service Overview / Service Classification / 2. Cause & Location(접수 사진 + Site Check 하자·사진·도면 핀) / 3. Action Taken(조치 후 사진) / 4. Service Cost; currency가 비면 회사 기본 통화 [source: repo-git-log-part2 | as-of: 2026-11-26]
- 같은 날 통화(currency) 수정이 배포됐고, `git mv`로 Site Operations에서 Clestra CRM 모듈로 옮겼다; DocType과 Print Format `Service Request` 둘 다 `module=Clestra CRM`이 되었다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- 8a469e9a: Service Request를 Clestra CRM 모듈로 옮겨 브레드크럼이 CRM 워크스페이스로 간다; 공개 CRM 워크스페이스 module = Clestra CRM은 DB 전용 — developer_mode라 UI에서 저장하면 erpnext crm.json과 이름이 겹치는 JSON이 생기므로 UI 저장으로 바꾸지 말 것 [source: repo-git-log-part2 | as-of: 2026-11-26]
