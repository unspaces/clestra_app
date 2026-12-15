---
name: doctype-clestra-selling-settings
description: Clestra Selling Settings. 판매 모듈 설정(Single)으로, 유일한 값은 CSO 아카이브 기준일(cso_archive_cutoff_date)이다
aliases: ["Clestra Selling Settings"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Selling Settings`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: Single(설정 1건, issingle) [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: cso_archive_cutoff_date:Date [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 유일한 필드는 `cso_archive_cutoff_date`("CSO Archive Cutoff Date")다 [source: repo-doctypes | as-of: 2026-12-14]
