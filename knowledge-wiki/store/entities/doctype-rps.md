---
name: doctype-rps
description: RPS. 직원 이름별로 '패한 날'과 결과를 적는 업무 외 기록용 DocType
aliases: ["RPS", "rps"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `RPS`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 없음, 이 자료에는 autoname·title_field가 없음 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 3개: lose_date:Date("패한 날"), person:Select("이름", 직원 이름 6개 중 선택), result:Data("결과"); 필수 필드와 Link·Table 필드는 없다 [source: repo-doctypes | as-of: 2026-12-14]
- 업무 DocType이 아닌 사내 놀이 기록으로 보이며, [[clestra-app]]의 모듈 목록에서도 업무 외 DocType으로 분류돼 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 관련: [[doctype-rps-mania]] [source: repo-doctypes | as-of: 2026-12-14]
