---
name: artifact-korea-hardware-item-mapping
description: 아티팩트 「Korea 하드웨어 Item 매핑 검토」(2026-09-28). Door Hardware Spec에서 쓰이는 하드웨어 187종에 Clestra Korea 구매 Item 후보를 자동으로 붙인 검토용 초안 표로, Selection Library Item Mapping 확정의 출발점
aliases: ["Korea 하드웨어 Item 매핑 검토", "도어 하드웨어 Item 매핑 검토", "Korea hardware Item mapping review", "Selection Library → Item 매핑 검토"]
metadata:
  type: document
---
## Current picture
- 2026-09-28 기준 검토용 초안이며 확정이 아니다; 확정은 ERPNext([[frappe-erpnext]])의 Selection Library 각 문서 Item Mapping에서 한다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 대상은 DHS에서 실제 쓰인 하드웨어 187종(DHS 사용 건수 합계 2,103)이며, 후보 1개 27, 후보 여럿 113, 후보 없음(직접 입력) 47이다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 후보 1개도 오매칭이 있어 확인이 필요하다(Dead Lock → KR-OPT-031, Miwa Electric Mortise → KR-SC-165 ASSA ABLOY) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 가장 많이 쓰인 스펙은 Auto Drop Seal "Athmer M1B" 428회(→ KR-SC-060), Tape & Seal Color "Gray" 122회, Mortise "BKS B-1314(B/S=30)" 121회다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 가격 있는 하드웨어 후보는 대부분 KR-SC-xxx 계열이다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 다른 절: 목적·대상·날짜, 운용 규칙, 집계, 많이 쓰인 스펙과 후보, 후보 Item 코드 패턴 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]

## 목적·대상·날짜
- [[clestra-korea]]의 [[doctype-selection-library]] 하드웨어 값을 구매 [[doctype-item]]에 매핑하기 위한 검토 페이지다("Clestra Korea · Selection Library → Item") [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 마지막 수정 2026-09-28; 대상은 Selection Library의 Item Mapping을 확정할 마스터 담당자다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- [[doctype-door-hardware-spec]](DHS)에서 실제로 쓰이는 하드웨어 187종에 대해 브랜드·모델·백셋(B/S)을 대조해 Korea Item 후보를 자동으로 붙였다; 확정이 아니라 초안이며 "맞는 것을 남기고 나머지는 지워 주세요" [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]

## 운용 규칙 (원문 요약)
- 확정은 ERPNext의 Selection Library 각 문서 Item Mapping에서 한다; 이 표의 체크는 진행 표시용이며 브라우저에만 남는다; Item 코드를 누르면 복사된다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 점수 = 이름에서 뽑은 브랜드·모델 토큰과 백셋(BS) 일치도; 백셋이 어긋나면 감점, "(Outdated)"는 감점, Item Price가 있으면 가점("가격有") [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 브랜드·모델이 하나도 안 겹치면 후보를 내지 않았다(lever Handle, Pull Handle, Standard처럼 일반명만 있는 값) → "직접 입력" [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 후보 1개도 확인이 필요하다: Dead Lock이 cut-out 비용 항목(KR-OPT-031)으로, Miwa Electric Mortise가 ASSA ABLOY(KR-SC-165)로 잘못 붙었다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 분류 필드: Auto Drop Seal, Tape & Seal Color, Mortise, Handle, Fixing Screw Cap, Door Closer, Key Cylinder [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]

## 집계
- 187종 중 후보 1개(그대로 둘 만함) 27, 후보 여럿(골라야 함) 113, 후보 없음(직접 입력) 47; DHS 사용 건수 합계 2,103 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]

## 많이 쓰인 스펙과 후보 (DHS 사용 횟수 순, 상위)
- Auto Drop Seal "Athmer M1B" 428회 → KR-SC-060(Athmer M1B, 가격有, 점수 103) / KR-MIATHMERAUTODROP898 / KR-MIATHMERAUTODROP993 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Tape & Seal Color "Gray" 122회 → KR-PS-200(3M-VHB 19mm Gray, 가격有) / KR-M1-3M-4941-10MM / -12MM [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Mortise "BKS B-1314(B/S=30)" 121회 → KR-SC-124(GU BKS B-1314 BS30, 가격有) / KR-MORTISE-BKS30 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Handle "lever Handle" 108회, Fixing Screw Cap "Standard" 98회, "#PAINT" 63회, Tape & Seal Color "Black" 47회, Handle "Pull Handle" 35회, Key Cylinder "MIWA U9" 30회, Handle "Clestra Handle" 23회는 후보 없음(직접 입력) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Door Closer "GEZE Boxer" 63회 → KR-SC-183(GEZE Boxer EN2-4 for KR, Rev.2025.08, by DIV) / KR-SC-087(for Overseas, by FAC) / KR-SC-228(Limited Only for GEZE Boxer for KR) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Handle "CMH 701 Lever Handle" 42회 → KR-SC-101(GU CMH701, by FAC) / KR-SC-102(Black, 2025.05) / KR-HANDLE-GUCMH701; GU701·GU-701·GU CMH-701 등 표기 변형이 10종 넘게 따로 있다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Mortise "ECO510(B/S=35)" 40회 → 후보 1개 KR-SC-251(ECO 510 BS35, 2026.09) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Key Cylinder "70mm Cylinder" 39회 → KR-SC-112/KR-SC-221(CDCM 101mm, for 70T·83T FGD, for KR) / KR-SC-113(for Overseas) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Key Cylinder "CDCM Key Cylinder (M.K)" 36회, "CDCM Key Cylinder" 27회 → KR-SC-222(CDCM 71mm for KR) / KR-SC-250(80mm) / KR-SC-153(71mm, MK) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Mortise "HAFELE (B/S=55)" 22회 → KR-SC-230(Black #911.25.200) / KR-SC-151(#911.02.153 for KR) / KR-SC-132(Roller Mortise 911.24.064 for Overseas) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Door Closer "Dorma ITS96 concealed" 15회 → KR-SC-212(DORMA ITS96, 2026.06) / KR-MZDORMACLOSERREIN / KR-MZZDORMAITS96 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Door Closer "HAFELE DCL-33" 10회 → KR-SC-154(for 44T, for KR) / KR-CLOSER-HAFELE-DCL33 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Mortise "KFV (B/S=30)" 13회 → KR-SC-125(KFV BS30 521-1/2 AXE 30, for 83T FGD) / KR-MORTISE-KFV; Mortise "CVL (B/S=30)" 13회 → KR-SC-130(Roller Mortise CVL BS30) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Mortise "EL460(B/S=30) + EA328 STRIKE" 5회 → 후보 1개 KR-SC-165(Electric Mortise ASSA ABLOY EL460 BS30 for KR, 2025.09); Mortise "EL460" 1회 → KR-SC-165 / KR-MORTISE-EL460 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Key Cylinder "CY321T (Half key)" → KR-SC-168(ASSA ABLOY CY321T 36mm Half Key for KR); "CDCM 110mm" → KR-SC-233(for C42/83T Goalf, by FAC) / KR-SC-241(MK, for C42/83T Goalf, by DIV) / KR-SC-115(for 83T Goalf, for KR) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 그 밖의 후보 예: Door Closer "RYOBI CO-154" → KR-SC-213; Handle "Cross 1502" → KR-SC-159 / KR-HANDLE-CROSS1502, "GU CMH 707" → KR-SC-107/108, "INOXI 3-19" → KR-SC-164 / KR-HANDLE-INOXI3-19, "JNF HANDLE" → 후보 1개 KR-HANDLE-JNF(가격 없음); Key Cylinder "HAFELE" → KR-SC-121/120(HAFELE Hook lock+Key cylinder for C2SG Sliding door) / KR-SC-172, "CDCM Double MK" → KR-SC-162, "67mm Double Key" → KR-SC-235(for KE-30 glass leaf floor lock) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- ECO 모티스 Item은 2026.09 개정 표기다: KR-SC-198(ECO 510 BS30), KR-SC-251(ECO 510 BS35), KR-SC-252(Roller ECO 507 BS30), KR-SC-122(ECO "OLD" BS30); "ECO BS70"은 KR-SC-123(GBS BS70 for 83T FGD)에 붙었다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 브랜드 토큰 없이 백셋이나 일반어만 맞아 다른 브랜드 Item이 후보로 붙은 예: Dorma 271·381·389 (B/S=55) → HAFELE BS55 계열(KR-SC-151/230/132), Dorma 9230·Clestra (B/S=30) → CVL·GU BKS·ECO BS30 또는 ASSA ABLOY EL460, GEZE LOCK·Schlage Lock-set → "LOCK" 토큰만으로 KR-OPT-031·KR-PS-188/190, Door Closer "CL-163" → KR-MZZCL162NCLOSERASSY·MPLUS 프레임 부품 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Handle 막대형: KR-SC-096(2-Bending Pull Bar H=600~800), KR-SC-244(H=900~1200), KR-SC-215(H=200), KR-SC-219/220(Pull Bar L=600), KR-SC-236/237(L=1200 Black), KR-SC-240(L=1800 Black), KR-SC-109(Pull Bar L=450 for Mt. Elizabeth Hospital) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- Auto Drop Seal "Athmer M12(Sliding)" → KR-SC-059(for C2SG-3M Sliding door); "CDCM" → KR-SC-063(for KR only) / KR-SC-064(for Overseas) / KR-SC-015(교체 고무 씰) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 직접 입력으로 남은 브랜드 예: MIWA(U9, AUT-1, LA-1, AUT-4EE, AL4M), Dorma PC73, Dorma 9230, Dorrenhaus/Clestra D70, Solide TH-011, UNION 232-001, POLOR, Normbau Bar300, Assa Abloy P8800, TRIDENT [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]

## 후보 Item 코드 패턴
- 가격이 있는 하드웨어 후보는 대부분 KR-SC-xxx 계열이며 이름 끝에 "(by FAC)" 또는 "(by DIV)", "(for KR)"/"(for Overseas)", 개정 연월(예 2025.08)이 붙는다([[code-item-code]]) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 가격 없는 옛 후보 계열: KR-HANDLE-*, KR-MORTISE-*, KR-CLOSER-*, KR-KEYCLINDER-*, KR-MI*, KR-MZ*/KR-MZZ*, KR-M1-3M-* [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 일반 자재·비용 후보: KR-PS-xxx(테이프, 모티스 전면 커버 플레이트 KR-PS-188 0.6T·KR-PS-190 0.8T), KR-OPT-031(Dead lock mortise cut-out 추가비), KR-PIECE-MP-P1B-C26-TOP-FRAME-...(MPLUS 도어 프레임 부품) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
