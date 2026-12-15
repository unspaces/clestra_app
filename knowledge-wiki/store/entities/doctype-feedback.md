---
name: doctype-feedback
description: "Feedback(FB-xxxxx). eClestra 사용자의 버그·데이터 오류·변경 요청 티켓; 페이지별 담당 Claude 세션으로 자동 전달되고 상태·회신이 요청자에게 메일로 가므로 eClestra 개선 요청의 공식 창구다"
aliases: ["Feedback", "피드백", "FB", "FB 티켓", "feedback 티켓", "FB-xxxxx", "eClestra Feedback", "feedback"]
metadata:
  type: doctype
---
## Current picture
- Feedback은 eClestra 버그·데이터 오류·변경 요청 티켓이고(이름 규칙 `FB-.#####`), 모든 사용자가 모든 피드백을 볼 수 있다 [source: repo-doctypes | as-of: 2026-12-14]
- SharePoint "eClestra Feedback" 리스트를 eClestra Feedback doctype으로 옮겨 담당 Claude 세션에 자동 전달하게 했다 [source: repo-git-log-part2 | as-of: 2026-11-19]
- `feedback.py`가 페이지(`eclestra_page`)별 담당 세션 inbox로 티켓 JSON을 보낸다(예: Design Request·Door Hardware Spec → design_request 세션) [source: session-formula-library-part1 | as-of: 2026-11-24] [source: session-design-request | as-of: 2026-12-02]
- 세션 쪽 쓰기는 `feedback.apply()`로만 하고, 2026-12-07부터 그 기록은 Administrator 대신 Clea 이름으로 남는다 [source: session-formula-library-part1 | as-of: 2026-11-24] [source: repo-git-log-part2 | as-of: 2026-12-07]
- 처리 흐름: In Progress(제목·설명 영어화, 원문은 `*_original`) → 수정 준비 → Waiting for Approval + PushNotification → 사용자 승인 뒤 배포 → Resolved + 영어 2문장 회신 + What's New [source: session-sales-order | as-of: 2026-12-07]
- 등록자의 메일 회신·댓글은 2026-11-23부터 FB 문서에 붙고 담당 세션에 전달된다; 그전에는 메일 회신이 시스템에 들어오지 않았다 [source: session-formula-library-part1 | as-of: 2026-11-23]
- 상태가 `Resolved|Rejected|Additional Details Required`가 되면 Notification "Feedback Status Update"가 등록자에게 메일을 보낸다 [source: session-formula-library-part1 | as-of: 2026-11-24]
- repo 정의의 status 값: New / In Progress / Waiting for Approval / Additional Details Required / KR Design Review Needed / Under Revision / On Hold / Resolved [source: repo-doctypes | as-of: 2026-12-14]
- 불일치: repo status 목록(2026-12-14)에는 Rejected·Canceled가 없지만 세션 기록에는 Rejected(FB-00009)·Canceled(FB-00274) 티켓이 있다 [source: session-pbm | as-of: 2026-12-01] [source: repo-doctypes | as-of: 2026-12-14]
- `issue_type`에 "Document Request"가 2026-12-08 추가됐다 [source: session-project | as-of: 2026-12-08]
- Waiting for Approval 상태의 미커밋 수정은 다른 세션의 HUP로 승인 전에 배포될 수 있어 HOLD를 보낸다 [source: session-project | as-of: 2026-12-14]
- 미결: FB-00361(복제 SO의 Revision 번호를 0으로) 결과는 이 자료에 없다 [source: session-sales-order | as-of: 2026-12-11]
- 다른 절: DocType 정의, 필드, 라우팅·알림, 메일 회신 수신, 처리 규칙과 회신 문체, Feedback 채널을 쓰는 비-Feedback 이벤트, 변경 이력, 사례(Formula Library / Project / Sales Order / Design Request / PBM·BOM Creator) [source: repo-doctypes | as-of: 2026-12-14]

## DocType 정의 (repo 기준)
- `Feedback`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `FB-.#####`, title_field `title` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: All, System Manager; DocType 설명은 "eClestra 버그·데이터 오류·변경 요청이며 모든 사용자가 모든 피드백을 볼 수 있다" [source: repo-doctypes | as-of: 2026-12-14]

## 필드
- 필드 15개; 필수(*): `title`; Link → [[doctype-user]]: `raised_by` ("Requester (User)") [source: repo-doctypes | as-of: 2026-12-14]
- `eclestra_page` 값: Sales Order / Quotation / Design Request / Door Hardware Spec / Project & Project Group / Project Billing Master / BOM Creator / BOM [source: repo-doctypes | as-of: 2026-12-14]
- `issue_type` 값: Bug / Data Error / Enhancement / Question / User Error / Document Request / Other; `priority`: Low / Medium / High / Critical [source: repo-doctypes | as-of: 2026-12-14]
- `status` 값: New / In Progress / Waiting for Approval / Additional Details Required / KR Design Review Needed / Under Revision / On Hold / Resolved [source: repo-doctypes | as-of: 2026-12-14]
- 상태 값에 `Additional Details Required`, `In Progress`, `Resolved`, `Rejected`가 있었다(~2026-11-24 기록; 2026-12-14 repo 정의의 status 목록에는 Rejected가 없다) [source: session-formula-library-part1 | as-of: 2026-11-24]
- 기타 필드: raised_by_name, eclestra_link, description(Text Editor), screenshot(Attach Image), title_original·description_original(원문), resolution_notes, design_team_review, assigned_session [source: repo-doctypes | as-of: 2026-12-14]
- 티켓 이름은 `FB-00339`, `FB-00341` 형식이고, 모듈/분류(예: Formula Library / Enhancement / Medium), 요청자, 상태, 관련 eClestra 페이지 링크를 가진다 [source: session-formula-library-part1 | as-of: 2026-11-23]
- Feedback을 Link로 참조: [[doctype-session-topic]](`feedback`), [[doctype-whats-new]](`feedback`) [source: repo-doctypes | as-of: 2026-12-14]

## 라우팅·알림
- `feedback.py`는 티켓 JSON을 site_config `feedback_inbox`(기본 `/home/frappe/feedback-inbox/<session>/`)에 넣어 담당 세션으로 보낸다; `PAGE_SESSION["Formula Library"] = "formula_library"`처럼 페이지별 담당 세션이 정해진다 [source: session-formula-library-part1 | as-of: 2026-11-24]
- feedback.py는 "Design Request"와 "Door Hardware Spec" 페이지 티켓을 design_request 세션([[session-design-request]])으로 보낸다 [source: session-design-request | as-of: 2026-12-02]
- 세션 쪽에서의 쓰기는 `feedback.apply()`로만 한다(`bench --site eclestra execute clestra_app.clestra_app.doctype.feedback.feedback.apply`) [source: session-formula-library-part1 | as-of: 2026-11-24]
- `APPLY_FIELDS` = `title`, `description`, `title_original`, `description_original`, `eclestra_page`, `issue_type`, `priority`, `status`, `resolution_notes`, `assigned_session` [source: session-formula-library-part1 | as-of: 2026-11-24]
- apply JSON 키: name, title, description, title_original, description_original, eclestra_page, issue_type, priority, status, resolution_notes, whats_new{title, title_kr, title_cn, title_jp, category, published, wiki_en/kr/cn/jp} [source: session-design-request | as-of: 2026-12-02]
- whats_new 구조: {title, title_kr, title_cn, title_jp, category, wiki_en/kr/cn/jp "/wiki-en/...", published:1}([[doctype-whats-new]]) [source: session-sales-order | as-of: 2026-12-07]
- `on_update`는 등록자 본인(`frappe.session.user == self.raised_by`)이 `title`, `description`, `screenshot`, `eclestra_link` 중 하나를 바꿨을 때만 담당 세션에 "updated by requester"로 다시 알린다; 코멘트나 상태만 바뀐 것은 세션에 가지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-24]
- 요청자가 티켓 제목·설명을 고치면 "updated by requester" 이벤트가 담당 세션에 다시 온다(FB-00353에서 제목 끝에 "for MPR" 추가) [source: session-project | as-of: 2026-12-02]
- Notification "Feedback Status Update"는 상태가 `Resolved|Rejected|Additional Details Required`가 될 때 `raised_by`에게 메일을 보낸다 [source: session-formula-library-part1 | as-of: 2026-11-24]
- 채널 이벤트 형식: "Feedback FB-xxxxx (new) — <모듈> / <유형> / <우선순위>", Requester, Record, Page, Title, Description; 중국어 원문 그대로 오기도 한다(FB-00352 "PBM 数据错误") [source: session-pbm | as-of: 2026-12-01]
- hooks.py: Communication `after_insert` → `feedback.feedback_thread.link_email_reply`: 등록자의 메일 회신을 그 피드백 담당 세션에 알린다 [source: repo-hooks | as-of: 2026-12-14]
- hooks.py: Comment `after_insert` → `feedback.feedback_thread.link_comment`: 등록자의 댓글을 담당 세션에 알린다 [source: repo-hooks | as-of: 2026-12-14]
- `feedback_link_newtab_v1.js`(app_include_js): Help 드롭다운의 "eClestra Feedback" 링크를 새 탭으로 연다 [source: repo-hooks | as-of: 2026-12-14]

## 메일 회신 수신
- 한때 모든 Email Account가 `enable_incoming: 0`이고 Feedback이 `email_append_to=0`이라 요청자의 메일 회신은 시스템에 들어오지 않고 회사 gmail 받은편지함에만 쌓였다(~2026-11-23까지) [source: session-formula-library-part1 | as-of: 2026-11-24]
- 그때의 수동 확인 경로: 상태로 목록 필터, Activity/Versions 탭(track_changes=1), gmail 받은편지함 [source: session-formula-library-part1 | as-of: 2026-11-24]
- 2026-11-23 다른 세션이 수신 경로(`feedback.py`, `feedback_thread.py`, `feedback_channel/server.py`, `hooks.py`)를 붙여, 메일 회신이 Communication으로 FB 문서에 붙고 담당 세션에 `feedback` 채널 이벤트로 전달된다; 제목이 `FB-00341`만이어도 올바른 문서에 매칭된다 [source: session-formula-library-part1 | as-of: 2026-11-23]
- 수신 메일 본문에 서명 블록이 그대로 붙어 온다 [source: session-formula-library-part1 | as-of: 2026-11-23]

## 처리 규칙과 회신 문체
- 티켓 회신은 영어 2문장, 주어 "I", 인사·서명·원인·내부 사정 없이 쓰고, 성별을 모르는 사람은 they/them으로 쓴다 [source: session-formula-library-part1 | as-of: 2026-11-24] [source: session-sales-order | as-of: 2026-12-07]
- In Progress로 바꿀 때 제목·설명을 영어로 쓰고 원문은 `*_original`에 둔다. 다른 세션 담당으로 넘길 때는 `eclestra_page`를 apply한다 [source: session-sales-order | as-of: 2026-12-14]
- 수정 후 빌드·재시작·커밋·회신 전에 멈추고 Waiting for Approval + PushNotification "FB-xxxxx ready: ..."를 보낸 뒤, 승인되면 커밋·배포하고 resolution_notes와 whats_new와 함께 Resolved로 바꾼다 [source: session-sales-order | as-of: 2026-12-07]
- 세션 처리 흐름: `feedback.apply`(JSON 파일)로 In Progress → 수정 준비 후 Waiting for Approval(PushNotification) → 사용자 승인 뒤 배포 → Resolved + 2문장 회신(주어 "I") + What's New 항목 [source: session-project | as-of: 2026-12-02]
- 처리 단계: 번역 → In Progress → 조사 → 수정 후 멈춤 → Waiting for Approval + PushNotification → 사용자 승인 후 배포 → Resolved와 영어 2문장 회신. 화면에 보이는 변경은 whats_new와 4개 언어 위키([[eclestra-wiki]]) 확인을 함께 한다 [source: session-design-request | as-of: 2026-12-02]
- PBM 세션은 수정을 준비한 뒤 배포·커밋·회신 전 사용자 승인을 기다리고, 승인 뒤 배포 → 브라우저 확인 → Resolved 회신 → What's New 4개 언어 등록 순으로 처리한다 [source: session-pbm | as-of: 2026-12-03]
- 상태 흐름(Project 세션 기준, 2026-12-14): In Progress → Additional Details Required 또는 Waiting for Approval → Resolved; resolution_notes는 영어, 주어 "I", 티켓 형식 [source: session-project | as-of: 2026-12-14]
- Waiting for Approval 상태의 Feedback 수정이 다른 세션의 HUP로 승인 전에 배포될 수 있어, 그런 미커밋 코드가 있으면 HOLD를 보낸다(Project 세션 절차, [[session-protocol]]) [source: session-project | as-of: 2026-12-14]

## Feedback 채널을 쓰는 비-Feedback 이벤트
- Formula Library 수식 검토 요청("Review Formula Library: <문서>")과 Session Board daily update는 Feedback 모양으로 feedback 채널에 오지만 Feedback 문서가 아니므로 `feedback.apply`를 쓰지 않는다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 수식 검토 요청은 `feedback-inbox/formula_library/` 아래 JSON 파일로 들어가 `feedback_channel/server.py`가 세션에 전달한다([[doctype-formula-library]]) [source: session-formula-library-part2 | as-of: 2026-12-04]

## 변경 이력
- 4de37573: SharePoint "eClestra Feedback" 리스트를 eClestra의 Feedback doctype(모듈 Clestra App)으로 옮기고 담당 Claude 세션에 자동 전달하게 했다 [source: repo-git-log-part2 | as-of: 2026-11-19]
- 4de37573: 필드는 SharePoint 리스트 열 그대로(eClestra Page·Issue Type·Status·Priority·Link·Resolution Notes·Design Team Review) + 한글 원문 보존용 `title_original`/`description_original`, 목록은 영문 title [source: repo-git-log-part2 | as-of: 2026-11-19]
- 4de37573: 이름 규칙 `'FB-.#####'` — `format:FB-{#####}`는 접두 없는 공용 카운터(tabSeries '')를 써서 106부터 시작했었다 [source: repo-git-log-part2 | as-of: 2026-11-19]
- 4de37573 권한: All 읽기·생성, 본인 것만 수정; status/resolution/requester는 permlevel 1(System Manager) [source: repo-git-log-part2 | as-of: 2026-11-19]
- 7b2ed18a: 등록자와의 대화를 Feedback 댓글란에서 — apply()에 "comment" 키 추가, 상태가 Additional Details Required로 바뀌면 resolution_notes를 Clea 댓글로 남기고 등록자에게 Mention 알림(종+메일, 링크는 #comment-<name>) [source: repo-git-log-part2 | as-of: 2026-11-23]
- 7b2ed18a: 등록자 댓글(Comment after_insert)과 메일 회신(Communication after_insert, 제목 FB-xxxxx 매칭, 등록 사용자만)을 담당 Claude 세션 inbox로 push한다 [source: repo-git-log-part2 | as-of: 2026-11-23]
- a66f89ec: 댓글 owner를 [[clea]] 사용자(비활성 Website User)로 바꾸고 등록자 알림 from_user를 Clea로 지정 [source: repo-git-log-part2 | as-of: 2026-11-24]
- FB 번호가 커밋 제목에 남은 수정: FB-00343(PBM app_country), FB-00344(키퍼/힌지 유리 조건), FB-00346(Volume L/M 제출 차단), FB-00347(복제 날짜·통화), FB-00350(표지 Zone CL/Base 짝), FB-00351(빈 SO 제출 차단) [source: repo-git-log-part2 | as-of: 2026-11-25]
- fc2dda54: Notifications의 What's New 탭을 frappe.io 소식 대신 eClestra What's New로(`whats_new.boot_feed` + extend_bootinfo); `as_clea()`로 feedback.apply·session_topic.note 세션 기록을 Administrator 대신 Clea로 남긴다 [source: repo-git-log-part2 | as-of: 2026-12-07]
- 2026-12-08 Clea 세션([[session-clea]])이 Feedback을 reload-doc해 `issue_type`에 "Document Request"를 추가했다(DB·JSON 필드 목록 동일) [source: session-project | as-of: 2026-12-08] [source: session-sales-order | as-of: 2026-12-08]

## 사례 (Formula Library)
- FB-00341 "Request to add a condition in Formula Library"(Formula Library / Enhancement / Medium, 2026-11-10 생성, 요청자 [[hye-jin-kim]]): Leaf Glazing 조건 추가 요청; 기술적으로 해결 후 상태를 `Additional Details Required`로 바꾸고 4번 행 under_cut·panel_crh=0 질문 2개를 요청자에게 보냈다 [source: session-formula-library-part1 | as-of: 2026-11-19]
- 2026-11-23의 FB-00341 메일 회신 이벤트(본문 "test")는 [[seyong]]의 수신 경로 시험이었고 상태·회신은 건드리지 않았다 [source: session-formula-library-part1 | as-of: 2026-11-23]
- FB-00341은 2026-11-19부터 "Additional Details Required" 상태로 열려 있었다(~2026-12-04까지); 요청자가 답 없이 `leaf_glazing`을 실제 수식에 쓰기 시작해, 2026-12-04 사용자 지시로 Resolved로 닫았다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- FB-00341 종료 회신에는 Leaf Glazing을 조건으로 쓸 수 있다는 내용과 Half Glazing 도어의 Panel CRH 입력을 확인해 달라는 내용을 넣었다 [source: session-formula-library-part2 | as-of: 2026-12-04]
- FB-00339: 2차 수식이 1차 leaf_width/leaf_height 문서에서 파생되게 해 달라는 요청(조건 테이블 복제 한계); 진단 후 `base_formula` 방식 제안, 사용자 승인 대기였다(~2026-11-27까지) [source: session-formula-library-part1 | as-of: 2026-11-19]
- FB-00339는 2026-11-27 승인되어 `base_formula`/`derived_expression`으로 구현·배포되었고 25건이 변환됐다([[doctype-formula-library]], [[leaf-dimension-formulas]]) [source: session-formula-library-part1 | as-of: 2026-11-27]
- 2026-11-27 보류 4건 확인 메일을 문서 작성자([[hye-jin-kim]])에게 `frappe.sendmail(now=True)`로 기본 발신 계정 Clea(SES)에서 보냈다(제목 "Formula Library: 4 offset formulas need your confirmation"); gmail 계정은 `default_outgoing: 0` [source: session-formula-library-part1 | as-of: 2026-11-27]
- 2026-11-29 기준 그 메일에 대한 회신은 없었다(수신 Communication 조회) [source: session-formula-library-part1 | as-of: 2026-11-29]

## 사례 (Project & Project Group)
- FB-00353(Project & Project Group / Other / Medium, 요청자 [[olivier-fleitz]], 2026-12-02 생성): MPR Region에 셋째 자리 7 "Oversea project" 추가 요청 → [[doctype-mpr-code]] 변경 후 같은 날 Resolved [source: session-project | as-of: 2026-12-02]
- FB-00362(Sales Order / Question / Medium, 요청자 [[nam-nguyen-trinh]], 2026-12-14): "Project ID registration" — Project Group Job ID([[code-job-id]])를 자동 대신 직접 입력하고 싶다는 요청(현지 ID 1J0-00556-00 → eClestra 1J0-30556-00 예). Job ID는 Project & Project Group 세션 영역이라 그쪽으로 넘겼다 [source: session-sales-order | as-of: 2026-12-14]
- FB-00362(Project & Project Group / Question / Medium, 요청자 [[nam-nguyen-trinh]], 2026-12-14 Sales Order에서 재배정): Additional Details Required로 추가 정보를 받은 뒤 같은 날 Resolved(공장 협의 후 재요청 안내) [source: session-project | as-of: 2026-12-14]

## 사례 (Sales Order)
- FB-00357(Sales Order / Bug / Medium, 요청자 Steven ZUO, [[taicang-factory]], 2026-12-03): "Summary appear colors that have been updated" — 색 확정 후에도 인쇄 Summary에 TBC가 남음. Door 색 → Leaf 색 전파, Summary는 Panel/Door/Leaf 색만 모으게 고쳐 커밋 db77280d, 같은 날 Resolved, What's New 4개 언어 [source: session-sales-order | as-of: 2026-12-03]
- FB-00357 요청자 회신은 "승인된 주문이니 amend해서 Leaf 행과 TC-P-AC-742 행 색을 SPBS04454로 바꾸라(Bulk Edit로 한 번에 가능)"는 영어 두 문장이었다 [source: session-sales-order | as-of: 2026-12-03]
- 그 사이 2026-12-13 점검 때 승인본은 42726-03이었고 Leaf 10행은 여전히 TBC였다; 세션은 Clea 이름으로 직접 고칠지 요청자에게 맡길지 사용자에게 물었다 [source: session-sales-order | as-of: 2026-12-13]
- FB-00357 대상 SO-1V3-17837-001-001-42726-02는 승인된 문서라 직접 고치지 않고 amend를 안내했으며, 요청자가 -04로 amend해 2026-12-14 승인되면서 Leaf 10행 모두 SPBS04454(Door와 같은 색)가 됐다([[doctype-clestra-sales-order]]) [source: session-sales-order | as-of: 2026-12-14]
- FB-00359(Sales Order / Enhancement / Medium, 요청자 [[dae-chun-yun]], 2026-12-11): "SO 복제 시 타겟 프로젝트 선택 시 오리지날 프로젝트을 디폴트값으로" → 복제 창 Target Project 기본값을 원본 프로젝트로, 커밋 3a4f7c86, Resolved [source: session-sales-order | as-of: 2026-12-11]
- FB-00360(Sales Order / Bug / Medium, 요청자 [[dae-chun-yun]], 2026-12-11): 같은 프로젝트 복제 때 Spec Code 중복 경고와 "Value too big" 메시지 → DHS 복사 생략과 Error Log 제목 140자 문제 수정, FB-00359와 함께 Resolved([[doctype-door-hardware-spec]]) [source: session-sales-order | as-of: 2026-12-11]
- FB-00360의 Spec Code 중복 경고는 FB-00359 수정(같은 프로젝트면 DHS를 복사하지 않음)이 운영에 반영되기 직전에 복제하다 나온 것으로 보였고, 반영 뒤 같은 조건 서버 호출은 경고 없이 끝났다; 요청자에게는 다시 해 보고 또 뜨면 알려 달라고 회신했다 [source: session-sales-order | as-of: 2026-12-11]
- FB-00361(Sales Order / Enhancement / Medium, 요청자 [[dae-chun-yun]], 2026-12-11): "S/O의 Revision파일을 복제할 경우 Revision 번호 함께 복제되는 현상" — 복제한 SO의 Revision 번호를 0으로 해 달라는 요청. 2026-12-11 필드 `no_copy`를 헤드리스로 시험하는 중이었고 이 자료에는 결과가 없다 [source: session-sales-order | as-of: 2026-12-11]

## 사례 (Design Request)
- FB-00166(DHS를 Project Group 단위로): On Hold(SharePoint 가져오기)였고 이전 해결 메모 "fixed"가 사실이 아니었다. DHS에 읽기 전용 Project Group 필드·목록 필터를 넣어 Resolved, What's New 항목 생성([[doctype-door-hardware-spec]]) [source: session-design-request | as-of: 2026-12-02]
- FB-00349: Project MPR이 바뀌었는데 DR 이름이 따라가지 않은 문제. DR 1건 이름을 고쳐 Resolved, 남은 Project·DR 이름 불일치는 보드 48로 Project 세션에 넘겨 2026-12-03 정리 완료([[doctype-design-request]]) [source: session-design-request | as-of: 2026-12-03]

## 사례 (Project Billing Master / BOM Creator)
- FB-00344 "Keeper 조건 설정 설명"([[alvin]]): 11-23부터 Resolved, 요청자 미회신으로 2026-11-30 보드에서 종료 [source: session-pbm | as-of: 2026-11-30]
- FB-00009는 Rejected, FB-00274는 Canceled(2026-12-01 기준 PBM/BOM 담당) [source: session-pbm | as-of: 2026-12-01]
- FB-00352(2026-12-01 배포, PBM 세션): Taicang P95·C45 도어도 Formula Library `Hinge Type - Mplus` 수식으로 Hinge Type을 자동 입력([[doctype-project-billing-master]]) [source: session-formula-library-part2 | as-of: 2026-12-01]
- FB-00352(Project Billing Master / Bug / Medium, Alvin ZHAO, 2026-12-01 15:24 KST, PBM-TC-26-177): CL-300·CL-300AS 자재 동시 출력 → Hinge Type 자동 채움 확장(8ca7678d), Resolved + What's New itlmeaoudk(EN/KR/CN/JP, 한국어 위키 링크) [source: session-pbm | as-of: 2026-12-01]
- FB-00352 회신 뒤 Notification Log(앱 알림)는 확인했지만 Email Queue로 메일이 나갔는지는 확인하지 못했다 [source: session-pbm | as-of: 2026-12-01]
- FB-00355([[hye-jin-kim]], PBM-KR-26-174 BOM Items SIZE 공란): 73329c41, Resolved; 사용자 지시로 "원래 LW/LH만 표시한 것은 사용자 요청이었고 이번 요청으로 OW/OH를 표시하게 바꿨다"는 추가 안내를 Clea 이름 댓글로 보냈다 [source: session-pbm | as-of: 2026-12-03]
- FB-00356(Hye Jin Kim, "PBM 인쇄물 SIZE 누락"): 인쇄 양식 4개 수정(6836b9d3), Resolved + What's New 2peafjnitr; SIZE 표기 위키 페이지는 없음 [source: session-pbm | as-of: 2026-12-03]
- FB-00358(2026-12-09, PBM 세션): BOM Creator override와 Draft로 되돌리기 버튼 수정 [source: session-formula-library-part2 | as-of: 2026-12-09]
- FB-00358([[doctype-bom-creator]] / Bug / Medium, Hye Jin Kim, 2026-12-09 17:00 KST, KR-M1-KSVO1850): Back to Draft 버튼 경로·after_insert 수정(ca64e8f0), Resolved + What's New ci1hai0ob3 [source: session-pbm | as-of: 2026-12-09]
- FB-00363: SO에서 Equal W를 켠 Pair Leaf의 BOM 부품이 PBM에서 전부 빠지던 문제로, PBM 세션이 2026-12-14 project_billing_master.py 5줄을 고쳤다(BOM Item Check 조건 equal_leaf_w·disassembled가 0이면 조건 없음으로) [source: session-sales-order | as-of: 2026-12-14]
- FB-00363([[alvin]], PBM-TC-26-200): Equal Leaf Width BOM 필터 수정(29a75f81), Resolved + What's New h3k9a5i4h7(위키 링크 없음) [source: session-pbm | as-of: 2026-12-14]
