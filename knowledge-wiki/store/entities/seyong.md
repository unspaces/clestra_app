---
name: seyong
description: 엄세용(Seyong EOM). Clestra의 유일한 IT 담당으로 eClestra 변경을 결정·승인하는 사용자이자 각 Claude 작업 세션의 요청자. 대부분의 운영 결정과 승인이 이 사람에게서 나온다
aliases: ["세용님", "Seyong", "세용", "엄세용", "Mr EOM", "Seyong EOM", "Seyong Eom", "Se Yong EOM"]
metadata:
  type: person
---
## Current picture
- 세용은 Clestra의 유일한 IT 담당으로, 현장·해외 요청을 Claude 세션에 전달하고 eClestra 변경을 결정·승인한다 [source: session-qr | as-of: 2026-12-09]
- 호칭: 세션은 "세용님", Taicang 현장(Freddy)은 "Mr EOM"으로 부르며, 메일 서명은 "Seyong EOM", hooks.py `app_publisher`는 "Se Yong EOM"이다 [source: session-qr | as-of: 2026-12-10]
- 세용에게 쓰는 답은 한국어, 한자 없음; 티켓·Teams 메시지는 인사·서명 없이 주어 "I"로 짧게 쓴다 [source: session-qr | as-of: 2026-12-09]
- 2026-12-03부터 세션의 데이터 쓰기는 Administrator가 아니라 [[clea]] 이름으로 기록한다(세용 결정) [source: session-qr | as-of: 2026-12-03]
- 저장소 브랜치는 `main`, 각 세션은 자기 경로만 커밋하고 `git push origin main`, 거절되면 rebase하지 말고 세용에게 알린다 [source: session-qr | as-of: 2026-12-09]
- sudo가 필요한 작업(nginx reload, journal 정리)과 gumi 서버·AWS 콘솔 작업은 세용이 직접 한다 [source: session-drawings-management | as-of: 2026-12-12]
- 원칙: "Oracle DB를 수정할 생각은 없어요. 고유 데이터로 보존돼야 해요." [source: session-one-clestra | as-of: 2026-11-27]
- 원칙: "문서 이름은 사용자가 알기 쉽게 정한 것이므로 그대로 유지하면 됩니다." [source: session-formula-library-part2 | as-of: 2026-12-04]
- 원칙: "IT builds the system; divisions own the content." [source: artifact-ai-adoption-plan | as-of: 2026-11-16]
- 바뀐 결정: 계정 요청 메일 발신자를 본인 계정으로 했다가 2026-12-14 Clea 발신 + "Seyong EOM" 서명으로 되돌렸다 [source: session-pbm | as-of: 2026-12-14]
- 바뀐 결정: 모회사 장부를 별도 사이트로 하자고 했다가 2026-12-02 같은 날 eClestra 사이트에 함께 두는 것으로 번복했다 [source: session-account | as-of: 2026-12-02]
- 2026-12-15 기준 세용 몫으로 남은 일: [[aws-s3]] 보관 버킷 생성(AWS 콘솔)과 [[oc-mirror]] 정리용 sudo 두 줄 [source: session-one-clestra | as-of: 2026-12-15]
- 결정 대기: 보드 100 — PBM이 이미 있는 SO에 BMP 메일을 보내지 않을지(2026-12-14 기준 Waiting on Seyong) [source: session-pbm | as-of: 2026-12-14]
- 결정 대기: Vladimir 상세도면 목록을 eClestra doctype으로 만들지(2026-12-14까지 미결정) [source: session-drawings-management | as-of: 2026-12-14]
- 다른 절: 역할과 호칭, 작업 원칙과 세션 규칙, One Clestra·gumi 결정, QR·포장 결정, AI 도입 EXCOM 제안, Formula Library 결정, PBM·BOM 결정, 회계관리 결정, Design Request 결정, Sales Order 결정, Project Photo·AI 이미지 결정, 도면 관리 결정, Marketing·Clea 결정, hooks.py 기록, 결정 대기·남은 일 [source: session-qr | as-of: 2026-12-09]

## 역할과 호칭
- 세용은 Clestra의 유일한 IT 담당으로, [[taicang-factory]] 현장 요청을 Claude 세션에 전달하고 Teams 답장을 직접 보낸다. [source: session-qr | as-of: 2026-12-09]
- 현장(Freddy)은 세용을 "Mr EOM"이라고 부른다. [source: session-qr | as-of: 2026-12-10]
- 이름 표기 "Seyong EOM"이 M365 계정 신청 메일([[doctype-m365-account-request]]) 서명으로 쓰인다(2026-12-14 사용자 요청으로 발신자는 Clea, 서명만 "Seyong EOM") [source: session-sales-order | as-of: 2026-12-14]
- 레거시 [[one-clestra]] CRM 화면 바닥글의 사용자 표시는 "엄세용"이다(2026-07-30 Project 화면) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- [[clestra-app]] hooks.py의 `app_publisher`는 "Se Yong EOM"이다 [source: repo-hooks | as-of: 2026-12-14]
- 덱에 적힌 표기는 "Seyong Eom, IT"이며 소속은 2026-11-16 덱에서 Clestra Hauserman Asia, 2026-11-17 덱에서 Clestra Asia Division([[clestra-asia-division]])이다. [source: artifact-ai-excom | as-of: 2026-11-17]

## 작업 원칙과 세션 규칙
- 12-03 결정: 스크립트·bench execute로 하는 데이터 쓰기는 Administrator가 아니라 [[clea]]로 기록한다(eClestra Main을 통해 전달). [source: session-qr | as-of: 2026-12-03] [source: session-account | as-of: 2026-12-03]
- 세용은 모든 세션에 각자 미커밋 변경을 커밋하라고 요청했고, 저장소 브랜치는 `main`으로 정리됐다(`git push origin main`, rebase 금지·거절되면 세용에게 보고). [source: session-qr | as-of: 2026-12-09]
- "메시지"는 Teams 형식(인사·서명 없음, 주어는 "I", 티켓 답은 짧게: 고친 것 + 할 일)으로 쓴다는 것이 세용의 답장 규칙이다. [source: session-qr | as-of: 2026-12-09]
- 세용에게 쓰는 답은 한국어이며 한자를 쓰지 않고, "박기/박는다" 대신 지정/부여/설정/할당을 쓴다. [source: session-qr | as-of: 2026-12-09]
- 2026-12-01 PBM 세션에 "한글로 말해주세요."라고 요청했다(사용자에게 보이는 글은 한국어, 한자 없이; 티켓 회신 등 정해진 영어 문구는 영어 유지) [source: session-pbm | as-of: 2026-12-01]
- nginx reload와 sudo가 필요한 작업(journal 정리 등)은 세용이 직접 한다(tmux hub 창). [source: session-drawings-management | as-of: 2026-12-12]

## One Clestra·gumi 결정 (session-one-clestra)
- 2026-08-14 8/16부터 One Clestra 사용자 접근을 막도록 gumi([[gumi-server]]) 포트 변경을 지시했고, 2026-08-17 gumi Oracle → eClestra 매일 이관 cron 중단을 지시했다([[one-clestra]]). [source: session-one-clestra | as-of: 2026-08-17]
- 2026-11-27 "Oracle DB를 수정할 생각은 없어요. 고유 데이터로 보존돼야 해요."라고 원칙을 정했다. [source: session-one-clestra | as-of: 2026-11-27]
- 2026-11-27 CSO 이관 결정: 레거시 주문 기본 숨김, 두 시스템 중복 19건 제외, 2022-04 이전 주문은 스캔 기반 CSO, Project Connections에 SO Scan 추가([[one-clestra-migration]]). [source: session-one-clestra | as-of: 2026-11-27]
- SO Scan: 프로젝트명·job_id 필드와 Issued Date 요청, 다른 NAS 폴더 연결 요청, 연결 안 된 BQ·유리발주서·요청서는 그대로 두고 사용자가 직접 고르게 함, 쓰기 역할 "영업+디자인 (권장)" 선택([[doctype-so-scan]]). [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-01 gumi 서버를 다른 용도로 쓸 계획이라고 했고, 직접 터미널에서 oc-mirror를 정지하고 Oracle 콜드 백업·복사·해시를 실행했다([[gumi-server]]). [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-02 "gumi 사용 계획은 추후에 다시 알리겠습니다. 현재는 close처리해주세요. S3 보관 진행해주세요."라고 S3 보관을 승인했다([[aws-s3]]). [source: session-one-clestra | as-of: 2026-12-02]
- 2026-12-07 SO Scan 폼에서 file_name·project 외 정보를 접어 PDF 미리보기가 바로 보이게 해 달라고 했다. [source: session-one-clestra | as-of: 2026-12-07]
- 2026-12-07 One Clestra SO 하드웨어 보고서를 OC Hardware Spec DocType으로 바꾸게 했다(Project & Project Group 세션 작업, [[doctype-oc-hardware-spec]]). [source: session-one-clestra | as-of: 2026-12-07]
- 2026-12-14 "미러 정리해주세요"로 [[oc-mirror]] 정리를 승인했다. [source: session-one-clestra | as-of: 2026-12-14]

## QR·포장 결정
- [[freddy]]의 QR 라벨 피드백에 항목별 영문 답장을 보냈다([[artifact-freddy-qr-label]]). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 12-03 결정: 세션 보드 4번(QR 개선 제안 4건)은 보류, 47번(Packing QR 삭제 이력 조사)은 진행하지 않음. [source: session-qr | as-of: 2026-12-03]
- 12-10 결정: CHKK([[clestra-kk]])는 Taicang 박스·팔레트를 보기만 하게 막고, 안내는 eClestra 위키 EN·JP(4개 언어)로 쓰며, 조회 목적의 QR 사용은 별도 위키 페이지(qr-lookup)로 나눈다. [source: session-qr | as-of: 2026-12-10]

## AI 도입 EXCOM 제안 (2026-11)
- 9월 회장 요청에 따라 [[excom]]에 AI 도입 계획과 예산을 발표하는 덱 둘([[artifact-ai-adoption-plan]], [[artifact-ai-excom]])을 만들었다([[ai-adoption]]). [source: artifact-ai-excom | as-of: 2026-11-17]
- 2026-11-17 덱의 권고는 "Clea first": 지금 Copilot Chat([[microsoft-copilot]]), 선택적으로 파워 유저 15명 [[chatgpt-business]] 6개월, Q1 2027 Clea 소프트 런칭, Q2 2027 측정 결과로 확대 결정. [source: artifact-ai-excom | as-of: 2026-11-17]
- 덱에서 IT는 1명이라고 밝히고, 보안·eClestra·AI를 차례로 맡고 있어 IT 인력 검토를 요청했다. [source: artifact-ai-excom | as-of: 2026-11-17]
- 원칙 문구: "IT builds the system; divisions own the content." [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## Formula Library 결정 (session-formula-library-part2)
- 2026-11-30 Base Formula 개선 3개 파일 커밋, 위키 반영 요청, 영문 Teams 공지 작성, [[doctype-formula-library]] 전체 사용법 위키 확장을 지시했다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-30 "restart 진행하세요."로 수식 빌더([[formula-builder]]) 영어화 배포를 승인하고 `formula_helper.py` 커밋을 승인했다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-30 블루그레이 테마 전체 적용 시각을 18:00 KST로 직접 정했다([[eclestra]]) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-12-01 [[doctype-so-scan]] 열람을 Clestra Korea 직원으로 제한하고, User의 회사·다중 회사 값을 System Manager만 바꾸게 지시했으며, PBM FB-00352(Taicang P95·C45 Hinge Type 자동 입력) 배포를 승인했다 [source: session-formula-library-part2 | as-of: 2026-12-01]
- 2026-12-03 감사인용 역할 [[role-kc-auditor]]에 읽기 권한을 주게 했다(그 결과 Clestra DocType 27개에 Custom DocPerm 생김) [source: session-formula-library-part2 | as-of: 2026-12-03]
- 2026-12-04 `A-COND(leaf_open_height)` 오타·`A-COND(leaf_width)` 아스트라갈 행 순서·16행 40T 추가를 FL 세션에 직접 고치게 했고, `has_any` 함수 추가와 실제 수식 변환·PBM 시험·커밋, FB-00341 종료를 지시했다([[leaf-dimension-formulas]]) [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04 "Formula Library에서 등록 되거나 편집되는 문서는 이 세션에서 검토하는 작업을 진행할 수 있게 해주세요… 수정 전에 검토가 필요한 부분은 comment를 남기고 저한테도 알려주세요."로 수식 검토 기능을 요청했다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04 원칙: "문서 이름은 사용자가 알기 쉽게 정한 것이므로 그대로 유지하면 됩니다." [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-04 `COND(width-30)`은 폭이 없으면 계산하지 않는 `width > 0` → `width-24` 한 행으로 확정했다(뒤에 작성자가 `width-30`으로 다시 바꿈) [source: session-formula-library-part2 | as-of: 2026-12-04]

## PBM·BOM 결정 (session-pbm)
- 2026-11-30 [[doctype-project-billing-master]] 속도에 대해 "지금 속도로 충분, 진행 안 함"으로 결정해 보드 29(제안)·56(남은 느린 부분)이 Done이 됐다 [source: session-pbm | as-of: 2026-11-30]
- 2026-11-30 보드 28(FB-00344 Keeper 조건 설명)은 사용자 미회신으로 닫고, 52(단계 버튼 속도)는 진행하라고 했으며 "FB-00344 건 승인합니다. 사용자가 잘못 설정한 조건에 대해 반드시 설명해주시기 바랍니다."라고 했다 [source: session-pbm | as-of: 2026-11-30]
- 2026-11-30 블루그레이 테마 시험판(Administrator와 본인 계정만)을 요청했고 같은 날 전체 적용을 승인했다 [source: session-pbm | as-of: 2026-11-30]
- 2026-12-03 BMP([[doctype-billing-master-preview]]) 중복 생성 처리를 eClestra Main을 거쳐 PBM 세션에 지시했고, 데이터 쓰기를 Clea 이름으로 남기라는 규칙도 이날 전달됐다 [source: session-pbm | as-of: 2026-12-03]
- 2026-12-03 보드 84(Door Cover hinge 개수): "실제 갯수는 담당자 판단에 따라 다르게 입력하므로 고치지 않습니다."로 결정해 다시 제안하지 않기로 했다 [source: session-pbm | as-of: 2026-12-03]
- 2026-12-04 Manufacturing 워크스페이스에 "Production Schedule"([[doctype-production-schedule]]) 바로가기를 요청했다 [source: session-pbm | as-of: 2026-12-04]
- 2026-12-04 수식 함수 `has_any`(예: `has_any(door_leaf_thk, ["40T", "43T"])`)를 요청했다 [source: session-pbm | as-of: 2026-12-04]
- 2026-12-09 BOM Creator 취소 문서를 같은 이름 그대로 Draft로 되돌리는 기능을 요청했고(Amend는 이름이 -1로 바뀜), 버튼 이름은 "2개 언어가 다 표시되기 보다 Clestra Korea 소속 사용자에게만 한글"로 하라고 고쳐 요청했다([[doctype-bom-creator]]) [source: session-pbm | as-of: 2026-12-09]
- 2026-12-09 /apps 화면 ERPNext 로고를 새 eClestra 로고로 바꾸라고 요청했다 [source: session-pbm | as-of: 2026-12-09]
- 2026-12-14 계정 요청 메일 발신자를 본인 계정으로 했다가 다시 Clea 발신 + "Seyong EOM" 서명으로 돌렸다([[clea]], Main 세션 작업) [source: session-pbm | as-of: 2026-12-14] [source: session-photo-part2 | as-of: 2026-12-14]
- PBM 세션 승인 방식: FB-00352는 "네", FB-00356·FB-00358은 "승인합니다", BMP 중복 정리(596건 삭제, 19건 재생성, 오류 메일 104건 삭제)는 AskUserQuestion으로 승인했다 [source: session-pbm | as-of: 2026-12-09]

## 회계관리(accounting_kr) 결정 (session-account)
- 2026-12-02 더존([[douzone-erp-iu]])을 모방한 회계관리([[accounting-kr]])를 eClestra에 만들어 모회사 [[kc-green-holdings]] 데이터를 옮기자고 요청했고, 국가별 doctype·장부를 따로 두는 구조와 KC그린홀딩스 우선을 골랐다. [source: session-account | as-of: 2026-12-02]
- 2026-12-02 모회사 장부를 별도 사이트로 하자고 했다가 같은 날 "eClestra 사이트에 함께 두는 걸로 바꿀게요"로 번복했다(실제 이관 때 서버 새로 구축). [source: session-account | as-of: 2026-12-02]
- 2026-12-02 자료 이관은 추후로 미루고, 워크스페이스를 더존 메뉴 그림처럼 구성하고 회계 화면 라벨을 모두 한글로 표기하라고 지시했다. [source: session-account | as-of: 2026-12-02]
- 2026-12-02 사이드바의 Accounting KR 위치를 직접 옮겼고, 감가상각 계산법 변경과 승인 역할 부여는 추후 본인이 하겠다고 했다. [source: session-account | as-of: 2026-12-02]
- 2026-12-02 "개발 예정인 것들 모두 진행"과 더존/이카운트([[ecount]]) 화면 방식 선택 기능을 요청했다. [source: session-account | as-of: 2026-12-02]
- 2026-12-03 KC Auditor에게 회계관리 "읽기 + 수정" 권한(생성·삭제 없음, 설정·마감·기수 읽기 전용)을 주기로 결정했다. [source: session-account | as-of: 2026-12-03]

## Design Request 결정 (session-design-request)
- FB-00349 DR 이름 변경을 "승인합니다."로 승인했고, FB-00166 DHS Project Group 필드는 "네 진행해주세요"로 진행시켰다([[doctype-design-request]], [[doctype-door-hardware-spec]]) [source: session-design-request | as-of: 2026-12-02]
- 2026-12-03 보드 48에 "네 진행해주세요."를 남겨 MPR 변경 연쇄 인계 문서를 Project 세션에 넘기게 했다 [source: session-design-request | as-of: 2026-12-03]
- 2026-12-03 DR rename 지시: "같은 이름의 DR의 경우 먼저 작성된 순으로 -01, -02를 다시 매겨주세요. DR-1K0-02387-001-01 → DR-7K0-02387-001-02 로 해주세요." [source: session-design-request | as-of: 2026-12-03]
- 2026-12-03 DR 리스트뷰를 직접 고쳐 job_id를 리스트 열·리스트 필터에 보이게 했다(세션이 design_request.json을 fc2a9e99로 커밋) [source: session-design-request | as-of: 2026-12-03]

## Sales Order 결정 (session-sales-order)
- 2026-12-03 SO 옵션 자리 결정: "네 이 방식으로 할게요. Pair Door 일 때는 사용자가 Leaf 아래에 입력할거에요. Product Section 정리는 설계팀 담당자 1에게 요청할 예정입니다. 이미 입력된 건은 그대로 둘게요." 이어서 "Pair door 일 때 1, 2번 문짝 중 고르게 해주세요" [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03 선택 창 "Frame"을 "Door"로 바꾸고, Product Section에 Door/Leaf/Panel을 추가하게 했다("Door 아래=Door/Leaf, Panel 아래=그대로") [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-03 FB-00357 수정을 승인했다("승인합니다") [source: session-sales-order | as-of: 2026-12-03]
- 2026-12-07 Leaf 없는 Door의 문짝 옵션은 "Leaf 추가 시 자동 이동"을 골랐고, [[doctype-so-scan]] 바로가기와 미리보기를 요청했다 [source: session-sales-order | as-of: 2026-12-07]
- 2026-12-08 2020~2026 Clestra Korea 발주 기준 최다 사용 컬러 20개 집계를 요청했다 [source: session-sales-order | as-of: 2026-12-08]
- 2026-12-11 FB-00359/00360을 승인하며 "Sub no를 빼주세요"(같은 프로젝트 복제 시 Sub No 유지)로 정했다 [source: session-sales-order | as-of: 2026-12-11]
- 2026-12-14 선제작 엑셀 → SO 설계에서 "1. 권장안대로 2. 권장안대로, 3. 2단계 상세 설계 하죠."라고 답하고, 업로드 대신 CSO 안에서 엑셀처럼 작성하는 방식을 물었다([[preproduction-request]]) [source: session-sales-order | as-of: 2026-12-14]

## Project Photo·AI 이미지 결정 (session-photo-part2)
- 2026-12-03 KC Auditor(모회사 감사인)는 사진은 보지만 원본은 받지 못하게 했고, 버튼은 숨기지 말고 회색으로 두라고 했다([[role-kc-auditor]]) [source: session-photo-part2 | as-of: 2026-12-03]
- 사진에서 알 수 없는 정보(CL300 같은 제품 코드 등)는 Sales Order 정보를 토대로 Project에서 확인하게 개선한다; 도면·시공 상세는 Project Photo가 아니라 Project의 확장 기능이다 [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-07 AI Image Generation 진행을 Clea 세션으로 넘겼다 [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-08 AI 이미지 옵션 기본값을 단판유리·흰색 패널·카펫으로 바꾸고 4묶음 옵션을 추가, 2차 분석 네 가지(카메라 시점, 문 색상, 회의실 구성, POD 환기 두 방식)를 모두 채택했다([[doctype-ai-image-generation]]) [source: session-photo-part2 | as-of: 2026-12-08]
- 2026-12-11 [[project-match]] 국가 필터 기준을 MPR 2번째 글자로 정했다(KR=K, HK=V 또는 W)([[code-mpr]]) [source: session-photo-part2 | as-of: 2026-12-11]
- 2026-12-11 [[doctype-project-photo]] 경로 표시를 eClestra Wiki에서 Projects로 바꾸게 했고, Project Match에 연도 필터를 요청했다 [source: session-photo-part2 | as-of: 2026-12-11]
- 2026-12-11 아시아 전 지역 사진을 Dropbox로 받아 서울 NAS([[synology-nas]])에 이중 백업하는 계획을 영문 메일로 알리게 했다 [source: session-photo-part2 | as-of: 2026-12-11]
- 2026-12-15 비공개 지식 베이스([[wiki-kb]])를 System Manager에게만 보이게 하라고 Wiki 세션([[session-wiki]])에 요청했다 [source: session-photo-part2 | as-of: 2026-12-15]

## 도면 관리 결정 (Drawings management 세션)
- 2026-12-07 결정: Item DXF 46개를 private으로 바꾸고 Item에 Attach 필드 "Drawing (DXF)"를 추가해 리스트에서 도면 있음/없음으로 거르게 하라고 지시했다(새 DXF 관리 doctype은 만들지 않음). [source: session-drawings-management | as-of: 2026-12-07]
- 2026-11-12 SharePoint가 매우 느리고 데이터 연결이 까다롭다는 이유로 [[vladimir-popovic]]의 상세도면 목록을 eClestra doctype([[doctype-detail-drawing]])으로 구현하자는 제안을 원했다. 진행 여부는 2026-12-14까지 미결정이다. [source: session-drawings-management | as-of: 2026-12-14]
- 2026-12-14 [[clestra-server]]에 [[libredwg]] 0.15 설치를 승인했고, clestra-server가 NAS 읽기 자격을 두고 혼자 야간 DWG 분석을 돌리는 것을 승인했다([[design-drawing-standard]]). [source: session-drawings-management | as-of: 2026-12-14]

## Marketing·Clea 결정 (session-clea)
- 2026-12-11 [[doctype-marketing-post]] 이미지의 지시선은 모두 빼고 Product Focus에서 체크박스를 켰을 때만 넣으라고 지시했다. [source: session-clea | as-of: 2026-12-11]
- 2026-12-11 "Clea 이미지만 다시 저장되지 않게 고쳐주세요", 사진은 "좀 더 화려하거나 모던한 느낌으로" 고르라고 요청했다. [source: session-clea | as-of: 2026-12-11]
- 2026-12-11 [[gilles]]에게 [[chris-lai]]와 같은 Clea 권한을 주라고 했고, [[instagram]] 게시 계정을 clestra_asia로 바꿨다. [source: session-clea | as-of: 2026-12-11]
- 2026-12-11 "추천: Clea 채팅에 마케팅 기능 세 가지(캠페인 만들기, 게시물 만들기, 승인·게시)를 넣어주세요."로 Clea 쓰기 기능을 승인했다. [source: session-clea | as-of: 2026-12-11]
- 2026-12-11 [[chris-lai]] 회신 방향을 정했다: AI-edited 표시는 규정 준수용이나 빼거나 작게 할 수 있음, HK 고객 기밀 존중·적용, Facebook·LinkedIn 가능하나 Instagram 먼저 검토. [source: session-clea | as-of: 2026-12-11]
- 2026-12-15 Marketing 관련 담당을 Marketing 세션([[session-marketing]])으로 넘기라고 지시했다. [source: session-clea | as-of: 2026-12-15]

## hooks.py 기록
- hooks.py 주석에 남은 요청: Notifications의 What's New 탭을 frappe.io 소식 대신 eClestra What's New([[doctype-whats-new]])로(2026-12-03, `extend_bootinfo`), Project Activity에 공사·디자인·구미공장 일정 표시(2026-12-04, `additional_timeline_content`) [source: repo-hooks | as-of: 2026-12-14]

## 결정 대기·남은 일
- 결정 대기: 보드 100 — PBM이 이미 있는 SO는 BMP 메일을 보내지 않을지(2026-12-03 PBM 세션 제안, 2026-12-14 기준 Waiting on Seyong) [source: session-pbm | as-of: 2026-12-14]
- 2026-12-15까지 S3 버킷 생성(AWS 콘솔, [[aws-s3]])과 미러([[oc-mirror]]) 정리용 sudo 두 줄 실행은 세용님 몫으로 남아 있었다. [source: session-one-clestra | as-of: 2026-12-15]
