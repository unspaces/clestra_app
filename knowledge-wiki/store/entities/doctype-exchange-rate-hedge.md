---
name: doctype-exchange-rate-hedge
description: Exchange Rate Hedge. 주문의 공장통화↔현지통화 환율을 기간·회사(프로젝트)별로 고정(헤지)하는 DocType(2026-07-05 신설); 주문서 환율 결정에서 시장 요율보다 먼저 적용된다
aliases: ["Exchange Rate Hedge", "exchange_rate_hedge", "환율 헤지", "헤지"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Exchange Rate Hedge`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다; 이름 규칙 `HEDGE-.YYYY.-.#####.` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Sales Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 13개; 필수(*): `company`, `factory_currency`, `local_currency`, `fixed_rate`, `start_date`, `end_date` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company`; Link → [[doctype-project]]: `project`; Link → [[doctype-currency]]: `factory_currency`, `local_currency`; Link → [[doctype-currency-exchange]]: `currency_exchange`; Link → [[doctype-user]]: `created_by` [source: repo-doctypes | as-of: 2026-12-14]
- `fixed_rate`("Fixed Exchange Rate (as quoted)"), `fixed_rate_basis`("Rate Basis": Local per Factory / Factory per Local), `fixed_rate_multiplier`("Conversion Factor (Factory → Local)"), is_active, note [source: repo-doctypes | as-of: 2026-12-14]

## 역할
- 2026-07-05 `66a0755f` 커밋에서 신규 doctype으로 들어갔다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- [[doctype-clestra-sales-order]]는 `find_active_hedge(factory, local)`로 공장통화·현지통화 쌍에 맞는 활성 헤지를 찾는다 [source: repo-git-log-part1 | as-of: 2026-08-14]

## 사용 규칙 (EXCHANGE_RATE_GUIDE.md, 최종 커밋 2026-08-14)
- 협상 환율처럼 시장 요율과 다른 환율을 써야 할 때 관리자가 헤지 레코드를 등록하며, 해당 기간·통화쌍의 주문서는 그 고정 환율을 쓰고 자동 갱신되지 않는다. 주문서 환율 결정 순서에서 동일 통화(1) 다음, 시장 요율보다 앞선다. [source: repo-docs | as-of: 2026-08-14]
- 등록 항목: Company/Project(Project가 비면 그 회사 모든 프로젝트), Factory/Local Currency, Fixed Exchange Rate (as quoted), Rate Basis(`Local per Factory` = 1 공장통화 = 값 × 현지통화, `Factory per Local` = 반대; Currency Exchange([[doctype-currency-exchange]])를 연결하면 자동 판정), Conversion Factor(파생, 읽기 전용), Start/End Date, Is Active. [source: repo-docs | as-of: 2026-08-14]

## 변경 이력
- 2026-08-14 이전에는 validate가 연결된 [[doctype-currency-exchange]]의 from/to로 헤지의 factory/local을 무조건 덮어써, KRW→HKD 주문에 유일하게 있는 HKD→KRW 레코드를 연결하면 헤지 통화쌍이 HKD→KRW로 바뀌어 조용히 적용되지 않았다(~2026-08-14까지) [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 `6981a1c5`부터 통화쌍이 이미 있으면 그대로 두고 방향만 판정한다: ce.from==factory & ce.to==local → "Local per Factory", 반대면 역방향; ECOS가 모든 통화를 'X → KRW'로만 적재하므로 역방향 연결이 사실상 기본이다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 같은 커밋에서 환율 안내 문서 EXCHANGE_RATE_GUIDE.md를 갱신했다([[repo-docs]]) [source: repo-git-log-part1 | as-of: 2026-08-14]
