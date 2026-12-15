---
name: doctype-so-archive-index
description: SO Archive Index. CSO 일련번호(Serial No) 레지스트리이자 SO 리스트(아카이브) 색인 DocType — serial 배정·해제와 정합성 점검, SO 리스트 화면의 열·수기 입력 칸을 담는다
aliases: ["SO Archive Index", "SOS", "SO 리스트", "SO 번호 대장", "serial 레지스트리", "so_archive_index"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `SO Archive Index`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다; 플래그 track_changes, title_field `serial_no`, 이 자료에는 autoname이 없음 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Sales Manager, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 43개; 필수 `year`(2018~2030); `status` 값: Available / Assigned / Missing [source: repo-doctypes | as-of: 2026-12-14]
- `source` 값: Clestra SO / Clestra SO (Test) / Legacy (One Clestra) / Legacy (Serial List); `factory` 값: Gumi / Taicang / Pune / France [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-clestra-sales-order]]: `sales_order`; [[doctype-one-clestra-so]]: `one_clestra`; [[doctype-project]]: `project`; [[doctype-company]]: `company`; [[doctype-currency]]: `local_currency` [source: repo-doctypes | as-of: 2026-12-14]
- Table MultiSelect `product_type` → [[doctype-product-type-multiselect]](Link 대상 Product Name), 필터 사본 `product_type_filter` [source: repo-doctypes | as-of: 2026-12-14]
- 번호 필드: serial_prefix, chronological_no, serial_no, rev_no, job_id, mpr, contract_no, sub_no; 옛 SO 값: item("Products"), qty, principle_color, ch, dc_percent, unit, origin_amount, dc_amount, ttl_lm, actual_lm, door_type, door_pcs [source: repo-doctypes | as-of: 2026-12-14]
- 날짜 필드: so_issue_date, ship_request_date, ship_date, factory_receipt_date, factory_ship_date, on_site_date, approved_on; 기타 exworks_by, person_in_charge, created_by(Data), remarks [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-clestra-sales-order]]의 `serial_slot`("Serial Slot")이 SO Archive Index를 Link로 참조한다 [source: repo-doctypes | as-of: 2026-12-14]

## Serial 배정 규칙 (hooks.py, 2026-12-14 main 5e52238b 기준)
- CSO `before_insert` `assign_serial_to_sales_order`가 회사(발행국)+공장 기준 다음 가용 Serial No를 지정하고(Revision은 원 주문 serial 재사용), `after_insert` `bind_serial_to_sales_order`가 레지스트리 행에 SO 스냅샷과 바인딩(고유성 강제)을 남기며, `on_trash` `release_serial_on_trash`가 다른 revision이 없으면 serial을 Available로 풀고 있으면 최신 revision으로 다시 지정한다([[code-project-number]]) [source: repo-hooks | as-of: 2026-12-14]
- [[doctype-clestra-sales-order]] `on_update`와 `on_update_after_submit`의 `codification.refresh_serial_snapshot`이 SO Archive Index(SO 리스트) 열 — 첫 Zone, Computation 합계, Door, 승인일 — 을 갱신한다 [source: repo-hooks | as-of: 2026-12-14]
- scheduler `daily`의 `codification.notify_serial_integrity`가 CSO ↔ Serial No 정합성을 스캔한다 — 32099·22041 사례가 모두 몇 주 뒤 사용자 제보로 발견됐기 때문이다 [source: repo-hooks | as-of: 2026-12-14]

## SO 리스트 화면
- 72677e88: SO Archive Index 리스트에 SO 리스트 열 20개를 만들었다 — serial_no / revision_no / job_id / project_name / Product Type(첫 Zone) / TTL LM / Actual LM(수기, 소수 2) / Color(첫 Zone) / CH(첫 Zone 첫 값) / D/C / Amount(Computation Sales 합계) / D/C Amount(Computation Discount 합계) / local_currency / Remarks(수기) / Door Type(Door 행 `Item.door_open_type`) / Door PCS(Door 행 Qty 합) / on_site_date / Approved(승인일) / created_by [source: repo-git-log-part2 | as-of: 2026-09-22]
- 72677e88: 리스트는 가로 스크롤, 왼쪽 4열(serial_no~project_name) 고정, 접고 펴기, 셀 편집을 지원한다(codification.py, hooks.py 변경 포함) [source: repo-git-log-part2 | as-of: 2026-09-22]
- 0b638831: Serial 열 폭 150px — 레거시 serial 형식 "SORyyyymm-nnnn"이 체크박스 옆에서 잘리던 문제 [source: repo-git-log-part2 | as-of: 2026-09-22]
- fd754250: 리스트 고정(sticky) 열 사이 8px 간격을 margin에서 padding으로 바꿔 가로 스크롤 때 뒤 헤더 글자가 비치던 문제를 고쳤다 [source: repo-git-log-part2 | as-of: 2026-09-22]

## 변경 이력
- 2026-07-05 `66a0755f` 커밋에서 SO Archive Index가 [[doctype-clestra-commercial-invoice]], [[doctype-exchange-rate-hedge]]와 함께 신규 doctype으로 들어갔다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-20 Clestra Shanghai → Clestra China([[clestra-china]]) 회사명 변경 때 SO Archive 데이터는 Frappe rename이 자동 갱신했다 [source: repo-git-log-part1 | as-of: 2026-07-20]
- 2026-08-26 serial 레지스트리 정비: SO-1W0-21058-000-001-22041-00을 22045로 재채번하며 레지스트리 2026-22041 → 2026-22045(serial_no/chronological_no)로 옮겼고, 정합성 일일 스캔이 CSO↔레지스트리·CSO↔[[one-clestra]] 충돌을 본다([[doctype-clestra-sales-order]]) [source: repo-git-log-part1 | as-of: 2026-08-26]
- 2026-08-27 `df4b4edf`·`e7cb23f1` 슬롯을 풀 때(CSO 삭제 release_serial_on_trash, 재예약 _release_serial_row) sales_order/status/rev_no뿐 아니라 job_id/sub_no/project 스냅샷도 비운다 — 이전엔 목록에서 배정된 것처럼 보였다(라이브 8행, 예 2026-01202); 레거시 One Clestra 행은 값이 OC 원본에서 온 것이라 보존; origin_amount는 Currency라 NULL 대신 0 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2d7aa0cd: serial 없는 레거시 One Clestra SO 55건을 status Missing으로 했다(Assigned→Missing, serial_no 값은 유지 — 비우면 validate `_build_serial_no`가 새 serial을 클레임); 리스트 Serial 칸은 비워 보인다 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 2d7aa0cd 배경: 그 55건은 Oracle SO_HDR 자체에 SERIAL_NO가 없어(54 빈값, 1 'J2001') 동기화가 so_no(SORyyyymm-nnnn)를 serial_no 자리에 넣어 뒀다(문서 이름 유일성 때문) [source: repo-git-log-part2 | as-of: 2026-09-22]
- 2d7aa0cd 판단: so_no 꼬리로 serial을 만들 수 없다 — serial 있는 9,283건 중 "prefix+꼬리" 규칙이 맞는 건 17건(0.2%)뿐이고 만들면 10건이 다른 SO serial과 겹친다 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 0a77901a: [[doctype-project]] Job ID 변경 시 CSO `rename_for_job_id`가 SO Archive Index도 따라가게 한다 [source: repo-git-log-part2 | as-of: 2026-09-23]
- Project의 MPR·계약번호를 바꿔 Draft CSO 이름이 바뀔 때 `refresh_serial_snapshot`이 SO Archive Index(SO 번호 대장) 행의 mpr/contract_no를 고치지 않아, `_rename_children`이 sales_order가 대상인 행에 직접 set_value한다(2026-12-03 수정; 그 전에는 개정본이 새 일련번호를 받을 위험이 있었음) [source: session-project | as-of: 2026-12-03]
