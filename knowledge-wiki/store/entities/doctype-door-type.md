---
name: doctype-door-type
description: Door Type. 현장 점검(Site Check)에서 도어 종류(싱글·페어·슬라이딩·기타)를 체크하는 자식 표
aliases: ["Door Type"]
metadata:
  type: doctype
---
## DocType 정의
- `Door Type`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 4개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: single_door:Check, pair_door:Check, sliding_door:Check, others:Text [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-site-check]](`door_type`) [source: repo-doctypes | as-of: 2026-12-14]
