---
name: doctype-sub-item
description: Sub Item(하위 품목). 표준 Sales Order Item 행에 딸린 하위 품목 코드·수량을 담는 Items 모듈 커스텀 DocType(System Manager 전용)
aliases: ["Sub Item"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Sub Item`은 Items 모듈(폴더 `items`)의 커스텀 DocType이고 권한 역할은 System Manager뿐이다 [source: repo-doctypes | as-of: 2026-12-14]
- 필드 3개: parent_item → Link [[doctype-sales-order-item]]("Parent Item", 표준 Sales Order Item), sub_item_code:Data, quantity:Float [source: repo-doctypes | as-of: 2026-12-14]
