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
