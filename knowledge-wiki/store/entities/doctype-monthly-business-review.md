---
name: doctype-monthly-business-review
description: Monthly Business Review(MBR, 옛 Operation Meeting/운영회의). 한국 팀장들이 월간 실적·계획을 보고하는 경영 회의 문서; 팀별 Team Monthly Report를 묶는다
aliases: ["Monthly Business Review", "MBR", "Operation Meeting", "운영회의", "운영회의 보고", "Management Meeting", "OM-2026-12", "monthly_business_review", "operation_meeting"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Monthly Business Review`는 Clestra App 모듈(폴더 `clestra_app`)의 제출형(is_submittable) 커스텀 DocType이다; 이름 규칙 `format:OM-{meeting_month}`, title_field `meeting_month` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: KR Team Leader([[role-kr-team-leader]]), System Manager; DocType 설명은 "월간 운영회의이며 각 팀이 Team Monthly Report를 쓴다" [source: repo-doctypes | as-of: 2026-12-14]
- 필드 6개: meeting_month(필수), result_month("Results For"), meeting_date, reports_html(HTML "Team Reports"), actions(Table "Decisions"), amended_from [source: repo-doctypes | as-of: 2026-12-14]
- Table `actions` → [[doctype-operation-meeting-action]] (자식 표 4개 필드: action(필수), report_team → [[doctype-operation-report-team]], due_date, status Open/Done) [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-team-monthly-report]]의 `operation_meeting`(필수)이 이 DocType을 Link로 참조한다 [source: repo-doctypes | as-of: 2026-12-14]

## 구조와 코드
- 코드 위치는 `clestra_app/clestra_app/doctype/monthly_business_review/`(옛 operation_meeting/)이고 submittable이다 [source: session-eclestra-main | as-of: 2026-12-03]
- `make_team_reports`/`create_team_reports`(whitelisted)가 팀별 [[doctype-team-monthly-report]] 초안을 만들며 `doc.flags.from_meeting = True`를 건다 [source: session-eclestra-main | as-of: 2026-12-03]
- `meeting_view.py`가 회의 화면을 그린다: 팀별 카드에 상태 칩(Submitted / Not started(modified==creation) / Draft)과 갱신 줄을 보이고, 지난달 보고 대비 바뀐 줄을 `omd-chg`로 강조한다("Changed since last month") [source: session-eclestra-main | as-of: 2026-12-03]
- 상태 줄 형식: "N / M submitted · Meeting {date} · Reminder email … {date-3} 09:00", 회의일이 없으면 Meeting Date 입력을 요청한다 [source: session-eclestra-main | as-of: 2026-12-03]
- Key Issues는 가져온 자료에서 한 `<p>` 안에 `<br>`로 여러 줄이 들어 있어 줄 단위로 비교하도록 바꿨다 [source: session-eclestra-main | as-of: 2026-12-03]

## 알림 메일과 스케줄러
- `send_reminders()`: `REMIND_DAYS = 3`; 초안 MBR 중 `meeting_date = today + 3`인 회의의 초안 팀 보고서 작성자에게 메일을 보낸다; 제목 `[eClestra] {meeting_month} Monthly Business Review 보고서 작성 요청 - {team_name}` [source: session-eclestra-main | as-of: 2026-12-03]
- hooks.py scheduler cron `"0 9 * * *"`로 `send_reminders`가 매일 09:00에 돈다(Scheduled Job Type을 손으로 넣고 옛 경로는 삭제) [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-14 main 5e52238b 기준 hooks.py scheduler_events cron `"0 9 * * *"`(매일 09:00 KST)에 `monthly_business_review.send_reminders`가 등록돼 있다; 주석은 "운영회의 3일 전, 제출 안 한 팀 작성자에게 보고서 작성 메일"이다 [source: repo-hooks | as-of: 2026-12-14]

## 워크스페이스·바로가기
- 2026-12-03 Management KR 워크스페이스를 만들었다가 같은 날 [[business-review-kr]]로 바꾸고 Management KR은 삭제했다 [source: session-eclestra-main | as-of: 2026-12-03]
- 운영회의(MBR) 목록은 2026-12-03 기준 24건, NCR([[doctype-ncr]]) 목록은 60건이었다 [source: session-eclestra-main | as-of: 2026-12-03]

## 이름과 변경 이력
- 원래 문서 종류 이름은 Operation Meeting(운영회의)이었다(~2026-12-03까지) [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-03 [[seyong]]이 "Monthly Business Review 로 바꾸고 문서 종류 이름까지 바꿔주세요"라고 결정해 DocType 이름을 Monthly Business Review로 바꿨다 [source: session-eclestra-main | as-of: 2026-12-03]
- 이름 후보로 Management Meeting, Monthly Business Review(MBR), Operations Review(Site Operation과 혼동 우려), Management Review Meeting(ISO 9001 품질 용어라 비권장)이 검토됐다 [source: session-eclestra-main | as-of: 2026-12-03]
- 이름 변경 때 회의 24건, 댓글 235건, 첨부 엑셀 23건이 새 이름으로 옮겨졌다 [source: session-eclestra-main | as-of: 2026-12-03]
- 문서 번호는 바꾸지 않았다: autoname `format:OM-{meeting_month}`(예: OM-2026-12) 유지; 바꾸면 기존 링크와 팀 보고서 238건 이름까지 바꿔야 하기 때문이다 [source: session-eclestra-main | as-of: 2026-12-03]
- 화면 제목은 "Monthly Business Review · 2026-12"이고 팀 보고서 칸 이름, 인쇄 서식(Print Format "Monthly Business Review", Property Setter default_print_format), 알림 메일 제목도 바꿨다 [source: session-eclestra-main | as-of: 2026-12-03]
- 주소: /app/monthly-business-review/OM-2026-12 [source: session-eclestra-main | as-of: 2026-12-03]

## 변경 이력 (repo-git-log-part2)
- 5f2ff91f: Operation Meeting(운영회의 보고, 이름 OM-YYYY-MM) 신규 — 만들면 팀별 보고 초안 생성, 대시보드(개요·팀·NCR 탭, 전체 화면), A4 가로 인쇄; [[doctype-team-monthly-report]](숫자 표 [[doctype-team-report-number]]는 has_value로 빈 칸 구분, Key Issues + Plans), `meeting_calc`가 소계·달성률·주차 합계·연 누계/평균 등 엑셀 수식을 저장 때 계산, 지난달 보고서 복사, [[doctype-operation-report-team]](10팀), [[doctype-ncr]](NCR-YYMM##); 권한 KR Team Leader + System Manager [source: repo-git-log-part2 | as-of: 2026-12-03]
- a5943113: Operation Meeting을 Monthly Business Review로 DocType·인쇄 서식 이름 변경(번호 OM- 유지), 팀별 작성자 표([[doctype-operation-report-team-writer]]), Team Monthly Report에 디자인·생산 스케줄([[doctype-fabrication-schedule]]·[[doctype-production-schedule]])에서 숫자 채우기, 회의 3일 전 9시 미제출 팀 작성자에게 알림 메일(`send_reminders`), 워크스페이스 Business Review KR [source: repo-git-log-part2 | as-of: 2026-12-07]

## 미결 사항 (2026-12-03 기준)
- 팀별 보고서 작성자 지정, 작성자에게 [[role-kr-team-leader]] 부여 여부, OM-2026-12 회의 날짜, 위키 사이드바 그룹 이름 "운영회의" 변경 여부, 커밋이 세용님 결정 대기였다(보드 86번) [source: session-eclestra-main | as-of: 2026-12-03]
