---
name: doctype-item-bundle
description: Item Bundle. CSO 실사용에서 집계한 부모(Door·Panel)와 Leaf 품목 조합별로 함께 쓰인 품목 추천(지지도)을 두는 기록; CSO 화면 추천의 원천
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
## 변경 이력 (repo-git-log-part1)
- 2026-09-17 이전 집계는 (Door + Leaf) 쌍만 시그니처로 잡고 Leaf가 없으면 버려, Item Bundle 997쌍과 당시 CSO 실사용 344쌍이 15쌍밖에 겹치지 않았다(누락: Panel 부모 161 그룹, Leaf 없는 Door 17 그룹)(~2026-09-17까지) [source: repo-git-log-part1 | as-of: 2026-09-17]
- 2026-09-17 `a8a5fc0b` rebuild_item_bundles가 부모를 Door와 Panel까지 잡고 Leaf가 없으면 (부모, None) '부모만' 시그니처로 집계한다(이미 반영한 SO를 다시 훑어도 중복 가산되지 않게 마커를 부모+Leaf / 부모만 둘로 나눔); 추천 조회(get_bundle_recommendations)와 CSO([[doctype-clestra-sales-order]]) 화면도 함께 고쳤다 [source: repo-git-log-part1 | as-of: 2026-09-17]
