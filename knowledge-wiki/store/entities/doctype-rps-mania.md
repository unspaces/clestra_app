---
name: doctype-rps-mania
description: RPS Mania. 사람·구분(Coffee/Churros)·날짜·비용을 적는 업무 외 기록용 DocType
aliases: ["RPS Mania", "rps_mania"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `RPS Mania`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 없음, 이름 규칙 `RPSMANIA-.category.-.name1.-.##.`(구분·이름·2자리 순번), 이 자료에는 title_field가 없음 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 4개: name1:Select("Name", 직원 이름 4개 중 선택), category:Select("Category": Coffee / Churros), date:Date, cost:Currency; 필수 필드와 Link·Table 필드는 없다 [source: repo-doctypes | as-of: 2026-12-14]
- 업무 DocType이 아닌 사내 놀이(커피·츄러스 비용) 기록으로 보이며, [[clestra-app]]의 모듈 목록에서도 업무 외 DocType으로 분류돼 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 관련: [[doctype-rps]] [source: repo-doctypes | as-of: 2026-12-14]
