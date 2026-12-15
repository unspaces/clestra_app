---
name: doctype-clestra-sales-order-drawing-preview
description: Clestra Sales Order Drawing Preview. CSO 첨부 도면의 PNG 미리보기 변환 기록 행
aliases: ["Clestra Sales Order Drawing Preview"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Sales Order Drawing Preview`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 5개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: source_file:Data, preview_png:Data, converted_at:Datetime, error_log:Small Text [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `status` 값: Converted / Cached / Failed [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-clestra-sales-order]](`drawing_previews`) [source: repo-doctypes | as-of: 2026-12-14]
