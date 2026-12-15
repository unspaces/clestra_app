---
name: doctype-product-color
description: Product Color. 색상 코드 마스터(문서 이름 = Color Code); 커스텀 Link 필드 56개가 참조하고, 없는 색은 저장 때 자동 생성되며 조건부 색 규칙을 둘 수 있다
aliases: ["Product Color", "Color Code", "컬러 코드", "product_color"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Product Color`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 이름 규칙 `field:color`(Color Code 값이 이름) [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 9개: color(필수 "Color Code"), company → [[doctype-company]], is_active, is_conditional, formula(Code), conditional_color_rule(Table), color_name → [[doctype-color]], billing_color → [[doctype-color]]("PVC Block Color (Gumi)"), color_screw(Select "Screw Color (Gumi)": SUS / Black) [source: repo-doctypes | as-of: 2026-12-14]
- Table `conditional_color_rule` → [[doctype-conditional-color-rules]] (자식 표 5개 필드: field_name(Door Frame / Leaf Item Code / Sub Contract / Door Option), condition(= / Not Equal / In / Not In), value → [[doctype-item]], result_color → Product Color, is_else) [source: repo-doctypes | as-of: 2026-12-14]

## 참조 (repo 기준)
- 커스텀 DocType의 Link 필드 56개가 Product Color를 가리킨다(Selection Library 61, Item 58 다음으로 많음) [source: repo-doctypes | as-of: 2026-12-14]
- 주요 참조처: [[doctype-sales-order-finished-items]]·[[doctype-design-request-finished-items]]·[[doctype-design-request-product]]·[[doctype-sales-order-finished-items-new]]·[[doctype-sales-order-zone]]의 부위별 색(CL/CH·Transom·Base·Frame·Panel·Leaf·Junction·Lip Seal), [[doctype-project-billing-master-item]]·[[doctype-project-billing-master-sub-item]]·[[doctype-panel-cover]]의 color, [[doctype-door-hardware-spec-child]]·[[doctype-door-summary]]의 color, [[doctype-product-color-multiselect]] [source: repo-doctypes | as-of: 2026-12-14]
- 2026-03-09 작업 보고서 기준 시스템 전체에서 55개 이상의 Link 필드가 Product Color를 참조한다(Sales Order Finished Items 9, Sales Order Zone 8, Design Request Product 12, Final Product 9, Project Billing Master Item 3, BOM/BOM Creator/BOM Creator Item/BOM Item 각 1~2, Item·Panel Cover·Door Summary·Door Hardware Spec Child·Sub Assembly·Conditional Color Rules·Product Color Multiselect 각 1). [source: repo-docs | as-of: 2026-03-09]

## 이름 규칙과 자동 생성 (작업 보고서 2026-03-09)
- Product Color는 `autoname: field:color`라 `color` 값이 문서 name(기본키)이 된다. [source: repo-docs | as-of: 2026-03-09]
- color 필드가 Data 타입이던 때 저장된 문서가 Link 타입 전환 뒤 유효성 오류를 낼 수 있어, 없는 색을 저장 시 자동 생성한다. [source: repo-docs | as-of: 2026-03-09]
- 원래 `auto_create_product_colors`는 doc_events `before_validate` 훅이었으나, Frappe의 `_validate_links()`가 `before_validate`보다 먼저 돌아 Link 오류를 막지 못했다(~2026-03-09까지). [source: repo-docs | as-of: 2026-03-09]
- 2026-03-09부터 `product_color.py`가 `Document._validate_links`를 monkey-patch해(`_patched_validate_links`) 원본 Link 검사 전에 부모·자식 표의 누락 Product Color를 만든다(`_ensure_product_colors`, `_create_missing_product_colors_for_doc`). [source: repo-docs | as-of: 2026-03-09]
- monkey-patch 로드를 보장하려고 `clestra_app/__init__.py`에서 product_color 모듈을 import하고, hooks.py의 before_validate 훅은 지워 `doc_events = {}`가 됐었다(2026-03-09 시점; 2026-12-14에는 doc_events에 다른 DocType 항목들이 있다 — 아래 hooks.py 절). [source: repo-docs | as-of: 2026-03-09]
- `is_active` 필드에 `in_standard_filter`를 더해 리스트에서 거를 수 있게 했다. [source: repo-docs | as-of: 2026-03-09]
- 2026-03-09 일괄 검증: 기존 Product Color 문서 275개, Link 필드에 저장된 값 중 누락된 color 0개라 추가 생성이 필요 없었다. [source: repo-docs | as-of: 2026-03-09]

## hooks.py 기준 자동 생성 위치 (2026-12-14 main 5e52238b)
- 2026-12-14 hooks.py의 doc_events 앞 주석: Product Color 자동 생성은 `product_color.py` 모듈의 monkey-patch로 `_validate_links` 이전에 실행되며, doc_events `before_validate`는 `_validate_links` 이후에 돌아 Link 유효성 오류를 막지 못했기 때문이다 [source: repo-hooks | as-of: 2026-12-14]
- 2026-12-14 hooks.py doc_events 목록에서 Product Color 항목은 이 자료에는 없음; doc_events 자체는 Communication·Comment·Item·Project 등 11개 DocType 항목으로 채워져 있다(2026-03-09 시점의 `doc_events = {}`는 그 뒤 바뀌었다) [source: repo-hooks | as-of: 2026-12-14]

## 조건부 Product Color (Item 역전 계획)
- is_conditional=1인 Product Color는 규칙에서 수식을 만든다(`generate_formula_from_rules`); 2026-08-13 시점 15건이며 Item 역전([[artifact-item-reversal-plan]]) D2 단계에서 재저장하기로 했다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 조건부 색 규칙은 `get_value('Item', row.value, 'item_code')`로 Item 코드를 읽어 prefixed 리터럴에 저절로 맞춰진다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 변경 이력 (repo-git-log-part2)
- a0ffe30e: `billing_color` 라벨 'Billing Color' → 'PVC Block Color (Gumi)', `color_screw` 추가(Select 'Screw Color (Gumi)', 옵션 SUS / Black) [source: repo-git-log-part2 | as-of: 2026-10-22]
- db8b10aa: `company`(Link, in_standard_filter, ignore_user_permissions=1) 추가 — 색상은 회사 간 공유라 User Permission(Company, 84명 apply_to_all)으로 가려지지 않게(Taicang PBM이 쓰는 색상 39개 중 36개가 타 회사 작성); 새 문서는 User.company 자동 입력, 기존 333건은 작성자 회사로 일괄 입력(KR 288·CN 26·TC 10·SG 6·KK 3) [source: repo-git-log-part2 | as-of: 2026-10-22]

## 운영 데이터: SO에서 쓰인 컬러 코드 (Clestra Korea 발주 집계, 2026-12-08)
- 2020~2026 [[clestra-korea]] 발주에서 가장 많은 프로젝트에 쓰인 컬러 1~5위: TR-K(Black), 7099(Black), 9104(White), 9906(Silver), C9104(마스터에 없음). 상세 순위는 metrics/session-sales-order [source: session-sales-order | as-of: 2026-12-08]
- 프로젝트 수가 아니라 물량 기준이면 순서가 달라진다: K5025(Grey)는 프로젝트 13개뿐이지만 제품 행 4,915행으로 가장 많다 [source: session-sales-order | as-of: 2026-12-08]
- 색이 미확정일 때 SO 행 color에 "TBC"를 넣는 운용이 있다 [source: session-sales-order | as-of: 2026-12-03]

## 문제·미결 (데이터 품질)
- C가 앞에 붙은 코드(C9104, C9123, C9906, C7100, C7099)는 Product Color 마스터에 없고, C의 의미는 확인되지 않았다(생산 공장이 같은 구미([[gumi-factory]])라 공장 구분은 아님) [source: session-sales-order | as-of: 2026-12-08]
- 컬러 72775는 마스터에서 색 이름이 빈칸이다 [source: session-sales-order | as-of: 2026-12-08]
- 같은 컬러의 표기 변형이 SO에 섞여 있다: TR-K·TRK, J-5018·J5018, R-9016·R9016, 9123(A)·9123A(대소문자·하이픈·공백·괄호 차이) [source: session-sales-order | as-of: 2026-12-08]
