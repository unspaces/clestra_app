---
name: doctype-finish-material-details
description: Finish Material Details. 마감재(재료·상세·적용 부위 Ceiling/Wall/Floor) 자식 표; Site Check와 Finish Material List Builder의 finish_material 표로 쓰인다
aliases: ["Finish Material Details"]
metadata:
  type: doctype
---
## DocType 정의
- `Finish Material Details`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 4개 [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `finish_area`: Ceiling/Wall/Floor [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: material:Data, details:Text, check_sfyg:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-finish-material-list-builder]](`finish_material`), [[doctype-site-check]](`finish_material`) [source: repo-doctypes | as-of: 2026-12-14]
