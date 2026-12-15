---
name: doctype-fabrication-schedule
description: "Fabrication Schedule. 디자인팀 엑셀 \"Expected Fabrication Schedule\"(주차별 예상 제작 물량)을 옮긴 문서; 디자인팀 Team Monthly Report의 원천이며 Project당 한 문서로 재설계 중이다"
aliases: ["Fabrication Schedule", "Expected Fabrication Schedule", "EXPECTED FABRICATION SCHEDULE", "디자인팀 스케줄", "디자인 스케줄", "2026-43WK", "Fabrication Schedule Status", "fabrication_schedule"]
metadata:
  type: doctype
---
## Current picture
- 디자인팀이 쓰던 스케줄 엑셀(Expected Fabrication Schedule)을 옮긴 문서이고, 프로젝트와 제품 종류마다 한 건이다 [source: session-eclestra-main | as-of: 2026-12-04] [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙 `FS-.#####`, 모듈 Clestra App, 주차 물량은 자식 표 weeks([[doctype-fabrication-schedule-week]])에 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 디자인팀 [[doctype-team-monthly-report]]의 "Fill from Fabrication Schedule" 버튼 원천이다 [source: session-eclestra-main | as-of: 2026-12-04]
- 계산: scheduled = 주별 합계, balance = total - produced - scheduled; Cancelled는 월간보고 합계에서 뺀다 [source: session-eclestra-main | as-of: 2026-12-04]
- 2026-12-09 2026년 1~50WK 엑셀 49개로 프로젝트 줄 181개를 다시 만들었다(기존 36건 수정, 145건 신규) [source: session-eclestra-main | as-of: 2026-12-09]
- 각 주의 물량은 그 주가 마지막으로 나온 엑셀 파일의 값을 쓴다 [source: session-eclestra-main | as-of: 2026-12-09]
- 2026-12-09부터 리포트 Fabrication Schedule Status에서 칸을 바로 고친다(`set_cell`, Add Project Line) [source: repo-git-log-part2 | as-of: 2026-12-09]
- 결정(2026-12-09): Project당 문서 하나로 바꾸고 Quantity 표와 Weeks만 남기며 나머지 칸은 [[doctype-project]] Details 탭으로 옮긴다 [source: session-eclestra-main | as-of: 2026-12-09]
- repo 정의(2026-12-14)는 아직 프로젝트·제품 종류별 구조(필드 17개, project_name·region·category 필수)다 [source: repo-doctypes | as-of: 2026-12-14]
- Project 칸 추가와 Project 생성은 2026-12-09부터 [[session-project]] 소관이다 [source: session-eclestra-main | as-of: 2026-12-09]
- 짝짓기 2차 verdict: keep 36 / use second 41 / several 32 / other company 9 / create new 46(진행 중 22) [source: session-eclestra-main | as-of: 2026-12-09]
- 2026-12-09 사용자가 181줄 중 13줄을 기존 Project 11개에 직접 연결했다 [source: session-project | as-of: 2026-12-09]
- 미결: 새 Project 칸 3개 승인, CH-FRANCE CIC 회사(Clestra Illkirch/Paris), Delay·Completed 상태 위치, 고객 모르는 줄을 UNKNOWN MIGRATED로 둘지 [source: session-eclestra-main | as-of: 2026-12-09]
- 미결: Sales 이니셜 J.L이 누구인지 불분명하다 [source: session-eclestra-main | as-of: 2026-12-09]
- 다른 절: 구조, DocType 정의, 필드와 규칙, 코드 규칙, 바로가기, 현황 리포트, 2026년 전체 재구축, Status 리포트에서 바로 편집, Project 연결 재설계, Project 쪽 제안과 진행, 변경 이력 [source: session-eclestra-main | as-of: 2026-12-09]

## 구조 (2026-12-04 신설)
- 디자인팀이 쓰던 스케줄 엑셀(2026-43WK 10.14.xlsx의 Expected Fabrication Schedule)을 옮긴 문서이고, 프로젝트와 제품 종류마다 한 건이다 [source: session-eclestra-main | as-of: 2026-12-04]
- 필드: 지역, 계약 상태(C/AC/W/D), 예상 색상, 종류, Total/Produced, 주차별 물량; Balance는 엑셀처럼 자동 계산된다 [source: session-eclestra-main | as-of: 2026-12-04]
- 주차는 `49`나 `2027-1`처럼 적는다 [source: session-eclestra-main | as-of: 2026-12-04]
- 디자인팀 [[doctype-team-monthly-report]]의 "Fill from Fabrication Schedule" 버튼 원천이고, 생산 기록이 없는 주의 생산팀 L/M 대체값으로도 쓰인다 [source: session-eclestra-main | as-of: 2026-12-04]
- 11-30 엑셀 자료 36줄을 [[clea]] 이름으로 넣었고, 이 자료를 디자인팀이 이어서 쓸지 지울지는 결정 대기(보드 102번)였다 [source: session-eclestra-main | as-of: 2026-12-04]

## DocType 정의 (repo 기준)
- `Fabrication Schedule`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `FS-.#####`, title_field `project_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, KR Team Leader, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: 설계팀의 예상 제작 일정으로 프로젝트·제품 타입마다 한 줄이며 설계팀 월간 보고를 채운다 [source: repo-doctypes | as-of: 2026-12-14]
- 필드 17개; 필수(*): `project_name`, `region`, `category`; Link → [[doctype-project]]: `project`("Project Link"); Link → [[doctype-product-type]]: `product_type`("Type") [source: repo-doctypes | as-of: 2026-12-14]
- `region` 값: KOREA / KOREA-DEALER / CH-PUNE / CH-FRANCE CIC / CH-HK / CH-SGP / CH-KK / CH-TAICANG; `category` 값: PTN (L/M) / OPW (M2) / Ceiling (M2) / W/C (M2) [source: repo-doctypes | as-of: 2026-12-14] [source: session-eclestra-main | as-of: 2026-12-04]
- `status` 값: Contracted / Almost Contracted / Waiting / Delay / Completed / Cancelled [source: repo-doctypes | as-of: 2026-12-14]
- Table `weeks` → [[doctype-fabrication-schedule-week]] (자식 표 3개 필드: week(필수), week_start, qty(필수)) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: sales_person, create_project("Create New Project"), project_candidates(JSON), so_received, color("Expected Color"), total_qty, produced_qty, scheduled_qty, balance_qty, remarks [source: repo-doctypes | as-of: 2026-12-14]

## 필드와 규칙
- autoname `FS-.#####`, title_field project_name, track_changes; 자식 표 `Fabrication Schedule Week`(week Data, week_start Date 읽기 전용, qty Float) [source: session-eclestra-main | as-of: 2026-12-04]
- status: 빈 값, Contracted, Almost Contracted, Waiting, Delay, Completed, Cancelled(엑셀의 C/AC/W/D 계약 상태) [source: session-eclestra-main | as-of: 2026-12-04]
- category: PTN (L/M), OPW (M2), Ceiling (M2), W/C (M2); product_type은 [[doctype-product-type]] Link [source: session-eclestra-main | as-of: 2026-12-04]
- 기타 필드: project_name(필수), sales_person, project Link, so_received, color, total_qty, produced_qty, scheduled_qty(읽기 전용), balance_qty(읽기 전용), weeks, remarks [source: session-eclestra-main | as-of: 2026-12-04]
- 계산: 주를 정규화·정렬하고 같은 주가 두 번이면 오류; scheduled = 주별 합계, balance = total - produced - scheduled [source: session-eclestra-main | as-of: 2026-12-04]
- 월간보고 행 분류 `row_key`: OPW→opw, Ceiling→clg, W/C→wc, 그 밖에 status Waiting이면 waiting, region이 KOREA·KOREA-DEALER면 ptn_kr(국내), 나머지는 ptn_ov(해외); Cancelled는 합계에서 뺀다 [source: session-eclestra-main | as-of: 2026-12-04]
- 권한: System Manager·Design Manager 전체, Design User 읽기·쓰기, Manufacturing User·KR Team Leader 읽기 [source: session-eclestra-main | as-of: 2026-12-04]
- 주 표기는 `clestra_app/utils/week.py`의 `parse_week`로 읽어 월요일 날짜로 바꾸고(연도 없으면 올해 ±1 중 가까운 쪽) `week_label`은 `2026-W49` 형식이다; ISO 주는 목요일이 속한 달에 속한다(2026-W53=12월, 2027-W01~04=1월) [source: session-eclestra-main | as-of: 2026-12-04]
- 엑셀 대조: 디자인 주별 합계가 46~4주 모두 S-T 183행과 같았다(예: 49주 282, 50주 555, OPW 17/21/18) [source: session-eclestra-main | as-of: 2026-12-04]

## 코드 규칙 (2026-12-09)
- `STATUS_CODE`: Contracted→C, Almost Contracted→AC, Waiting→W, Delay→D, Completed→Done, Cancelled→X [source: session-eclestra-main | as-of: 2026-12-09]
- whitelisted `set_cell(name, field, value)`: 주 칸 필드명은 `wYYYYMMDD`(월요일)이고 값이 있으면 수정·추가, 0이면 행 삭제; status는 코드→값 변환, so는 so_received 체크; 그 밖에 project_name, sales_person, color, product_type, total_qty, produced_qty만 고칠 수 있다 [source: session-eclestra-main | as-of: 2026-12-09]
- 새 칸: `create_project`(Check, "Create New Project", project가 비었을 때만 보임), `project_candidates`(JSON, 숨김·읽기 전용, verdict·basis·candidates) [source: session-eclestra-main | as-of: 2026-12-09]
- 엑셀 이력 규칙: 같은 줄이 공백 뒤 다른 총량으로 다시 나오거나 옛 주가 모두 창 밖으로 밀린 뒤 총량이 바뀌면 새 세대(새 줄)로 나눈다; 문서 produced = max(0, 엑셀 H − 마지막 창 이전 이력 주 합계) [source: session-eclestra-main | as-of: 2026-12-09]
- `[CH-FRANCE]` 같은 지역 머리글은 REGION에 넣고, 모르는 `[...]` 머리글은 오류를 내며, 총량 없는 줄은 주 합계를 총량으로 넣는다 [source: session-eclestra-main | as-of: 2026-12-09]

## 바로가기
- 2026-12-04 [[seyong]] 요청으로 Fabrication Schedule 바로가기를 Selling 워크스페이스의 [[doctype-design-request]] 옆에 넣었다(Clea 이름, 재시작 없음) [source: session-eclestra-main | as-of: 2026-12-04]
- 열람 가능 역할: Design User/Manager, Manufacturing User, KR Team Leader [source: session-eclestra-main | as-of: 2026-12-04]

## 변경 이력 (repo-git-log-part2)
- df9b60c5: 디자인팀 Fabrication Schedule(+Week) 신규 — 엑셀 EXPECTED FABRICATION SCHEDULE의 프로젝트 줄 × 주차 물량; Script Report Fabrication Schedule Status(주 칸 막대·달 S-T·합계 줄·차트), utils/week.py ISO 주 해석; Selling·Manufacturing 워크스페이스 바로가기 [source: repo-git-log-part2 | as-of: 2026-12-07]
- 9336cdf1: Fabrication Schedule Status 리포트에서 엑셀처럼 바로 편집(주 물량·상태·Sales·S/O·Color·Type·Total·Produced·이름 칸을 더블클릭/Enter → `set_cell` 저장 후 재계산), Add Project Line 버튼, 끝난·취소된 줄도 보이는 주에 물량이 있으면 표시 [source: repo-git-log-part2 | as-of: 2026-12-09]
- 67f0ae5d: [[fabrication-project-match]] 화면 추가 — Fabrication Schedule에 `create_project`(Check, Project 세션 생성 큐)·`project_candidates`(숨은 JSON) 칸 [source: repo-git-log-part2 | as-of: 2026-12-09]

## 현황 리포트 Fabrication Schedule Status (2026-12-04)
- 2026-12-04 [[seyong]] 요청("엑셀 파일처럼 현황을 볼 수 있는 dashboard나 gantt chart")으로 만든 리포트이며, 프로젝트마다 한 줄, 주차마다 한 칸이고 물량 있는 칸을 막대로 칠해 간트처럼 보인다 [source: session-eclestra-main | as-of: 2026-12-04]
- 표는 엑셀처럼 PTN을 지역별로 묶고 OPW, Ceiling, W/C를 따로 묶으며, 칸 순서는 Total, Produced, Scheduled, Balance, 주차 칸(달마다 S-T 칸)이다 [source: session-eclestra-main | as-of: 2026-12-04]
- 아래 합계는 S-T(종류별), 국내, 해외, W-T(Waiting), G-T; 위쪽 카드는 이번 주·이번 달·다음 달 PTN 물량과 주차 미정 잔량; 차트는 주차별 국내·해외 누적 막대 [source: session-eclestra-main | as-of: 2026-12-04]
- 필터: 주차 범위(기본 4주 전~8주 뒤, 엑셀과 같음), 지역, 상태; 계약 상태는 색(C/AC/W/D)으로 보이고 프로젝트 이름을 누르면 문서가 열린다 [source: session-eclestra-main | as-of: 2026-12-04]
- Selling 워크스페이스와 [[business-review-kr]]의 Team Schedules 카드에서 열고 Export로 엑셀을 받을 수 있다 [source: session-eclestra-main | as-of: 2026-12-04]
- 주차별 합계가 엑셀 S-T 행과 같다(45주 178, 49주 282, 다음 해 4주 370) [source: session-eclestra-main | as-of: 2026-12-04]
- 디자인 엑셀 58행(CH-PUNE, 프로젝트 이름 없는 Mplus 70, 주차 없음)이 가져오기에서 빠져 Total·Balance가 엑셀보다 70 적었다(4,105 대 4,175; ~2026-12-09까지, 이후 "(No project name)" 줄로 넣음) [source: session-eclestra-main | as-of: 2026-12-04]
- 시작~끝 한 줄 막대 Gantt 보기는 주차별 물량을 못 보여 만들지 않았다 [source: session-eclestra-main | as-of: 2026-12-04]
- 2026-12-04 기준 Fabrication Schedule 36건 모두 project 칸이 비어 있어 Project 화면 Activity에는 디자인 기록이 아직 나오지 않았다(~2026-12-09까지; Project 세션이 Activity·heatmap에 스케줄을 읽기 전용으로 표시) [source: session-eclestra-main | as-of: 2026-12-04]

## 2026년 전체 재구축 (2026-12-09)
- 2026-12-09 [[seyong]]이 "프로젝트 단위로 문서를 열어서 수정한다면 사용자 기준에서 엑셀 파일이 더 편리 … Fabrication Schedule Status 에서 문서를 편집하고 수정할 수 있는게 … 더 직관적"이라며 /private/files/에 2026-1WK~50WK 엑셀(11WK는 연휴로 없음, 49개)을 올리고 문서 갱신을 요청했다 [source: session-eclestra-main | as-of: 2026-12-09]
- 49개 파일에서 프로젝트 줄 181개를 만들었다(기존 36건 수정, 145건 신규; 진행 중 38줄은 50WK 표와 같고 완료 143줄은 올해 이미 만든 줄) [source: session-eclestra-main | as-of: 2026-12-09]
- 규칙: 각 주의 물량은 그 주가 마지막으로 나온 파일의 값을 쓴다(파일마다 약 3개월만 보이기 때문); 이렇게 하면 주별 합계가 엑셀 맨 아래 합계와 같다(7WK·29WK 한 칸씩 차이는 엑셀 합계 수식 범위가 줄 하나를 빠뜨린 것) [source: session-eclestra-main | as-of: 2026-12-09]
- 같은 이름이 몇 주 뒤 다른 수량으로 다시 나온 8개 프로젝트(SOLTA MEDICAL, ITB Nigeria 등)는 새 주문으로 보고 줄을 나눴다 [source: session-eclestra-main | as-of: 2026-12-09]
- 엑셀의 PRODUCED는 표 구간에서 지나간 주들의 합이라, 지난 주를 문서에 직접 넣은 뒤로 Produced는 거의 0이고 Balance는 엑셀과 같다 [source: session-eclestra-main | as-of: 2026-12-09]
- 이름 없는 엑셀 58행(CH-PUNE Mplus 70)은 "(No project name)" 줄로 넣었고, `2025-4WK 01.16.xlsx`는 파일 안 날짜가 2026-01-16이라 2026년 4WK로 처리했다 [source: session-eclestra-main | as-of: 2026-12-09]
- 이 변경은 2026-12-09 커밋 `9336cdf1`로 GitHub에 올라갔다 [source: session-eclestra-main | as-of: 2026-12-09]
- 리포트 기본 보기: W50 PTN 405, 주차 미정 잔량 330이 엑셀과 같고, W01~W13 범위는 Done 포함 75줄이다 [source: session-eclestra-main | as-of: 2026-12-09]

## Status 리포트에서 바로 편집 (2026-12-09)
- 프로젝트 줄 칸을 더블클릭하거나 고르고 Enter로 고치고, Enter를 누르면 저장되며 합계가 다시 계산된다 [source: session-eclestra-main | as-of: 2026-12-09]
- 고칠 수 있는 칸: 주 칸(0이나 빈칸이면 그 주 삭제), Status(C/AC/W/D/Done/X), Sales, S/O, Color, Type, Total, Produced, 프로젝트 이름; Scheduled, Balance, 지역 합계, 달 합계는 계산 칸이라 고칠 수 없다 [source: session-eclestra-main | as-of: 2026-12-09]
- "Add Project Line" 버튼으로 새 줄을 추가하고, From/To Week를 바꾸면 지난 기간(예: 2026-W01~W13)과 그 기간의 완료 줄(Done 표시)도 본다 [source: session-eclestra-main | as-of: 2026-12-09]
- 시험 편집이 실제 데이터(MEDTRONIC W51, AMAZON W51)에 저장되어 Clea 이름으로 되돌렸다 [source: session-eclestra-main | as-of: 2026-12-09]

## Project 연결 재설계 (2026-12-09 결정, 진행 중)
- 2026-12-09 [[seyong]] 제안("Project 중 하나를 클릭하면 Project 로 연결 … 없는 필드는 Project에 Detail 탭에 추가")에 따라 정한 방향: Fabrication Schedule은 Project 하나당 문서 하나, 문서에는 Quantity 표(종류별 한 행: Type, Total, Produced, Scheduled, Balance)와 Weeks만 남기고 나머지 칸은 [[doctype-project]] Details 탭으로 옮기며, 리포트에서 프로젝트를 누르면 Project가 열린다 [source: session-eclestra-main | as-of: 2026-12-09] [source: session-project | as-of: 2026-12-09]
- 세용님 결정 원문(2026-12-09): "Quantity 섹션과 weeks 필드를 제외한 나머지 필드는 중복된 데이터이거나 Sales Order에서 추출해서 Project에서 주로 확인하는 데이터이므로 Project의 Detail 탭으로 옮겨져야 합니다. Quantity 섹션은 Table 타입으로 작성되어 엑셀 파일과 같이 PRODUCED SCHEDULED BALANCE 가 하나의 행으로 보여지는 것이 사용자에게 더 직관적" — 선택지는 "One doc per Project"와 "Create Projects" [source: session-eclestra-main | as-of: 2026-12-09]
- 2026-12-09부터 Project doctype 필드 추가와 Project 생성은 [[session-project]] 소관이며 eClestra Main([[session-eclestra-main]])은 Project 필드를 추가하지 않는다 [source: session-eclestra-main | as-of: 2026-12-09]
- 스케줄 프로젝트 164개 1차 분류: 같은 이름 Project 있음 54개(후보 하나 47개, CIC·NAVER 1784·ETRI처럼 여러 개), 비슷한 이름만 26개("NAVER 1784 - 4F" ↔ "NAVER 1784 8F" 같은 틀린 짝 포함), 새로 만들 것 84개(진행 중 29개 포함) [source: session-eclestra-main | as-of: 2026-12-09]
- [[session-project]]의 2차 짝짓기(Project의 project_name·oc_project_name·project_name_region, CSO·OC SO project_name, 같은 회사, 2025-10 이후 SO 여부 비교) 결과는 keep Main match 36, use second pass 41(그중 Main이 new로 본 18건은 기존 Project를 찾음) 등이었다 [source: session-eclestra-main | as-of: 2026-12-09]
- 2차 짝짓기 verdict 전체: keep 36 / use second 41 / several 32 / other company 9 / create new 46(진행 중 22) [source: session-eclestra-main | as-of: 2026-12-09]
- Project 쪽 일(칸 추가, 새 Project 생성)은 Project & Project Group 세션이 맡는다; 지역은 새 칸 없이 Project.mpr과 company로 표현하고, 새 칸 3개(Sales 사용자 선택, 계약 상태 Waiting/Almost Contracted/Contracted, 계획 색상 엑셀 글자 그대로)를 Details 탭에 두며 취소는 Project 상태 Cancelled, S/O 받음은 주문 유무로 계산한다 [source: session-eclestra-main | as-of: 2026-12-09]
- 지역 → MPR([[code-mpr]])/회사: KOREA 1K0 / [[clestra-korea]], KOREA-DEALER 7K0 / Clestra Korea(MPR 첫 자리 7=Dealer), CH-PUNE 1P0 / [[clestra-india]], CH-HK 1W0 / [[clestra-hong-kong]], CH-SGP 1G0 / [[clestra-singapore]], CH-KK 1J0 / [[clestra-kk]], CH-TAICANG 1V1~1V7 / [[clestra-china]](지역 자리는 줄마다) [source: session-eclestra-main | as-of: 2026-12-09]
- 아시아(CH-*) 줄은 같은 프로젝트가 한국 회사 Project와 자회사(HK, SG 등) Project로 둘 다 있는 경우가 많아, 2차 짝짓기는 SO가 붙은 자회사 쪽을 추천했다 [source: session-eclestra-main | as-of: 2026-12-09]
- 짝 고르기 화면 [[fabrication-project-match]]를 위해 "Create New Project" 체크(`create_project`)와 숨은 후보 목록 칸이 추가됐다; Project 세션은 create_project=1이고 project가 빈 줄을 생성 큐로 읽고 만든 Project를 그 그룹 줄 전부에 채운다 [source: session-eclestra-main | as-of: 2026-12-09]
- Sales 이니셜 → 사람 제안: KSG Sun Geun KIM, KKW Kil Woo KIM, LJK Jae Kwon Lee, JHB Hyun Bin JUN, SWS Won Sung SONG, LSJ·Jenny = Jenny LEE([[jenny-lee]]), J.L은 불분명(Jimmy LEE, John LEUNG, Jenny LEE 중 하나) [source: session-eclestra-main | as-of: 2026-12-09]
- 2026-12-09 기준 Project 세션이 세용님께 물을 결정: 새 Project 칸 3개 승인, CH-FRANCE CIC 회사가 Clestra Illkirch인지 Clestra Paris인지([[clestra-france]]), Delay·Completed를 Fabrication Schedule 자체 상태로 둘지, 고객 모르는 줄을 [[unknown-migrated]]로 둘지 [source: session-eclestra-main | as-of: 2026-12-09]
- 예정 구조(매칭·Project 생성 뒤): Project 링크, Quantity 자식 표(type, category, total, produced, scheduled, balance, 행별 Delay/Completed 상태 가능), Weeks 행은 idx가 아닌 고정 id로 Quantity 행을 참조; 181줄 이전 뒤 리포트·week_totals는 sales_person, contract_status, planned_color, company/mpr를 Project에서 읽는다 [source: session-eclestra-main | as-of: 2026-12-09]

## Project 쪽 제안과 진행 (session-project, 보드 110)
- Project 세션 칸 대응 제안: Region(KOREA, KOREA-DEALER, CH-PUNE, CH-FRANCE CIC, CH-HK, CH-SGP, CH-KK, CH-TAICANG)은 새 칸 없이 MPR+회사로 표현(KOREA=1K0, KOREA-DEALER=7K0, CH-HK=1W0, CH-SGP=1G0, CH-KK=1J0, CH-PUNE=1P0, CH-FRANCE CIC=1F0) [source: session-project | as-of: 2026-12-09]
- 새 Project 칸 3개 제안: `sales_person`(User, SO·DR과 같은 칸), `contract_status`(Waiting / Almost Contracted / Contracted; Cancelled는 Project 상태로, Delay·Completed는 디자인 진행 상태라 Fabrication Schedule에 남김), `planned_color`(글자, 예 9104, R9003 — 기존 Delivered Color는 White·Grey 같은 일반 색 선택이라 맞지 않음); S/O received는 그 Project에 SO가 있으면 "받음"으로 자동 계산 [source: session-project | as-of: 2026-12-09]
- `contract_status`는 예비 계약번호(003P) 표시의 기준으로도 쓸 수 있다고 제안했다 [source: session-project | as-of: 2026-12-09]
- 새 Project 약 84건이 필요해 보이지만 2026년 완료 줄 55건은 이름이 달라 못 찾았을 가능성이 커서, job 번호·SO 번호·SO의 프로젝트 이름으로 다시 짝지은 뒤 정말 없는 것만 검토 목록으로 내기로 했다; Project 칸·생성은 Project 세션 몫이라고 Main이 동의했다 [source: session-project | as-of: 2026-12-09]
- Main 세션 자료: (region, project name)별 164개 그룹 [source: session-project | as-of: 2026-12-09]
- 2026-12-09 사용자가 181줄 중 13줄을 기존 Project 11개에 직접 연결했고, 새 Project를 요청한 줄은 아직 없었다 [source: session-project | as-of: 2026-12-09]
- Project 히트맵이 취소된 디자인 일정을 빼는 조건이 실제 상태 값 "Cancelled"가 아니라 "Cancel"로 되어 있던 버그를 2026-12-09 `utils/project_dashboard.py` 2곳에서 고쳤다 [source: session-project | as-of: 2026-12-09]
