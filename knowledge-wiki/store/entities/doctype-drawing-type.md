---
name: doctype-drawing-type
description: Drawing Type. Design Request에서 여러 개 고르는 도면 종류(Floor Plan / Elevation / Detail / Others 등) 값 마스터; 코드 수정 없이 화면에서 항목을 늘릴 수 있다
aliases: ["Drawing Type"]
metadata:
  type: doctype
---
## DocType 정의
- `Drawing Type`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:option` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Sales Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개; 필수(*): `option` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: option:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 DocType을 Link로 참조하는 커스텀 DocType(1곳): [[doctype-drawing-type-multiselect]](`drawing_type`) [source: repo-doctypes | as-of: 2026-12-14]
## 변경 이력 (repo-git-log-part1)
- 2026-09-08 `d9e348d8` 신설: Design Request([[doctype-design-request]]).drawing_type을 Select에서 다중 선택(Table MultiSelect)으로 바꾸며 옵션 하나짜리 옵션 목록 doctype으로 만들었다(autoname field:option, quick_entry); 기존 Select 옵션 4개 Floor Plan / Elevation / Detail / Others를 그대로 시드해 코드 수정 없이 화면에서 항목을 늘릴 수 있다 — Frappe에서 여러 값을 담는 DocField는 Table MultiSelect뿐이라 앱이 이미 6곳에서 쓰는 패턴(옵션 doctype + "X Multiselect" 자식 doctype)을 따랐다 [source: repo-git-log-part1 | as-of: 2026-09-08]
