---
name: doctype-social-media-campaign
description: Social Media Campaign(SNS 캠페인). 방향·테마·주기·종류별 게시물 수를 정하면 Clea가 Marketing Post 묶음을 차례로 만드는 마케팅 캠페인 DocType(2026-12-10 신규)
aliases: ["Social Media Campaign", "social_media_campaign", "캠페인", "MKC"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Social Media Campaign`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `MKC-.YYYY.-.###`, title_field `campaign_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Marketing Manager, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: 소셜 미디어 게시물 요청으로 방향, 주제, 게시물 수와 Clea([[clea]])가 만드는 주기를 정한다 [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 11개; 필수(*): `campaign_name`, `start_date` [source: repo-doctypes | as-of: 2026-12-14]
- `frequency` 값: Once / Weekly / Monthly; `status` 값: Active / Paused / Ended [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: end_date:Date, showcase_posts:Int("Project Showcase Posts"), insight_posts:Int("Insight Posts"), last_run:Datetime("Last Set Made"), theme:Data("Theme / Concept"), direction:Text("Campaign Direction"), posts_html:HTML [source: repo-doctypes | as-of: 2026-12-14]
- 이 repo head 정의의 게시물 수 칸은 showcase_posts·insight_posts 둘뿐이고 2026-12-10 3차 변경의 Product Focus Posts·Carousel 설정 칸은 없다 — 그 변경은 운영에만 반영되고 2026-12-15 시점 커밋되지 않았다(아래 상태 절) [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-marketing-post]]의 `campaign`이 이 DocType을 Link로 참조한다 [source: repo-doctypes | as-of: 2026-12-14]

## 사용법 (Clea 세션, 2026-12-11)
- 방향·주제·빈도와 종류별 게시물 수를 정하면 게시물이 묶음(set) 단위로 만들어진다. [source: session-clea | as-of: 2026-12-11]
- Clea에 "매주 프로젝트 2개, 인사이트 1개 캠페인 만들고 첫 묶음 바로 만들어 줘"처럼 요청하면 Create Campaign 카드가 생기고, Confirm 시 캠페인을 만들고(`run_method("validate")` 검증) 원하면 첫 묶음도 `generate_posts()`로 만든다. 카드 문구 예: "Create the Social Media Campaign "X" (Weekly, from …). Each set: …, about $… ." [source: session-clea | as-of: 2026-12-11]
- [[clea]] 채팅의 캠페인 카드는 `clestra_bot/marketing.py`가 처리한다. [source: session-marketing | as-of: 2026-12-15]

## hooks.py 스케줄러 (2026-12-14 main 5e52238b 기준)
- scheduler_events cron `"0 9 * * *"`(매일 09:00)에 `social_media_campaign.run_campaigns`가 등록돼 캠페인의 다음 게시물 묶음을 만든다 [source: repo-hooks | as-of: 2026-12-14]
- 같은 09:00 줄에 MBR([[doctype-monthly-business-review]]) `send_reminders`와 [[doctype-marketing-post]] `send_scheduled_report`가 함께 있다 [source: repo-hooks | as-of: 2026-12-14]

## 변경 이력
- b71fca07: Social Media Campaign 신규 — 캠페인 방향·테마, 주기(Once/Weekly/Monthly), 묶음당 실제 사진·AI 이미지 게시물 수; Generate Posts 또는 매일 09:00 스케줄러가 한 묶음을 차례로 생성(앨범 중복 방지), Claude 프롬프트에 캠페인 방향 반영 [source: repo-git-log-part2 | as-of: 2026-12-10]
- b71fca07 Marketing Settings([[doctype-marketing-settings]]): 배너 템플릿 PNG + 글자 색, 승인 수동/자동 + 승인권자(빈칸 = Marketing Manager 전원, 알림 벨·메일), 게시 시각(다음 18:00 등 / 승인 즉시), 리포트(매월 1일·매주 월요일; 좋아요·댓글·도달·조회수) [source: repo-git-log-part2 | as-of: 2026-12-10]
- 2026-12-10 Clea 세션이 새 DocType Social Media Campaign·Marketing User([[doctype-marketing-user]])와 새 Role Marketing Manager(Custom DocPerm 6개 doctype), Scheduled Job Type 3개와 hooks.py scheduler_events의 marketing 3줄을 웹에 반영했다(사전 통보). [source: session-account | as-of: 2026-12-10]
- 2026-12-10 Social Media Campaign에 Infographic 유형이 추가됐다. [source: session-account | as-of: 2026-12-10]

## 상태
- 2026-12-15 [[session-clea]]에서 [[session-marketing]]으로 담당이 넘어갔다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-15 시점 `social_media_campaign/`(js·json·py) 변경이 커밋되지 않은 채 운영에 반영돼 있었다. [source: session-marketing | as-of: 2026-12-15]
