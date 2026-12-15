---
name: code-cad-block-name
description: 디자인팀 DWG 블록 이름 문법([계열]+코드+인필+변형)과 제품 세대별 계보. 블록 이름을 eClestra Item에 잇는 사전(설계 자동화 우선순위 1)의 근거
aliases: ["블록 이름 문법", "block naming grammar", "제품 블록", "[M+] 블록", "CAD 블록 이름", "블록 이름", "DWG 블록 이름", "TOOL Palettes"]
metadata:
  type: code_scheme
---
## 문법
- 블록 이름은 `[계열]` + 코드 + 인필 + 변형으로 시기마다 일정하다. [source: session-drawings-management | as-of: 2026-12-14]
- 계열: `[M+]`, `[M1]`, `[P81]`, `[LOFT]`, `[BTJ6]`, `[WC12]`/WC. [source: session-drawings-management | as-of: 2026-12-14]
- 코드: KAB, KT1, T2/T3(F/M), KME, WC, ABL/ABM, PC. [source: session-drawings-management | as-of: 2026-12-14]
- 인필: DV, SVo/SVc, J6. [source: session-drawings-management | as-of: 2026-12-14]
- 변형: -PC, -3M, OV-79, (Gumi)/(KR). [source: session-drawings-management | as-of: 2026-12-14]
- 도어 조립 블록은 `[M+ D.A] C26(...)` / `C32(...)` 형식이고 괄호 안은 인필 종류(KDV, WC.A, J6, SVo, SVc, PC)다. 도어 블록은 `[M+ DOOR-S]` 1000×975, `[M+ DOOR-P]` 1800×920이다. [source: session-drawings-management | as-of: 2026-12-14]
- 블록은 실치수 단면이다: Mplus 벽 83mm, M1 89mm. [source: session-drawings-management | as-of: 2026-12-14]
- 블록 이름의 원본은 [[synology-nas]] `디자인팀 자료/TOOL Palettes`의 팔레트이고, 팔레트가 어휘를 정의한다([[role-kr-design-team]]). [source: session-drawings-management | as-of: 2026-12-14]

## 계보 (블록 이름 = 제품 세대)
- 2011–13: 괄호 이름, P85A, P61 (`(KLP34 for KAB)`, `(PTT2J6J6)`, `(KT1SVo)`, `AL.R 2WAY`, `FGAG`). [source: session-drawings-management | as-of: 2026-12-14]
- 2013: 대형 CLAD 현장 (`(12) STD PAN`, `(12) 2W(44+44) POST`). [source: session-drawings-management | as-of: 2026-12-14]
- 2014–16: `[P81]`, BTJ6, SGP (`[P81] S-KABJ6`, `MONTANT-P85`, `SGP PANEL`, `[P81 D.A] P1(J6)`). [source: session-drawings-management | as-of: 2026-12-14]
- 2016–19: `[M1]`(벽 두께 89) (`[M1] C32 Frame`, `[M1] DOOR J6`, `[M1] KDV`, `[M1 D.A] C32(KDV)`). [source: session-drawings-management | as-of: 2026-12-14]
- 2020: 과도기 (`[P81] KT1DV`, `M82-KT1(BTJ6)`, `CLESTRA FORM(2020)`). [source: session-drawings-management | as-of: 2026-12-14]
- 2021~: `[M+]`(벽 두께 83) (`[M+] KABDV`, `[M+] WC-A(KLP24)`, `[M+ D.A] C26(WC.A)`, `Mplus Door Seal`). [source: session-drawings-management | as-of: 2026-12-14]
- 도어 조립 블록 변화: `[P81 D.A] P1(…)` → `[M1 D.A] C32(…)` → `[M+ D.A] C26(…)`. [source: session-drawings-management | as-of: 2026-12-14]
- `[M+]` 사용 파일은 2021년 14%에서 2025년 31%로 늘었고, `[M1]`은 2018년 23%에서 2025년 3%로 줄었다. [source: session-drawings-management | as-of: 2026-12-14]
- 중간 분석(2021–2026 범위)에서는 2021년 M1이 주력이고 2022년부터 M+로 보였다(전수 분석의 "2021~ `[M+]`"보다 좁은 범위의 중간 결과). [source: session-drawings-management | as-of: 2026-12-14]

## 라이브러리 범위
- 라이브러리 블록 정의는 6,777개이고, 가장 많이 쓴 블록 400개 중 346개(87%)가 라이브러리에 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 중간 집계(2021–2026 도면 기준)에서는 많이 쓴 400개 중 323개가 라이브러리에 있었다. [source: session-drawings-management | as-of: 2026-12-14]
- 라이브러리에 없는 것은 현장에서 만든 블록이다: `CL-AS(858)`, `CL-DOOR(1050)`, `[M+] 1WB Panel(975)` 같은 화이트보드 패널, `BTJ6 DOOR TYPE`, 2013 CLAD 계열. [source: session-drawings-management | as-of: 2026-12-14]

## 설계 자동화에서의 쓰임
- 문법이 일정하므로 블록 이름을 [[eclestra]] [[doctype-item]]으로 연결하는 사전을 만들 수 있다(설계 자동화 우선순위 1, [[drawing-automation]]; 도어 사양은 [[code-door-tag]] 참고). [source: session-drawings-management | as-of: 2026-12-14]
