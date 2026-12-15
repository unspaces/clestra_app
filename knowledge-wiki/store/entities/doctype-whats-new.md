---
name: doctype-whats-new
description: Whats New. 피드백 처리 때 만드는 eClestra 변경 소식; Notifications의 What's New 탭에 나온다
aliases: ["Whats New", "What's New", "eClestra What's New", "whats_new"]
metadata:
  type: doctype
---
## 용도와 표시
- 피드백 처리(Resolved with whats_new) 때 만들어지는 eClestra 변경 소식이며, 2026-12-03 기준 20건, 2026-12-04 기준 23건이었다 [source: session-eclestra-main | as-of: 2026-12-04]
- Frappe 기본 Notifications의 What's New 탭은 원래 frappe.io에서 Frappe·ERPNext·HRMS 개발사 소식을 주 1회 영어로 가져오는 소식란이었고 받아 둔 소식이 0건이라 "Nothing New"로 나왔다(~2026-12-03까지) [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-03 [[seyong]] 요청으로 이 탭에 eClestra What's New 최신 20건이 나오게 바꿨다 [source: session-eclestra-main | as-of: 2026-12-03]
- 제목은 사용자 언어(한국어·중국어·일본어)로, 없으면 영어로 나오고, 항목을 누르면 그 언어의 위키가 새 탭에서 열리며 위키가 없으면 What's New 문서(/app/whats-new/{name})가 열린다 [source: session-eclestra-main | as-of: 2026-12-03]
- 구현: hooks.py `extend_bootinfo = ["clestra_app.clestra_app.doctype.whats_new.whats_new.boot_feed"]`; `boot_feed(bootinfo)`가 `bootinfo.changelog_feed`를 게시된 Whats New 최신 20건으로 바꾼다(언어 접미사 ko→kr, zh→cn, ja→jp, 제목 escape, app_title=category) [source: session-eclestra-main | as-of: 2026-12-03]
- `boot_session` 훅은 `bootinfo.changelog_feed`가 정해지기 전에 돌아 덮어써지므로 `extend_bootinfo`를 썼다; 탭은 제목을 raw HTML로 넣는다 [source: session-eclestra-main | as-of: 2026-12-03]
