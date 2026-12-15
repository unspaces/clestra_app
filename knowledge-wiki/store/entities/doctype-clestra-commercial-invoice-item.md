---
name: doctype-clestra-commercial-invoice-item
description: Clestra Commercial Invoice Item. 송장 코드별 행(전체 수량·이전 청구·이번 수량·포인트·단가·금액). 회차별 청구 차감의 단위
aliases: ["Clestra Commercial Invoice Item"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Commercial Invoice Item`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 11개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: code:Data, wording:Small Text, height:Float, width:Float, total_qty:Float, invoiced_qty:Float, qty:Float, pts_unit:Currency, price_unit:Currency, amount_pts:Float, amount:Currency [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-clestra-commercial-invoice]](`items`) [source: repo-doctypes | as-of: 2026-12-14]
