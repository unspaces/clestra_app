---
name: netflix-seoul
description: 고객 프로젝트 Netflix Seoul(넷플릭스 코리아 센트로폴리스 6-9F 사무실 파티션). 도면 기반 견적·설계·SO 자동화 분석을 실제 파일로 검증한 기준 사례
aliases: ["Netflix Seoul", "넷플릭스 코리아 2025 6-9F", "넷플릭스 센트로폴리스 6-9F", "Netflix Korea", "넷플릭스 코리아", "02373", "02360", "PROJ-1K0-02373-000-001", "PROJ-1K0-02360-000-001"]
metadata:
  type: event
---
## 개요
- [[clestra-korea]]의 국내 프로젝트로, 고객 표기는 02360·02373 모두 "넷플릭스 센트로폴리스 6-9F"이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 최종 견적은 엑셀 `Clestra Quotation (Netflix Korea_261021).xlsx`이고, eClestra [[doctype-clestra-quotation]]에는 Netflix 건이 없다(사용자 확인: "Clestra Quotation 에는 Netflix 건은 없어요") [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 견적 시트 "260710 저철분 (야간) (층별) (양개 제외)"의 견적 번호는 CH-KR-26-0710, 상대는 국보디자인(인테리어)이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 시트 "261021"은 추가 견적(6F ASD 스틸 도어, 7F/9F 양개 도어 W2000)이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 제품은 Mplus 계열 이중유리(KDV) 파티션, 단일/양개 도어, PC(Power Column), KAB·KT1·ABM 마감재, 라운드(R200) 코너이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 02360과 02373의 관계
- 02360은 목업 건(SO-2360-001, 2026-04)과 R200 라운드 1세트 건(SO-2360-002, 2026-05)이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 02373은 2026-07부터의 본물량 계약(1차, 2차, PC 추가, ASD 추가 등, SO-2373-01~06)이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 본계약 예산서는 처음 02360으로 잡혔다가 02373으로 바뀌었고, 261021 견적 파일과 유리발주서 S-165 머리글에는 "Netflix Seoul (2360)"이 남아 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- PROJ-1K0-02360-000-001과 -002는 같은 job이 두 번 등록된 중복 레코드이며, -001에도 DHS 4개와 PBM이 붙어 있다(처음 "SO 없는 빈 중복"이라던 설명은 틀렸음) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- ASD용 DHS가 02360-001에 만들어지고 4분 뒤 02373에 다시 만들어진 기록이 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 결정: PROJ-1K0-02360-000-001과 -002 중복 레코드는 병합하지 않는다(사용자 결정) [source: session-netflix-seoul-check | as-of: 2026-12-14]

## SO 현황
- 02373의 [[doctype-clestra-sales-order]]는 7건(승인 5, 취소 2; 취소분은 각각 -01 개정본으로 대체)이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 1차분 SO-2373-01은 Clestra Sales Order에는 없고 레거시 [[one-clestra]] SO(SOR202607-0040)에만 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- SO의 실제 원천은 설계 DWG가 아니라 설계팀 엑셀 `(선제작)Netflix Seoul.xlsx`의 차수별 시트이며, 1차 시트 수량이 SOR202607-0040과 같다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- Netflix 건에는 [[doctype-design-request]]가 0건이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 설계팀 엑셀 시트 "선제작1차-R2최종"의 Job ID는 1K0-02373-000-001-00이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 설계 파일과 정본 불일치
- CH: 도면 메모와 SO 요청서는 2650, 설계팀 엑셀과 실제 발주는 2645이다(PH 2620) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 양개 2000 도어 힌지: 도면 태그는 H:PC, 설계팀 엑셀과 SO는 H:WC로 엇갈린다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- DHS `-GEN-2000-01`은 만들어 놓고 SO에서 쓰지 않았다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 결정 보류: 양개 2000 힌지 정본과 미사용 DHS `-GEN-2000-01` 처리는 실무자 확인 후 정하며 그때까지 바꾸지 않는다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 층별 LM은 견적(6F 51.863m)과 설계팀 엑셀(6F 57.1m)이 다르며, 사용자는 실측 등으로 생기는 정상 차이라고 정했다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## NAS 폴더와 업무 순서
- 견적 폴더(영업_견적/나/넷플릭스 코리아/2025 6-9F)에는 견적서 5개(260630, 260710, 261013, 261019, 261021), PCS 엑셀 2개(02360, 02373), PL-06~09 DWG, 하위 폴더 `지남`이 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 설계 폴더는 `작업`, `접수`, `현장사진(목업)` 세 하위 폴더로 되어 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `접수/`의 날짜(사유) 폴더가 변경 이력이다: 260407(목업), 260511, 260528(평입면변경), 260615(평면변경), 260624(최종평면), 260629(6F변경), 260701(SO요청서), 260702(최종평입면), 260720(1차실측), 260727(최종도면,PC타공), 260819(양개도어변경), 260827(2차실측), 260923(3차실측), 261008(6F솔리드도어추가), 261012(6F인액티브문짝, 8층유리변경접수), 261022(6F그린룸EL560), 261125(8F,6F 변경 최종현장사진) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `작업/최종/이전`에는 층마다 10~17개 개정본이 있고, 레이어는 제품 블록 → SCOPE 선 → 도어 태그·PC 타공 메모 순으로 추가된다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `작업/최종/문서/`에는 S-xxx 유리발주 DWG, (선제작-N차) PDF, (선제작)·(유리발주서) 엑셀, (빌링) PDF가 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 업무 순서: 설계 작업 요청서와 인테리어 CAD 접수 → 영업이 견적 도면 마크업, 그 위에 디자인팀 1차 평·입면 → 인테리어 변경 여러 차례 → 최종 평·입면 후 SO 요청(260701) → 3차례 실측, PC 타공 위치, 도어 변경마다 도면 개정 → 최종 "발송" 도면 발행 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 수량 대조
- 6~9F 합계로 단일 도어 101, KT1 90, ABM 3, 라운드 24가 견적과 도면에서 일치했고, PC(93/90)와 KAB(99/97)는 2~3개 차이가 났다(서버 세션 보고) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 6F와 8F는 도어, KAB, KT1, ABM, PC 수가 최종 견적과 같았다(직접 확인) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 영업 견적 마크업 도면(A1001~A1004, 251202)의 치수 합과 태그 수만으로 251202 견적 스프레드시트의 층별 LM 53.745 / 37.747 / 98.734 / 95.74와 도어·PC·라운드 수가 전 층에서 정확히 재현됐다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 6F 도면 GLASS 12T 치수의 13개 폭 그룹이 유리발주서와 정확히 일치했다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
