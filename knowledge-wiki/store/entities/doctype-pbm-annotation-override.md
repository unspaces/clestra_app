---
name: doctype-pbm-annotation-override
description: PBM Annotation Override. PBM에서 품목별 도면 주석 값을 덮어쓰는 행
aliases: ["PBM Annotation Override"]
metadata:
  type: doctype
---
## DocType 정의
- `PBM Annotation Override`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 3개; 필수(*): `item_code`, `field_key` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-annotation-field]]: `field_key` ("Annotation Field") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: override_text:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-billing-master-preview]](`annotation_overrides`), [[doctype-project-billing-master]](`annotation_overrides`) [source: repo-doctypes | as-of: 2026-12-14]
