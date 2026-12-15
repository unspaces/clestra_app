---
name: doctype-oc-hardware-spec
description: OC Hardware Spec. One Clestra SO의 하드웨어 행을 문서로 만든 읽기 전용 DocType; Project Connections에서 Door Hardware Spec 옆에 보인다
aliases: ["OC Hardware Spec"]
metadata:
  type: doctype
---
## 정체
- 2026-12-07 Project & Project Group 세션이 만든 읽기 전용 새 doctype으로, [[one-clestra]] SO의 하드웨어 행을 문서로 만든 것이다 [source: session-sales-order | as-of: 2026-12-07]
- [[doctype-project]]의 Connections에서 [[doctype-door-hardware-spec]] 옆에 보이며(utils/project_dashboard.py), DHS 자체는 바뀌지 않았다. migrate 없이 웹 워커 HUP로 반영됐다 [source: session-sales-order | as-of: 2026-12-07]

## 만든 경위와 구조 (One Clestra 세션이 받은 통보)
- 2026-12-07 [[session-project]]가 세용님 요청으로 먼저 읽기 전용 Script Report "One Clestra Hardware"(module Clestra App, ref_doctype One Clestra SO; Project의 One Clestra SO HW 행을 SO 개정 간 같은 행끼리 묶어 표시)를 만들었다. [source: session-one-clestra | as-of: 2026-12-07]
- 같은 날 세용님 지시로 그 보고서를 One Clestra 모듈의 DocType "OC Hardware Spec"(naming `OCHW-#####`, 읽기 전용, Project + 도어 코드 + 같은 사양 값마다 문서 1개)과 자식 표 "OC Hardware Spec SO"로 바꿨다(폴더 `one_clestra/doctype/oc_hardware_spec(_so)`). [source: session-one-clestra | as-of: 2026-12-07]
- One Clestra SO HW 행 11,045개에서 5,377건을 Clea 이름으로 만들었고, One Clestra SO·One Clestra SO HW 자체는 건드리지 않았다. [source: session-one-clestra | as-of: 2026-12-07]

## 회사 구분과 권한
- 처음 만들었을 때는 회사 정보가 없어 영업·디자인·감사 권한이 있는 81명이 모든 회사의 하드웨어 사양을 볼 수 있었고, 그중 46명은 한국 주문을 볼 수 없는 사람이었다(One Clestra 세션 지적). [source: session-one-clestra | as-of: 2026-12-07]
- 또 [[role-kc-auditor]]에게 엑셀 내보내기가 열려 있었다(원래 감사인은 보기·인쇄·보고서만). [source: session-one-clestra | as-of: 2026-12-07]
- 같은 날 수정: 읽기 전용 `company` Link 필드(ignore_user_permissions=0)를 더해 각 문서의 SO 회사로 채웠다(문서마다 SO 회사가 하나이고 5,377건 모두 Project.company와 일치). [source: session-one-clestra | as-of: 2026-12-07]
- 회사별 건수: China 2,075, Korea 1,729, Singapore 799, Hong Kong 437, Japan 337; 빈 회사 0. [source: session-one-clestra | as-of: 2026-12-07]
- HK 전용 사용자는 437건(HK만), Korea 전용 사용자는 1,729건(Korea만)이 보여 One Clestra SO 목록과 같은 범위임을 확인했다. [source: session-one-clestra | as-of: 2026-12-07]
- KC Auditor 권한은 `update_permission_property`로 read/report/print, export=0으로 바꿨다. [source: session-one-clestra | as-of: 2026-12-07]
- 모든 회사가 서로의 하드웨어 사양을 보게 할지는 사용자 지시가 있을 때까지 회사별 구분을 유지한다. [source: session-one-clestra | as-of: 2026-12-07]
