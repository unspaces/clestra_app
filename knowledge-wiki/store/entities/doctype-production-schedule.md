---
name: doctype-production-schedule
description: Production Schedule. 구미 생산팀 주간 생산 계획·실적 문서(엑셀 Yps49.xlsx 대체, 주마다 1건); 생산팀 Team Monthly Report와 Project 히트맵의 원천
aliases: ["Production Schedule", "생산팀 스케줄", "Yps49", "Production Schedule Status"]
metadata:
  type: doctype
---
## Current picture
- 구미 생산팀의 주간 계획·실적 문서로 주마다 1건(이름 예 2026-W49)이며 2026-12-04 엑셀 Yps49를 대체해 신설됐다 [source: session-eclestra-main | as-of: 2026-12-04]
- 주문 줄(Production Schedule Item)에 SO를 고르면 프로젝트·S/O 날짜·Ex Work가 채워지고, 계획·실적 L/M·SQM·SQE는 직접 적는다(계획 L/M 자동 채움은 틀린 값 때문에 뺐다) [source: session-eclestra-main | as-of: 2026-12-04]
- plan_lm·actual_lm은 PTN 줄 합계(OPW·CLG·WC·ACC 제외)이고, 월간보고 기준은 week_end가 지났으면 실적, 아니면 계획이다 [source: session-eclestra-main | as-of: 2026-12-04]
- 2026-12-09부터 Production Schedule Status 리포트에서 주 칸을 더블클릭해 바로 고치고 인원·근무시간 6줄을 주마다 입력한다(커밋 19c5570b) [source: session-eclestra-main | as-of: 2026-12-09]
- 쓰는 곳: 생산팀 Team Monthly Report의 "Fill from Production Schedule", Project Activity 히트맵 [source: session-eclestra-main | as-of: 2026-12-04]
- 권한: System Manager·Manufacturing Manager 전체, Manufacturing User 읽기·쓰기, Design User·KR Team Leader 읽기 [source: session-eclestra-main | as-of: 2026-12-04]
- 데이터 공백: W45~47 문서가 없고(2026-12-04), W49 실적이 입력되지 않았다(2026-12-09) [source: session-eclestra-main | as-of: 2026-12-09]
- 다른 절: DocType 정의, 구조, 필드와 규칙, 엑셀 이관, 현황 리포트, Status 리포트에서 바로 편집, Project 연동, 바로가기, 변경 이력, 미결·데이터 공백 [source: session-eclestra-main | as-of: 2026-12-09]

## DocType 정의 (repo 기준)
- `Production Schedule`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 track_changes, title_field `week`, 이 자료에는 autoname이 없음 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design User, KR Team Leader, Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: 구미 공장([[gumi-factory]])의 주간 생산 일정(주문별 계획·실적 수량과 인력)이며 생산팀 월간 보고를 채운다 [source: repo-doctypes | as-of: 2026-12-14]
- 필드 16개: week(필수), week_start, week_end, plan_lm, actual_lm, items(Table "Orders"), direct_workers, direct_normal_hours, direct_ot_hours, temp_workers, temp_normal_hours, temp_ot_hours, total_hours, required_hours, hours_per_sqe, remarks [source: repo-doctypes | as-of: 2026-12-14]
- Table `items` → [[doctype-production-schedule-item]] (자식 표 18개 필드: sales_order → [[doctype-clestra-sales-order]], serial_no, division(CHROK/CHKK/CHHK/CHINDIA/CIC FRANCE/CHTC), project_name(필수), paint_color, 계획·실적 L/M·SQM·SQE, 납기·리드타임·Ex Work) [source: repo-doctypes | as-of: 2026-12-14]

## 구조 (2026-12-04 신설)
- 주(LW)마다 한 건이고 문서 번호는 `2026-W49` 형식이다 [source: session-eclestra-main | as-of: 2026-12-04]
- 주문 줄에 판매 주문(Sales Order)을 고르면 프로젝트, S/O 날짜, Ex Work가 채워지고, 계획·실적 L/M, SQM, SQE는 직접 적는다 [source: session-eclestra-main | as-of: 2026-12-04]
- 인원과 근무시간을 적으면 총 근무시간과 Hours per SQE(엑셀의 P)가 자동 계산된다 [source: session-eclestra-main | as-of: 2026-12-04]
- 생산팀 [[doctype-team-monthly-report]]의 "Fill from Production Schedule" 버튼 원천이다 [source: session-eclestra-main | as-of: 2026-12-04]

## 필드와 규칙
- 이름은 주 라벨(예: 2026-W49)이고 week는 set_only_once; 머리 필드 week_start, week_end, plan_lm(읽기 전용), actual_lm(읽기 전용), items 표 [source: session-eclestra-main | as-of: 2026-12-04]
- 인원 필드 6개: direct_workers, direct_normal_hours, direct_ot_hours, temp_workers, temp_normal_hours, temp_ot_hours; 계산 필드 total_hours, required_hours(hrs 합계), hours_per_sqe(total / 실적 SQE) [source: session-eclestra-main | as-of: 2026-12-04]
- 자식 표 `Production Schedule Item`: sales_order(Clestra Sales Order Link, docstatus 1만 고름), serial_no(fetch), division, project_name(필수, fetch_if_empty), paint_color, product_type, hrs, so_received(approved_date fetch), required_delivery, lead_time, ex_work(ex_work_date fetch), plan_lm(fetch 없음), plan_sqm, plan_sqe, actual_lm, actual_sqm, actual_sqe, remarks [source: session-eclestra-main | as-of: 2026-12-04]
- 처음에는 Sales Order를 고르면 주문 전체 L/M이 계획 칸에 자동으로 들어가 틀린 값(예: CIC 문짝 줄에 472)이 생겨, 계획 L/M은 직접 적게 바꿨다 [source: session-eclestra-main | as-of: 2026-12-04]
- plan_lm에서 fetch_from/fetch_if_empty를 뺀 이유: fetch_if_empty는 값이 0이거나 비면 저장마다 다시 가져와 ACC 줄과 SG OFFICE OPW에 SO 전체 grand_total_lm(예: CIC PANGYO 472.28)이 들어갔기 때문이다 [source: session-eclestra-main | as-of: 2026-12-04]
- division Select 값: CHROK, CHKK, CHHK, CHINDIA, CIC FRANCE, CHTC; 비어 있으면 SO 회사로 정한다 [source: session-eclestra-main | as-of: 2026-12-04]
- 회사 → division 매핑(DIVISION_OF): Clestra Korea→CHROK, Clestra K.K.→CHKK, Clestra Hong Kong→CHHK, Clestra Singapore→CHHK, Clestra India→CHINDIA, Pune Factory→CHINDIA, Clestra China→CHTC, Taicang Factory→CHTC ([[clestra-korea]], [[clestra-kk]], [[clestra-hong-kong]], [[clestra-singapore]], [[clestra-india]], [[pune-factory]], [[clestra-china]], [[taicang-factory]]) [source: session-eclestra-main | as-of: 2026-12-04]
- plan_lm·actual_lm은 PTN 줄 합계이고, product_type이 OPW, CLG, WC, ACC로 시작하면 PTN이 아니다 [source: session-eclestra-main | as-of: 2026-12-04]
- 월간보고 기준(basis)은 week_end가 오늘 전이면 actual, 아니면 plan이다 [source: session-eclestra-main | as-of: 2026-12-04]
- 권한: System Manager·Manufacturing Manager 전체, Manufacturing User 읽기·쓰기, Design User·KR Team Leader([[role-kr-team-leader]]) 읽기 [source: session-eclestra-main | as-of: 2026-12-04]

## 엑셀 이관 (2026-12-04)
- 11-30 엑셀 자료 10주(48주~다음 해 4주)를 [[clea]] 이름으로 넣었고 모든 주 합계가 엑셀 S-T 행과 같았다(예: 48주 계획 258.38, 실적 257.13, P 1.21) [source: session-eclestra-main | as-of: 2026-12-04]
- 엑셀 주별 계획/실적: W48 258.38/257.13, W49 301.6, W50 601.77, W51 267.92, W52 320.89, W53 285, W01 200, W02 300, W03 200, W04 370; W48 hours per SQE 1.2144 [source: session-eclestra-main | as-of: 2026-12-04]
- 엑셀에 인원수가 없어 48·49주 인원 25명/1명은 11·12월 보고서 값을 넣었다 [source: session-eclestra-main | as-of: 2026-12-04]
- 엑셀 가져오기 때 페이지 머리글 행("P R O J E C T")이 CHTC 아래 품목으로 들어가 지웠고, G열이 비고 M열에 글자가 있으면 type "ACC"로 넣는다 [source: session-eclestra-main | as-of: 2026-12-04]

## 현황 리포트 Production Schedule Status (2026-12-04)
- 주문 줄마다 주차별 L/M을 보여 주고 부서(CHROK, CIC FRANCE 등)별로 묶으며, 끝난 주는 실적(파란 막대), 남은 주는 계획(회색 막대)이고 필터로 계획만·실적만 볼 수 있다 [source: session-eclestra-main | as-of: 2026-12-04]
- 아래 합계: 국내/해외 L/M, 계획, 실적, 달성률, 디자인 예상 물량, 인원, 근무시간, Hours/SQE; 위쪽 카드: 지난주 실적, 달성률, Hours/SQE, 이번 주 계획 [source: session-eclestra-main | as-of: 2026-12-04]
- 차트는 계획·실적 막대와 디자인 예상 선으로, 생산 계획이 디자인 예상과 얼마나 다른지 보여 준다 [source: session-eclestra-main | as-of: 2026-12-04]
- Manufacturing 워크스페이스와 Business Review KR([[business-review-kr]])의 Team Schedules 카드에서 열고 Export로 엑셀을 받을 수 있다 [source: session-eclestra-main | as-of: 2026-12-04]
- 48주 계획 258.38, 실적 257.13, 달성률 99.5%, Hours/SQE 1.21로 엑셀과 같았다 [source: session-eclestra-main | as-of: 2026-12-04]

## Status 리포트에서 바로 편집 (2026-12-09)
- 2026-12-09 [[seyong]]이 디자인 스케줄([[doctype-fabrication-schedule]])과 같은 방식을 생산팀에도 적용하라고 해서, 주문 줄의 주 칸을 더블클릭해 고치게 했다(끝난 주는 실적, 남은 주는 계획이 바뀜; 화면의 파란/회색 기준과 같음) [source: session-eclestra-main | as-of: 2026-12-09]
- 그 주 문서가 없으면 새로 만들고, 0을 넣으면 그 주에서 그 항목을 지운다; Type, Color, Ex Work를 고치면 그 주문의 모든 주에 반영된다 [source: session-eclestra-main | as-of: 2026-12-09]
- 기존 "Workers" 줄 대신 인원·근무시간 6줄(직접 인원, 직접 정상·연장 시간, 임시 인원, 임시 정상·연장 시간)을 넣어 주마다 바로 입력한다 [source: session-eclestra-main | as-of: 2026-12-09]
- "Add Order Line" 버튼으로 주문을 고르거나 프로젝트 이름을 넣어 줄을 추가한다; "Add Line"이라 하면 회계 앱 번역 때문에 "분개라인 추가"로 보여 이 이름을 썼다 [source: session-eclestra-main | as-of: 2026-12-09]

## Project 연동
- Project 화면 Activity에는 판매 주문 → Project 경로로 Production Schedule 주문 줄이 읽기 전용으로 나온다(Project 세션 [[session-project]] 구현) [source: session-eclestra-main | as-of: 2026-12-04]
- Project Activity 히트맵에서 구미공장 일정은 초록으로 해당 주 월~금에 칠해지며, SO 번호로 Project([[doctype-project]])를 찾는다(2026-12-04 기준 56행 중 SO가 적힌 25행만 표시) [source: session-project | as-of: 2026-12-04]
- 2026-12-09부터 리포트에서 문서가 없는 주를 편집하면 그 주 문서가 만들어져 품목 몇 개만 있는 주가 생길 수 있으나, 히트맵은 그 Project의 SO가 걸린 품목만 읽고 날짜가 채워지므로 영향이 없다 [source: session-project | as-of: 2026-12-09]

## 바로가기
- 2026-12-04 [[seyong]] 요청으로 Production Schedule 바로가기를 Manufacturing 워크스페이스 맨 윗줄 Door Hardware Spec 다음에 넣었다(그 줄이 4칸이라 아랫줄에 보임) [source: session-eclestra-main | as-of: 2026-12-04]
- 열람 가능 역할: Manufacturing User/Manager, Design User, KR Team Leader [source: session-eclestra-main | as-of: 2026-12-04]

## 변경 이력
- df9b60c5: 생산팀 Production Schedule(+Item) 신규 — 엑셀 Yps의 주별 계획·실적 L/M, 인원·시간; Script Report Production Schedule Status [source: repo-git-log-part2 | as-of: 2026-12-07]
- 편집 변경(Production Schedule .py와 Status 리포트 .py·.js)은 2026-12-09 커밋 `19c5570b`로 main에 올라갔다 [source: session-eclestra-main | as-of: 2026-12-09]
- 19c5570b: Production Schedule Status에서 바로 편집 — `set_cell`은 그 주 문서·항목이 없으면 만들고 물량이 모두 비면 항목을 지움(끝난 주 = 실적, 남은 주 = 계획), Type·Color·Ex Work, 인원 6줄(`set_manpower`)이 Workers 줄을 대신, 버튼 이름 Add Order Line("Add Line"은 accounting_kr([[accounting-kr]]) 번역이 '분개라인 추가'라서) [source: repo-git-log-part2 | as-of: 2026-12-09]

## 미결·데이터 공백
- 2026-12-04 기준 W45~47 문서가 없어 11월 실적과 연 누계는 아직 채울 수 없었다 [source: session-eclestra-main | as-of: 2026-12-04]
- 2026-12-09 기준 W49 실적이 입력되지 않아 요약에 실적 0, 달성률 0%로 나왔다 [source: session-eclestra-main | as-of: 2026-12-09]
- 생산팀 엑셀은 Yps49 한 개뿐이라 여러 주 가져오기는 지난 주 파일을 /private/files/에 올려야 할 수 있었다(2026-12-09 기준 미업로드) [source: session-eclestra-main | as-of: 2026-12-09]
