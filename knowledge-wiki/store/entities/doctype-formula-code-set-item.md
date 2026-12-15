---
name: doctype-formula-code-set-item
description: Formula Code Set Item. Formula Code Set에 든 Item Code 행
aliases: ["Formula Code Set Item"]
metadata:
  type: doctype
---
## DocType 정의
- `Formula Code Set Item`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개; 필수(*): `item_code` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-formula-code-set]](`items`) [source: repo-doctypes | as-of: 2026-12-14]
