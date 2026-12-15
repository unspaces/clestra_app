---
name: doctype-work-schedule
description: Work Schedule(공사 스케줄). 공사팀(PM팀) 공사 스케줄 엑셀을 옮긴 Site Operations DocType(공사 1건 = 문서 1개) — 설치 기간을 팀별 색 간트 막대로 보여 주고 Project와 연결된다(2026-12-04 신규)
aliases: ["Work Schedule", "공사 스케줄", "Work Schedule Gantt", "work_schedule", "WS-"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- 모듈은 Site Operations(폴더 `site_operations`)이고 플래그는 track_changes이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname)은 `WS-.YY.-.####`이고 제목 필드는 gantt_title이다 [source: repo-doctypes | as-of: 2026-12-14]
- DocType 정의(JSON)의 권한 역할은 System Manager 하나다(운영 권한은 아래 Custom DocPerm) [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: PM팀이 관리하는 설치 일정으로 작업(job)마다 한 건이며 설치 날짜 기준 Gantt 차트로 보인다 [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 31개이며 필수 필드는 title 하나다 [source: repo-doctypes | as-of: 2026-12-14]
- Link 필드: customer→[[doctype-customer]], project("Project ID")→[[doctype-project]], service_request→[[doctype-service-request]], sales·pm→[[doctype-user]] [source: repo-doctypes | as-of: 2026-12-14]
- Select: china_glass(Yes/No), shift(Day/Night/Weekend), status(Scheduled/In Progress/Completed/On Hold/Cancelled), team(시공팀 이름들과 기타) [source: repo-doctypes | as-of: 2026-12-14]
- 그 밖의 필드: job_id, location, main_contractor, chance(Percent), product, lm_new, lm_reinstall, measurement_date, contract_received_date, so_status, so_deadline, so_done, factory_ship_date, on_site, install_start, install_end, todo, remark, purchasing_note, gantt_title, color(Color) [source: repo-doctypes | as-of: 2026-12-14]

## 구조 (work_schedule.json, 2026-12-04)
- 모듈 Site Operations, 코드 `site_operations/doctype/work_schedule/`, autoname `WS-.YY.-.####`, title_field `gantt_title`, track_changes [source: session-project | as-of: 2026-12-04]
- 기본 칸: title(필수, label "Project"), project(Link [[doctype-project]]), customer·job_id(Project에서 fetch, 읽기 전용), location, main_contractor(`fetch_from project.general_contractor`, fetch_if_empty), sales·pm(Link User), chance, product, lm_new, lm_reinstall, service_request(Link [[doctype-service-request]]) [source: session-project | as-of: 2026-12-04]
- Preparation: measurement_date(실측일), contract_received_date, so_status, so_deadline, so_done, factory_ship_date(공장 출하 예정일), china_glass(Yes/No) [source: session-project | as-of: 2026-12-04]
- Installation: team(Select 수연/이지월/한솔/동호/탑/하나/기타), shift(Day/Night/Weekend), on_site, install_start, install_end, status(Scheduled/In Progress/Completed/On Hold/Cancelled) [source: session-project | as-of: 2026-12-04]
- Notes: todo, remark, purchasing_note; 숨김 칸 gantt_title("Display Title"), color [source: session-project | as-of: 2026-12-04]
- `work_schedule.py` validate: Project에서 title을 채우고, install_end가 비면 install_start로, end < start면 오류, 팀별 `TEAM_COLOR`로 color 설정, `gantt_title` = "[team] title · product" [source: session-project | as-of: 2026-12-04]
- 팀 목록은 고정 Select라 팀이 바뀌면 코드를 고쳐야 한다 [source: session-project | as-of: 2026-12-04]

## 간트 뷰
- `frappe.views.calendar["Work Schedule"] = { field_map: { start: "install_start", end: "install_end", id: "name", title: "gantt_title" }, gantt: true, order_by: "team" }` — 막대는 설치 시작~종료, 팀마다 색이 다르고 팀 순 정렬, 글자 "[팀] 이름 · 제품", 막대를 끌면 날짜가 바뀐다 [source: session-project | as-of: 2026-12-04]
- Frappe 간트 주의: `order_by`는 필드 하나만(여러 개면 "Unknown column" 오류), 라벨은 `meta.title_field` + "(name)", 막대 색은 항목의 `color` hex(`add_fields` 필요), Gantt 뷰에서는 `listview_settings.onload`가 돌지 않는다, 날짜 없는 행은 빈 줄로 나온다, 기본 20건씩 보인다 [source: session-project | as-of: 2026-12-04]
- 그래서 "install_start is set" 필터를 바로가기 URL(`/app/work-schedule/view/gantt?install_start=%5B%22is%22%2C%22set%22%5D`)에 넣었다 [source: session-project | as-of: 2026-12-04]
- 막대는 공사당 하나다: 철거와 설치가 떨어져 있어도(예: NAVER G.F 20F 철거 1/9~10, 설치 1/16~17) 한 줄로 나오고, 실측일은 칸으로만 있다 [source: session-project | as-of: 2026-12-04]

## 연결·바로가기·권한
- Project를 고르면 Customer, Job ID, Main Contractor가 따라오고, Project 화면 Connections에 "Site" 묶음으로 Work Schedule이 보인다(`utils/project_dashboard.py`) [source: session-project | as-of: 2026-12-04]
- 바로가기: Site Operation 워크스페이스에 "Work Schedule"(목록)·"Work Schedule Gantt", Selling 워크스페이스에 "Work Schedule Gantt" [source: session-project | as-of: 2026-12-04]
- 권한(Custom DocPerm): System Manager 전체, Projects Manager 읽기·쓰기·생성·삭제, Projects User 읽기·쓰기·생성, Sales User 읽기([[doctype-site-check]]와 같은 구성) [source: session-project | as-of: 2026-12-04]

## 만든 경위 (2026-12-04)
- 사용자 요청: 공사팀(PM팀)이 작성·관리하는 공사 스케줄 엑셀(Work_Schedule_49wk_261203)을 "ERPNext의 간트차트 뷰를 이용해서 2026 시트를 보여주고 스케줄관리 시트는 신규 doctype으로 스케줄 관리"하고, Project와 연결하고, Site Operation 워크스페이스와 (영업팀도 보므로) Selling 워크스페이스에 바로가기를 만들어 달라 [source: session-project | as-of: 2026-12-04]
- [[session-project]]가 두 시트를 한 문서 종류 Work Schedule에 담아 만들었다; 2026-12-04 시점 미커밋(보드 주제 103)이었다(~2026-12-07 커밋 60ba6331까지) [source: session-project | as-of: 2026-12-04]

## 이관 데이터 (2026-12-04)
- 두 엑셀 중 2026-12-04에 수정된 파일(`…_5654777.xlsx`, 마지막 수정 JUN Hyun Bin)을 기준으로 41건을 Clea([[clea]]) 이름으로 넣었다: "2026" 시트(49주차) 28건 + "스케줄관리" 시트(9~11월 지난 공사) 13건 [source: session-project | as-of: 2026-12-04]
- "2026" 시트 해석: 49주차 월요일 = 2026-11-30 = J열, 회색 칸 = 설치 예정일, "실측/하루/택일" 표시 = 실측일 [source: session-project | as-of: 2026-12-04]
- 설치 날짜가 있는 22건만 간트에 나온다; Project 연결 22건(이름이 같거나 2026년 Project가 하나뿐인 경우만 자동, 예: 대신증권 → PROJ-3K0-01872-040-001은 추정), 나머지 19건(CIC, VIG, UL Solutions, Syneos 등)은 비워 두었다 [source: session-project | as-of: 2026-12-04]
- 옛 연도 Project에 잘못 붙은 자동 연결(Solta, Syneos, VIG, SL Investment, UL, RICHEMONT)은 떼고 Solta ×2 → PROJ-3K0-02201-002-001, SL Investment → PROJ-3K0-01499-010-001, RICHEMONT → PROJ-3K0-02324-001-001로 다시 붙였다 [source: session-project | as-of: 2026-12-04]
- Sales·PM 이니셜 7개(KSG, KKW, JHB, JER, KTH, YBS, YSH)를 사용자 계정으로 연결했다 [source: session-project | as-of: 2026-12-04]
- 옮기지 않은 것: 휴가(YSH, KTH) 행, 이지월 팀 "일정 불가" 표시; 스케줄관리 시트의 Sales 칸 "AS"와 물량 "16/5" 같은 값은 비고로 옮겼다 [source: session-project | as-of: 2026-12-04]

## 이후 경과와 변경 이력
- 2026-12-04 Main 세션이 Selling 워크스페이스에 [[doctype-fabrication-schedule]] 바로가기를 추가하면서 Work Schedule Gantt 바로가기는 유지됐다 [source: session-project | as-of: 2026-12-04]
- 2026-12-07 사용자 "커밋하고 푸시해주세요"에 따라 commit 60ba6331로 `main`에 push했다: `site_operations/doctype/work_schedule`, `project.js`, `utils/project_dashboard.py`, hooks.py의 `additional_timeline_content` 한 줄, `site_operation.json`의 바로가기 두 개, `selling.json`의 바로가기 하나(다른 세션 변경은 제외) [source: session-project | as-of: 2026-12-07]
- 60ba6331: Work Schedule(모듈 Site Operations) 신규 — 공사팀 스케줄 doctype + 간트 뷰(팀 색·정렬), Site Operation(목록·간트)·Selling(간트) 바로가기, Project Connections의 Site 칸 [source: repo-git-log-part2 | as-of: 2026-12-07]

## 미결
- 보드 주제 103([[doctype-session-topic]], Waiting on Seyong): 간트에서 실측·철거·설치 막대를 나눌지(필요하면 일정 문서를 따로 두는 구조), 휴가·팀 일정 불가를 보일지, Activity 타임라인 줄을 유지할지; Main 세션은 Fabrication Schedule의 Project 칸 채우기 [source: session-project | as-of: 2026-12-07]
