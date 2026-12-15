---
name: doctype-selection-library-item-map
description: Selection Library Item Map. Selection Library 값(하드웨어 스펙)마다 회사별 구매 Item과 도어당 수량을 적는 자식 표 — 하드웨어 값과 가격(Item Price)을 잇는 다리
aliases: ["Selection Library Item Map", "selection_library_item_map", "item_map", "구매 Item 매핑", "Item Mapping"]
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
- 커밋 b12e54be가 이 표를 [[doctype-selection-library]]의 하드웨어 → 구매 Item 매핑 자식 테이블로 추가했다(패치 `add_selection_library_item_map` 포함) — SL 행마다 '어느 회사에서 어느 Item으로 사는가'를 마스터 담당자가 적는다 [source: repo-git-log-part2 | as-of: 2026-09-28]
- Selection Library `validate` 훅 `validate_item_map`이 item_map 행을 점검한다: 비활성 Item은 막고, 회사 불일치나 한 회사 중복 행은 경고만 한다 [source: repo-hooks | as-of: 2026-12-14]
- Korea 하드웨어 매핑 후보 초안은 [[artifact-korea-hardware-item-mapping]]에 있다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
