---
name: doctype-department-member
description: Department Member. 부서 구성원(이름·직함·책임자 여부·근무지·상태·eClestra 사용자·기간) 자식 표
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
