---
name: doctype-billing-master-preview
description: Billing Master Preview(BMP). CSO 승인 때 백그라운드로 자동 생성되어 PDF와 함께 메일로 나가는 Project Billing Master 읽기 전용 미리보기. 2026-12-03 중복 생성 버그(승인 1번에 BMP 최대 6개)를 고쳤다
aliases: ["Billing Master Preview", "BMP", "billing_master_preview", "BMP - Generated (PDF)", "예비 정산"]
metadata:
  type: doctype
---
## 개요·동작
- [[doctype-clestra-sales-order]](CSO)가 승인되면 BMP가 자동으로 만들어지고 PDF를 붙인 메일이 나간다; 담당은 [[session-pbm]]이다 [source: session-eclestra-main | as-of: 2026-12-03]
- DocType 설명: Clestra Sales Order가 승인될 때 자동으로 만들어지는 예비 billing 미리보기이며 읽기 전용 스냅숏이고, 공식 기록은 [[doctype-project-billing-master]]다 [source: repo-doctypes | as-of: 2026-12-14]
- BMP 이름 예: BMP-HK-26-360 [source: session-eclestra-main | as-of: 2026-12-03]

## DocType 정의 (repo 기준)
- `Billing Master Preview`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `BMP-.company_abbr.-.YY.-.###` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Manufacturing Manager, Manufacturing User, PBM Approver, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 53개로 PBM과 같은 구성이며(PBM의 amended_from·cancel_reason·pbm_title·project_display_name 없음), 생성 상태 필드 `preview_status`(Generating / Generated / Failed), `generated_on`, `generation_error`가 더 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 필수(*): `company` → [[doctype-company]], `created_by` → [[doctype-user]]; Link → [[doctype-clestra-sales-order]]: `sales_order`; [[doctype-project]]: `project`; [[doctype-project-group]]: `project_group`; [[doctype-warehouse]]: `sub_assembly_warehouse`, `set_warehouse`; [[doctype-city]]: `city`; [[doctype-country]]: `country`("Site Location"); [[doctype-user]]: `so_prepared_by`, `pm` [source: repo-doctypes | as-of: 2026-12-14]
- 자식 표: `po_items` → [[doctype-project-billing-master-item]]; `panel_cover`·`door_cover`·`detail_bom_items`·`sub_items` → [[doctype-project-billing-master-sub-item]]; `prod_summary` → [[doctype-product-cover]]; `sales_order_attachments`·`print_attachments` → [[doctype-project-billing-master-attachment]]; `annotation_overrides` → [[doctype-pbm-annotation-override]] [source: repo-doctypes | as-of: 2026-12-14]

## 생성 경로 (PBM 세션)
- 코드: `apps/clestra_app/clestra_app/clestra_manufacturing/doctype/billing_master_preview/billing_master_preview.py`; BMP 클래스는 ProjectBillingMaster를 상속한다([[doctype-project-billing-master]]) [source: session-pbm | as-of: 2026-12-14]
- hooks.py CSO `on_change` 첫 훅 `billing_master_preview.on_cso_workflow_change`가 CSO Approved 진입 시 예비 정산(BMP)을 백그라운드로 자동 생성한다 [source: repo-hooks | as-of: 2026-12-14]
- 생성 작업은 `generate_preview(sales_order)`로 long 큐 RQ 작업이며, `set_user(CLEA)`, `flags.skip_missing_bom = True` 후 `get_sub_assembly_items()`와 `generate_billing()`을 돈다([[bom-explosion]], [[clea]]) [source: session-pbm | as-of: 2026-12-14]
- RQ 작업은 작업마다 새로 fork된 프로세스에서 돌아, 코드 변경은 gunicorn HUP만으로 BMP 자동 생성에도 바로 적용된다(워커 재시작 불필요) [source: session-pbm | as-of: 2026-12-14]
- 같은 SO의 이전 BMP는 새로 만들 때 지운다; 삭제 때 `revert_series_if_last`가 이름 번호를 되돌려 BMP 이름이 반복될 수 있다 [source: session-pbm | as-of: 2026-12-03]
- 알림 "BMP - Generated (PDF)": `preview_status`의 Value Change, 조건 Gumi 창고([[gumi-factory]]), 참조(cc) 수신자 1명, `attach_print=1` [source: session-pbm | as-of: 2026-12-03]
- 인쇄 양식 "Billing Master Preview"는 DB에만 있고, 2026-12-03 FB-00356 때 SIZE 칸에 Open Width/Open Height 분기가 들어갔다 [source: session-pbm | as-of: 2026-12-03]

## 2026-12-03 중복 생성 버그와 수정 (커밋 03e77778, 14:37 KST 배포)
- 최근 30일 메일 실패 109건 중 104건이 BMP 중복 생성 때문이었다: 예를 들어 12-03 12:07 CSO 1건 승인에 3초 동안 BMP 6개가 생기고 4개가 바로 지워졌다 [source: session-eclestra-main | as-of: 2026-12-03]
- 예시: SO-3K0-02133-025-044-01304-00 승인(12-03 12:07) 하나로 3초 동안 BMP-KR-26-284~289 6개가 생겼고, 284·285는 같은 ms에 생겼으며 284~287은 1~2초 안에 지워졌다 [source: session-pbm | as-of: 2026-12-03]
- 지워진 BMP의 메일은 PDF를 붙일 문서가 없어 실패했고, 남은 2개는 둘 다 발송되어 같은 메일이 두 번 갔으며, 지난주 승인 건마다 같은 SO에 BMP가 2~4개씩 남았다 [source: session-eclestra-main | as-of: 2026-12-03]
- 원인은 생성 작업이 한 번 승인에 여러 번 겹쳐 실행되는 버그로 진단됐고, 2026-12-03 세용님([[seyong]]) 지시로 PBM 세션에 넘겨(승인 한 번에 BMP 한 번만 생성, 남은 중복 정리, 실패 메일 104건 삭제 여부 확인) PBM 세션이 고쳤다 [source: session-eclestra-main | as-of: 2026-12-03]
- 원인이 된 Frappe 동작: `doc.db_set`이 같은 객체에서 `run_method("on_change")`를 부르고 `_doc_before_save`가 남아 있음; `frappe.enqueue(deduplicate=True, enqueue_after_commit=True)`는 호출 시점에 중복을 보고 커밋 뒤에 넣어 한 요청 안의 여러 호출을 막지 못함; 같은 RQ job id를 여러 번 넣으면 여러 번 돈다 [source: session-pbm | as-of: 2026-12-03]
- 수정: `on_cso_workflow_change`에서 `prev Approved` 검사 뒤 `doc.flags.bmp_preview_queued`가 있으면 바로 return하고 없으면 세운다 [source: session-pbm | as-of: 2026-12-03]
- 수정: `generate_preview`의 `@frappe.whitelist()`를 없앴다(웹에서 부르는 곳이 없고, whitelist + `set_user(CLEA)` 조합이 웹 요청에서 권한 상승이 될 수 있었음) [source: session-pbm | as-of: 2026-12-03]
- 수정: 같은 SO의 옛 BMP 삭제를 helper `_drop_old()`로 옮겨 rollback 뒤 실패 기록을 넣기 전에도 다시 부른다 [source: session-pbm | as-of: 2026-12-03]
- 사용자 승인(AskUserQuestion)으로 배포, 중복 BMP 596개 삭제, 승인된 SO 19건 BMP 다시 만들기, 오류 메일 104건 삭제를 했다; Email Queue 삭제는 Frappe 규칙상 Administrator만 가능해 그 부분만 Administrator로 했다 [source: session-pbm | as-of: 2026-12-03]
- 수정 후 SO 818건 = BMP 818건으로 중복이 없고, 배포 뒤 첫 실제 승인(SO-7K0-01944-005-011-01305-00)은 BMP-KR-26-290 1개와 메일 1통을 만들었다 [source: session-pbm | as-of: 2026-12-03]
- 나머지 실패 5건은 승인 메일이 나가기 전에 CSO가 취소되어 PDF를 붙이지 못한 경우로, 보내지 않는 것이 맞아 손보지 않았다 [source: session-eclestra-main | as-of: 2026-12-03]
- 14:39~14:40 사이(hooks.py 빈 파일 사고 33초 동안) BMP 메일 11통이 PDF 렌더(`get_print_image` 미정의 — hooks.py가 비었던 때)에 실패해 Email Queue 자동 재시도 1회를 썼고, 12-03 BMP 메일 21통은 결국 모두 발송됐다 [source: session-pbm | as-of: 2026-12-03] [source: session-eclestra-main | as-of: 2026-12-03]

## BMP 메일과 PBM이 있는 SO
- 사용자 요청 "BMP 메일 20통 발송할 내역 중 이미 PBM이 생성된 건은 제외해줄래요?"에 대해 8통 중 7통은 확인 사이에 이미 발송돼 BMP-HK-26-359(PBM-KR-26-155가 있는 SO) 1통만 뺐다 [source: session-pbm | as-of: 2026-12-03]
- PBM이 이미 있는 SO는 BMP 메일을 보내지 않도록 알림 조건을 바꾸자는 제안은 보드 100번으로 [[seyong]] 결정 대기다; 새로 승인되는 SO는 보통 PBM이 없어 주로 개정본 재승인 때 해당된다 [source: session-pbm | as-of: 2026-12-14]
- 12-03 이후 2026-12-14까지 PBM이 있는 SO로 간 BMP 메일은 없었다(12-14에는 KR-298, KR-299, HK-381, HK-382 4통) [source: session-pbm | as-of: 2026-12-14]
- FB-00363 이후 `equal_leaf_w=1`인 BMP 12건은 다시 만들면 메일이 또 나가서 그대로 두었다 [source: session-pbm | as-of: 2026-12-14]

## 변경 이력
- 2026-08-11 billing_master_preview.py가 트리 연결선 공용 모듈 커밋에 포함됐다 [source: repo-git-log-part1 | as-of: 2026-08-11]
- 2026-08-24 BMP에 set_warehouse(read-only, CSO에서 복사)를 추가하고 자동 생성 때 세팅하며, 알림 'BMP - Generated (PDF)' 조건에 `doc.set_warehouse == 'All Warehouses - GUMI'`를 넣어 Gumi 창고 SO로 한정했다(기존 174건 백필) [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-24 clch_type/base_type이 PARENT_FIELDS에 들어가 생긴 Unknown column 1054로 BMP 자동 생성이 실패했던 SO(…01192-00 → BMP-KR-26-020)를 수정 후 다시 만들었다 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 03e77778: CSO 승인 한 번에 BMP를 한 번만 만든다 — 승인 저장 뒤 같은 문서의 db_set(승인자·승인일·환율)이 on_change를 다시 불러 생성 job이 최대 6번 예약됐다(요청당 1번, doc.flags) [source: repo-git-log-part2 | as-of: 2026-12-03]
- 03e77778: 생성 job은 Clea 사용자로 실행 — 승인자 권한으로 돌면 BOM 읽기 권한이 없어 PermissionError(56개 SO); 실패 때 rollback이 기존 프리뷰 삭제도 되돌려 실패본이 쌓이던 문제 수정, `generate_preview`는 job 전용이라 whitelist 제거 [source: repo-git-log-part2 | as-of: 2026-12-03]
- 6836b9d3: Billing Master Preview(DB 전용 서식)에도 SIZE 칸 open_width/open_height 분기 적용(FB-00356) [source: repo-git-log-part2 | as-of: 2026-12-03]
