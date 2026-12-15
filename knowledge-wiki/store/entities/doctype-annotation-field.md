---
name: doctype-annotation-field
description: Annotation Field. 도면 주석에 넣을 값의 출처(DocType·필드) 정의 마스터. Drawing Annotation Position·PBM Annotation Override가 이 키로 주석 값을 찾는다
aliases: ["Annotation Field", "field_key"]
metadata:
  type: doctype
---
## DocType 정의
- `Annotation Field`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:field_key` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 5개; 필수(*): `field_key`, `label`, `source_doctype`, `source_fieldname` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: field_key:Data, label:Data, source_fieldname:Data, disabled:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `source_doctype`(필수) 값: Sales Order / Door Hardware Spec([[doctype-door-hardware-spec]]) / Project Billing Master Sub Item([[doctype-project-billing-master-sub-item]]); `source_fieldname`에 원본 필드 이름을 적는다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 참조하는 커스텀 DocType(3곳): [[doctype-drawing-annotation-position]](`annotation_field`), [[doctype-drawing-annotation-position]](`condition_field`), [[doctype-pbm-annotation-override]](`field_key`) [source: repo-doctypes | as-of: 2026-12-14]
