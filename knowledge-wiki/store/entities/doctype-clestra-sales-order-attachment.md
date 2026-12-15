---
name: doctype-clestra-sales-order-attachment
description: Clestra Sales Order Attachment. CSO·Design Request의 인쇄 첨부 파일 행(분류·설명·인쇄 여부)
aliases: ["Clestra Sales Order Attachment"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Sales Order Attachment`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 4개; 필수(*): `attachment` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: attachment:Attach, description:Small Text, is_print:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `file_category` 값: Floor Plan / Elevation / Detail / Contract / Other [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-clestra-sales-order]](`print_attachments`), [[doctype-design-request]](`print_attachments`) [source: repo-doctypes | as-of: 2026-12-14]
- 2026-11-26 [[session-eclestra-main]]이 이 자식 표에 `file_category` 필드를 추가했다(JSON 4 = DB 4) [source: session-formula-library-part1 | as-of: 2026-11-26] [source: session-design-request | as-of: 2026-12-02]
- 첨부 PDF의 인쇄 변환·캐시는 [[print-attachments]]에서 다룬다 [source: repo-git-log-part2 | as-of: 2026-09-21]
