---
name: doctype-whats-new
description: Whats New(What's New). 변경 1건을 1행으로 남기는 eClestra 릴리스 노트 DocType — 피드백 처리 때 4개 언어 제목·위키 링크로 등록하고 Home 공지와 Notifications의 What's New 탭에 나온다
aliases: ["Whats New", "What's New", "eClestra What's New", "whats_new"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Whats New`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `hash`, title_field `title`, 권한 역할 All, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: Home 워크스페이스에 표시되고 여기 목록으로 남는 릴리스 노트이며 변경 1건이 1행이다 [source: repo-doctypes | as-of: 2026-12-14]
- 필드 11개; 필수 `title`("Title (English)"), `category`(Sales Order / Quotation / Design Request / Door Hardware Spec / Project & Project Group / Project Billing Master / BOM Creator / BOM / …) [source: repo-doctypes | as-of: 2026-12-14]
- `feedback` → Link [[doctype-feedback]]; `published` 체크; 제목 title_kr/title_cn/title_jp와 위키 링크 wiki_en/wiki_kr/wiki_cn/wiki_jp 4개 언어 칸 [source: repo-doctypes | as-of: 2026-12-14]

## 용도와 표시
- 피드백 처리(Resolved with whats_new) 때 만들어지는 eClestra 변경 소식이며, 2026-12-03 기준 20건, 2026-12-04 기준 23건이었다 [source: session-eclestra-main | as-of: 2026-12-04]
- Frappe([[frappe-erpnext]]) 기본 Notifications의 What's New 탭은 원래 frappe.io에서 Frappe·ERPNext·HRMS 개발사 소식을 주 1회 영어로 가져오는 소식란이었고 받아 둔 소식이 0건이라 "Nothing New"로 나왔다(~2026-12-03까지) [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-03 [[seyong]] 요청으로 이 탭에 eClestra What's New 최신 20건이 나오게 바꿨다 [source: session-eclestra-main | as-of: 2026-12-03]
- 제목은 사용자 언어(한국어·중국어·일본어)로, 없으면 영어로 나오고, 항목을 누르면 그 언어의 위키([[eclestra-wiki]])가 새 탭에서 열리며 위키가 없으면 What's New 문서(/app/whats-new/{name})가 열린다 [source: session-eclestra-main | as-of: 2026-12-03]
- 구현: hooks.py `extend_bootinfo = ["clestra_app.clestra_app.doctype.whats_new.whats_new.boot_feed"]`; `boot_feed(bootinfo)`가 `bootinfo.changelog_feed`를 게시된 Whats New 최신 20건으로 바꾼다(언어 접미사 ko→kr, zh→cn, ja→jp, 제목 escape, app_title=category) [source: session-eclestra-main | as-of: 2026-12-03]
- `boot_session` 훅은 `bootinfo.changelog_feed`가 정해지기 전에 돌아 덮어써지므로 `extend_bootinfo`를 썼다; 탭은 제목을 raw HTML로 넣는다 [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-14 hooks.py에도 `extend_bootinfo = ["clestra_app.clestra_app.doctype.whats_new.whats_new.boot_feed"]`가 있고 주석은 "Notifications 의 What's New 탭 = eClestra What's New(frappe.io 소식 대신, 12-03 세용님)"이다 [source: repo-hooks | as-of: 2026-12-14]

## 등록 절차와 항목 ([[session-pbm]])
- 피드백을 고치면 표준 절차로 What's New를 4개 언어(EN/KR/CN/JP) 제목으로 등록하고, 관련 위키 페이지가 있으면 링크를 붙인다 [source: session-pbm | as-of: 2026-12-03]
- itlmeaoudk(FB-00352 Taicang Hinge Type 자동 채움, 한국어 위키 링크), 2peafjnitr(FB-00356 PBM 인쇄 SIZE), ci1hai0ob3(FB-00358, category BOM Creator([[doctype-bom-creator]]), 위키 `/wiki-{en,kr,cn,jp}/modifying-a-completed-bom-creator-document`), h3k9a5i4h7(FB-00363, 위키 링크 없음); FB-00355도 4개 언어로 등록 [source: session-pbm | as-of: 2026-12-14]

## 변경 이력
- 2026-09-17 `82be551e` Home 워크스페이스 헤더 아래 Sales Order 업데이트 공지 블록(Custom HTML Block)을 넣고 사용자 Company로 언어를 골라 보인다: [[clestra-korea]] → 한국어(/wiki-kr/…), [[clestra-china]]·[[taicang-factory]] → 中文(/wiki-cn/…), [[clestra-kk]] → 日本語(/wiki-jp/…) 등; 언어 기준을 Company로 한 이유는 사용자 언어 설정이 85명 중 81명 en-US/en이어서(Frappe 번역이 어색해 영어로 맞춰 둠) [source: repo-git-log-part1 | as-of: 2026-09-17]
- 2026-09-17 `bbb28265` 공지 문구를 코드에 박지 않고 데이터로 옮기려고 Whats New doctype을 만들었다: title(영문, 필수) + title_kr/cn/jp, wiki_en/kr/cn/jp(varchar(500) — Data 기본 140자로는 인코딩된 한글 앵커가 잘림, TRH 항목 한국어 링크가 150자), category(기본 Sales Order), published; 이름을 'Whats New'로 한 이유는 아포스트로피가 SQL 문자열 보간에서 깨져서(화면 문구만 What's New); 권한 All=read, System Manager 전권; Home 블록은 category로 골라 읽는다 [source: repo-git-log-part1 | as-of: 2026-09-17]
- fc2dda54: 데스크 Notifications의 What's New 탭이 eClestra What's New를 보인다(frappe.io 소식 대체) [source: repo-git-log-part2 | as-of: 2026-12-07]
