---
name: doctype-project-customer
description: Project Customer. Project의 다중 고객 표(project_customers) 행으로, 고객 유형(PM·인테리어·시공·CM)별 고객과 담당자를 적는다
aliases: ["Project Customer"]
metadata:
  type: doctype
---
## DocType 정의
- `Project Customer`는 Clestra Project 모듈(폴더 `clestra_project`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 6개; 필수(*): `customer_type`, `customer` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-contact]]: `contact_person` ("Contact Person") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-customer]]: `customer` ("Customer") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: email_address:Data, mobile_number:Data, remark:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `customer_type`(필수) 값: Project Management / Interior / Construction / Construction Management [source: repo-doctypes | as-of: 2026-12-14]
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
## 변경 이력
- 2026-09-07 `940bc956` 새 child doctype으로 만들고 [[doctype-project]]의 Table Custom Field `project_customers`(customer_details 섹션)로 붙였다; 처음 필드는 customer_type(Select: Project Management / Interior / Construction), customer(Link Customer), remark, 앞의 둘은 reqd [source: repo-git-log-part1 | as-of: 2026-09-07]
- 2026-09-09 `e04b7bac` 담당자 3필드 contact_person(Link Contact, link_filters `eval:doc.customer`로 그 행 customer의 연락처만)/email_address(fetch_from contact_person.email_id)/mobile_number(fetch_from contact_person.mobile_no)를 Project의 GC 담당자 필드와 같은 이름으로 추가 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-09 `cd03dc97` customer_type에 Construction Management를 Construction 바로 뒤에 추가했다; General Contractor는 옵션에 넣지 않는다 — Project.general_contractor 평면 필드에 3,967건이 있고 Design Request의 set_client_company_from_project가 그것을 읽어, 두 곳에 기록하면 정본이 갈린다 [source: repo-git-log-part1 | as-of: 2026-09-09]
