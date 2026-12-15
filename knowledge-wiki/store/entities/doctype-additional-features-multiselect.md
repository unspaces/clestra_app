---
name: doctype-additional-features-multiselect
description: Additional Features Multiselect. Additional Features 값을 여러 개 고르는 자식 표(Table MultiSelect용). Project References와 Design Request가 함께 쓴다
aliases: ["Additional Features Multiselect"]
metadata:
  type: doctype
---
## DocType 정의
- `Additional Features Multiselect`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-additional-features]]: `add_feat` ("Add Feat") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-project-references]](`add_feat`), [[doctype-design-request]](`additional_features`) [source: repo-doctypes | as-of: 2026-12-14]
## 변경 이력 (repo-git-log-part1)
- 2026-09-08 `4f3f49a3` Design Request([[doctype-design-request]])의 additional_features가 새 자식·옵션 doctype을 만들지 않고 Project References([[doctype-project-references]])가 쓰던 이 표를 재사용하게 됐다 — parentfield로 구분되므로 부모가 여럿이어도 안전하고 기존 35행에는 영향이 없다; 목록은 [[doctype-additional-features]]에서 관리 [source: repo-git-log-part1 | as-of: 2026-09-08]
