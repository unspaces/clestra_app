---
name: drawing-automation
description: 도면(DWG/DXF)에서 물량·도어·PC를 읽어 견적·설계·SO 작성을 자동화하려는 업무 흐름. 2026-12-14 분석·실도면 검증과 우선순위 제안까지 왔고 시작 순서는 결정 대기
aliases: ["도면 자동화", "Drawing automation", "도면 기반 견적·설계·SO 자동화", "설계 자동화", "CAD 자동화"]
metadata:
  type: process
---
## Current picture
- 목표 흐름(사용자 정의): 견적에서 제품 모델·zone 지정 → LM 자동 산출과 도어·PC 행 자동 기입 → 디자인팀 컨펌 후 선제작요청서·유리발주서 → DHS 지정·최종 컨펌 → Clestra Sales Order 작성 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 결론: 견적은 "도면에서 물량 자동 추출 + 사람 확인"의 반자동, 설계는 판넬 분할·도어 개구부 배치·입면도 초안만 규칙 기반, SO 자동 작성이 가장 빨리 효과를 본다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 핵심 원칙: 출력을 [[doctype-clestra-quotation]] 행과 [[doctype-design-request]] 품목 행에 맞추면 나머지는 기존 로직이 계산하고, 도면에서 뽑을 것은 층별 LM, 도어 세트 수·폭, PC 수, CH 네 가지다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- SO 자동화 PoC 1순위는 Design Request 흐름에서 설계팀 선제작 엑셀([[preproduction-request]])의 차수별 시트 가져오기로 바뀌었고 도면 파싱은 수량 대조용 2단계가 됐다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- LM 기준값: 영업 견적 표시 도면의 NOTE(신규) 숫자가 모든 샘플에서 견적서 LM과 같다([[quotation-drawing-rules]]) [source: session-drawings-management | as-of: 2026-12-14]
- LM은 파티션 선 길이 합으로 구할 수 없고(7F 122m 대 38m), SCOPE 선 길이 = LM 규칙은 SCOPE 레이어가 있는 2025–26 도면에만 적용된다 [source: session-drawings-management | as-of: 2026-12-14]
- Netflix 규칙 중 "도어 태그는 최종 발송본에만"은 2011–2026 전수 분석에서 일반화되지 않았고, PC 거리 1,085/1,385mm는 2026 M+ 계열 값이다(연도별로 다름) [source: session-drawings-management | as-of: 2026-12-14]
- 견적 도면의 레이어→제품 매핑은 프로젝트마다 달라 도면마다 사람이 정해야 하고 태그 별칭 사전이 필요하다 [source: session-drawings-management | as-of: 2026-12-14]
- 제안 DocType [[doctype-drawing-takeoff-rule]], [[doctype-drawing-import]]는 운영에 반영되지 않았다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 이미 운영 중인 도면 기능: CSO `on_update`의 DWG/DXF → 인쇄용 PNG 자동 변환과 PBM Door 섹션의 주석 도면 인쇄 [source: repo-hooks | as-of: 2026-12-14]
- 결정 대기(topic 124): 블록 이름 → Item 사전과 2026 도어 태그 → DHS 파서 중 무엇부터 할지, 디자인팀이 도곽에 Job ID를 추가할지 [source: session-drawings-management | as-of: 2026-12-14]
- DWG 수량 산출·분석 도구와 데이터는 [[clestra-server]] `~/opt/takeoff`에 있다 [source: session-drawings-management | as-of: 2026-12-14]
- 다른 절: 목표 흐름, 분석 문서의 결론과 진행안, 분석 문서 검증 결과, Clestra 도면 작도 규칙(Netflix Seoul), 영업 견적 마크업 도면 규칙, 설계팀 엑셀 규칙, DWG 전수 분석에서 나온 자동화 근거, 표준화 제안, 구현 현황(hooks.py), 이력(AI 도입 계획), 결정 대기 [source: session-drawings-management | as-of: 2026-12-14]

## 목표 흐름(사용자 정의, 2026-12-14)
- 1) 견적 단계에서 사람이 제품 모델과 설치 구역(zone)을 지정 → 2) LM 자동 산출과 도어·PC 행 자동 기입 → 3) 디자인팀 컨펌 후 선제작요청서([[preproduction-request]])·유리발주서 생성 → 4) 사람이 [[doctype-door-hardware-spec]] 등을 지정하고 최종 컨펌 → 5) [[doctype-clestra-sales-order]] 작성 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 분석 문서 "eClestra 도면 기반 견적·설계·SO 자동화 분석"(Claude Doc)이 이 자동화를 다루며, [[netflix-seoul]] 실제 파일로 검증해 수정 제안을 넣었다([[session-netflix-seoul-check]]) [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 분석 문서의 결론과 진행안 ([[artifact-drawing-automation-analysis]], 2026-12-14 개정본)
- 견적 자동 산출은 "도면에서 물량 자동 추출 + 화면에서 사람이 확인"하는 반자동이 현실적이고, 설계 자동화는 판넬 분할·도어 개구부 배치·입면도 초안만 규칙 기반으로 하며, SO 자동 작성이 셋 중 가장 빨리 효과를 본다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 핵심 원칙: 파이프라인 출력을 [[doctype-clestra-quotation]] 행과 [[doctype-design-request]] 품목 행에 맞추면 단가·면적·VP·SO·PBM은 기존 로직이 처리하고, 도면에서 뽑을 것은 층별 LM, 도어 세트 수·폭, PC 수, CH 네 가지다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 단계별 진행안: 1 조사(2026-12-14 완료) → 2 SO 자동 작성 PoC(설계팀 엑셀 차수별 시트 → DR 또는 SO 품목 초안) → 3 견적 물량 PoC(레이어·블록 이름 규칙 + MTEXT 태그 파서 + 평면 영역 선택 + 확인 화면, 첫 산출물은 유리발주서 자동 생성) → 4 설계 보조(판넬 분할 규칙 엔진·입면 DXF) → 5 표준 정착(도면 템플릿·블록 라이브러리 배포, 비정형 도면 AI 보조). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 제안 DocType(운영 미반영): [[doctype-drawing-takeoff-rule]](레이어·블록 이름 패턴 → Quotation Master ID Code / item_type, 태그 별칭 행)과 [[doctype-drawing-import]](원본·상태·추출 JSON·미매칭 행·생성된 DR/SO 링크). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 자동 생성 문서는 항상 Draft로 두고 기존 검증·승인 워크플로는 그대로 두며, 변환·추출은 frappe.enqueue 백그라운드로 한다(제안). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 입력별 가능성: 전용 레이어·블록 DWG/DXF 높음(규칙 지키면 LM ±3% 기대), 고객·건축 평면 DWG는 영업이 파티션 경로를 찍는 반자동, 벡터 PDF 낮음, 스캔 PDF·이미지는 AI 비전 대략 개수로 견적 근거로 어려움. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 설계 자동화 항목: A 판넬 분할(DR panel_module_size, Netflix는 프로파일 정척 수량이 핵심), B ezdxf 입면도 초안 DXF, C Dynamic Block + 속성(ZONE, ITEM, W, H, CH, HW)으로 통일해 AutoCAD Data Extraction 스케줄 표, D 실측 연동 재계산, E 유리발주서 자동 생성(GLASS 12T 치수 폭·개수가 유리발주서 6F 행과 일치, 높이 PH 2620). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 견적 표기 도면 자동화 반영 6가지: 레이어→ID Code 매핑은 도면마다 사람이 정함, 태그 별칭 사전, LM 정본은 NOTE(신규) 숫자(치수 합과 0.1% 넘게 다르면 사람에게), "파일 = 층" 가정 금지, 표기 여부는 그린 치수·글자 수로 판정, 철거·재사용 레이어 규칙 별도([[quotation-drawing-rules]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 초안(개정 전)의 가정 — 레이어 선 길이 합 = Wall LM, 블록 속성(TYPE, WIDTH, ZONE, ITEM)으로 도어·SO 필드 매핑, Zone 경계 폴리곤(shapely), ODA File Converter 2차 변환기, DR 흐름 PoC 1순위, 검증 목표 LM ±3% — 는 2026-12-14 개정에서 대체됐다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 건축 평면에서 완성 설계까지 자동 생성은 기둥·커튼월·천장 단차 같은 예외 때문에 권하지 않으며, 디자인팀 레이어·블록 관행 확인과 표준안 확정이 선행 조건이다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 분석 문서 검증 결과(Netflix Seoul)
- 틀린 가정: 레이어 선 길이 = LM, 블록 속성으로 도어·SO 필드 매핑, Zone 폴리곤, CH를 메모에서 읽기, 8MB 기준과 ODA만 대안으로 둔 것, 견적 도구를 Clestra Quotation으로 본 것, PoC 1순위를 Design Request 흐름으로 둔 것 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 맞는 가정: mm 단위, 면적 공식, SO Scan([[doctype-so-scan]]) 범위, 설계 폴더가 아직 동기화 대상이 아니라는 점 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 제안: SO 자동화 PoC 1순위를 설계팀 엑셀 `(선제작)<프로젝트>.xlsx`([[preproduction-request]])를 차수별 시트 단위로 가져오는 것으로 바꾸고, 도면 파싱은 수량 대조용 2단계로 둔다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 제안: 도면 GLASS 치수로 유리발주서를 자동 생성(6F에서 13개 폭 그룹이 발주서와 정확히 일치)하고, 정본 불일치(CH, 힌지)를 위험 항목에 추가한다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 도면 태그로 채울 수 있는 SO 필드: `width`, `leaf_height`, `handle_direct`, `under_cut`, `planned_qty`, `color` [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 채울 수 없는 SO 필드: `zone_name`(SO의 Zone은 공간이 아니라 발주 차수), `remark`(메일·영업 판단), 프로파일·비드 정척 수량(LM에서 설계팀 공식으로 계산) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- LM은 파티션 선 길이 합으로 구할 수 없고(7F 122m 대 38m), 유리 치수 합 + 도어 폭 + PC 폭이 견적 LM과 −0.6~−0.9% 차이로 맞는다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 도면에서 층별 LM과 도어·PC 행만 채우면 [[doctype-clestra-quotation]]의 기존 로직이 나머지를 계산하며, 라운드 파티션 품목만 따로 확인이 필요하다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## Clestra 도면 작도 규칙(Netflix Seoul 기준)
- 단위는 mm($INSUNITS=4), DWG 버전은 AC1021(2007)·AC1027·AC1032(2018) 등이 섞여 있다(48개 중 AC1021 24, AC1032 12) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 레이어: `-CLESTRA-PARTITION`, `-CLESTRA-DOOR(TYPE)`(도어 MTEXT 태그), `-CLESTRA-DIM(GLASS 12T/10T)`(유리 폭 치수), `-CLESTRA-PC NOTE`(A/B/C 타공 문자), `-CLESTRA NOTE`("ROUND", "ROUND(by Int.)"), `-CLESTRA-ELEVATION`, `-CLESTRA-VIEW`, `-CLESTRA-FORM`, `-CLESTRA-HATCH(GLASS)`, `-CLESTRA SCOPE`, `-CLESTRA-DATA`, `-CLESTRA-DIM` [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 블록: 도어 `[M+ DOOR-S] c26-54T FGD(new)`, `[M+ D.A] C26(WC.A)`, `C26(KDV)`; 파티션 부속 `[M+] KABDV`, `[M+] KT1DV-PC`, `[M+] PC Panel`, `[M+] ABM30-PC-`, `[M+] T2FDV-3M`; 특수 `_CL DOOR(1600)/(2000)`, `_CL_PC240`, `_CL PC(437)/(320)` [source: session-netflix-seoul-check | as-of: 2026-12-14]
- [M+] 블록에는 속성(ATTRIB)이 하나도 없고, Zone 경계와 도면 안 스케줄 표(ACAD_TABLE)도 없다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 도어 태그 형식: `[GEN] / FRAME:C26 FSDU / LEAF:N54T FGD / UW:1100 <LH> / UC:12 (LH:2578) / K:PC / H:WC / DATE:260701`; 다른 접두어 [GEN-1600], [GEN-2000], [ASD-SEC], [SEC-6F그린룸] [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 도어 태그는 최종 발송본에만 나타나므로 SO 단계 입력용이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- LM은 `-CLESTRA SCOPE` 선 길이 합으로 구하며, 설계팀 선제작 엑셀과 8F는 정확히, 6F는 260624본에서 정확히 맞았다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- SCOPE 선은 직선 구간마다 한 개이고 선 끝에 벽마감(KAB)·끝마감(ABM)·라운드 블록이 있어, 끝 블록 수로 그 수량을 센다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- PC는 항상 도어 옆에 도어에서 1,085 또는 1,385 mm 고정 거리로 놓이므로 "도어당 PC 1개" 기본 규칙에 예외를 사람이 지우는 방식이 된다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 인테리어 설계사가 보낸 파티션 타입 도면에는 Clestra 레이어가 없어 제품 모델을 자동으로 읽을 수 없고 사람이 지정해야 한다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 평면이 한 도면에 두 벌(X 약 172 m 간격) 있어 한 벌의 값만 취해야 한다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 영업 견적 마크업 도면 규칙
- 영업이 견적용으로 마크업한 도면(예: A1001~A1004)에서 제품 모델은 레이어로 고른다: 구간마다 `-CLESTRA-GLASS(D)-`(이중유리), `-SOLID-`, `-GLASS(S)-`, `-BLIND-` 치수선([[quotation-drawing-rules]]) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 도어·PC·부속은 `-CLESTRA-견적-` 레이어 텍스트 태그(DOOR, DOOR_P, PC300, KAB, KT1, ABL, ABM)로, 라운드는 ROUND 텍스트로 표시하며 zone은 파일(층마다 한 파일)로 나뉜다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 이 도면의 치수 합과 태그 수만으로 견적 스프레드시트의 층별 LM과 도어·PC·라운드 수가 정확히 재현됐다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 디자이너는 `-CLESTRA AREA` 레이어도 쓴다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 설계팀 엑셀 규칙
- 설계팀 선제작 엑셀의 "도면물량" 시트: KLS 길이 = LM − 도어 폭, KDV 길이 = KLS 길이 − PC 폭, 정척 개수 = 길이 / 3000 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 선제작 엑셀은 차수별 시트(예: 선제작1차-R2최종, 2차)로 나뉘고 시트에 Job ID, CH·PH, 층별 LM, 품목 수량, 도어를 RH/LH/RHR/K/H로 나눈 수가 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## DWG 전수 분석에서 나온 자동화 근거 (Drawings management)
- 영업 견적 표시 도면의 NOTE(신규) 숫자는 견적서 LM과 모든 샘플에서 같아, 도면→견적 LM 기준값으로 쓸 수 있다([[quotation-drawing-rules]]). [source: session-drawings-management | as-of: 2026-12-14]
- 견적 도면의 레이어→제품 매핑은 프로젝트마다 달라 도면마다 사람이 레이어를 견적 품목에 연결해야 하고, 태그 별칭 사전이 필요하다. [source: session-drawings-management | as-of: 2026-12-14]
- 사용자([[seyong]])는 견적 표시 도면 검증 결과가 "설계 자동화에도 필요합니다"라고 했다. [source: session-drawings-management | as-of: 2026-12-14]
- 2026-12-14 제안된 설계 자동화 우선순위: 1) 블록 이름 → Item 사전([[code-cad-block-name]]), 2) 2026 도어 태그 파서 → [[doctype-door-hardware-spec]]([[code-door-tag]]), 3) 레이어 정규화 사전, 4) 설계 기본값(유리 H = CH − 30, 프로파일 재고 3250, PC = 도어 UW 옆, AS 1000/1200, 화이트보드 975), 5) 도곽에 Job ID 속성 추가([[design-drawing-standard]]). [source: session-drawings-management | as-of: 2026-12-14]
- 견적 LM과 최종 설계 LM은 범위가 같으면 ±2–5% 차이이며, SCOPE 기반 대조는 2026년 도면부터만 가능하다. [source: session-drawings-management | as-of: 2026-12-14]
- DWG 수량 산출·분석 도구와 데이터는 [[clestra-server]] `~/opt/takeoff`에 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 2011–2026 전수 분석에서는 도어 태그 유무가 '발송' 파일 여부와 상관없었다(발송본·그 외 모두 27%). Netflix의 "도어 태그는 최종 발송본에만" 규칙은 다른 프로젝트에는 일반화되지 않는다. [source: session-drawings-management | as-of: 2026-12-14]
- PC 거리 1,085/1,385mm는 2026 M+ 도면(최빈 1070/1370)의 계열이고, 2021–25 M+는 도어 폭 ±30(970/1270, 1030/1330), M1 시대는 1185/1210/1085/1010이었다. [source: session-drawings-management | as-of: 2026-12-14]
- `-CLESTRA SCOPE` 레이어는 2025년 4파일, 2026년 54파일에만 있어, SCOPE 길이 = LM 규칙은 2025–26 도면에만 적용된다. [source: session-drawings-management | as-of: 2026-12-14]

## 표준화 제안(2026-12-14, 문서 제안)
- 견적 레이어 이름을 고정하고 레이어 → [[doctype-quotation-master]] ID Code 대응표를 둔다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- zone을 파일 분할 대신 닫힌 폴리라인 레이어로 표시한다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 평면이 복제된 도면에서는 한 벌에만 수량을 표시한다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 구현 현황: hooks.py 연결 (2026-12-14 main 5e52238b 기준)
- [[doctype-clestra-sales-order]] `on_update`의 첫 훅 `drawing_converter.pipeline.run`이 첨부된 DWG/DXF 도면을 인쇄용 PNG로 자동 변환(캐싱)하고, 무거우면 자동으로 enqueue한다 [source: repo-hooks | as-of: 2026-12-14]
- `jinja.methods`의 `drawing_annotation.render_annotated_drawing`은 주석 도면(도면 이미지 + 하드웨어 텍스트 오버레이) HTML을 PBM Door 섹션 인쇄에 넣는다 [source: repo-hooks | as-of: 2026-12-14]
- `doctype_js`로 [[doctype-project-billing-master]](override 편집)와 Clestra Sales Order(미리보기)에 공용 다이얼로그 `drawing_annotation_forms_v7.js`가 붙는다 [source: repo-hooks | as-of: 2026-12-14]
- patches.txt의 주석 도면 패치: `add_drawing_annotation_fields`, `remove_annotation_placer_page`, `rename_annotation_source_sales_order` [source: repo-hooks | as-of: 2026-12-14]

## 이력: AI 도입 계획의 CAD 자동화 (EXCOM 덱, 2026-11)
- AI 도입 계획([[artifact-ai-adoption-plan]])은 CAD 반복 작업 자동화를 H2 2027 시작 목표로 두고, 설계자 동의를 받아 반복 단계를 먼저 확인한 뒤 시작한다고 했다([[ai-adoption]]). [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 예로 든 CadCraft(v0.9)는 AI가 형상을 제안하고 설계자가 수락하는 초기 도구이며 AutoCAD 작업 흐름 밖에서 돈다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 2026-11-17 덱([[artifact-ai-excom]])은 설계자 PC(이미 RTX 5060 그래픽카드 보유)에서 반복 CAD 단계를 자동 기록해 자동화 도구로 바꾸자고 했고, 이 분석에는 설계자 동의와 사전 고지가 필요하다고 적었다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 결정 대기
- 결정 대기(topic 124): 블록 이름 → Item 사전과 2026 도어 태그 → Door Hardware Spec 파서 중 무엇부터 할지, 디자인팀이 CLESTRA FORM 도곽에 Job ID([[code-job-id]])를 추가할지. [source: session-drawings-management | as-of: 2026-12-14]
