---
name: hye-jin-kim
description: Hye Jin Kim. Formula Library 수식(leaf 치수 조건 등)을 직접 작성하고 FL 관련 Feedback을 올리는 eClestra 사용자
aliases: ["Hye Jin Kim", "요청자(FB-00341)"]
metadata:
  type: person
---
## 역할
- [[doctype-formula-library]]의 leaf 치수 조건식(`COND (leaf_open_height)` 3·4번 행 등)을 직접 작성한 사용자다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- FB-00341(Leaf Glazing 조건 추가)과 FB-00339(2차 수식을 1차 문서에서 파생) [[doctype-feedback]]의 요청자다 [source: session-formula-library-part1 | as-of: 2026-11-19]
- 2026-11-19 FL 세션이 FB-00341의 미결 질문 2개(4번 행 under_cut 공제 여부, PBM-KR-26-157 panel_crh=0)를 이 요청자에게 직접 보냈다; 2026-11-24 기준 답변 대기 [source: session-formula-library-part1 | as-of: 2026-11-24]
- `COND(AL44T_INA_leaf_width)-55`, `COND(leaf_width)-7`, `COND(AL40T_INA_leaf_width)-80` 세 문서와 문제 행 자체의 owner·modified_by가 모두 이 사용자다(언어 설정 en-US) [source: session-formula-library-part1 | as-of: 2026-11-27]
- 2026-11-27 [[seyong]] 지시("질문 2&3건은 작성자에게 확인 요청 메일을 보내주세요")로 FL 세션이 보류 4건 확인 메일을 보냈고, 2026-11-29까지 회신이 없었다 [source: session-formula-library-part1 | as-of: 2026-11-29]
## 활동 (part2)
- part2 자료에서는 사용자 ID 약칭(HJ Kim)으로 나오며, FB-00341을 2026-11-10에 올린 요청자로 적혀 있어 같은 사람이다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- `COND(leaf_width)`·`COND(leaf_width)-7` 두 수식이 조건은 같고 결과식만 다른 반복 작업을 줄여 달라고 요청했다(1차 링크 / 2차 링크, Base Formula 동의 모델의 계기) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-27 FL 세션이 보류 문서(`-55` 5행, `-80` 7행 C26, `COND (leaf_open_height)-40`)에 대해 메일로 물었고, 2026-12-01까지 회신이 없었다 [source: session-formula-library-part2 | as-of: 2026-12-01]
- 2026-12-01 11:32~15:18 leaf width 수식을 `A-COND(leaf_width)` 한 베이스(16행)로 직접 통합하고 기존 문서 34개를 파생으로 연결했으며, `A-COND(leaf_open_width)`, `A-COND(leaf_height)`도 만들었다([[leaf-dimension-formulas]]) [source: session-formula-library-part2 | as-of: 2026-12-01]
- 2026-12-02 `A-COND(ph)`, `COND(ph-70)`을 수정하고 `COND(width-30)`을 만들었다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-03~04 FB-00341 질문에 답하지 않은 채 `leaf_glazing`을 써서 `A-COND(leaf_open_height)`를 직접 정리했고, 12-04 10:55 KST Half Glazing 행 순서를 스스로 고쳤다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04 12:05 KST `COND(width-30)` 결과식을 `width-30`으로 바꾸고, 12:26 이름을 `width-30`으로 바꾸며 General 유형으로 바꿨다(검토 기능의 첫 실제 요청) [source: session-formula-library-part2 | as-of: 2026-12-04]
