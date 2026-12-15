---
name: doctype-glass-purchase-order-table
description: Glass Purchase Order Table. 유리 발주 치수 행(Zone·두께·폭·높이·수량·도면 번호); Glass Blind Purchase Order의 purchase_table 표
aliases: ["Glass Purchase Order Table"]
metadata:
  type: doctype
---
## DocType 정의
- `Glass Purchase Order Table`는 Clestra Buying 모듈(폴더 `clestra_buying`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 8개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: width:Int, height:Int, qty:Int, dwg_no:Data, remarks:Data, mark:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `thk` 값: 5T / 6T / 8T / 10T / 10.76T / 12T / 12.76T / 16.76T [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-glass-blind-purchase-order]](`purchase_table`) [source: repo-doctypes | as-of: 2026-12-14]
