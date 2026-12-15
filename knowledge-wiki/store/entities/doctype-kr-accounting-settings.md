---
name: doctype-kr-accounting-settings
description: accounting_kr 회계환경설정(KR Accounting Settings). 회사별 현금계정·화면 방식·자동승인·결산 계정 설정
aliases: ["KR Accounting Settings", "회계환경설정"]
metadata:
  type: doctype
---
## 구조
- 회사별 회계 설정 문서이며 이름은 회사명이다(예: `Clestra Korea`). utils.get_settings(company)로 읽는다. [source: session-account | as-of: 2026-12-02]
- 현금계정을 지정하며 현금출납장과 입금·출금 전표의 자동 현금 분개에 쓰인다. [source: session-account | as-of: 2026-12-02]
- 2026-12-02 03:3x UTC에 추가된 필드: ui_style(Douzone/eCount, "화면 방식"), auto_approve(저장 즉시 승인), ar_account, ap_account, fee_account, retained_earnings_account, fx_gain_account, fx_loss_account. [source: session-account | as-of: 2026-12-02]
- 화면 방식 기본값은 더존이고 Clestra Korea도 더존으로 설정되어 있으며, auto_approve는 꺼져 있다. [source: session-account | as-of: 2026-12-02]
