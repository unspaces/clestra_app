---
name: artifact-door-attribute-conditions
description: Formula Library 조건식에서 도어 프레임 Item 속성(Product Type, Door Set Type, Frame Code, Applicable Leaf Thickness 등)으로 조건을 쓰는 법을 설명한 영문 안내 페이지(2026-09-15) — item code 나열 66행을 속성 조건 11행으로 줄인 전환과 작성 규칙 4가지
aliases: ["Door Attribute Conditions", "도어 속성 조건"]
metadata:
  type: document
---
## 문서 개요
- claude.ai 아티팩트 "Door Attribute Conditions"(ERPNext · Formula Library · 15 September 2026; [[frappe-erpnext]]), 마지막 수정 2026-09-15 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- 목적: [[doctype-formula-library]] 조건식이 도어 프레임 item code를 나열하는 대신 프레임 [[doctype-item]]의 속성을 검사하도록 바뀐 것을 수식 사용자에게 알리고 작성 규칙을 준다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- 핵심 문구: "Describe the door, not the item code" — 새 도어 프레임은 Item 속성만 채우면 자동으로 조건에 잡힌다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]

## 전후 비교
- 이전: COND (AL40T_AC_leaf_width)는 `(door_frame == "KR-MP-P1B-P-C26-4054-B") and …`처럼 프레임마다 astragal Y/N과 leaf width 조합을 다시 쓴 66행이었다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- 이후: 같은 수식이 11행이 되었고, 예시 행은 `product_type in ["Mplus (P94+)", "ALTO"] and door_set_type == "Pair" and frame_code in ["C26", "C32"] and "40T" in door_leaf_thk and astragal == "Y" and …`이다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]

## 조건에서 쓸 수 있는 도어 프레임 속성(Item 필드 → 조건 변수)
- Product Type([[doctype-product-type]]) → `product_type == "Mplus (P94+)"` (값: Mplus (P94+) · ALTO([[alto]]) · M1 (P94) …) [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- Door Set Type → `door_set_type == "Pair"` (값: Single · Pair) [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- Frame Code → `frame_code in ["C26", "C32"]` (값: C26 · C32 · C42 …) [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- Applicable Leaf Thickness → `"40T" in door_leaf_thk` (값: 40T · 44T · 54T · 70T …, 한 프레임이 여러 값을 가질 수 있음) [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- Frame Hinge Type → `frame_hinge_type == "Pivot"` (값: Butt · Pivot · Floor) [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- Door Open Type → `door_open_type == "Swing"` (값: Swing · Sliding) [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- Transom → `transom == "Full height"` (값: Full height · Double glazing transom …) [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- Astragal은 Item이 아니라 주문 행에서 오며 `astragal == "Y"`로 예전처럼 쓴다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]

## 작성 규칙 4가지
- 1) 값은 Item 폼에 적힌 그대로 쓴다: 대소문자·공백이 중요하며 "Mplus (P94+)"는 맞고 "MPLUS"는 안 맞는다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- 2) Applicable Leaf Thickness는 여러 값을 가지므로 `in`으로 검사한다: `"40T" in door_leaf_thk`, `("40T" in door_leaf_thk or "44T" in door_leaf_thk)`는 맞고, `door_leaf_thk == "40T"`는 40T, 54T 프레임에서 절대 참이 안 되며, `door_leaf_thk & {"40T", "44T"}`는 저장 시 `&`가 "and"로 바뀌어 쓸 수 없다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- 3) 처음 맞는 행이 쓰이므로 좁은 행을 넓은 행 위에 둔다: 40T 프레임은 "40–45T"와 "40T with astragal Y"에 모두 맞으므로 40–45T 행이 먼저면 astragal 행은 실행되지 않는다; 일회성 예외는 `door_frame == "…"` 행으로 속성 행 위에 둔다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- 4) 빈 속성은 어떤 행에도 안 맞는다: 도어 Item에 Frame Code나 Applicable Leaf Thickness가 없으면 적용 행이 없어 치수가 비므로, 새 도어 프레임을 만들 때 도어 속성을 채우는 것이 수식에 필요한 전부다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]

## 전환 범위
- 이미 속성 조건으로 바뀐 수식([[leaf-dimension-formulas]]): COND (leaf_width), COND (AL40T_AC_leaf_width), COND (AL40T_INA_leaf_width), COND (AL44T_AC_leaf_width), COND (AL44T_INA_leaf_width) [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- [[clestra-korea]] 수식만 바뀌었고 [[taicang-factory]] 수식은 그대로이며, 다시 쓴 수식은 저장 전에 합의된 규칙표와 대조했다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- 리프 재질(AL)은 도어 속성이 아니므로 AL 리프는 자체 수식(COND (AL40T_…), COND (AL44T_…))을 유지하고 어느 수식을 쓸지는 BOM이 고른다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- item code와 [[doctype-formula-code-set]]도 계속 받으며 세 방식을 한 수식에 섞어 쓸 수 있다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
