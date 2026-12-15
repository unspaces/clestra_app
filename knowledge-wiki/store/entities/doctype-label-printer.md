---
name: doctype-label-printer
description: Label Printer. 회사별 Zebra 라벨 프린터 등록 문서(전송 방식·라벨 규격·dpi·폰트); zebra_print가 사용자의 회사 권한으로 인쇄할 프린터를 고르는 기준
aliases: ["Label Printer", "label_printer", "라벨 프린터", "Zebra 프린터"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Label Printer`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `field:company`(회사당 1건), 권한 역할 Manufacturing Manager, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 12개: company(필수) → [[doctype-company]], enabled, transport(Agent / Direct / Relay), label_width_mm, label_height_mm, printer_dpi(203 / 300), font, printer_ip, printer_port, relay_url, agent_token(Data), note_html [source: repo-doctypes | as-of: 2026-12-14]
- 인쇄 작업 큐는 [[doctype-label-print-job]](Queued / Printing / Printed / Error, ZPL 저장)이다 [source: repo-doctypes | as-of: 2026-12-14]
- 라벨 프린터 초기값은 패치 `seed_label_printers`로 넣는다(patches.txt post_model_sync 등록, main 5e52238b) [source: repo-hooks | as-of: 2026-12-14]

## 등록된 프린터
- 활성 Label Printer는 "Clestra Korea"([[clestra-korea]], Direct 방식)와 "Taicang Factory"([[taicang-factory]], Agent 방식) 두 대다. [source: session-qr | as-of: 2026-12-10]
- [[clestra-kk]](Clestra K.K.)에는 라벨 프린터가 없다(12-10 기준). [source: session-qr | as-of: 2026-12-10]

## 프린터 선택 규칙(zebra_print.py)
- `resolve_printer(company=None, user=None, enforce=True)`: 후보는 사용자의 Company User Permission으로 거른 활성 Label Printer이며(관리자는 전부), 여럿이면 사용자의 기본 회사로 고르고, 못 고르면 "Multiple printers available" 오류를 낸다. [source: session-qr | as-of: 2026-12-10]
- 사용자의 기본 회사는 `frappe.db.get_value("User", user, "company") or frappe.defaults.get_user_default("company", user)`로 구한다(`resolve_printer`와 `get_print_context` 둘 다). [source: session-qr | as-of: 2026-12-10]
- `zebra_print.py`의 관리자 예외는 `user == "Administrator" or "System Manager" in roles`이다. [source: session-qr | as-of: 2026-12-09]
- 문서 인쇄의 프린터는 `_resolve_doc_printer(explicit_company, doc_company)`가 `resolve_printer`를 불러 정한다. 원인 사례: Clestra K.K. 프로젝트의 팔레트 라벨을 7개 회사 권한이 있는 Taicang 포장 사용자가 Windows PC에서 5번 인쇄하려다 매번 "Multiple printers available"이 났다. [source: session-qr | as-of: 2026-12-10]
- 팔레트 라벨 인쇄는 이전에 Project([[doctype-project]])의 회사로 프린터를 골랐다(~2026-12-10까지). [source: session-qr | as-of: 2026-12-10]
- 12-10 커밋 `71f1e3be`부터 `_packing_company(ppl_name)`가 Packing QR([[doctype-packing-qr]])의 `company`(포장하는 공장)를 쓰고, 비었을 때만 Project 회사를 쓴다. [source: session-qr | as-of: 2026-12-10]
- 테스트 인쇄는 실제 Taicang 프린터로 나오므로 보내지 않는 것이 작업 규칙이다. [source: session-qr | as-of: 2026-12-10]

## Taicang 설정 절차 (print_agent/RUNBOOK_taicang.md, 최종 커밋 2026-08-09)
- `/app/label-printer/Taicang Factory`는 Enabled, Transport=Agent, Printer DPI=300, Label Width/Height=실물 라벨 크기(mm), Font=프린터에 올린 중국어 폰트 이름(예 `E:WQYMH.TTF`), Printer IP=프린터 고정 IP, 선택 Agent Token으로 설정한다. 프린터는 회사별 문서라 Korea(NanumGothic) 글꼴과 따로 간다. [source: repo-docs | as-of: 2026-08-09]
- NanumGothic에는 한자가 없어 Taicang 라벨에는 WenQuanYi Micro Hei(간체+영문, 가벼움) 또는 중·한·일 모두 필요하면 Noto Sans CJK SC(큼, 메모리 확인)를 프린터에 올린다. 업로드는 Zebra Setup Utilities 또는 `zebra_font_upload.py`로 한다. [source: repo-docs | as-of: 2026-08-09]
- 프린터 IP는 고정(예약)해야 하며 DHCP면 재부팅 때 IP가 바뀌어 인쇄가 깨진다. 중국 태블릿(Play Store 없음)도 주력 인쇄에는 앱이 필요 없고, 네트워크는 이더넷(권장)·프린터 디스플레이 Wi-Fi·노트북 유틸리티나 APK 사이드로드 중 하나로 잡는다. [source: repo-docs | as-of: 2026-08-09]
- Agent 방식 인쇄 경로는 [[label-print-agent]]를 본다. [source: repo-docs | as-of: 2026-08-09]

## Taicang 라벨 규격(12-10 기준)
- Taicang 프린터 라벨은 90x60mm, 300dpi(1080x720 dots)이며 중국어 글꼴을 쓰고, 품목의 중국어 이름(item_name_cn)이 있으면 그것을 먼저 쓴다. [source: session-qr | as-of: 2026-12-10]
- 패키지(상자) 라벨: 검은 번호 배지, 제목, "v{ver} · N items · qty", 프로젝트 이름, 내용 최대 7줄(넘치면 "+N more"), COLOR, PPL 문서 번호, QR(`/pkg?t=token`). [source: session-qr | as-of: 2026-12-10]
- 팔레트 라벨: 프로젝트 이름, 큰 팔레트 라벨(예: #CU-04), "Shipment #N", "N items"(Bottom-up은 0), QR(`/pallet?id=..&pallet=N`). [source: session-qr | as-of: 2026-12-10]
