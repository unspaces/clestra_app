---
name: doctype-packing-shipment
description: Packing Shipment. Packing QR의 선적 행(선적 번호·날짜·상태 Draft/Packed/Shipped)
aliases: ["Packing Shipment"]
metadata:
  type: doctype
---
## DocType 정의
- `Packing Shipment`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 4개 [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `status`: Draft/Packed/Shipped [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: shipment_no:Int, ship_date:Date, remark:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-packing-qr]](`shipments`) [source: repo-doctypes | as-of: 2026-12-14]
