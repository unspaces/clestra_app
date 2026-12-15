---
name: artifact-formula-code-sets
description: Formula Library 조건 행이 도어 프레임 목록 대신 Formula Code Set 이름을 쓰도록 바꾼 변경 안내와 결정 필요 항목 정리(2026-09-10). 코드 세트 사용법과 잘못된 조건 행 7개의 근거 문서
aliases: ["Formula Code Sets", "포뮬러 코드 세트 안내", "Formula Code Sets 아티팩트"]
metadata:
  type: document
---
## 문서 개요
- claude.ai 아티팩트 "Formula Code Sets"(ERPNext · Formula Library · 10 September 2026), 마지막 수정 2026-09-10 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 목적: 조건부 수식([[doctype-formula-library]])이 도어 프레임 item code를 한 행씩 나열하던 방식을 같은 규칙의 프레임을 묶은 [[doctype-formula-code-set]] 이름으로 바꾼 것을 알리고, 변환 중 발견한 잘못된 행의 결정을 요청한다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 계산되는 치수는 바뀌지 않았다 [source: artifact-formula-code-sets | as-of: 2026-09-10]

## 전후 비교와 규모
- 이전: COND (leaf_height)는 86행으로 43개 프레임을 각각 두 번씩 적었다(예: `(door_frame == "KR-MP-P1B-C26-4054-B") and …`) [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 이후: 4행 — `door_frame in {LEAF_H_42} and …`, `door_frame in {LEAF_H_44} and …`, `door_frame in {LEAF_H_TRH} and …`, (셋 중 아무거나) — 프레임은 수식이 아니라 세트에 있다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 조건 행 2,242 → 561, 다시 쓴 수식 74개(KR 50, TC 24), 코드 세트 82개 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 다시 쓴 수식마다 10,560개 입력 조합으로 이전 버전과 비교해 차이 0건을 확인한 뒤 저장했고, 수식 이름, BOM 링크, Sales Order Formula([[doctype-sales-order-formula]]) 레코드는 그대로다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 다시 쓴 74개 수식의 이전 버전은 모두 남아 있어 하나씩 복원할 수 있다 [source: artifact-formula-code-sets | as-of: 2026-09-10]

## 사용법
- 도어 프레임 추가는 수식이 아니라 코드 세트를 연다: Formula Code Set에서 행에 적힌 세트(예: LEAF_H_42)를 찾아 item code를 추가하고 저장하면 그 세트를 쓰는 모든 수식이 한 번에 다시 만들어지며, 수식이나 BOM은 건드리지 않는다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 프레임은 보통 계산되는 치수(leaf width, leaf height, open width)마다 세트 하나씩에 속한다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 프레임 하나뿐인 규칙은 예전처럼 행에 `door_frame == "KR-MP-C2SG-3M"`으로 직접 쓰며, 리터럴 코드와 세트를 한 수식에 같이 쓸 수 있다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 세트 이름 읽는 법: `LEAF_W_`/`LEAF_H_` = 값을 주는 치수, `_GIVEN_` = 손으로 입력한 값을 통과시킴, `SGL`/`PAIR` = 단일/양개 리프, `B`/`P` = 6 mm 또는 7 mm 잼 공제, `TC_` = Taicang([[taicang-factory]]) 전용 [source: artifact-formula-code-sets | as-of: 2026-09-10]

## 결정이 필요한 행(변환은 현재 동작을 그대로 유지, 수정은 미적용)
- 오류 1: COND (AL40T_AC_leaf_width)-7 · -80 · -110 · COND ((((leaf_width*2)+(ch*2))*1.1)/1000)*qty · COND ((leaf_width*qty)/1000)*1.1 다섯 수식의 2행이 `door_frame == "KR-MP-P1B-C26-4054-P"`로 leaf_width 검사가 없어, 사용자가 입력한 폭을 반환하는 10행(`door_frame in {LEAF_W_GIVEN_AL40T_110} and (leaf_width > 0) → leaf_width-110`)에 그 프레임이 닿지 못한다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 오류 1 예: 폭 1200에 사용자가 900을 입력하면 입력값 790 대신 계산값 995가 나오며, 그 프레임의 billing 행 541개 중 27개가 폭을 손으로 입력했다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 오류 1 수정안: `door_frame == "KR-MP-P1B-C26-4054-P" and ((leaf_width is None) or (leaf_width == 0))` (바로 위 -B 프레임과 COND (AL40T_AC_leaf_width)의 같은 -P 프레임은 이미 가드가 있음) [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 오류 2: COND (leaf_width)-7의 31행이 양개 블록 안에서 양개 수식을 갖고 있으나 단일 도어 프레임 KR-MP-P1B-C32-44-P를 가리켜, 단일 프레임이 두 번(15행 우선) 나오고 양개 프레임 KR-MP-P1B-P-C32-44-P는 "empty" 행이 없어 폭 미입력 시 아무 값도 안 나온다; 수정안은 31행을 KR-MP-P1B-P-C32-44-P로 바꾸는 것이며 이 수식은 정해질 때까지 변환하지 않았다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 접기 방해: COND (AL40T_AC_leaf_width)에서 60행은 astragal "Y"를 먼저 두는데 KR-AT-P1B-P-C32-4054-B-NO-CO 등 세 프레임(49~62행)은 "N"을 먼저 두어 세트로 접히지 않으며, 결과에는 영향이 없고 수정안은 Y를 먼저 오게 바꾸는 것이다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 오류 3: COND ((leaf_height)/1000*1.1)*qty 5행의 결과식 `(leaf_height/1000*1.1)*qtyeight`는 오타로 값이 안 나오며, 고치면 4행과 합쳐져 세트 LEAF_H_GIVEN_AT_C32_TYPO가 없어진다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 확인 1: COND-TC(C2SG_leaf_width) · -4 · -5 · -30 · COND-TC(C2SG_leaf_height)의 1행 `(leaf_width > 0) → leaf_width`는 프레임 검사가 없어 모든 도어에 맞으며, 입력 폭을 먼저 답하는 의도라면 맞지만 C2SG만이 아니라 모든 프레임에 적용하려는 것인지 확인이 필요하다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
- 일곱 행에 대한 질문과 결정은 ERPNext 유지보수 담당에게 보낸다 [source: artifact-formula-code-sets | as-of: 2026-09-10]
