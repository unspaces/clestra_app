---
name: session-clea
description: Claude Code 작업 세션 "Clea". 이 영역의 작업 기록
aliases: ["Clea 세션", "Clea"]
metadata:
  type: workstream
---
## AI Image Generation 담당 (session-photo-part2 기준)
- 2026-12-07 05:55 [[seyong]]이 "이 건은 Clea 세션에서 진행할게요"라고 해서 [[doctype-ai-image-generation]] 담당을 Photo 세션에게서 넘겨받았다(보드 105번 주제도 Clea 카드로 이동) [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-07~12-08 AI Image 문서 유형 reload-doc과 웹 HUP를 여러 번 사전 통보하고 진행했다(migrate·워커 재시작 없음) [source: session-photo-part2 | as-of: 2026-12-08]
- 화면 옵션 이름을 Photo의 v4 사진 라벨에 맞췄고, Photo 세션의 사진 1,000장 분석 두 번을 받아 세용님 결정대로 옵션을 추가했다 [source: session-photo-part2 | as-of: 2026-12-08]
- 2026-12-09 세용님 요청으로 Marketing 워크스페이스에 Project Photo를 자동으로 고르는 SNS 게시물 도구(`marketing_post`)를 만들기 전에 Photo 세션에 계획을 알렸다 [source: session-photo-part2 | as-of: 2026-12-09]
- 2026-12-08 Feedback DocType에 issue type 옵션을 추가하고 Clea bot 코드를 바꿨다 [source: session-photo-part2 | as-of: 2026-12-08]
- `public/js/marketing_breadcrumbs.js`는 `frappe.breadcrumbs.set_workspace`를 감싸 doctype별 워크스페이스 맵(`frappe.breadcrumbs.clestra_workspace`)을 쓰게 한다; 다른 doctype도 include해 재사용한다 [source: session-photo-part2 | as-of: 2026-12-11]
## Marketing Post 인계
- 2026-12-15 세용님 요청으로 Marketing Post(SNS) 담당(DocType Marketing Post·Marketing Post Slide·Social Media Campaign·Marketing Settings·Instagram Settings, rajdhani 폰트, Marketing 워크스페이스)을 [[session-marketing]]에 넘겼고, `clestra_bot/marketing.py`와 Clestra Bot Pending Action은 계속 맡는다. [source: session-marketing | as-of: 2026-12-15]
- 인계 때 넘긴 미결 사항: 함께 다시 만든 게시물들의 막대 색이 같아지는 문제, MKT-2026-0003에서 회의실 예약 패널 사진이 주인공이 된 문제, 게시물 첫 문장이 비슷한 문제, Chris LAI에게 약속한 "HK 프로젝트는 고객명 없이 업종+도시만" 미구현. [source: session-marketing | as-of: 2026-12-15]
