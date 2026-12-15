---
name: doctype-item-bom-alias
description: Item BOM Alias. 자체 BOM이 없는 품목을 BOM을 빌려 쓸 원본 품목에 연결하는 매핑
aliases: ["Item BOM Alias"]
metadata:
  type: doctype
---
## DocType 정의
- `Item BOM Alias`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:alias_item` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design Master, Design User, Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 2개; 필수(*): `alias_item`, `source_item` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `alias_item` ("Alias Item"), `source_item` ("Source Item") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- DocType 설명: 자체 BOM이 없는 품목을 BOM을 쓸 원본 품목에 연결한다(예: Clestra India IN- 완제품이 Clestra Korea KR- BOM을 재사용) [source: repo-doctypes | as-of: 2026-12-14]
