---
name: doctype-team-report-number
description: Team Report Number. Team Monthly Report의 수치 셀 행(구역·행·열·값·단위)
aliases: ["Team Report Number"]
metadata:
  type: doctype
---
## DocType 정의
- `Team Report Number`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 12개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: section:Data, row_no:Int, row_label:Data, col_label:Data, col_no:Int, value:Float, text:Data, is_percent:Check, period:Data, unit:Data, is_calc:Check, has_value:Check [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-team-monthly-report]](`numbers`) [source: repo-doctypes | as-of: 2026-12-14]
