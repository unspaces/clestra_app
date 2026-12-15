---
name: doctype-project-billing-master-attachment
description: Project Billing Master Attachment. PBM(및 BMP)의 첨부 파일 행(설명·인쇄 여부)
aliases: ["Project Billing Master Attachment"]
metadata:
  type: doctype
---
## DocType 정의
- `Project Billing Master Attachment`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 3개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: attachment:Attach, description:Small Text, is_print:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-billing-master-preview]](`sales_order_attachments`), [[doctype-billing-master-preview]](`print_attachments`), [[doctype-project-billing-master]](`sales_order_attachments`), [[doctype-project-billing-master]](`print_attachments`) [source: repo-doctypes | as-of: 2026-12-14]
## 변경 이력 (repo-git-log-part1)
- 2026-09-10 `1c78bff3` is_print(Check)와 인쇄 제외 로직은 이미 있었지만 sales_order_attachments 그리드 컬럼(in_list_view)이 꺼져 있어 켰다(첫 행을 해제하면 PBM 인쇄 4페이지 → 3페이지) [source: repo-git-log-part1 | as-of: 2026-09-10]
- 2026-09-10 `9afbd894` is_print 기본값을 1→0으로 바꿨다(print_attachments 신규 행은 사용자가 필요한 것만 체크); sales_order_attachments는 SO 로더가 CSO 값이 없으면 1을 명시하고 수동 추가 행은 add 트리거로 1 [source: repo-git-log-part1 | as-of: 2026-09-10]
