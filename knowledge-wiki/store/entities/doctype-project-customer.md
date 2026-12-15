---
name: doctype-project-customer
description: Project Customer. 프로젝트 고객 행(고객 유형·고객·담당자)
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
