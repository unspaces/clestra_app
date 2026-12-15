---
name: org-chart
description: eClestra 조직도 페이지(/app/org-chart). Department 커스텀 필드와 Department Member 자식표로 Clestra ASIA 아래 조직 상자와 인원수를 그리며, 비어 있는 Frappe HR 조직도를 대신한다
aliases: ["Org Chart", "org-chart", "조직도", "/app/org-chart"]
metadata:
  type: module
---
## 구성
- 2026-11-26 [[session-eclestra-main]]이 새 Page `/app/org-chart`를 배포했다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- Department에 패치 `add_department_org_chart_fields`로 커스텀 필드 `members`, `org_chart_section`, `org_chart_column`, `chart_position`, `chart_order`, `chart_label`, `box_color`, `line_style`가 추가됐고, 이어 `chart_menu_order`, `extra_label`, `extra_headcount`가 더해졌다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- 자식 doctype `Department Member`([[doctype-department-member]], istable=1)는 6필드로 시작해 같은 날 8필드가 됐다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- 조직도에 As-of 날짜와 고정 Top Department 목록이 들어갔다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- HR(hrms)의 빈 organizational-chart 페이지는 `hooks.py`의 `page_js`로 `/app/org-chart`로 넘긴다(`frappe.route_flags.replace_route`로 Back 루프 방지) [source: session-formula-library-part1 | as-of: 2026-11-26]
- `org_chart.json`이 `roles: []`라 Desk 사용자 전원이 볼 수 있다; 직원 이름·직책·소속 노출이 의도인지 확인하라는 지적이 있었다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- 시험 스크립트 `_tmp_oc_test.py`가 운영 DB에 Department/Department Member 실데이터(Clestra ASIA 트리)를 쓰므로 `cleanup()` 실행을 요청했다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- `add_department_org_chart_fields`는 `patches.txt`에 등록됐지만 2026-11-26 기준 Patch Log에 기록이 없어 다음 migrate에서 다시 실행된다(`create_custom_fields`가 idempotent라 무해) [source: session-formula-library-part1 | as-of: 2026-11-26]

## hooks.py 연결 (repo-hooks, main 5e52238b)
- 2026-12-14 hooks.py에도 `page_js = {"organizational-chart": "public/js/organizational_chart_redirect.js"}`가 남아 있고, 주석은 Frappe HR Organizational Chart(Employee 기반, 0건)를 Department 조직도 `/app/org-chart`로 보낸다는 것이다 [source: repo-hooks | as-of: 2026-12-14]
- 패치 `add_department_org_chart_fields`는 2026-12-14 patches.txt post_model_sync에 등록돼 있다 [source: repo-hooks | as-of: 2026-12-14]

## 변경 이력 (repo-git-log-part2)
- 394bbf00: Department를 조직도 상자로 — 자식표 Department Member(이름·직책·Head·근무지·상태 Active/TBH/TBR·eClestra 사용자), 패치 add_department_org_chart_fields가 Department에 Label on Chart·Order·Box Color·Position(Below/Left/Right)·Line to Parent(Solid/Dotted)·Members를 넣고 company 필수를 해제(법인을 넘는 Clestra ASIA 같은 상위 그룹용); /app/org-chart 페이지는 회사 없는 최상위 그룹부터 트리를 그리고 인원 집계표(In Post/TBH) 표시 [source: repo-git-log-part2 | as-of: 2026-11-26]
- 12b6a1bc: Department Member From/To 날짜(사람이 바뀌면 To를 넣고 새 줄 — 이전 기록 유지)와 상태 Concurrent(겸직), Department Unnamed Staff(+라벨, 예: Workers 21)·track_changes=1, 화면 As of 날짜(기본 오늘, 과거=이력/미래=예정 변경) [source: repo-git-log-part2 | as-of: 2026-11-26]
- 12b6a1bc 데이터: 조직도 PDF 7장을 Clestra ASIA 아래 68개 상자로 입력; CH-KR 대표는 KIM Jong Oh ~2026-12-31, [[jenny-lee]] 2027-01-01~ [source: repo-git-log-part2 | as-of: 2026-11-26]
- d7772b83: Top Department 목록을 7개로 고정(`chart_menu_order` > 0인 부서만 순서대로), Frappe HR /app/organizational-chart(Employee 기반, 비어 있음)는 새 조직도로 이동 [source: repo-git-log-part2 | as-of: 2026-11-27]

## 운영 (eClestra Main, 2026-12)
- 2026-12-04 [[business-review-kr]] 워크스페이스에 Org Chart 바로가기(Page org-chart)가 들어갔다 [source: session-eclestra-main | as-of: 2026-12-04]
- [[doctype-department-member]] 필드: member_name, title, is_head, location, status(Active/TBH/TBR/Concurrent), from_date, to_date, user; 인원수는 Active + TBR만 세고 Concurrent는 세지 않는다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-10 [[seyong]]이 보드 14번에서 Jenny LEE와 LEE S.J가 같은 사람이라고 확인해 [[jenny-lee]]로 정리했다(Design 팀의 LEE S.J는 다른 사람으로 보고 그대로 둠) [source: session-eclestra-main | as-of: 2026-12-10]
- Sales Division - KR 책임자 줄: 2026-12-31까지는 LEE S.J Active(정식 자리), 2027-01-01부터 같은 자리를 Concurrent(겸직)로 표시해 이름은 보이되 인원은 대표이사 칸에서 한 번만 센다; Sales Team - KR·Clestra Korea - KR 줄도 같은 계정에 연결했다 [source: session-eclestra-main | as-of: 2026-12-10]
- 조직도(Department) 편집 권한은 HR Manager 역할에 이미 있다(보드 15번, 2026-12-10 확인); 그때는 HR Manager·HR User 역할 보유자가 없어 실제로 고칠 사람이 없었다(~2026-12-14까지) [source: session-eclestra-main | as-of: 2026-12-13]
- 2026-12-14 Role Profile "Accounts + HR Manager"를 쓰는 HR·회계 담당자 1명이 HR Manager를 가지게 되어 조직도 편집이 사실상 가능해졌다 [source: session-eclestra-main | as-of: 2026-12-14]
