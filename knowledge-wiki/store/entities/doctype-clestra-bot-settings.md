---
name: doctype-clestra-bot-settings
description: Clestra Bot Settings. Clea(Clestra Bot)의 모델·API 키 자리·한도·예산·단가·허용/제외 범위 설정(Single). Clea가 무엇을 얼마나 읽을지와 비용을 정한다
aliases: ["Clestra Bot Settings", "clestra_bot_settings"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Bot Settings`는 Clestra Bot 모듈(폴더 `clestra_bot`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: Single(설정 1건, issingle) [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 14개; 필수(*): `provider`, `model`, `max_rows_per_tool`, `max_tool_iterations` [source: repo-doctypes | as-of: 2026-12-14]
- Table `allowed_doctypes` ("Allowed DocTypes") → [[doctype-clestra-bot-allowed-doctype]] (자식 표 필드 1개, Link 대상 [[doctype-doctype]]) [source: repo-doctypes | as-of: 2026-12-14]
- Table `excluded_fields` ("Excluded Fields") → [[doctype-clestra-bot-excluded-field]] (자식 표 필드 2개, Link 대상 [[doctype-doctype]]) [source: repo-doctypes | as-of: 2026-12-14]
- Table `excluded_companies` ("Excluded Companies") → [[doctype-clestra-bot-excluded-company]] (자식 표 필드 1개, Link 대상 [[doctype-company]]) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: enabled:Check, api_key:Password, max_rows_per_tool:Int, max_tool_iterations:Int, monthly_budget:Float, input_price:Float, output_price:Float, cache_write_price:Float, cache_read_price:Float [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `provider` 값은 Anthropic([[claude-api]]) 하나다; `model` 선택지에 claude-opus-5-5, claude-fable-5-2, claude-sonnet-5-5, claude-haiku-5-5 등이 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 도구 호출당 최대 행 수(`max_rows_per_tool`)와 요청당 최대 도구 반복(`max_tool_iterations`)이 필수 설정이고, 월 예산(USD)과 입력·출력·캐시 단가를 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 조회 허용 DocType, 제외 필드, 제외 회사를 각각 자식 표로 관리한다; API 키는 Password 필드에 둔다 [source: repo-doctypes | as-of: 2026-12-14]

## 변경 이력 (repo-git-log-part2)
- bfd22774: `model` 필드 Data → Select(Anthropic 가격표 모델 15개), 모델을 바꾸면 토큰 단가 4칸 자동 입력; 단가표는 5354b444부터 clestra_bot_settings.js에 두어 reload-doctype만으로 반영 [source: repo-git-log-part2 | as-of: 2026-11-20]
