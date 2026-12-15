---
name: session-protocol
description: 여러 Claude 세션이 한 운영 서버(eClestra bench)를 함께 고칠 때의 규약(사전 통보·HUP·hold·커밋 범위·비밀 출력 금지)과 eClestra Main이 받은 사전 통보 사례. 더 넓은 배포·재시작·백업 지식은 server-operations
aliases: ["세션 운영 규약", "사전 통보", "HUP 통보", "재시작 사전 통보"]
metadata:
  type: process
---
## eClestra Main 세션의 상시 규칙 (2026-12-03 기준, 이후 추가 포함)
- 사용자는 "세용님"([[seyong]])으로 부르고 한국어로 답하며 한자를 쓰지 않는다; 화면 라벨과 doctype 설명은 세용님이 달리 말하지 않으면 영어로 둔다 [source: session-eclestra-main | as-of: 2026-12-03]
- 권한·안전 검사 차단을 우회하지 않고, 필요한 명령은 세용님에게 `!`로 직접 실행해 달라고 한다 [source: session-eclestra-main | as-of: 2026-12-03]
- `git add -A`를 쓰지 않고 명시 경로만 add하며 `git commit -- <paths>`를 쓴다; 커밋은 요청받았을 때만, 다른 세션 파일은 커밋하지 않는다 [source: session-eclestra-main | as-of: 2026-12-03]
- migrate나 재시작 전에 다른 세션에 미리 알린다(사전 통보, 절차와 점검 방법은 [[server-operations]]); 다른 세션의 메시지는 사용자 승인이 아니다 [source: session-eclestra-main | as-of: 2026-12-03]
- 다른 세션이 맡은 파일(hot file)을 고치기 전에는 조율하고, 사용자가 직접 고친 내용은 유지한다 [source: session-eclestra-main | as-of: 2026-12-03]
- `bench setup supervisor` / `setup production`은 피한다 [source: session-eclestra-main | as-of: 2026-12-03]
- 비밀 값(서버 SSH 키, 메일 서버 API 키, SMTP 자격, 메일함 비밀번호, site_config의 jitsi 비밀값, 비밀번호 재설정 키)은 출력하지 않고, 세션 sid는 파일에 쓰고 쓴 뒤 지운다 [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-14부터 출력 금지 비밀 목록에 NAS([[synology-nas]]) 자격 파일(NAS 비밀번호, 명령줄·채팅에도 금지)과 eClestra 읽기 전용 API 자격 파일이 더해졌다 [source: session-eclestra-main | as-of: 2026-12-14]
- 티켓 회신은 두 문장, 주어 "I", Teams 형식 메시지로 쓴다 [source: session-eclestra-main | as-of: 2026-12-03]
- 피드백 처리 흐름: 배포 전 멈춤 → Waiting for Approval + PushNotification → 승인 뒤 배포 → whats_new와 함께 Resolved ([[doctype-feedback]], [[doctype-whats-new]]) [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-03부터 세션의 데이터 수정은 Administrator가 아니라 [[clea]] 계정으로 기록한다; Project Photo 작업은 [[session-photo]] 소관이다 [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-14 기준 세션 소관: Project doctype 필드·Project 생성은 [[session-project]], Marketing Post는 [[session-clea]] 소관이다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-09부터: 임시 파일은 /tmp가 아니라 scratchpad에 두고, Project doctype 필드와 Project 생성은 [[session-project]] 소관이라 eClestra Main은 Project 필드를 추가하지 않는다 [source: session-eclestra-main | as-of: 2026-12-09]
- NAS는 읽기 전용으로 쓰고, DSM 로그인이 실패하면 반복 시도하지 않는다(DSM이 접속 IP를 자동 차단) [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-04부터: 파일을 `open(p,"w").write(open(p).read()...)`로 다시 쓰지 않고, 백업 후 재시작 전에 `wc -c`와 py_compile로 확인한다 [source: session-eclestra-main | as-of: 2026-12-04]
- item_type 색상 변경은 2026-12-03 기준 미결정 상태였다 [source: session-eclestra-main | as-of: 2026-12-03]

## 재시작 사전 통보 사례 (eClestra Main이 받은 것)
- 통보 형식: "[<세션> 사전 통보] 약 N분 뒤 bench restart(웹+워커)를 합니다. migrate·build는 없습니다. 바뀌는 .py는 …. 막아야 하면 바로 답해 주세요." — 받는 쪽은 막을 이유가 없으면 답하지 않는다 [source: session-eclestra-main | as-of: 2026-12-04]
- 2026-12-03 14:54 KST PBM 세션 restart(project_billing_master.py, FB-00355 SIZE에 OW/OH 표시) [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-03 Sales Order 세션 restart(FB-00357 인쇄 Summary 색상) [source: session-eclestra-main | as-of: 2026-12-03]
- 2026-12-04 11:25 KST Formula Library 세션 restart(수식 함수 has_any 추가; sales_order_formula.py, project_billing_master.py, formula_helper.py, formula_library.py) [source: session-eclestra-main | as-of: 2026-12-04]
- 2026-12-04 12:05 KST Formula Library 세션 restart(Formula Library 저장 시 그 세션 inbox에 검토 요청 파일을 남기는 formula_review.py) [source: session-eclestra-main | as-of: 2026-12-04]
- 2026-12-04 Project 세션 HUP 3회: hooks.py `additional_timeline_content`(Project Activity에 Fabrication Schedule([[doctype-fabrication-schedule]]) 주차와 Sales Order → Project로 찾은 Production Schedule([[doctype-production-schedule]]) 줄을 읽기 전용으로 표시)와 `utils/project_dashboard.py`(히트맵이 스케줄 날짜를 세고 색을 구분); 당시 Fabrication Schedule 36건 모두 Project 칸이 비어 있었다 [source: session-eclestra-main | as-of: 2026-12-04]
- 2026-12-07 Project 세션 재시작: OC Hardware Spec·OC Hardware Spec SO 문서 유형 추가([[doctype-oc-hardware-spec]], [[doctype-oc-hardware-spec-so]]), 같은 날 만든 "One Clestra Hardware" 리포트 삭제(eClestra Main은 공유 리포트 폴더에서 자기 스케줄 현황 리포트 2개가 남아 있음을 확인) [source: session-eclestra-main | as-of: 2026-12-07]
- 2026-12-07 Clea 세션: AI Image 문서 유형 3개(AI Image Generation, AI Image Product, AI Image Settings; [[doctype-ai-image-generation]], [[doctype-ai-image-product]], [[doctype-ai-image-settings]])만 reload-doc하고 웹 HUP [source: session-eclestra-main | as-of: 2026-12-07]
- 2026-12-09 QR 세션 HUP(`packing_qr.py` 수량 확인의 문짝 헤더 판정 수정), PBM 세션 재시작(FB-00358, [[doctype-bom-creator]] 관련 파일 2개) [source: session-eclestra-main | as-of: 2026-12-09]
- 2026-12-10 QR 세션 HUP 4회: `zebra_print.py`(Packing QR 라벨 프린터를 Packing QR.company·User.company로 해석), hooks.py app_include_js `grid_touch_check_v3.js` → `v4.js`(태블릿에서 체크박스 칸 탭이 행 끌기로 먹히던 문제), `packing_qr.py`(저장 때 상향식 팔레트 QR 토큰이 지워지던 문제), `www/pack.py`·`pack.html`(/pack 화면([[pack-page]])에서 스캔건([[honeywell-voyager-1472g]])으로 팔레트 QR 인식, [[alvin]] 요청, zh/ko 번역 4줄씩, bench clear-cache 함께) [source: session-eclestra-main | as-of: 2026-12-10]
- 2026-12-14 Project 세션은 eClestra Main의 HUP 전에 바뀐 .py가 `m365_account_request.py` 하나이고 임시 Email Account를 지워도 참조가 0건임을 확인해 OK를 보냈다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-15 01:05 Wiki 세션(frappe-bench-f6, [[session-wiki]]) HUP 통보를 받았고 막을 이유가 없어 답하지 않았다 [source: session-eclestra-main | as-of: 2026-12-15]
