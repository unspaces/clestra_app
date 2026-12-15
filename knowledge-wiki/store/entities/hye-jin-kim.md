---
name: hye-jin-kim
description: Hye Jin Kim. Clestra Korea 사용자로 Formula Library의 leaf 치수 수식을 직접 작성·통합하고 FL·PBM 관련 Feedback(FB-00339·00341·00355·00356·00358)을 올린 요청자
aliases: ["Hye Jin Kim", "요청자(FB-00341)"]
metadata:
  type: person
---
## 개요
- [[clestra-korea]] 소속이라 [[doctype-bom-creator]] 버튼이 "Draft로 되돌리기"로 보인다 [source: session-pbm | as-of: 2026-12-09]
- [[doctype-formula-library]]의 leaf 치수 조건식(`COND (leaf_open_height)` 3·4번 행 등)을 직접 작성한 사용자다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- `COND(AL44T_INA_leaf_width)-55`, `COND(leaf_width)-7`, `COND(AL40T_INA_leaf_width)-80` 세 문서와 문제 행 자체의 owner·modified_by가 모두 이 사용자다(언어 설정 en-US) [source: session-formula-library-part1 | as-of: 2026-11-27]

## Formula Library 요청과 확인 메일 (part1)
- FB-00341(Leaf Glazing 조건 추가)과 FB-00339(2차 수식을 1차 문서에서 파생) [[doctype-feedback]]의 요청자다 [source: session-formula-library-part1 | as-of: 2026-11-19]
- 2026-11-19 FL 세션이 FB-00341의 미결 질문 2개(4번 행 under_cut 공제 여부, PBM-KR-26-157 panel_crh=0)를 이 요청자에게 직접 보냈다; 2026-11-24 기준 답변 대기 [source: session-formula-library-part1 | as-of: 2026-11-24]
- 2026-11-27 [[seyong]] 지시("질문 2&3건은 작성자에게 확인 요청 메일을 보내주세요")로 FL 세션이 보류 4건 확인 메일을 보냈고, 2026-11-29까지 회신이 없었다 [source: session-formula-library-part1 | as-of: 2026-11-29]

## Formula Library 활동 (part2)
- part2 자료에서는 로그인 계정 약칭으로 나오며, FB-00341을 2026-11-10에 올린 요청자로 적혀 있어 같은 사람이다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- `COND(leaf_width)`·`COND(leaf_width)-7` 두 수식이 조건은 같고 결과식만 다른 반복 작업을 줄여 달라고 요청했다(1차 링크 / 2차 링크, Base Formula 동의 모델의 계기) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-27 FL 세션이 보류 문서(`-55` 5행, `-80` 7행 C26, `COND (leaf_open_height)-40`)에 대해 메일로 물었고, 2026-12-01까지 회신이 없었다 [source: session-formula-library-part2 | as-of: 2026-12-01]
- 2026-12-01 11:32~15:18 leaf width 수식을 `A-COND(leaf_width)` 한 베이스(16행)로 직접 통합하고 기존 문서 34개를 파생으로 연결했으며, `A-COND(leaf_open_width)`, `A-COND(leaf_height)`도 만들었다([[leaf-dimension-formulas]]) [source: session-formula-library-part2 | as-of: 2026-12-01]
- 2026-12-02 `A-COND(ph)`, `COND(ph-70)`을 수정하고 `COND(width-30)`을 만들었다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-03~04 FB-00341 질문에 답하지 않은 채 `leaf_glazing`을 써서 `A-COND(leaf_open_height)`를 직접 정리했고, 12-04 10:55 KST Half Glazing 행 순서를 스스로 고쳤다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04 12:05 KST `COND(width-30)` 결과식을 `width-30`으로 바꾸고, 12:26 이름을 `width-30`으로 바꾸며 General 유형으로 바꿨다(검토 기능의 첫 실제 요청) [source: session-formula-library-part2 | as-of: 2026-12-04]

## PBM·BOM Creator Feedback (session-pbm)
- 2026-11-09~10 45T Leaf 계열 BOM 12개와 비드 BOM(CL-13·CL-37)에서 자르는 길이 수식을 Open Width / Open Height 칸에 넣었다 [source: session-pbm | as-of: 2026-12-03]
- FB-00355(PBM-KR-26-174 BOM Items 198-5~198-8 SIZE 빈칸): 사용자 잘못이 아니었고, 2026-12-03 73329c41로 SIZE에 OW/OH 길이가 나오게 고쳐 Resolved·회신했다(198-5 `OW:615`, 198-6 `OH:2020`, 198-7 `OW:613`, 198-8 `OH:2060`); 뒤에 [[clea]] 이름 댓글로 추가 안내를 했다 [source: session-pbm | as-of: 2026-12-03]
- FB-00356(2026-12-03 15:19 KST, PBM-KR-26-174 인쇄 Group 402-LEAF-44T SIZE 누락): 2026-12-03 6836b9d3 인쇄 양식 수정으로 Resolved; PBM-KR-26-174를 다시 인쇄해야 한다 [source: session-pbm | as-of: 2026-12-03]
- 2026-12-03 13:49에 SO에서 [[doctype-project-billing-master]]를 다시 불러온 뒤 Leaf·옵션 행을 손으로 넣어 `sales_order_item`이 없는 행 136개가 생겼다(정상 사용) [source: session-pbm | as-of: 2026-12-03]
- FB-00358(2026-12-09 17:00 KST, "Draft로 되돌리기 버튼 눌러도 Draft로 안돌아가네요."): KR-M1-KSVO1850을 취소한 이유는 제출 시 BOM 생성 실패(KeyError)였다; 2026-12-09 [[doctype-bom-creator]] 버튼 수정과 함께 이 문서를 Clea 이름으로 Draft로 돌리고 끊긴 행 3개를 다시 연결했으며, 이 사용자 계정으로 시험 제출하면 BOM 3개(KR-M1-KSVO1850, KR-CL-209, KR-CL-288)가 오류 없이 만들어졌다(시험은 되돌림) [source: session-pbm | as-of: 2026-12-09]
