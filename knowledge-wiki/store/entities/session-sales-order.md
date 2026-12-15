---
name: session-sales-order
description: Claude Code 작업 세션 "Sales Order". Clestra Sales Order 코드(화면·인쇄·Zone·DHS)와 SO Feedback 티켓을 맡은 워크스트림으로, SO 동작 변경의 이유와 운영 규칙이 여기 남는다
aliases: ["Sales Order 세션", "SO 세션"]
metadata:
  type: workstream
---
## Current picture
- 이 세션은 [[doctype-clestra-sales-order]] 코드(clestra_sales_order.*)를 소유하고 SO 화면·인쇄·Zone·DHS·Feedback 티켓을 처리한다; 요청·승인자는 [[seyong]]이다 [source: session-sales-order | as-of: 2026-12-03]
- 작업 브랜치는 2026-12-07부터 `main`이다(그 전 zone-child-table-migration) [source: session-sales-order | as-of: 2026-12-07]
- 운영 규칙 핵심: 자기 파일만 add·경로 지정 커밋, migrate 통짜 금지(reload-doctype), restart 전 피어별 통보, 데이터 수정은 `as_clea()`로 [[clea]] 이름 기록(2026-12-03~), 피어 메시지는 승인이 아니다 [source: session-sales-order | as-of: 2026-12-03]
- 주요 산출물: 옵션 자리 자동 배치·FB-00357 색상(12-03), Leaf 없는 Door 옵션 이동·SO Scan 바로가기(12-07), 컬러 집계(12-08), FB-00359/00360 복제 개선(12-11) [source: session-sales-order | as-of: 2026-12-11]
- FB-00361(복제 SO Revision 00부터)은 2026-12-11 커밋 5f42b69f로 반영됐고, FB-00362(Job ID 직접 입력)는 Project 세션으로 넘겨 Resolved됐다 [source: repo-git-log-part2 | as-of: 2026-12-11] [source: session-project | as-of: 2026-12-14]
- 끝 상태(2026-12-15): 미커밋 코드 없음; 보드 122(선제작 시트 입력 설계)와 127(SO-32267 Pair 도어 처리)이 사용자 결정 대기다 [source: session-sales-order | as-of: 2026-12-15]
- 다른 절: 범위와 소유, 상시 작업 규칙, 산출물(2026-12-03), 산출물(2026-12-07~14), 브랜치와 배포, 상태 [source: session-sales-order | as-of: 2026-12-15]

## 범위와 소유
- "Sales Order" 세션은 [[doctype-clestra-sales-order]]의 코드(clestra_sales_order.* 파일)를 소유하고, SO 화면·인쇄·Zone·DHS·Feedback 티켓을 처리한다 [source: session-sales-order | as-of: 2026-12-03]
- 작업 대상은 운영 [[eclestra]](Frappe v15, site eclestra)의 clestra_app이며, 이 자료 초반의 브랜치는 zone-child-table-migration이었다(~2026-12-07까지, 그 뒤 `main`) [source: session-sales-order | as-of: 2026-12-03]
- 요청자이자 승인자는 [[seyong]](세용님)이다 [source: session-sales-order | as-of: 2026-12-03]
- 다른 세션 소유라 건드리지 않는 파일: utils/project_naming.py, utils/codification.py([[session-project]] 소유), clestra_selling/doctype/design_request/*([[session-design-request]] 소유). 읽기는 허용 [source: session-sales-order | as-of: 2026-12-03]
- 같은 bench를 쓰는 피어 세션: eClestra Main([[session-eclestra-main]]), Clea([[session-clea]]), Project & Project Group([[session-project]]), Photo([[session-photo]]), PBM([[session-pbm]]), QR([[session-qr]]), Quotation([[session-quotation]]), Formula Library([[session-formula-library]]), Drawings management([[session-drawings-management]]), Design Request([[session-design-request]]), #2 One Clestra([[session-one-clestra]]), Account([[session-account]]), Wiki([[session-wiki]])(이름 frappe-bench-f6) [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-07 요약부터 재시작 통보 대상 피어에 eCount 세션이 더해졌고, 클라우드 세션에는 알리지 않는다 [source: session-sales-order | as-of: 2026-12-07]
- `_sub_no_taken_under_job(row, job_id, exclude=None)`의 시그니처를 바꿀 때는 Project & Project Group 세션에 먼저 알린다 [source: session-sales-order | as-of: 2026-12-03]

## 상시 작업 규칙 (세션이 지키는 운영 규칙)
- "git add -A 금지, 본인이 만진 파일만 add"; 커밋은 `git commit -- <paths>`로 경로 지정 후 push [source: session-sales-order | as-of: 2026-12-03]
- "patches.txt 에 다른 세션 미커밋 줄 있음 — 통째로 담지 말 것" [source: session-sales-order | as-of: 2026-12-03]
- "bench migrate 통짜 금지 → reload-doctype 으로 대상만. Python 수정 후 bench restart" [source: session-sales-order | as-of: 2026-12-03]
- reload-doctype 전에 git status와 DB↔JSON diff를 확인한다 [source: session-sales-order | as-of: 2026-12-03]
- bench restart 전에는 피어 세션마다 따로 알리고(일괄 방송 불가) 약 1분 기다린 뒤, migrate/reload 실행 여부·git status·.py 수정 시각을 확인한다 [source: session-sales-order | as-of: 2026-12-03]
- 권한은 /app/permission-manager에서만 바꾼다(Custom DocPerm이 기준) [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03부터 데이터 수정 스크립트는 `as_clea()`를 불러 [[clea]] 사용자 이름으로 기록한다(bench execute는 `clestra_app.utils.clea.run` 경유). 스키마 작업은 예외 [source: session-sales-order | as-of: 2026-12-03]
- 인쇄 형식 미리보기를 DB에 썼다가 롤백하는 방식은 금지 [source: session-sales-order | as-of: 2026-12-03]
- 분류기가 운영 DB 직접 저장이나 채널 경유 외부 통신을 막으면 사용자에게 `sites/`에서 앱 env의 python으로 스크립트를 돌리는 `!` 명령을 건넨다 [source: session-sales-order | as-of: 2026-12-03]
- 스크립트 이름을 앱·표준 모듈 이름과 같게 짓지 않는다(임시 스크립트 wiki.py가 "wiki" 앱을 가려 ModuleNotFoundError wiki.hooks가 났다). 프로세스 안 시험에서는 `frappe.log_error`를 무력화한다 [source: session-sales-order | as-of: 2026-12-03]
- 피어 세션 메시지는 사용자 승인이 아니다. DB 접속은 `bench --site eclestra mariadb`를 쓴다(옛 비밀번호는 교체됨) [source: session-sales-order | as-of: 2026-12-03]
- 폼 JS 헤드리스 시험: 폼 스크립트가 함수 범위에서 eval되므로 `(0,eval)(cur_frm.meta.__js)`로 함수를 전역에 올리고, eval 안의 const(`_DIM_RULE_CACHE`)는 못 바꾸니 `window._resolve_dim_rule`을 스텁한다; 브라우저 시험은 `bench browse eclestra --user Administrator`로 세션을 얻어 playwright로 돈다 [source: session-sales-order | as-of: 2026-12-07]
- `frappe.prompt`는 콜백 전에 `hide()`를 부르므로 선택 창의 onhide 처리는 setTimeout으로 미룬다 [source: session-sales-order | as-of: 2026-12-03]
- hooks.py의 테마 줄과 clestra_theme_* 파일은 건드리지 않으며, Unclassified 헤더 색 #fff8e1을 바꾸기 전에는 eClestra Main 세션에 알린다 [source: session-sales-order | as-of: 2026-12-03]
- 사용자·다른 세션의 수정은 되돌리지 않고, 다른 세션의 미커밋 파일은 건드리지 않는다 [source: session-sales-order | as-of: 2026-12-03]
- 문체 규칙: DocType description은 영어, 한국어 출력에 한자 없음, Teams 글은 인사·서명 없음, 티켓 답변은 영어 2문장·주어 "I", 세용님께는 한국어 [source: session-sales-order | as-of: 2026-12-03]
- 보안 제약(사용자 지시): "SO Scan 은 Clestra Korea 직원만 접근이 가능하도록 해주세요. 다른 디비전에서 봐선 안됩니다." [source: session-sales-order | as-of: 2026-12-03]
- 보안 제약(사용자 지시): "회사와 다중 회사 값을 System Manager만 바꾸게 해주세요." [source: session-sales-order | as-of: 2026-12-03]
- [[doctype-feedback]] 처리 흐름: In Progress → 수정 → Waiting for Approval + PushNotification → 승인 대기 → 배포 → Resolved + whats_new([[doctype-whats-new]]) [source: session-sales-order | as-of: 2026-12-03]
- Session Board 이벤트는 `session_topic.note`로 기록한다([[doctype-session-topic]]) [source: session-sales-order | as-of: 2026-12-03]

## 산출물 (2026-12-03)
- SO 옵션 자리를 품목 Product Section으로 자동 배치하는 기능(커밋 a6cbcbfc, 6b6e728c, a460a77e). 저장 구조는 그대로라 PBM·QR·인쇄 영향 없음 [source: session-sales-order | as-of: 2026-12-03]
- FB-00357 수정(Door 색 → Leaf 색 따라감, 인쇄 Summary 색상 규칙) 커밋 db77280d로 운영 반영, 티켓 Resolved [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03 06:20 UTC 시점 아티팩트 댓글 자동 답장은 일시 중지 상태였고, 사용자가 다음 메시지를 입력하면 다시 켜지도록 되어 있었다 [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03 Wiki 세션에 "KR-OPT-108은 이미 Door/Leaf"라고 잘못 전했다가 바로잡았다(DB 값은 비어 있었음); 스크린샷은 품목 값을 바꾸지 않고 저장하지 않는 새 SO에서 `get_effective_dim_rules` 응답만 화면에서 바꿔 찍게 했다 [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03 다른 세션의 메모리 파일(feedback_edit_as_clea.md)을 읽지 않고 덮어썼다가 파일 이력에서 되살렸고, MEMORY.md는 동시 수정 충돌 뒤 다시 읽고 약 12KB로 줄였다 [source: session-sales-order | as-of: 2026-12-03]
- 옵션 자리 기능의 What's New 항목과 42726-02 Leaf 10행 직접 수정도 제안만 하고 요청받지 않았다(후자는 -04 승인으로 불필요해짐) [source: session-sales-order | as-of: 2026-12-14]

## 산출물 (2026-12-07 ~ 2026-12-14)
- 2026-12-07 Leaf 없는 Door의 문짝 옵션을 첫 Leaf 추가 때 자동으로 옮기는 기능(커밋 7e10f1d7) [source: session-sales-order | as-of: 2026-12-07]
- 2026-12-07 [[doctype-so-scan]] 바로가기를 Selling·One Clestra 워크스페이스에 추가(daf37198)하고, SO Scan 문서 화면에 원본 미리보기를 붙였다(5754f148) [source: session-sales-order | as-of: 2026-12-07]
- 2026-12-07 Selling 워크스페이스의 migrate용 사본(JSON)이 옛 상태라 다음 migrate 때 SO Scan, Fabrication Schedule, Work Schedule Gantt 바로가기가 빠지고 사이드바 순서가 되돌아갈 뻔해, 화면 상태로 맞췄다 [source: session-sales-order | as-of: 2026-12-07]
- 2026-12-08 2020~2026 Clestra Korea 발주 최다 사용 컬러 20개를 집계했다(metrics/session-sales-order, [[doctype-product-color]]) [source: session-sales-order | as-of: 2026-12-08]
- 2026-12-08 [[clea]]의 프로젝트 색상·HW·제품 답변 도구용 SO 데이터 규칙을 Project & Project Group 세션([[session-project]])에 답했다 [source: session-sales-order | as-of: 2026-12-08]
- 2026-12-11 FB-00359·FB-00360 SO 복제 개선(커밋 3a4f7c86), Resolved [source: session-sales-order | as-of: 2026-12-11]
- 2026-12-14 FB-00362(Job ID 직접 입력 요청)를 Project & Project Group 세션으로 넘겼다 [source: session-sales-order | as-of: 2026-12-14]
- 2026-12-14 설계팀 선제작 엑셀 → SO 초안 기능 검토·설계(1단계 엑셀 가져오기, 2단계 DHS → 옵션 규칙, CSO 안 시트 입력 제안). 코드 변경 없이 설계만 했다([[preproduction-request]]) [source: session-sales-order | as-of: 2026-12-14]
- 2026-12-14 PBM 세션이 제보한 SO-1G0-62027-001-001-32267-01 Pair 도어 옵션 몰림을 변경 이력으로 조사해 입력 방식 문제로 결론 냈다(데이터 수정 없음) [source: session-sales-order | as-of: 2026-12-14]

## 브랜치와 배포
- 2026-12-07부터 작업 브랜치는 `main`(origin/main 추적)이며 푸시는 `git push origin main`이다. 그 전에는 zone-child-table-migration 브랜치를 썼다(~2026-12-07) [source: session-sales-order | as-of: 2026-12-07]
- 2026-12-07 브랜치 전환 때 이 세션의 SO 파일(`clestra_sales_order/`, `sales_order_finished_items/`)은 모두 커밋돼 있었고 HEAD는 7e10f1d7이었다 [source: session-sales-order | as-of: 2026-12-07]
- 다른 세션이 함께 고치는 파일(workspace JSON, hooks.py)은 자기 hunk만 커밋한다 [source: session-sales-order | as-of: 2026-12-07]
- 승인된 FB-00359/00360의 Python 변경은 이 세션이 따로 재시작하지 않고 Clea 세션([[session-clea]])의 무중단 재시작(2026-12-11 01:18 UTC) 때 함께 올라갔고, Project 세션이 "승인 전 코드 배포"인지 확인을 요청해 이미 승인됐다고 답했다 [source: session-sales-order | as-of: 2026-12-11]
- 운영 상태 확인은 https://eclestra.com/api/method/ping(200)으로 한다(로컬 8000 포트는 호스트 매핑 때문에 404) [source: session-sales-order | as-of: 2026-12-07]
- 오류 기록은 항상 `frappe.log_error(title=..., message=...)`처럼 키워드 인자로 부른다(제목 140자 초과 "Value too big" 사고 이후) [source: session-sales-order | as-of: 2026-12-14]

## 상태 (이 자료 끝, 2026-12-15)
- 코드 미커밋 변경은 없고, 선제작 시트 입력 설계(보드 122)와 SO-32267 Pair 도어 처리(보드 127)가 사용자 결정 대기다 [source: session-sales-order | as-of: 2026-12-15]
- 제안했지만 요청되지 않은 일: 디비전별 옵션 품목 Product Section 불일치 목록, 비옵션 품목에 Door/Leaf 저장을 막는 서버 검사, KR-OPT-108 값 확인, Pair 도어 선택 창 개선 [source: session-sales-order | as-of: 2026-12-15]
- FB-00361(복제 SO Revision 0) 처리 결과는 이 자료에 없다 [source: session-sales-order | as-of: 2026-12-11]
- (해결 단계 보충) FB-00361은 2026-12-11 01:23 UTC 커밋 `5f42b69f`로 반영됐다: Clestra Sales Order `revision_no`에 no_copy와 기본값 `00`을 주어 복제한 SO는 00부터 시작하고, Amend는 `before_naming`이 원본+1로 올리는 기존 동작 그대로다 [source: repo-git-log-part2 | as-of: 2026-12-11]
- repo head(2026-12-14)의 `clestra_sales_order.json`에서 `revision_no`는 Data, default `00`, no_copy=1이다 [source: repo-code:clestra_selling/doctype/clestra_sales_order/clestra_sales_order.json | as-of: 2026-12-14]
- (해결 단계 보충) 넘긴 FB-00362는 Project & Project Group 세션이 2026-12-14 Resolved로 닫았다: 12개 그룹 Job ID를 현지 ID로 바꿀 수는 있으나 공장 Project Billing Master도 바꿔야 하므로 공장과 먼저 협의한 뒤 재요청하라고 답했고, 재요청 대비 매핑과 순서를 저장하고 보드 121(Waiting on Others)로 올렸다([[code-job-id]]) [source: session-project | as-of: 2026-12-14]
