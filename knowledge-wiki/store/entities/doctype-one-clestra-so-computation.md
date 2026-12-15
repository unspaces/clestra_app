---
name: doctype-one-clestra-so-computation
description: One Clestra SO Computation. One Clestra에서 이관한 SO의 원가 계산 행(시스템·공장·원가·마진·판매가)
aliases: ["One Clestra SO Computation"]
metadata:
  type: doctype
---
## DocType 정의
- `One Clestra SO Computation`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 18개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: job_id:Data, cont_no:Data, sub_no:Data, so_no:Data, system:Data, hw_id:Data, plant:Data, cost:Currency, margin:Currency, sales_cost:Currency, crt_tmk:Data, crt_user:Data, upd_tmk:Data, upd_user:Data, std_flag:Data, mock_up_flag:Data, new_so_no:Data, oc_migrated_at:Datetime [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-one-clestra-so]](`computation`) [source: repo-doctypes | as-of: 2026-12-14]
