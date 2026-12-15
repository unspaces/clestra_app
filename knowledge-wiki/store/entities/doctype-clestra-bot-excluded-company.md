---
name: doctype-clestra-bot-excluded-company
description: Clestra Bot Excluded Company. Clea(Clestra Bot) 조회에서 뺄 회사 행(Clestra Bot Settings 자식 표)
aliases: ["Clestra Bot Excluded Company"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Bot Excluded Company`는 Clestra Bot 모듈(폴더 `clestra_bot`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 1개; 필수(*): `company` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-clestra-bot-settings]](`excluded_companies`) [source: repo-doctypes | as-of: 2026-12-14]
