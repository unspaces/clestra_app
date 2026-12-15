---
name: quotation-process
description: 견적 업무 흐름. 영업이 CAD 도면을 마크업하고 엑셀 견적서를 만드는 실제 방식과 eClestra Clestra Quotation·Formula Library 계산 경로
aliases: ["견적 프로세스", "견적 흐름", "견적 업무"]
metadata:
  type: process
---
## 실제 견적 작업 방식(Netflix Seoul 사례, 2026-12-14 확인)
- 영업은 인테리어 CAD 도면을 받아 견적 도면을 마크업한다: 제품 모델은 구간마다 `-CLESTRA-GLASS(D)-`/`-SOLID-`/`-GLASS(S)-`/`-BLIND-` 레이어 치수선, 도어·PC·부속은 `-CLESTRA-견적-` 레이어 태그(DOOR, DOOR_P, PC300, KAB, KT1, ABL, ABM), zone은 층별 파일로 나눈다([[drawing-automation]], [[quotation-drawing-rules]]) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 견적서는 엑셀 `Clestra Quotation (<고객>_<YYMMDD>).xlsx`로 작성되고 NAS 견적 폴더에 날짜별 버전(예: 260630, 260710, 261013, 261019, 261021)과 PCS 엑셀, 견적 도면 DWG가 함께 쌓인다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 엑셀 견적의 층별 LM은 손으로 입력하고, 면적 = (LM − 도어·PC 등 폭) × CH를 올림하며, 관리비는 층(zone)별 15%, 조정 할인을 둔다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 견적 LM과 설계팀 LM은 실측 등으로 달라지는 것이 정상이며(사용자 결정), 도면에서 구한 LM은 견적 초안 값으로 쓰고 나중에 실측값으로 바꾼다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 목표: 견적 단계에서 사람이 제품 모델과 설치 구역을 지정하면 LM 자동 산출과 도어·PC 행 자동 기입이 되게 한다([[doctype-clestra-quotation]]) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 프로젝트 번호가 견적 중 바뀔 수 있다: Netflix 본계약 예산서는 02360으로 잡혔다가 02373으로 바뀌었다([[netflix-seoul]]) [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 견적과 Formula Library
- 견적은 Sales Order·PBM처럼 BOM 행의 수식이 아니라, 견적 항목에서 고른 [[doctype-formula-library]] 수식으로 계산한다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 견적 엔진이 계산한 Formula Library 결과(Cost Code별)는 [[doctype-pcs]] 예산 원가로 쓰여, 견적 수식이 바뀌면 승인 전 예산 금액이 다음 업데이트 때 바뀐다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-12-04 추가된 수식 함수 `has_any`는 견적 수식에서는 쓸 수 없고 견적용 빌더에도 나오지 않는다 [source: session-formula-library-part2 | as-of: 2026-12-04]

## 변경 이력
- 2026-10-01 견적 도크타입 6종(Clestra Quotation, Quotation Master, Quotation Value Settings, Estimate Installation Cost, Estimate Glass Costing, Estimate Direct Cost; [[doctype-clestra-quotation]], [[doctype-quotation-master]], [[doctype-quotation-value-settings]], [[doctype-estimate-installation-cost]], [[doctype-estimate-glass-costing]], [[doctype-estimate-direct-cost]])이 Clestra Quotation 모듈로 통일됐다(69508a2f) [source: repo-git-log-part2 | as-of: 2026-10-01]
- 견적 단가 엔진(quotation_engine)은 계산 시점에 유리 단가(Estimate Glass Costing, `fill_glass_costs`), 설치 단가(Estimate Installation Cost, `fill_install_cost`), item_vp([[doctype-vp-management]] → [[doctype-item-price]] 폴백, `fill_item_vp`)를 조회한다(2026-09-29~10-08 도입) [source: repo-git-log-part2 | as-of: 2026-10-08]
- 2026-10-13 견적 입력 방식이 Zone Set 위저드에서 그리드 + `normalize_items` 자동 구조화로 바뀌었고, 견적 행은 ID Code(Quotation Master)로 품목을 고른다 [source: repo-git-log-part2 | as-of: 2026-10-13]
