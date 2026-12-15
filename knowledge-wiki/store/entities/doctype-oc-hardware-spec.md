---
name: doctype-oc-hardware-spec
description: OC Hardware Spec. One Clestra SO의 하드웨어 행을 Project + 도어 코드 + 같은 사양 단위 문서(OCHW-#####)로 옮긴 읽기 전용 DocType; Project Connections에서 Door Hardware Spec 옆에 보인다
aliases: ["OC Hardware Spec", "OC Hardware Specs", "OCHW", "One Clestra Hardware"]
metadata:
  type: doctype
---
## 개요
- 2026-12-07 Project & Project Group 세션([[session-project]])이 만든 읽기 전용 새 doctype으로, [[one-clestra]] SO의 하드웨어 행을 문서로 만든 것이다 [source: session-sales-order | as-of: 2026-12-07]
- [[doctype-project]]의 Connections에서 [[doctype-door-hardware-spec]] 옆에 보이며(utils/project_dashboard.py), DHS 자체는 바뀌지 않았다. migrate 없이 웹 워커 HUP로 반영됐다 [source: session-sales-order | as-of: 2026-12-07]
- DocType 설명: One Clestra SO Hardware 탭에서 넘어온 도어 하드웨어 사양(읽기 전용)이며 Project + 도어 코드 + 같은 사양 값마다 1건이고, SOs 표가 그 사양을 쓴 모든 SO 리비전을 나열한다 [source: repo-doctypes | as-of: 2026-12-14]

## DocType 정의 (repo 기준)
- `OC Hardware Spec`은 One Clestra 모듈(폴더 `one_clestra`)의 커스텀 DocType이다; 이름 규칙 `OCHW-.#####`, title_field `door_code`, 권한 역할 System Manager뿐 [source: repo-doctypes | as-of: 2026-12-14]
- repo JSON의 권한 역할은 System Manager 하나뿐이지만, 2026-12-07 기록상 실제로는 One Clestra SO와 같은 Sales·Design 역할과 KC Auditor가 읽을 수 있다(아래 회사 구분과 권한 절) — 실효 권한은 JSON 밖 DB 권한 설정에 있고 JSON 역할 목록과 다르다; 이름 규칙 `OCHW-.#####`는 결정 기록의 `OCHW-#####`(5자리 순번) 형식을 만든다 [source: repo-doctypes | as-of: 2026-12-14]
- 필드 64개; 필수 `project` → [[doctype-project]]; Link → [[doctype-company]]: `company`; [[doctype-one-clestra-so]]: `latest_so`; so_count("SOs") [source: repo-doctypes | as-of: 2026-12-14]
- Table `sos` → [[doctype-oc-hardware-spec-so]] (one_clestra_so → [[doctype-one-clestra-so]], revision_no, plant, seq) [source: repo-doctypes | as-of: 2026-12-14]
- 사양 값은 One Clestra 원본(One Clestra SO HW — [[doctype-one-clestra-so-hw]])의 항목을 Data/Check로 옮긴 것이다: door_type, door_single_pair, door_leaf_thk, sliding_operation, lockset_height(+etc), handle(+black), dummy_for_pair(+black), mortise, AL case(lockset·handle·door closer), key_cylinder(+black), master_key, wiring_device, security_access_control_device, sacd_model [source: repo-doctypes | as-of: 2026-12-14]
- 이어서 hinge_butt(+black)·hinge_pivot·hinge_etc, flush_bolt, door_closer(+inactive leaf), auto_drop_seal(+cover painted, +inactive leaf), al_strip_for_40t_44t, door_blind, soft_closing, guide_roller, rail_cover, hanging_hw, FGD 3M foam seal(std/white/black)·3M tape·tape+screw·screw, fixing screw cap(std/white/black), edge back paint/digital print(yes/no/white/black), 철물·오토드롭씰 공급 주체(Gumi/Taicang/Local), note [source: repo-doctypes | as-of: 2026-12-14]
- 사양 구역: Door, Lockset, Hinge and Closer, Seal and Sliding, FGD and Finishing, Supply, Note; 맨 아래 그 사양이 쓰인 One Clestra SO가 개정번호·공장·행 번호와 함께 표로 붙는다 [source: session-project | as-of: 2026-12-07]

## 만든 경위와 결정 (2026-12-07)
- 2026-12-07 [[session-project]]가 세용님([[seyong]]) 요청으로 먼저 읽기 전용 Script Report "One Clestra Hardware"(module Clestra App, ref_doctype One Clestra SO; Project의 One Clestra SO HW 행을 SO 개정 간 같은 행끼리 묶어 표시)를 만들었다. [source: session-one-clestra | as-of: 2026-12-07]
- 그 보고서는 데이터를 바꾸지 않고, 각 사용자는 자기 권한으로 열 수 있는 One Clestra SO의 하드웨어 행만 보았다(One Clestra 세션 확인; 회사 구분 문제는 DocType으로 바꾼 뒤 생겼다). [source: session-one-clestra | as-of: 2026-12-07]
- 문서 이전 단계의 리포트 "One Clestra Hardware"는 SO 개정마다 반복되는 같은 행을 한 줄로 묶고, 나온 SO 수·가장 최근 SO·전체 SO 목록을 오른쪽에 보이며, 그 Project에서 모두 빈 칸(Rail Cover 등)은 숨겼다; One Clestra SO 읽기 권한이 없는 사람에게는 링크가 보이지 않았다 [source: session-project | as-of: 2026-12-07]
- 사용자 질문(2026-12-07): One Clestra SO의 DHS를 Project Connections에 연결할 수 있는지; 사용자가 "B를 진행하는 대신 OC Hardware Specs 문서를 만들고 여기에 OC의 DHS문서를 만드는 건 어때요?"라고 제안했다 [source: session-project | as-of: 2026-12-07]
- 사용자 결정: "OC Hardware Specs 문서를 따로 만드는 안으로 변경할게요. 도어 코드 + 사양이 같은 것 = 문서 1건으로 해주세요. 문서번호는 제안해준대로 해주세요." → naming `OCHW-#####`, 화면 제목은 도어 코드 [source: session-project | as-of: 2026-12-07]
- 같은 날 세용님 지시로 그 보고서를 One Clestra 모듈의 DocType "OC Hardware Spec"(naming `OCHW-#####`, 읽기 전용, Project + 도어 코드 + 같은 사양 값마다 문서 1개)과 자식 표 "OC Hardware Spec SO"로 바꿨다(폴더 `one_clestra/doctype/oc_hardware_spec(_so)`). [source: session-one-clestra | as-of: 2026-12-07]
- A안 임시 리포트 "One Clestra Hardware"는 문서로 바꾼 뒤 지웠다 [source: session-project | as-of: 2026-12-07]
- DHS와 다른 문서라 [[doctype-selection-library]], Project 안 코드 중복 금지 규칙, SO·PBM 연결을 건드리지 않고 OC 값은 글 그대로 읽기 전용으로 둔다; OC는 더 바뀌지 않는 데이터라 한 번 옮기고 동기화하지 않는다 [source: session-project | as-of: 2026-12-07]
- Y/N 항목(검정색, AL 케이스, FGD 테이프, 공급처 등)도 사양으로 넣었고, 원본 SO의 하드웨어 표는 건드리지 않았다 [source: session-project | as-of: 2026-12-07]

## 원천 데이터와 건수
- CONFLICT: One Clestra SO HW 행 11,045개에서 5,377건을 [[clea]] 이름으로 만들었고, One Clestra SO·One Clestra SO HW 자체는 건드리지 않았다. [source: session-one-clestra | as-of: 2026-12-07]
- CONFLICT: 원천: One Clestra SO HW 11,046행(SO 6,293건), One Clestra SO 9,338건 중 9,336건이 Project에 연결돼 Project 2,184개의 사양을 찾을 수 있다; 행마다 도어 코드(예: SW-P-02)와 Handle, Mortise, Key Cylinder, Door Closer, Hinge 등 값이 있다 [source: session-project | as-of: 2026-12-07]
- 묶음 결과: 예측 5,315건(리포트 기준) → 실제 Project + 도어 코드 + 사양 값이 모두 같은 것을 묶어 5,377건; 예: `PROJ-1V6-11645-000-001`은 90행이 10건 [source: session-project | as-of: 2026-12-07]

## 회사 구분과 권한
- 처음 만들었을 때는 회사 정보가 없어 영업·디자인·감사 권한이 있는 81명이 모든 회사의 하드웨어 사양을 볼 수 있었고, 그중 46명은 한국 주문을 볼 수 없는 사람이었다(One Clestra 세션 지적). [source: session-one-clestra | as-of: 2026-12-07]
- 또 [[role-kc-auditor]]에게 엑셀 내보내기가 열려 있었다(원래 감사인은 보기·인쇄·보고서만). [source: session-one-clestra | as-of: 2026-12-07]
- 같은 날 수정: 읽기 전용 `company` Link 필드(ignore_user_permissions=0)를 더해 각 문서의 SO 회사로 채웠다(문서마다 SO 회사가 하나이고 5,377건 모두 Project.company와 일치). [source: session-one-clestra | as-of: 2026-12-07]
- 회사별 건수: China 2,075, Korea 1,729, Singapore 799, Hong Kong 437, Japan 337; 빈 회사 0. [source: session-one-clestra | as-of: 2026-12-07]
- HK 전용 사용자는 437건(HK만), Korea 전용 사용자는 1,729건(Korea만)이 보여 One Clestra SO 목록과 같은 범위임을 확인했다. [source: session-one-clestra | as-of: 2026-12-07]
- KC Auditor 권한은 `update_permission_property`로 read/report/print, export=0으로 바꿨다. [source: session-one-clestra | as-of: 2026-12-07]
- 일반 사용자는 읽기만 가능하고 새로 만들기 버튼이 없다; 볼 수 있는 역할은 One Clestra SO와 같은 Sales·Design 역할과 KC Auditor다 [source: session-project | as-of: 2026-12-07]
- 모든 회사가 서로의 하드웨어 사양을 보게 할지는 사용자 지시가 있을 때까지 회사별 구분을 유지한다. [source: session-one-clestra | as-of: 2026-12-07]

## 화면
- One Clestra SO 링크가 Project 이름(link title)으로 보여 모든 SO가 같은 이름으로 보이던 문제를 이 문서의 화면·목록에서 SO 번호로 보이게 고쳤다 [source: session-project | as-of: 2026-12-07]

## 변경 이력과 운영
- 커밋 60ba6331(2026-12-07, `main`에 push)에 `one_clestra/doctype/oc_hardware_spec`·`oc_hardware_spec_so` 폴더가 들어갔다 [source: session-project | as-of: 2026-12-07]
- 60ba6331: OC Hardware Spec(One Clestra, 이름 OCHW-#####) 신규 — One Clestra SO Hardware 탭을 Project + 도어 단위로 옮긴 스펙 문서, Project Connections의 Specs 칸에 DHS와 함께 표시 [source: repo-git-log-part2 | as-of: 2026-12-07]
- 2026-12-08 One Clestra SO와 OC Hardware Spec이 [[clea]]가 읽을 수 있는 문서 목록에 들어가, 옛 One Clestra 프로젝트의 HW 질문에도 Clea가 답한다 [source: session-project | as-of: 2026-12-08]
