---
name: doctype-m365-account-request
description: M365 Account Request. Microsoft 365 계정 생성·삭제/정지·플랜/라이선스 변경 요청서(제출형)
aliases: ["M365 Account Request", "M365"]
metadata:
  type: doctype
---
## DocType 정의
- `M365 Account Request`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 제출형(is_submittable), 변경 이력 기록(track_changes) [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `M365-.#####` [source: repo-doctypes | as-of: 2026-12-14]
- title_field: `title` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: IT Admin, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 27개; 필수(*): `request_type`, `email` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-m365-account-request]]: `amended_from` ("Amended From") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-user]]: `auto_reply_contact` ("Contact Person"), `requested_by` ("Requested By") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `m365_plan`: Microsoft 365 Business Basic/Microsoft 365 Business Standard/No License (Email Only); `location`: Korea/China/Hong Kong/Singapore/Japan/India; `usage_location`: Korea/China/Hong Kong/Singapore/Japan/India [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `reason`: Resignation/Long-term Leave/Other; `current_plan`: Microsoft 365 Business Basic/Microsoft 365 Business Standard/No License (Email Only); `new_plan`: Microsoft 365 Business Basic/Microsoft 365 Business Standard/No License (Email Only) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: title:Data, email:Data, account_name:Data, first_name:Data, last_name:Data, display_name:Data, administrative_unit:Data, reason_detail:Data, last_working_day:Date, auto_reply_until:Date, auto_reply_contact_name:Data, auto_reply_message:Small Text, license_name:Data, notes:Small Text, requested_by_name:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- DocType 설명: 제출(submit)하면 요청이 외부 업체 Ocineo에게 이메일로 가고 요청자가 CC로 들어간다 [source: repo-doctypes | as-of: 2026-12-14]
- 요청 종류(`request_type`): New Account / Delete / Suspend Account / Change Plan / License [source: repo-doctypes | as-of: 2026-12-14]
- M365 플랜 선택지: Microsoft 365 Business Basic / Microsoft 365 Business Standard / No License (Email Only) [source: repo-doctypes | as-of: 2026-12-14]
- Location·Usage Location 선택지: Korea / China / Hong Kong / Singapore / Japan / India [source: repo-doctypes | as-of: 2026-12-14]
- 삭제·정지 사유: Resignation / Long-term Leave / Other; 조치(`account_action`): Delete Immediately / Auto-Reply Until Date, Then Delete / Suspend (Block Sign-in) [source: repo-doctypes | as-of: 2026-12-14]
- 플랜 변경(`change_type`): Upgrade Plan / Downgrade Plan / Add License [source: repo-doctypes | as-of: 2026-12-14]
