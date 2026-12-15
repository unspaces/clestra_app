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

## 워크스페이스·권한 변경 (eClestra Main, 2026-12-14)
- M365 계정 신청 화면은 2026-12-14 전까지 IT Admin 워크스페이스에만 있었다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14 [[seyong]] 요청으로 HR 워크스페이스(/app/hr)에는 "Your Shortcuts" 아래 M365 Account Request 바로가기(목록) 하나만 남겼다 [source: session-eclestra-main | as-of: 2026-12-14]
- 옛 HR 화면 전체(설정 안내 onboarding, Hiring vs Attrition Count 차트, 바로가기 7개(Employee, Leave Application, HR Dashboard 등), 링크 37개·카드 8개)는 숨긴 워크스페이스 HR Archive(/app/hr-archive, public=1, is_hidden=1, 모듈 없음, DB에만 있음)로 옮겼다 [source: session-eclestra-main | as-of: 2026-12-14]
- 처음에는 바로가기 줄만 숨겨 첫 화면이 똑같아 보였고, 사용자의 "shortcuts"는 화면 전체를 뜻한다는 교훈으로 전체를 옮겼다 [source: session-eclestra-main | as-of: 2026-12-14]
- 사이드바의 HR 하위 워크스페이스(Leaves, Recruitment 등)는 별도 워크스페이스라 그대로 두었고 숨길지는 결정 대기였다 [source: session-eclestra-main | as-of: 2026-12-14]
- HR 워크스페이스 저장은 developer mode에서 hrms 코어 파일 `apps/hrms/hrms/hr/workspace/hr/hr.json`으로 내보내져 2026-12-14 기준 미커밋이었다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14 Role Profile "Accounts + HR Manager"(HR Manager, HR User, Accounts Manager, Accounts User, Employee)에 IT Admin 역할을 더해, 그 프로필의 유일한 사용자(HR·회계 담당자 1명)가 M365 신청 보기·수정·작성·제출을 할 수 있게 했다(그 결과 IT Admin 워크스페이스도 보임) [source: session-eclestra-main | as-of: 2026-12-14]
- 규칙: Role Profile이 지정된 사용자는 User 저장 때마다 역할이 프로필 내용으로 다시 맞춰지므로, 계정에 역할을 직접 넣으면 사라진다; 프로필에 역할을 넣고 `rp.update_all_users()`를 부른다 [source: session-eclestra-main | as-of: 2026-12-14]
- 신청 메일 서명 (eClestra Main 보고): 2026-12-14 첫 신청 M365-00001(Gyeore LEE, Administrative Unit Asia, Microsoft 365 Business Standard, Location·Usage Location Korea)은 신청자(Hyun Ju JUNG) 이름 서명으로 나갔고 이미 발송돼 바꿀 수 없었다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14 08:56 [[seyong]] 요청으로 누가 제출하든 마지막 서명이 "Best regards, Seyong EOM"이 되게 했고(`m365_account_request.py`의 SIGNATURE 상수와 서명 줄), 잠시 발신자도 새 Email Account "Seyong EOM"(같은 SES, SES 인증 도메인 주소)으로 바꿨다(~2026-12-14 09:02까지) [source: session-eclestra-main | as-of: 2026-12-14]
- 별도 발신 계정이 필요했던 이유: 기존 Clea 계정은 발신자 이름을 항상 "Clea"로 바꾸는 설정이다; 그 발신 주소는 받은편지함이 없는 발신 전용이라 Ocineo 회신은 신청자에게 간다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14 09:02부터 발신자는 다시 Clea이고, 서명은 누가 제출해도 "Best regards, Seyong EOM", 받는 사람(Ocineo)·신청자 CC·회신 주소(신청자)는 그대로다; 실제 발송 없이 메일만 만들어 확인했고 코드 변경은 미커밋이다 [source: session-eclestra-main | as-of: 2026-12-14]
- 처음 쓰는 발신 주소는 Clestra나 Ocineo 쪽에서 격리될 수 있다(예전 clea 주소 첫 테스트 메일도 Clestra 쪽에서 격리된 적 있음) [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14 eClestra Main이 M365 계정 신청 메일 발신자를 사용자 주소로 바꿨다가(`m365_account_request.py` 2줄), 같은 날 사용자 요청으로 발신자를 Clea로 되돌리고 서명만 "Seyong EOM"으로 두었으며 Email Account "Seyong EOM"을 지웠다(다른 설정·알림·코드에서 쓰이지 않음, 그 주소로 보낸 메일 0건 확인) [source: session-project | as-of: 2026-12-14]

## 변경 이력 (repo-git-log-part2)
- 507b0474: 신규 — 요청 유형 New Account, Delete / Suspend Account(즉시 삭제, 날짜까지 자동응답 후 삭제, 또는 정지), Change Plan / License [source: repo-git-log-part2 | as-of: 2026-11-19]
- 507b0474: 제출하면 IT 담당 메일 주소로 메일을 보내고 요청자를 CC·Reply-To로 넣는다; 문구는 [[ocineo]]의 샘플 요청 메일을 따른다; IT Admin 역할·워크스페이스 신설 [source: repo-git-log-part2 | as-of: 2026-11-19]
