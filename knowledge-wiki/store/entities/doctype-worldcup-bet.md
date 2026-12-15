---
name: doctype-worldcup-bet
description: Worldcup Bet. 경기별 참가자의 한국·상대 점수 예측(베팅)과 입금 확인을 담는 업무 외 DocType(월드컵 게임 묶음, System Manager 전용)
aliases: ["Worldcup Bet", "worldcup_bet"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Worldcup Bet`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 없음, 이름 규칙(JSON autoname) `expression:(doc.match_id or "") + "-" + (doc.participant_name or "")`(경기 ID-참가자 이름), 이 자료에는 title_field가 없음 [source: repo-doctypes | as-of: 2026-12-14]
- `expression:` 접두사 이름 규칙이 Frappe([[frappe-erpnext]]) 코어에서 지원되지 않아 hash로 폴백된 사례가 [[doctype-vp-management]]에 있다; 이 DocType의 실제 문서 이름 형식은 이 자료에 없다 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 7개; 필수(*): `match_id`("Match ID"), `participant_name`("Participant Name"), `korea_score`:Int("Korea Score"), `opponent_score`:Int("Opponent Score") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: paid:Check("입금확인"), pin_hash:Data("PIN Hash"), token_hash:Data("Device Token Hash"); Link·Table 필드는 없다 [source: repo-doctypes | as-of: 2026-12-14]
- [[clestra-app]]의 모듈 목록에서 업무 외 DocType으로 분류돼 있다; 같은 묶음: [[doctype-worldcup-chat]], [[doctype-worldcup-nickname]] [source: repo-doctypes | as-of: 2026-12-14]
