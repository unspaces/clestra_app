---
name: doctype-currency-exchange
description: ERPNext Currency Exchange. 환율 레코드. Clestra는 ECOS(한국은행) 등에서 매일 적재하고 CSO 환산·헤지가 조회한다
aliases: ["Currency Exchange", "currency_exchange", "환율", "ECOS 환율"]
metadata:
  type: doctype
---

## 적재(스케줄러)와 hooks.py 연결
- 환율 갱신 cron은 원래 ERPNext hooks.py에 Clestra가 넣은 "1 10 * * *"였고, 2026-05-14 Wave 10에서 제거되어 clestra_app/hooks.py scheduler_events.cron(update_exchange_rates, update_cny_based_… 메서드)만 남았다 — 이 메서드 구성은 2026-05-14 기록이었고, 2026-12-14 hooks에는 `update_cny_based_…` 대신 `update_hkd_based_rates`가 있다 [source: repo-git-log-part1 | as-of: 2026-05-14]
- 2026-05-13 currency_exchange doctype을 upstream으로 복원하고 출처 필드는 `add_currency_exchange_source_field` 패치로 관리한다 [source: repo-git-log-part1 | as-of: 2026-05-13]
- ECOS는 모든 통화를 'X → KRW' 방향으로만 적재한다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- scheduler_events cron `"1 10 * * *"`(매일 10:01)에 `utils.currency_exchange.update_exchange_rates`(KRW 기준 USD/JPY/CNY/HKD, 한국은행 ECOS)와 `utils.currency_exchange.update_hkd_based_rates`(HKD 기준 USD/KRW/JPY, frankfurter.dev)가 등록돼 있다(main 5e52238b 기준) [source: repo-hooks | as-of: 2026-12-14]
- hooks.py 주석: 이 스케줄은 원래 erpnext/hooks.py에 직접 넣었던 것을 upstream 병합을 쉽게 하려고 clestra_app으로 옮긴 것이다 [source: repo-hooks | as-of: 2026-12-14]
- `doctype_list_js`로 목록 화면에 `public/js/currency_exchange_list.js`를 붙인다 [source: repo-hooks | as-of: 2026-12-14]
- patches.txt에 `add_currency_exchange_source_field`가 있다 [source: repo-hooks | as-of: 2026-12-14]

## 조회 규칙 (Clestra Sales Order)
- 조회 규칙: CSO([[doctype-clestra-sales-order]])는 `date <= 기준일`인 최신 레코드를 쓰고, 2026-08-14부터 그 레코드 날짜를 exchange_rate_date로 기록한다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 예: KRW→HKD는 시장 고시가 반대 방향(1 HKD = 180.33 KRW)뿐이다; 정방향 예 CNY→JPY 23.763, CNY→HKD 1.156 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 역방향 레코드 연결은 [[doctype-exchange-rate-hedge]]가 2026-08-14부터 지원한다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- Clestra Sales Order([[doctype-clestra-sales-order]])는 정방향·역방향 레코드가 모두 없으면 실시간 환율을 조회해 Currency Exchange 레코드를 자동으로 만들어 두고 다음부터 그 레코드를 쓴다. 레코드 이름 예: `2026-08-12-HKD-KRW-Selling-Buying`. [source: repo-docs | as-of: 2026-08-14]

## 변경 이력
- 2026-07-05 Currency 관련 누적 변경이 `66a0755f`에 포함됐다(메시지 발췌가 잘려 상세는 이 자료에는 없음) [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-08-12 ECOS 환율 저장 방향을 반전하고 엔화(JPY)를 100단위 고시에서 1단위로 정정했다(currency_exchange.py) [source: repo-git-log-part1 | as-of: 2026-08-12]

## API 키 보관 변경 준비 (eClestra Main, 2026-12-15)
- 한국은행 ECOS API 키가 환율 모듈 코드에 평문으로 들어 있어, 키를 Currency Exchange Settings의 Password 칸 `ecos_api_key`에서 읽도록 바꾸는 변경을 [[session-eclestra-main]]이 준비했다(scratchpad에만 있음, 운영 미반영) [source: session-eclestra-main | as-of: 2026-12-15]
- 준비한 코드는 칸이 비어 있으면 오류만 남기고 멈추며, 요청 실패 때 로그에 찍히는 URL에서도 키를 가린다; Password 칸은 패치 `add_ecos_api_key_field.py`(기존 환율 패치와 같은 방식)로 만든다 [source: session-eclestra-main | as-of: 2026-12-15]
- 적용 순서: Password 칸 생성 → [[seyong]](세용님)이 새 키 입력 → 파일 반영과 patches.txt 추가 → 사전 통보 후 웹·워커 재시작 → 하루치 환율을 받아 시험 → 옛 ECOS 키 폐기 [source: session-eclestra-main | as-of: 2026-12-15]
- 예전에 쓰던 APILayer 키는 2026-07 코드에서 빠져 지금은 아무 코드도 쓰지 않는다(이력에만 남아 폐기 필요) [source: session-eclestra-main | as-of: 2026-12-15]
