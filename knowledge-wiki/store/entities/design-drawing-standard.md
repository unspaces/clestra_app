---
name: design-drawing-standard
description: 한국 디자인팀 설계 DWG의 실제 작도 표준(레이어·도곽·파일 이름·PC 위치·모듈·유리 공제). 2011–2026 DWG 전수 분석으로 찾은 설계 자동화 기본값
aliases: ["설계 도면 규칙", "도면 작성 규칙", "디자인 규칙", "레이어 표준", "설계 레이어 표준", "CAD layer standard", "도곽", "CLESTRA FORM"]
metadata:
  type: process
---
## 분석 범위
- 2026-12-14 [[clestra-server]] 야간 작업으로 DWG 15,168개를 읽었다: 설계 2011–2026 11,173개, 견적 폴더 1,323개, SO Scan([[doctype-so-scan]]) 136개, 블록 라이브러리 2,536개. 선제작요청서([[preproduction-request]])·유리발주서 엑셀도 읽었다. [source: session-drawings-management | as-of: 2026-12-14]
- 2015년 이전 도면은 레이어 체계가 없고 블록 이름도 다른 세대(P61, P85, P81)라 규칙 학습에서는 참고용으로만 본다. [source: session-drawings-management | as-of: 2026-12-14]

## 레이어 표준의 변화
- 2011–12: `CLESTRA`, `clestra-2/7/9`처럼 레이어를 색 번호로만 나눴고 의미 있는 레이어가 없었다. [source: session-drawings-management | as-of: 2026-12-14]
- 2013–15: `CLESTRA-DIM-CEN`, `DIM-GLASS`, `VIEW(BTJ6)` 등 치수 종류별 레이어가 시작됐고, 2015년에 `DOORTYPE`·`FORM`이 등장했다. [source: session-drawings-management | as-of: 2026-12-14]
- 2016–19: `CLESTRA-DIM(CEN)/(GLASS)/(EL)`, `DOORTYPE`, `ELEVATION`, `POINT`처럼 괄호 표기가 표준이었고 도어타입 레이어 사용률은 47–55%였다. [source: session-drawings-management | as-of: 2026-12-14]
- 2019–20: `-CLESTRA-PARTITION`처럼 앞에 `-`를 붙이기 시작했다(2019년 26%, 2020년 31%). [source: session-drawings-management | as-of: 2026-12-14]
- 2021: `-CLESTRA-DIM(PANEL)`, `HATCH(GLASS)`, `DOOR TYPE`; 앞 `-` 표기가 64%로 표준이 됐다. [source: session-drawings-management | as-of: 2026-12-14]
- 2022~: 도어 레이어 이름이 `-CLESTRA-DOOR(TYPE)`로 확정됐다. [source: session-drawings-management | as-of: 2026-12-14]
- 2023~: 유리 두께별 치수 레이어 `DIM(GLASS 12T)` / `(GLASS 10T)`와 `-CLESTRA-DATA`(사용률 23→35%)가 생겼다. [source: session-drawings-management | as-of: 2026-12-14]
- 2025–26: `-CLESTRA-CENTER`, `SCOPE`가 생겼지만 SCOPE는 2025년 4파일, 2026년 54파일뿐이다. [source: session-drawings-management | as-of: 2026-12-14]
- 견적(2023-03~)은 `-CLESTRA-견적-`, `GLASS(D)-`, `SOLID-`, `BLIND-`, `NOTE(신규)`의 영업 전용 체계로 설계 레이어와 따로 간다([[quotation-drawing-rules]]). [source: session-drawings-management | as-of: 2026-12-14]
- 자동화하려면 레이어 이름 정규화(앞 `-`, 괄호·대시 차이, 띄어쓰기 제거 후 의미별 사전)가 필요하며, 그러면 2016년 이후 도면은 거의 같은 구조로 읽힌다. 2015년 이전 도면은 레이어로 구분이 안 돼 블록으로 판정해야 한다. [source: session-drawings-management | as-of: 2026-12-14]

## PC 패널 위치
- PC는 도어 옆에 붙고, PC와 가장 가까운 도어까지 거리는 "도어 UW + 블록 기준점 차이 상수"로 정해진다. [source: session-drawings-management | as-of: 2026-12-14]
- M1 시대(2015–20) 최빈 거리는 1185 / 1210 / 1085 / 1010(`[M1] DOOR J6` 기준점 + UW)이다. [source: session-drawings-management | as-of: 2026-12-14]
- M+(2021–25) 최빈 거리는 970 / 1270(1000·1300 − 30), 1030 / 1330으로 도어 폭 ± 30이다. [source: session-drawings-management | as-of: 2026-12-14]
- M+(2026) 최빈 거리는 1370 / 1070(1300·1000 + 70)으로 Netflix([[netflix-seoul]])의 1085/1385와 같은 계열이다. [source: session-drawings-management | as-of: 2026-12-14]
- `[M+ D.A] C26(PC)`처럼 PC가 도어 블록 안에 있는 일체형은 거리 40 / 80이다. [source: session-drawings-management | as-of: 2026-12-14]
- PC 전용 블록 변형이 따로 있다: `[M+] KT1DV-PC`, `[M+] PC Panel-J6`, `[Cover for PC-Door]`. [source: session-drawings-management | as-of: 2026-12-14]

## 모듈 치수 (선제작요청서 UW 빈도순)
- KLP / KLS / KDV: 3250(재고 길이; 2,159건 / 842건 / 582건), 3000. [source: session-drawings-management | as-of: 2026-12-14]
- AS(CUT): 1000, 1200. 화이트보드 1면W: 975. PC: 200, 300, 250, 260, 330. [source: session-drawings-management | as-of: 2026-12-14]
- SDU / P1 SDU / FSDU: 1000 / 1050 / 1000. PDU: 1800, 1500, 2000. ABL Top Channel: 3000. [source: session-drawings-management | as-of: 2026-12-14]
- 블록은 실치수 단면이다: Mplus 벽 두께 83mm, M1 89mm. 도어 블록 `[M+ DOOR-S]`는 1000×975, `[M+ DOOR-P]`는 1800×920이다. [source: session-drawings-management | as-of: 2026-12-14]

## 유리 치수 공제
- 유리 높이는 CH − 30mm가 가장 많고(55건), 그다음 40, 35, 46, 25, 50 순이다. 실제 범위는 CH − 20 ~ 50이다. [source: session-drawings-management | as-of: 2026-12-14]
- 권고: 기본값을 CH − 30으로 두고 프로젝트별로 바꿀 수 있게 한다. [source: session-drawings-management | as-of: 2026-12-14]

## 도곽과 파일 이름
- 도곽 블록은 `STD FORM`(2018–19) → `CLESTRA FORM(2020)`(2020~) → `CLESTRA FORM(A3)/(A4)`, `DETAIL FORM(가로/세로)`(2024~)로 바뀌었다. [source: session-drawings-management | as-of: 2026-12-14]
- FORM 레이어 사용률은 2015년 16%에서 2024–26년 51–54%로 올랐다. [source: session-drawings-management | as-of: 2026-12-14]
- `CLESTRA FORM(2020)`은 `-CLESTRA-FORM` 레이어에 있고, 텍스트 순서는 제목, 현장명, 축척, TYPE:, CH:, 도면번호, rev, 날짜다. [source: session-drawings-management | as-of: 2026-12-14]
- 파일 이름은 `PL-NN(YYMMDD)`가 3,002개로 대부분이고, 그 외 `EL-`(입면), `DE-`(상세), `S-`(문서 폴더의 단품·유리 도면)가 있다. 날짜는 대개 파일 이름에만 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 도곽에서 현장명이 나오는 파일은 58%이고, 그중 eClestra [[doctype-project]]와 이름이 맞는 것은 34%다. [[code-job-id]]는 도곽에 없다. [source: session-drawings-management | as-of: 2026-12-14]
- 프로젝트를 확실히 연결하려면 `CLESTRA FORM`에 Job ID 속성을 하나 추가하는 게 가장 간단하다는 제안이 나왔고, 디자인팀([[role-kr-design-team]]) 결정이 필요하다. [source: session-drawings-management | as-of: 2026-12-14]

## 설계 산출 엑셀
- 선제작요청서 xlsx 머리글은 TYPE / PART / NAME / CH / PH / UW / TOTAL / LM / Remark다. [source: session-drawings-management | as-of: 2026-12-14]
- 유리발주서 xlsx 머리글은 Zone / Glass(t) / 가로(w) / 세로(h) / Q'ty다. [source: session-drawings-management | as-of: 2026-12-14]

## 설계 자동화에 반영할 것 (우선순위순, 2026-12-14 제안)
- 1) 블록 이름 → Item 사전([[code-cad-block-name]], [[drawing-automation]]): 문법이 일정하고 라이브러리가 87%를 덮으니 M+·M1 계열부터 시작. [source: session-drawings-management | as-of: 2026-12-14]
- 2) 2026 도어 태그 파서 → [[doctype-door-hardware-spec]]: FRAME, LEAF, UW<hand>, UC(LH), K, H를 바로 매핑하고 값 표기만 정규화([[code-door-tag]]). [source: session-drawings-management | as-of: 2026-12-14]
- 3) 레이어 정규화 사전: 2016년 이후 도면을 하나의 구조로 읽기 위함. [source: session-drawings-management | as-of: 2026-12-14]
- 4) 설계 기본값: 유리 H = CH − 30(프로젝트별 변경 가능), 프로파일 재고 길이 3250, PC = 도어 UW 옆, 모듈 AS 1000/1200, 화이트보드 975. [source: session-drawings-management | as-of: 2026-12-14]
- 5) 도곽에 Job ID 속성 추가(디자인팀 결정 필요). [source: session-drawings-management | as-of: 2026-12-14]
