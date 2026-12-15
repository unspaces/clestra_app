---
name: doctype-panel-type
description: Panel Type. 패널 종류 값 마스터(Project References의 Panel Type 태그 값)
aliases: ["Panel Type"]
metadata:
  type: doctype
---
## DocType 정의
- `Panel Type`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:panel_type` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Projects Manager, Projects User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개; 필수(*): `panel_type` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: panel_type:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 DocType을 Link로 참조하는 커스텀 DocType(1곳): [[doctype-panel-type-multiselect]](`panel_type`) [source: repo-doctypes | as-of: 2026-12-14]
