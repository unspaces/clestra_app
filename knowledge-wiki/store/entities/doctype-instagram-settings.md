---
name: doctype-instagram-settings
description: Instagram Settings. 승인된 Marketing Post를 올릴 Instagram 계정 ID·API 호스트·액세스 토큰을 두는 Single 설정 DocType; 2026-12-15 시점 토큰 요청이 Meta에서 막혀 게시가 멈춰 있다
aliases: ["Instagram Settings", "instagram_settings"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Instagram Settings`는 Clestra App 모듈(폴더 `clestra_app`)의 Single(issingle) 커스텀 DocType이고 권한 역할은 System Manager뿐이다 [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: 승인된 Marketing Post([[doctype-marketing-post]])가 게시되는 Instagram 계정이다 [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 3개: account_id:Data("Instagram Account ID"), access_token:Password("Access Token"), api_host:Select("Login Type": graph.facebook.com / graph.instagram.com) [source: repo-doctypes | as-of: 2026-12-14]
- 2026-12-10 Clea 세션이 [[doctype-marketing-settings]]의 Instagram 칸 3개(계정 ID, API 주소, 액세스 토큰)를 새 Instagram Settings로 떼어 낼 때, Project 세션이 칸을 지우기 전에 값을 옮기고 새 화면에서 읽히는지 확인하라고 했고, 토큰은 비밀번호 칸이라 일반 칸과 다른 곳에 저장된다는 점을 짚었다 [source: session-project | as-of: 2026-12-10]

## 상태
- 2026-12-15 [[session-clea]]에서 [[session-marketing]]으로 담당이 넘어갔다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-15 Marketing 세션 읽기 확인에서 clestra_asia뿐 아니라 unspace와 `/me`도 "API access blocked"를 받아, 토큰 또는 Meta 앱 전체가 막힌 것으로 보인다; 저장된 Meta 토큰으로 하는 모든 요청이 막혔다([[instagram]]). [source: session-clea | as-of: 2026-12-15] [source: session-marketing | as-of: 2026-12-15]

## 계정 변경과 토큰 문제 (Clea 세션)
- 2026-12-10 새 Single DocType으로 만들어 Marketing Settings의 Instagram 칸 3개를 옮겼고, Integrations 워크스페이스에 링크 1개를 넣었다. [source: session-account | as-of: 2026-12-10]
- Account ID에는 @이름이 아니라 숫자 Instagram 계정 ID를 넣는다. 2026-12-11 세용님이 게시 대상을 unspace에서 clestra_asia로 바꿨다(마지막 수정 12-11 15:12). [source: session-clea | as-of: 2026-12-11]
- 2026-12-11 저장 토큰(Meta 시스템 사용자)으로 clestra_asia를 조회하면 Meta가 "없거나 권한이 없다"(400)로 답했다; 토큰에 연결된 Facebook 페이지 Clestra Asia는 보이지만 그 페이지의 Instagram 계정은 보이지 않았고 unspace는 계속 접근됐다. [source: session-clea | as-of: 2026-12-11]
- 해결 절차(사용자 몫): Meta Business Settings → 해당 시스템 사용자 → Assign assets → Instagram accounts에 clestra_asia 추가 → 토큰 재발급 → Instagram Settings에 입력; 이후 게시 없는 읽기 전용 확인(`GET /{id}?fields=username`, `/{id}/content_publishing_limit`, `me/accounts`, `debug_token`)을 한다. [source: session-clea | as-of: 2026-12-11]
- 계정을 바꾼 뒤 샘플 게시물을 승인하면 회사 계정에 실제로(18:00) 올라가므로 샘플은 승인하지 말라고 안내했다. [source: session-clea | as-of: 2026-12-11]
- Meta 게시 규격: JPEG, 8MB 이하, 비율 4:5~1.91:1, 폭 320~1440. [source: session-clea | as-of: 2026-12-11]
