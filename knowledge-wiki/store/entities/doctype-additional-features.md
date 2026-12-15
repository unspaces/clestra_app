---
name: doctype-additional-features
description: Additional Features. 프로젝트 레퍼런스·Design Request에서 고르는 추가 기능(옵션) 값 마스터
aliases: ["Additional Features"]
metadata:
  type: doctype
---
## DocType 정의
- `Additional Features`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:option` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Projects Manager, Projects User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개; 필수(*): `option` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: option:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 DocType을 Link로 참조하는 커스텀 DocType(1곳): [[doctype-additional-features-multiselect]](`add_feat`) [source: repo-doctypes | as-of: 2026-12-14]
