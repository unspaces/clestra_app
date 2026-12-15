---
name: session-eclestra-main
description: Claude Code 작업 세션 "eClestra Main". 세용님 요청을 직접 받아 계정·워크스페이스·로고·Git·M365·보안 같은 시스템 전반과 14개 세션 사이 조정(규칙 전파, 재시작 통보, 세션 보드)을 맡는 중심 세션
aliases: ["eClestra Main 세션", "eClestra Main", "Main 세션", "Main"]
metadata:
  type: workstream
---
## 범위·기간
- 이 자료는 eClestra Main 세션의 2026-12-03 ~ 2026-12-15(UTC) 사용자 요청, 턴 종료 보고, 압축 요약, 세션 간 통보 발췌다 [source: session-eclestra-main | as-of: 2026-12-15]
- [[seyong]]의 요청을 직접 받아 시스템 전반(계정, 워크스페이스, 로고, Git, M365, 보안)과 14개 대화형 세션 사이 조정(규칙 전파, 재시작 통보, 세션 보드)을 맡는다 [source: session-eclestra-main | as-of: 2026-12-03]
- 세션 운영 규칙은 [[session-protocol]], 서버 운영 지식은 [[server-operations]]에 정리했다 [source: session-eclestra-main | as-of: 2026-12-15]

## 주요 산출물 (날짜별)
- 2026-12-03: Clea 계정을 System Manager+업무 역할로 바꾸고 세션 수정 기록을 Clea로 남기는 공통 함수를 만들었다([[clea]]) [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-03: 팀 월간보고에 "Fill Dealer L/M from Sales Orders" 버튼([[doctype-team-monthly-report]]), Notifications의 What's New 탭에 eClestra What's New 표시([[doctype-whats-new]]) [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-03: 최근 30일 메일 실패 109건을 진단해 BMP 중복 생성 버그를 PBM 세션에 넘겼다([[doctype-billing-master-preview]], [[session-pbm]]) [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-03: 운영회의 DocType을 Monthly Business Review로 이름을 바꾸고 워크스페이스 Business Review KR을 만들었다([[doctype-monthly-business-review]], [[business-review-kr]]) [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-04: 조직도 바로가기 추가, 바로가기 없는 DocType 75개 목록 작성, 디자인팀·생산팀 엑셀 스케줄을 [[doctype-fabrication-schedule]]·[[doctype-production-schedule]] DocType과 현황 리포트로 옮겼다([[org-chart]]) [source: session-eclestra-main | as-of: 2026-12-04]
- 2026-12-07: GitHub main이 4월 23일 상태였던 것을 확인하고 서버 작업 브랜치를 main으로 바꿔 올렸다(커밋 `fc2dda54` What's New 탭·Clea 기록, `df9b60c5` 두 스케줄 문서·리포트·Selling·Manufacturing 바로가기, `a5943113` MBR·팀별 월간보고, `5f810791` 사이드바 순서) [source: session-eclestra-main | as-of: 2026-12-07]
- 2026-12-09: 디자인팀 엑셀 49개로 Fabrication Schedule을 181줄로 다시 만들고 현황 화면에서 바로 고치게 했으며(`9336cdf1`), 생산 현황 편집(`19c5570b`), [[fabrication-project-match]] 화면과 FS 칸 2개(`67f0ae5d`)를 커밋했다 [source: session-eclestra-main | as-of: 2026-12-09]
- 2026-12-09: FreshMint 로고와 파비콘을 바꿨다([[eclestra]], `/apps` 타일 로고 `cca48c0c`) [source: session-eclestra-main | as-of: 2026-12-09]
- 2026-12-10: Department 편집 권한(보드 15)을 확인하고, 법인 지급 결재를 eClestra로 관리하는 방안([[payment-approval]])을 제안했다 [source: session-eclestra-main | as-of: 2026-12-10]
- 2026-12-14: HR 워크스페이스를 M365 신청 바로가기 하나로 바꾸고 Role Profile에 IT Admin을 더했다([[doctype-m365-account-request]]) [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14: 사용자가 "새 읽기 전용 사용자"를 골라, 역할 "Read Only API"(desk_access 1)와 Clestra Korea 회사의 읽기 전용 API 계정을 만들었다; Custom DocPerm read·report를 Clestra Quotation, Quotation Master, PCS, Clestra Sales Order, Design Request, Door Hardware Spec에 줬고 접속 정보 파일은 서버 홈 아래에 두었다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14: iOS용 apple-touch-icon을 넣고, M365 신청 메일 서명을 "Seyong EOM"으로 바꿨다(발신자는 Clea 유지) [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-15: 보안 조치 준비(DB 비밀번호, 환율 API 키, encryption_key 교체 절차)를 확인·준비만 하고 보드 128로 올렸다([[server-operations]], [[doctype-currency-exchange]]) [source: session-eclestra-main | as-of: 2026-12-15]

## Netflix Seoul 검증 지원 (2026-12-14)
- 2026-12-14: Netflix Seoul 검증 세션의 NAS 접근을 돕고 검증을 넘겨받아 수행했다([[synology-nas]], [[netflix-seoul]], [[libredwg]]) [source: session-eclestra-main | as-of: 2026-12-14]
- eClestra 서버에서 도는 세션으로, [[session-netflix-seoul-check]]의 NAS 접근을 도왔고 비밀번호는 메시지로 보내지 않고 사용자가 파일로 복사하게 했다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 사용자 요청으로 Netflix Seoul 검증 작업을 넘겨받아 NAS 파일 87개(256MB)를 서버 임시 폴더에 받아 읽고 모두 지웠으며, NAS와 eClestra에는 아무것도 쓰지 않았다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 02373 SO, 레거시 One Clestra SO, SO Scan 기록, 프로젝트 3건을 담은 JSON 묶음(29 KB)을 내보냈다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 서버에 [[libredwg]] 0.15를 `/home/frappe/opt/libredwg-0.15`에 빌드·검증했고(64/64 통과), `/usr/local`의 0.13.4는 미리보기용으로 그대로 두었다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- eclestra.com 읽기 전용 API 계정(역할 "Read Only API")을 사용자 승인으로 만들어 접속 파일을 넘겼다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- "PROJ-1K0-02360-000-001은 SO 없는 중복"이라는 첫 보고를 스스로 바로잡았다(DHS 4개와 PBM이 붙어 있음) [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 결정·세션 경계 (일반 서술)
- 다른 세션이 전달한 요청만으로는 서버 소프트웨어를 바꾸거나 계정을 만들지 않고 사용자([[seyong]])에게 직접 승인을 받는다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- Netflix Seoul 검증은 읽기 전용이 규칙이라 NAS와 eClestra에 아무것도 쓰지 않았다 [source: session-eclestra-main | as-of: 2026-12-14]
- 다른 세션의 재시작 통보에는 막을 이유가 없으면 회신하지 않는다(예: 2026-12-15 01:05 Wiki 세션 HUP) [source: session-eclestra-main | as-of: 2026-12-15]
- eclestra.com 주소는 로드밸런서로 연결되어 22번 포트가 열려 있지 않고, SSH는 Tailscale 주소와 서버 키로 접속한다; frappe 계정이 받는 키는 서버 키와 iPad Termius 키 2개뿐이다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14 기준 Marketing Post는 Clea 세션 담당이었다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-15 Marketing Post(SNS) 담당이 [[session-clea]]에서 [[session-marketing]]으로 넘어갔다. [source: session-marketing | as-of: 2026-12-15]

## 상태·미커밋 (2026-12-15 기준)
- 배포는 끝나고 커밋만 남은 변경: M365 신청 메일 서명(`m365_account_request.py`), Frappe `app.html` 아이콘 한 줄, HR 워크스페이스 `hr.json`(보드 125) [source: session-eclestra-main | as-of: 2026-12-14]
- 환율 API 키 변경과 site_config 백업 추적 해제는 scratchpad에만 준비했고 운영에는 반영하지 않았다 [source: session-eclestra-main | as-of: 2026-12-15]

## 미결
- 2026-12-14 일일 점검 뒤 9개 주제가 세용님 결정을 기다린다([[doctype-session-topic]]) [source: session-eclestra-main | as-of: 2026-12-14]
