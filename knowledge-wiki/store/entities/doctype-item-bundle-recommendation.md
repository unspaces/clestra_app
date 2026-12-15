---
name: doctype-item-bundle-recommendation
description: Item Bundle Recommendation. 도어·리프 조합에 함께 쓰인 품목 추천 행(종류·설명·횟수·지지율·평균 수량·최근 사용일); Item Bundle의 recommendations 표
aliases: ["Item Bundle Recommendation"]
metadata:
  type: doctype
---
## DocType 정의
- `Item Bundle Recommendation`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 7개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item` ("Item") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: item_kind:Data, wording:Data, support_count:Int, support_pct:Percent, avg_qty:Float, last_seen:Date [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-item-bundle]](`recommendations`) [source: repo-doctypes | as-of: 2026-12-14]
