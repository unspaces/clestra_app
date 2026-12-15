---
name: session-pbm
description: Claude Code 작업 세션 "PBM (Project Billing Master)"(2026-11-30~12-15 기록). PBM·BOM 전개·BMP·BOM Creator 개발과 그 Feedback 티켓 처리를 맡은 워크스트림
aliases: ["PBM 세션", "PBM (Project Billing Master)", "Project Billing Master 세션"]
metadata:
  type: workstream
---
## Current picture
- Claude Code 세션 "PBM (Project Billing Master)"의 2026-11-30~12-15 기록이며, [[doctype-project-billing-master]](PBM)·[[bom-explosion]]·[[doctype-billing-master-preview]](BMP)·[[doctype-bom-creator]]와 그 [[doctype-feedback]] 티켓을 맡는다 [source: session-pbm | as-of: 2026-12-15] [source: session-pbm | as-of: 2026-12-14]
- 요청자·결정권자는 [[seyong]]; 이 기간 피드백 요청자는 Taicang의 [[alvin]]과 Clestra Korea의 [[hye-jin-kim]]이다 [source: session-pbm | as-of: 2026-12-14]
- 2026-12-15 기준 열린 주제는 100(BMP 메일: PBM 있는 SO 발송 제외, 세용님 결정 대기)과 123(PBM-TC-26-200 SO 수정 후 BOM 재생성, [[session-sales-order]] 대기)뿐이고 미커밋 PBM 파일은 없다 [source: session-pbm | as-of: 2026-12-15] [source: session-pbm | as-of: 2026-12-14]
- 이 기간 주요 커밋: d74c329e 단계 버튼 속도(11-30), 8ca7678d FB-00352 Taicang Hinge Type(12-01), 73329c41·6836b9d3 FB-00355/00356 OW/OH SIZE(12-03), ca64e8f0 FB-00358 BOM Creator Back to Draft(12-09), 29a75f81 FB-00363 BOM Check 조건(12-14) [source: session-pbm | as-of: 2026-12-14]
- 작업 규칙: 배포·커밋·회신 전에 사용자 승인을 받고 다른 세션의 전달은 승인으로 보지 않는다; 데이터 쓰기는 [[clea]] 이름(2026-12-03부터), 권한 변경은 Role Permission Manager로만 [source: session-pbm | as-of: 2026-12-09] [source: session-pbm | as-of: 2026-12-03] [source: session-pbm | as-of: 2026-11-30]
- 보고는 한국어(2026-12-01 사용자 지시부터), 티켓 회신은 영어 2문장으로 쓴다 [source: session-pbm | as-of: 2026-12-01] [source: session-pbm | as-of: 2026-12-03]
- 이 노드의 다른 절: 범위·기간 · 주요 산출물(커밋) · 세션 보드 주제 · 상시 작업 규칙 · Formula Library 세션과의 협업 · 자료 끝의 상태 [source: session-pbm | as-of: 2026-12-15]

## 범위·기간
- 이 자료는 Claude Code 세션 "PBM (Project Billing Master)"의 2026-11-30 ~ 2026-12-15(UTC) 기록이다(그 이전 기간은 압축 요약으로만 일부 남음) [source: session-pbm | as-of: 2026-12-15]
- 맡은 영역: [[doctype-project-billing-master]](PBM)와 [[bom-explosion]] 엔진, [[doctype-billing-master-preview]](BMP), [[doctype-bom-creator]], 그리고 이 영역의 [[doctype-feedback]] 티켓 처리 [source: session-pbm | as-of: 2026-12-14]
- 요청자·결정권자는 [[seyong]]이고, 이 기간 피드백 요청자는 Taicang의 [[alvin]](Alvin ZHAO)과 Clestra Korea의 [[hye-jin-kim]]이다 [source: session-pbm | as-of: 2026-12-14]
- 세션 보드([[doctype-session-topic]])의 "Project Billing Master" 보드를 쓰고, 매일 0시(KST) "Session Board daily update" 채널 이벤트가 오면 `session_topic.note()`(한국어)로 열린 주제의 상태·next_step을 고친다; 이 이벤트는 Feedback 레코드가 아니므로 `feedback.apply`를 쓰지 않는다 [source: session-pbm | as-of: 2026-11-30]
- 다른 세션([[session-formula-library]], [[session-quotation]], [[session-sales-order]], [[session-eclestra-main]], [[session-qr]], [[session-wiki]] 등)의 재시작 사전 통보를 받아 PBM 영향 여부를 확인하고, 막을 일이 없으면 답하지 않는다 [source: session-pbm | as-of: 2026-12-09]

## 주요 산출물(커밋)
- 2026-11-27: PBM 단계 버튼 doc call의 gzip 경로(`run_doc_method_gz`) 배포(사용자 승인 "네 백업 잘 해두고 진행하세요"; 태그 `backup/pbm-before-gz-20261127`, DB 백업 있음) [source: session-pbm | as-of: 2026-11-27]
- `d74c329e` (2026-11-30): 단계 버튼(Get BOM Items·Generate Billing) 속도 개선, 보드 52 [source: session-pbm | as-of: 2026-11-30]
- `8ca7678d` (2026-12-01 15:46 KST): FB-00352 — Taicang 도어 Hinge Type 자동 채움을 모든 제품 종류로 확장 [source: session-pbm | as-of: 2026-12-01]
- `03e77778` (2026-12-03 14:37 KST): [[doctype-billing-master-preview]] 중복 생성 수정 [source: session-pbm | as-of: 2026-12-03]
- `73329c41` (2026-12-03 14:54 KST): FB-00355 — PBM SIZE 문자열에 OW/OH 표시 [source: session-pbm | as-of: 2026-12-03]
- `6836b9d3` (2026-12-03 15:36 KST): FB-00356 — PBM 인쇄 양식 4개의 SIZE 칸에 Open Width/Height [source: session-pbm | as-of: 2026-12-03]
- `55b9f765`·`9c1a24ec` (2026-12-09): [[doctype-bom-creator]] 취소 문서 "Back to Draft / Draft로 되돌리기" 버튼과 회사별 언어 표시 [source: session-pbm | as-of: 2026-12-09]
- `ca64e8f0` (2026-12-09): FB-00358 — Back to Draft 버튼 호출 경로 수정 + BOM Creator `on_insert`→`after_insert` [source: session-pbm | as-of: 2026-12-09]
- `29a75f81` (2026-12-14): FB-00363 — BOM Check 조건(`equal_leaf_w`, `disassembled`) 0을 "조건 없음"으로 [source: session-pbm | as-of: 2026-12-14]

## 세션 보드 주제
- 27·28·29·51·52·56번은 2026-11-30에 모두 Done이 되어 그 시점 열린 주제가 없었다 [source: session-pbm | as-of: 2026-11-30]
- 28번(FB-00344 "Keeper 조건 설정 설명")은 요청자 미회신으로 사용자 지시에 따라 닫았다; 티켓은 11-23부터 Resolved라 그대로 두었다 [source: session-pbm | as-of: 2026-11-30]
- 29번(이전 티켓에서 찾은 제안 3건)과 56번(남은 느린 부분)은 사용자 결정 "29 (the proposals) 은 닫아주세요. 여전히 느린부분은 수용할 수 있을 정도니 유지하겠습니다."로 닫혔다 [source: session-pbm | as-of: 2026-11-30]
- 83번(FB-00352)은 2026-12-01 Done [source: session-pbm | as-of: 2026-12-01]
- 84번(Door Cover 힌지 개수)은 사용자 결정 "실제 갯수는 담당자 판단에 따라 다르게 입력하므로 고치지 않습니다."로 Done, 다시 제안하지 않는다 [source: session-pbm | as-of: 2026-12-03]
- 91번(SO 승인 시 행을 Zone 순서로 정렬)은 배포 후 승인된 SO 4건 확인 뒤 Done [source: session-pbm | as-of: 2026-12-03]
- 100번 "BMP 메일: PBM 이 이미 있는 SO 는 발송 제외"는 Waiting on Seyong(결정 대기); 매일 next_step에 BMP 메일 수를 적는다(12-04 3통, 12-05·06 0통, 12-07 4통, 12-08 3통, 12-09 1통, 12-10 2통, 12-11 2통, 12-12·13 0통, 12-14 4통; PBM 있는 SO로 간 메일 없음) [source: session-pbm | as-of: 2026-12-14]
- 123번 "PBM-TC-26-200: SO 수정 후 BOM 다시 만들기"는 Waiting on Others(FB-00363, [[session-sales-order]] 대기) [source: session-pbm | as-of: 2026-12-14]

## 상시 작업 규칙
- 사용자에게 보이는 보고는 한국어(한자 없이)로 쓴다; 2026-12-01 사용자 지시 "한글로 말해주세요." 이후 [source: session-pbm | as-of: 2026-12-01]
- 티켓 회신은 영어, 2문장, 주어 "I", 인사·서명 없이 쓴다(FB-00352는 사용자 승인으로 더 길게 씀) [source: session-pbm | as-of: 2026-12-03]
- 사용자 요청으로 정해진 동작을 바꿀 때는 회신에 원래 동작과 바꾼 내용을 함께 쓴다(2026-12-03 사용자 지시) [source: session-pbm | as-of: 2026-12-03]
- Feedback 처리 흐름: 배포·커밋·회신 전에 사용자 승인까지 멈추고, 승인 후 배포 → 확인 → Resolved 회신 → What's New 4개 언어 등록 순으로 한다; 다른 세션의 재시작·전달은 이 세션의 승인이 아니다 [source: session-pbm | as-of: 2026-12-09]
- git 규칙: `git add -A` 금지, 자기 경로만 `git commit -- <paths>`, 다른 세션 파일 커밋 금지, push는 요청 시에만(거부되면 rebase 말고 세용님께 알림), 브랜치는 `main`(zone-child-table-migration에 커밋 금지) [source: session-pbm | as-of: 2026-12-09]
- 재시작·migrate·build 전에는 다른 로컬 세션(13~14개)에 통보하고, 다른 세션의 미커밋 JSON이 있을 때는 migrate하지 않는다 [source: session-pbm | as-of: 2026-12-03]
- 권한은 Role Permission Manager로만 바꾼다 [source: session-pbm | as-of: 2026-11-30]
- 데이터 쓰기는 [[clea]] 이름(`as_clea()`)으로 한다(2026-12-03부터); Email Queue 삭제만 예외 [source: session-pbm | as-of: 2026-12-03]
- DB는 `bench --site eclestra mariadb`로만 접근하고 DB 비밀번호를 직접 쓰지 않는다 [source: session-pbm | as-of: 2026-11-30]
- PBM-TC-26-152 leaf direction 데이터 수정은 명시 승인 없이 적용하지 않는다 [source: session-pbm | as-of: 2026-11-30]
- Project Billing Master Sub Item 필드 변경이나 `reload_doc` 전에는 [[session-qr]]에 미리 알린다(/pack과 라벨이 `qty`, `qty_prefix`, `source_row_name`을 읽고 이름이 유지돼야 함) [source: session-pbm | as-of: 2026-11-30]
- 사용자 지시: "SO에서 Door의 Ceiling Visible이 비어 있으면 자동채우기는 하지 말아주세요. SO에 이미 값이 있는 경우 그 값을 유지해주세요." — CSO의 Visible 높이는 CL & Base 모달에서만 자동 채우고 PBM도 SO 값을 그대로 둔다 [source: session-pbm | as-of: 2026-11-30]
- hooks.py가 문법 오류인 커밋 5280f33c·d6e16935로 되돌리거나 checkout하지 않는다(5d2e48fa에서 고쳐짐) [source: session-pbm | as-of: 2026-11-30]
- 테스트 원칙: 라이브 파일 수정본은 승인 전 scratchpad에 두고 라이브 파일은 `git checkout`으로 되돌린다(다른 세션 재시작으로 먼저 배포되는 것 방지) [source: session-pbm | as-of: 2026-12-03]
- 테스트 원칙: 버튼은 실제 화면과 같은 요청 경로로 시험하고, BOM 시뮬레이션은 엔진이 실제 쓰는 활성 BOM(resolve_active_bom)을 고친다; `frappe.get_print`는 내부에서 커밋하므로 라이브 문서에 임시 데이터를 넣고 인쇄 시험하지 않는다 [source: session-pbm | as-of: 2026-12-14]
- 사용자 표현 선호: "박기"라는 표현을 피한다 [source: session-pbm | as-of: 2026-11-30]

## Formula Library 세션과의 협업 (session-formula-library-part1 관찰)
- 2026-11-10 PBM 세션(Project Billing Master 세션)이 PBM Python 수정(커밋 9d756111)을 restart로 배포했다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 2026-11-10 FL 세션의 인계를 받아 Leaf Item 속성(`leaf_glazing` 등)을 PBM 수식 스코프에 공급했다(커밋 f793b450): 새 상수 대신 기존 `sales_order_formula.LEAF_ATTRIBUTE_FIELDS`를 재사용해 스키마 변경·migrate 없이 처리 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 같은 날 수정된 `COND (leaf_open_height)`로 PBM-KR-26-157을 메모리 재계산(저장 없음)해 결과를 FL 세션에 공유했고, FL 세션의 계산 지적(ceiling_visible=10 혼동)을 바로잡았다 [source: session-formula-library-part1 | as-of: 2026-11-10]
- 2026-11-27 base_formula 파생 변환 때 결과식 감싸기가 `process_field` exec 분기를 깨지 않는지 검토 의견을 냈다(검증 결과 문제 없음) [source: session-formula-library-part1 | as-of: 2026-11-27]
- 2026-11-30 PBM 단계 버튼 속도 수정(`project_billing_master.py`/`.js`)을 restart + PBM doctype clear_cache로 배포했다 [source: session-formula-library-part1 | as-of: 2026-11-30]

## 자료 끝의 상태
- 2026-12-15 기준 열린 주제는 100(세용님 결정 대기)과 123(Sales Order 세션 대기)뿐이고, 진행 중인 작업과 미커밋 PBM 파일은 없다 [source: session-pbm | as-of: 2026-12-15]
- SO-1G0-62027-001-001-32267-01이 고쳐졌다는 Sales Order 세션 통보가 오면 PBM-TC-26-200을 Clea 이름으로 Get BOM Items·Generate Billing 다시 실행·저장하고 123번을 닫을 계획이다 [source: session-pbm | as-of: 2026-12-14]
