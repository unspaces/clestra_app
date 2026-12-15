---
name: frappe-erpnext
description: eClestra의 기반 프레임워크 Frappe / ERPNext
aliases: ["Frappe", "ERPNext", "Frappe Framework", "HRMS"]
metadata:
  type: system
---

## 버전
- 2026-05 기준 upstream-pristine 복원 기준은 Frappe v15.33.0, ERPNext v15.29.0이었다(~2026-07-05까지) [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-07-05 bench update로 v15.33→v15.110이 되었고 frappe/erpnext/hrms upstream 트리 스냅샷을 갱신했다; upstream 본체 무수정 정책을 유지한다 [source: repo-git-log-part1 | as-of: 2026-07-05]

## 변경 이력 (upstream restoration, 2026-05)
- 원칙: 코어(Frappe/ERPNext) 파일에 직접 넣은 Clestra 수정을 clestra_app으로 옮겨 이후 bench update가 깨끗이 적용되게 한다; 남은 drift는 `UPSTREAM_DRIFT.md`에 기록한다 [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-05-13 `c47fa32e`: Frappe 코어 10개 DocType(module_profile, role_profile, user_group, page, user, event, country, currency, web_page, workflow_state)을 upstream v15.33.0으로 복원하고 커스텀을 `clestra_app.patches.add_frappe_core_custom_fields`(Custom Field 9개, User.full_name 계열 등)로 옮겼다 [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-05-13 `7d1cea80`: Frappe 워크스페이스 5개(Tools, Build, Users, Integrations, Website)를 upstream으로 복원; Clestra 커스텀(Tools 카드 단순화, Users 링크 재정렬, Website is_hidden=1)은 `clestra_app/fixtures/workspaces/*.json`과 after_migrate의 `clestra_app.utils.workspace_overrides.apply_workspace_overrides`로 다시 적용된다 [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-05-13 `0b6e793a`: ERPNext 워크스페이스 15개(Accounting, Financial Reports, Payables, Receivables, Buying, CRM, ERPNext Integrations, Manufacturing, Projects, Quality, Selling, ERPNext Settings, Home, Stock, Support)를 upstream v15.29.0으로 복원; workspace_overrides 인프라는 hooks.py가 참조하면서도 로컬에만 있다가 이때 처음 커밋됐다 [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-05-13 `ad4b9ec3` Group A: ERPNext 7개 DocType(supplier, project, customer, currency_exchange, uom, production_plan, item) 복원; Custom Field는 add_supplier_name_abbr, add_customer_custom_fields, add_item_custom_fields, add_uom_pp_qi_custom_fields 패치가 담당한다 [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-05-13 `44531b0c` Group B: task, quotation_item, company, global_defaults 복원; quotation_item의 Custom Field 19개(floor/height/glass A/B/sub-item)는 add_uom_pp_qi_custom_fields가, Task 'Template' 상태 옵션은 Property Setter 패치 add_task_template_status_option이 담당한다 [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-05-13 `7a978b56`: Clestra의 [[doctype-bom-creator]] 포크를 ERPNext 코어에서 clestra_app으로 옮겼다(Phase A Custom Field 158개, Phase B .py override, Phase C .js override) [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-05-14 `dca6e065` Wave 8: ERPNext doctype JS 복원(5개 수정·1개 삭제, -136줄); customer.js·item.js의 onload company 자동입력, item.js product_type set_query 등은 clestra_app doctype_js/doctype_list_js 훅으로 이미 옮겨져 있었다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-05-14 `66a777e2` Wave 9: erpnext utils.js의 전역 Item link_formatter("└ " 들여쓰기 접두어를 모든 그리드 Item 링크에 붙이던 drift)를 없애고, 필요한 그리드에만 "↳"를 그리는 doctype별 DOM 핸들러로 바꿨다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-05-14 `557f660e` Wave 10: erpnext/hooks.py 복원 — currency_exchange용 Clestra cron "1 10 * * *"을 제거했고 같은 cron은 clestra_app/hooks.py scheduler_events(update_exchange_rates, update_cny_based_…)에 있다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-05-14 `04b5a2d8` Wave 11: Frappe JSON drift 4건 중 3건 복원(address.json 등); Website Theme Standard는 복원하면 깨진 theme_url이 DB에 써져 웹사이트 CSS가 깨지므로 drift로 남겼다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-05-14 `a00c60a5` Wave 12: Frappe form 코어 JS 6개(dashboard.js, form.js, formatters.js, grid.js 등)를 upstream v15.33.0으로 복원하고 Clestra 수정은 clestra_app/public/js monkey-patch(app_include_js)로 적용; frappe/hooks.py의 주간 check_for_update를 다시 켰다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-05-14 `e6776141` Wave 13: Frappe SCSS/CSS 4개(bootstrap.css, grid.scss, global.scss, index.scss) 복원; 커스텀 규칙은 clestra_app public/css(예: frappe_overrides_v3.css, app_include_css)에 있다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-05-15 `a2195771` Wave 14(최종): apps/erpnext/.gitignore를 upstream으로 복원; 작업공간 전체 패턴은 bench 루트 .gitignore가 담당한다 [source: repo-git-log-part1 | as-of: 2026-05-15]
- 2026-08-09 apps/erpnext, apps/frappe 워크스페이스 재구성(Manufacturing 등)을 커밋했다 [source: repo-git-log-part1 | as-of: 2026-08-09]

## 동작 주의 (커밋 기록에서)
- v15 그리드 페이지 이동 함수는 `grid_pagination.go_to_page`이며 `change_page`는 없다(Packing QR 버그 원인) [source: repo-git-log-part1 | as-of: 2026-07-13]
- `doctype_css`는 실존하지 않는 훅이라 DocType 전용 CSS는 JS에서 css link를 주입해 로딩한다 [source: repo-git-log-part1 | as-of: 2026-07-09]
- 코어 grid_row.js show_form()은 편집 폼을 화면 맨 위로 스크롤해 상단 고정 요소(navbar, page-head, form-tabs, grid-heading)에 가려지게 한다 [source: repo-git-log-part1 | as-of: 2026-08-12]
- Link 컨트롤 set_value는 서버 링크검증을 기다리는 비동기라, MultiSelectDialog.make()가 곧바로 get_results()를 부르면 프리필 값이 첫 조회에 반영되지 않는다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 코어 다이얼로그 기본 검색에는 사용자 Company User Permission이 적용된다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 코어는 숨은 컨트롤을 hide-control 클래스(display:none !important)로 숨기므로 `$wrapper.show()`가 아닌 df.hidden 변경 + control.refresh()로 보여야 한다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 코어 Sortable 드래그는 행 하나만 옮기고, render_result_rows는 기존 행의 DOM 위치를 옮기지 않는다(신규 행만 append) [source: repo-git-log-part1 | as-of: 2026-08-14]
- JS `frappe.db.get_list`는 reportview.get_list 경유라 child doctype 조회 시 `parent`가 아니라 `parent_doctype`을 써야 한다 [source: repo-git-log-part1 | as-of: 2026-08-13]

## v15 동작 주의 (One Clestra 세션 관찰)
- title_field 칼럼의 formatter HTML은 목록에서 글자로 보이므로 링크는 `listview_settings.button`(992px 미만에서 숨겨짐)으로 둔다. [source: session-one-clestra | as-of: 2026-12-01]
- 목록 칼럼 수: 1366px 이하 4개, 1367~1919px 6개, 1920px 이상 10개. [source: session-one-clestra | as-of: 2026-12-01]
- 표준 필터는 Data 필드에 `like`, Datetime 필드에 `=`를 쓴다. [source: session-one-clestra | as-of: 2026-12-01]
- `__list_js`·`__js`는 meta에 캐시되므로 `frappe.clear_cache(doctype=...)`로 비운다; 목록의 일괄 Edit는 `doc.save`와 `validate`를 거친다. [source: session-one-clestra | as-of: 2026-12-01]
- 권한 훅(permission_query_conditions, has_permission)은 접근을 좁힐 수만 있고, 넓히려면 `ignore_user_permissions=1`과 훅을 함께 써야 한다. [source: session-one-clestra | as-of: 2026-12-01]
- Connections 건수는 권한 훅을 무시한다: `frappe/desk/notifications.py`의 `get_doc_count`가 `get_all`을 쓰고 `form/dashboard.js`는 role read(`can_read`)만 확인한다. [source: session-one-clestra | as-of: 2026-12-01]
- assign_to의 자동 공유는 `share.add`를 부르고 share 권한을 확인한다. [source: session-one-clestra | as-of: 2026-12-01]
- `extend_bootinfo` 훅은 `frappe.get_attr(hook)(bootinfo=bootinfo)`로 불리며(sessions.py), 화면을 열 때마다 실행되므로 오류가 나면 아무도 화면을 열 수 없다. [source: session-one-clestra | as-of: 2026-12-05]
- developer_mode=1이면 `get_hooks()`가 redis 캐시 없이 매번 `_load_app_hooks()`를 부르지만, 각 프로세스는 hooks 모듈을 sys.modules에 캐시하므로 깨진 hooks.py를 처음 import한 프로세스는 재시작까지 그 상태를 유지한다. [source: session-one-clestra | as-of: 2026-12-05]
- developer_mode=1에서 모듈이 One Clestra인 Workspace를 화면에서 저장하면 `apps/clestra_app/clestra_app/one_clestra/workspace/`에 JSON이 쓰인다. [source: session-one-clestra | as-of: 2026-12-02]
- Collapsible Section Break에는 label이 있어야 한다. [source: session-one-clestra | as-of: 2026-12-14]
- `bench execute --kwargs`는 Python으로 평가되므로 `True`로 쓴다; `bench mariadb`는 1,000행에서 자르므로 `set sql_select_limit = default;`로 시작한다; SQL LIKE의 `_`는 와일드카드다. [source: session-one-clestra | as-of: 2026-12-01]
- RQ 워커는 job마다 fork하며, 워커 프로세스마다 문자열 해시 시드가 달라 set 순서에 기대는 코드는 워커에 따라 결과가 바뀐다(SO Scan 사례, `sorted()`로 해결). [source: session-one-clestra | as-of: 2026-12-14]
- Headless Chromium은 PDF를 그리지 않는다(화면 점검은 `bench browse` sid + Playwright). [source: session-one-clestra | as-of: 2026-12-14]
