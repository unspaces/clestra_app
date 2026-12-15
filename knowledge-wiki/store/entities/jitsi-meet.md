---
name: jitsi-meet
description: Jitsi 화상회의 시범 서버(meet.eclestra.com)와 eClestra /meet 진입점(JWT 발급). eClestra 사용자만 사내 화상회의에 들어가게 하는 관문
aliases: ["Jitsi", "Jitsi Meet", "/meet", "meet.eclestra.com", "화상회의"]
metadata:
  type: system
---

## 변경 이력
- 21e9ded9: [[eclestra]] System User만 4시간짜리 JWT를 받아 meet.eclestra.com/<room>으로 이동한다; 로그인 안 했으면 /login 후 되돌아오고, Jitsi는 토큰 없는 접속을 TOKEN_AUTH_URL로 이 페이지에 돌려보낸다; 서명 비밀과 Jitsi 주소는 site_config에 둔다 [source: repo-git-log-part2 | as-of: 2026-11-23]
