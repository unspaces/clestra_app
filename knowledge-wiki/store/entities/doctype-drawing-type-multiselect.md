---
name: doctype-drawing-type-multiselect
description: Drawing Type Multiselect. Drawing Type 값을 여러 개 고르는 자식 표; Design Request.drawing_type(2026-09-08부터 Table MultiSelect)에 쓰인다
aliases: ["Drawing Type Multiselect"]
metadata:
  type: doctype
---
## DocType 정의
- `Drawing Type Multiselect`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-drawing-type]]: `drawing_type` ("Drawing Type") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-design-request]](`drawing_type`) [source: repo-doctypes | as-of: 2026-12-14]
## 변경 이력 (repo-git-log-part1)
- 2026-09-08 `d9e348d8` Design Request.drawing_type을 Select에서 Table MultiSelect로 바꾸면서 [[doctype-drawing-type]]과 함께 신설됐다 [source: repo-git-log-part1 | as-of: 2026-09-08]
