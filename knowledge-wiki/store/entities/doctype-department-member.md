---
name: doctype-department-member
description: Department Member. 부서 구성원(이름·직함·책임자 여부·근무지·상태·eClestra 사용자·기간) 자식 표로, Department의 Members 칸에 들어가 eClestra 조직도(/app/org-chart)의 상자 구성원과 인원수가 된다
aliases: ["Department Member"]
metadata:
  type: doctype
---
## DocType 정의
- `Department Member`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 8개; 필수(*): `member_name` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-user]]: `user` ("eClestra User") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: member_name:Data, title:Data, is_head:Check, location:Data, from_date:Date, to_date:Date [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `status` 값: Active / TBH / TBR / Concurrent [source: repo-doctypes | as-of: 2026-12-14]
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
- 표준 Department에 패치 `add_department_org_chart_fields`로 넣은 Members 칸이 이 자식 표를 써서 [[org-chart]] 상자 구성원을 담는다(커밋 394bbf00) [source: repo-git-log-part2 | as-of: 2026-11-26]
- 사람이 바뀌면 To 날짜를 넣고 새 줄을 더해 이전 기록을 남기며, 상태 Concurrent(겸직)는 12b6a1bc에서 더해졌다 [source: repo-git-log-part2 | as-of: 2026-11-26]
- 조직도 인원수는 Active + TBR만 세고 Concurrent는 세지 않는다 [source: session-eclestra-main | as-of: 2026-12-14]
