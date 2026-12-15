---
name: doctype-selection-library-item-map
description: Selection Library Item Map. 회사별로 선택 값에 대응하는 품목과 도어당 수량 행
aliases: ["Selection Library Item Map"]
metadata:
  type: doctype
---
## DocType 정의
- `Selection Library Item Map`는 Items 모듈(폴더 `items`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 5개; 필수(*): `company`, `item_code` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: item_name:Data, qty:Float, note:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
