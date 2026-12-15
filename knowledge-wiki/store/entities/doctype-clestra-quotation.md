---
name: doctype-clestra-quotation
description: Clestra Quotation. 견적 문서
aliases: ["Clestra Quotation", "견적", "Quotation"]
metadata:
  type: doctype
---

## 변경 이력
- 3dd5a927: 엑셀 견적서 5건 분석 반영 — Clestra Quotation Item에 `zone`(Data)·`uom`(Link UOM)·`accy_consol` 추가, M2 라벨→Qty; 헤더 `qty_summary`(단위별 수량 합산, 예: "M2 33.8 · Set 4", 서버 validate+JS 동시 계산); Description subrow 실시간 재렌더 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 3dd5a927: Add Zone Set 위저드 — 길이/면적→Door→Panel(면적 자동 = 전체 − 도어 개구부)→Acc'y(통합 표시 체크)→HW 순, 행 생성 시 Q-Master([[doctype-quotation-master]]) 단가/Description 자동 로드 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 3dd5a927: 국문 Print Format 'Clestra Quotation KR' 추가 — 갑지 헤더 + Zone 그룹([존] 행, 순번 g-n) + Acc'y 통합 한 줄 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 15494564: Clestra Quotation에 `set_warehouse`(Factory) 추가, 신규 문서 기본값 All Warehouses - GUMI(Clestra Sales Order와 동일); 창고→company 매핑(GUMI→Clestra Korea, TC→Taicang, PUNE→India)으로 item_code 드롭다운을 해당 공장 아이템만, `item_group='Finished Product'` + `disabled=0` 고정 필터 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 35a678b6: 그리드 Item Type 열을 Product Type(Link)으로 대체 — item_code 필터는 행의 product_type 정확 일치; 데이터 없던 item_type 필드 제거(위저드 Door/Panel 구분은 item_type 축 유지) [source: repo-git-log-part2 | as-of: 2026-09-22]
- e431a370: Clestra Quotation Zone 자식 doctype과 zones 등록 테이블을 신설하고 items.zone을 Autocomplete로 바꿨다, zone 컬럼을 첫 데이터 컬럼으로, qty 셀에 uom 병기('33.8 M2') — 같은 날 a9abad75로 롤백됐다 [source: repo-git-log-part2 | as-of: 2026-09-22]
- a9abad75: Clestra Quotation Zone doctype·zones 테이블을 제거하고 items.zone을 Data 수기입으로 되돌렸다(이름 변경 시 기존 행 미반영 등 동기화 문제로 사용자 요청 롤백); validate에서 stock_uom으로 uom 백필 + 기존 28행 일괄 백필, 헤더/바디 컬럼 폭 불일치 수정 [source: repo-git-log-part2 | as-of: 2026-09-22]
- fde3fee3: 채번을 `QTN-YY-MM-DD-N`으로 — autoname naming_series `'QTN-.YY.-.MM.-.DD.-.#'`(일자별 1부터, 구식 시리즈 표현식); `format:{#}`는 전역 '' 시리즈를 공유해 부적합했다(첫 채번이 -99로 나온 원인), naming_series 필드는 숨김 [source: repo-git-log-part2 | as-of: 2026-09-22]
- fde3fee3: item_code를 선택 입력으로 바꿔 엑셀의 자유 품명 행(EXTRA FEE·Management fee·Acc'y 등)을 허용 — validate에서 item_code 또는 item_name 필수, item_name은 fetch_if_empty로 수기 입력 보존 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 2bdb3515: Quotation Master `quotation_title`(견적 표기명) — QM 선택 시 행 품명으로 자동 사용, 미지정 시 Item Name 폴백, 수기 수정 보존 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 2bdb3515: 행 체크 2종 — `on_hold`(금액 0 처리, 인쇄에 ON HOLD/보류 표기), `print_hide_rate`(인쇄에서 단가·금액 공란); KR 양식에도 반영 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 2bdb3515: 영문 Print Format 'Clestra Quotation EN' — APPLE ASEM PDF 디자인 재현: 커버(로고+QUOTATION 배너+PROJECT 바+히어로+ISO 푸터), SUMMARY(존별 소계+TOTAL/Adjustment/G-TOTAL 밴드+Terms 박스+서명), SCHEDULE OF RATES(존 칩+카테고리 teal 셀+불릿 서술); 같은 날 금액 통화기호 제거(2f1f2a4a), 기본 폰트 12→10px(ecff863f) [source: repo-git-log-part2 | as-of: 2026-09-22]
- 6ad8f20b→4aaecb36: 마스터가 유리 미계산(AC40=0)이면 행 유리 단가(glass_cost_a/+B, 1,000원 올림)를 rate에 더하는 규칙을 넣었다가 같은 날 원복 — 대신 도어 마스터(C26/C32 FSDU)에 AC40 행(Q-MP-AGD-S/DGAGD-S)을 추가해 유리 옵션이 마스터 엔진(면적×유리단가×glass_rate)으로 단가에 반영되도록 데이터 전환 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 202c2eeb: Refresh Rates 버튼 — 전체 행 Q-Master 단가 일괄 재계산: 치수(ch+width) 있는 행은 엔진 재계산, 없는 행은 Q-Master target 재적용, 자유 품명 행은 수동 단가 유지 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 2af48a61: Q-Master 자동 배정을 `is_default` 최우선으로 바꿨다 — 기존 규칙(설명 보유→최신순)은 최신 프로젝트 특화 마스터(French GHL)가 표준 마스터를 밀어냈다; `calculate_row_rate` 폴백 조회도 같은 정렬, 데이터: French GHL-2602 is_default 해제 [source: repo-git-log-part2 | as-of: 2026-09-28]
- Zone Set 위저드 조정: Wall Length 단위 m→mm(0c564c2c) 후 m 복귀(4a474b9b), Wall Length(m) 소수 3자리(1ccd5964); Panel을 1번 섹션으로(c9b7ed64) 후 1. Doors → 2. Panel 복귀(56b664d2) [source: repo-git-log-part2 | as-of: 2026-09-28]
- c9b7ed64/56b664d2: 위저드 CH 아래 Product Type(Link) 필터가 Panel/Door/Accy/HW 아이템 검색에 적용되고 생성 행에 product_type이 지정된다; Door 필터는 `item_type='Door'`(Leaf 제외)+Finished Product, Panel 필터는 `item_type='Panel'`+Finished Product; Doors 각 행·Panel 섹션에 Glass 버튼(메인 그리드와 같은 유리 다이얼로그) [source: repo-git-log-part2 | as-of: 2026-09-28]
- 69e50d39: Edit Zone Set — 존 단위 일괄 수정 모드: 존 선택 시 기존 행을 위저드로 되읽어 Doors/Panel/Acc'y/HW로 분류(Item.item_type 기준, uom은 신뢰 안 함)하고 유리·단위·보류/단가공란 플래그 복원, Update Zone이 해당 존 아이템 행을 새 구성으로 교체(자유 품명 행 보존) [source: repo-git-log-part2 | as-of: 2026-09-28]
- cd4074dd: 위저드 Panel을 Panels 그리드(다중 행 + 행별 Glass)로 — Qty(=M2) 0인 첫 행에 남는 면적(전체 − 도어 − 다른 판넬) 자동 채움 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 5bf1cfb9: Glass 다이얼로그 라벨 Double Partitions → Double Glazing [source: repo-git-log-part2 | as-of: 2026-09-28]
- d4f70f44: Point Value 조회의 폐기된 company 필터 제거 — [[doctype-point-value]]가 set_warehouse/status 구조로 개편돼 company 필드가 없어 행 생성마다 'Field not permitted in query: company' 오류; CQ는 문서 Factory(set_warehouse)+Active 기준, QM은 Active 최신 1건 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 05edb5d1/86e3c728: 위저드 Panel·Door의 width 기본값(도어 1000)을 없애 직접 입력한 값만 행 width로 전달한다(도어 폭이 행마다 달라 1000 고정 가정 폐기); 판넬 자동 면적 차감에서만 폭 미입력 도어를 표준 1000mm로 가정 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 8591b95c: 재계산 발동 조건을 ch·width·유리 중 하나라도 지정된 경우로 완화(M2 판넬은 width가 없어 엔진이 안 돌고 마스터 target에 고정됐다) [source: repo-git-log-part2 | as-of: 2026-09-29]
- 8591b95c: 행 치수 기준 VP 재조회(`row_vp_overrides`) — VP Management 규칙이 의존하는 축(HEIGHT=CH, WIDTH=Width, ALL=둘 중 하나)을 행이 바꿀 때만 item_vp / clch·base·joint·leveler_vp / 변수표 VP를 다시 찾는다(예: ABL 2800→106,000, 3200→130,000 / WC-A 3200→40,000) [source: repo-git-log-part2 | as-of: 2026-09-29]
- 8591b95c: 유리 미지정 행의 `is_double_partitions` 기본값(0)이 마스터 B유리를 지우던 잠재 버그 수정 — Double 여부는 유리 A를 지정했을 때만 반영 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 737d6c6a: 도어/리프 행 width를 가격식의 `unit_width`(도어 폭)로 반영(width는 채널 모듈 길이라 유지 — 기존엔 폭을 키우면 채널 단가가 오히려 줄었다), CH 변경 시 리프 높이 lh를 같은 폭으로 이동, 변수표 VP(예: active_leaf_vp 2630x906 실치수)를 치수 변화량만큼 평행이동해 재조회 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 737d6c6a 검증값: 마스터 기준 치수에선 target과 동일(C26 737,000 / 54T FGD 1,772,000), C26 폭 1200 → 901,000, 54T FGD CH3000 → 1,925,000 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 3d8852ea: Zone Set을 구간(A-1, B-1…)별 판넬+도어 세트 구조로 재구성 — 구간 = 벽 길이(LM) + 판넬 1종(유리) + 도어 세트들(프레임·문짝 유리 + 하드웨어 목록, UW, 수량 SET) [source: repo-git-log-part2 | as-of: 2026-09-29]
- 3d8852ea: 판넬 면적 자동 = (구간 길이 − Σ UW×수량) × CH, 소수 1자리 올림 + 계산식 표시, 면적 직접 입력 시 우선; 하드웨어는 도어 안에서 입력(수량=도어당, 행 생성 시 세트 수를 곱함), 검색 필터 Sub Assemblies/Sub Contract·Option; 행에 `zone_section` / `door_group` / `section_length`를 기록해 Edit Zone Set이 구조를 되읽는다 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 7b6d9a36: 행 생성 시 마스터 단가↔재계산 경쟁 제거 — `apply_quotation_master`가 단가를 결정(치수·유리 지정 행은 엔진 재계산, 아니면 마스터 target); 늦게 온 응답이 재계산 값을 덮어 위저드 도어 UW1800이 737,000으로 남던 원인 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 7b6d9a36: 행 치수가 VP 구간표 밖이면 마스터 VP를 유지하되 경고(서버 warnings + 화면 알림) — 조용한 오단가 방지 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 2303d14d: Zone Set 도어 카드 Duplicate(프레임·문짝 유리와 하드웨어까지 깊은 복사, 라벨은 다음 빈 글자)와 하드웨어 모달 선택 행 Duplicate [source: repo-git-log-part2 | as-of: 2026-09-29]
- 1d095f6b: `quotation_engine.fill_glass_costs` — 유리 종류·두께가 있는데 단가 0이면 Estimate Glass Costing에서 채운다(B는 Double일 때만), QM 저장·견적 행 저장 시 계산 전에 실행; 단가표에 조합이 없으면 0 유지 + 경고, AC40 행 상태 Missing [source: repo-git-log-part2 | as-of: 2026-09-29]
- b47d33b1: Zone Set Pair 도어 — 프레임 선택 시 `Item.door_set_type`을 조회해 Pair면 문짝 두 줄(Active Leaf / Inactive Leaf, 각 품목·유리·Width 필수), Single은 Leaf 한 줄 + UW; 행에 `door_part`(Frame/Active Leaf/Inactive Leaf/Hardware) 기록, 문짝 행 width = 문짝별 Width(Pair) 또는 UW(Single) [source: repo-git-log-part2 | as-of: 2026-09-29]

## 구조(origin/main 2026-12-11 기준, Netflix Seoul 검증에서 확인)
- Item 필드: `zone`, `zone_ch`, `section_length`(Wall LM), `zone_section`, `door_group`, `door_part`(Frame/Active Leaf/Inactive Leaf/Hardware), `qty_per_door`, `accy_consol`, `mgmt_fee_pct`, `quotation_master`(ID Code), `aa10_result`~`sp1_result` [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `normalize_items` 면적 = (Wall LM − Σ width×qty) × CH, 소수 첫째 자리 올림이며, `zone_fees()`가 zone별 관리비를 계산한다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 엑셀 견적과 구조가 거의 같다: 층별 Zone, Wall LM, 같은 면적 공식, Zone별 관리비 15%, 조정 할인, 원가 코드 AA10~SP1([[doctype-pcs]]), PCS 예산서 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 엑셀 견적의 면적 식 예: `=ROUNDUP((P130-L140*1.1-L147*1.5-L154*0.3)*2.65,1)`이며 LM(P열)은 손으로 입력한다; 조정은 −11% − 595,085, 관리비는 층별 15%였다([[netflix-seoul]] 견적) [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 운영 데이터 현황(2026-12-14)
- 운영 eClestra에 Clestra Quotation은 3건뿐이고 Netflix 건은 없다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- QTN-26-09-28-1은 새 Zone/Wall LM 구조를 쓴다: (8 − 2) × 2.7 = 16.2 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- APPLE 견적은 예전 평면(flat) 방식을 쓴다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 실제 견적은 여전히 엑셀(`Clestra Quotation (<고객>_<YYMMDD>).xlsx`)로 작성되는 사례가 있다([[netflix-seoul]]) [source: session-netflix-seoul-check | as-of: 2026-12-14]

## PCS 연동과 화면 (session-quotation)
- Clestra Quotation의 `on_change` 훅이 [[doctype-pcs]]의 `on_source_change`를 불러, 견적을 저장하면 연결된 PCS의 승인 전 단계가 갱신된다. [source: session-quotation | as-of: 2026-11-30]
- Clestra Quotation에는 Project 필드가 없어, PCS를 만들 때 견적을 사람이 직접 고른다. [source: session-quotation | as-of: 2026-11-30]
- ID Code(`quotation_master`)가 없는 견적 행은 PCS 원가 계산에서 빠진다(예: APPLE 견적 QTN-26-09-22-1은 3행, 판매금액 약 9,414만 원). [source: session-quotation | as-of: 2026-11-30]
- QTN-26-09-28-1 물량: 복층유리 76.7 LM, 솔리드 4.0 LM, 도어 13, 합계 94.8 LM(손계산과 일치). 이 견적의 A 도어 문짝은 `AL DGAGD A`로 바뀌어 있다. [source: session-quotation | as-of: 2026-11-30]
- QTN-26-09-28-1 원가 비교: AB20은 계수 포함 12,069,122 / 세 계수(시공 1.15, 유리 1.05, 자재 1.2) 제외 10,494,889, 견적 출처 원가 합계는 70,435,314 / 65,652,306. [source: session-quotation | as-of: 2026-11-30]
- 인쇄: KR 인쇄는 품목 행을 직접 출력하고 EN은 화면과 같은 스케줄을 쓴다. KR도 공용 스케줄로 바꿀지 결정 대기다(보드 69). [source: session-quotation | as-of: 2026-11-30]
- 블루그레이 테마 v2(2026-11-30 적용)는 견적 Grid 보기 머리글에 적용되고, 인쇄본 모양인 Print 보기의 `cqs-table`은 제외된다. [source: session-quotation | as-of: 2026-11-30]
- 견적 Grid 보기에서 머리글과 본문 칸선이 최대 20px쯤 어긋날 때가 있다. 테마와 무관하고(테마를 꺼도 같음), 같은 견적도 열 때마다 달라지며, 어긋날 때는 머리글의 칸 너비 지정이 빠져 있다. 금액·저장에는 영향이 없다. CSS로 칸 너비를 고정하는 수정을 추천했고 결정 대기다(보드 75). [source: session-quotation | as-of: 2026-11-30]
- 견적 위저드 코드는 지우지 않고 `USE_ZONE_WIZARD`로 숨긴다(세션 규칙). [source: session-quotation | as-of: 2026-11-30]
- Quotations 워크스페이스에는 바로가기 7개가 있고 그중 Formula Library 바로가기를 뺄지 결정 대기다(보드 70, Manufacturing에도 같은 바로가기). [source: session-quotation | as-of: 2026-12-02]
- 2026-12-02 회계 메뉴가 사이드바 14번째에 추가되면서 공개 워크스페이스 약 40개의 순서가 다시 매겨졌고, 개발자 모드라 `clestra_quotation/workspace/quotations/quotations.json`이 새로 생겼다(미커밋, 순서 값만 바뀜). [source: session-quotation | as-of: 2026-12-02]
- Quotation 변수(Formula Library `supplied` 목록)는 Formula Library 세션은 75개라 했고 Quotation 세션이 세니 74개였다(세는 조건 차이로 추정, 원인 미확인). [source: session-quotation | as-of: 2026-11-30]
- 견적 테스트는 5개이며 통과한다. [source: session-quotation | as-of: 2026-11-30]
