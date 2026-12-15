---
name: doctype-marketing-settings
description: Marketing Settings. AI 소셜 게시물(Marketing Post)의 전략·승인·게시 시각·보고 설정 Single DocType; Marketing Post와 Clea 마케팅 코드가 이 값을 읽는다
aliases: ["Marketing Settings", "marketing_settings"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Marketing Settings`는 Clestra App 모듈(폴더 `clestra_app`)의 Single(issingle) 커스텀 DocType이고 권한 역할은 Marketing Manager, System Manager다 [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: AI가 작성하는 소셜 게시물을 위한 전략 문구와 웹사이트 링크 [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 10개: strategy:Text, default_link:Data, banner_template:Attach Image, text_color:Color("Banner Text Colour"), approval_mode, approvers, publish_timing, posting_time:Time, report_frequency, report_recipients [source: repo-doctypes | as-of: 2026-12-14]
- `approval_mode` 값: Manual / Automatic; `publish_timing` 값: At the posting time / Right after approval; `report_frequency` 값: Monthly / Weekly / None [source: repo-doctypes | as-of: 2026-12-14]
- Table MultiSelect `approvers` ("Approvers")와 `report_recipients` ("Report Recipients") → [[doctype-marketing-user]] (자식 표 필드 1개: user → [[doctype-user]]) [source: repo-doctypes | as-of: 2026-12-14]
- 이 repo head 정의 10개 필드에는 Instagram 칸이 없어(별도 Single [[doctype-instagram-settings]]에 있음) 2026-12-10 분리와 맞지만, 운영 기록의 Photos(사진 연도 제한·자동 보정)·Caption(본문 길이·이모지)·Bar Colours 설정 칸도 없다 — 그 칸들은 2026-12-15 시점 커밋되지 않은 `marketing_settings.json` 변경(아래 운영 절)에 있는 것으로 보인다 [source: repo-doctypes | as-of: 2026-12-14]

## 쓰임과 항목
- [[doctype-marketing-post]]의 `_settings` 함수가 이 설정을 읽으며 [[clea]]의 `clestra_bot/marketing.py`도 이를 호출한다. [source: session-marketing | as-of: 2026-12-15]
- 전략, 승인, 게시 시각, 월간 보고, 사진 기간, 캡션 길이를 설정한다; 게시 시각은 18:00이다. [source: session-clea | as-of: 2026-12-11]

## 변경 이력
- 2026-12-10 Marketing Settings의 Instagram 칸 3개를 빼고 별도 Single DocType [[doctype-instagram-settings]]로 옮겼다. [source: session-account | as-of: 2026-12-10]

## 운영 상태
- 2026-12-15 [[session-clea]]에서 [[session-marketing]]으로 담당이 넘어갔다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-15 시점 `marketing_settings.json` 변경이 커밋되지 않은 채 운영에 반영돼 있었다. [source: session-marketing | as-of: 2026-12-15]
