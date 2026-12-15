---
name: artifact-drawing-automation-analysis
description: 분석 문서 "eClestra 도면 기반 견적·설계·SO 자동화 분석"(2026-12-14, Seyong 대상). Netflix Seoul 실제 파일로 검증한 도면→견적·설계·SO 자동화 가능성, 작도 규칙, 필드 매핑, 단계별 진행안
aliases: ["eClestra 도면 기반 견적·설계·SO 자동화 분석", "도면 기반 견적·설계·SO 자동화 분석", "도면 자동화 분석 문서", "drawing automation analysis"]
metadata:
  type: document
---
## Current picture
- 2026-12-14 개정본이며, 초안(NAS·eClestra를 직접 못 본 상태)을 NAS 원본과 eClestra 서버 세션 조회로 검증해 고친 것이다; 대상 [[seyong]], 예시 [[netflix-seoul]] [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 견적 자동 산출: "도면에서 물량 자동 추출 + 화면에서 사람이 확인"하는 반자동이 현실적이고, 층별 도어·KAB·KT1·ABM·PC 수는 최종 견적과 맞았으며 LM은 손 입력값이라 도면 치수로 다시 구해야 한다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 설계 자동화: 판넬 분할·도어 개구부 배치·입면도 초안은 규칙 기반으로 가능하나, 건축 평면에서 완성 설계까지 한 번에 만드는 것은 권하지 않는다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- SO 자동 작성이 가장 빨리 효과를 보며, 1순위는 설계팀 엑셀 "(선제작)Netflix Seoul.xlsx" 차수별 시트를 Design Request나 SO 품목 행으로 가져오는 것이고 도면은 수량 검증용이다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 가장 큰 수정: 도면 블록에는 속성(ATTRIB)이 없고 도어 사양은 MTEXT 태그로 들어 있으며, SO의 실제 원천은 설계팀 엑셀이다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 대체된 초안 가정(~2026-12-14): 파티션 선 길이 합 = LM, 블록 속성 TYPE·WIDTH, Zone 경계 폴리곤, ODA File Converter 2차 변환기, "Design Request 품목 행 자동 생성" 1순위 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- LM: 설계 PL 도면은 -CLESTRA-DIM(GLASS 12T) 치수 합 + 도어 폭 + PC 폭이 견적 LM과 −0.6~−0.9% 차이로 맞고, 영업 견적 표기 도면은 NOTE(신규) 숫자가 LM 정본이다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- DWG 변환: 물량 산출은 별도 경로의 [[libredwg]] 0.15 dwg2dxf(Netflix DWG 64/64 통과), 미리보기는 /usr/local 0.13.4 유지, ODA 불필요로 확정(2026-12-14) [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 영업 견적 표기 규칙은 2023-03부터 412개 프로젝트에서 쓰였고 샘플 12건 중 9건이 최종 견적과 거의 맞았다([[quotation-drawing-rules]]) [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 제안 DocType(운영 미반영): [[doctype-drawing-takeoff-rule]](레이어·블록 패턴 → ID Code), [[doctype-drawing-import]](도면 추출 → Design Request/SO 초안) [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 진행안: 1 조사 완료(2026-12-14) → 2 SO 자동 작성 PoC → 3 견적 물량 PoC(첫 산출물 유리발주서) → 4 설계 보조 → 5 표준 정착 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 남은 확인: 양개 2000 힌지 정본(도면 H:PC 대 엑셀·SO H:WC)과 DHS -GEN-2000-01 처리, 블록 속성 도입 가능 여부 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- CONFLICT(문서 안): 2장 추출 방법 1번은 여전히 "실패하면 ODA File Converter"로 남아 6장의 libredwg 0.15 확정과 어긋난다 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 다른 절: 문서 개요, 요약 결론, 0장 확인 범위, 1장 기반, 1-1 도면 규칙, 1-2 엑셀 견적 대응, 1-3 작도 규칙, 1-4 샘플 검증, 2장 자동 견적, 3장 설계 자동화, 4장 SO 자동 작성, 5장 진행안, 6장 접근 상태, 부록 [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 문서 개요
- claude.ai 아티팩트(Claude Doc), 마지막 수정 2026-12-14, 대상 [[seyong]]; 예시 프로젝트는 [[netflix-seoul]](넷플릭스 센트로폴리스 6-9F, PROJ-1K0-02373-000-001)이다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 본문은 제안추가 {+…+}/제안삭제 [-…-] 표시가 있는 개정본이며, 초안(작업 환경이 회사 tailnet 밖이라 NAS·eClestra를 직접 못 본 상태)을 2026-12-14 NAS 원본과 eClestra 서버 세션 조회로 검증해 고친 것이다([[session-netflix-seoul-check]], [[session-drawings-management]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 다룬 질문: 질문 2 견적 자동 산출, 질문 3 설계 자동화, 질문 4 SO 자동 작성([[drawing-automation]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 요약 결론
- 견적 자동 산출: 가능하지만 "도면에서 물량 자동 추출 + 화면에서 사람이 확인"하는 반자동이 현실적이다; 설계팀 PL 도면은 레이어·블록 이름 규칙이 일정해 층별 도어·KAB·KT1·ABM·PC 수가 최종 견적과 맞았고, LM은 견적에서 손 입력한 값이라 도면 치수로 다시 구해야 한다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 초안 결론 "정확도는 도면에 파티션 레이어나 도어 블록이 일정한 규칙으로 들어 있느냐에 달려 있다"는 개정에서 위 문장으로 대체됐다(~2026-12-14). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 설계 자동화: 판넬 분할, 도어 개구부 배치, 입면도 초안 생성은 규칙 기반으로 가능하나, 건축 평면에서 완성 설계까지 한 번에 만드는 것은 예외(기둥, 커튼월, 천장 단차)가 많아 권하지 않는다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- SO 자동 작성: 셋 중 가장 빨리 효과를 볼 수 있으며, Netflix에는 Design Request([[doctype-design-request]])가 0건이고 SO 품목은 설계팀 엑셀 "(선제작)Netflix Seoul.xlsx" 차수별 시트에서 나오므로 이 엑셀을 Design Request나 SO 품목 행으로 가져오는 것이 첫 단계, 도면은 수량 검증용이다([[preproduction-request]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 초안은 "Design Request 품목 행만 도면에서 자동으로 만들면 나머지는 기존 로직" 흐름을 1순위로 봤다(~2026-12-14 개정 전). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 가장 큰 수정: 도면 블록에는 속성이 없고, SO의 실제 원천은 설계팀 엑셀이다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 0장. 확인 범위(개정본)
- NAS 견적 폴더: 견적 엑셀 5개(최종 261021), PCS 예산서 2개(02360, 02373), PL-06~09 DWG(0624·0629본) 확인. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- NAS 설계 폴더: 작업/최종 PL 도면, 설계팀 엑셀 "(선제작)Netflix Seoul.xlsx", 유리발주서 엑셀, SO 요청서 PDF 확인. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- eClestra SO: 서버 세션 조회로 02373 Clestra Sales Order([[doctype-clestra-sales-order]]) 7건(승인 5, 취소 2), One Clestra SO([[doctype-one-clestra-so]]) 4건, SO Scan([[doctype-so-scan]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- eClestra 소스(GitHub unspaces/eClestra): Clestra Sales Order, Sales Order Finished Items, Clestra Quotation, Quotation Master, Design Request, Door Hardware Spec, drawing_converter, SO Scan, NAS 연동 코드 확인. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 프로젝트 관계: 02360 = 목업·R200, 02373 = 본물량 계약. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 초안 0장(제안삭제 표)은 NAS 견적·설계 폴더는 작업 환경이 Tailscale 밖이라, eClestra SO 목록은 작업 환경 네트워크에서 eclestra.com이 막혀 접속하지 못했다고 적었고, 프로젝트를 "02373 = KR-NETFLIX SEOUL, 같은 현장 PROJ-1K0-02360-000-002(KR-NETFLIX KOREA)와 관계 확인 필요"로 적었다(~2026-12-14 개정에서 위 줄로 대체). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 1장. 이미 갖춰진 기반
- drawing_converter: 서버에 [[libredwg]](dwg2dxf, dwg2SVG)와 ezdxf가 있고 DWG/DXF → PNG 미리보기와 캐시가 동작한다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 서버 libredwg 0.13.4: 5MB 넘는 평·입면 DWG 18개(PL-06~09 전부)가 dwg2dxf 도중 멈추고, 작은 파일 12개는 SORTENTSTABLE 때문에 ezdxf가 거부하며, dwg2SVG 폴백은 레이어·블록이 없어 물량 산출에 못 쓴다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 서버 검증(2026-12-14): Netflix DWG 64개 중 0.15는 64개, 0.13.4는 22개가 변환·ezdxf 읽기에 성공; 0.15는 별도 경로(/home/frappe/opt/libredwg-0.15)에 설치, 미리보기용 /usr/local 0.13.4는 유지(0.15 dwg2SVG는 SVG가 커서 8MB 넘는 도면 미리보기가 25MB 한도를 넘음), 물량 산출 코드는 0.15 dwg2dxf를 전체 경로로 부르며 ODA는 필요 없다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 초안은 ODA File Converter를 두 번째 변환기로 둘 것을 권했다(~2026-12-14 개정 전, libredwg 0.15로 대체). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- NAS 연동: project_photo/nas.py([[nas-photo-sync]])와 SO Scan이 DSM FileStation API와 읽기 전용 계정으로 NAS를 읽는다; 설계 폴더(03. dwg(backup CD))는 동기화 대상이 아니고 SO Scan은 "01. SO Scan" 폴더만 본다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 견적 모델([[doctype-clestra-quotation]]): 행마다 Zone, Zone CH, Wall LM(section_length), 도어 세트(Frame / Active Leaf / Inactive Leaf / Hardware), 수량, 폭, Quotation Master([[doctype-quotation-master]], ID Code 단가); 판넬 면적 = (Wall LM − 도어 폭×수량 − PC 폭×수량) × CH 자동 계산. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- Netflix 실제 견적은 엑셀 "Clestra Quotation (Netflix Korea_261021).xlsx"이며 공식 ROUNDUP((LM − 단일도어×1.1 − 양개×1.5 − PC×0.3)×2.65, 1)을 쓰고 LM은 층별 손 입력이다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- SO 모델([[doctype-sales-order-finished-items]]): zone_name, item_type(Door/Leaf/Panel/Option), item_code, width, height, ch, ph, planned_qty, 색상 8종, door_hw_spec, 힌지·키퍼 방향, 리프 치수, 유리 A/B; Design Request Finished Items도 거의 같은 필드라 "Get Items from Design Request"로 옮겨진다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 핵심 원칙: 새 파이프라인 출력을 "Clestra Quotation 행"과 "Design Request 품목 행"에 맞추면 단가·면적·VP·SO·PBM은 기존 로직이 처리하고, 도면에서 뽑을 물량은 층별 LM, 도어 세트 수와 폭, PC 수, CH 네 가지다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 1-1. 실제 도면 규칙(설계팀 PL 도면)
- 블록에 속성(ATTRIB)이 하나도 없고 도어 사양은 블록이 아니라 MTEXT 태그로 들어 있다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 표: 단위 $INSUNITS=4(mm), 버전 AC1021~AC1032 혼재(PL-06(261022) AC1021, PL-08(260624) AC1024) / 파티션 = -CLESTRA-PARTITION 선·블록(선 길이 합은 LM 아님: 양면선·마구리선 포함) / 단일 도어 블록 [M+ DOOR-S] c26-54T FGD(new) / 양개 도어 _CL DOOR(1600), _CL DOOR(2000)(견적은 "양개 제외" 후 추가 견적) / 도어 사양 -CLESTRA-DOOR(TYPE) MTEXT 태그와 지시선 / 부속 [M+] KABDV, [M+] KT1DV-PC, [M+] ABM30-PC-, [M+] T2FDV-3M(블록 개수 = 수량) / PC [M+] PC Panel(300), _CL_PC240, _CL PC(437), _CL PC(320)(폭이 이름에) / PC 타공 -CLESTRA-PC NOTE 글자 A/B/C / 유리 -CLESTRA-DIM(GLASS 12T)·(GLASS 10T) 치수(치수값 = 유리 폭, 평·입면 중복) / 라운드 -CLESTRA NOTE "ROUND", "ROUND(by Int.)"(인테리어 공급분) / CH 메모 "전량동일 CH : 2650", 입면 치수 2645(실제 발주 2645) / Zone·스케줄 표 없음(층 = 도면 단위, PL-06 = 6F). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 도어 태그 예: [GEN] / FRAME:C26 FSDU / LEAF:N54T FGD / UW:1100 <LH> / UC:12 (LH:2578) / K:PC / H:WC / DATE:260701([[code-door-tag]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 견적 폴더 0624본 PL-08은 한 모델공간에 같은 평면이 두 벌(X 약 170m 차이)과 입면도가 함께 있어 집계 전에 평면 한 벌을 골라야 하고, 인테리어 원본(접수 폴더)에는 Clestra 레이어가 거의 없다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 1-2. 엑셀 견적 ↔ Clestra Quotation 대응
- 확인 기준: GitHub origin/main(2026-12-11) 코드와 운영 eClestra 읽기 전용 API(2026-12-14); 운영 견적 3건, Netflix 건 없음; 새 구조를 쓰는 건 QTN-26-09-28-1 하나((Wall LM 8.0 − 도어 2.0) × 2.7 = 16.2 M2), APPLE 견적 QTN-26-09-22-1은 Wall LM 없이 면적 직접 입력한 이전 방식. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 대응표: 층별 블록(6F~9F) ↔ Item zone, zone_ch / 판넬 LM(P열 손 입력) ↔ section_length(도면에서 채울 값) / ROUNDUP 식 ↔ normalize_items (Wall LM − Σ폭×수량)×CH 소수 1자리 올림(엑셀은 모듈 폭 고정, eClestra는 실제 폭) / 도어 한 줄 ↔ door_group + door_part + qty_per_door(인쇄는 도어 세트 한 줄) / "Mplus Partition, Acc'y" 묶음(ABL·ABM·KAB·KT1) ↔ accy_consol / Management fee 15%(층별) ↔ mgmt_fee_pct, zone_fees() / Adjustment(−11% − 595,085원) ↔ additional_discount_percentage, discount_amount / 원가 열 AA10 공장·AC40 유리·AB20 시공…SP1 로열티 ↔ Quotation Master 비용코드, aa10_result~sp1_result / 라운드 파티션 ↔ Quotation Master 181건 중 라운드 ID Code 없음 / PCS 예산서 엑셀 ↔ PCS DocType([[doctype-pcs]], project, quotation, 단계별 예산 Initial → Final, 2026-11-30 추가). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- Netflix 품목은 라운드를 빼면 모두 Quotation Master에 있다: KDV(판넬), P1B-C26-4054(44)(단일 프레임), P1B-P-C26-4054(44)(양개 프레임), 54T FGD A/I(문짝), PC, KABDV, KT1DV, ABM30, ABL; 양개 프레임 P1B-P-* 행 Door Set Type이 "Single Door"로 들어 있어 확인 필요. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 로컬 체크아웃(2026-03)에는 zone, section_length, Quotation Master가 없어 최신 코드 기준으로 개발해야 한다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 라운드 ID Code 제안(운영 미반영): KDV-R200 "Mplus Double Glazed Round Partition (R200)" Nos 751,000원(AA10 395,200 · AB20 100,000 · AD43 11,856 · AD41 11,856 · AB52 29,323 · SP1 16,756), PC-R "Mplus Power Column Round Panel" Nos 620,000원(폭 300~650), KDV-R700(선택) 단가 미정; "Minus Glass (M2)"(197,000원/M2)는 최종 수량 0이라 코드 없음, "ROUND(by Int.)"는 인테리어 공급분이라 대상 아님. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 연결할 Item 코드는 API 권한(Item 403)으로 확인하지 못해 설계팀 확인이 필요하다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 1-3. 디자인팀 DWG로 본 업무 순서·작도 규칙
- 목표 흐름: 견적에서 사람이 제품 모델과 설치 구역 지정 → LM 자동 산출·도어·PC 행 자동 기입 → 디자인팀([[role-kr-design-team]]) 컨펌 → 선제작요청서·유리발주서 → 사람이 Door Hardware Spec([[doctype-door-hardware-spec]]) 지정·최종 컨펌 → SO 작성. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 분석 파일: 견적 표기도면 A1001~A1004와 KJU 사본, 인테리어 원본(251016, 260630), 6F 작업도면 6개 차수, 6~9F 260727 도면; 원본은 바꾸지 않고 내려받은 사본은 분석 후 지웠다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 견적 단계 수작업이 이미 '모델 + 구역 지정'이다: 제품 모델은 레이어(-CLESTRA-GLASS(D)- 복층, -SOLID- 솔리드, -GLASS(S)- 단판, -BLIND-) 치수선(레이어마다 3000mm 범례 치수 1개), 도어·PC·부속은 -CLESTRA-견적- 텍스트 태그(DOOR, DOOR_P, PC300, KAB, KT1, ABL, ABM, T2F, T2DV), 라운드는 -CLESTRA NOTE(신규)- 레이어 ROUND, 신규/재고는 NOTE(신규)/(재고), 구역(층)은 파일 단위(A1001 6F ~ A1004 9F), 층 합계 LM은 NOTE(신규) 숫자 텍스트(예: 53745.000)([[quotation-drawing-rules]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 251202 견적 재현 표(평면 1벌): 6F LM 53.745=53.745, DOOR 17/DOOR_P 0, PC300 17, ROUND 9 / 7F 37.747, 14/1, 14, 5 / 8F 98.735 대 98.734, 32/1, 32, 8 / 9F 95.740 대 95.74, 33/1, 31, 8 — 모두 엑셀과 일치; 평면 2벌(X 약 92.7m 간격)이라 원값은 2배. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 251202 엑셀 면적식은 =ROUNDUP((LM − 도어 − 양개×1.5 − PC×0.3)×2.6, 1)이었고 라운드는 판넬 차감 행과 개수 행으로 따로 들어갔다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 업무 순서(Netflix): 2025-07-31 설계 작업 요청서(영업→디자인팀, 8-9F 선작업) → 2025-10-16 인테리어 CAD 수령·1차 평입면 → 2025-12-02 영업 견적 표기·견적 엑셀 → 2026-02-11~05-28 인테리어 변경 반복 → 2026-04-06/05-11 목업 S/O 의뢰(54T/70T 도어) → 2026-06-15~07-02 최종 파티션 타입도 → 2026-07-01 SO 요청서(CH 2650) → 2026-07-20/08-27/09-23 1~3차 실측 → 2026-07-27 PC 타공 확정 → 2026-08-19~11-25 변경 접수·개정·발송(PL-06(261022)-발송R, PL-08(261125)-발송, 선제작 N차·유리발주서·빌링). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 작업/최종/이전 차수 수: PL-06 17, PL-07 11, PL-08 17, PL-09 10; 파일 이름 `PL-<층>(YYMMDD)[-발송][-R]`, 접수 폴더 이름 `YYMMDD(사유)`(접수 폴더 이름이 곧 변경 사유 기록). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 차수별 레이어: 견적 표기(251202) -CLESTRA-견적-·GLASS(D)-/SOLID- 치수·NOTE / 디자인 1차 -CLESTRA-PARTITION([M+] 블록)·-CLESTRA AREA·-DIM(GLASS 12T/10T)·-ELEVATION·-VIEW·-FORM(도곽: 현장명·도면번호·날짜) / 260219 [M+ DOOR-S] 도어 블록·70T 상세 / 260624 -CLESTRA SCOPE(-CLESTRA AREA 대체)·[M+] PC Panel·_CL DOOR(1500) / 261022 발송R -CLESTRA-DOOR(TYPE) 도어 태그·-CLESTRA-PC NOTE(A/B)·-CLESTRA-DATA. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 인테리어 파티션 타입도(01. L6 System Partition Type_260630)에는 Clestra 레이어가 없어(-CLESTRA-PARTITION에 점 5개뿐) 제품 모델을 자동으로 뽑을 수 없고 사람 지정 단계가 꼭 필요하다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 설계 작도 규칙: LM = -CLESTRA SCOPE 폴리선 길이 합(260727 기준 6F 56.54, 7F 38.41, 8F 94.74, 9F 90.92 대 선제작 엑셀 57.1/38.04/94.74/90.6; 6F 260624본 57.10; 6·7·9F는 평면 2벌이라 반으로). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- SCOPE 선은 직선 구간 하나에 하나(열린 폴리선, T자·코너 연결 없음)이고 끝에 벽 마감 [M+] KABDV(8F 70끝 중 42), 끝 마감 ABM30, 라운드가 붙어 끝 블록 수가 KAB·ABM·라운드 수량이다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- PC는 [M+] PC Panel 삽입점이 가장 가까운 도어 삽입점에서 1,085 또는 1,385mm(6F 14개, 8F 32개 모두)라 '도어 1개당 PC 1개, 도어 옆 고정 위치'를 기본으로 하고 예외만 사람이 지운다; 8F는 도어 33, PC 32+1(_CL PC). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 도어 블록 이름 = 프레임·문짝 형식([M+ DOOR-S] c26-54T FGD(new), [M+ D.A] C26(WC.A)/C26(KDV)), 특수 치수는 이름에 폭(_CL DOOR(1500/1600/2000), _CL PC(435), _CL_PC240)([[code-cad-block-name]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 도어 태그는 SO 직전에 붙는다: 260624본에는 없고 261022 발송본에만 있으며, DATE:260701은 SO 요청일이다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 표준화 제안(운영 미반영): 견적 — ① 견적 레이어 이름 고정 + 레이어→Quotation Master ID Code 매핑표(GLASS(D)→KDV, SOLID→솔리드 코드, ROUND→KDV-R200 등) ② 구역을 닫힌 폴리선 레이어(예: -CLESTRA ZONE + 구역명 텍스트)로 표시 ③ 평면 사본은 물량 사본 하나만 표기하거나 -CLESTRA-FORM 도곽으로 구분. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 표준화 제안: 디자인 컨펌 — LM = SCOPE 길이, KLS = LM − 도어폭, KDV = KLS − PC폭, 개수 = 길이/3000(도면물량 시트 규칙), 블록 수 → 선제작요청서, GLASS 12T/10T 치수 → 유리발주서; SCOPE는 구간마다 별도 선·끝 블록 필수, 견적과의 차이(실측)는 구역별 차이표로. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 표준화 제안: SO — 사람이 Door Hardware Spec 지정·최종 컨펌, 자동은 도어 블록 + 태그(FRAME/LEAF/UW/핸드/K/H) → SO 도어 행; 태그 형식 고정, 힌지 정본(H:PC/H:WC)은 실무자 확인 중. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 1-4. 다른 프로젝트 샘플 검증(견적 표기 도면)
- 영업 견적 표기 규칙은 2023년 3월부터 412개 프로젝트에서 쓰였고, 샘플 12건 중 9건은 도면 수량이 최종 견적과 거의 맞았으며, NOTE(신규) 숫자는 표기된 모든 샘플에서 견적서 LM과 mm까지 같았다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 견적 폴더 Quotation/# Project (영업_견적) DWG 6,728개 중 -CLESTRA-견적- 레이어 파일 1,328개(412개 프로젝트, 최초 2023-03-02; 2023년 176, 2024년 393, 2025년 440, 2026년 319); 설계 03. dwg(backup CD)/2021-2030 4,135개 중 24개(2025·2026 폴더만, 견적 폴더 사본). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 샘플 판정: HUG 부산(2026) LM 일치, Netflix(2026) 일치, BIFC 22F(2025) 일치, AMAZON(2025) 일치, TTA(2025) 일치, 한국증권금융 앵커원(2025) 일치, 퀄컴 수원(2025) 일치, 현대차 판교 10F 철거·재사용(2025) 대체로 일치(도어·PC ±1), 아이티센(2024) LM 일치, SSB(2024) 일부 불일치(KAB 18 대 KABDV 12), Texas Instruments(2023) 일치, 카카오 판교(2023) 일치, VWGK(2023) LM 근사(−0.5%); 맨텍·Credit Suisse는 대조 안 함. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 규칙 판정: 모델 레이어 이름은 2023년부터 같지만 뜻하는 제품은 다름(BLIND = ALMA 무빙월·매직유리·복층유리, SOLID = 무빙월 등) / 태그 이름 다양(부분) / NOTE(신규) = LM(같음) / 3000mm 범례(부분) / 구역 = 파일(Netflix·AMAZON만) / 평면 두 벌(흔함) / ROUND(미확인) / 철거·재사용 현장은 -1CLESTRA-<품목> 신규-/해체재사용- 레이어(별도 규칙). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 자동화 반영 6가지: 1) 레이어→ID Code 매핑은 도면마다 사람이 정함(화면에 레이어별 길이, 범례 있으면 기본값) 2) 태그 별칭 사전(DOOR·DOOR1040·FGD → 단일 도어, DOOR_P → 양개, DOOR_S·ASD → 스틸 도어, PCnnn → PC 폭 nnn)을 Drawing Takeoff Rule([[doctype-drawing-takeoff-rule]]) 별칭 행으로 3) LM 정본은 NOTE(신규) 숫자, 치수 합은 교차 확인(차이 0.1% 넘으면 사람에게) 4) "파일 = 층" 가정 금지, 평면 영역을 나눠 사람이 지정 5) 표기 여부는 레이어 목록이 아니라 그린 치수·글자 수로 판정 6) 철거·재사용 레이어용 규칙 별도. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 미확인: 설계 도면 규칙([[design-drawing-standard]]; SCOPE 길이 = LM, PC 1,085/1,385mm, 도어 태그는 최종 송부본에만)은 다른 프로젝트로 검증하지 않았고 ROUND 표기도 라운드 현장 샘플이 없었다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 방법: NAS 읽기 전용([[clestra-server]]에서 SMB), 레이어 목록은 libredwg 0.15 dwglayers, 수량은 dwg2dxf → ezdxf, 견적서는 SCHEDULE OF RATES·견적내역서 시트 P열과 ROUNDUP 수식 안 LM. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 2장. 도면 업로드 → 수량 계산 → 자동 견적
- 입력별 가능성: 전용 레이어·블록 DWG/DXF → LM·도어 세트(높음, 규칙 지킨 도면이면 LM ±3% 기대) / 고객·건축 평면 DWG → 영업이 파티션 경로를 찍는 반자동 / 벡터 PDF → 낮음 / 스캔 PDF·이미지 → AI 비전 대략 개수, 견적 근거로 어려움. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 추출: DWG → DXF(dwg2dxf), ezdxf로 모델스페이스 읽기; LM은 -CLESTRA-PARTITION 선 길이 합으로 못 씀(7F 122m 대 견적 38m), -CLESTRA-DIM(GLASS 12T) 치수 합 + 도어 폭 + PC 폭이 견적 LM과 −0.6~−0.9% 차이로 맞음. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 추출: 도어·부속은 블록 이름으로 세고 사양은 -CLESTRA-DOOR(TYPE) MTEXT를 정규식으로 읽어 가장 가까운 도어 블록에 붙임; 층은 도면 단위, 평면 두 벌·입면 혼재 시 평면 영역 먼저 선택; CH는 메모(2650)보다 입면 치수(2645) 우선 + 사람 확인; 단위는 $INSUNITS로 mm 확인. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 초안의 추출 가정(레이어 LINE/LWPOLYLINE 길이 합, INSERT 블록 속성 TYPE·WIDTH, Zone 경계 폴리곤·shapely, "CH 2700" 텍스트·속성)은 2026-12-14 개정에서 틀린 것으로 대체됐다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 매핑 규칙: 새 DocType "Drawing Takeoff Rule"([[doctype-drawing-takeoff-rule]]; 레이어·블록 이름 패턴 → Quotation Master ID Code / item_type)로 코드 수정 없이 늘리고, 결과로 Clestra Quotation 초안 행(Zone, Zone CH, Wall LM, 도어 Frame·Leaf 행)을 만들어 normalize_items가 면적·세트를 계산(제안). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 사람 확인 지점: 끊긴·겹친 선, explode된 블록, 기존 벽·신규 파티션·철거 범위, 유리 사양·하드웨어·색상(대개 도면에 없음), 평면 두 벌·입면 혼재, 메모 CH 2650 대 발주 2645, 인테리어 공급분(ROUND(by Int.))과 영업이 뺀 항목(양개 제외); 확인 화면은 도면 미리보기 위에 인식한 벽·도어를 색으로 겹쳐 그 자리에서 고치게 한다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 검증(최종 견적 261021 "260710 저철분 (야간) (층별) (양개 제외)" 시트, G-TOTAL 587,000,000원, 견적/도면): 단일 도어 6F 18/18, 7F 16/16, 8F 33/33, 9F 34/34; KAB 18/18, 14/14, 35/35, 32/31; KT1 14/14, 14/14, 31/31, 31/31; ABM 1/1, 0/0, 2/2, 0/0; PC 15/15, 14/14, 33/33, 31/31. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- LM(견적/설계팀 엑셀, m): 6F 51.863/57.1, 7F 38.036/38.04, 8F 92.713/94.74, 9F 90.57/90.6; 도면에서 구한 LM은 견적 초안 값으로 쓰고 이후 실측값으로 바꾼다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 초안 검증 목표는 "LM ±3%, 도어 수 일치"였다(~2026-12-14 개정 전). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 대조표 집계 기준: 6F는 최종 PL-06(261022), 8F는 견적 폴더 PL-08(260624)의 평면 한 벌을 직접 셌고, 7F·9F는 서버 세션 집계이며, PC는 [M+] PC Panel과 _CL PC 블록을 합친 값이다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- CONFLICT: 개정본에서도 2장 "추출 방법" 1번은 "DWG → DXF: dwg2dxf, 실패하면 ODA File Converter"로 고쳐지지 않고 남아 있어, 6장의 "ODA 대신 libredwg 0.15" 확정과 문서 안에서 어긋난다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 3장. 설계 업무 자동화
- A. 판넬 분할(가장 쉬움): 벽 구간 길이 − 도어 개구부를 Design Request의 panel_module_size(1000 / Equal / Customize) 규칙으로 판넬 폭 목록화 → 품목 행; Netflix에서는 프로파일 정척 수량이 핵심(설계팀 "도면물량" 시트: LM − 도어 폭 = KLS 길이, − PC 폭 = KDV 길이, 3m 단위로 KLP·KLS·KDV 개수). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- B. 입면도 초안: ezdxf가 표준 블록(판넬, 도어 프레임, CL/CH, Base)을 배치하고 치수를 넣은 DXF를 만들고 설계자는 AutoCAD에서 마무리. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- C. CAD 표준화: 도어·판넬을 Dynamic Block과 속성(ZONE, ITEM, W, H, CH, HW)으로 통일하면 AutoCAD Data Extraction으로 스케줄 표가 나와 SO 자동화 입력이 된다(지금은 속성 없음). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- D. 실측 연동: 실측 높이·길이 입력 시 A·B 재계산. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- E. 유리발주서 자동 생성(새 항목): 최종 PL-06 -CLESTRA-DIM(GLASS 12T) 치수 폭(594, 794, 832, 842, 898, 931, 965, 1075 등)과 개수가 유리발주서 S-165·S-196·S-226의 6F 행 합계와 맞고 높이는 PH 2620; 평·입면 중복이라 한쪽만 센다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 4장. 설계 완료 → SO 자동 작성
- Netflix 실제 흐름: 설계팀 엑셀 차수별 시트(선제작1차-R2최종, 2차(양개도어), 3차·4차(ASD)) → PDF 출력 → One Clestra SO 또는 Clestra Sales Order에 수기 입력; Design Request 0건. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 자동화 흐름: 차수별 시트 → Design Request 초안(Finished Items) → "Get Items from Design Request" → Clestra Sales Order 초안; 도면 파싱은 엑셀 수량 검증용. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 필드 매핑(원천 → SO 필드, 판정): 엑셀 시트(발주 차수) 이름 → zone_name(SO Zone은 공간이 아니라 발주 차수, 예: 선제작2차-R2, PC add; 도면에는 없음) / 엑셀 NAME·블록 이름 → item_type, item_code(도어·PC·KAB·KT1·ABM은 블록 이름, KLP·KLS·KDV·Bead·Cap·810901SVo는 LM 공식) / 태그 UW·엑셀 UW·블록 이름 → width / 입면 치수·엑셀 CH·PH(2645/2620) → height, ch, ph(엑셀 우선) / 태그 LH:2578 → leaf_height / 블록·태그 수·엑셀 층별 열 → planned_qty(PC·KAB ±1) / 태그 <LH>/<RH>/<RHR> → handle_direct / UC:12 → under_cut / K:, H: → keeper, hinge(양개 2000은 도면 H:PC, 엑셀·SO H:WC로 다름) / 접두사 [GEN], [GEN-1600], [GEN-2000], [ASD-SEC] → door_hw_spec(2차 양개 2000 행은 -SW-P-GEN-01 사용, -GEN-2000-01 미사용) / 메모 COLOR: c7099·엑셀 Color 7099 → color_*(단일 색) / 엑셀 머리글 Job ID(1K0-02373-000-001-00) → project, job_id / 메일·영업 판단 → remark(불가). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 초안 매핑(블록 속성 ZONE→zone_name, ITEM→item_code(item_code_zone_query), W/H 속성, HW 코드→door_hw_spec, 폴더·파일명 Job ID→project(SO Scan 매칭 규칙 재사용) 등)은 블록 속성이 없어 개정에서 대체됐다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 구현안: 새 DocType "Drawing Import"([[doctype-drawing-import]]; project, 원본 NAS 경로 또는 첨부, 상태, 추출 결과 JSON, 매칭 안 된 행, 만들어진 Design Request / SO 링크), frappe.enqueue 백그라운드 변환·추출, Item 미매칭 행 표시 후 사용자가 골라 "Design Request 만들기", 자동 생성 문서는 항상 Draft·기존 검증과 승인 워크플로 유지. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 1순위: 설계팀 엑셀(TYPE/PART/NAME/CH/PH/UW/층별 수량/LM/Remark 열)은 1차 시트 수량이 One Clestra SO SOR202607-0040과 같아 차수별로 가져오는 것이 가장 빠르고 정확하며 Drawing Import는 그다음 단계. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 5장. 단계별 진행안
- 1 조사: 완료(2026-12-14), 남은 확인은 양개 2000 힌지 정본과 DHS -GEN-2000-01 처리(실무자 확인 중). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 2 SO 자동 작성 PoC: 설계팀 엑셀 차수별 시트 → Design Request 또는 SO 품목 초안. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 3 견적 물량 PoC: 레이어·블록 이름 규칙 + MTEXT 태그 파서 + 평면 영역 선택 + 확인 화면; 첫 산출물은 유리발주서 자동 생성. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 4 설계 보조: 판넬 분할 규칙 엔진과 입면 DXF 생성. 5 표준 정착: 도면 템플릿·블록 라이브러리 배포, 비정형 도면 AI 보조 검토. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 6장. 추가 정보·접근 상태
- 파일 접근: 해결(읽기 전용 계정으로 DSM API 사용); 동기화: 해결(견적 폴더 13개 항목 확인). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 견적 기준 파일: 최종 견적은 261021 파일 "260710 저철분 (야간) (층별) (양개 제외)" 시트(G-TOTAL 587,000,000원)와 추가분 "261021" 시트로 보이며 영업 확인 필요. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 디자인팀 관행 남은 질문: 블록에 속성을 넣을 수 있는지, 도면과 엑셀이 다를 때(양개 2000 힌지) 어느 쪽이 정본인지. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 실측 기록: 설계 폴더에 접수/260720(1차실측), 260827(2차실측), 260923(3차실측)이 있으나 형식은 아직 안 봄. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 프로젝트 관계: 02360은 목업(SO-2360-001)과 R200(SO-2360-002), 02373은 본물량 계약; 본계약 예산서가 02360으로 시작했다가 02373으로 바뀌었고 유리발주서 머리글에는 "Netflix Seoul (2360)"이 남음; PROJ-1K0-02360-000-001과 -002는 같은 job의 중복 레코드지만 병합하지 않는다(2026-12-14 결정). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 견적 도구: 엑셀이며 eClestra Clestra Quotation에는 Netflix 건이 없다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 서버 설치: ODA 대신 libredwg 0.15로 충분(맥에서 PL-06·PL-08 변환 확인 → 서버 별도 경로 설치 64/64 통과), 미리보기는 /usr/local 0.13.4, 0.15는 물량 산출 코드에서만 전체 경로로 쓰기로 확정(2026-12-14). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 부록. 읽기 전용 조사 스크립트
- drawing_survey.py: eClestra 서버에서 bench execute로 실행하면 NAS 두 폴더를 읽기 전용 계정으로 내려받아 서버 임시 폴더에서만 읽고 지우며 NAS·eClestra에 아무것도 쓰지 않는다; 결과는 ~/drawing-survey/netflix_seoul_survey.json. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 결과 내용: 폴더별 파일 목록·확장자 분포, DWG/DXF 단위·레이어별 엔티티 수와 선 길이·블록 이름/개수/속성·자주 나오는 텍스트·치수 개수, 엑셀 시트 이름과 앞부분 행, PDF 앞 3쪽 텍스트, 이 프로젝트의 Clestra Sales Order·품목 행·채워진 필드·Design Request 목록; 실행 전 dwg2dxf, ezdxf, openpyxl 확인 필요. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
