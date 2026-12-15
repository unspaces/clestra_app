---
name: doctype-formula-code-set
description: Formula Code Set. 같은 수식 규칙을 따르는 도어 프레임 item code 묶음. Formula Library 조건 행이 프레임 목록 대신 세트 이름을 써서 조건 행 수를 크게 줄였다(기본은 이제 도어 속성 조건)
aliases: ["Formula Code Set", "Formula Code Sets", "코드 세트", "code set", "{SET_NAME}"]
metadata:
  type: doctype
---
## 역할과 사용
- [[doctype-formula-library]] 조건 행에서 `door_frame in {LEAF_H_42}`처럼 세트 이름을 써서 여러 도어 프레임을 한 번에 가리킨다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 세트에 item code를 추가하고 저장하면 그 세트를 쓰는 모든 수식이 다시 만들어지며, 수식과 BOM은 열지 않는다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 프레임은 보통 계산되는 치수(leaf width, leaf height, open width)마다 세트 하나씩에 속한다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 리터럴 item code(`door_frame == "…"`)와 세트, Item 속성 조건을 한 수식에 섞어 쓸 수 있다 [source: artifact-door-attribute-conditions | as-of: 2026-09-15]
- 위키 안내 기준 Formula Code Set은 Item 코드 목록이 꼭 필요할 때 조건에 `{SET_NAME}`으로 쓰고, 기본은 도어 속성 조건을 쓴다 [source: session-formula-library-part2 | as-of: 2026-11-30]

## DocType 정의 (repo 기준)
- `Formula Code Set`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 이름 규칙 `field:set_name`, title_field `set_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 2026-12-03부터 Formula Code Set에는 Custom DocPerm이 있어 권한은 Role Permission Manager(`/app/permission-manager`)에서만 바꾼다 [source: session-formula-library-part2 | as-of: 2026-12-03]
- 필드 3개: set_name:Data(필수), description:Small Text, items:Table(필수, "Item Codes") → [[doctype-formula-code-set-item]] (자식 표 필드 1개: item_code → [[doctype-item]], 필수) [source: repo-doctypes | as-of: 2026-12-14]

## 이름 규칙
- `LEAF_W_`/`LEAF_H_` = 값을 주는 치수, `_GIVEN_` = 손으로 입력한 값 통과, `SGL`/`PAIR` = 단일/양개 리프, `B`/`P` = 6 mm 또는 7 mm 잼 공제, `TC_` = Taicang 전용 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 예: LEAF_H_42, LEAF_H_44, LEAF_H_TRH, LEAF_W_GIVEN_AL40T_110, TC_LEAF_W_C2SG_MP, LEAF_H_GIVEN_AT_C32_TYPO(오타 행 때문에 생긴 세트) [source: artifact-formula-code-sets | as-of: 2026-09-10]

## 도입과 변경 이력
- 2026-09-09 `621b61ab` 커밋으로 Formula Code Set / Formula Code Set Item doctype이 들어갔다(formula_helper.py 등 함께): 이름은 파이썬 식별자여야 하고(조건식 토큰으로 쓰임) [[doctype-item-bom-alias]] 이름은 거부한다(door_frame이 비교 전에 알리아스 소스로 정규화되기 때문); 계기는 COND (leaf_height) = 43코드 × 2분기 = 86행처럼 프레임 코드마다 조건 행이 늘어나는 구조와, 자식표 안 Table MultiSelect를 Frappe가 렌더링하지 않는 제약 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 도입 규모(2026-09-10): 코드 세트 82개가 만들어졌고, 조건 행이 2,242 → 561로 줄었으며 74개 수식(KR 50, TC 24)이 세트를 쓰도록 다시 쓰였다([[artifact-formula-code-sets]]) [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 2026-09-15부터 [[clestra-korea]] 도어 리프 폭 수식 5개(COND (leaf_width), COND (AL40T/AL44T_AC/INA_leaf_width))는 프레임 item code 나열 대신 도어 프레임 Item 속성 조건으로 바뀌었다(예: COND (AL40T_AC_leaf_width) 66행 → 11행); item code와 세트는 계속 쓸 수 있다 ([[artifact-door-attribute-conditions]]) [source: artifact-door-attribute-conditions | as-of: 2026-09-15]

## 운영 메모
- Formula Code Set 저장이 수식 문서를 다시 저장하므로, 파생 수식을 매 저장마다 베이스에서 다시 복사하면 사용자가 거절한 업데이트가 이 경로로 조용히 덮인다(그래서 Base Formula는 동의 모델을 쓴다) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-12-11 FL 세션([[session-formula-library]])의 아티팩트 [[artifact-formula-code-sets]] 변경 감시 연결이 끊겼고 다시 걸지 않았다 [source: session-formula-library-part2 | as-of: 2026-12-11]
