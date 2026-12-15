---
name: doctype-clestra-quotation-child
description: Clestra Quotation Child. Quotation Master의 계산 변수 입력 행(품목·VP 사용·값·변수·CH·폭·원가 코드)
aliases: ["Clestra Quotation Child"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Quotation Child`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 7개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: use_vp:Check, value:Data, variable:Data, ch:Int, width:Int, cost_code:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-quotation-master]](`aa10_item`) [source: repo-doctypes | as-of: 2026-12-14]
