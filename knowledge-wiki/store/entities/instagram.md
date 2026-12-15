---
name: instagram
description: Instagram(Meta). Marketing Post가 게시하는 SNS 채널(clestra_asia 등 계정); Meta 앱·시스템 사용자 토큰으로 연결
aliases: ["Instagram", "인스타그램", "Meta", "clestra_asia"]
metadata:
  type: system
---
## 계정·연결
- eClestra는 Meta 앱과 게시용 시스템 사용자 토큰으로 Instagram 계정 clestra_asia, unspace에 연결한다([[doctype-instagram-settings]]). [source: session-marketing | as-of: 2026-12-15]
- [[doctype-marketing-post]] 이미지 막대 색(#EF9966, #83CAC2 등)은 clestra_asia 게시물에서 잰 값이다. [source: session-marketing | as-of: 2026-12-15]

## 차단 사건
- 2026-12-11에는 clestra_asia 요청만 실패했다. [source: session-marketing | as-of: 2026-12-11]
- 2026-12-15에는 저장 토큰의 모든 요청(clestra_asia, unspace, 토큰 정보 `/me`)에 Meta가 "API access blocked"로 답했다(조회만 시험, 게시 안 함). [source: session-marketing | as-of: 2026-12-15]
- Meta 쪽 앱 또는 시스템 사용자가 차단·제한된 것으로 보이며, clestra_asia를 시스템 사용자에게 지정하는 것만으로는 풀리지 않을 수 있다; [[seyong]]이 Meta Business Settings와 개발자 페이지에서 앱 상태를 확인해야 한다. [source: session-marketing | as-of: 2026-12-15]

## 게시 대상 변경 (Clea 세션)
- 게시 대상 계정은 unspace였다가(~2026-12-11까지) 2026-12-11 세용님이 clestra_asia로 바꿨다([[doctype-instagram-settings]]). [source: session-clea | as-of: 2026-12-11]
- 2026-12-11 토큰에 연결된 Facebook 페이지 "Clestra Asia"는 보였지만 그 페이지의 Instagram 계정(clestra_asia)은 보이지 않아 Meta가 400(없거나 권한 없음)으로 답했고, unspace는 접근됐다. [source: session-clea | as-of: 2026-12-11]
- Facebook 자동 게시와 LinkedIn 게시도 가능하다고 Chris([[chris-lai]])에게 회신했으나, eClestra는 아직 Facebook 게시 코드가 없고 Facebook Page 접근 토큰이 필요하다; Instagram 게시를 먼저 검토하기로 했다. [source: session-clea | as-of: 2026-12-11]
