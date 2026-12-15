---
name: doctype-item-bundle
description: Item Bundle. 도어 품목과 리프 품목 조합 및 함께 쓰인 품목 추천(지지도) 기록
aliases: ["Item Bundle"]
metadata:
  type: doctype
---
## DocType 정의
- `Item Bundle`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Sales Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 6개; 필수(*): `door_item` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `door_item` ("Door Item"), `leaf_item` ("Leaf Item") [source: repo-doctypes | as-of: 2026-12-14]
- Table `recommendations` → [[doctype-item-bundle-recommendation]] (자식 표 필드 7개, Link 대상 [[doctype-item]]) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: door_code:Data, leaf_code:Data, sample_count:Int [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 옛 코드(`door_code`, `leaf_code` "Legacy")와 표본 수(`sample_count`)를 두고, 추천 품목은 Item Bundle Recommendation 행에 둔다 [source: repo-doctypes | as-of: 2026-12-14]
