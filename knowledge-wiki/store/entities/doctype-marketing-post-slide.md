---
name: doctype-marketing-post-slide
description: Marketing Post Slide. Marketing Post의 슬라이드(캐러셀) 행 DocType
aliases: ["Marketing Post Slide", "marketing_post_slide"]
metadata:
  type: doctype
---
## 상태
- Marketing Post Slide는 2026-12-15 시점 새 폴더 `marketing_post_slide/`로 운영에 반영됐으나 커밋되지 않았다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-15 [[session-clea]]에서 [[session-marketing]]으로 담당이 넘어갔다; 부모는 [[doctype-marketing-post]]. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-10 새 child DocType으로 웹에 반영되었다(Clea 세션 사전 통보). [source: session-account | as-of: 2026-12-10]
- 슬라이드의 callout 필드는 `eval:parent.post_type=='Product Focus' && parent.show_pointer`일 때만 보인다(2026-12-11 지시선 규칙). [source: session-clea | as-of: 2026-12-11]
- 2026-12-14 repo head의 커스텀 DocType 정의(194개)에는 `Marketing Post Slide`가 없고, [[doctype-marketing-post]] 정의에도 이 표를 쓰는 Table 필드가 없다 — 커밋되지 않았다는 위 기록과 맞다 [source: repo-doctypes | as-of: 2026-12-14]
