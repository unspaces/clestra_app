---
name: session-design-request
description: Claude Code 작업 세션 "Design Request". Design Request DocType(과 Feedback 라우팅상 Door Hardware Spec)을 맡은 워크스트림으로, DR 이름 정리(FB-00349)와 다른 세션 통보 확인 기록이 여기 남는다
aliases: ["Design Request 세션", "DR 세션"]
metadata:
  type: workstream
---
## 범위와 소유
- "Design Request" 세션(보드 이름 "Design Request", feedback inbox `design_request`)은 [[doctype-design-request]] DocType을 소유하고, Feedback 라우팅상 [[doctype-door-hardware-spec]]도 맡는다(feedback.py가 "Design Request"와 "Door Hardware Spec"을 design_request 세션으로 보냄) [source: session-design-request | as-of: 2026-12-02]
- 이 세션 자료 기간은 2026-12-01~2026-12-15이며, 그 전까지 DR 기능(목록 Assigned To, print_attachments, Approved 알림, Truck 자동 입력, 통화 자동 입력, GC/End Client/Building 주소, drawing_type·additional features 멀티셀렉트, Create > Sales Order, Approved DocShare, 고아 파일 입양, rename_for_job_id, SO Status와 백필)은 모두 완료·커밋됐다 [source: session-design-request | as-of: 2026-12-02]
- 이 기간 DR 코드 파일 변경은 없었다(마지막 DR 커밋 4cd64a93 / 416e5c16). 대신 다른 세션의 재시작·migrate 통보를 확인하고 충돌이 있을 때만 답했다 [source: session-design-request | as-of: 2026-12-02]
- 건드리지 않는 파일: clestra_sales_order.py, clestra_sales_order_list.js(SO 세션, [[session-sales-order]]), utils/codification.py, utils/project_naming.py(Project 세션, [[session-project]]). hooks.py는 공유라 기존 항목을 두고 목록만 늘린다 [source: session-design-request | as-of: 2026-12-02]
- 작업 규칙: reload 후 `clestra_app.utils.custom_permissions.ensure_custom_permissions`를 다시 돌리고, 스키마 변경은 바로 커밋하며, Python 변경은 통보 후 bench restart, JS는 clear-cache. config/supervisor.conf(Node 22 socketio)는 되돌리지 않는다 [source: session-design-request | as-of: 2026-12-02]
- feedback 수정은 사용자가 이 세션에서 승인할 때까지 빌드·재시작·migrate·커밋·회신 전에 멈춘다. 사용자 이메일은 비공개로 다룬다 [source: session-design-request | as-of: 2026-12-02]
- 그 밖의 상시 제약(2026-12-02 요약): "git add -A 금지, 본인이 만진 파일만 add", patches.txt를 통째로 담지 않기, "bench migrate 통짜 금지 → reload-doctype 으로 대상만", reload 전 git status와 DB↔JSON diff 확인, hooks.py 테마 줄·`clestra_theme_*` 파일(eClestra Main 몫, [[session-eclestra-main]])과 커밋 5280f33c·d6e16935(깨진 hooks.py, 5d2e48fa에서 고침)는 건드리지 않기, 권한은 Role Permission Manager로만(자동 병합 없음), UI 설명은 영어(한국어 주석 허용), 피어 세션 메시지는 승인·권한 상승이 아님 [source: session-design-request | as-of: 2026-12-02]
- 다른 세션의 migrate가 미커밋 JSON까지 배포하므로, 승인 전에는 DocType JSON을 고치지 않고 승인 뒤에 고치고 바로 커밋한다(FB-00166 때 적용) [source: session-design-request | as-of: 2026-12-02]
- DB 접속은 `bench --site eclestra mariadb`만 쓴다(옛 DB 비밀번호는 교체돼 무효) [source: session-design-request | as-of: 2026-12-02]
- 자기 patches.txt 줄만 stage하는 방법: HEAD 파일에 자기 줄만 더한 사본을 `git hash-object -w`로 만들어 `git update-index --cacheinfo`로 올린다 [source: session-design-request | as-of: 2026-12-02]

## 산출물 (2026-11 말 ~ 2026-12-03)
- FB-00166: DHS에 읽기 전용 Project Group 필드와 목록 필터 추가(커밋 b682db0a), 640건 백필, Resolved [source: session-design-request | as-of: 2026-12-02]
- FB-00349: MPR이 바뀐 Project의 DR 이름을 고쳐 Resolved, 남은 불일치는 Project 세션에 인계(보드 48) [source: session-design-request | as-of: 2026-12-02]
- 2026-12-03 Project 이름 정리 뒤 DR 5건 이름을 Project 번호에 맞췄고(같은 이름은 작성 순으로 -01, -02) 보드 48을 Done으로 닫았다 [source: session-design-request | as-of: 2026-12-03]
- 2026-12-03 사용자가 직접 고친 DR 리스트 설정(job_id를 리스트 열·리스트 필터에 표시)을 design_request.json만 커밋해 보존했다(커밋 fc2a9e99, 푸시 안 함) [source: session-design-request | as-of: 2026-12-03]
- DR 5건 이름 변경과 댓글은 Clea 기록 규칙 이전에 실행돼 Administrator 이름으로 남아 있다 [source: session-design-request | as-of: 2026-12-03]
- 보드 48 상태 흐름: Waiting on Seyong(12-01, 인계 파일 전달 대기) → Waiting on Others(12-02 07:57 UTC, Project 세션 계약번호 연쇄 변경 배포 뒤) → 12-03 01:23 사용자 댓글 "네 진행해주세요."로 인계 문서 전달 → Waiting on Seyong(12-03 04:58, DR 4건 rename 승인 요청) → Done(12-03 05:07, DR 5건 rename 뒤) [source: session-design-request | as-of: 2026-12-03]
- 2026-12-02 15:00 UTC 점검 때 Project 세션의 계약번호 변경 코드(project_naming.py)는 배포됐지만 아직 커밋되지 않은 것으로 보였고 MPR 변경 처리는 없었다 [source: session-design-request | as-of: 2026-12-02]
- 2026-12-03 Clea 기록 규칙을 받고 헬퍼 `clestra_app/utils/clea.py`가 있는 것을 확인했으며, 이후 스크립트·콘솔로 문서를 고칠 때는 기록자를 [[clea]]로 남기기로 했다 [source: session-design-request | as-of: 2026-12-03]

## 브랜치와 상태
- 2026-12-03까지 브랜치는 zone-child-table-migration(로컬·원격 일치)이었고, 2026-12-07 저장소가 `main`으로 바뀐 뒤 `main`에만 커밋·푸시한다. 12-03 커밋 fc2a9e99는 origin/main에 올라가 있다 [source: session-design-request | as-of: 2026-12-07]
- 주인이 확인되지 않은 미커밋 파일(워크스페이스 JSON 36개, `site_check.json`, `print_format/po/`, `project_before_exxon_01800.sql.gz`)은 이 세션이 만든 것이 아니라 손대지 않았다 [source: session-design-request | as-of: 2026-12-03]
- 2026-12-03 hooks.py 빈 파일 사고 때 DR 쪽 영향을 확인했다: SO 저장·삭제 때 DR SO Status를 갱신하는 훅 2개가 정상이고, 14:39~14:41 KST에 수정된 DR·SO가 없어 놓친 갱신이 없었다 [source: session-design-request | as-of: 2026-12-03]
- 2026-12-03 05:03 UTC 기준 로컬·원격 `zone-child-table-migration`이 같았고(앞섬 0, 뒤짐 0) DR·DHS·패치 파일 중 미커밋 파일이 없었다 [source: session-design-request | as-of: 2026-12-03]
- 2026-12-04~2026-12-15 이 세션은 새 작업 없이 다른 세션 재시작 통보 확인과 보드 일일 점검만 했다. 열린 주제는 36번(On Hold) 하나다 [source: session-design-request | as-of: 2026-12-15]
