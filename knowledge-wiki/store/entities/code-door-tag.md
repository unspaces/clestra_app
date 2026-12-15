---
name: code-door-tag
description: 설계 DWG의 도어타입 텍스트 태그 형식과 그 변화. 도어 블록에 속성이 없어 도어 사양은 이 태그에서만 읽을 수 있고, 2026 형식은 Door Hardware Spec 필드에 거의 그대로 대응
aliases: ["도어 태그", "door tag", "도어타입 텍스트", "DOORTYPE 태그", "-CLESTRA-DOOR(TYPE)"]
metadata:
  type: code_scheme
---
## 형식의 변화
- 2016–2020: 주로 `LH:`(리프 높이), `H:`, 2018년부터 `U.C`를 썼고 도어타입 텍스트가 있는 파일 비율은 36–56%였다. [source: session-drawings-management | as-of: 2026-12-14]
- 2021: `LH`, `H/K`(핸들/키퍼), 비율 33%. [source: session-drawings-management | as-of: 2026-12-14]
- 2022–2025: `H / K / LH / U.C / UW`, 비율 26–42%. [source: session-drawings-management | as-of: 2026-12-14]
- 2025 말–2026 표준: `[D1] / FRAME / LEAF / UW:1050<LH> / UC:12(LH:2633) / K / H / DATE:251218`, 비율 46%. 키로 쓰면 "[GROUP] / FRAME / LEAF / UW<hand> / UC(LH) / K / H / DATE"다. [source: session-drawings-management | as-of: 2026-12-14]

## 최신 형식의 값
- FRAME 값: `C26 FSDU` 894건, `C26N FSDU` 200건, `C32 FSDU`, `C42 FSDU`, `P1 FSDU`. [source: session-drawings-management | as-of: 2026-12-14]
- LEAF 값: `N54T FGD`, `54T N-FGD`, `40T AL.DGAG`, `70T FGD`, `44T AL.AGD`, `83T GOALF`, `45T ASD`. [source: session-drawings-management | as-of: 2026-12-14]
- 같은 값을 `54T N-FGD`와 `N54T FGD`처럼 다르게 쓰므로 정규화 사전이 필요하다. [source: session-drawings-management | as-of: 2026-12-14]

## 규칙
- 태그 유무는 '발송' 파일 여부와 상관없다(발송본도 그 외 파일도 27%). Netflix에서 본 "도어 태그는 최종 송부본에만 있다"는 규칙은 전체로는 맞지 않는다. [source: session-drawings-management | as-of: 2026-12-14]
- 2026년 형식은 [[doctype-door-hardware-spec]] 필드에 거의 그대로 대응하므로, 2026 도어 태그 파서 → Door Hardware Spec이 설계 자동화([[drawing-automation]]) 우선순위 2로 제안됐다. [source: session-drawings-management | as-of: 2026-12-14]

## Netflix Seoul 도면의 예 (eClestra Main 검증)
- 도어 태그 예([[netflix-seoul]]): `[GEN] / FRAME:C26 FSDU / LEAF:N54T FGD / UW:1100 <LH> / UC:12 (LH:2578) / K:PC / H:WC / DATE:260701`; 레이어 `-CLESTRA-DOOR(TYPE)`의 MTEXT로 들어 있다 [source: session-eclestra-main | as-of: 2026-12-14]
- 도어 블록에는 속성(ATTRIB)이 없어서 도어 사양(프레임, 폭, 열림 방향, 힌지·키퍼 위치, 하부 틈, 도어 높이)은 이 태그 글자에서 읽어야 한다 [source: session-eclestra-main | as-of: 2026-12-14]
- Clestra 도면 레이어([[design-drawing-standard]]): -CLESTRA-PARTITION, -CLESTRA-ELEVATION, -CLESTRA-DIM, -CLESTRA-DIM(GLASS 12T), -CLESTRA-DIM(GLASS 10T), -CLESTRA-HATCH(GLASS), -CLESTRA-DOOR(TYPE), -CLESTRA-PC NOTE(A/B/C), -CLESTRA-VIEW, -CLESTRA NOTE (ROUND) [source: session-eclestra-main | as-of: 2026-12-14]
- 블록 예: `[M+ DOOR-S] c26-54T FGD(new)`, `[M+ D.A] C26(WC.A)`, `[M+] KABDV`, `[M+] KT1DV-PC`, `[M+] PC Panel`, `[M+] ABM30-PC-`, `_CL DOOR(1600)`, `_CL_PC240` — 모두 속성 없음([[code-cad-block-name]]) [source: session-eclestra-main | as-of: 2026-12-14]
