---
name: doctype-team-monthly-report
description: Team Monthly Report(팀 월간보고). Monthly Business Review 회의마다 팀별로 만드는 월간 실적·계획 보고서(제출형) — 지난달 초안 자동 생성, 엑셀 붙여넣기, SO·스케줄 자동 채우기를 지원
aliases: ["Team Monthly Report", "팀 월간보고", "팀 보고서", "팀별 보고", "TMR", "월간보고"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Team Monthly Report`는 Clestra App 모듈(폴더 `clestra_app`)의 제출형(is_submittable) 커스텀 DocType이다; 이름 규칙 `format:{operation_meeting}-{report_team}`, title_field `team_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: KR Team Leader, System Manager; DocType 설명은 "월간 운영회의를 위한 한 팀의 보고로 수치와 주요 이슈를 담는다" [source: repo-doctypes | as-of: 2026-12-14]
- 필드 11개; 필수 `operation_meeting` → Link [[doctype-monthly-business-review]], `report_team` → Link [[doctype-operation-report-team]] [source: repo-doctypes | as-of: 2026-12-14]
- Table `numbers` ("Figures") → [[doctype-team-report-number]] (자식 표 12개 필드: section, row_no, row_label, col_label, col_no, value, text, is_percent, period, unit, is_calc, has_value) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: meeting_month, result_month, team_name, sequence, figures_html(HTML), key_issues·key_issues_plan(Text Editor "Key Issues"/"Plans"), amended_from [source: repo-doctypes | as-of: 2026-12-14]
- 보고 수치를 채우는 원천 DocType: [[doctype-fabrication-schedule]](설계팀), [[doctype-production-schedule]](생산팀) — 두 DocType 설명에 명시 [source: repo-doctypes | as-of: 2026-12-14]

## 구조와 이름
- [[doctype-monthly-business-review]] 회의 하나에 팀별 보고서가 붙고, 이름은 `OM-2026-12-SALES`처럼 회의 번호 + 팀이다 [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-03 기준 팀 보고서는 238건이었다 [source: session-eclestra-main | as-of: 2026-12-03]
- 회의 링크 필드 `operation_meeting`의 label/options가 2026-12-03 "Monthly Business Review"로 바뀌었다(필드명은 유지) [source: session-eclestra-main | as-of: 2026-12-03]

## 작성 권한
- `validate`와 `before_cancel`에서 `check_writer()`를 부르고, `flags.from_meeting`이 없고 사용자가 편집 권한이 없으면 PermissionError를 낸다 [source: session-eclestra-main | as-of: 2026-12-03]
- 편집 권한은 [[doctype-operation-report-team]]의 `can_edit(team, user)` 규칙을 따른다(작성자 목록이 비면 모두 가능, Administrator·System Manager는 항상 가능) [source: session-eclestra-main | as-of: 2026-12-03]
- 편집 권한이 없으면 JS `tmr_can_edit`가 `frm.disable_form()`과 안내 문구를 띄운다 [source: session-eclestra-main | as-of: 2026-12-03]

## 화면 동작 ([[session-wiki]]가 코드로 확인)
- 회의를 만들면 팀별 초안이 지난달 내용으로 채워지고, Draft에서만 고치며 다 쓰면 Submit한다; "Load Previous Month"는 지난달 내용으로 다시 채운다; Submit 뒤 수정은 위키에 Cancel → Amend로 안내됐다. [source: session-wiki | as-of: 2026-12-03]
- 엑셀 붙여넣기는 회색 칸(합계·비율)을 건너뛰고 저장할 때 자동 계산하며, 숫자가 아닌 칸은 그대로 두고 표 밖으로 넘친 값은 버린다. [source: session-wiki | as-of: 2026-12-03]
- Key Issues / Plans는 보고서 폼에서는 위·아래로, 회의 화면에서만 왼쪽·오른쪽으로 놓인다; 작성자가 정해지지 않은 팀 보고서는 [[role-kr-team-leader]] 누구나 고칠 수 있다; "+ Row" 버튼은 월별 실적처럼 달마다 쌓이는 표에는 없다(eClestra Main의 요청 문구와 달라 코드 기준으로 위키에 씀). [source: session-wiki | as-of: 2026-12-03]
- 알림 메일은 회의 날짜 3일 전 09:00에 가고, 지난달과 바뀐 줄은 노란색으로 표시된다. [source: session-wiki | as-of: 2026-12-03]
- "Fill Dealer L/M from Sales Orders"는 결과 월 Dealer 물량과 물량 연 실적 누계 두 칸만 채우며 금액·CH 칸은 채우지 않는다. [source: session-wiki | as-of: 2026-12-03]

## 작성 편의 기능 (2026-12-03)
- 2026-12-03 "팀 월간보고 작성 편의 제안 5가지"가 모두 진행됐다: 붙여넣기 그리드, 키보드 이동, 지난달 대비 변경 강조, 마감 3일 전 알림 메일, Dealer L/M 자동 채우기와 사용 방법 위키 [source: session-eclestra-main | as-of: 2026-12-03]
- `tmr_paste`: 클릭한 칸부터 탭/줄바꿈 그리드를 붙여넣고 입력칸이 없는 칸은 건너뛰며 잘못된 값·표 밖 칸 수를 알려 준다; `tmr_parse`는 `,` `₩$€¥`를 받고 `(x)`를 `-x`로 읽는다 [source: session-eclestra-main | as-of: 2026-12-03]
- `tmr_move`: Enter/Shift+Enter와 화살표로 칸 이동 [source: session-eclestra-main | as-of: 2026-12-03]
- 사용 방법 위키([[eclestra-wiki]]) /wiki-kr/team-monthly-report가 발행되었고 보고서 안내 문구에 "사용 방법" 링크가 있다 [source: session-eclestra-main | as-of: 2026-12-03]

## Sales Order 자동 채우기 (영업팀 Dealer L/M)
- 2025-01~2026-11 보고 값을 SO 자료와 대조한 결과 맞는 항목은 영업팀 Dealer 물량(L/M) 하나였고, 8~10월 보고 값 38.26 / 1.70 / 28.30과 일치했다 [source: session-eclestra-main | as-of: 2026-12-03]
- 영업팀(SALES) 초안에 "Fill Dealer L/M from Sales Orders" 버튼이 있고, 해당 월 주문 목록을 보여 준 뒤 확인하면 월 값과 연 누계를 넣는다(저장은 작성자가 직접) [source: session-eclestra-main | as-of: 2026-12-03]
- 규칙 `dealer_lm_from_so(name)`: [[doctype-clestra-sales-order]]에서 company='Clestra Korea', docstatus=1, workflow_state='Approved', mpr like '7%', serial_no like '01%', approved_date가 그 달인 주문의 `grand_total_lm` 합계 [source: session-eclestra-main | as-of: 2026-12-03]
- 연 누계(YTD) = 지난 보고서의 `수주 (Dealer%` / `물량%` / `연 실적 누계` + 이번 달, 1월은 이번 달 값 [source: session-eclestra-main | as-of: 2026-12-03]
- 12월 보고서 기준 5건, 26 L/M, 누계 281.55가 들어가는 것을 확인했다 [source: session-eclestra-main | as-of: 2026-12-03]
- 채울 수 없는 항목: 금액(CH·OPW·합계)은 SO 금액이 공장 공급가라 고객 계약 금액과 다르고 eClestra에 계약 금액이 없다; CH 물량은 맞는 달이 2개뿐; 디자인팀 생산스케줄은 생산 주차 자료가 없었다(2026-12-04 전까지) [source: session-eclestra-main | as-of: 2026-12-03]

## 디자인팀·생산팀 채우기 (2026-12-04)
- 2026-12-04 디자인팀·생산팀 초안에 "Fill from Fabrication Schedule" / "Fill from Production Schedule" 버튼이 생겼다; 채울 값을 표로 먼저 보여 주고 Fill을 누르면 그 칸만 바뀌며 합계 칸은 저장할 때 다시 계산된다 [source: session-eclestra-main | as-of: 2026-12-04]
- 원천은 [[doctype-fabrication-schedule]](디자인팀)과 [[doctype-production-schedule]](생산팀)이다 [source: session-eclestra-main | as-of: 2026-12-04]
- 생산팀 L/M 규칙: 끝난 주는 실적, 남은 주는 계획, 생산 기록이 없는 주는 디자인팀 예상 물량을 쓴다(11월 보고서도 그렇게 되어 있었음) [source: session-eclestra-main | as-of: 2026-12-04]
- 지난달 칸과 연 누계는 그달 모든 주에 실적이 있을 때만 채우고, 연 누계는 지난 보고서 누계 + 그달 값이다 [source: session-eclestra-main | as-of: 2026-12-04]
- `SCHEDULE_ROWS`: DESIGN은 PTN 국내/해외, OPW, Clg, W/C, Waiting; PRODUCTION은 PTN 국내/해외, DIRECT Worker/Normal/Over, TEMPORARY Worker/Normal/Over 행을 채운다 [source: session-eclestra-main | as-of: 2026-12-04]
- `schedule_figures(name)` 칸 규칙: 주 칸은 `N월 W주`(연도는 회의 연도, N이 회의 월보다 작으면 다음 해); 월 칸 `N월( 예상)?`은 그달 주 합계(인원은 마지막 주 값); `YYYY 년 N월`은 그달 모든 주에 실적이 있을 때만; `YYYY 년 누계` = 지난 보고서 "%년 누계" + 그달(1월은 그달만) [source: session-eclestra-main | as-of: 2026-12-04]
- 인원 행은 그 주에 인원 필드가 하나라도 입력됐을 때만 채운다(OT 0이 건너뛰어지던 문제를 고친 규칙) [source: session-eclestra-main | as-of: 2026-12-04]
- 확인 창은 행 × 열 피벗 표에 출처 위첨자(D=design, P=plan, A=actual, Y=ytd)를 보여 준다 [source: session-eclestra-main | as-of: 2026-12-04]
- 12월 보고서 모의 채우기: DESIGN 49주 국내 20, 해외 262; PRODUCTION 49주 국내 28, 해외 273.6, 인원 25/950/0/1/38 [source: session-eclestra-main | as-of: 2026-12-04]
- 연 누계 시험(롤백): 국내 4177 + 48.31 = 4225.31, 해외 3875 + 238.82 = 4113.82 [source: session-eclestra-main | as-of: 2026-12-04]
- 위키 /wiki-kr/team-monthly-report에 "디자인팀·생산팀: 스케줄에서 채우기" 절이 2026-12-04 추가됐다 [source: session-eclestra-main | as-of: 2026-12-04]

## 운영 현황
- 2026-12-03 Monthly Business Review 첫 회의(OM-2026-12)의 실제 작성 현황은 0 / 10이었다. [source: session-wiki | as-of: 2026-12-03]
