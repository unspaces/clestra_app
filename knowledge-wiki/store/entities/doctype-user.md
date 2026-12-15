---
name: doctype-user
description: Frappe User. eClestra 사용자 계정(Frappe 표준 DocType); `User.company` 값이 화면 언어(한/영)·회사 User Permission·SO Scan 열람 제한 등 여러 Clestra 기능의 기준이 된다
aliases: ["User", "사용자", "User.company", "사용자 계정"]
metadata:
  type: doctype
---
## 정의와 참조 (repo 기준)
- User는 [[frappe-erpnext]] 표준 DocType이라 clestra_app custom DocType 목록에는 정의가 없고, custom DocType 24개의 Link 필드 43개가 User를 가리킨다 [source: repo-doctypes | as-of: 2026-12-14]
- User Link가 여러 개인 DocType: [[doctype-clestra-sales-order]] 6개(created_by, project_manager, sales_person, submitted_by, approved_by, reviewed_by), [[doctype-pcs-budget]] 5개(prepared_by, checked_by, reviewed_by, approved_by, administration_by), [[doctype-project-billing-master]]·[[doctype-billing-master-preview]] 각 3개(created_by, so_prepared_by, pm), [[doctype-design-request]] 3개(created_by, project_manager, sales_person), [[doctype-m365-account-request]] 2개(auto_reply_contact, requested_by), [[doctype-service-request]] 2개(received_by, assigned_to), [[doctype-site-check]] 2개(inspector, action_by), [[doctype-work-schedule]] 2개(sales, pm) [source: repo-doctypes | as-of: 2026-12-14]
- User Link가 1개인 DocType: [[doctype-ai-image-result]](generated_by), [[doctype-department-member]](user), [[doctype-feedback]](raised_by), [[doctype-marketing-post]](approved_by), [[doctype-marketing-user]](user), [[doctype-operation-report-team-writer]](user), [[doctype-point-value]](created_by), [[doctype-glass-blind-purchase-order]](ordered_by), [[doctype-opportunities]](sales_rep), [[doctype-item-qr]](generated_by), [[doctype-label-print-job]](requested_by), [[doctype-packing-package]](loaded_by), [[doctype-exchange-rate-hedge]](created_by), [[doctype-one-clestra-signature]](user), [[doctype-inspection]](inspector) [source: repo-doctypes | as-of: 2026-12-14]

## company 필드의 쓰임
- [[doctype-formula-library]] 화면 문구와 [[formula-builder]] 툴팁은 `User.company`가 "Clestra Korea"이면 한글, 아니면 영어로 나온다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 한국 사용자도 대부분 User 언어 설정이 en-US라서, 한·영 구분은 언어가 아니라 회사로 한다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- `boot_session`(`utils/boot.py`)이 `User.company` → Company.country로 `frappe.boot.clestra_is_korea`를 정하고, `clestra.t(en, ko)`(`clestra_kr_text_v1.js`)가 이 값으로 한글/영어 문구를 고른다 [source: session-pbm | as-of: 2026-12-09]
- 2026-12-09 기준 활성 사용자 중 회사 국가가 한국인 곳은 [[clestra-korea]](30명)뿐이다 [source: session-pbm | as-of: 2026-12-09]
- [[doctype-so-scan]] 열람 제한(Clestra Korea 직원만)도 사용자 회사 값을 기준으로 2026-12-01 적용되었다(Sales Order 세션) [source: session-formula-library-part2 | as-of: 2026-12-01]

## 변경 제한
- 2026-12-01 [[seyong]] 지시로 User의 회사·다중 회사 값을 System Manager만 바꿀 수 있게 막았다(Sales Order 세션 배포, 웹+워커 재시작) [source: session-formula-library-part2 | as-of: 2026-12-01]

## hooks.py 연결 (repo, 2026-12-14)
- `validate` → `clestra_app.utils.user_permissions.block_company_change` [source: repo-hooks | as-of: 2026-12-14]
- `after_insert`·`on_update` → `user_permissions.sync_user_company_permission`: 사용자 본인 회사 격리 — `User.company` 기준으로 User Permission을 자동 등록한다 [source: repo-hooks | as-of: 2026-12-14]
- 옛 회사의 User Permission 행은 다중 회사 사용자를 보호하려고 자동 삭제하지 않는다 [source: repo-hooks | as-of: 2026-12-14]
- 기존 사용자 일괄 등록은 패치 `bulk_register_user_company_permissions`로 했고, 다중 회사 필드는 패치 `add_user_multi_company_field`로 추가됐다 [source: repo-hooks | as-of: 2026-12-14]

## 변경 이력 (repo-git-log-part1)
- 2026-05-13 Frappe user DocType을 upstream으로 복원하고 User Custom Field(full_name 계열 등)는 `add_frappe_core_custom_fields` 패치로 옮겼다 [source: repo-git-log-part1 | as-of: 2026-05-13]
- 2026-07-20 User에 `custom_multi_company` 체크 필드를 추가했다(patches/add_user_multi_company_field.py): 다중 회사 사용자를 회사 User Permission 자동 sync에서 제외해 충돌을 막는다 [source: repo-git-log-part1 | as-of: 2026-07-20]
- 2026-08-24 기준 활성 사용자 83명 전원 언어가 en-US/en이었다(한국 사용자 28명 포함); 회사 분포(한국 외): Taicang 4, China 17, HK 12, KK 9, SG 7, India 4 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-28 CSO 리스트의 Design Request Dashboard는 User.company로 요청을 거른다(당시 활성 사용자 전원이 company 보유) [source: repo-git-log-part1 | as-of: 2026-08-28]
- 2026-09-15 이 사이트에는 Company 기준 User Permission이 116건 있어 다른 회사 Design Request와 그 첨부(File 권한은 부모 문서 권한을 따름)를 볼 수 없었고, 그래서 Approved DR을 everyone 읽기 공유하게 했다([[doctype-design-request]]) [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2026-09-17 기준 사용자 언어 설정은 85명 중 81명이 en-US/en이었다(Frappe 번역이 어색해 영어로 맞춰 둔 상태) — Home 공지 언어를 Company로 고르는 근거([[doctype-whats-new]]) [source: repo-git-log-part1 | as-of: 2026-09-17]
