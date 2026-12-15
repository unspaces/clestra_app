---
name: doctype-door-combi
description: Door Combi. 도어 조합 값 마스터; Project References(사진 앨범)의 Door 태그 값으로 골라 앨범을 도어 구성별로 찾게 한다
aliases: ["Door Combi"]
metadata:
  type: doctype
---
## DocType 정의
- `Door Combi`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- title_field: `door_combi` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Projects Manager, Projects User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개; 필수(*): `door_combi` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: door_combi:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 DocType을 Link로 참조하는 커스텀 DocType(1곳): [[doctype-door-combi-multiselect]](`door_combi`) [source: repo-doctypes | as-of: 2026-12-14]
