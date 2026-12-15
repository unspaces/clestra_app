---
name: doctype-one-clestra-signature
description: One Clestra Signature. One Clestra에서 옮긴 직원 서명 이미지(직원 코드·이름·사용자)
aliases: ["One Clestra Signature"]
metadata:
  type: doctype
---
## DocType 정의
- `One Clestra Signature`는 One Clestra 모듈(폴더 `one_clestra`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 변경 이력 기록(track_changes) [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:ehr_cd` [source: repo-doctypes | as-of: 2026-12-14]
- title_field: `ehr_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: All, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 7개; 필수(*): `ehr_cd` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-user]]: `user` ("User") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: ehr_cd:Data, ehr_name:Data, ehr_name_kr:Data, signature:Attach Image, source_file_name:Data, oc_migrated_at:Datetime [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이름은 직원 코드(`ehr_cd`)이고 서명 이미지와 원본 파일 이름, 이관 시각을 둔다 [source: repo-doctypes | as-of: 2026-12-14]
