---
name: doctype-production-schedule-item
description: Production Schedule Item. 주간 생산 일정(Production Schedule)의 주문(SO) 행 — 계획·실적 L/M·SQM·SQE와 납기·Ex Work
aliases: ["Production Schedule Item"]
metadata:
  type: doctype
---
## DocType 정의
- `Production Schedule Item`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 18개; 필수(*): `project_name` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-clestra-sales-order]]: `sales_order` ("Sales Order") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: serial_no:Data, project_name:Data, paint_color:Data, product_type:Data, hrs:Float, so_received:Date, required_delivery:Date, lead_time:Int, ex_work:Date, plan_lm:Float, plan_sqm:Float, plan_sqe:Float, actual_lm:Float, actual_sqm:Float, actual_sqe:Float, remarks:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `division` 값: CHROK / CHKK / CHHK / CHINDIA / CIC FRANCE / CHTC [source: repo-doctypes | as-of: 2026-12-14]
- 행마다 S/O 접수일, 요구 납기, 리드타임(일), Ex Work 날짜, 계획·실적 L/M·SQM·SQE를 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-production-schedule]](`items`) [source: repo-doctypes | as-of: 2026-12-14]
