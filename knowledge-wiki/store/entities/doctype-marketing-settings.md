---
name: doctype-marketing-settings
description: Marketing Settings. Marketing Post 설정 Single DocType
aliases: ["Marketing Settings", "marketing_settings"]
metadata:
  type: doctype
---
## 상태
- 2026-12-15 [[session-clea]]에서 [[session-marketing]]으로 담당이 넘어갔다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-15 시점 `marketing_settings.json` 변경이 커밋되지 않은 채 운영에 반영돼 있었다. [source: session-marketing | as-of: 2026-12-15]
- [[doctype-marketing-post]]의 `_settings` 함수가 이 설정을 읽으며 [[clea]]의 `clestra_bot/marketing.py`도 이를 호출한다. [source: session-marketing | as-of: 2026-12-15]
