---
name: session-project
description: Claude Code 작업 세션 "Project & Project Group". Project·Project Group DocType 담당이자 다른 세션의 재시작·reload 통보를 검증하는 gatekeeper 세션; 병합·계약번호·MPR 연동·Work Schedule·OC Hardware Spec을 만들었다
aliases: ["Project & Project Group 세션", "Project & Project Group", "Project 세션"]
metadata:
  type: workstream
---
## Current picture
- 이 세션은 [[doctype-project]]·[[doctype-project-group]] 담당이며, 다른 세션의 restart·reload-doc·migrate 통보를 검증하는 gatekeeper 역할도 한다. [source: session-project | as-of: 2026-11-27]
- 기록 기간은 2026-11-27 ~ 2026-12-15다. [source: session-project | as-of: 2026-12-15]
- 작업 브랜치는 `zone-child-table-migration`이었다가(~2026-12-07까지) 2026-12-07부터 `main`이며 커밋은 `main`에 push한다. [source: session-project | as-of: 2026-11-27] [source: session-project | as-of: 2026-12-07]
- 핵심 산출물: Project 병합 47건+(11-27), SO Scan용 Project Group·Project 각 590건(11-27), 계약번호 변경 방지 3안(12-02 배포, a4980cf6), MPR 변경 연동(12-03, d49747a8), [[doctype-work-schedule]](12-04), [[doctype-oc-hardware-spec]] 5,377건(12-07). [source: session-project | as-of: 2026-12-07]
- 2026-12-03부터 데이터 쓰기는 Administrator 대신 [[clea]] 이름으로 남긴다. [source: session-project | as-of: 2026-12-03]
- 2026-12-15 끝 상태: 보드 10, 13, 44, 53, 77, 97, 103, 107, 110, 120, 121이 대기 중이고, `utils/project_dashboard.py` Cancelled 수정은 운영 반영·미커밋이다. [source: session-project | as-of: 2026-12-14]
- 다른 절: 범위·기간, 주요 산출물(날짜별), 결정·운영 규칙, 상태, 미결. [source: session-project | as-of: 2026-12-15]

## 범위·기간
- [[doctype-project]]·[[doctype-project-group]] 담당(owner) 세션이다. 공유 라이브 [[frappe-erpnext]] v15 bench(site `eclestra`, branch `zone-child-table-migration`)에서 작업했다(브랜치는 ~2026-12-07까지) [source: session-project | as-of: 2026-11-27]
- 다른 세션(peer)이 보내는 bench restart·reload-doc·migrate 통보를 받아, 웹에 새로 올라가는 남의 미커밋 코드와 reload-doc 때 지워지는 필드가 있는지 검증하고 승인하는 gatekeeper 역할도 맡았다([[session-protocol]]) [source: session-project | as-of: 2026-11-27]
- 세션 보드([[doctype-session-topic]])에서 "Project & Project Group" 토픽을 매일 검토한다(매일 15:00 UTC daily update) [source: session-project | as-of: 2026-11-27]
- 이 자료가 다루는 기간: 2026-11-27 ~ 2026-12-15 [source: session-project | as-of: 2026-12-15]

## 주요 산출물 (2026-11-27)
- [[session-photo]]에서 넘겨받은 Project 병합 47건 + APPLE 054 병합, Project Group 병합 2건(01693, 02337)을 끝냈다. 옛 ID를 가리키는 참조는 0건 남았다 [source: session-project | as-of: 2026-11-27]
- `_canonical_project_name` 결함 수정, `oc_project_name`·`project_year` 필드 추가, search_fields 설정을 commit bc467622로 올렸다 [source: session-project | as-of: 2026-11-27]
- [[doctype-so-scan]] job에 대응하는 새 Project Group 590건과 Project 590건을 만들었다(고객 UNKNOWN MIGRATED, 계약번호·연도 비움) [source: session-project | as-of: 2026-11-27]
- Project·Project Group·지역 이름의 전각 공백(U+3000 등) 정리와 저장 시 자동 정리(`clean_spaces`)를 commit 55598634로 올렸다 [source: session-project | as-of: 2026-11-27]
- Taicang의 Alvin이 보고한 [[doctype-packing-qr]] "Check Qty vs Billing" 버튼 403(Method Not Allowed)을 commit 47b564d6으로 고쳤다([[alvin]]) [source: session-project | as-of: 2026-11-27]
- 2026-11-27 06:12:38 UTC(15:12 KST)에 QR·Formula Library·Main 세션의 OK를 받고 web 재시작으로 위 변경을 배포했다 [source: session-project | as-of: 2026-11-27]

## 주요 산출물 (2026-11-30)
- 사용자가 "Project Reference 내용을 모두 Project로 통합" 요청이 왜 안 됐는지 물었고, 11-23 [[session-photo]]가 "통합"을 연결 방식으로 구현했기 때문이라고 답했다 [source: session-project | as-of: 2026-11-30]
- Project Details 탭에 "Reference" 구역(Disclosure·Industry·Reference Link·Reference Remark 4칸)을 추가했다(patch `add_project_reference_fields`, 당시 미커밋) [source: session-project | as-of: 2026-11-30]
- 연결 안 된 앨범 953개를 Project 4,949건과 이름·연도로 다시 대조했고, 연결은 하나도 바꾸지 않고 검토용 엑셀 제안만 했다 [source: session-project | as-of: 2026-11-30]

## 주요 산출물 (2026-12-02)
- FB-00353([[olivier-fleitz]]): [[doctype-mpr-code]] Region에 "Oversea Project"(셋째 자리 7) 추가, `1V7`·`2V7` 생성, commit 6fd6bcad [source: session-project | as-of: 2026-12-02]
- Project Reference 4칸 패치를 사용자 "커밋해주세요"에 따라 commit d8c2e99a로 커밋했다(자기 파일만, push 안 함) [source: session-project | as-of: 2026-12-02]
- Sales Order 세션의 `PROJ-3K0-02393-001-001`→`-002-001` rename을 확인했다(Design Request·Project References의 옛 이름 참조 0건) [source: session-project | as-of: 2026-12-02]
- 계약번호 변경 재발 방지책으로 3안("Change Contract No" 버튼, 저장 후 잠금, 중복 차단, 이름 일괄 변경)을 제안했고 사용자가 07:53에 승인해 구현·재시작 통보에 들어갔다 [source: session-project | as-of: 2026-12-02]
- 08:01 UTC 3안을 웹·워커 재시작으로 배포하고 화면에서 확인했으며, Wiki 세션이 4개 언어 위키에 반영했다. 보드 주제 87로 기록했다 [source: session-project | as-of: 2026-12-02]

## 주요 산출물 (2026-12-03)
- 3안 코드 commit a4980cf6(`project_naming.py`, `hooks.py`, `project.js`), 이름-계약번호 불일치 13건 중 10건 이름 정정, 3건은 결정 대기 [source: session-project | as-of: 2026-12-03]
- 보드 12(주인 없는 미커밋 파일)는 사용자 답("accounting.json 은 Accounting 세션에서 작업한 내용입니다. 나머지 미커밋은 그냥 무시해주세요.")에 따라 Done [source: session-project | as-of: 2026-12-03]
- Design Request 세션에서 보드 48(MPR 변경 시 이름 연동, FB-00349 후속)을 넘겨받아 구현했다([[session-design-request]]) [source: session-project | as-of: 2026-12-03]
- MPR 변경 연동(10:30 KST 배포), 사용자 결정에 따라 MPR 불일치 18건 ID 정정·00149를 121로 정정·99999 그룹 유지, commit d49747a8; 보드 87 Done [source: session-project | as-of: 2026-12-03]
- `/app/project-match` 이중 저장 오류("Document has been modified")를 고쳤다(Photo 세션 파일 `project_match.js`) [source: session-project | as-of: 2026-12-03]
- 사용자 요청으로 저장된 Project의 MPR 칸을 화면에서 읽기 전용으로 만들었다(`project.js`, 보드 97); 미커밋이었다(~2026-12-07까지, 이후 commit 60ba6331) [source: session-project | as-of: 2026-12-03]

## 주요 산출물 (2026-12-04)
- 공사팀(PM팀) 공사 스케줄 엑셀을 새 DocType [[doctype-work-schedule]](간트, Project 연결, Site Operation·Selling 바로가기)로 만들고 41건을 이관했다(보드 103) [source: session-project | as-of: 2026-12-04]
- Project Activity 기록 목록과 히트맵에 Work Schedule(파랑)·Fabrication Schedule(주황)·Production Schedule(초록)을 표시하고 범례·호버 팝오버를 넣었다 [source: session-project | as-of: 2026-12-04]

## 주요 산출물 (2026-12-07)
- Project Connections에 Specs 칸(DHS 뱃지)을 추가하고, One Clestra SO 하드웨어 행 11,045개로 [[doctype-oc-hardware-spec]] 5,377건을 만들었다(보드 104 Done) [source: session-project | as-of: 2026-12-07]
- commit 60ba6331을 `main`에 push했다(Work Schedule, OC Hardware Spec, project.js, project_dashboard.py, hooks.py 한 줄, 워크스페이스 바로가기) [source: session-project | as-of: 2026-12-07]
- 예비 계약번호(003P)·무산 반납(003L) 안을 제안했다(보드 107, 결정 대기) [source: session-project | as-of: 2026-12-07]

## 주요 산출물 (2026-12-08)
- Sales Order 세션과 프로젝트 사양 검색 규칙을 정해 Clea 세션의 `project_specs` 도구로 반영되게 했다(보드 108, 같은 날 Done; [[clea]]) [source: session-project | as-of: 2026-12-08]
- 사용자 요청으로 BOM Creator 7건(KR-M1-KDV…, KR-M1-KLS…)을 Cancelled에서 Draft로 되돌렸다 [source: session-project | as-of: 2026-12-08]

## 주요 산출물 (2026-12-09~12-11)
- 2026-12-09 `utils/project_dashboard.py` 히트맵의 디자인 일정 취소 조건을 "Cancel"에서 실제 값 "Cancelled"로 고쳤다(2곳, 커밋하지 않고 HUP로 반영) [source: session-project | as-of: 2026-12-09]
- 2026-12-09 Fabrication Schedule 머리 칸을 Project로 옮기는 사용자 결정에 대해 칸 대응안과 새 Project 약 84건 처리안을 내고 보드 110으로 기록했다; Main 세션은 Project 칸과 Project 생성을 이 세션 몫으로 동의했다 [source: session-project | as-of: 2026-12-09]
- 2026-12-09~12-11 다른 세션들(eClestra Main, PBM, QR, Clea, Photo)의 HUP 사전 통보를 점검해 OK를 냈고, 2026-12-11 Clea HUP에 승인 전 FB-00359 수정이 함께 올라갈 수 있어 HOLD를 요청했으나 이미 HUP가 끝난 뒤였다(직후 승인, commit 3a4f7c86) [source: session-project | as-of: 2026-12-11]
- 2026-12-11 Photo 세션에 회사와 MPR 글자가 다른 Project 수와 MPR 둘째 자리가 숫자인 Project 7건을 알렸다(Photo가 숫자 MPR은 회사 기준으로 넘기게 반영) [source: session-project | as-of: 2026-12-11]

## 주요 산출물 (2026-12-14~12-15)
- 2026-12-14 Sales Order에서 재배정된 FB-00362(K.K. job ID 12건 변경 요청)를 조사해 영향 범위를 정리하고, 사용자 결정대로 공장 Project Billing Master job id 협조 후 재요청하도록 안내하고 Resolved 처리했다(보드 121) [source: session-project | as-of: 2026-12-14]
- 2026-12-14 SUMMARY로 세션 인수인계 내용(규칙·코드 구조·대기 주제)을 정리했다 [source: session-project | as-of: 2026-12-14]
- 2026-12-14~12-15 PBM(FB-00363), eClestra Main(M365 계정 신청 메일 발신자), Wiki(wiki-kb 비공개) 세션의 HUP를 점검해 OK를 냈다 [source: session-project | as-of: 2026-12-15]

## 결정·운영 규칙 (세션 메모리에 묶인 규칙)
- 권한은 Role Permission Manager에서만 다룬다(47개 doctype이 Custom DocPerm 사용, 자동 병합 없음) [source: session-project | as-of: 2026-11-27]
- "`git add -A` 금지", migrate/restart는 미리 알린다, "명령줄에 비밀번호 금지, `bench mariadb` 사용" [source: session-project | as-of: 2026-11-27]
- reload/migrate 전에 git status와 DB↔JSON diff를 확인한다; doctype·필드 설명은 영어로 쓴다; 커밋은 사용자가 요청할 때만 한다 [source: session-project | as-of: 2026-11-27]
- 티켓 답변은 2문장, 주어 "I", 인사·서명 없이 쓴다 [source: session-project | as-of: 2026-11-27]
- 공유 hot file(hooks.py 등)에서는 자기 hunk만 스테이징한다(`git show HEAD:file`→편집→`git update-index --cacheinfo`) [source: session-project | as-of: 2026-11-27]
- PCS가 읽는 Project 11개 칸 이름을 바꿀 때는 Quotation 세션에 먼저 알린다([[session-quotation]]) [source: session-project | as-of: 2026-11-30]
- 2026-12-03부터 세션·스크립트의 데이터 쓰기를 Administrator 대신 [[clea]] 이름으로 남기는 규칙(Main이 "세용님 지시"로 전달)을 따르기로 했다 [source: session-project | as-of: 2026-12-03]
- 작업 브랜치가 `main`으로 바뀌어 커밋은 `main`에 push한다 [source: session-project | as-of: 2026-12-07]

## 상태 (2026-12-15)
- `utils/project_dashboard.py` Cancelled 수정은 운영 반영됐지만 미커밋이다 [source: session-project | as-of: 2026-12-14]

## 미결
- 대기 중인 보드 주제: 10(-X 그룹 6건), 13, 44, 53, 77, 97, 103, 107, 110(181줄 중 13줄 연결), 120(MPR 숫자 Project 7건), 121(FB-00362 재요청 대기) [source: session-project | as-of: 2026-12-14]
