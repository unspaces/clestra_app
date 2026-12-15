---
name: doctype-social-media-campaign
description: Social Media Campaign. SNS 마케팅 캠페인 DocType(Marketing Post 묶음)
aliases: ["Social Media Campaign", "social_media_campaign", "캠페인"]
metadata:
  type: doctype
---
## 상태
- 2026-12-15 [[session-clea]]에서 [[session-marketing]]으로 담당이 넘어갔다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-15 시점 `social_media_campaign/`(js·json·py) 변경이 커밋되지 않은 채 운영에 반영돼 있었다. [source: session-marketing | as-of: 2026-12-15]
- [[clea]] 채팅의 캠페인 카드는 `clestra_bot/marketing.py`가 처리한다. [source: session-marketing | as-of: 2026-12-15]

## 사용법 (Clea 세션, 2026-12-11)
- 방향·주제·빈도와 종류별 게시물 수를 정하면 게시물이 묶음(set) 단위로 만들어진다. [source: session-clea | as-of: 2026-12-11]
- Clea에 "매주 프로젝트 2개, 인사이트 1개 캠페인 만들고 첫 묶음 바로 만들어 줘"처럼 요청하면 Create Campaign 카드가 생기고, Confirm 시 캠페인을 만들고(`run_method("validate")` 검증) 원하면 첫 묶음도 `generate_posts()`로 만든다. 카드 문구 예: "Create the Social Media Campaign "X" (Weekly, from …). Each set: …, about $… ." [source: session-clea | as-of: 2026-12-11]
- 2026-12-10 Clea 세션이 새 DocType Social Media Campaign·Marketing User와 새 Role Marketing Manager(Custom DocPerm 6개 doctype), Scheduled Job Type 3개와 hooks.py scheduler_events의 marketing 3줄을 웹에 반영했다(사전 통보). [source: session-account | as-of: 2026-12-10]
- 2026-12-10 Social Media Campaign에 Infographic 유형이 추가됐다. [source: session-account | as-of: 2026-12-10]
