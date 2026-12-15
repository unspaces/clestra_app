---
name: clestra-app
description: eClestra의 주 커스텀 Frappe 앱 clestra_app. hooks.py·커스텀 DocType 194개·스케줄 작업·인쇄 Jinja 메서드·패치가 모두 여기 있어 eClestra 동작 대부분을 정한다
aliases: ["clestra_app", "Clestra App", "clestra_app hooks.py", "hooks.py"]
metadata:
  type: module
---
## Current picture
- clestra_app은 [[eclestra]]의 주 커스텀 Frappe 앱이며(app_title "Clestra App", publisher Se Yong EOM, MIT), 이 노드의 hooks.py 기준은 main `5e52238b`(2026-12-14)다 [source: repo-hooks | as-of: 2026-12-14]
- custom DocType 정의는 196개 섹션(이름 기준 194개), 11개 모듈이다: Clestra App 74, Clestra Manufacturing 41, Clestra Selling 37, Clestra Quotation 12, Clestra Bot·One Clestra·Site Operations 각 7, 그 밖 [source: repo-doctypes | as-of: 2026-12-14]
- Inspection Items와 Inspection List Builder는 `clestra_app`·`site_operations` 두 폴더에 두 번 정의돼 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 데스크 CSS 5개·JS 17개를 app_include로 등록하고 파일명에 버전 접미사를 붙이며, CSS를 고치면 캐시 때문에 파일명(곧 hooks.py)을 바꿔야 한다 [source: repo-hooks | as-of: 2026-12-14] [source: repo-git-log-part1 | as-of: 2026-08-31]
- 인쇄 Jinja 메서드는 hooks.py 등록에 의존한다: 2026-12-03 hooks.py가 약 30초 비었을 때 BMP 메일 11통의 PDF 렌더가 실패했다([[print-attachments]]) [source: session-pbm | as-of: 2026-12-03]
- `after_migrate`가 migrate마다 커스텀 DocPerm·워크스페이스 override·Property Setter를 다시 적용한다 [source: repo-hooks | as-of: 2026-12-14]
- 스케줄: 매일 10:01 환율, 0시 Session Topic 점검 요청, 3시 NAS 사진 동기화, 4시 SO Scan 동기화, 9시 MBR 알림·캠페인·마케팅 리포트, 5분마다 Instagram 게시, daily CSO↔Serial 정합성 점검 [source: repo-hooks | as-of: 2026-12-14]
- patches.txt는 120개(`[pre_model_sync]` 2, `[post_model_sync]` 118)이고 Item 관련 패치가 가장 많다 [source: repo-hooks | as-of: 2026-12-14]
- 2026-11-30 18:00 KST부터 블루그레이 테마 `clestra_theme_v2.css`가 전체 사용자(라이트 화면)에 적용됐다 [source: session-pbm | as-of: 2026-11-30]
- 주의: 커밋 5280f33c·d6e16935의 hooks.py는 195행 문법 오류였다(5d2e48fa에서 수정) — 두 커밋으로 되돌리거나 checkout하지 않는다 [source: session-pbm | as-of: 2026-11-30]
- Item Price pure-code 보정 override는 2026-08-13 Item 역전([[artifact-item-reversal-plan]])으로 제거됐다 [source: repo-hooks | as-of: 2026-12-14]
- 다른 절: 앱 기본 정보, custom DocType 구성, 데스크 CSS·JS, 웹 CSS·JS, 페이지·DocType별 JS/CSS, Jinja 메서드, after_migrate·부팅·기타 훅, doc_events 요약, scheduler_events, patches.txt, 운영 중 hooks.py 사고·변경 [source: repo-hooks | as-of: 2026-12-14]

## 앱 기본 정보 (hooks.py, main 5e52238b)
- hooks.py 기준 커밋은 main `5e52238b`(2026-12-14)다 [source: repo-hooks | as-of: 2026-12-14]
- `app_name = "clestra_app"`, `app_title = "Clestra App"`, `app_publisher = "Se Yong EOM"`([[seyong]]), `app_description = "Applications for Clestra"`, `app_license = "MIT"` [source: repo-hooks | as-of: 2026-12-14]
- 모듈 경로 예: `clestra_app.clestra_app`(Feedback·Session Topic·Project Photo·Whats New·마케팅), `clestra_app.clestra_selling`(Design Request·Sales Order Formula), `clestra_app.clestra_quotation`(PCS), `clestra_app.clestra_manufacturing`(Billing Master Preview·PBM), `clestra_app.one_clestra`(SO Scan), `clestra_app.utils`, `clestra_app.overrides` [source: repo-hooks | as-of: 2026-12-14]
- 스케줄 작업들은 원래 erpnext/hooks.py에 직접 들어 있던 것을 upstream 병합을 쉽게 하려고 clestra_app으로 옮긴 것이다 [source: repo-hooks | as-of: 2026-12-14]

## custom DocType 구성 (repo 기준, main 5e52238b)
- 2026-12-14 repo head의 custom DocType 정의는 196개 섹션(이름 기준 194개)이며 11개 모듈에 나뉜다: Clestra App 74, Clestra Manufacturing 41, Clestra Selling 37, Clestra Quotation 12, Clestra Bot 7, One Clestra 7, Site Operations 7, Clestra CRM 3, Clestra Project 3, Items 3, Clestra Buying 2 [source: repo-doctypes | as-of: 2026-12-14]
- Inspection Items와 Inspection List Builder는 `clestra_app` 폴더와 `site_operations` 폴더에 한 번씩, 두 번 정의돼 있다 [source: repo-doctypes | as-of: 2026-12-14]
- Clestra App 모듈(폴더 `clestra_app`, 비자식 40개·자식 표 34개)의 비자식 DocType: [[doctype-additional-features]], [[doctype-ai-image-generation]], [[doctype-ai-image-product]], [[doctype-ai-image-settings]], [[doctype-costing-rate]], [[doctype-door-combi]], [[doctype-fabrication-schedule]], [[doctype-feedback]], [[doctype-final-product]], [[doctype-formula-code-set]], [[doctype-formula-library]], [[doctype-formula-variable]], [[doctype-inspection-list]], [[doctype-inspection-list-builder]], [[doctype-instagram-settings]], [[doctype-m365-account-request]], [[doctype-marketing-post]], [[doctype-marketing-settings]], [[doctype-monthly-business-review]], [[doctype-operation-report-team]], [[doctype-panel-type]], [[doctype-point-value]], [[doctype-print-group]], [[doctype-product-color]], [[doctype-product-name]], [[doctype-product-thickness]], [[doctype-product-type]], [[doctype-production-schedule]], [[doctype-project-photo]], [[doctype-project-references]], [[doctype-qbom-creator]], [[doctype-session-topic]], [[doctype-social-media-campaign]], [[doctype-team-monthly-report]], [[doctype-whats-new]] 및 업무 외 DocType 5개([[doctype-rps]], [[doctype-rps-mania]], [[doctype-worldcup-bet]], [[doctype-worldcup-chat]], [[doctype-worldcup-nickname]]) [source: repo-doctypes | as-of: 2026-12-14]
- Clestra Manufacturing 모듈(비자식 19개·자식 표 22개)의 비자식 DocType: [[doctype-annotation-field]], [[doctype-billing-master-preview]], [[doctype-drawing-annotation]], [[doctype-item-bom-alias]], [[doctype-item-qr]], [[doctype-label-print-job]], [[doctype-label-print-settings]], [[doctype-label-printer]], [[doctype-mpr-code]], [[doctype-ncr]], [[doctype-packing-package]], [[doctype-packing-qr]], [[doctype-production-order-no]], [[doctype-project-billing-master]], [[doctype-qr-label]], [[doctype-selection-library]], [[doctype-vp-management]], [[doctype-vp-matrix-import]] 및 시험용으로 보이는 [[doctype-grid-test]] [source: repo-doctypes | as-of: 2026-12-14]
- Clestra Selling 모듈(비자식 13개·자식 표 24개)의 비자식 DocType: [[doctype-clestra-commercial-invoice]], [[doctype-clestra-sales-order]], [[doctype-clestra-selling-settings]], [[doctype-cost-code]], [[doctype-design-request]], [[doctype-door-hardware-spec]], [[doctype-drawing-type]], [[doctype-exchange-rate-hedge]], [[doctype-item-bundle]], [[doctype-option-master]], [[doctype-quotation-costing-template]], [[doctype-sales-order-formula]], [[doctype-so-archive-index]] [source: repo-doctypes | as-of: 2026-12-14]
- Clestra Quotation 모듈(비자식 8개·자식 표 4개)의 비자식 DocType: [[doctype-clestra-quotation]], [[doctype-estimate-direct-cost]], [[doctype-estimate-glass-costing]], [[doctype-estimate-installation-cost]], [[doctype-pcs]], [[doctype-pcs-cost-code]], [[doctype-quotation-master]], [[doctype-quotation-value-settings]] [source: repo-doctypes | as-of: 2026-12-14]
- Clestra Bot 모듈(비자식 4개·자식 표 3개)은 [[clea]]의 DocType이다: [[doctype-clestra-bot-conversation]], [[doctype-clestra-bot-message]], [[doctype-clestra-bot-settings]], [[doctype-clestra-bot-tool-call]] [source: repo-doctypes | as-of: 2026-12-14]
- One Clestra 모듈(비자식 4개·자식 표 3개): [[doctype-oc-hardware-spec]], [[doctype-one-clestra-signature]], [[doctype-one-clestra-so]], [[doctype-so-scan]] [source: repo-doctypes | as-of: 2026-12-14]
- Site Operations 모듈(폴더 `site_operations`, 비자식 5개·자식 표 2개): [[doctype-finish-material-list-builder]], [[doctype-inspection]], [[doctype-inspection-list-builder]], [[doctype-site-check]], [[doctype-work-schedule]] [source: repo-doctypes | as-of: 2026-12-14]
- 작은 모듈: Clestra CRM은 [[doctype-opportunities]]·[[doctype-service-request]], Clestra Project는 [[doctype-job-id]]·[[doctype-project-group]], Items는 [[doctype-sub-item]], Clestra Buying은 [[doctype-glass-blind-purchase-order]]가 비자식 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]

## 데스크 CSS·JS (app_include)
- `app_include_css` 5개: `clestra_app_v3.css`, `clestra_sales_order_v47.css`, `frappe_overrides_v4.css`, `grid_overrides_v15.css`, `clestra_theme_v2.css`(블루그레이 상단바·표 머리글, 라이트 화면만; 다른 CSS를 덮으므로 맨 뒤) [source: repo-hooks | as-of: 2026-12-14]
- `app_include_js` 17개 중 설명이 붙은 것: `clestra_kr_text_v1.js`(현장 화면 문구를 Korea 회사만 한글, 그 외 영어 — `clestra.t`), `no_filter_persistence_v1.js`(리스트뷰 필터를 세션 넘어 유지 안 함, Sort Selector 정렬은 유지), `grid_touch_check_v4.js`(태블릿 그리드 체크박스 탭 영역 14x14→64x54, 손가락 떨림을 행 끌기로 안 봄), `breadcrumb_preferred_v2.js`(Formula Library 브레드크럼을 Manufacturing 워크스페이스로) [source: repo-hooks | as-of: 2026-12-14]
- `app_include_js` 계속: `image_annotator_v1.js`·`attach_control_annotate_v1.js`(TUI Image Editor 이미지 주석, CDN lazy-load, Attach 컨트롤에 붙임), `pbm_print_default_v3.js`(Taicang Factory([[taicang-factory]])는 PBM 인쇄 기본 포맷 Clestra PBM EN), `lock_listview_customize_v1.js`(System Manager 아닌 사용자에게 List Settings/Customize 제거), `feedback_link_newtab_v1.js`(Help 드롭다운 "eClestra Feedback" 링크 새 탭), `clestra_tree_lines_v1.js`(CSO finished_items·PBM po_items 공용 트리 연결선) [source: repo-hooks | as-of: 2026-12-14]
- 설명 없는 `app_include_js`: `quick_entry_custom_v6.js`, `list_filter_patch_v1.js`, `draggable_dialog_v1.js`, `link_field_autoopen_v7.js`, `copy_doc_autoname_v1.js`, `formatters_qty_uom_v1.js`, `remove_grid_filter_row_v4.js` [source: repo-hooks | as-of: 2026-12-14]
- 정적 파일 이름에 버전 접미사(`_v3`, `_v47` 등)를 붙여 hooks.py에 등록한다 [source: repo-hooks | as-of: 2026-12-14]
- 2026-04-15 `91a94504` Quick Entry 커스텀 JS v3/v4/v5와 List Filter Patch v1을 추가했다; 버전 번호를 올린 것은 브라우저 캐시를 우회하려는 버전업이다 [source: repo-git-log-part1 | as-of: 2026-04-15]
- 2026-04-23 `6e062427` `clestra_app_v3.css`([[doctype-project-billing-master]]용 가로 스크롤·동적 헤더·드롭다운), `clestra_sales_order_v10.css`·`v14.css`([[doctype-clestra-sales-order]]용), `draggable_dialog_v1.js`(다이얼로그를 끌어 옮김)를 추가했다 [source: repo-git-log-part1 | as-of: 2026-04-23]
- 2026-05-14 upstream restoration Wave 12·13부터 Frappe form 코어 JS의 Clestra 수정은 clestra_app/public/js monkey-patch(app_include_js)로, 코어 CSS 커스텀은 app_include_css 파일(예: `frappe_overrides_v3.css`)로 적용한다([[frappe-erpnext]]) [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-07-13 `b8cf0090` `remove_grid_filter_row` v3→v4: 전역 그리드 filter-row 제거에서 `.ppl-filter-allowed` 마커가 있는 그리드([[doctype-packing-qr]] items)를 예외로 했다; detail_bom_items는 v3 때부터 예외였다 [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-08-31 `28243960` 운용 메모: app_include_css 파일을 고치면 캐시 무효화를 위해 파일명을 바꿔야 하고 그것은 hooks.py 수정이라, 작은 스타일은 `frappe.dom.set_style`로 JS에서 주입하기도 한다 [source: repo-git-log-part1 | as-of: 2026-08-31]

## 웹(위키·포털) CSS·JS
- `web_include_css`: `clestra_wiki_v1.css`(넓은 콘텐츠 이미지를 칼럼 안으로, 잘림 없음) [source: repo-hooks | as-of: 2026-12-14]
- `web_include_js`: `image_annotator_v1.js`·`wiki_annotator_v1.js`(위키/포털 이미지 주석, jQuery는 위키 페이지에 이미 있음), `wiki_mobile_sidebar_v2.js`(기본 모바일 사이드바가 불안정해 모바일 "Contents" 드로어), `wiki_image_zoom_v1.js`(콘텐츠 이미지를 탭하면 원본) — [[eclestra-wiki]] [source: repo-hooks | as-of: 2026-12-14]

## 페이지·DocType별 JS/CSS
- `page_js`: "organizational-chart" → `organizational_chart_redirect.js` — Frappe HR Organizational Chart(Employee 기반, 0건) 대신 Department 조직도 `/app/org-chart`로 보낸다 [source: repo-hooks | as-of: 2026-12-14]
- `doctype_list_js`: Currency Exchange([[doctype-currency-exchange]]), Project, Item, Item Price([[doctype-item-price]]), Selection Library [source: repo-hooks | as-of: 2026-12-14]
- `doctype_js`: Project(`project.js`, `project_merge.js`), Customer, Item, BOM Creator, Address, File, Project Billing Master·Clestra Sales Order(`drawing_annotation_forms_v7.js` 주석 도면 공용 다이얼로그) [source: repo-hooks | as-of: 2026-12-14]
- `doctype_css`: Project Billing Master → `project_billing_master.css`, Item QR → `item_qr.css` [source: repo-hooks | as-of: 2026-12-14]

## Jinja 메서드 (인쇄 포맷용)
- `clestra_app.utils.print_attachments`: `get_attachment_pages`(첨부 파일을 이미지 페이지로 임베드), `consolidate_zone_rows`(ITEMS 섹션 zone별 동일 (item_code,height,width) 행 병합·qty 합산), `get_cover_attachments`(Cover 페이지 ATTACHMENT 박스: 파일명+Description), `get_print_image`(단일 이미지 → data URI, PBM door_cover), `parse_zone_qty`(PBM Panel 섹션 zone_qty JSON) — [[print-attachments]] [source: repo-hooks | as-of: 2026-12-14]
- `clestra_app.utils.drawing_annotation.render_annotated_drawing`(PBM Door 섹션 주석 도면), `clestra_app.utils.barcode_print.item_barcode_svg`·`item_barcode_value`(Code128), `clestra_app.utils.item_image_variant.pick_image`(회사·조건별 아이템 이미지) [source: repo-hooks | as-of: 2026-12-14]

## after_migrate·부팅·기타 훅
- `after_migrate`: `custom_permissions.ensure_custom_permissions`(DocType reload가 DocPerm 행을 지우고 JSON 선언분만 다시 넣으므로 migrate마다 커스텀 DocPerm 재적용, 규칙 목록은 `clestra_app/utils/custom_permissions.py`), `workspace_overrides.apply_workspace_overrides`, `custom_property_setters.ensure_property_setters` [source: repo-hooks | as-of: 2026-12-14]
- `welcome_email = "clestra_app.utils.welcome.get_welcome_subject"`: ERPNext의 "Welcome to ERPNext" 환영 메일 제목 override [source: repo-hooks | as-of: 2026-12-14]
- `boot_session = "clestra_app.utils.boot.boot_session"`: Address용 API 키를 site_config.json에서 `frappe.boot`으로 클라이언트에 노출하고 JS hook이 읽는다(값은 기록하지 않음) [source: repo-hooks | as-of: 2026-12-14]
- 같은 `utils/boot.py`가 User.company → Company.country로 `frappe.boot.clestra_is_korea`를 정하고 `clestra.t(en, ko)`(`clestra_kr_text_v1.js`)가 이 값을 쓴다 [source: session-pbm | as-of: 2026-12-09]
- `extend_bootinfo = ["...whats_new.whats_new.boot_feed"]`: Notifications의 What's New 탭을 frappe.io 소식 대신 eClestra What's New로(12-03 세용님 결정) — [[doctype-whats-new]] [source: repo-hooks | as-of: 2026-12-14]
- `override_doctype_dashboards`: Customer([[doctype-customer]]) → `customer_dashboard.get_dashboard_data`(erpnext customer_dashboard.py 대체), Project → `project_dashboard.get_dashboard_data` [source: repo-hooks | as-of: 2026-12-14]
- `additional_timeline_content`: Project Activity에 공사·디자인·구미공장([[gumi-factory]]) 일정을 보인다(2026-12-04 세용님 요청) [source: repo-hooks | as-of: 2026-12-14]
- `override_doctype_class`: BOM Creator·BOM Creator Item → Clestra 포크([[doctype-bom-creator]]), Website Theme → `clestra_app.overrides.website_theme.CustomWebsiteTheme`(컴파일된 테마 CSS를 고정 파일명으로 둬 theme_url이 S3 mount의 지워진 랜덤 해시 파일로 바뀌어 404·사이트 CSS 소실되는 것 방지) [source: repo-hooks | as-of: 2026-12-14]
- Item Price pure-code 보정 override는 2026-08-13 제거됐다(역전) — item_code == name이라 불필요(inert) [source: repo-hooks | as-of: 2026-12-14]
- `override_whitelisted_methods`: erpnext bom_creator RPC 11개를 Clestra 구현으로 [source: repo-hooks | as-of: 2026-12-14]
- `permission_query_conditions`·`has_permission`: [[doctype-project-photo]](Hidden·[ND] 앨범 사진은 Project Photo Confidential 역할만), [[doctype-so-scan]](Clestra Korea 직원만) [source: repo-hooks | as-of: 2026-12-14]
- Product Color 자동 생성은 doc_events가 아니라 `product_color.py` 모듈의 monkey-patch로 `_validate_links` 이전에 실행한다(before_validate는 `_validate_links` 이후라 Link 오류를 막지 못했음) — [[doctype-product-color]] [source: repo-hooks | as-of: 2026-12-14]

## doc_events 요약 (2026-12-14)
- Communication `after_insert` → `feedback_thread.link_email_reply`, Comment `after_insert` → `feedback_thread.link_comment` + `session_topic.on_comment` — [[doctype-feedback]], [[doctype-session-topic]] [source: repo-hooks | as-of: 2026-12-14]
- Selection Library `validate` → `selection_library_map.validate_item_map` — [[doctype-selection-library]] [source: repo-hooks | as-of: 2026-12-14]
- Item: autoname, before_insert 4개, validate 3개, on_update 3개, after_delete, before_rename, after_rename — [[doctype-item]] [source: repo-hooks | as-of: 2026-12-14]
- Project: autoname, validate 5개, on_update 2개 — [[doctype-project]]; Project Group `before_insert` → Job ID 자동 부여 — [[doctype-project-group]] [source: repo-hooks | as-of: 2026-12-14]
- Clestra Sales Order: before_insert·after_insert·on_trash(Serial), on_update 2개, on_update_after_submit, on_change 3개, after_delete — [[doctype-clestra-sales-order]]; Clestra Quotation `on_change` → PCS 갱신 [source: repo-hooks | as-of: 2026-12-14]
- Formula Library·BOM Creator `on_update` → Sales Order Formula 동기화; User validate/after_insert/on_update → 회사 격리 User Permission — [[doctype-user]] [source: repo-hooks | as-of: 2026-12-14]

## scheduler_events (2026-12-14)
- cron `1 10 * * *`(매일 10:01): `currency_exchange.update_exchange_rates`(KRW 기준 USD/JPY/CNY/HKD, Bank of Korea ECOS)와 `update_hkd_based_rates`(HKD 기준 USD/KRW/JPY, frankfurter.dev) [source: repo-hooks | as-of: 2026-12-14]
- cron `0 3 * * *`(매일 03:00): 서울 NAS 사진 폴더 → Project Photo 동기화(`project_photo.nas.enqueue_sync`, long 큐에 넣기만) — [[nas-photo-sync]] [source: repo-hooks | as-of: 2026-12-14]
- cron `0 4 * * *`(매일 4시 KST): NAS SO 폴더 → SO Scan 동기화 + 새 PDF 발행 시각 읽기(`so_scan.enqueue_sync`, 사진 동기화 3시와 겹치지 않게) [source: repo-hooks | as-of: 2026-12-14]
- cron `0 0 * * *`(매일 0시 KST): `session_topic.daily_request` — 세션마다 자기 Session Topic 점검 요청 [source: repo-hooks | as-of: 2026-12-14]
- cron `0 9 * * *`(매일 9시 KST): `monthly_business_review.send_reminders`(운영회의 3일 전 미제출 팀 작성자에게 보고서 작성 메일), `social_media_campaign.run_campaigns`(다음 게시물 묶음), `marketing_post.send_scheduled_report`(Marketing Settings 리포트, 매월 1일/매주 월요일) [source: repo-hooks | as-of: 2026-12-14]
- cron `*/5 * * * *`(5분마다): `marketing_post.publish_due` — 게시 시각이 된 승인 게시물을 Instagram에 올린다(Marketing Settings의 Posting Time) — [[doctype-marketing-post]] [source: repo-hooks | as-of: 2026-12-14]
- daily: `codification.notify_serial_integrity` — CSO ↔ Serial No 정합성 스캔; 32099·22041 두 건이 모두 몇 주 지나 사용자 제보로 발견된 것이 계기 [source: repo-hooks | as-of: 2026-12-14]
- daily: `erpnext.assets.doctype.asset_maintenance_log.asset_maintenance_log.update_asset_maintenance_log_status` — ERPNext v15.29.0 upstream의 잘못된 경로(ImportError) 우회; Asset Maintenance를 안 쓰면 지워도 됨 [source: repo-hooks | as-of: 2026-12-14]

## patches.txt (2026-12-14)
- 패치는 모두 120개: `[pre_model_sync]` 2개(`rename_vp_rate_to_point_value`, `consolidate_quotation_cost_codes`), `[post_model_sync]` 118개 [source: repo-hooks | as-of: 2026-12-14]
- post_model_sync 첫 패치는 `rename_items_append_company_abbr`, 마지막은 `seed_pcs_cost_codes`다 [source: repo-hooks | as-of: 2026-12-14]
- Item 관련 패치가 가장 많다(회사 약어 이름, autoname, item_type, door/leaf 속성, frame_code, image_variants, item code series, billing/screw color 등) — [[doctype-item]] [source: repo-hooks | as-of: 2026-12-14]
- 기타 영역 패치: Project(`add_project_custom_fields`~`add_project_reference_fields`), Customer(`add_customer_custom_fields`, `fix_customer_type_and_groups`, `merge_contractor_into_general_contractor`, `drop_others_customer_group`), Quotation(`quotation_row_inputs`, `quotation_*` backfill들), BOM Creator, Address(`add_address_local_language_fields`, `standardize_address_layout`), One Clestra(`add_oc_migration_custom_fields`, `add_oc_so_project_link`, `add_project_oc_project_name`) [source: repo-hooks | as-of: 2026-12-14]
- 그 밖의 패치: `add_supplier_name_abbr`, `add_uom_pp_qi_custom_fields`, `add_frappe_core_custom_fields`, `add_frappe_core_property_setters`, `add_task_template_status_option`, `add_currency_exchange_source_field`, `migrate_zone_to_child_table`, `worldcup_bet_multimatch`, `add_pune_to_vp_management_factory`, `add_item_dimension_rule_from_vp`, `setup_product_type_master`, `seed_label_printers`, `remove_clestra_bot_page`, `add_clestra_bot_user_role`, `add_department_org_chart_fields`, `setup_cost_code_master`, `seed_pcs_cost_codes` [source: repo-hooks | as-of: 2026-12-14]
- 사용자·권한 패치: `bulk_register_user_company_permissions`(User.company 기준 User Permission 일괄 등록), `item_company_ignore_user_permissions`, `add_user_multi_company_field`, `add_ftst_item_price_perms` [source: repo-hooks | as-of: 2026-12-14]
- CSO·Design Request 패치: `create_clestra_so_workflow`, `hide_sales_order_from_users`, `rename_amend_to_revise`, `add_drawing_annotation_fields`, `remove_annotation_placer_page`, `rename_annotation_source_sales_order`, `derive_finished_items_indent`, `share_approved_design_requests`, `adopt_design_request_orphan_files` [source: repo-hooks | as-of: 2026-12-14]

## 운영 중 hooks.py 사고·변경 (PBM 세션 관찰, [[session-pbm]])
- 커밋 5280f33c·d6e16935의 hooks.py는 195행 문법 오류였고 5d2e48fa에서 고쳐졌다(셋 다 push 전); 앞의 두 커밋으로 되돌리거나 checkout하지 말라는 공지가 있었다 [source: session-pbm | as-of: 2026-11-30]
- 2026-11-30 블루그레이 테마: 시험판(`clestra_theme_v1.css` + `clestra_theme_trial_v1.js`, Administrator와 세용님 계정에만)을 거쳐 18:00 KST에 `clestra_theme_v2.css`로 전체 사용자(라이트 화면) 적용, 커밋 b2c0c2cf; 테마를 고칠 일이 있으면 eClestra Main([[session-eclestra-main]])에 먼저 알린다 [source: session-pbm | as-of: 2026-11-30]
- 2026-11-30 Quotation 세션([[session-quotation]])이 CSO·Clestra Quotation `on_change`에 PCS([[doctype-pcs]]) 훅을 추가했다(CSO on_change에서는 BMP 훅 뒤 목록 끝) [source: session-pbm | as-of: 2026-11-30]
- 2026-11-30~12-01 SO Scan 권한 훅 두 줄(permission_query_conditions·has_permission)이 hooks.py에 들어갔다 [source: session-pbm | as-of: 2026-12-01]
- 2026-12-03 eClestra Main이 hooks.py를 약 30초 비운 동안 Jinja 메서드(`get_print_image`)가 없어 BMP 메일 11통의 PDF 렌더가 실패했다 [source: session-pbm | as-of: 2026-12-03]
- 2026-12-15 Wiki 세션([[session-wiki]])이 hooks.py 한 줄과 새 파일 하나로 비공개 지식 베이스를 System Manager에게만 보이게 하는 변경을 웹 무중단 재시작으로 올렸다 [source: session-pbm | as-of: 2026-12-15]
