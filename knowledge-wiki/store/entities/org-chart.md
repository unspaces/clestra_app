---
name: org-chart
description: eClestra 조직도 페이지(/app/org-chart). Department 커스텀 필드와 Department Member 자식표로 그린다
aliases: ["Org Chart", "org-chart", "조직도", "Department Member"]
metadata:
  type: module
---
## 구성
- 2026-11-26 [[session-eclestra-main]]이 새 Page `/app/org-chart`를 배포했다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- Department에 패치 `add_department_org_chart_fields`로 커스텀 필드 `members`, `org_chart_section`, `org_chart_column`, `chart_position`, `chart_order`, `chart_label`, `box_color`, `line_style`가 추가됐고, 이어 `chart_menu_order`, `extra_label`, `extra_headcount`가 더해졌다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- 자식 doctype `Department Member`(istable=1)는 6필드로 시작해 같은 날 8필드가 됐다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- 조직도에 As-of 날짜와 고정 Top Department 목록이 들어갔다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- HR(hrms)의 빈 organizational-chart 페이지는 `hooks.py`의 `page_js`로 `/app/org-chart`로 넘긴다(`frappe.route_flags.replace_route`로 Back 루프 방지) [source: session-formula-library-part1 | as-of: 2026-11-26]
- `org_chart.json`이 `roles: []`라 Desk 사용자 전원이 볼 수 있다; 직원 이름·직책·소속 노출이 의도인지 확인하라는 지적이 있었다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- 시험 스크립트 `_tmp_oc_test.py`가 운영 DB에 Department/Department Member 실데이터(Clestra ASIA 트리)를 쓰므로 `cleanup()` 실행을 요청했다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- `add_department_org_chart_fields`는 `patches.txt`에 등록됐지만 2026-11-26 기준 Patch Log에 기록이 없어 다음 migrate에서 다시 실행된다(`create_custom_fields`가 idempotent라 무해) [source: session-formula-library-part1 | as-of: 2026-11-26]
