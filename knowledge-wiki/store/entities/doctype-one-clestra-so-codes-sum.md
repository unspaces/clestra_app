---
name: doctype-one-clestra-so-codes-sum
description: One Clestra SO Codes Sum. One Clestra SO의 코드별 합계 행(코드·문구·회계 ID·수량·LM·M2·포인트·가격)
aliases: ["One Clestra SO Codes Sum"]
metadata:
  type: doctype
---
## DocType 정의
- `One Clestra SO Codes Sum`는 One Clestra 모듈(폴더 `one_clestra`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 12개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: code:Data, wording:Small Text, accounting_id:Data, height:Float, width:Float, qty:Float, lm:Float, m2:Float, pts_unit:Currency, total_pts:Currency, price_unit:Currency, total_price:Currency [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-one-clestra-so]](`codes_sum`) [source: repo-doctypes | as-of: 2026-12-14]
