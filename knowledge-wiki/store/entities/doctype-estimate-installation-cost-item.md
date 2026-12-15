---
name: doctype-estimate-installation-cost-item
description: Estimate Installation Cost Item. 설치 단가 그룹(Estimate Installation Cost)의 items 표에 드는 품목 행
aliases: ["Estimate Installation Cost Item"]
metadata:
  type: doctype
---
## DocType 정의
- `Estimate Installation Cost Item`는 Clestra Quotation 모듈(폴더 `clestra_quotation`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개; 필수(*): `item` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item` ("Item") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-estimate-installation-cost]](`items`) [source: repo-doctypes | as-of: 2026-12-14]
