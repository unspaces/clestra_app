---
name: doctype-label-print-job
description: Label Print Job. 라벨 인쇄 작업 큐(회사·상태·프린터·라벨 수·ZPL); Agent 방식 프린터 인쇄는 이 큐를 거쳐 label-print-agent가 가져가 찍는다
aliases: ["Label Print Job", "label_print_job", "라벨 인쇄 작업"]
metadata:
  type: doctype
---
## DocType 정의
- `Label Print Job`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `hash` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 11개; 필수(*): `company` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-user]]: `requested_by` ("Requested By") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: printer_ip:Data, printer_port:Int, label_count:Int, source:Data, agent_id:Data, printed_on:Datetime, error:Small Text, zpl:Code [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `status` 값: Queued / Printing / Printed / Error; 인쇄 내용은 ZPL 코드로 저장하고 에이전트 ID와 인쇄 시각을 기록한다 [source: repo-doctypes | as-of: 2026-12-14]
- Agent 방식 프린터([[doctype-label-printer]])로 인쇄하면 작업이 Queued로 생기고 [[label-print-agent]]가 폴링해 가져가 Printing → Printed로 바뀐다. 설치 시험 때 `/app/label-print-job`에서 이 상태 변화를 확인한다. [source: repo-docs | as-of: 2026-08-09]
