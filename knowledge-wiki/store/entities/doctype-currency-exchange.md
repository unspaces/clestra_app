---
name: doctype-currency-exchange
description: ERPNext Currency Exchange. 환율 레코드. Clestra는 ECOS(한국은행) 등에서 매일 적재하고 CSO 환산·헤지가 조회한다
aliases: ["Currency Exchange", "currency_exchange", "환율", "ECOS 환율"]
metadata:
  type: doctype
---

## 적재(스케줄러)
- 환율 갱신 cron은 원래 ERPNext hooks.py에 Clestra가 넣은 "1 10 * * *"였고, 2026-05-14 Wave 10에서 제거되어 clestra_app/hooks.py scheduler_events.cron(update_exchange_rates, update_cny_based_… 메서드)만 남았다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-05-13 currency_exchange doctype을 upstream으로 복원하고 출처 필드는 `add_currency_exchange_source_field` 패치로 관리한다 [source: repo-git-log-part1 | as-of: 2026-05-13]
- ECOS는 모든 통화를 'X → KRW' 방향으로만 적재한다 [source: repo-git-log-part1 | as-of: 2026-08-14]

## 변경 이력
- 2026-07-05 Currency 관련 누적 변경이 `66a0755f`에 포함됐다(메시지 발췌가 잘려 상세는 이 자료에는 없음) [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-08-12 ECOS 환율 저장 방향을 반전하고 엔화(JPY)를 100단위 고시에서 1단위로 정정했다(currency_exchange.py) [source: repo-git-log-part1 | as-of: 2026-08-12]
- 조회 규칙: CSO는 `date <= 기준일`인 최신 레코드를 쓰고, 2026-08-14부터 그 레코드 날짜를 exchange_rate_date로 기록한다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 예: KRW→HKD는 시장 고시가 반대 방향(1 HKD = 180.33 KRW)뿐이다; 정방향 예 CNY→JPY 23.763, CNY→HKD 1.156 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 역방향 레코드 연결은 [[doctype-exchange-rate-hedge]]가 2026-08-14부터 지원한다 [source: repo-git-log-part1 | as-of: 2026-08-14]
