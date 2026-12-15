---
name: leaf-dimension-formulas
description: 도어 Leaf 폭·높이·open 치수와 그 오프셋을 계산하는 Formula Library 문서군(2026-12-01부터 A-COND 베이스 + 파생 문서)의 규칙과 변경 기록. PBM·Sales Order의 Leaf 치수가 여기서 나온다
aliases: ["leaf 치수 수식", "Door Leaf open width", "Door Leaf open height", "leaf_open_width", "leaf_open_height", "COND(leaf_width)", "COND(leaf_height)", "UNIFIED-KR (leaf_width)", "UNIFIED-KR (leaf_height)", "COND (leaf_open_width)", "COND (leaf_open_height)", "A-COND(leaf_width)", "A-COND(leaf_height)", "A-COND(leaf_open_width)", "A-COND(leaf_open_height)", "leaf 오프셋 문서"]
metadata:
  type: process
---
## Current picture
- 이 노드는 [[doctype-formula-library]]의 Door Leaf 폭·높이·open 치수 문서군과 그 오프셋(-7, -55, -80, -110 …) 문서를 다룬다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 현재 베이스(2026-12-01~): [[hye-jin-kim]]이 `COND(leaf_width)`를 `A-COND(leaf_width)`(16행)로 개명·통합했고 `A-COND(leaf_open_width)`, `A-COND(leaf_height)`도 같은 방식이다; 기존 문서 34개가 파생으로 연결됐다 [source: session-formula-library-part2 | as-of: 2026-12-01]
- 옛 정본 `COND(leaf_width)`·`COND(leaf_height)`·`UNIFIED-KR` 체계는 대체됐고, 쓰이지 않는 `UNIFIED-KR` 2개는 2026-12-04 has_any 변환에서도 빠졌다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- open 치수 = leaf 치수 − 271이며, 행 우선순위는 1행 손입력 open 값 → 2행 `leaf − 271` → 속성 계산 행이다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 오프셋 문서는 2026-11-30부터 `base_formula` + `derived_expression`({BASE}-110 등)으로 베이스 조건행에서 파생 생성된다(FB-00339) [source: repo-git-log-part2 | as-of: 2026-11-30]
- 2026-12-01~12-04 02:03 UTC 동안 `A-COND(leaf_width)` 아스트라갈 행이 일반 행 아래에 있어 차감이 빠졌고, 12-04 행 순서를 고쳤다; 그 사이 계산된 PBM·Sales Order Leaf 폭은 저절로 바뀌지 않는다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 12-04 수정 뒤 폭 2000·Pair·아스트라갈 Y 결과: Mplus·ALTO 40T 950, 44T 949.5; M1 C32 40T 951, 44T 949.5 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 두께 조건 or-사슬은 2026-12-04 `has_any(door_leaf_thk, [...])`로 바뀌었다(운영 베이스 5개, 파생 41개 갱신) [source: session-formula-library-part2 | as-of: 2026-12-04]
- `A-COND(leaf_open_height)` Half Glazing 행 결과식은 `(leaf_height+under_cut)-panel_crh`(12-04 `penel_crh` 오타 수정)이며, `panel_crh`가 0이면 `leaf_height+under_cut`이 그대로 나온다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- FB-00341의 옛 R4 패턴(`-135.5`, under_cut 미공제)의 의도는 요청자 답 없이 대체됐고, FB-00341은 2026-12-04 Resolved로 닫혔다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 기존 PBM 문서의 저장값은 Get Sub Assembly Items를 다시 돌릴 때까지 바뀌지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 주의: 두께가 `54T`뿐인 Align Pair 프레임이 생기면 두께 목록 식과 두께 조건 없는 식의 결과가 달라진다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 다른 절: 문서군, leaf_width 베이스 수식, open 치수 규칙, 변경 이력(커밋), leaf_glazing 조건(FB-00341), 오프셋 복제와 드리프트(FB-00339), 베이스/오프셋 대조와 파생 변환, 보류 문서, A-COND 통합 베이스, 아스트라갈 행 순서 문제, Half Glazing 행, has_any 변환, 주의·미결 [source: session-formula-library-part2 | as-of: 2026-12-04]

## 문서군
- leaf 치수 정본 문서는 `COND(leaf_width)`, `COND(leaf_height)`(속성 조건 변환본), `UNIFIED-KR (leaf_width)`, `UNIFIED-KR (leaf_height)`였다(~2026-12-01까지; 이후 `A-COND` 베이스로 개명·통합) [source: session-formula-library-part1 | as-of: 2026-11-10]
- `COND (leaf_open_width)`, `COND (leaf_open_height)`는 Door Leaf open 치수 문서로, 사실상 [[doctype-project-billing-master]] 전용이다: [[doctype-sales-order-formula]] 엔진(`compute_leaf_dimensions`)은 `leaf_height`/`leaf_width`만 계산하고 SO finished_items([[doctype-sales-order-finished-items]]) 필드명은 `leaf_open_w`/`leaf_open_h`라 `open_width` 이름으로 값이 들어오지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 두 open 문서에 `PBM Only` 체크를 켜자는 제안은 2026-11-10 기준 사용자 답을 받지 못했다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 속성 조건 변환이 끝난 형제 문서는 `COND (leaf_open_width)`, `COND (leaf_open_width)-1`(각 속성 9행)뿐이고, `COND (leaf_open_width)-50`, `-52`(각 door_frame 코드셋 7행), `COND (leaf_open_height)-40`(door_frame 5행)은 코드셋 방식 그대로다 [source: session-formula-library-part1 | as-of: 2026-11-09]

## leaf_width 베이스 수식 (COND(leaf_width) 속성 행, 2026-11-09)
- Mplus/ALTO([[alto]]) · Single · C26/C32: `width-44*2-6` [source: session-formula-library-part1 | as-of: 2026-11-09]
- Mplus/ALTO · Single · C42: `width-42*2-7` [source: session-formula-library-part1 | as-of: 2026-11-09]
- Mplus/ALTO · Pair · C26/C32: `(width-44*2-6-4)/2` [source: session-formula-library-part1 | as-of: 2026-11-09]
- M1 · Single · C32 · 40T/54T: `width-43*2-6`; M1 · Single · C32 · 43/44/45T: `width-44*2-6` [source: session-formula-library-part1 | as-of: 2026-11-09]
- M1 · Pair · C32 · 40T/54T: `(width-43*2-6-4)/2`; M1 · Pair · C32 · 43/44/45T: `(width-44*2-6-4)/2` [source: session-formula-library-part1 | as-of: 2026-11-09]
- Align · Single/Pair · C32는 위와 동일한 형태 [source: session-formula-library-part1 | as-of: 2026-11-09]
- `UNIFIED-KR (leaf_width)`에는 Astragal `Y`인 Pair 도어 추가 공제가 있다(AL 40T `-2`, AL 44T `-3`); `COND(leaf_width)`와 `COND (leaf_open_width)`에는 그 행이 없다 [source: session-formula-library-part1 | as-of: 2026-11-09]
- 그래서 아스트라갈 Pair 도어의 open width는 1~1.5mm 크게 나오지만 `COND(leaf_width)`도 같은 상태라 형제 문서와는 일관된다(의도 여부는 확인 요청) [source: session-formula-library-part1 | as-of: 2026-11-09]
- Mplus Pair C42, M1 C26, FGD/AL/Wood 프레임 등 매칭 행이 없는 조합은 공란이다(의도된 폴백 없음) [source: session-formula-library-part1 | as-of: 2026-11-09]

## open 치수 규칙 (-271)
- Door Leaf open width/height = 해당 leaf 치수 − 271 (`COND (leaf_open_width)`는 `COND(leaf_width)` 9개 속성 행 각각에 `-271`을 붙인 1:1 미러) [source: session-formula-library-part1 | as-of: 2026-11-09]
- Pair 행은 `((width-44*2-6-4)/2)-271`처럼 나누기 먼저, 뺄셈 나중으로 괄호를 친다 [source: session-formula-library-part1 | as-of: 2026-11-09]
- 행 우선순위: 1행 `(open_width > 0)` → `open_width`(손입력 그대로), 2행 `(leaf_width > 0) and ((open_width is None) or (open_width == 0))` → `leaf_width-271`, 그 다음 속성 계산 행 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 3~11행의 `leaf_width` 공란 가드는 2행이 이미 걸러내므로 중복이지만 무해하다 [source: session-formula-library-part1 | as-of: 2026-11-09]
- 기존 `COND (leaf_open_height)`는 door_frame 코드셋 5행이었고 5행이 `leaf_height 공란 and open_height > 0`이라 두 값을 다 입력하면 매칭 행이 없어 값이 비는 구조 버그가 있었다(~2026-11-09) [source: session-formula-library-part1 | as-of: 2026-11-09]
- 제안된 8행 leaf_open_height: 1 `(open_height > 0)`→`open_height`; 2 `(leaf_height > 0)`→`leaf_height-271`; 3 Mplus/ALTO·Full height·C26/C42 → `(ch-ceiling_visible-42-3-under_cut)-271`; 4 Mplus/ALTO·Full height·C32 → `(ch-ceiling_visible-44-3-under_cut)-271`; 5 Mplus/ALTO·glazing류 transom·C26 → `(panel_trh-55-3-under_cut)-271`; 6 M1·Full height·C32·40T/54T → `(ch-ceiling_visible-43-3-under_cut)-271`; 7 M1·Full height·C32·43/44/45T → `(ch-ceiling_visible-44-3-under_cut)-271`; 8 Align·Full height·C32 → `(ch-ceiling_visible-44-3-under_cut)-271` [source: session-formula-library-part1 | as-of: 2026-11-09]
- 5행의 transom 값 목록: "Double glazing transom", "Single glazing transom", "Steel transom", "Flush glazing transom", "Louver transom", "Offset glazing transom", "Open transom", "Wood transom" [source: session-formula-library-part1 | as-of: 2026-11-09]
- 코드셋→속성 매핑: `KR_LEAF_H_42`→3행(42), `LEAF_H_44_C32_OPENH`→4행(44), `LEAF_H_TRH_SGL`→5행(panel_trh); `door_frame in {LEAF_OPEN_GIVEN_P1B}`/`{OPEN_H_GIVEN_P1B}` 게이트는 1·2행으로 대체된다 [source: session-formula-library-part1 | as-of: 2026-11-09]

## 변경 이력 (커밋, 2026-08~11)
- 2026-08-21 `9dc27625`·`e89e3ef4` [[doctype-clestra-sales-order]] Pair Door의 Leaf에 'Eq.W'(equal_leaf_w)를 체크하면 Leaf width = 부모 Door width / 2로 맞추고, 같은 Door·같은 깊이의 Leaf 형제에 함께 적용한다(해제도 전파하되 폭은 그대로 둔다) [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-27 `ad071957` CSO의 Leaf height/width 자동 계산(`calculate_leaf_dimensions`)은 입력이 바뀌었을 때만 돈다(부모 height/width/ch/ph/under_cut/panel_trh/panel_crh 변경, Leaf 신규, 품목·부모 변경, 치수 빈 경우); 그 전에는 저장마다 공식값으로 덮어 손으로 넣은 폭이 사라졌다(~2026-08-27까지) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-09-14 `b063b71c` DG 도어 Leaf 높이 = TRH - 55 - 3 - undercut이라, transom이 달린 Door(Item.transom이 비어 있지도 'Full height'도 아님)는 TRH가 필수가 됐다 — TRH가 비면 음수 높이가 조용히 저장됐다(21063-02 Leaf 높이 -73) [source: repo-git-log-part1 | as-of: 2026-09-14]
- da1b80f3: 통합 Leaf 수식 초안 생성 스크립트(utils/leaf_formula_unified_draft.py)로 라이브에 FL 문서 2개(UNIFIED leaf_height/leaf_width)를 만들었다 — 당시 아무 BOM/SOF도 참조하지 않음 [source: repo-git-log-part2 | as-of: 2026-09-23]
- 8eabbdc0: 통합 초안을 Clestra Korea([[clestra-korea]]) 수식만으로 좁혀 `UNIFIED-KR (leaf_height)` 10행 / `UNIFIED-KR (leaf_width)` 19행, company=Clestra Korea로 만들었다 — Korea가 작성한 Leaf 수식 10종(COND(leaf_height)/COND(leaf_width)/AL40T/AL44T 등) 통합, TC는 대상 아님 [source: repo-git-log-part2 | as-of: 2026-09-23]
- 081fdd82: Leaf 폭 수식(KR AL40T/44T, TC AL40T)은 `astragal == "Y"/"N"`으로 Pair 분기한다 [source: repo-git-log-part2 | as-of: 2026-09-23]
- b153764d: 2단계 오프셋 문서는 2026-11-30부터 `base_formula` + `derived_expression`({BASE}-110 등)으로 베이스 문서 조건행에서 파생 생성된다(29쌍 중 25건 변환, FB-00339) [source: repo-git-log-part2 | as-of: 2026-11-30]

## COND (leaf_open_height) — leaf_glazing 조건 (FB-00341)
- 요청자([[hye-jin-kim]])가 `Item > Leaf Specification > Leaf Glazing` 값을 조건에 넣으려고 3·4번 행을 직접 작성했다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 2026-11-10 현재 4행: R1 `(open_height > 0)`→`open_height`; R2 `(leaf_height > 0) and ((open_height is None) or (open_height == 0))`→`leaf_height-271`; R3 `product_type in ["Mplus (P94+)", "ALTO"] and transom == "Full height" and frame_code in ["C26", "C42"] and ((leaf_height is None) or (leaf_height == 0)) and leaf_glazing in ["All Glazed", "Vision Light"]`→`(ch-ceiling_visible-42-3-under_cut)-271`; R4 같은 조건 + `leaf_glazing == "Half Glazing"`→`(ch-ceiling_visible-42-3-panel_crh)-135.5` [source: session-formula-library-part1 | as-of: 2026-11-10]
- R3은 원래 `leaf_glazing == "All Glazed" or "Vision Light"`라 항상 참이어서 M1(P94)·C32나 Half Glazing도 2674(ch=3000 시험)로 잡혔다(~2026-11-10까지); FL 세션이 `in ["All Glazed", "Vision Light"]`로 고쳤다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- leaf_glazing 공급 전에는 R3이 NameError로 공란이었으나 공급 후엔 그럴듯한 틀린 값이 나오게 되어 즉시 수정했다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 수정 후 검증(ch=2395, cv=0, uc=10, crh=0): All Glazed/Vision Light 2069(R3), Half Glazing 2214.5(R4), Flush Glazing 공란, M1·C32 공란, leaf_glazing 공란 → 공란, open_height 1800 → 1800, leaf_height 2100 → 1829 [source: session-formula-library-part1 | as-of: 2026-11-10]
- Half Glazing 행(R4)은 `-271` 대신 `panel_crh`를 빼고 `-135.5`를 빼는 다른 패턴이며 `under_cut`을 공제하지 않는다; 의도 여부는 요청자 확인 대기였다(~2026-12-04까지, 아래 해결 단계 보충 참조) [source: session-formula-library-part1 | as-of: 2026-11-10]
- PBM-KR-26-157 실제 값(ch 2395, ceiling_visible 10, under_cut 12, panel_crh 0)으로는 R3 `2395-10-42-3-12-271` = 2057, R4 `2395-10-42-3-0-135.5` = 2204.5다; R4가 `(ch-ceiling_visible-42-3-panel_crh-under_cut)-135.5`라면 2192.5가 된다(같은 도어에서 Half Glazing만 under cut 12mm를 빼지 않음) [source: session-formula-library-part1 | as-of: 2026-11-10]
- FL 세션은 처음에 PBM 세션의 2204.5가 under_cut을 뺀 값이라고 잘못 말했다가 정정했다: PBM 식의 `-10`은 ceiling_visible=10이었고, FL 세션의 2214.5는 ceiling_visible=0 시험 입력에서만 맞다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- (해결 단계 보충) 이 R4 의도 질문(under_cut 미공제, -135.5 패턴)에 요청자는 끝내 답하지 않았고, FB-00341은 2026-12-04 사용자 지시로 Resolved로 닫혔다; 요청자가 2026-12-03~04 `leaf_glazing`으로 `A-COND(leaf_open_height)`를 직접 다시 짰고, 사용자가 보인 그 Half Glazing 행 결과식은 `(leaf_height+under_cut)-panel_crh`(오타 `penel_crh` 수정 후)다 — 옛 R4 패턴의 의도는 확인되지 않은 채 대체됐다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 기존 PBM 문서의 저장값은 누군가 Get Sub Assembly Items를 다시 돌릴 때까지 바뀌지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-10]

## 오프셋 문서 복제와 드리프트 (FB-00339)
- leaf 오프셋 문서(`-7`, `-55`, `-80`, `-110`, `-111`, `-121` 등)는 베이스 문서의 조건행을 복제하고 결과식에 오프셋만 붙인다; 계산값이 자식 스코프로 전달되지 않아 복제가 강제된다 [source: session-formula-library-part1 | as-of: 2026-11-19]
- BOM에서 사용 중인 leaf 오프셋 문서는 54건, 조건행 합계 273개다; 베이스가 있는 30쌍 중 24쌍은 순수 오프셋, 6쌍은 이미 어긋났다(드리프트) [source: session-formula-library-part1 | as-of: 2026-11-19]
- `COND(AL44T_INA_leaf_width)-55`(BOM 7곳 사용, ATHMER 하부 씰) 5번 행 결과식이 `((width-44*2-6-4)/2)-7`로 `-55`가 아닌 `-7`이다; 조건은 M1 (P94)/Pair/C32/44T/astragal N/leaf_width 공란이며 이 조합에서 씰이 48mm 길게 나온다 [source: session-formula-library-part1 | as-of: 2026-11-19]
- `COND(AL44T_INA_leaf_width)-55` 전체 5행: 1 `(leaf_width > 0)` → `leaf_width-55`; 2 Mplus/ALTO·Pair·C26/C32·44T·아스트라갈 Y·leaf_width 공란 → `((width-44*2-6-4-3)/2)-55`; 3 같고 아스트라갈 N → `((width-44*2-6-4)/2)-55`; 4 M1 (P94)·Pair·C32·44T·아스트라갈 Y → `((width-44*2-6-4-3)/2)-55`; 5 같고 아스트라갈 N → `((width-44*2-6-4)/2)-7`(결함) [source: session-formula-library-part1 | as-of: 2026-11-19]
- `-55` 5행 수정은 데이터 1행 수정뿐이라 doctype 변경·migrate·restart가 필요 없고 FB-00339 방식 결정과 무관하다고 제안됐다(2026-11-27 사용자 지시로 작성자 확인 메일로 넘김) [source: session-formula-library-part1 | as-of: 2026-11-27]
- 다른 드리프트: `COND(leaf_width)-7` 4번 행에 베이스에 없는 `door_leaf_thk` 필터, `COND(AL40T_INA_leaf_width)-80` 7번 행에 `C26` 잔존 [source: session-formula-library-part1 | as-of: 2026-11-19]
- `leaf_height-121`(General, BOM 1곳: BOM-TC-OPT-017-001의 TC-FGD-VER-COVER2)은 [[taicang-factory]] Leaf가 항상 leaf_height를 가져 정상 동작한다(TC-26-091: 2856/2851/2846 → 2735/2730/2725, TC-26-098: 2416/2443 → 2295/2322) [source: session-formula-library-part1 | as-of: 2026-11-19]
- 제안(결정 대기였다, ~2026-11-27 승인까지): Formula Library에 `base_formula`(Link → Formula Library)와 `derived_expression`(예: `{BASE}-110`, `({BASE}+300)/1000*1.1*qty`) 필드를 추가해 저장 시 베이스 조건행의 결과식을 템플릿에 끼워 `formula`를 생성하고, 베이스 저장 시 파생 문서를 재생성한다; 엔진 수정 없음, 273행 → 54개 한 줄 선언, 코드 ~30줄 + 필드 2개(migrate 필요) [source: session-formula-library-part1 | as-of: 2026-11-19]

## 베이스/오프셋 대조와 파생 변환 (2026-11-27~30)
- 대표 쌍(2026-11-27): `COND(leaf_width)` 10행·BOM 62건(1단계), `COND(leaf_width)-7` 10행·BOM 28건(2단계), `COND(AL40T_INA_leaf_width)` 7행·BOM 68건(1단계), `COND(AL40T_INA_leaf_width)-80` 7행·BOM 5건(2단계) [source: session-formula-library-part1 | as-of: 2026-11-27]
- `leaf_width-7` 같은 한 줄 수식으로 바꿀 수 없는 이유: PBM Leaf 행의 38.4%가 leaf_width 공란이고 엔진이 None→0으로 바꿔 −7을 돌려준다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- 2026-11-27 재확인: 30쌍 중 조건이 실제로 다른 것은 2건(`-7` 4행, `-80` 7행)이고 4건은 괄호 차이뿐인 오탐이었다(`COND(AL40T_leaf_width)-110` 4·10행 등); 결과식 결함은 `-55` 5행 [source: session-formula-library-part1 | as-of: 2026-11-27]
- `COND(leaf_width)-7` 4행은 베이스에 없는 `("40T" … "43T" … "44T" … "45T" … "54T" … "70T" in door_leaf_thk)` 절을 가져, 목록에 없는 두께의 Mplus/ALTO Pair C26/C32는 베이스에선 4행에 걸리지만 오프셋에선 뒤 행/else로 떨어진다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- `COND(AL40T_INA_leaf_width)-80` 7행: 베이스는 Align (P95)·Pair·`frame_code in ["C32"]`·40T·아스트라갈 N인데 오프셋은 `["C26","C32"]`로 C26이 남아 Align+Pair+C26+40T에서 오프셋만 걸린다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- `-55` 문서 사용 BOM Item은 ATHMER 하부 씰 `KR-ATHMERM1B`, `KR-MP-ATHMER`(leaf_width 칸 7건)이다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- 2026-11-27 파생 변환 시 4번째 불일치가 발견됐다: `COND (leaf_open_height)-40`은 구 `door_frame in {CODE_SET}` 방식 5행인데 베이스는 `product_type`/`transom`/`leaf_glazing` 방식 4행이라 파생 복사본이 아니다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- 2026-11-27 조건부 베이스/오프셋 29쌍 중 25건이 `base_formula`로 연결되고 위 4건은 작성자 확인 대기로 보류됐다([[doctype-formula-library]]) [source: session-formula-library-part1 | as-of: 2026-11-27]
- 2026-11-30 `COND(leaf_width)-7`을 `{BASE} - 7`로 연결하는 경우를 임시 복사본으로 720가지 조합 비교한 결과, 4행만 달라지고(두께 10T 또는 공란이면 빈 값 대신 계산값) 나머지는 모두 같았다; 해당 프레임 4개는 PBM에서 쓴 적이 없다 [source: session-formula-library-part1 | as-of: 2026-11-30]
- 기존 문서에 Base Formula를 지정해 저장하면 문서 이름은 그대로라 그 수식을 쓰는 BOM은 고칠 필요가 없다 [source: session-formula-library-part1 | as-of: 2026-11-30]

## 파생 연결 전 보류 문서 (2026-11-30)
- `COND(leaf_width)-7`은 베이스 `COND(leaf_width)`와 4행(두께 목록 40T/43T/44T/45T/54T/70T)만 다르다; 파생으로 바꾸면 결과가 달라지는 것은 두께 10T 또는 공란·leaf_width 공란인 Mplus/ALTO Pair C26/C32 프레임 4개(`KR-AT-P1B-P-C32-10-CL`, `KR-MP-P1B-P-C32-10-CL`, `TC-MP-NO-DOOR-FRAME-P-C26`, `TC-MP-NO-DOOR-FRAME-P-C32`)뿐이고 PBM 사용은 0건이다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 10T를 일부러 뺐는지 [[hye-jin-kim]] 확인 전까지 `COND(leaf_width)-7`은 파생으로 바꾸지 않았다(보드 토픽 58, ~2026-12-01까지) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 보류 문서 `COND(AL44T_INA_leaf_width)-55` 5행, `COND(AL40T_INA_leaf_width)-80` 7행(C26), 옛 방식 표의 `COND (leaf_open_height)-40`에 대해 11-27 [[hye-jin-kim]]에게 메일로 물었고 11-30까지 회신이 없었다(독촉 메일은 승인되지 않음) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 사용자가 11-30 11:22에 `COND(leaf_width)` 1행을 `leaf_width + 0`으로 바꿨다가 11:28에 되돌렸다(SOF 복사본 영향 없음 확인) [source: session-formula-library-part2 | as-of: 2026-11-30]

## A-COND 통합 베이스 (2026-12-01~)
- 2026-12-01 11:32~15:18에 [[hye-jin-kim]]이 `COND(leaf_width)`를 `A-COND(leaf_width)`로 개명하고 10행에서 16행으로 늘렸다; 따로 있던 `COND(AL40T_leaf_width)`, `COND(AL44T_INA_leaf_width)` 등을 모두 이 베이스의 파생으로 연결했다(파생 34개, 당시 베이스와 어긋난 것 0) [source: session-formula-library-part2 | as-of: 2026-12-01]
- 같은 방식으로 `A-COND(leaf_open_width)`, `A-COND(leaf_height)`가 만들어졌고, 개명으로 끊어진 참조는 없었다 [source: session-formula-library-part2 | as-of: 2026-12-01]
- 이 통합으로 `COND(leaf_width)-7`과 `COND(AL44T_INA_leaf_width)-55` 계열 보류 건(토픽 58·18)이 [[hye-jin-kim]]의 직접 연결로 해소되었다 [source: session-formula-library-part2 | as-of: 2026-12-01]
- 2026-12-02 [[hye-jin-kim]]이 `A-COND(ph)`, `COND(ph-70)`도 수정했다 [source: session-formula-library-part2 | as-of: 2026-12-02]
- A-COND 베이스와 파생은 BOM Item의 leaf_width 727행, leaf_height 490행 등에서 쓰여 새로 계산하는 PBM·Sales Order에 바로 반영된다 [source: session-formula-library-part2 | as-of: 2026-12-01]
- 통합 전에는 아스트라갈 Y일 때 AL 40T는 `-2`, AL 44T는 `-3`을 더 빼는 행이 각 수식에 있었다 [source: session-formula-library-part2 | as-of: 2026-12-04]

## A-COND(leaf_width) 아스트라갈 행 순서 문제 (토픽 85)
- 통합 직후 아스트라갈 행(12-01 보고에는 4·5·9·12·16행, 12-04 02:00 UTC 보고에는 4·5·9·12·15·16행)이 같은 조건을 포함하는 일반 행 아래에 있어 일반 행이 먼저 맞아 아스트라갈 차감이 빠졌다(2026-12-01~2026-12-04 02:03 UTC) [source: session-formula-library-part2 | as-of: 2026-12-01]
- 당시 행 예: 3행 Mplus·ALTO, Pair, C26/C32 → `(width-44*2-6-4)/2`; 4행 같고 AL 40T·아스트라갈 Y → `(width-44*2-6-4-2)/2`; 5행 같고 AL 44T·아스트라갈 Y → `(width-44*2-6-4-3)/2` [source: session-formula-library-part2 | as-of: 2026-12-04]
- 폭 2000·Pair·아스트라갈 Y 비교(통합 전 11-27 백업 → 통합 후): Mplus·ALTO C26/C32 40T 950→951, 44T 949.5→951; M1 C32 40T 951→952, 44T 949.5→951 [source: session-formula-library-part2 | as-of: 2026-12-01]
- Align Pair 40T·아스트라갈 N은 빈 값이 나왔다(두께 목록 43T/44T/45T/70T에 40T 없음, 다음 행은 아스트라갈 Y만 맞음); 통합 전에는 951이었다 [source: session-formula-library-part2 | as-of: 2026-12-01]
- 2026-12-04 사용자 지시로 FL 세션이 아스트라갈 행을 짝 일반 행 위로 옮기고(조건·결과 내용 변경 없음) 파생 30개를 함께 갱신했다; 1,296개 조합 비교에서 AL 40T/44T Pair·아스트라갈 Y·Leaf 폭 미입력만 바뀌었다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 수정 후 폭 2000 결과: Mplus·ALTO 40T 950, 44T 949.5; M1 C32 40T 951, 44T 949.5; Align C32 44T 949.5 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04 사용자 지시로 16행 조건을 `("40T" in door_leaf_thk or "43T" in door_leaf_thk or "44T" in door_leaf_thk or "45T" in door_leaf_thk or "70T" in door_leaf_thk)`로 바꿨다(결과 `(width-44*2-6-4)/2` 유지); Align Pair 40T의 빈 값 8개 조합이 951로 나오고 AL 40T·아스트라갈 Y는 14행이 먼저 맞아 950 유지 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04 수정 뒤 `A-COND(leaf_width)` 행 순서: 1, 2, [Mplus·ALTO AL40T 아스트라갈], [AL44T 아스트라갈], Mplus·ALTO Pair 일반, 6, 7, [M1 AL40T 아스트라갈], M1 Pair 40/54T, 10, [M1 AL44T 아스트라갈], M1 Pair 43/44/45T, 13, [Align AL40T 아스트라갈], [Align AL44T 아스트라갈], Align Pair 일반(16행); 이어 두께 or-사슬은 `has_any(door_leaf_thk, ["40T", "43T", "44T", "45T", "70T"])`로 바뀌었다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- Pair의 Leaf B도 아스트라갈 차감을 받는다: PBM은 Door 행 아래 Leaf A·B를 별도 행으로 두고 각 Leaf 행이 자기 Item의 `leaf_thk`, `leaf_material`로 계산하며(`project_billing_master.py` 890~895행), Sales Order Formula도 Leaf 행마다 그 Leaf Item 속성으로 계산한다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- "Leaf B에는 Leaf 속성이 공급되지 않는다"는 Door 행 바로 아래 BOM 품목에만 해당한다(그 품목들은 Leaf A 속성만 본다); Leaf 행에서 계산되는 Leaf 폭 등에는 해당하지 않는다(FL 세션이 앞서 틀리게 설명했다가 바로잡음, 토픽 85 Done) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 예: PBM-KR-26-166의 Leaf A(`KR-MP-ALDGAGDA40T`)와 Leaf B(`KR-MP-ALDGAGDI40T`)는 둘 다 40T·AL로 읽혀 같은 행·같은 값이 나온다(최근 KR PBM에 아스트라갈 Y Pair 도어가 없어 N으로 확인) [source: session-formula-library-part2 | as-of: 2026-12-04]

## A-COND(leaf_open_height) Half Glazing 행 (2026-12-04)
- 2026-12-04 10:37 KST 저장된 `A-COND(leaf_open_height)` 3·5행 결과식에 오타 `penel_crh`가 있었고, 파생 `COND (leaf_open_height)-40`과 `COND((((open_height)+300)/1000)*1.1)*qty`에도 복사됐다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- Half Glazing 행(3·5·7·9·11·13·15행)이 같은 조건의 일반 행 바로 아래 있어 적용되지 않던 행 순서는 10:55 KST에 [[hye-jin-kim]] 계정으로 이미 고쳐졌다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- FL 세션이 사용자 지시로 `penel_crh`→`panel_crh`를 고치고(재정렬 후 베이스 2·4행) 파생 2개를 갱신했다; 144개 조합 비교에서 바뀐 14개는 모두 Half Glazing 도어로, 오류로 비던 값이 정상값이 되었다(수정자 [[clea]]) [source: session-formula-library-part2 | as-of: 2026-12-04]
- Half Glazing 도어에 `panel_crh`가 입력되지 않으면(0) 이 수식도 `leaf_height+under_cut`이 그대로 나온다; PBM-KR-26-157의 Half Glazing 도어는 모두 `panel_crh`가 0이었다 [source: session-formula-library-part2 | as-of: 2026-12-04]

## has_any 변환 (2026-12-04)
- 운영 베이스 5개(`A-COND(leaf_width)`, `A-COND(leaf_height)`, `A-COND(leaf_open_height)`, `A-COND(leaf_open_width)`, `COND(((leaf_height+300)/1000)*1.1)*qty`)의 17개 행을 `has_any`로 바꾸고 파생 41개를 갱신했다; 문서마다 2,880개 조합에서 결과 동일 확인 후 저장 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 쓰이지 않는 3개 문서(`UNIFIED-KR` 2개, `XXXXXXCOND...` 1개)는 변환하지 않았다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- Align Pair C32 행은 두께 조건을 빼도 결과가 같다: 등록된 Align Pair C32 프레임 두께는 `40T, 54T`(6개)와 `70T`(6개) 두 종류뿐이고 12-01 통합 전 원래 행에도 두께 조건이 없었다 [source: session-formula-library-part2 | as-of: 2026-12-04]

## 주의·미결
- 12-01부터 수정 전까지 계산된 PBM·Sales Order의 Leaf 폭은 저절로 바뀌지 않으며, 영향 문서 건수는 세지 않았다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 주의: 나중에 두께가 `54T`뿐인 Align Pair 프레임이 생기면, 두께 목록이 있는 식에서는 빈 값이 나오고 두께 조건을 뺀 식에서는 이 행의 결과가 나와 둘이 달라진다 [source: session-formula-library-part2 | as-of: 2026-12-04]
