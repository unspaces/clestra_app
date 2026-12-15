---
name: doctype-worldcup-nickname
description: Worldcup Nickname. 기기(client) ID별 닉네임과 잠금 여부를 담는 업무 외 DocType
aliases: ["Worldcup Nickname", "worldcup_nickname"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Worldcup Nickname`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 없음, 이름 규칙 `hash`, 이 자료에는 title_field가 없음 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 3개; 필수(*): `client_id`:Data("Client ID"), `nickname`:Data("Nickname"); 기타 locked:Check("Locked"); Link·Table 필드는 없다 [source: repo-doctypes | as-of: 2026-12-14]
- [[clestra-app]]의 모듈 목록에서 업무 외 DocType으로 분류돼 있다; 같은 묶음: [[doctype-worldcup-bet]], [[doctype-worldcup-chat]] [source: repo-doctypes | as-of: 2026-12-14]
