---
name: netflix-seoul
description: 고객 프로젝트 Netflix Seoul(넷플릭스 코리아 센트로폴리스 6-9F 사무실 파티션, job 02360·02373). 도면 기반 견적·설계·SO 자동화 분석을 실제 파일로 검증한 기준 사례
aliases: ["Netflix Seoul", "넷플릭스 코리아 2025 6-9F", "넷플릭스 센트로폴리스 6-9F", "Netflix Korea", "넷플릭스 코리아", "02373", "02360", "PROJ-1K0-02373-000-001", "PROJ-1K0-02360-000-001", "PROJ-1K0-02360-000-002", "KR-NETFLIX SEOUL", "KR-NETFLIX KOREA"]
metadata:
  type: event
---
## Current picture
- [[clestra-korea]] 국내 프로젝트(고객 표기 "넷플릭스 센트로폴리스 6-9F")로, Mplus 이중유리(KDV) 파티션·단일/양개 도어·PC·KAB·KT1·ABM·라운드(R200) 제품이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 02360은 목업(SO-2360-001)과 R200 라운드 1세트(SO-2360-002), 02373은 2026-07부터의 본물량 계약(SO-2373-01~06)이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 결정(2026-12-14): PROJ-1K0-02360-000-001과 -002 중복 레코드는 병합하지 않는다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 최종 견적은 엑셀 `Clestra Quotation (Netflix Korea_261021).xlsx`이고 eClestra Clestra Quotation에는 Netflix 건이 없다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 최종 견적 기준 시트는 "260710 저철분 (야간) (층별) (양개 제외)"(G-TOTAL 587,000,000원)와 추가분 "261021"로 보이며 영업 확인이 필요하다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- SO: 02373 Clestra Sales Order 7건(승인 5, 취소 2)이고, 1차분 SO-2373-01은 One Clestra SO(SOR202607-0040)에만 있으며 Design Request는 0건이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- SO의 실제 원천은 설계팀 엑셀 `(선제작)Netflix Seoul.xlsx` 차수별 시트이고, SO의 Zone은 층이 아니라 발주 차수다 [source: session-eclestra-main | as-of: 2026-12-14]
- 수량 대조: 도어 수는 네 층 모두 견적과 도면이 같고(합계 101), 6F·8F는 도어·KAB·KT1·ABM·PC 수가 최종 견적과 같았다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- CONFLICT: KAB·PC 합계는 서버 세션 보고(PC 93/90, KAB 99/97)와 분석 문서 층별 대조표(PC 전 층 일치, KAB는 9F만 32/31)가 다르다; PC 8F는 `_CL PC` 블록까지 세면 33/33이다 [source: session-netflix-seoul-check | as-of: 2026-12-14] [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 정본 불일치: CH는 도면 메모·SO 요청서 2650, 설계팀 엑셀·실제 발주 2645(PH 2620)이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 결정 보류: 양개 2000 도어 힌지(도면 H:PC 대 설계팀 엑셀·SO H:WC)와 미사용 DHS `-GEN-2000-01`은 실무자 확인 뒤 정하며 그때까지 바꾸지 않는다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 층별 LM은 견적(6F 51.863m)과 설계팀 엑셀(6F 57.1m)이 다르며, 사용자는 실측 등으로 생기는 정상 차이라고 정했다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 자동화 권고: 1순위는 설계팀 엑셀을 SO로 가져오기, 새 후보는 도면 유리 치수로 유리발주서 만들기다([[artifact-drawing-automation-analysis]]) [source: session-eclestra-main | as-of: 2026-12-14]
- 다른 절: 개요, 02360과 02373의 관계, SO 현황, NAS 폴더와 업무 순서, 수량 대조, 분석 문서의 대조표, eClestra Main 서버 검증, 정본 불일치·미결 [source: session-netflix-seoul-check | as-of: 2026-12-14]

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
- PROJ-1K0-02360-000-001과 -002는 같은 job이 두 번 등록된 중복 레코드이며, -001에도 DHS([[doctype-door-hardware-spec]]) 4개와 PBM([[doctype-project-billing-master]])이 붙어 있다(처음 "SO 없는 빈 중복"이라던 설명은 틀렸음) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- ASD용 DHS가 02360-001에 만들어지고 4분 뒤 02373에 다시 만들어진 기록이 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 결정: PROJ-1K0-02360-000-001과 -002 중복 레코드는 병합하지 않는다(사용자 결정) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 분석 문서 초안은 02373 = "KR-NETFLIX SEOUL", 같은 현장의 PROJ-1K0-02360-000-002 = "KR-NETFLIX KOREA"로 적고 견적용·계약용 구분인지 확인이 필요하다고 했다(~2026-12-14 개정에서 "02360 = 목업·R200, 02373 = 본물량 계약"으로 대체)([[artifact-drawing-automation-analysis]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## SO 현황
- 02373의 [[doctype-clestra-sales-order]]는 7건(승인 5, 취소 2; 취소분은 각각 -01 개정본으로 대체)이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 1차분 SO-2373-01은 Clestra Sales Order에는 없고 레거시 [[one-clestra]] SO(SOR202607-0040, [[doctype-one-clestra-so]])에만 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- SO의 실제 원천은 설계 DWG가 아니라 설계팀 엑셀 `(선제작)Netflix Seoul.xlsx`의 차수별 시트이며, 1차 시트 수량이 SOR202607-0040과 같다 [source: session-netflix-seoul-check | as-of: 2026-12-14] [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- Netflix 건에는 [[doctype-design-request]]가 0건이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 설계팀 엑셀 시트 "선제작1차-R2최종"의 Job ID는 1K0-02373-000-001-00이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## NAS 폴더와 업무 순서
- 견적 폴더(영업_견적/나/넷플릭스 코리아/2025 6-9F)에는 견적서 5개(260630, 260710, 261013, 261019, 261021), PCS 엑셀 2개(02360, 02373), PL-06~09 DWG, 하위 폴더 `지남`이 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 설계 폴더는 `작업`, `접수`, `현장사진(목업)` 세 하위 폴더로 되어 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `접수/`의 날짜(사유) 폴더가 변경 이력이다: 260407(목업), 260511, 260528(평입면변경), 260615(평면변경), 260624(최종평면), 260629(6F변경), 260701(SO요청서), 260702(최종평입면), 260720(1차실측), 260727(최종도면,PC타공), 260819(양개도어변경), 260827(2차실측), 260923(3차실측), 261008(6F솔리드도어추가), 261012(6F인액티브문짝, 8층유리변경접수), 261022(6F그린룸EL560), 261125(8F,6F 변경 최종현장사진) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `작업/최종/이전`에는 층마다 10~17개 개정본이 있고, 레이어는 제품 블록 → SCOPE 선 → 도어 태그·PC 타공 메모 순으로 추가된다([[code-cad-block-name]], [[code-door-tag]]) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `작업/최종/문서/`에는 S-xxx 유리발주 DWG, (선제작-N차) PDF, (선제작)·(유리발주서) 엑셀, (빌링) PDF가 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 업무 순서: 설계 작업 요청서와 인테리어 CAD 접수 → 영업이 견적 도면 마크업, 그 위에 디자인팀([[role-kr-design-team]]) 1차 평·입면 → 인테리어 변경 여러 차례 → 최종 평·입면 후 SO 요청(260701) → 3차례 실측, PC 타공 위치, 도어 변경마다 도면 개정 → 최종 "발송" 도면 발행 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 견적 폴더의 DWG는 PL-06(260629), PL-07·08·09(260624)이고, 영업 견적 마크업 도면 A1001~A1004(251202)는 하위 폴더 `지남`에 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `작업/최종`의 최종본은 PL-06(261022), PL-07(260922), PL-08(261125), PL-09(260922)이고 `@XREF`, `문서`, `이전`, `Pair door`, `DE-Mplus`, `XREF_L6-9 PLAN` 등이 함께 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `작업/이전`에는 PL 버전 25.07.31, 251016, 251113, 251202, 251226, 260211이 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 수량 대조
- CONFLICT: 6~9F 합계로 단일 도어 101, KT1 90, ABM 3, 라운드 24가 견적과 도면에서 일치했고, PC(93/90)와 KAB(99/97)는 2~3개 차이가 났다(서버 세션 보고) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 6F와 8F는 도어, KAB, KT1, ABM, PC 수가 최종 견적과 같았다(직접 확인) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 영업 견적 마크업 도면(A1001~A1004, 251202)의 치수 합과 태그 수만으로 251202 견적 스프레드시트의 층별 LM 53.745 / 37.747 / 98.734 / 95.74와 도어·PC·라운드 수가 전 층에서 정확히 재현됐다([[quotation-drawing-rules]]) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 6F 도면 GLASS 12T 치수의 13개 폭 그룹이 유리발주서와 정확히 일치했다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- PL-08(260624) 견적본은 평면이 두 벌이고 그중 한 벌이 견적과 정확히 같다(도어 33, KAB 35, KT1 31, ABM 2, PC 31+2=33); 이 견적본에는 도어 태그가 없다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- PL-06(261022)-발송R은 설계팀 엑셀 6F와 같다: GEN 18, GEN-1600 3, KAB 18, KT1 14, ABM 1, PC 14+1 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 설계팀 엑셀 "2차" 시트에는 [GEN-1600] 3개(6F)와 [GEN-2000] 3개(7F/8F/9F)가 K:WC H:WC로 적혀 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- PC 합계는 서버 세션이 8F를 33/31로 보고했으나, `_CL PC` 블록까지 세면 33/33이라 이 세션은 33/33을 썼다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 분석 문서의 대조표 ([[artifact-drawing-automation-analysis]])
- 최종 견적 기준 시트는 261021 파일 "260710 저철분 (야간) (층별) (양개 제외)"(G-TOTAL 587,000,000원)와 추가분 "261021" 시트로 보이며 영업 확인이 필요하다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- CONFLICT: 최종 견적/도면 층별 대조: 단일 도어 6F 18/18, 7F 16/16, 8F 33/33, 9F 34/34; KAB 18/18, 14/14, 35/35, 32/31; KT1 14/14, 14/14, 31/31, 31/31; ABM 1/1, 0/0, 2/2, 0/0; PC 15/15, 14/14, 33/33, 31/31(6F는 PL-06(261022), 8F는 PL-08(260624) 직접 집계, 7F·9F는 서버 세션 집계). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 층별 LM(견적/설계팀 엑셀, m): 6F 51.863/57.1, 7F 38.036/38.04, 8F 92.713/94.74, 9F 90.57/90.6. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 260727 도면 SCOPE 길이 합: 6F 56.54, 7F 38.41, 8F 94.74, 9F 90.92(6·7·9F는 평면 2벌이라 반으로 나눈 값). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 251202 견적 표기 도면 태그 수: 6F DOOR 17·PC300 17·ROUND 9, 7F 14+양개 1·14·5, 8F 32+양개 1·32·8, 9F 33+양개 1·31·8. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 업무 연표 시작: 2025-07-31 설계 작업 요청서(영업 → 디자인팀, 8-9F 선작업; 제품 Mplus, CH, 프레임·문짝·하드웨어, 유리), 2025-10-16 인테리어 CAD 수령·디자인팀 1차 평입면, 2025-12-02 영업 견적 표기·견적 엑셀. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 작업/최종/이전 개정 차수: PL-06 17, PL-07 11, PL-08 17, PL-09 10. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 유리발주서 S-165·S-196·S-226의 6F 행 합계가 최종 PL-06 GLASS 12T 치수 폭(594, 794, 832, 842, 898, 931, 965, 1075 등)·개수와 맞고 높이는 PH 2620이다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## eClestra Main 서버 검증 (2026-12-14)
- 2026-12-14 Netflix 검증 세션([[session-netflix-seoul-check]], 사용자 MacBook)이 [[seyong]] 요청으로 도면·견적·SO 검증을 서버 쪽 [[session-eclestra-main]]에 넘겼고, Main이 NAS 읽기 전용 계정으로 서버에서 검증을 끝낸 뒤 받은 NAS 파일을 지웠다 [source: session-eclestra-main | as-of: 2026-12-14]
- NAS 위치: `Clestra Korea/SO Scan/디자인팀 자료/01. SO Scan` 아래 국내 SO 폴더 Netflix Seoul (2360), Netflix Seoul-M_up (2360), Netflix Seoul-본물량(2373), Netflix(2008)와 BQ 파일, 유리발주서(S-xxx); 같은 파일이 eClestra [[doctype-so-scan]]에도 Project별로 연결돼 있다 [source: session-eclestra-main | as-of: 2026-12-14]
- 도면 도어 수는 견적과 네 개 층 모두 같았고(합계 101), 도면 유리 길이 합은 견적 벽 길이(LM) 대비 -0.6~-0.9% 차이로 자동 견적이 가능한 수준이었다 [source: session-eclestra-main | as-of: 2026-12-14]
- 분석 문서 가정 중 틀린 것: 파티션 선 길이 합은 벽 길이가 아니다(7층 선 길이 합 122m, 실제 벽 길이 38m); 도어 블록에는 속성이 없고 도어 옆 타입 글자에 프레임·폭·열림 방향·힌지·키퍼 위치·하부 틈·도어 높이가 들어 있다 [source: session-eclestra-main | as-of: 2026-12-14]
- SO의 Zone은 층이나 방이 아니라 발주 차수(선제작 1차, 2차 같은 묶음)다 [source: session-eclestra-main | as-of: 2026-12-14]
- 큰 DWG 18개는 서버 변환기([[libredwg]] 0.13.4)가 모두 실패했고 `dwgread -O JSON` 방식은 새 설치 없이 읽혔다 [source: session-eclestra-main | as-of: 2026-12-14]
- 가장 빠른 자동화로 설계팀 엑셀 `(선제작)Netflix Seoul.xlsx`를 SO로 가져오는 것을 1순위로 권했고, 도면 유리 치수가 6층 유리발주서와 폭·수량까지 100% 같아 유리발주서를 도면에서 바로 만드는 것을 새 자동화 후보로 제시했다 [source: session-eclestra-main | as-of: 2026-12-14]
- Claude Doc "eClestra 도면 기반 견적·설계·SO 자동화 분석"은 고치지 않았고 수정할 곳 12개를 근거와 함께 보고서 5번에 적어 반영 여부를 세용님께 맡겼다 [source: session-eclestra-main | as-of: 2026-12-14]
- Netflix 세션에 넘긴 eClestra 데이터 묶음: Project 3건, 02373 Sales Order 7건(Finished Items 포함), 옛 One Clestra SO 4건, SO Scan 기록(JSON 29KB, 계정 정보 제외) [source: session-eclestra-main | as-of: 2026-12-14]

## 정본 불일치·미결
- CH: 도면 메모와 SO 요청서는 2650, 설계팀 엑셀과 실제 발주는 2645이다(PH 2620) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 양개 2000 도어 힌지: 도면 태그는 H:PC, 설계팀 엑셀과 SO는 H:WC로 엇갈린다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- DHS `-GEN-2000-01`은 만들어 놓고 SO에서 쓰지 않았다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 결정 보류: 양개 2000 힌지 정본과 미사용 DHS `-GEN-2000-01` 처리는 실무자 확인 후 정하며 그때까지 바꾸지 않는다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 층별 LM은 견적(6F 51.863m)과 설계팀 엑셀(6F 57.1m)이 다르며, 사용자는 실측 등으로 생기는 정상 차이라고 정했다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
