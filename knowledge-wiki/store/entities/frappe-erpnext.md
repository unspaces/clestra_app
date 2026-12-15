---
name: frappe-erpnext
description: eClestra의 기반 프레임워크 Frappe / ERPNext(v15). 코어는 upstream 그대로 두고 Clestra 수정은 clestra_app에 두는 원칙과, 버전·drift·동작 주의를 모은 노드
aliases: ["Frappe", "ERPNext", "Frappe Framework", "Frappe/ERPNext", "Frappe v15", "ERPNext v15", "HRMS"]
metadata:
  type: system
---
## Current picture
- 원칙: 코어(Frappe/ERPNext) 파일에 넣었던 Clestra 수정을 clestra_app(Custom Field·Property Setter 패치, 훅, monkey-patch, CSS)으로 옮겨 upstream 본체를 고치지 않으며, 남은 drift는 `UPSTREAM_DRIFT.md`에 적는다([[clestra-app]]). [source: repo-git-log-part1 | as-of: 2026-05-13] [source: repo-git-log-part1 | as-of: 2026-07-05]
- 버전: 2026-06-08 bench update로 frappe·erpnext가 v15.33.0·v15.29.0에서 둘 다 v15.110.0이 됐고 hrms는 v15.60.4다. [source: repo-docs | as-of: 2026-07-05]
- CONFLICT: Clea 세션 요약(2026-12-11)은 운영 버전을 Frappe 15.33 / ERPNext 15.29로 적었다. [source: session-clea | as-of: 2026-12-11]
- 저장소: 2026-06-08부터 앱마다 자기 git 저장소를 두고, 상위 monorepo `unspaces/eClestra.git`은 스냅샷 백업 역할이다. [source: repo-docs | as-of: 2026-07-05]
- 의도적으로 남긴 drift: ERPNext `bom_configurator.bundle.js`, Frappe `tree.js`·`treeview.js`·`treeview.py`·`tree.scss`, `FetchFromControl.vue`, Website Theme `standard.json`. [source: repo-docs | as-of: 2026-07-05]
- hooks.py로 BOM Creator 클래스·RPC 11개·Customer/Project 대시보드를 Clestra 것으로 바꾸고, ERPNext v15.29.0 scheduler 경로 버그를 우회한다. [source: repo-hooks | as-of: 2026-12-14]
- hooks.py에 `doctype_css` 항목이 있지만 2026-07-09 커밋 기록은 doctype_css가 실존하지 않는 훅이라고 적었다(DocType CSS는 JS에서 주입). [source: repo-hooks | as-of: 2026-12-14] [source: repo-git-log-part1 | as-of: 2026-07-09]
- bench update 때 BOM/BOM Item Custom Field 65개 이상이 지워진 사고가 있어, 다음 이관 전 체크리스트(콜백 그래프, 순서 의존, Property Setter 코드화 등)가 정리돼 있다. [source: repo-docs | as-of: 2026-07-05]
- 다른 절: 버전, 저장소 구조, hooks.py 기준 대체·우회, 의도적으로 남긴 drift, override-with-drift 이관 체크리스트, 변경 이력(upstream restoration), bench update 절차, 동작 주의(커밋 기록·One Clestra·Clea·PBM·QR 세션 관찰). [source: repo-docs | as-of: 2026-07-05]

## 버전
- 2026-05 기준 upstream-pristine 복원 기준은 Frappe v15.33.0, ERPNext v15.29.0이었다(bench update 전까지; 업데이트 뒤 트리를 저장소에 반영한 커밋은 2026-07-05 `1e7c4726`) [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-07-05 커밋 `1e7c4726`이 bench update(v15.33→v15.110) 이후의 frappe/erpnext/hrms upstream 트리 스냅샷을 저장소에 반영했다(업데이트를 실행한 날짜는 커밋 기록에 없음); upstream 본체 무수정 정책을 유지한다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- UPSTREAM_DRIFT.md에 따르면 실제 bench update(Option B-full)는 2026-06-08에 했고, frappe v15.33.0·erpnext v15.29.0 → 둘 다 v15.110.0(frappe 약 3,679커밋, erpnext 약 6,302커밋), hrms는 `develop`(17.0.0-dev, v15 erpnext와 비호환)에서 `version-15`(v15.60.4)로 바꿨다. [source: repo-docs | as-of: 2026-07-05]
- CONFLICT: update 뒤 최종 상태: frappe 15.110.0(`dc1301d95c Clestra local drift`가 upstream 위에), erpnext 15.110.0(`24a327cb0e Clestra local drift`), hrms 15.60.4(clean). [source: repo-docs | as-of: 2026-07-05]
- CONFLICT: Clea 세션 요약은 운영 버전을 Frappe 15.33 / ERPNext 15.29로 적었다. [source: session-clea | as-of: 2026-12-11]

## 저장소 구조 (Option A, 2026-06-08)
- 2026-06-08 전에는 `apps/*` 전부가 `unspaces/eClestra.git` 단일 monorepo 안의 평범한 파일이라(앱별 `.git` 없음) `bench update`의 앱별 `git pull`이 동작하지 않았다(~2026-06-08까지). [source: repo-docs | as-of: 2026-07-05]
- 2026-06-08부터 앱마다 자기 git 저장소와 upstream remote를 둔다: frappe `version-15`(v15.33.0 기준), erpnext `version-15`(v15.29.0), hrms·payments·bench_manager·print_designer `develop`, clestra_app `main`(초기 스냅샷 2077ac3, remote 없음). 작업 트리는 건드리지 않고 `.git`만 만들었다. [source: repo-docs | as-of: 2026-07-05]
- 첫 `git status` drift: frappe 9개 수정 파일(문서화된 drift), erpnext 13개 수정(번들 drift와 아직 옮기지 않은 BOM·project 파일), hrms 889개(upstream develop 진행분). [source: repo-docs | as-of: 2026-07-05]
- 상위 monorepo `unspaces/eClestra.git`은 그대로 남아 `apps/*` 전체를 추적하는 스냅샷 백업 역할이고, upstream 앱의 정본 코드는 각 앱 저장소다. `bench list-apps`의 브랜치 열은 상위 repo 이름을 보여 줄 뿐이다. [source: repo-docs | as-of: 2026-07-05]
- Option A 시점 남은 일: HRMS 889파일 drift 정리(Clestra는 HRMS를 고치지 않으므로 upstream 수용 예상), clestra_app용 원격 저장소 만들기. [source: repo-docs | as-of: 2026-07-05]

## hooks.py 기준 ERPNext 대체·우회 (2026-12-14 main 5e52238b)
- `override_doctype_class`로 BOM Creator·BOM Creator Item을 Clestra 포크 클래스(`clestra_app.overrides.bom_creator`)로 바꿨다; 도어·리프·패널 도메인 로직(크기 전파, 해시 기반 BOM 중복 제거 등) 전체를 clestra_app으로 옮겨 ERPNext 소스를 upstream 원본으로 되돌릴 수 있게 했다([[doctype-bom-creator]]) [source: repo-hooks | as-of: 2026-12-14]
- `override_whitelisted_methods`로 bom_creator.js 등이 부르는 upstream BOM Creator RPC 11개를 Clestra 포크로 돌린다 [source: repo-hooks | as-of: 2026-12-14]
- `override_doctype_dashboards`로 Customer(`customer_dashboard.get_dashboard_data`, erpnext customer_dashboard.py 대체)와 Project 대시보드를 바꾼다 [source: repo-hooks | as-of: 2026-12-14]
- ERPNext v15.29.0 upstream 버그: daily scheduler가 `erpnext.assets.doctype.asset.asset_maintenance_log...` 잘못된 경로를 가리켜 매일 ImportError가 나므로, clestra_app/hooks.py `scheduler_events.daily`에 올바른 경로 `erpnext.assets.doctype.asset_maintenance_log.asset_maintenance_log.update_asset_maintenance_log_status`를 직접 등록해 우회한다; upstream이 고치면 제거하며, hooks.py 주석은 Asset Maintenance를 쓰지 않으면 이 줄을 지워도 된다고 적었다 [source: repo-docs | as-of: 2026-07-05] [source: repo-hooks | as-of: 2026-12-14]
- 환율 cron 등 scheduler 항목은 원래 erpnext/hooks.py에 넣었던 것을 upstream 병합을 위해 clestra_app으로 옮긴 것이다 [source: repo-hooks | as-of: 2026-12-14]
- hooks.py에 `doctype_css` 항목(PBM, Item QR)이 있다(2026-07-09 커밋 기록은 doctype_css가 실존하지 않는 훅이라고 적었다) [source: repo-hooks | as-of: 2026-12-14]

## 의도적으로 남긴 upstream drift (UPSTREAM_DRIFT.md)
- 원칙: `apps/frappe`·`apps/erpnext`에서 upstream과 다르게 남긴 파일은 clestra_app으로 옮길 수 없는 것(예: 빌드 때 컴파일되는 Vue)뿐이며, Frappe/ERPNext 버전을 올리면 다시 적용해야 한다. [source: repo-docs | as-of: 2026-07-05]
- `erpnext/public/js/bom_configurator/bom_configurator.bundle.js`: BOM Creator 트리 위젯 UI(+1117줄, `erpnext.bom.BomConfigurator` 재정의). apps.txt 순서가 frappe → clestra_app → erpnext라 clestra_app의 app_include_js 덮어쓰기가 erpnext 번들에 다시 덮여서 직접 수정을 유지한다. [source: repo-docs | as-of: 2026-07-05]
- Frappe `tree.js`(120줄 차이)·`treeview.js`(47줄)·`treeview.py`(77줄)·`tree.scss`(9줄): BOM Creator 의미(`idx`, `parent_row_no`)로 노드를 식별·로딩하도록 고친 것이라 직접 수정을 유지한다. [source: repo-docs | as-of: 2026-07-05]
- `FetchFromControl.vue`: `props.value`를 `.`로 나눌 때 null 가드, 값이 이미 비었으면 빈 문자열 emit 억제 — upstream 버그 수정이라 upstream PR 후보. [source: repo-docs | as-of: 2026-07-05]
- `frappe/website/website_theme/standard/standard.json`: 복원하면 깨진 `theme_url`(`/assets/css/standard_style.css`)이 DB에 써져 웹사이트 CSS가 깨지므로 HEAD로 유지한다. [source: repo-docs | as-of: 2026-07-05]
- 같은 파일을 옛 upstream 스냅숏으로 되돌리면 `theme_scss`의 `@import "erpnext/public/scss/website"` 줄도 빠진다. Clestra 사용자 정의가 아니라 옛 스냅숏과 어긋난 것이며, Frappe v16 도입 때나 깨끗한 Website Theme 레코드를 구하면 다시 본다. [source: repo-docs | as-of: 2026-07-05]
- BOM Creator 서버 로직(`bom_creator.py`, `bom_creator_item.py`)·폼 스크립트·Custom Field 158개(BOM Creator 80 + BOM Creator Item 78)는 clestra_app으로 옮겨 ERPNext 쪽 bom_creator 파일은 upstream으로 되돌렸고, BOM Creator 관련 남은 ERPNext drift는 `bom_configurator.bundle.js` 하나다. [source: repo-docs | as-of: 2026-07-05]
- `erpnext/public/js/utils.js`의 Item link formatter 잔여 drift는 2026-06-08 사용자 지시로 완전히 upstream으로 되돌렸다: 그 뒤 Item 링크 칸은 `item_code: item_name`으로, 빈 자식 행은 item_name으로 보인다(전에는 item_code만). 줄이고 싶으면 clestra_app monkey-patch로 다시 넣는다. [source: repo-docs | as-of: 2026-07-05]
- Item 들여쓰기 표시는 전역 link_formatter가 아니라 doctype별 핸들러가 한다: PBM `apply_po_items_indent_display()`(`.po-indent-prefix`), BOM Creator `bom_creator_indent.js`(`.bom-indent-prefix`), CSO finished_items는 is-parent-row/is-child-row/is-sub-2 클래스(색·테두리). [source: repo-docs | as-of: 2026-07-05]
- 2026-05-14 들여쓰기 행 수 검증: BOM Item 0, PBM Item 534, PBM Sub Item 21,453, BOM Creator Item 10,459, Sales Order Finished Items 120, Quotation Item 0. [source: repo-docs | as-of: 2026-07-05]
- `erpnext/projects/dashboard_chart/project_summary/project_summary.json`은 upstream으로 되돌려 `is_public: 1`이 되어 Project Summary 차트가 모든 사용자 Projects 워크스페이스에 보인다(숨기려면 Customize Dashboard). [source: repo-docs | as-of: 2026-07-05]
- `erpnext/templates/includes/footer/footer_extension.html`은 어디서도 include하지 않아 upstream으로 되돌려도 영향이 없다. `erpnext/.gitignore`의 사이트 전용 항목은 bench 루트 .gitignore로 옮겼다(Wave 14, 2026-05-15). [source: repo-docs | as-of: 2026-07-05]
- Wave 1 의도적 손실: 전역 `.ellipsis` 2줄 말줄임(desk)과 웹 `.ellipsis` CJK 줄바꿈은 목록 행(고정 40px) 레이아웃을 깨서 버렸다. 필요하면 폼 섹션 등 좁은 범위에만 다시 넣는다. [source: repo-docs | as-of: 2026-07-05]

## override-with-drift 이관 체크리스트 (UPSTREAM_DRIFT.md, BOM Creator Wave 교훈)
- 다음 이관(Production Plan, BOM 등) 전에 할 일 1: drift 번들의 RPC ↔ 트리 상태 콜백 그래프를 그린다(어떤 JS가 부르는지, callback이 트리·폼 상태에 무엇을 하는지, 그 트리 메서드의 부작용). [source: repo-docs | as-of: 2026-07-05]
- 2: 원래 코드의 순서 의존(`mutate → save → repair → save` 등)을 찾아 각 save를 "검증 관문"(옮기지 않음) 또는 "저장"(옮길 수 있음)으로 표시한다. [source: repo-docs | as-of: 2026-07-05]
- 3: `frappe.call` monkey-patch는 전역 상태로 다루고 `(...args)`를 그대로 넘긴다(객체형과 `frappe.call("method", args, callback)` 단축형 둘 다 쓰이며, 두 번째 인자를 버리면 목록 화면이 깨진다). [source: repo-docs | as-of: 2026-07-05]
- 4: 이관 시험 전에 운영 데이터의 깨끗한 상태를 스냅숏한다. 5: 실제 문서로 UI 스모크 매트릭스(열기·전체 펼치기·접기·수량/조건 편집·루트/하위 추가·삭제·복제·저장)를 돌린다. 6: 방어 분기(고아 처리, 재귀 종료, 빈 데이터)를 실제로 시험한다. [source: repo-docs | as-of: 2026-07-05]
- 7: 목록·폼 레이아웃 Property Setter를 조사한다 — Customize Form으로 만든 Property Setter는 DB 행에만 있어 "upstream JSON 복원 + Custom Field 패치" 루프에서 보이지 않으므로, 필드 단위(in_standard_filter, in_list_view, length 등)와 DocType 단위(allow_rename, naming_rule, autoname 등)를 `add_<doctype>_property_setters.py` 패치로 코드화한다(멱등, 끝에 commit + clear_cache). [source: repo-docs | as-of: 2026-07-05]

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
- Wave 12(2026-05-14) 폼 코어 JS 6개 복원과 clestra_app 대체: `create_new.js`의 복사본 이름 "-Copy" 접미사 → `copy_doc_autoname_v1.js`, `grid.js`의 show_search:false → `remove_grid_filter_row_v3.js`(filter-row 숨김, PBM detail_bom_items 예외), `formatters.js`의 qty에 stock_uom 붙이기 → `formatters_qty_uom_v1.js`; dashboard.js(col-22)·form.js(col-md-30)는 원래 깨진 값이라 그냥 복원; frappe/hooks.py 주간 check_for_update 재활성. 패치는 `__clestra_*_patched` 플래그로 멱등이다. [source: repo-docs | as-of: 2026-07-05]
- 2026-05-14 `e6776141` Wave 13: Frappe SCSS/CSS 4개(bootstrap.css, grid.scss, global.scss, index.scss) 복원; 커스텀 규칙은 clestra_app public/css(예: frappe_overrides_v3.css, app_include_css)에 있다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- Wave 13(2026-05-14) CSS 복원: bootstrap.css 인쇄 `.no-word-break` → `frappe_overrides_v3.css`, grid.scss 사용자 정의(행 높이 32~50px, `.qty-bracket` 괄호 표시, `.no-word-break`, `.grid-overflow-no-ellipsis`) → `grid_overrides_v15.css` 2~5절; `.toggle-sub-items` 터치 영역 확대는 버림. [source: repo-docs | as-of: 2026-07-05]
- 2026-05-15 `a2195771` Wave 14(최종): apps/erpnext/.gitignore를 upstream으로 복원; 작업공간 전체 패턴은 bench 루트 .gitignore가 담당한다 [source: repo-git-log-part1 | as-of: 2026-05-15]
- 2026-08-09 apps/erpnext, apps/frappe 워크스페이스 재구성(Manufacturing 등)을 커밋했다 [source: repo-git-log-part1 | as-of: 2026-08-09]

## bench update 절차 기록 (2026-06-08, UPSTREAM_DRIFT.md)
- 순서: 새 DB 백업(약 2.5GB) → 로컬 drift를 patch 파일로 저장 → v15.33.0/v15.29.0으로 `git reset --hard` → `bench update --no-backup --apps frappe,erpnext` → migrate → `git am --3way`로 drift 재적용 → `bench restart` + smoke test(루트와 /app/bom-creator HTTP 200). [source: repo-docs | as-of: 2026-07-05]
- update 중 `apps/clestra_app_backup_*` 디렉터리 때문에 bench가 이름 바꾸기를 시도해 4개 백업 디렉터리를 bench 밖으로 옮기고 다시 돌렸다. [source: repo-docs | as-of: 2026-07-05]
- 첫 migrate는 HRMS `Shift Type.on_doctype_update`가 erpnext v15에 없는 `is_half_holiday`를 찾아 실패했고, hrms를 version-15로 바꾼 뒤 깨끗이 끝났다. [source: repo-docs | as-of: 2026-07-05]
- drift 재적용 충돌 처리: FetchFromControl.vue·treeview.py는 수동 병합(upstream 보안 수정 `override_whitelisted_method` 수용 + Clestra idx 기반 로직 유지), `bom_configurator.bundle.js`는 Clestra판 채택, bom.json/project.json은 타임스탬프 충돌이라 upstream, bom.py 4건은 upstream 채택(4번째는 get_list 필드 `qty` vs `idx`; BOM Creator 트리가 깨지면 `idx`를 다시 적용). [source: repo-docs | as-of: 2026-07-05]
- update 뒤 확인 대상: BOM Creator 트리(추가·삭제·복제), PBM 그리드·들여쓰기, CSO finished_items 그리드, Quick Entry 회사 자동 채움(Item/Project), 인쇄 형식, HRMS 폼. [source: repo-docs | as-of: 2026-07-05]
- update가 BOM/BOM Item Custom Field 65개 이상을 지워(DB 컬럼은 남음) 2026-06-01 15:30 이후 발행 BOM의 leaf_width 등이 NULL이 됐고, `add_bom_custom_fields_mirror` 패치와 일회성 SQL backfill(+89 BOM, +328 BOM Item leaf_width)로 복구했다([[doctype-bom-creator]]). [source: repo-docs | as-of: 2026-07-05]

## 동작 주의 (커밋 기록에서)
- v15 그리드 페이지 이동 함수는 `grid_pagination.go_to_page`이며 `change_page`는 없다(Packing QR 버그 원인) [source: repo-git-log-part1 | as-of: 2026-07-13]
- `doctype_css`는 실존하지 않는 훅이라 DocType 전용 CSS는 JS에서 css link를 주입해 로딩한다 [source: repo-git-log-part1 | as-of: 2026-07-09]
- 코어 grid_row.js show_form()은 편집 폼을 화면 맨 위로 스크롤해 상단 고정 요소(navbar, page-head, form-tabs, grid-heading)에 가려지게 한다 [source: repo-git-log-part1 | as-of: 2026-08-12]
- Link 컨트롤 set_value는 서버 링크검증을 기다리는 비동기라, MultiSelectDialog.make()가 곧바로 get_results()를 부르면 프리필 값이 첫 조회에 반영되지 않는다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 코어 다이얼로그 기본 검색에는 사용자 Company User Permission이 적용된다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 코어는 숨은 컨트롤을 hide-control 클래스(display:none !important)로 숨기므로 `$wrapper.show()`가 아닌 df.hidden 변경 + control.refresh()로 보여야 한다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 코어 Sortable 드래그는 행 하나만 옮기고, render_result_rows는 기존 행의 DOM 위치를 옮기지 않는다(신규 행만 append) [source: repo-git-log-part1 | as-of: 2026-08-14]
- JS `frappe.db.get_list`는 reportview.get_list 경유라 child doctype 조회 시 `parent`가 아니라 `parent_doctype`을 써야 한다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- v15 서버는 mandatory_depends_on을 강제하지 않아 API·임포트로 빈 값이 들어올 수 있다(CSO sales_person 서버 검증을 따로 둔 이유) [source: repo-git-log-part1 | as-of: 2026-08-26]
- on_update에서 frappe.rename_doc을 부르면 DB는 새 이름이 되지만 self.name은 옛 이름으로 남아, 뒤에 도는 코어 훅(Workflow Action 생성 등)이 'Could not find Reference Name'으로 저장 전체를 롤백시킨다 — rename 직후 self.name을 맞춰야 한다 [source: repo-git-log-part1 | as-of: 2026-08-26]
- 그리드 페이지 전환(grid_pagination.go_to_page)은 grid.refresh가 아니라 render_result_rows만 부르므로, 행 렌더를 꾸미는 코드는 render_result_rows도 래핑해야 2페이지 이후에 적용된다 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 코어 copy_doc은 개정(amend)일 때 no_copy를 무시하고 값을 그대로 복사한다(create_new.js: `is_no_copy = !from_amend && df.no_copy`); frm.copy_doc()은 값을 반환하지 않으므로 새 문서는 onload(newdoc) 콜백으로 받는다 [source: repo-git-log-part1 | as-of: 2026-09-02]
- private 첨부의 열람 권한은 File.attached_to 문서의 읽기 권한으로 판정된다 — 새 문서 화면에서 저장 전에 올린 파일은 임시 이름(new-…)에 붙어 남아 업로더 외에는 열 수 없다 [source: repo-git-log-part1 | as-of: 2026-09-02]
- Frappe 코어는 disabled Check 필드를 가진 doctype을 링크 검색에서 자동 제외하지만(desk/search.py), 저장 때 _validate_links는 존재만 보고 disabled는 보지 않는다 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 코어 DocField(예 ERPNext Project.sales_order/department/priority/project_template)는 앱에서 지울 수 없어 hidden Property Setter로 숨긴다 — 2026-04/05 upstream restoration 이후 코어 JSON을 고치지 않는 방침; Column Break를 hidden으로 해도 layout.js make_column이 df.hidden을 보지 않아 빈 컬럼이 자리를 차지한다 [source: repo-git-log-part1 | as-of: 2026-09-08]
- Frappe 리스트뷰 컬럼은 in_list_view인 docfield만 setup_columns가 만들므로, 표준 필드(_assign, creation 등)를 컬럼으로 보이려면 setup_columns 결과에 직접 끼워 넣어야 한다; col.df는 공유 docfield 객체라 label을 바꾸면 폼 라벨도 바뀐다 [source: repo-git-log-part1 | as-of: 2026-09-16]
- frappe.meta는 docname마다 docfield를 copy_dict로 복제하고 그리드는 그 복사본으로 그리므로, 그리드 셀 formatter는 `frappe.meta.set_formatter(dt, fieldname, docname, fn)`으로 걸어야 한다 [source: repo-git-log-part1 | as-of: 2026-09-14]
- 2026-09-16 `3c89bfa1` 리스트뷰 적용 필터가 세션 간에 남지 않게 했다(user_settings의 filters만 저장·반환에서 빼고 sort_by/sort_order는 유지; 코어 수정 없이 app_include_js `no_filter_persistence_v1.js`) [source: repo-git-log-part1 | as-of: 2026-09-16]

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

## 파일·워크스페이스 동작 (Clea·Drawings management 세션 관찰)
- private 파일은 `Cache-Control: private,max-age=3600,stale-while-revalidate=86400`으로 내려가고, 폼 미리보기만 `?v=modified`를 붙이므로 같은 파일 이름을 재사용하면 사이드바·직접 링크에 옛 이미지가 보인다 → 파일 이름을 고유하게 만든다. [source: session-clea | as-of: 2026-12-11]
- File insert는 `strip_exif_metadata_from_uploaded_images=1`일 때 .jpg를 기본 품질(75)로 다시 저장한다; 피하려면 디스크에 직접 쓰고 `flags.copy_from_existing_file=True`, `file_url`, `content_hash`로 File을 넣는다. [source: session-clea | as-of: 2026-12-11]
- `_delete_file_on_disk`는 content_hash가 있고 같은 해시의 다른 File이 없을 때만 디스크 파일을 지운다. [source: session-clea | as-of: 2026-12-11]
- Desk는 워크스페이스 페이지 데이터를 전체 새로고침 전까지 메모리(`this.pages`)에 캐시하므로 바로가기가 안 보일 수 있다; `get_desktop_page`가 사용자별 서버 기준 값을 보여 준다. [source: session-clea | as-of: 2026-12-11]
- Role Profile을 저장하면 그 사용자들의 역할 동기화가 큐 작업으로 처리된다. [source: session-clea | as-of: 2026-12-11]
- File의 private/public 전환은 `File.handle_is_private_changed`가 물리 파일을 옮기고 `update_existing_file_docs`가 같은 `content_hash`를 가진 형제 File 문서들도 함께 고친다(Item DXF 46개 전환 때 물리 파일 32개 이동). [source: session-drawings-management | as-of: 2026-12-07]
- Attach 컨트롤 `set_upload_options`는 `options.make_attachments_public = this.df.make_attachment_public ? 1 : this.frm.meta.make_attachments_public`로 정한 뒤 `Object.assign(options, this.df.options)`를 하므로, 폼 JS에서 `df.options`를 객체로 주면 공개 여부·허용 확장자를 덮어쓸 수 있다([[doctype-item]] `drawing_dxf`). [source: session-drawings-management | as-of: 2026-12-07]
- Attach 필드 목록 거르기는 기본 Filter의 "is set / not set"을 쓴다; Attach 필드에 `in_standard_filter`를 켜면 필터 막대에 쓸모없는 업로드 컨트롤이 뜬다. [source: session-drawings-management | as-of: 2026-12-07]

## 동작 주의 (PBM 세션 관찰, 2026-11-30 ~ 12-09)
- `check_if_latest` → `load_doc_before_save`는 자식 표까지 문서 전체를 읽지만 `modified`와 `docstatus`만 쓴다 [source: session-pbm | as-of: 2026-11-30]
- `frappe.db.get_value(doctype, None, ...)`는 tabSingles를 조회한다; `grid.reset_grid()`는 상태를 비우고 `refresh()`를 부르며 이어지는 `frm.refresh_field`가 그리드를 다시 그린다; jQuery `.show()`는 행마다 computed style을 읽어 레이아웃을 강제한다 [source: session-pbm | as-of: 2026-11-30]
- `doc.db_set`은 같은 객체에 `run_method("on_change")`를 부르고 `_doc_before_save`는 그대로 남는다 [source: session-pbm | as-of: 2026-12-03]
- `frappe.enqueue(deduplicate=True, enqueue_after_commit=True)`는 호출 시점에 중복을 확인하지만 실제 등록은 commit 뒤라 한 요청 안의 여러 호출은 막지 못한다(BMP 중복 생성 원인) [source: session-pbm | as-of: 2026-12-03]
- 표준 Print Format은 앱 JSON 파일과 DB `format_data` 두 곳에 있고, developer_mode=1에서 `doc.save()`는 파일을 다시 내보내므로 DB는 `frappe.db.set_value` 후 `frappe.clear_document_cache`로 고친다 [source: session-pbm | as-of: 2026-12-03]
- `frappe.handler.run_doc_method`: `docs`로 부르면 `get_doc(docs)`와 `check_if_latest()`를 돌려 docstatus 2 문서에 "Cannot edit cancelled document"를 내고, `dt`/`dn`로 부르면 최신 확인 없이 `get_doc(dt, dn)`만 한다; `frm.call`은 `docs` 경로를 쓴다 [source: session-pbm | as-of: 2026-12-09]
- Frappe는 `after_insert`를 부르고 `on_insert`는 부르지 않는다 [source: session-pbm | as-of: 2026-12-09]
- autoname "prompt"에서 `__newname`이 있으면 `set_new_name`이 일찍 끝나 자식 행 이름이 `before_save`에서 임시 이름으로 남는다; `submit()`은 validate + before_submit을 돌리고 before_save는 돌리지 않는다 [source: session-pbm | as-of: 2026-12-09]
- 브라우저는 doctype을 modified 키로 localStorage에 캐시하고, `frappe.clear_cache(doctype=X)`가 `reset_metadata_version()`으로 이를 비운다 [source: session-pbm | as-of: 2026-12-09]

## 동작 주의 (QR 세션 관찰, 2026-12-09 ~ 12-10)
- `frappe.get_all` 필터에 `["between", [120,130]]`을 쓰면 SQL 문법 오류가 나서 raw SQL로 대신했다. Single DocType은 테이블이 없어 행 수는 tabSingles·DocField로 확인한다. [source: session-qr | as-of: 2026-12-09]
- `frappe.call` 오류 처리에서 404 상태 핸들러는 `opts.silent`이어도 msgprint 창을 띄운다. [source: session-qr | as-of: 2026-12-10]
- Desk 폼 스크립트 함수는 전역이 아니어서 Playwright 시험은 UI를 직접 누르고 `frappe.ui.Scanner`를 monkeypatch해 `on_scan`을 잡는다. 그리드 터치 떨림은 CDP `Input.dispatchTouchEvent`(touchStart → +1/+2px touchMove → touchEnd)로 재현한다. [source: session-qr | as-of: 2026-12-10]
- www 페이지 스크립트에서 jQuery `$`는 `frappe.ready` 전에는 없어서 `$(document).on('hidden.bs.modal', ...)` 같은 핸들러는 `frappe.ready(boot)` 안에서 등록한다. [source: session-qr | as-of: 2026-12-10]
