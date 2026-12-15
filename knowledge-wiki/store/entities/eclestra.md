---
name: eclestra
description: Clestra의 사내 ERP. Frappe/ERPNext 15 위에 커스텀 앱 clestra_app을 얹은 시스템(eclestra.com)으로, 2026년 기준 7개 법인·공장의 활성 사용자 약 51명이 쓰고 편집의 절반이 Sales Order다
aliases: ["eClestra", "이클레스트라", "eclestra.com", "eClestra ERP"]
metadata:
  type: system
---
## Current picture
- eClestra는 [[frappe-erpnext]] 위에 커스텀 앱 [[clestra-app]](app_name `clestra_app`)을 얹은 사내 시스템이며, 2026-06-08 bench update로 frappe·erpnext가 v15.110.0이 됐다. [source: repo-hooks | as-of: 2026-12-14] [source: repo-docs | as-of: 2026-07-05]
- 사용: 2026-09-29까지 30일 활성 사용자 51명, 7개 법인·공장, 그중 17명이 중국이고, 전체 편집의 51%가 Sales Order다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 운영 사이트 eclestra는 developer_mode=1, gunicorn 워커 5개로 돈다([[server-operations]]). [source: session-pbm | as-of: 2026-11-30]
- 코어 정책: 2026-05 upstream restoration 뒤 "upstream 본체 무수정 정책"을 유지하지만, /apps 타일 로고(`erpnext/hooks.py`)와 `/app` 아이콘 태그(`www/app.html`, 미커밋)는 코어 수정이라 업데이트 때 다시 적용해야 한다. [source: repo-git-log-part1 | as-of: 2026-07-05] [source: session-eclestra-main | as-of: 2026-12-14]
- 화면: 2026-11-30 18:00 KST부터 블루그레이 테마 v2(`clestra_theme_v2.css`)가 전체 사용자에게 적용돼 있다. [source: session-formula-library-part2 | as-of: 2026-11-30]
- 로고: 2026-12-09 민트색 FreshMint 로고로 바꿨고, 2026-12-14 iOS용 apple-touch-icon을 넣어 보드 112가 Done이 됐다. [source: session-eclestra-main | as-of: 2026-12-14]
- 권한: 2026-12-01부터 User의 company·multi-company 값은 System Manager만 바꿀 수 있다. [source: session-quotation | as-of: 2026-12-01]
- 회사 제한이 없는 계정은 2026-12-03 KC 감사 계정 2개가 더해져 5개가 됐다. [source: session-quotation | as-of: 2026-12-03]
- 2026-12-14 외부 분석용 읽기 전용 API 계정(역할 "Read Only API", Clestra Korea 한정, 견적·SO·DR 등 6개 DocType만 읽기)이 생겼다. [source: session-netflix-seoul-check | as-of: 2026-12-14]
- One Clestra 모듈([[doctype-so-scan]], [[doctype-oc-hardware-spec]], One Clestra SO)이 eClestra 안에 있고, `/oneclestra/` 미러 경로는 2026-12-14 nginx 설정에서 제거됐다(reload 대기). [source: session-one-clestra | as-of: 2026-12-14]
- 워크스페이스는 after_migrate `apply_workspace_overrides`가 fixture로 DB를 덮어쓰므로 fixture와 모듈 JSON을 함께 고친다. [source: repo-git-log-part2 | as-of: 2026-10-15]
- 정적 JS 에셋은 1년 캐시라 바꿀 때 파일명 버전(_v2, _v3)을 올린다. [source: repo-git-log-part2 | as-of: 2026-11-06]
- 2026-11-23 [[raven]] 채팅 앱(v2.8.11)과 [[jitsi-meet]] 화상회의 진입점 /meet가 추가됐다. [source: repo-git-log-part2 | as-of: 2026-11-23]
- AI: IT는 AI 도입을 eClestra로 업무를 들여오는 입구로 보며, 사내 AI 도우미는 [[clea]]다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 다른 절: 사용 현황과 AI 도입 제안, hooks.py 기준 전역 화면 설정, 사이트 상태, One Clestra 모듈, 도면 변환, 권한 설계·API 접근, 사용자 회사 권한, UI 테마, 로고, 변경 이력. [source: repo-hooks | as-of: 2026-12-14]

## 사용 현황과 AI 도입 제안 (EXCOM 덱, 2026-11)
- 운영 DB 기준(2026-09-29까지 30일): 활성 사용자 51명, 7개 법인·공장, 그중 17명(1/3)이 중국. [source: artifact-ai-excom | as-of: 2026-11-17]
- 운영 DB 기준(30·90일): 전체 편집의 51%가 Sales Order, 주문당 평균 40라인을 고객 PDF에서 입력, 신·구 시스템 과거 주문 21,000건 검색 가능, 데이터 확인용 PDF·보고서 내보내기 하루 65건. [source: artifact-ai-excom | as-of: 2026-11-17]
- IT는 AI 도입을 eClestra로 업무를 들여오는 입구로 보고, Excel 업무의 eClestra 이전을 디비전 KPI로 삼자고 EXCOM에 요청했다([[ai-adoption]]). [source: artifact-ai-excom | as-of: 2026-11-17]
- 2026-11-16 덱은 표준화 단계에서 업무 흐름을 "one form and one approval flow"로 eClestra에 옮기자고 했다([[artifact-ai-adoption-plan]]). [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 제안된 AI 원칙: 봇은 각 사용자의 eClestra 접근 권한으로만 조회한다. [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## hooks.py 기준 전역 화면 설정 (2026-12-14 main 5e52238b)
- 앱 메타: app_name `clestra_app`, app_title "Clestra App", app_publisher "Se Yong EOM", license MIT [source: repo-hooks | as-of: 2026-12-14]
- desk 전역 CSS 5개(`clestra_app_v3`, `clestra_sales_order_v47`, `frappe_overrides_v4`, `grid_overrides_v15`, 맨 뒤 `clestra_theme_v2`)와 전역 JS 17개가 [[clestra-app]] hooks.py에 등록돼 있다; 블루그레이 테마 CSS는 다른 CSS를 덮으므로 맨 뒤에 둔다 [source: repo-hooks | as-of: 2026-12-14]
- `override_doctype_class`의 Website Theme 오버라이드(`CustomWebsiteTheme`)는 컴파일된 테마 CSS 파일 이름을 고정해 theme_url이 S3 마운트에서 지워진 무작위 해시 파일을 가리키지 않게 한다(404 → 사이트 CSS 소실 방지) [source: repo-hooks | as-of: 2026-12-14]
- `page_js`: Frappe HR Organizational Chart(Employee 기반, 0건)를 Department 조직도 `/app/org-chart`로 돌린다(`organizational_chart_redirect.js`) [source: repo-hooks | as-of: 2026-12-14]
- `boot_session`(`utils.boot.boot_session`)은 Address용 API 키를 site_config에서 frappe.boot으로 클라이언트에 노출한다(값은 기록하지 않음); `extend_bootinfo`는 What's New `boot_feed`다 [source: repo-hooks | as-of: 2026-12-14]

## 사이트 상태 (PBM 세션 기록)
- 운영 사이트 eclestra는 developer_mode=1이고 gunicorn 워커 5개(max-requests 50000)로 돈다([[server-operations]]) [source: session-pbm | as-of: 2026-11-30]

## One Clestra 모듈
- clestra_app의 `one_clestra` 모듈에 [[doctype-so-scan]], [[doctype-oc-hardware-spec]](+자식 OC Hardware Spec SO), One Clestra SO 관련 doctype이 있고, 사이드바 'One Clestra' 워크스페이스에 One Clestra SO·SO Scan 바로가기가 있다. [source: session-one-clestra | as-of: 2026-12-07]
- `eclestra.com/oneclestra/` 경로는 2026-07-31부터 [[oc-mirror]]로 쓰였고 2026-12-14 nginx 설정에서 제거됐다(적용은 nginx reload 대기). [source: session-one-clestra | as-of: 2026-12-14]

## 도면 변환
- 서버 도면 변환 모듈 `drawing_converter`는 [[libredwg]]의 `dwg2dxf`·`dwg2SVG`를 쓰고, 8MB 넘는 DWG 미리보기는 SVG로 바꾸며 미리보기 용량 한도는 25MB다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 권한 설계·API 접근
- 2026-07-31 권한 배정 워크시트([[artifact-permission-worksheet]])는 권한 유형 8개(Read, Write, Create, Submit, Cancel, Revise, Print, Export)와 문서 5개(Customer, Project, Project Group, Design Request, Clestra Sales Order)를 대상으로 했다 [source: artifact-permission-worksheet | as-of: 2026-07-31]
- 2026-12-14 외부 분석용으로 역할 "Read Only API"의 읽기 전용 API 키 계정이 만들어졌다: Clestra Quotation, Quotation Master, PCS, Clestra Sales Order, Design Request, Door Hardware Spec만 읽기 가능, 쓰기·생성·삭제 없음, 회사는 Clestra Korea로 제한 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 그 계정으로 Project와 Item은 403이다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- REST 호출은 Frappe API 헤더 "Authorization: token <api_key>:<api_secret>" 방식이며, 키는 메시지로 보내지 않고 사용자가 권한 600 로컬 파일로 둔다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 사용자 회사 권한
- 2026-12-01 Sales Order 세션 작업(사용자 결정)으로 User의 `company`와 `custom_multi_company` 값은 System Manager만 바꿀 수 있게 됐다(User `validate` 훅 `clestra_app.utils.user_permissions.block_company_change`). 기존 사용자의 두 값 중 하나가 바뀔 때만 확인하며, 이름·비밀번호 변경과 새 사용자 생성은 막지 않는다. [source: session-quotation | as-of: 2026-12-01] [source: session-one-clestra | as-of: 2026-12-01]
- 그 전에는 사용자가 자기 회사를 직접 바꿔 다른 회사 권한까지 얻을 수 있었다(~2026-12-01까지). 회사별 열람 범위를 쓰는 PCS 원가 보호에도 필요한 규칙이다. [source: session-quotation | as-of: 2026-12-01]
- 코드: `utils/user_permissions.py`의 `sync_user_company_permission`은 `custom_multi_company=1` 계정과 회사가 빈 사용자를 건너뛰고, `block_company_change`(User validate)는 System Manager만 company·multi-company를 바꾸게 한다. [source: session-quotation | as-of: 2026-12-02]
- 회사 권한(Company User Permission)은 보통 사용자의 회사에 맞춰 자동 등록되지만, 다중 회사(Multi-Company)가 켜진 사용자는 직접 등록해야 한다. 2026-12-01 기준 다중 회사 사용자는 Administrator 제외 10명이고 그중 8명만 회사 권한이 있다. [source: session-quotation | as-of: 2026-12-01]
- 2026-12-01 기준 회사 제한이 없는 계정은 3개였다(~2026-12-03까지): 다중 회사가 켜졌지만 회사 권한이 등록되지 않은 2명(Clestra China 1, Taicang Factory 1)과 사용자 정보에 회사가 빈 1명. 이들은 모든 회사의 회사별 문서를 볼 수 있다. [source: session-quotation | as-of: 2026-12-01]
- 회사 빈칸 계정이 2개 있다: 하나는 로그인한 적이 있고 Company 권한이 없어 Korea 직원이면 사용자가 Company를 Clestra Korea로 정해야 하며, 다른 하나는 로그인한 적 없는 Taicang 프린터 계정으로 보여 그대로 둬도 된다. [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-03 KC 감사 계정 2개도 다중 회사이고 회사 권한이 없어, 회사 제한 없는 계정은 5개가 됐다(Quotation 보드 79). [source: session-quotation | as-of: 2026-12-03]
- 2026-12-01 기준 회사가 Clestra Korea인 활성 사용자는 27명이다. [source: session-quotation | as-of: 2026-12-01]
- One Clestra 계열 문서(One Clestra SO 등)는 회사별로 나뉘어 보인다(예: 중국 법인 직원은 중국 주문만). [source: session-one-clestra | as-of: 2026-12-07]

## UI 테마 (블루그레이)
- 2026-11-30 06:42 UTC 블루그레이 상단바·표 머리글 시험판이 Administrator와 사용자 1명 계정에만 보이게 올라갔다([[session-eclestra-main]], hooks.py `app_include_js` 한 줄) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 시험판 파일은 `public/css/clestra_theme_v1.css`와 `public/js/clestra_theme_trial_v1.js`(hooks.py `app_include_js`)였고, 전체 적용판은 hooks.py `app_include_css` 끝의 `clestra_theme_v2.css`다. [source: session-quotation | as-of: 2026-11-30]
- 전체 적용은 16:00 KST 예정이었다가 [[seyong]] 지시로 18:00 KST로 미뤄졌고, 2026-11-30 09:00 UTC(18:00 KST) 블루그레이 테마 v2가 전체 사용자에게 적용됐다(라이트 화면의 상단바와 표·목록·리포트 머리글, 커밋 `b2c0c2cf`, 웹 시작 09:00:24 UTC) [source: session-formula-library-part2 | as-of: 2026-11-30]
- v2는 HTML 칸 안의 표 머리글(thead th), 목록·리포트 머리글, PCS 시트(pcs-sheet thead)까지 같은 색으로 바꾸고(글자 대비 최소 6.8:1), 견적 Print 보기의 `cqs-table`은 제외한다. [source: session-quotation | as-of: 2026-11-30]
- 테마 v2의 머리글 색은 `--clestra-head:#465767`이고, `.pbm-table`, `.cqs-table`, 인라인 배경 `fff8e1` 행은 제외한다. [source: session-quotation | as-of: 2026-12-02]
- 2026-11-30 18:00 KST 블루그레이 테마 v2가 전체 사용자에게 적용된 뒤 PBM-TC-26-157을 열어 po_items 29행이 나오는 것을 확인했다(커밋 b2c0c2cf) [source: session-pbm | as-of: 2026-11-30]
- 테마 파일은 hooks.py 테마 줄과 `clestra_theme_*.css/js`이며, 테마를 고칠 일은 eClestra Main 세션에 먼저 알린다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 커밋 `5280f33c`, `d6e16935`의 hooks.py는 문법 오류가 있어 `5d2e48fa`에서 바로잡았다; 앞의 두 커밋으로 되돌리거나 checkout하지 않는다 [source: session-formula-library-part2 | as-of: 2026-11-30]

## 로고 (eClestra Main, 2026-12-09 ~ 12-14)
- 2026-12-09 [[seyong]]이 올린 민트색 로고 `eClestra_logo_A_FreshMint`(PNG·SVG)로 eClestra 로고를 바꿨다: desk 왼쪽 위(SVG, 28px), 로그인 화면, 브라우저 탭 아이콘(파비콘), /apps 앱 선택 화면 eClestra 타일 [source: session-eclestra-main | as-of: 2026-12-09]
- 로그인 전에도 보여야 해서 공개 `/files/` 폴더에 사본(SVG, 원본 PNG, 150px PNG 로그인 배너·시작 화면용, 192px PNG 파비콘용)을 만들어 쓰고, 원본은 비공개 폴더에 남겼다 [source: session-eclestra-main | as-of: 2026-12-09]
- 규칙: SVG에 그림 크기 값(width/height)이 없으면 Frappe가 폭을 0으로 계산해 상단 메뉴에 로고가 안 보이므로, 로고 SVG에는 크기 값이 있어야 한다(공개 사본에 1080×1080을 넣음) [source: session-eclestra-main | as-of: 2026-12-09]
- Website Settings는 Clea 이름으로 바꾸고 예전 값은 따로 저장했다; /apps 타일 로고는 `erpnext/hooks.py` 한 줄(ERPNext 코어)이라 웹 무중단 재시작으로 반영했고 ERPNext 업데이트 때 다시 적용해야 한다(커밋 `cca48c0c`) [source: session-eclestra-main | as-of: 2026-12-09]
- 2026-12-09 /apps 화면 eClestra 타일 로고 변경은 `erpnext/hooks.py` add_to_apps_screen 경로 변경 + "app_hooks" 캐시 삭제 + 웹 HUP로 반영됐다 [source: session-pbm | as-of: 2026-12-09]
- 가로형 로고 `eClestra_lockup_1_horizontal`(SVG·PNG)은 로그인·위키·포털 화면 맨 위 흰 막대에 135×22로 넣었다(공개 사본 SVG에 704.96×114.75 크기 값 추가) [source: session-eclestra-main | as-of: 2026-12-09]
- desk 상단 메뉴는 짙은 블루그레이 배경에서 가로형 로고의 짙은 "CLESTRA" 글자가 안 보여 아이콘 로고를 유지했고, 로그인 화면 가운데 로고도 같은 설정을 써서 아이콘이다(흰 글자 버전이 있으면 가로형 가능) [source: session-eclestra-main | as-of: 2026-12-09]
- 레터헤드·인쇄 서식·메일 서명에 쓰는 회사 "CLESTRA" 로고는 다른 로고라 바꾸지 않았다 [source: session-eclestra-main | as-of: 2026-12-09]
- Website Settings 값(2026-12-09): app_logo `/files/eClestra_logo_A_FreshMint.svg`, favicon `..._192px.png`, banner_image `/files/eClestra_lockup_1_horizontal.svg`, splash_image `..._150px.png`; desk 로고는 Website Settings.app_logo가 Navbar Settings보다 우선한다 [source: session-eclestra-main | as-of: 2026-12-09]
- 2026-12-09 즐겨찾기 아이콘이 안 바뀐다는 지적에, 브라우저가 따로 찾는 `/favicon.ico`와 `/apple-touch-icon.png`가 404였던 것을 확인하고 Website Settings route_redirects 2개(`favicon\.ico`, `apple-touch-icon(-precomposed)?(-\d+x\d+)?\.png` → 192px PNG, 302)를 Clea 이름으로 추가했다 [source: session-eclestra-main | as-of: 2026-12-09]
- Website Settings.favicon은 desk app.html과 base.html 모두에 쓰이고, route_redirects는 정규식이며 `website_redirects` 캐시에 저장된다 [source: session-eclestra-main | as-of: 2026-12-14]
- iPhone Safari는 호스트별로 사이트 아이콘을 캐시해 새로 즐겨찾기를 추가해도 옛 아이콘이 보일 수 있다(2026-12-09 사용자 보고, 보드 112번); 다음 대안인 apple-touch-icon link 추가는 코어 app.html 수정이 필요해 하지 않았다(~2026-12-14 06:21까지) [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14 Safari 즐겨찾기에 ERPNext 기본 아이콘(`erpnext-favicon.svg`)이 나온다는 보고의 원인: 예전에 eClestra가 ERPNext 아이콘을 내보냈고 iOS가 이를 사이트별로 오래 캐시하며, 페이지에 iOS 전용 `apple-touch-icon` 태그가 없어 Safari가 새 아이콘을 받으러 가지 않았다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14 iOS용 아이콘 `/files/eClestra_apple_touch_180.png`(흰 바탕에 민트 막대, 180px; 투명 배경 로고는 iOS에서 검은 바탕으로 보이기 때문)를 Clea 이름으로 등록하고, Website Settings에 `apple-touch-icon` 태그를 넣었으며 직접 요청 경로의 넘겨주기도 이 파일로 바꿨다(재시작 없이 적용) [source: session-eclestra-main | as-of: 2026-12-14]
- `/app` 화면은 Website Settings 설정을 읽지 않아 Frappe 코어 템플릿 `www/app.html`에 아이콘 태그 한 줄을 넣었다(코어 수정 목록에 기록, 미커밋); 로그인 페이지와 `/app/home` 모두 새 태그를 내보내는 것을 확인했다 [source: session-eclestra-main | as-of: 2026-12-14]
- 아이폰 사용자 조치 안내: 즐겨찾기를 지우고 다시 추가, 그래도 안 되면 Safari 설정의 웹 사이트 데이터에서 eclestra.com 삭제(다시 로그인 필요); 즐겨찾기 이름이 "Home"으로 나오는 것은 페이지 제목 때문이라 추가할 때 "eClestra"로 바꾼다 [source: session-eclestra-main | as-of: 2026-12-14]
- 보드 112(FreshMint 로고 교체)는 2026-12-14 일일 점검에서 Done이 됐다(남은 옛 아이콘은 아이폰 Safari 캐시 문제라 서버 쪽 할 일 없음) [source: session-eclestra-main | as-of: 2026-12-14]

## 변경 이력
- 2026-02-06 커밋 `0136c5c0` "Complete Snapshot: Core modifications included, logs excluded"로 bench 전체(코어 수정분 포함, 로그 제외)가 GitHub `unspaces/eClestra` 저장소에 처음 올라갔다 [source: repo-git-log-part1 | as-of: 2026-02-06]
- 2026-05-13~05-15 upstream restoration(Wave 1~14) 작업으로 [[frappe-erpnext]] 코어 파일에 직접 넣었던 Clestra 수정을 clestra_app(Custom Field·Property Setter 패치, doctype_js 훅, app_include_js monkey-patch, CSS)으로 옮기고 코어 파일을 upstream-pristine으로 되돌렸다 [source: repo-git-log-part1 | as-of: 2026-05-15]
- 2026-05-13 `9f5f75ed` ground-state 커밋: hooks.py·patches.txt가 참조하지만 디스크에만 있던 clestra_app 파일(utils, patches, public/, templates)을 버전관리에 넣었다; 이 커밋 전에는 fresh clone에서 hook 콜백·패치 모듈 import 실패로 bench migrate가 실패했다 [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-07-05 커밋 `1e7c4726`이 bench update(v15.33→v15.110) 뒤의 upstream 앱 트리 스냅샷을 저장소에 반영했다(업데이트 실행일은 커밋 기록에 없음); "upstream 본체 무수정 정책"을 유지한다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-05 2026-02-12자 clestra_app 백업 스냅샷 폴더를 저장소에서 제거했다(`ca6adc61`) [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-05 apps/wiki는 독립 git 저장소라 bench 루트 저장소에서 ignore 처리했다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-08-09 `f9eea9bd` 누적 작업 일괄 커밋: finished_items 계층(indent_level) 리팩터와 데이터 패치의 롤백 기준점으로 남긴 스냅샷이며, oc_forms/([[one-clestra]] 역분석 산출물)를 .gitignore로 제외했다 [source: repo-git-log-part1 | as-of: 2026-08-09]
- 2026-08-09부터 bench 루트 저장소 커밋 다수가 별도 apps/clestra_app 저장소의 커밋(예: eaf73a4, 730254d)을 "(bench 루트 반영)"으로 옮겨 싣는 형태다 [source: repo-git-log-part1 | as-of: 2026-08-09]
- 2026-08-27 `18d537e2` 다른 세션이 clestra_sales_order.py를 덮어써 앞선 커밋(392a34c1)의 함수가 지워져 있던 것이 발견돼 복구했다 — 여러 세션이 같은 파일을 동시에 고치는 운영에서 생긴 회귀 사례 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-09-09 `95c12d01` patches.txt에 다른 세션의 미커밋 줄이 있어 파일 전체를 커밋하지 않고 HEAD 내용에 자기 줄만 더해 커밋했다; 같은 시기 스키마만 먼저 커밋하는 관례("HEAD stale 방지")가 반복된다(예 7a51f24a, d482d84f) [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-15 `8c43f763` Desk에서 DocType을 저장할 때 developer mode가 내보낸 JSON(Point Value, Cost Code, VP Matrix Import, Home 워크스페이스)을 DB 현재 상태와 맞춰 뒤늦게 커밋했다 [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2026-09-16 `100d491e` 직전 커밋(bb8dab8f)이 템플릿 리터럴 안 HTML 주석의 백틱으로 JS 문법 오류를 냈다 — node --check가 잡았지만 셸 체인에 ;를 써 커밋이 진행됐고 CSO 리스트 대시보드가 통째로 안 그려질 수 있었다 [source: repo-git-log-part1 | as-of: 2026-09-16]
- 2026-09-17 `82be551e`·`bbb28265` Home 워크스페이스에 Sales Order 업데이트 공지 블록이 생기고 문구는 [[doctype-whats-new]] 데이터에서 회사별 언어로 읽는다 [source: repo-git-log-part1 | as-of: 2026-09-17]
- 69508a2f 교훈: UI에서 DocType 모듈을 바꾸면 개발자 모드가 새 폴더에 빈 기본 컨트롤러를 만들어 재시작 시 기능이 빈 코드로 바뀔 수 있다 [source: repo-git-log-part2 | as-of: 2026-10-01]
- b722f83e: Manufacturing 워크스페이스 Master Data 섹션 끝(Product Color 다음)에 Item BOM Alias 바로가기 추가; 규칙 — after_migrate의 `apply_workspace_overrides`가 fixture로 DB를 덮어쓰므로 워크스페이스 변경은 fixture(fixtures/workspaces/manufacturing.json)와 모듈 JSON을 함께 갱신해야 한다 [source: repo-git-log-part2 | as-of: 2026-10-15]
- f2d2e384: 태블릿에서 그리드 행 체크박스 탭 영역을 칸(.row-check, 64x54) 전체로 넓혔다 — 체크박스 input은 14x14라 세로 ±12px만 벗어나면 반응하지 않았다(1024x1366 터치 실측), 전역 스크립트 grid_touch_check_v2.js [source: repo-git-log-part2 | as-of: 2026-11-05]
- ddb2d102: 사용자 회사 country 기준 한/영 문구 분기 `clestra.t(en, ko)`(public/js/clestra_kr_text_v1.js)가 도입됐다 [source: repo-git-log-part2 | as-of: 2026-11-05]
- 740e51f0: v2가 칸 안 버튼(SO Add Sub Item ⊕, PBM 펼치기, Packing QR Pallet QR)까지 체크박스 토글로 바꾼 회귀(SO-1W0-11298-000-002-21074-00 "서브 아이템 추가 불가")를 빈 곳 탭만 가로채게 고쳤다; 에셋 max-age가 1년이라 파일명을 v3로 바꾼다 [source: repo-git-log-part2 | as-of: 2026-11-06]
- 운영 관례: 정적 JS 에셋은 max-age 1년 캐시라 바꿀 때 파일명 버전(_v2, _v3)을 올린다(브레드크럼·그리드 터치 스크립트 사례) [source: repo-git-log-part2 | as-of: 2026-11-06]
- 507b0474: [[doctype-m365-account-request]] doctype과 IT Admin 워크스페이스·IT Admin 역할 추가(System Manager도 접근) [source: repo-git-log-part2 | as-of: 2026-11-19]
- eb6945e1/f00aebec: Home·eClestra Wiki 워크스페이스에 [[doctype-feedback]] 바로가기(Home은 SO Update Notice 아래 한 줄 col 12) — DB 저장 후 export_workspace로 fixture를 갱신(after_migrate 재적용 때 사라지지 않게)하고, developer_mode가 다시 쓴 erpnext home.json은 되돌렸다: Home의 정본은 fixture [source: repo-git-log-part2 | as-of: 2026-11-19]
- 61cbf488: [[raven]] 채팅 앱(v2.8.11)을 설치했다 — apps.txt 등록, apps/raven은 별도 clone이라 gitignore [source: repo-git-log-part2 | as-of: 2026-11-23]
- 21e9ded9: 화상회의 진입점 /meet — [[jitsi-meet]] 시범 서버용 JWT 발급 [source: repo-git-log-part2 | as-of: 2026-11-23]
- 8f277706: /apps 앱 선택 타일을 eClestra 로고·이름으로 바꿨다 — ERPNext 코어 수정이라 erpnext 업데이트 시 재적용해야 한다 [source: repo-git-log-part2 | as-of: 2026-11-26]
- b2c0c2cf: 블루그레이 테마를 전체 사용자에게 적용(clestra_theme_v2.css) — 상단바 #33414e, 표 머리글 #465767(자식 표, CSO Zone 목록, Computation·Codes Sum·Hardwares·PCS·DR HTML 표, 목록, 리포트 머리글), 라이트 화면만, 제외: CSO Unclassified 노란 머리글, Item QR pbm-table, 견적 cqs-table [source: repo-git-log-part2 | as-of: 2026-11-30]
- 5bcb09e9: User의 회사·다중 회사 값은 System Manager만 바꿀 수 있다 — 사용자가 자기 User 문서에서 회사를 바꿔 다른 회사 권한(SO Scan 열람 포함)을 얻을 수 있었다; validate에서 저장 전 값과 비교해 막고, 다른 값만 바꾼 저장과 새 사용자 생성은 통과 [source: repo-git-log-part2 | as-of: 2026-12-01]
- 5f810791: 2026-12-02 Administrator가 사이드바 순서를 바꿔 저장한 워크스페이스 35개를 파일(sequence_id)로 남기고, 같은 저장으로 드러난 운영 화면 상태(Home Feedback 바로가기·SO Update Notice, Projects의 Project Photos, One Clestra·CRM 워크스페이스 파일 첫 내보내기 등)도 함께 커밋 [source: repo-git-log-part2 | as-of: 2026-12-07]
- daf37198: SO Scan 바로가기를 Selling·One Clestra 워크스페이스에; Selling fixture도 DB와 맞춤(Fabrication Schedule·Work Schedule Gantt·사이드바 순서) — migrate 때 되돌아가지 않게 [source: repo-git-log-part2 | as-of: 2026-12-07]
- cca48c0c: /apps 앱 선택 타일 로고를 새 eClestra 로고(FreshMint SVG)로 — 코어 수정이라 erpnext 업데이트 시 재적용 [source: repo-git-log-part2 | as-of: 2026-12-09]
- e1cee106: 태블릿에서 체크박스 칸 탭이 Sortable 행 끌기로 먹혀 선택이 안 되던 문제(Taicang 태블릿 Packing QR Pallets) — 8px 넘게 움직여야 끌기로 보게 함(fallbackTolerance), 전역 스크립트 v3 → v4 [source: repo-git-log-part2 | as-of: 2026-12-10]
