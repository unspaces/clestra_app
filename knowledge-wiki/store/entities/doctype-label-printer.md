---
name: doctype-label-printer
description: Label Printer. Zebra 라벨 프린터 등록 문서. 회사별로 프린터를 두고 zebra_print가 인쇄할 프린터를 고른다
aliases: ["Label Printer", "라벨 프린터", "Zebra 프린터"]
metadata:
  type: doctype
---
## 등록된 프린터
- 활성 Label Printer는 "Clestra Korea"(Direct 방식)와 "Taicang Factory"(Agent 방식) 두 대다. [source: session-qr | as-of: 2026-12-10]
- [[clestra-kk]](Clestra K.K.)에는 라벨 프린터가 없다(12-10 기준). [source: session-qr | as-of: 2026-12-10]

## 프린터 선택 규칙(zebra_print.py)
- `resolve_printer(company=None, user=None, enforce=True)`: 후보는 사용자의 Company User Permission으로 거른 활성 Label Printer이며(관리자는 전부), 여럿이면 사용자의 기본 회사로 고르고, 못 고르면 "Multiple printers available" 오류를 낸다. [source: session-qr | as-of: 2026-12-10]
- 사용자의 기본 회사는 `frappe.db.get_value("User", user, "company") or frappe.defaults.get_user_default("company", user)`로 구한다(`resolve_printer`와 `get_print_context` 둘 다). [source: session-qr | as-of: 2026-12-10]
- 팔레트 라벨 인쇄는 이전에 Project의 회사로 프린터를 골랐다(~2026-12-10까지). [source: session-qr | as-of: 2026-12-10]
- 12-10 커밋 `71f1e3be`부터 `_packing_company(ppl_name)`가 Packing QR의 `company`(포장하는 공장)를 쓰고, 비었을 때만 Project 회사를 쓴다. [source: session-qr | as-of: 2026-12-10]
- `zebra_print.py`의 관리자 예외는 `user == "Administrator" or "System Manager" in roles`이다. [source: session-qr | as-of: 2026-12-09]
- 테스트 인쇄는 실제 Taicang 프린터로 나오므로 보내지 않는 것이 작업 규칙이다. [source: session-qr | as-of: 2026-12-10]

## Taicang 라벨 규격(12-10 기준)
- Taicang 프린터 라벨은 90x60mm, 300dpi(1080x720 dots)이며 중국어 글꼴을 쓰고, 품목의 중국어 이름(item_name_cn)이 있으면 그것을 먼저 쓴다. [source: session-qr | as-of: 2026-12-10]
- 패키지(상자) 라벨: 검은 번호 배지, 제목, "v{ver} · N items · qty", 프로젝트 이름, 내용 최대 7줄(넘치면 "+N more"), COLOR, PPL 문서 번호, QR(`/pkg?t=token`). [source: session-qr | as-of: 2026-12-10]
- 팔레트 라벨: 프로젝트 이름, 큰 팔레트 라벨(예: #CU-04), "Shipment #N", "N items"(Bottom-up은 0), QR(`/pallet?id=..&pallet=N`). [source: session-qr | as-of: 2026-12-10]
