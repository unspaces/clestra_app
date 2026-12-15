---
name: pune-factory
description: 인도 푸네 공장(Clestra India). India Item 마스터가 없어 VP 데이터를 eClestra에 아직 넣지 못한 공장
aliases: ["Pune", "Pune Factory", "푸네", "CHKORPUNE"]
metadata:
  type: site
---
## VP 적재 (VP_MANAGEMENT_IMPORT_NOTES.md)
- MES `BM_ITEMS_VP`의 Pune plant(CHKORPUNE, 회사 [[clestra-india]])는 품목 코드가 `ALTO_IN_*`인데 eClestra Item 마스터에 India 품목이 없어 2026-06-16 적재 때 884개 item(17,066행)이 전부 skip됐다. Pune VP를 넣으려면 India Item 마스터를 먼저 만들어야 한다. [source: repo-docs | as-of: 2026-09-15]
- [[doctype-vp-management]]의 factory 옵션에는 패치로 Pune가 추가돼 있고, 회사 Clestra India·Pune Factory는 factory Pune로 매핑된다. [source: repo-docs | as-of: 2026-09-15]
