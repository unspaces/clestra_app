---
name: doctype-user
description: Frappe User. eClestra 사용자 계정; `company` 값이 화면 언어·접근 제한 등 여러 Clestra 기능의 기준이 된다
aliases: ["User", "사용자", "User.company", "사용자 계정"]
metadata:
  type: doctype
---
## company 필드의 쓰임
- [[doctype-formula-library]] 화면 문구와 [[formula-builder]] 툴팁은 `User.company`가 "Clestra Korea"이면 한글, 아니면 영어로 나온다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 한국 사용자도 대부분 User 언어 설정이 en-US라서, 한·영 구분은 언어가 아니라 회사로 한다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- [[doctype-so-scan]] 열람 제한(Clestra Korea 직원만)도 사용자 회사 값을 기준으로 2026-12-01 적용되었다(Sales Order 세션) [source: session-formula-library-part2 | as-of: 2026-12-01]
## 변경 제한
- 2026-12-01 [[seyong]] 지시로 User의 회사·다중 회사 값을 System Manager만 바꿀 수 있게 막았다(Sales Order 세션 배포, 웹+워커 재시작) [source: session-formula-library-part2 | as-of: 2026-12-01]
