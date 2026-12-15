---
name: doctype-drawing-type
description: Drawing Type. 설계 요청에서 고르는 도면 종류 값 마스터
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
