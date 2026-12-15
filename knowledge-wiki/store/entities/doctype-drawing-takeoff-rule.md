---
name: doctype-drawing-takeoff-rule
description: Drawing Takeoff Rule(제안 DocType, 2026-12-14 운영 미반영). 도면 레이어·블록 이름 패턴과 태그 별칭을 Quotation Master ID Code / item_type으로 매핑해 도면 물량 산출을 코드 수정 없이 늘리는 규칙 표
aliases: ["Drawing Takeoff Rule", "도면 물량 산출 규칙"]
metadata:
  type: doctype
---
## 제안 내용
- 새 DocType "Drawing Takeoff Rule"에 레이어·블록 이름 패턴 → [[doctype-quotation-master]] ID Code / item_type을 등록해 코드 수정 없이 매핑을 늘린다(2026-12-14 제안, 운영 미반영). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 견적 표기 태그의 별칭 사전(DOOR·DOOR1040·FGD → 단일 도어, DOOR_P → 양개, DOOR_S·ASD → 스틸 도어, PCnnn → PC 폭 nnn)을 이 DocType의 별칭 행으로 넣는다([[quotation-drawing-rules]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 산출 결과는 [[doctype-clestra-quotation]] 초안 행(Zone, Zone CH, Wall LM, 도어 Frame·Leaf 행)이 되고 기존 normalize_items가 면적과 세트를 계산한다([[drawing-automation]], [[artifact-drawing-automation-analysis]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
