---
name: doctype-one-clestra-so
description: One Clestra SO. 레거시 One Clestra에서 이관한 Sales Order 원본 보관본(머리글 + Zone·품목·BOQ·원가·하드웨어·코드 합계·결재 표); 복사·새로 만들기가 막혀 있다
aliases: ["One Clestra SO", "OC SO", "One Clestra Sales Order"]
metadata:
  type: doctype
---
## DocType 정의
- `One Clestra SO`는 One Clestra 모듈(폴더 `one_clestra`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 변경 이력 기록(track_changes) [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:so_no` [source: repo-doctypes | as-of: 2026-12-14]
- title_field: `project_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Sales Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]

## 필드
- 필드 44개; 필수(*): `so_no` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-currency]]: `currency_fac` ("Currency FAC"), `currency_div` ("Currency DIV") [source: repo-doctypes | as-of: 2026-12-14]
- Table `zones` ("Zones") → [[doctype-one-clestra-so-zone]] (자식 표 필드 39개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `items_main` ("Items Main") → [[doctype-one-clestra-so-item-main]] (자식 표 필드 54개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `items_sub` ("Items Sub") → [[doctype-one-clestra-so-item-sub]] (자식 표 필드 37개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `boq` ("BOQ") → [[doctype-one-clestra-so-boq]] (자식 표 필드 55개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `computation` ("Computation") → [[doctype-one-clestra-so-computation]] (자식 표 필드 18개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `hardware` ("Hardware") → [[doctype-one-clestra-so-hw]] (자식 표 필드 84개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `codes_sum` ("Codes Sum") → [[doctype-one-clestra-so-codes-sum]] (자식 표 필드 12개) [source: repo-doctypes | as-of: 2026-12-14]
- Table `approvals` ("Approvals") → [[doctype-one-clestra-so-approval]] (자식 표 필드 9개) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: so_no:Data, project_name:Data, local_project_no:Data, city:Data, mpr_code:Data, job_id:Data, contract_no:Data, sub_no:Data, serial_no:Data, revision_no:Data, salesman:Data, pm:Data, factory:Data, w_scope:Data, shipping_incoterms:Data, expected_exwork:Date, expected_onsite:Date, client_info:Small Text, site_info:Small Text, attachment:Small Text, vp:Data, ex_rate:Float, fab_cost:Currency, discount_cost:Currency, plus_values:Currency [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: transport_cost:Currency, sub_cost:Currency, g_total:Currency, system:Data, mplus_total_lm:Float, mplus_total_m2:Float, note:Text Editor, oc_migrated_at:Datetime [source: repo-doctypes | as-of: 2026-12-14]

## 구조와 쓰임
- 이름은 One Clestra SO 번호(`so_no`)다; MPR·Job ID·Contract·Sub·Serial·Revision 번호와 영업·PM·공장·인코텀즈·예상 출고/현장 도착일을 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- One Clestra SO 번호 형식은 `SOR<YYYYMM>-<NNNN>`이다 [source: session-one-clestra | as-of: 2026-12-01]
- 원가 칸: Fabrication Cost (AA10), Discount Cost, Plus Values Cost (AA11), Transport Cost (AB10), Sub Cost (Group D), G-Total Cost; Mplus 총 LM·M2 [source: repo-doctypes | as-of: 2026-12-14]
- `oc_migrated_at`에 이관 시각을 기록한다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 참조하는 커스텀 DocType(5곳): [[doctype-clestra-commercial-invoice]](`one_clestra_so`), [[doctype-so-archive-index]](`one_clestra`), [[doctype-oc-hardware-spec]](`latest_so`), [[doctype-oc-hardware-spec-so]](`one_clestra_so`), [[doctype-so-scan]](`one_clestra_so`) [source: repo-doctypes | as-of: 2026-12-14]

## 원래 화면 (One Clestra SO 화면 캡처)
- 이관 원천인 [[one-clestra]] SO 화면의 탭·필드·원가 그룹·팝업은 [[artifact-one-clestra-sales-order]]에 있다(2026-07-30 화면) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 원래 화면 REPORT 탭의 원가 칸 이름: 1.Fabrication Cost (AA10), 할인(%), 3. Plus Values Cost (AA11), 4. Transport Cost (AB10), 5. Sub Cost (Group D), G-Total Cost (2+3+4+5) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]
- 원래 화면 COMPUTATION 탭은 H/W Code 30행이다: Group A 3(AA10, AA11, AA60), B 1(AB10), C 6(AC20, AC32, AC44–AC47), D 20(AD01–AD10 각 _D/_G) [source: artifact-one-clestra-sales-order | as-of: 2026-07-31]

## 사용 규칙 (session-one-clestra)
- 사용자 결정: One Clestra SO는 복사할 수 없어야 한다. [source: session-one-clestra | as-of: 2026-12-01]
- 목록은 회사별로 나뉘어 보인다(예: 중국 법인 직원은 중국 주문만); HK 전용 사용자와 Korea 전용 사용자의 보이는 범위가 [[doctype-oc-hardware-spec]] 검증 기준이 됐다. [source: session-one-clestra | as-of: 2026-12-07]
- 이 DocType은 [[role-kc-auditor]]의 읽기·인쇄·보고서 대상이다. [source: session-one-clestra | as-of: 2026-12-03]
- 사이드바 'One Clestra' 워크스페이스에 One Clestra SO 바로가기가 있다(12-02 저장, 12-07 SO Scan 바로가기 추가). [source: session-one-clestra | as-of: 2026-12-07]

## 변경 이력 (repo-git-log-part2)
- 3bf009de: One Clestra SO는 원본 보관본이라 복사·새로 만들기를 막는다 — Hide Copy(allow_copy)·User Cannot Create(in_create)로 메뉴 제거, before_insert에서 API·Data Import 경로도 차단; 멈춰 있는 Oracle 동기화(daily_oracle_sync)만 `flags.from_oracle`로 통과 [source: repo-git-log-part2 | as-of: 2026-11-27]
- a124185b: One Clestra SO Connections에 [[doctype-so-scan]]이 보인다 [source: repo-git-log-part2 | as-of: 2026-11-27]

## 문제·미결
- One Clestra SO 화면에서 연결된 SO Scan을 누를 때 "Unknown column" 오류가 난 적이 있었고, 원인은 멈춘 reload-doc이라 안전 순서로 고쳤다. [source: session-one-clestra | as-of: 2026-12-01]
- One Clestra에서 삭제된 SOR202607-0070·SOR202608-0029·SOR202608-0030이 eClestra에 남아 있다(제외 권장, 사용자 결정 대기). [source: session-one-clestra | as-of: 2026-12-01]
