---
name: quotation-drawing-rules
description: 영업이 견적 때 DWG에 품목·수량을 표시하는 작도 규칙(-CLESTRA-견적- 레이어 체계, 2023-03~). NOTE(신규) LM 숫자가 견적서 LM과 일치해 도면→견적 수량 자동 산출의 근거가 된다
aliases: ["영업 견적 표시 도면", "견적 표시 도면", "견적 표기 도면", "견적 표시 도면 규칙", "작도 규칙", "Sales layer convention", "-CLESTRA-견적-"]
metadata:
  type: process
---
## 규칙 (Netflix Seoul에서 찾은 것)
- 규칙은 [[netflix-seoul]] 프로젝트 분석 문서 1-1~1-3절에서 처음 정리됐다([[session-netflix-seoul-check]]). [source: session-drawings-management | as-of: 2026-12-14]
- 영업 견적 표시 도면에서 제품 모델은 레이어로 구분한다: `-CLESTRA-GLASS(D)-`, `-CLESTRA-SOLID-`, `-CLESTRA-GLASS(S)-`, `-CLESTRA-BLIND-` 치수선(이름 끝에 대시가 붙음). [source: session-drawings-management | as-of: 2026-12-14]
- 도어·PC·부속은 `-CLESTRA-견적-` 레이어의 텍스트 태그(DOOR, DOOR_P, PC300, KAB, KT1, ABL, ABM)로 표시하고, 라운드는 ROUND로 표기한다. [source: session-drawings-management | as-of: 2026-12-14]
- `-CLESTRA NOTE(신규)` / `NOTE(재고)` 레이어에 LM 숫자를 적고, 범례에는 3000mm 치수가 있다. [source: session-drawings-management | as-of: 2026-12-14]
- Netflix 규칙에서는 구역(층)이 파일 단위이고, 한 도면에 평면이 두 벌 들어 있을 수 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 설계 도면 쪽 Netflix 규칙: LM은 `-CLESTRA SCOPE` 선 길이 합, PC는 도어 옆 1,085 또는 1,385mm, 도어 태그는 최종 송부본에만 있음(2011–2026 전수 분석에서는 일반화되지 않음, [[design-drawing-standard]]·[[drawing-automation]]). [source: session-drawings-management | as-of: 2026-12-14]
- 설계팀 레이어 `-CLESTRA-BLIND`(대시 없음)와 영업 `-CLESTRA-BLIND-`(끝 대시)는 다르므로, 판정 정규식은 끝 대시를 요구한다. [source: session-drawings-management | as-of: 2026-12-14]

## 어디에 있나
- 영업 견적 표시 도면은 설계 폴더가 아니라 NAS([[synology-nas]]) 견적 폴더(`/Clestra Korea/Quotation/# Project (영업_견적)/`)에 있다. 설계 폴더 2021-2030에서는 2025·2026 폴더에만 견적 폴더 사본으로 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 견적 폴더 DWG 6,728개 중 `-CLESTRA-견적-` 레이어가 있는 것은 1,328개 파일(프로젝트 412건)이고, 가장 이른 파일은 2023-03-02다. [source: session-drawings-management | as-of: 2026-12-14]
- 연도별 견적 표시 도면 수: 2023년 176개, 2024년 393개, 2025년 440개, 2026년 319개. [source: session-drawings-management | as-of: 2026-12-14]
- 2021~2022년 설계 도면은 설계팀 레이어(`-CLESTRA AREA-KDV` 등)만 쓴다. [source: session-drawings-management | as-of: 2026-12-14]

## 샘플 검증 결과 (2023–2026, 견적서 수량 대조)
- 2023 카카오 판교: LM 9.01, 도어 2, PC 2, ABL·KAB·KT1 각 2 모두 일치(도어 태그는 ASD, 견적은 BAYA). [source: session-drawings-management | as-of: 2026-12-14]
- 2023 Texas Instruments: LM 29.219 일치, 도어 10 일치(FGD 3 / 800FGD 2 / ASD 5 = W1000 3 / W800 2 / 스틸 5). [source: session-drawings-management | as-of: 2026-12-14]
- 2023 VWGK: LM 150.81 대 151.64(−0.5%), 도어 태그 없음. [source: session-drawings-management | as-of: 2026-12-14]
- 2024 SSB: 복층 29.053·단판 13.075·도어 18·ABL 14 일치, KAB 18 대 KABDV 12는 불일치. [source: session-drawings-management | as-of: 2026-12-14]
- 2024 아이티센: 치수선 없음, NOTE 숫자 16개(37154, 36082…)가 견적 LM과 모두 같음. [source: session-drawings-management | as-of: 2026-12-14]
- 2025 BIFC 22F: LM·도어·PC·KAB·KT1·T3F·ABL과 무빙월 9.9m까지 모두 일치. [source: session-drawings-management | as-of: 2026-12-14]
- 2025 AMAZON 8·9·12F: 층별 LM(NOTE)·도어(DOOR1040)·ABL·KAB·T3F 모두 일치. [source: session-drawings-management | as-of: 2026-12-14]
- 2025 TTA: 층별·제품별 LM, 도어, ABL, KAB, T2F 모두 일치. [source: session-drawings-management | as-of: 2026-12-14]
- 2025 한국증권금융 21F: 단판·스틸·복층 LM, 도어 4/4/양개 1, KABDV 모두 일치. [source: session-drawings-management | as-of: 2026-12-14]
- 2025 퀄컴 수원: LM 12.456, 무빙월 5.92, 도어 5, PC 3, KAB·KT1 모두 일치. [source: session-drawings-management | as-of: 2026-12-14]
- 2025 현대차 판교 10F: NOTE 합계·유리·화이트보드·솔리드 합계 일치, 도어·PC는 ±1. [source: session-drawings-management | as-of: 2026-12-14]
- 2026 HUG 부산: 38F·39F 층별 복층·스틸 LM이 mm까지 일치, 도어 태그 없음. [source: session-drawings-management | as-of: 2026-12-14]
- 대조하지 못한 것: Mantech(2023, 견적안 3개), Credit Suisse(도면보다 이전 견적서만 있음), 로레알(파일 경로 문제). [source: session-drawings-management | as-of: 2026-12-14]

## 규칙별 판정
- 레이어 이름(GLASS(D)-, SOLID-, GLASS(S)-, BLIND-, `-CLESTRA-견적-`)은 2023년 3월부터 똑같이 쓴다. [source: session-drawings-management | as-of: 2026-12-14]
- NOTE(신규) 숫자는 모든 샘플에서 견적서 LM과 정확히 같다. 치수 합은 mm 단위로 어긋날 때가 있어(AMAZON −12mm), 견적 LM 기준값으로는 NOTE 숫자가 가장 정확하다. [source: session-drawings-management | as-of: 2026-12-14]
- 한 파일에 평면이 두 벌 들어 있는 경우가 흔하다. 한국증권금융은 두 벌 중 한 벌만 견적과 맞았고 다른 한 벌은 이전 버전으로 보인다. 평면 사본은 태그 오프셋이나 영역 군집으로 찾는다. [source: session-drawings-management | as-of: 2026-12-14]
- 레이어가 가리키는 제품은 프로젝트마다 다르다: BLIND = BIFC에서 ALMA 무빙월, TTA에서 매직유리, 한국증권금융에서 복층유리; SOLID = 퀄컴에서 무빙월; GLASS(D) = 한국증권금융에서 단판. 그래서 레이어를 견적 품목 코드에 고정 매핑할 수 없고 도면마다 사람이 정해야 한다. [source: session-drawings-management | as-of: 2026-12-14]
- 태그 이름도 프로젝트마다 다르다(DOOR_S, DOOR1040, DOOR800, ASD, FGD, 40T DGAG, PC200~PC400, KABDV, KT1J6, 2W/3W, WC). 태그 별칭 사전이 필요하다. [source: session-drawings-management | as-of: 2026-12-14]
- "층 = 파일" 규칙은 Netflix와 AMAZON만 맞고, HUG·TTA·아이티센은 한 파일에 여러 층이 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 철거 후 재사용 현장(현대차)은 `-1CLESTRA-<품목> 신규-` / `해체재사용-`이라는 별도 레이어 체계를 쓴다. [source: session-drawings-management | as-of: 2026-12-14]
- 레이어만 템플릿으로 들어 있고 실제로 그린 것이 없는 파일이 많다(신한카드, West Pharma, SAP 등). 레이어 존재가 아니라 레이어 위의 실제 요소로 판정해야 한다. [source: session-drawings-management | as-of: 2026-12-14]
- 이 검증 결과는 분석 문서([[artifact-drawing-automation-analysis]]) 1-4절 "다른 프로젝트 샘플 검증 (견적 표기 도면)"에 들어갔다(샘플 대조, 규칙별 판정, 설계·견적 자동화에 반영할 것 6가지). 1-1~1-3절은 다른 세션의 제안 상태라 문서에서 수락해야 본문에 반영된다. [source: session-drawings-management | as-of: 2026-12-14]

## 견적 LM 대비 최종 설계
- 견적 도면 785개에서 NOTE(신규) LM 숫자를 뽑았다. [source: session-drawings-management | as-of: 2026-12-14]
- 범위가 바뀌지 않은 프로젝트는 견적 LM과 최종 설계 LM 차이가 ±2–5%다. [source: session-drawings-management | as-of: 2026-12-14]
- 견적과 최종을 SCOPE 길이로 대조하는 기능은 2026년 도면부터만 가능하고, 그 이전은 블록 개수와 치수로 추정해야 한다. [source: session-drawings-management | as-of: 2026-12-14]

## 견적서 엑셀 구조 (도면 대조에 쓰인 것)
- 견적서는 "SCHEDULE OF RATES" 또는 "견 적 내 역 서" 절로 되어 있고, 구역 머리 다음에 "Description" 또는 "품  목"이 온다. [source: session-drawings-management | as-of: 2026-12-14]
- LM은 P열에 있거나, L열 수식 `=ROUNDUP((47.234-…)*2.7,1)`의 상수로 들어 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 부속 표 배치는 코드/단가/수량 또는 코드/수량/단가 두 가지다. [source: session-drawings-management | as-of: 2026-12-14]
- 2023년 견적 템플릿 이름은 "견적_… 시스템칸막이 견적서 (YYYY. MM. DD).xlsx"이고 물량 시트가 있다. [source: session-drawings-management | as-of: 2026-12-14]
- Netflix 견적 엑셀의 유리 수량 식: `ROUNDUP((LM − 단일도어×1.1 − 양개도어×1.5 − PC×0.3 [− 라운드])×2.65, 1)`, LM은 P열에 손으로 넣는다(eClestra Main([[session-eclestra-main]]) 확인) [source: session-eclestra-main | as-of: 2026-12-14]
- 도면 GLASS 12T 치수 합으로 구한 유리 길이는 견적 대비 −0.6~−0.9%였고, 파티션 선 길이 합은 LM이 아니다(7F 122m 대 38m) [source: session-eclestra-main | as-of: 2026-12-14]
