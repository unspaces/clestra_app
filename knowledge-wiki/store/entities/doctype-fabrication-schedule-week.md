---
name: doctype-fabrication-schedule-week
description: Fabrication Schedule Week. Fabrication Schedule의 주별 제작 수량 행(week, week_start, qty)
aliases: ["Fabrication Schedule Week"]
metadata:
  type: doctype
---
## DocType 정의
- `Fabrication Schedule Week`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 3개; 필수(*): `week`, `qty` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: week:Data, week_start:Date, qty:Float [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-fabrication-schedule]](`weeks`) [source: repo-doctypes | as-of: 2026-12-14]
