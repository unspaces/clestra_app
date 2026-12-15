---
name: code-formula-code
description: Formula Library 문서 이름(수식 코드) 관례. BOM 행이 이 이름으로 수식을 가리키므로 이름 패턴을 알면 수식 종류와 관계를 읽을 수 있다
aliases: ["수식 코드", "Formula Code", "수식 이름", "COND(...)", "A-COND(...)", "width-N", "ZZTMP*"]
metadata:
  type: code_scheme
---
## 이름 패턴
- `COND(<치수>)`·`COND (<치수>)`: 조건표(Conditional) 수식 이름, 예 `COND(leaf_width)`, `COND (leaf_open_height)`; 공백 유무가 다른 별개 이름이다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 오프셋 수식은 베이스 이름 뒤에 오프셋을 붙인다: `COND(leaf_width)-7`, `COND(AL44T_INA_leaf_width)-55`, `COND(AL40T_INA_leaf_width)-80`, `COND (leaf_open_height)-40` [source: session-formula-library-part2 | as-of: 2026-11-30]
- `A-COND(<치수>)`: 2026-12-01부터 [[hye-jin-kim]]이 여러 수식을 하나로 합친 통합 베이스 이름, 예 `A-COND(leaf_width)`, `A-COND(leaf_height)`, `A-COND(leaf_open_width)`, `A-COND(leaf_open_height)`, `A-COND(ph)` [source: session-formula-library-part2 | as-of: 2026-12-01]
- 수량·환산 수식도 식 모양을 이름으로 쓴다: `COND(((leaf_height+300)/1000)*1.1)*qty`, `COND((((open_height)+300)/1000)*1.1)*qty` [source: session-formula-library-part2 | as-of: 2026-12-04]
- General 한 줄 수식은 식 자체를 이름으로 쓴다: `width-30`, `width-64`, `width-112` 등(비슷한 `width-N` 10개) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 시험용 임시 문서는 `ZZTMP*` 이름으로 만들고 rollback한다 [source: session-formula-library-part2 | as-of: 2026-11-30]

## 이름 규칙 원칙
- 사용자 원칙(2026-12-04): "문서 이름은 사용자가 알기 쉽게 정한 것이므로 그대로 유지하면 됩니다." 이름과 결과식이 달라도 문제로 보지 않는다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 문서 이름을 바꾸면 BOM 참조가 새 이름을 따라간다(예: `COND(width-30)` → `width-30`, `BOM-KR-AT-AS-J6-001`의 `KR-CL-182`) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 수식 안에 다른 Formula Library 문서 이름을 써서 참조하는 것은 동작하지 않고, 대신 `base_formula` + `{BASE}`로 파생한다([[doctype-formula-library]]) [source: session-formula-library-part2 | as-of: 2026-11-30]

## 이름 변경·정리 이력
- `COND(leaf_width)`는 2026-12-01 `A-COND(leaf_width)`로 개명되었다(이름 변경으로 끊어진 참조 없음) [source: session-formula-library-part2 | as-of: 2026-12-01]
- `UNIFIED-KR (leaf_width)`, `UNIFIED-KR (leaf_height)`는 2026-12-04 기준 쓰이지 않는 문서이고, `XXXXXX` 접두어가 붙은 `XXXXXXCOND((leaf_height+1000)/1000*1.1)`도 쓰이지 않는 문서다 [source: session-formula-library-part2 | as-of: 2026-12-04]
