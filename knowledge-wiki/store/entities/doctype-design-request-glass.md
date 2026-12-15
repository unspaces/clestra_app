---
name: doctype-design-request-glass
description: Design Request Glass. 설계 요청 유리 사양 행(표준/주문·단판/이중·그루빙·두께·유리 종류·실링)
aliases: ["Design Request Glass"]
metadata:
  type: doctype
---
## DocType 정의
- `Design Request Glass`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 6개 [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `spec_type`: Standard/Customize; `layer`: Single/Double; `grooving`: Grooving/Non-Grooving [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `thickness`: 5/6/7/8/10/10.76/12/12.76/16.76 [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `glass_type` 값: Clear / Clear Tempered / Heat Soaked / Clear Heat Soaked / Clear Laminated / Clear Laminated Tempered / Clear Laminated Heat Soaked [source: repo-doctypes | as-of: 2026-12-14]
- `sealing` 값: 3M Tape / Grooving Seal / Caulking Tape [source: repo-doctypes | as-of: 2026-12-14]
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
