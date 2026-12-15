---
name: doctype-vp-management
description: VP Management. 품목(Item)·공장별 VP(생산점수/요율) 매트릭스 문서 — 높이·폭 구간별 VP 표를 담고 CSO·Quotation 금액 계산이 최신 start_date 문서를 조회한다
aliases: ["VP Management", "VP", "VP 문서", "vp_management"]
metadata:
  type: doctype
---
## Current picture
- VP Management는 Clestra Manufacturing 모듈의 커스텀 DocType으로, 품목·공장(factory Gumi / Taicang)별 문서 하나에 높이·폭 구간별 VP 표(`vp_table`)와 원가 계산 자식 표를 담는다 [source: repo-doctypes | as-of: 2026-12-14]
- 현재 이름 규칙은 `format:VP-{item_code}-{YY}-{MM}-{DD}`이다 [source: repo-doctypes | as-of: 2026-12-14]
- 같은 제품을 같은 날 다시 임포트하면 controller autoname이 -01/-02… 순번을 붙인다 [source: repo-git-log-part1 | as-of: 2026-08-25]
- 대체된 이름 규칙: `expression:` 접두사(조용히 hash로 폴백, ~2026-08-21까지) → `VP-{product_name}-{YY}-{MM}`(~2026-08-25까지) → 일자 추가 `VP-{product_name}-{YY}-{MM}-{DD}`(품목 필드명 product_name은 ~2026-09-15까지) [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2026-09-15 품목 필드가 product_name → item_name → item_code로 바뀌었고 10,297건이 이관됐다(불일치 0) [source: repo-git-log-part1 | as-of: 2026-09-15]
- SO와 [[doctype-quotation-master]]는 최신 start_date의 VP Management 레코드를 쓴다(2026-07-13 조회 안정화) [source: repo-git-log-part1 | as-of: 2026-07-13]
- VP Table.unit이 EA가 아니면 VP는 단위당 요율이다: M2/LM은 2026-08-25부터 면적·길이, MH는 2026-08-27부터 높이를 곱한다 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 단위 판정 우선순위는 2026-09-04부터 VP Table.unit → Item Price(VP).uom → Item.stock_uom이다 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 높이·폭 범위가 둘 다 0인 축은 치수 제한 없음이고, 음수 VP(공제 옵션)도 정상값이다(0만 '값 없음') [source: repo-git-log-part1 | as-of: 2026-08-26]
- 데이터 원천은 MES `CH_MES.BM_ITEMS_VP`(현행)이며 `CH_MES_V2`(2022-11-07 동결본)는 쓰면 안 된다 [source: repo-docs | as-of: 2026-09-15]
- 2026-06-16 CH_MES 적재: 8,765 그룹 → 5,345 생성 + 3,420 skip, vp_table 108,042행(Gumi/Clestra Korea 5,205 + Taicang/Taicang Factory 140) [source: repo-docs | as-of: 2026-09-15]
- 미결: Pune VP는 India Item 마스터가 없어 884개 item(17,066행)이 전부 skip됐고, India Item 생성 후 재적재가 남았다 [source: repo-docs | as-of: 2026-09-15]
- Excel 일괄 생성·교체는 [[doctype-vp-matrix-import]]가 하고, [[doctype-qbom-creator]]의 `vp_id`가 이 DocType을 Link로 참조한다 [source: repo-doctypes | as-of: 2026-12-14]
- 규모(기준이 다름): 2026-09-15 rename 대상 10,297건; 2026-11 EXCOM 덱은 "VP 문서 1,000개 이상"으로 적었다 [source: repo-git-log-part1 | as-of: 2026-09-15] [source: artifact-ai-excom | as-of: 2026-11-17]
- 이 노드의 다른 절: DocType 정의 / 이름 규칙(autoname) 변경 / 단위 / MES BM_ITEMS_VP 일괄 적재 / 변경 이력 / 규모와 AI 예시 [source: repo-doctypes | as-of: 2026-12-14]

## DocType 정의 (repo 기준)
- `VP Management`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다; 이름 규칙 `format:VP-{item_code}-{YY}-{MM}-{DD}` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Administrator, Design Manager, Design User, Manufacturing Manager, Manufacturing User [source: repo-doctypes | as-of: 2026-12-14]
- 필드 22개: factory(Gumi / Taicang), loc_type(DOM / DOM_LOC / DOM_NAT / OVS / OVS_INT / OVS_REG / GLB / REG / LOC), start_date, end_date, item_code → [[doctype-item]], product_section(Door / Leaf / Panel), product_type → [[doctype-product-type]], item_type(Door / Leaf / Panel / Option / Price Study / Sub Contract), company → [[doctype-company]], dimension_rule(HEIGHT / WIDTH / ALL / NONE) [source: repo-doctypes | as-of: 2026-12-14]
- 요율 필드: mfg_rate("Manufacturing Rate"), oh_rate("Overhead Rate"), vp_rate(Int "VP Rate"); calculate 버튼; amended_from(Link 자기 자신) [source: repo-doctypes | as-of: 2026-12-14]
- 자식 표: `vp_bom` → [[doctype-vp-bom]](cost_type Material/Labor, item_code, formula → [[doctype-formula-library]]); `width_definition`·`height_definition`·`vp_matrix` → [[doctype-vp-dimension-definition]](Width/Height, code, value, width_1~20); `calculated_data` → [[doctype-vp-caculated-data]]; `summary` → [[doctype-vp-summary]](MFG·OH·VP·MT·Labor); `vp_table` → [[doctype-vp-table]](높이·폭 범위, panel_type, vp, unit, include_in_lm_sum, dimension_rule) [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-qbom-creator]]의 `vp_id`가 VP Management를 Link로 참조하고, [[doctype-vp-matrix-import]]가 Excel로 VP Management를 일괄 생성한다 [source: repo-doctypes | as-of: 2026-12-14]

## 이름 규칙(autoname) 변경
- 2026-08-21 이전 autoname은 `expression:` 접두사를 썼는데 Frappe 코어 naming.py가 지원하지 않아 조용히 hash로 폴백되어 신규 VP가 랜덤 ID로 저장됐다(~2026-08-21까지) [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-21 `425e7e6f` autoname을 `format:VP-{product_name}-{YY}-{MM}`으로 고치고({YY}/{MM}은 현재 월; 이 형식은 ~2026-08-25까지), 기존 문서 7,556건 전량을 `VP-{product_name}-{생성 YY-MM}`으로 rename했다 [source: repo-git-log-part1 | as-of: 2026-08-21]
- 2026-08-25 월 1회를 넘는 임포트에서 중복 오류가 나 `format:VP-{product_name}-{YY}-{MM}-{DD}`로 일자를 추가했다(DB DocType.autoname 동기 반영) [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-25 `0843a4ec` controller autoname `make_autoname('VP-.product_name.-.YY.-.MM.-.DD.-.##.')`로 같은 제품을 같은 날 다시 임포트해도 -01/-02… 순번이 붙는다; meta format autoname의 `{##}`는 전역 카운터로 동작해(-99부터 발번) 쓰지 않고 JSON/DB autoname은 일자 형식 폴백으로 남겼다 [source: repo-git-log-part1 | as-of: 2026-08-25]
- 이름 예: VP-KR-OPW-KR-AL-STD-TELE-26-08 [source: repo-git-log-part1 | as-of: 2026-08-23]
- 위 autoname들의 품목 필드 이름 product_name은 ~2026-09-15까지 쓰였다 — 2026-09-15 `ca82d94f`가 product_name → item_name(라벨 Item Name)으로 바꾸고, 같은 날 `03783c6d`가 요청 정정으로 item_name → item_code(라벨 Item Code)로 다시 바꿨다; 두 번 모두 autoname(controller/JSON)·fetch_from 3종·참조 지점(vp_matrix_import 임포트/purge, quotation_master, clestra_sales_order SQL 3곳, dimension_rule 패치, JS 쿼리·리스트 필터)을 함께 고치고 DB는 rename_field로 10,297건 이관(불일치 0) 후 옛 컬럼 drop, List View Settings 갱신 [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2026-09-15 `ca82d94f` product_type을 fetch_from(품목 링크.product_type)으로 자동 지정하고 기존 문서 2,058건을 Item 마스터 기준으로 백필했다(product_type 보유 8,731/10,297, 나머지는 Item에 값 없음) [source: repo-git-log-part1 | as-of: 2026-09-15]

## 단위
- VP Table.unit이 EA가 아니면(M2/LM) VP는 단위당 요율이며 2026-08-25부터 CSO 금액에 면적·길이를 곱한다; 당시 VP Table 행 단위 분포 M2 138 / LM 327 / EA 156,973 [source: repo-git-log-part1 | as-of: 2026-08-25]
- PUNE 창고용 VP 가격표 매핑이 2026-08-25 추가됐다(Item Price currency='VP' 폴백) [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-08-26 VP Table의 height_from/to(또는 width_from/to)가 둘 다 0인 축은 '그 축은 보지 않는다'(치수 제한 없음)로 해석한다(공제 품목 NO-DOOR-FRAME/NO-LEAF-AL 등 136건이 이 형태); 음수 VP(공제 옵션)도 정상값이다(0만 '값 없음') [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-27 단위 MH(미터-높이)도 요율 단위로 보아 CSO 금액에 높이를 곱한다(VP Table unit MH 307행); 2026-09-04부터 단위 판정 우선순위는 VP Table.unit → Item Price(VP).uom → Item.stock_uom, 2026-09-09부터 EA면 OSP 자식도 개당 계산 [source: repo-git-log-part1 | as-of: 2026-09-09]

## MES BM_ITEMS_VP 일괄 적재 (VP_MANAGEMENT_IMPORT_NOTES.md, 작성 2026-06-16, 최종 커밋 2026-09-15)
- [[one-clestra]] MES의 `BM_ITEMS_VP`((item × 높이 구간 × 폭 구간)별 VP 생산점수 매트릭스)를 VP Management로 옮겼다. `(PLANT_ID, ITEM_ID)` 그룹 1개가 문서 1개, 각 행이 `vp_table` 자식 행이다. 적재 스크립트는 `analysis_scripts/22_import_vp_management.py`. [source: repo-docs | as-of: 2026-09-15]
- 소스 스키마: MES Oracle에 `BM_ITEMS_VP`가 두 스키마에 있는데 `CH_MES`(165,827행, 계속 갱신되는 현행 테이블)를 써야 하고 `CH_MES_V2`(104,971행, 2022-11-07에 멈춘 구버전 스냅샷)는 쓰면 안 된다. 분석용 설정의 기본 사용자가 V2라 최신처럼 보이는 함정이 있다. 적재 전 두 스키마의 `MAX(타임스탬프)`를 비교해 현행 쪽을 확인한다. [source: repo-docs | as-of: 2026-09-15]
- 사고(2026-06-16 1차 적재): `CH_MES_V2`(2022 동결본)로 적재해 VP 값이 3.5년 전 기준이고 Pune 공장이 빠졌으며 2023년 이후 추가된 높이·폭 구간(예: `MP_DGSDU_C26_P`의 3251~3500)이 전부 누락됐다. 사용자가 누락을 발견해 `CH_MES`로 전체 재적재했다. [source: repo-docs | as-of: 2026-09-15]
- 컬럼 매핑: PART_NO→item_code(정규화 후 Item 매칭), HT_FR/HT_TO·WD_FR/WD_TO→height/width from·to(정수), PANEL_TYPE·UNIT→정규화, VP→소수값을 `round()`한 정수(CH_MES는 1438.769처럼 저장, 화면은 1439), SUM_LM_FLAG→include_in_lm_sum(Y/N), SEARCH_COND_FLAG→dimension_rule(0 NONE, 1 HEIGHT, 2 WIDTH, 3 ALL; flag별 높이·폭 범위 변동 수로 검증). PART_NM·REMARKS·생성/수정 칸은 무시. [source: repo-docs | as-of: 2026-09-15]
- 문서 수준 `dimension_rule`(2026-06-17 추가): 한 문서 안 vp_table 행은 모두 같은 dimension_rule이라(검증 0건 예외) 첫 행 값을 문서에 복사한다. Select 옵션 `HEIGHT,WIDTH,ALL,NONE`에 앞 빈 줄이 없어 비워 두면 HEIGHT가 암묵 기본값이 되어, 1차 적재 때 5,345건 전부가 HEIGHT로 잘못 들어갔다가 첫 행 값으로 일괄 교정됐다. [source: repo-docs | as-of: 2026-09-15]
- Item 매칭: PART_NO의 `_`→`-`, `mp-`/`at-` 시작이면 mapping CSV(구코드→신코드)로 치환, 그다음 `{Company.abbr}-{code}` 회사 우선 → Item.name 직매칭 → Item.item_code(최후). 소스 PART_NO는 구코드(예: `MP_DGSDU_C26_P`)라 신코드로 소스를 찾으면 안 나온다. [source: repo-docs | as-of: 2026-09-15]
- `item_code`는 회사 간에 중복된다(예: 같은 item_code가 KR-·TC- 두 Item에 존재). 그래서 일반 item_code 매칭을 먼저 하면 다른 회사 Item에 붙으므로 회사 abbr 접두 매칭을 먼저 한다(2026-06-16 2차 수정). [source: repo-docs | as-of: 2026-09-15]
- 2026-06-17 3차 수정: plant 회사 버전 Item이 없으면 다른 회사 버전에 폴백 매칭되어 item_code(TC-)와 factory/company(Gumi/Korea)가 어긋났다(사용자 발견). factory·company를 매칭된 Item 접두 회사에서 도출하도록 바꿔 591건을 고쳤고(KR-item 585건 Taicang→Gumi, TC-item 6건 Gumi→Taicang) 잔여 불일치 0이 됐다. 이전 노트의 "591건 불일치 불가피"는 폐기됐다. [source: repo-docs | as-of: 2026-09-15]
- 그 결과 PLANT는 "어느 소스 행이냐"만 뜻하며, 같은 Item이 Gumi·Taicang 두 plant 소스에 있으면 같은 회사로 라벨되고 이름 접미사(-2)로만 구분된다. VP 값은 소스 그룹별로 보존된다. [source: repo-docs | as-of: 2026-09-15]
- plant→factory/company 초기 후보: CHKORGUMI→Gumi/Clestra Korea(매칭 양호), CHTCTAICANG→Taicang/Taicang Factory(일부), CHKORPUNE→Pune/Clestra India(0% — eClestra에 India `ALTO_IN_*` Item 자체가 없음). 회사→factory: Clestra Korea·Gumi Factory→Gumi, Taicang Factory→Taicang, Clestra India·Pune Factory→Pune([[gumi-factory]], [[taicang-factory]], [[pune-factory]]). [source: repo-docs | as-of: 2026-09-15]
- Pune VP는 India Item 마스터가 없어 884개 item(17,066행)이 전부 skip됐다. factory 옵션의 Pune는 패치 `add_pune_to_vp_management_factory.py`로 이미 추가됐다. [source: repo-docs | as-of: 2026-09-15]
- Select 정규화(손실 있음): PANEL_TYPE의 E_SOLID PANEL·WOOD PANEL·CEILING→SOLID PANEL, GLASS·GLASS PALEN(오타)·E_GLASS PANEL→GLASS PANEL, E_DOOR→DOOR; UNIT의 M2·SQM·SET·ea→EA, meter·METER→LM. 원본을 보존하려면 VP Table Select 옵션을 넓힌 뒤 재적재해야 한다. [source: repo-docs | as-of: 2026-09-15]
- 노트 작성 시점 autoname은 `format:{item_code}-{YY}{MM}{DD}`였고, 같은 Item이 Gumi·Taicang 양쪽에 있는 약 683건은 스크립트가 `-2`, `-3`을 붙여(autoname 우회) 충돌을 피했다(이후 2026-08-21 이름 규칙 변경은 위 절 참조). [source: repo-docs | as-of: 2026-09-15]
- 재실행 규칙: 스크립트는 기존 문서를 자동 dedup하지 않으므로 재적재 전 같은 날짜 접미사 문서를 먼저 삭제해야 한다. 절차는 CH_MES 추출 → DRY-RUN으로 그룹·생성·skip 통계 확인 → 기존 문서 삭제 후 APPLY. [source: repo-docs | as-of: 2026-09-15]
- 산출물: CH_MES 추출본 `BM_ITEMS_VP_CHMES.csv`(현행), CH_MES_V2 추출본 `BM_ITEMS_VP.csv`(사용 금지), skip 목록 `VP_IMPORT_SKIPPED_ITEMS.csv`. [source: repo-docs | as-of: 2026-09-15]
- 2026-06-16 CH_MES 기준 적재: 8,765 그룹 → 5,345 생성 + 3,420 skip, vp_table 108,042행. 분포는 Gumi/Clestra Korea 5,205 + Taicang/Taicang Factory 140이며 혼합 조합 없음, 접두↔factory↔company 일관성 100%(2026-06-17). [source: repo-docs | as-of: 2026-09-15]
- 남은 일(노트 기준): India Item 마스터 생성 후 Pune VP 재적재, skip된 Gumi/Taicang 신규 품목 3,420 그룹의 Item 생성 검토, 정기 동기화가 필요하면 CH_MES 증분(UPD_TMK 기준) 추출 패턴 도입. [source: repo-docs | as-of: 2026-09-15]

## 변경 이력 (repo-git-log-part1)
- 2026-03-11 [[doctype-clestra-sales-order]] 항목에 VP 금액과 총계 계산이 들어갔다 [source: repo-git-log-part1 | as-of: 2026-03-11]
- 2026-07-05 Zone/VP Rate/Hardware Options/VP Management(구 모듈) doctype 폴더를 정리했다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-05 VP Management에 product_section/product_type/item_type 필드(fetch_from)를 추가하고 naming을 정비했다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-05 [[doctype-vp-matrix-import]]를 신설해 Excel에서 VP Management를 일괄 생성한다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-13 SO(clestra_sales_order)와 [[doctype-quotation-master]]의 VP Management 조회에 order_by='start_date desc, creation…'를 넣어 최신 start_date 레코드를 쓰게 했다(VP 조회 안정화) [source: repo-git-log-part1 | as-of: 2026-07-13]

## 규모와 AI 예시 (EXCOM 덱, 2026-11)
- VP Management에는 VP 문서 1,000개 이상이 있고, 그 뒤에 시스템 267개, 자재 단가 610개, VP 값 4,987개가 한 연결 구조로 있다(출처: VP sample sheet(KDV)와 VP Computation workbook). [source: artifact-ai-excom | as-of: 2026-11-17]
- 덱의 예시: 2012년 KDV 유리 요소 원가표(제품 5개, 수식 316개, 수기 단가, 다른 통합문서 2개의 비율)를 [[clea]]가 읽고 Item·현재 단가에 맞춘 뒤 VP Management 문서로 저장해 Item·Sales Order·Billing Master에 연결하는 흐름이다([[artifact-ai-excom]]). [source: artifact-ai-excom | as-of: 2026-11-17]
- 덱은 VP를 영업·설계·생산·청구가 함께 쓰는 문서로, 승인·리비전 이력을 갖는 것으로 설명했다([[excom]]). [source: artifact-ai-excom | as-of: 2026-11-17]
