# 결정 로그 (전체, 최신순)

> **요약** 2026-04-24부터 2026-12-14까지 세션·아티팩트에 남은 결정을 한 줄씩 모았다. 최신 결정이 위에 있고, 같은 결정이 여러 세션에 기록된 경우 하나로 합쳤다.
> 형식은 `날짜 — 결정 — 이유 (영역)`이다. 결정자가 기록에 있으면 이유 칸에 적었다(대부분 세용님).
> 아직 결정되지 않은 것은 [미결 사항](#open-issues)에 있다. 제안만 하고 결정 전인 것은 여기에 넣지 않았다.

## 지금도 유효한 핵심 원칙
다른 결정의 전제가 되는 것만 추렸다. 자세한 날짜와 이유는 아래 로그에 있다.

1. **데이터 쓰기는 Clea 명의**로 한다. Administrator로 남기지 않는다(2026-12-03, [Clea·AI](#clea-ai)).
2. **배포는 세용님 승인 후**, 다른 세션에 사전 통보하고 미커밋 `.py`를 확인한 뒤 HUP한다(2026-12-11, [멀티 세션 운영 규칙](#session-protocol)).
3. **작업 브랜치는 `main`** 하나다(2026-12-07, [서버·배포 운영](#server-ops)).
4. **회계는 국가별로 분리**한다. 공용 ERPNext GL은 다시 권하지 않는다(2026-12-02·03, [회계](#accounting)).
5. **Project 이름은 바꾸지 않는다**. 계약번호·연도를 화면에 보여 준다(2026-11-27, [Project](#project)).
6. **ID 변경은 연쇄로**: Contract No·MPR을 바꾸면 Project·DR·Draft CSO가 함께 바뀌고, 제출 CSO가 있으면 막는다(2026-12-02·03, [Project](#project)).
7. **Clestra DocType 27개 권한은 Role Permission Manager에서만** 바꾼다(2026-12-03, [권한](#permissions)).
8. **Formula Library 베이스 수정은 동의 후 갱신**이다. 저장할 때마다 복사하는 방식으로 되돌리지 않는다(2026-11-30, [Formula Library](#formula-library)).
9. **도면 자동화는 선제작요청서 엑셀부터** 한다. 도면 파싱은 검증용 2순위다(2026-12-14, [도면 자동화](#drawing-automation)).
10. **포장은 공장별 모드**: 구미 Top-down, 태창 Bottom-up(2026-10-15·11-09, [포장·QR](#packing-qr)).

## 2026-12: 운영 규칙·회계 분리·도면 자동화 방향이 정해졌다

### 2026-12-14
- 2026-12-14 — libredwg 0.15는 물량 산출 코드에서만 전체 경로로 쓰고, 미리보기는 0.13.4를 유지 — 0.15는 DWG 64/64를 변환하지만 SVG가 커서 미리보기 상한(25MB)을 넘음 ([도면 자동화](#drawing-automation))
- 2026-12-14 — 분석 서버(clestra-server)에 libredwg 0.15를 사용자 공간에 설치하고 NAS를 SMB로 직접 읽어 DWG 15,168개를 전수 분석 — AWS 경유 NAS API보다 빠르고 서버 자원이 큼, 사용자 승인 ([도면 자동화](#drawing-automation))
- 2026-12-14 — 자동화 PoC 1순위는 디자인팀 선제작요청서(차수별 시트) 가져오기, 도면 파싱(Drawing Import)은 다음 단계 — Netflix에는 DR이 없고 SO가 실제로 엑셀에서 입력됨 ([도면 자동화](#drawing-automation))
- 2026-12-14 — `PROJ-1K0-02360-000-001`과 `-002`(같은 Job의 중복 Project)는 병합하지 않음 — 사용자 결정. 02360은 목업·R200, 02373은 본계약 ([Project](#project))
- 2026-12-14 — Netflix 도면과 엑셀·SO의 LM 차이는 실측 때문에 생기는 정상 차이로 봄 — 사용자 확인 ([도면 작도 규칙](#drawings))
- 2026-12-14 — 양개 2000 도어의 힌지 기준(H:PC vs H:WC)과 DHS `-GEN-2000-01`은 지금 바꾸지 않음 — 실무자 확인 후 판단 ([Sales Order](#sales-order))
- 2026-12-14 — FB-00363: BOM Item Check 조건 값 0은 "조건 없음", Equal Leaf Width는 Leaf 폭만 정함(29a75f81) — 양개 문짝의 Leaf BOM 품목이 잘못 걸러지고 있었음 ([PBM](#pbm))
- 2026-12-14 — oc-mirror 폐기(폴더 삭제, 백업 tar 보관, nginx 블록 제거, 5e52238b) — 12-01 중지 후 쓰는 사람이 없음 ([One Clestra](#one-clestra))
- 2026-12-14 — FB-00362(K.K. Job ID를 현지 번호에 맞추기)는 "변경 가능, 단 공장 PBM의 Job ID도 바꿔야 하니 먼저 공장 협조를 받은 뒤 다시 요청"으로 회신하고 Resolved — Job ID 변경은 PBM 등 복사본에 자동 반영되지 않음, 세용님 지시 ([Project](#project))
- 2026-12-14 — Read Only API 역할 생성(견적·SO·설계 관련 6개 DocType 읽기·리포트만) — 세용님 Mac에서 도는 Netflix 검증 세션이 쓰기 위해 ([권한](#permissions))
- 2026-12-14 — HR 워크스페이스를 M365 바로가기 하나로 정리하고 옛 화면은 숨김 워크스페이스 HR Archive로 옮김, Accounts·HR Manager 프로필에 IT Admin 추가 — HR 담당자가 M365 계정 신청을 맡도록 ([서버·배포 운영](#server-ops))
- 2026-12-14 — M365 계정 신청 메일은 Clea 계정으로 보내고 서명은 "Best regards, Seyong EOM"으로 고정, 임시로 만든 개인 이름 Email Account는 삭제 — 세용님 요청으로 원래 방식으로 되돌림 ([서버·배포 운영](#server-ops))

### 2026-12-11
- 2026-12-11 — Clea 채팅에 마케팅 3기능(캠페인·게시물·승인) 추가, Claude Code 세션에 위임하는 방식은 기각 — 위임은 매번 승인이 필요하고 느리며 세션이 켜져 있어야 하고 비쌈. Clea는 요청자 권한 + Confirm으로 실행 ([마케팅](#marketing))
- 2026-12-11 — HUP 전에 다른 세션의 미커밋 `.py`를 확인하고 회신을 기다리는 단계를 추가 — 다른 세션의 HUP으로 승인 전 FB-00359 수정이 의도치 않게 배포된 사고 ([멀티 세션 운영 규칙](#session-protocol))
- 2026-12-11 — Marketing 이미지는 고유 파일명으로 저장하고 JPEG 재인코딩을 우회 — 브라우저 캐시로 옛 이미지가 보였고 quality 75로 화질이 떨어짐 ([마케팅](#marketing))
- 2026-12-11 — Duplicate SO: 같은 Project로 복사하면 Sub No를 유지하고 DHS를 재사용, 다른 Project로 복사하면 새 Sub No와 DHS 사본(3a4f7c86) — FB-00359/00360 사용자 요청 ([Sales Order](#sales-order))
- 2026-12-11 — `revision_no`를 no_copy, 기본값 "00"으로(5f42b69f) — 복제 SO가 원본 revision을 물려받던 문제(FB-00361) ([Sales Order](#sales-order))
- 2026-12-11 — Project Match 후보를 MPR 2번째 글자로 거르고(KR=K, HK=V·W) Year 필터 추가 — 세용님 요청 ([프로젝트 사진](#project-photo))
- 2026-12-11 — 아시아 전 지역 사진은 Dropbox 업로드 + 서울 NAS 이중 백업, 폴더명과 Project 이름이 다르면 Project Match 요청 — 세용님 계획 ([프로젝트 사진](#project-photo))
- 2026-12-11 — 기존 위키 revision-no에 SO 복제 절, marketing-post에 Clea 채팅 절 추가 — 기능 변경 반영 ([기존 eClestra 위키](#wiki-existing))

### 2026-12-10
- 2026-12-10 — 회계는 나라별로 eClestra 안에 구축하고 지급 결재(Payment Approval)는 1단계로 결재만 — 실제 지급과 장부는 현지 프로그램(인도는 Tally)에 남김 ([회계](#accounting))
- 2026-12-10 — 마케팅 게시 사진은 2024년 이후 촬영분으로 제한 — 세용님 결정 ([마케팅](#marketing))
- 2026-12-10 — marketing-post 위키를 EN·KR로 먼저 신설(CN·JP는 나중) — 마케팅 기능 공개 ([기존 eClestra 위키](#wiki-existing))
- 2026-12-10 — 라벨 프린터는 Packing QR의 company(공장) 기준으로 결정(71f1e3be) — K.K. 프로젝트에서 "Multiple printers available" 오류 ([포장·QR](#packing-qr))
- 2026-12-10 — CHKK(수령 측)는 `/pack` 보기 전용 + 수령 가이드 위키(556ee75e, 52bb4d08) — 수령 측이 공장 박스 내용을 바꿀 수 있었음 ([포장·QR](#packing-qr))
- 2026-12-10 — 팔레트 QR 토큰 보존(d3821c86), 태블릿 체크박스(e1cee106), Scan pallet 버튼(37426b83), Scan Add가 박스 라벨도 받음(605f9dda) — 태창 현장 사용 중 나온 문제 ([포장·QR](#packing-qr))
- 2026-12-10 — Packing list 사이즈 열 줄바꿈 허용(890741c6), 스캔 입력 비ASCII 경고(4a4fea2e) — 중국어 IME 깨짐은 기기 설정으로 해결 ([포장·QR](#packing-qr))

### 2026-12-09
- 2026-12-09 — 마케팅 게시물은 Visible 앨범 사진을 먼저 쓰고, 공개 여부 미정(NC) 앨범은 AI 편집 1장·고객명 없이 — 세용님 결정 ([마케팅](#marketing))
- 2026-12-09 — eClestra 로고·파비콘을 FreshMint로 교체, 코어 2곳 수정은 "코어 수정 목록"에 기록 — 브랜드 교체, 업데이트 후 재적용 필요 ([서버·배포 운영](#server-ops))
- 2026-12-09 — BOM Creator "Back to Draft" 버튼(55b9f765), FB-00358 수정(ca64e8f0), 버튼 라벨은 Clestra Korea 사용자만 한글(9c1a24ec) — 취소된 BOM Creator를 다시 쓰기 위해. 두 언어 동시 표기는 사용자가 원하지 않음 ([PBM](#pbm))
- 2026-12-09 — 포장 수량 점검 판정에 `detail_bom_items` 포함(fd429347) — 70FGS Leaf가 Missing으로 잘못 표시됨 ([포장·QR](#packing-qr))

### 2026-12-08
- 2026-12-08 — Document Request 도입: Excel 첨부 → Feedback → Main 세션 매핑·dry run → 세용님 승인 → Clea로 생성 — 대량 입력 통로가 필요하고 실행은 사람 승인 뒤에만 ([Clea·AI](#clea-ai))
- 2026-12-08 — SO 해석 규칙(live = 최고 revision, 색상 = 행 color, 제품 = item_type + product_type) 확정, Clea project_specs 규칙과 OC SO·OC Hardware Spec 허용 목록 추가(6f947b09, a4a75b82) — Clea가 프로젝트 사양을 정확히 답하도록 ([Clea·AI](#clea-ai))
- 2026-12-08 — AI 이미지 옵션 4가지(회의실 구성, POD 크기·환기, 촬영 시점, 문 색 12색)를 모두 채택 — 사진 1,000장 + POD 53장 분석 결과, 세용님 채택 ([마케팅](#marketing))

### 2026-12-07
- 2026-12-07 — 작업 브랜치를 `main`으로 전환(7e10f1d7)하고 옛 `zone-child-table-migration` 동결, 모든 세션 커밋·푸시 — GitHub main이 04-23에 멈춰 실제와 어긋남, 세용님 지시 ([서버·배포 운영](#server-ops))
- 2026-12-07 — Item DXF는 별도 DocType 없이 Item에 Attach 필드 "Drawing (DXF)"를 추가하고 private 기본 — 세용님 지시, Item 목록에서 도면 있음/없음으로 거르기 위해 ([도면 자동화](#drawing-automation))
- 2026-12-07 — Leaf가 없는 Door에 붙은 옵션은 첫 Leaf가 추가될 때 자동으로 옮김 — 옵션 자리 규칙 보완 ([Sales Order](#sales-order))
- 2026-12-07 — AI 사진 태그 v4(라벨 38개) 시험, 사진으로 판단할 수 없는 항목은 제외 — HK 영업팀·CHKK 피드백 ([프로젝트 사진](#project-photo))
- 2026-12-07 — AI Image Generation(Gemini) 1단계(13de1041)를 Photo 세션에서 Clea 세션으로 이관 — 세용님 지시 ([Clea·AI](#clea-ai))

### 2026-12-04
- 2026-12-04 — Formula Library에 `has_any()` 추가(62c42880)하고 실제 수식 17행 변환, 저장 후 검토 파이프라인(ed3d5dc3) 도입 — 두께 목록 조건을 짧게 쓰고 잘못된 수식을 빨리 찾기 위해 ([Formula Library](#formula-library))
- 2026-12-04 — 아스트라갈 행 순서 수정, 16행 40T 추가, `penel_crh` 오타 수정 후 FB-00341 Resolved — 12-01 A-COND 통합 뒤 아스트라갈 차감이 빠짐 ([Formula Library](#formula-library))
- 2026-12-04 — `COND(width-30)`을 General `width-30`으로 바꾼 것은 그대로 둠(폭이 없으면 -30) — 기존 `width-N` 문서와 같은 방식 ([Formula Library](#formula-library))
- 2026-12-04 — Formula Library 문서 이름은 결과식과 달라도 유지 — 사용자가 알아보기 쉽게 정한 이름이라는 사용자 지시 ([Formula Library](#formula-library))
- 2026-12-04 — Fabrication / Production Schedule 추가(df9b60c5) — 월간 보고용 생산 일정 ([PBM](#pbm))

### 2026-12-03
- 2026-12-03 — 세션의 데이터 쓰기는 Clea 명의(`as_clea`). Clea 계정은 System Manager + 업무 역할(KC Auditor 제외)이지만 disabled — 변경 이력에 Administrator가 남지 않게, 로그인은 막기 위해. 세용님 지시 ([Clea·AI](#clea-ai))
- 2026-12-03 — 파일 재작성 사고 후 "백업 → 크기 확인 → 컴파일 확인 → 재시작" 규칙 — hooks.py가 0바이트가 되어 33초 장애 ([서버·배포 운영](#server-ops))
- 2026-12-03 — KC Auditor 역할 생성(모회사 감사인 2명, 297 DocType 읽기·인쇄·리포트), 권한은 "읽기 + 수정"(생성·삭제 없음) — 모회사 감사 대응, 세용님 결정 ([권한](#permissions))
- 2026-12-03 — Clestra DocType 27개를 Custom DocPerm으로 전환, 권한은 Role Permission Manager에서만 변경 — 역할별 권한을 한곳에서 관리 ([권한](#permissions))
- 2026-12-03 — KC Auditor는 사진을 보지만 원본은 못 받음, 버튼은 숨기지 않고 회색(70c5533f) — 모회사 감사 대응 ([프로젝트 사진](#project-photo))
- 2026-12-03 — 회계는 공용 ERPNext GL을 쓰지 않고 국가별로 전표·장부·보고서 분리(`accounting_kr`) 재확정 — 세용님 확정, 공용 GL을 다시 권하지 말 것 ([회계](#accounting))
- 2026-12-03 — Notifications의 What's New 탭을 eClestra Whats New로 교체 — 기본 탭은 frappe.io 영어 소식이라 쓸모없음 ([서버·배포 운영](#server-ops))
- 2026-12-03 — 운영회의(Operation Meeting) → Monthly Business Review(MBR), Management KR → Business Review KR — Operations Review는 Site Operation과 헷갈리고 Management Review Meeting은 ISO 9001 용어 ([기존 eClestra 위키](#wiki-existing))
- 2026-12-03 — Project Photo 관련 일은 Photo 세션이 맡음 — 세용님 지시 ([멀티 세션 운영 규칙](#session-protocol))
- 2026-12-03 — CSO 옵션 자리를 Item의 Product Section으로 자동 결정(화면만, 저장 구조 그대로), 이미 입력된 SO는 그대로 — 해외 디비전이 문틀/문짝 입력 방식을 이해하지 못함 ([Sales Order](#sales-order))
- 2026-12-03 — Pair Door 옵션은 Leaf 1 / Leaf 2 중 선택, 선택지 "Frame"을 "Door"로 — 세용님 요청 ([Sales Order](#sales-order))
- 2026-12-03 — Product Section 값에 Door/Leaf/Panel 추가(Door 아래면 Door/Leaf처럼, Panel 아래면 그대로) — 세용님이 권장안 선택 ([Item 속성](#item-attributes))
- 2026-12-03 — Door 색상을 바꾸면 Leaf 행에도 전파(FB-00357, 화면만, db77280d) — 문짝 색상 누락 방지 ([Sales Order](#sales-order))
- 2026-12-03 — SO 행 Zone 재정렬은 제출할 때 한 번(eb3e184c), PBM-KR-26-174 번호를 SO에 맞춰 재번호 — 세용님 선택 ([Sales Order](#sales-order))
- 2026-12-03 — BMP 중복 생성 수정(03e77778): 중복 BMP 596건 삭제, 승인 SO 19건 재생성, 오류 메일 104건 삭제 — 한 요청에서 BMP 작업이 여러 번 등록됨 ([PBM](#pbm))
- 2026-12-03 — Door Cover 힌지 홀 수 불일치(Topic 84)는 고치지 않음 — 담당자 판단으로 입력하는 값 ([PBM](#pbm))
- 2026-12-03 — FB-00355(OW/OH SIZE 표기, 73329c41), FB-00356(인쇄 SIZE 칸, 6836b9d3) 반영 — 사용자 요청 ([PBM](#pbm))
- 2026-12-03 — 이름과 계약번호가 다른 Project 10건, MPR이 맞지 않는 18건 rename — Topic 87 사용자 결정 "MPR칸을 기준으로 ID를 업데이트" ([Project](#project))
- 2026-12-03 — `PROJ-3J0-00149-122-001`을 `-121-001`로 변경(Draft SO 포함) — SO Archive Index의 계약 121과 맞춤, 사용자 확인 ([Project](#project))
- 2026-12-03 — MPR 변경 시 Project·DR·Draft SO 이름 연쇄 변경, 제출 SO가 있으면 차단(d49747a8). 테스트용 99999 그룹 2건은 그대로 둠 — MPR 정정 수요, 사용자 결정 ([Project](#project))
- 2026-12-03 — 같은 이름 계열 DR을 작성 순서대로 -01, -02로 다시 매김(5건), DR 목록에 `job_id` 열·필터 추가(fc2a9e99) — 사용자 지시 ([Design Request](#design-request))
- 2026-12-03 — 포장 삭제 이력 조사(Topic 47)는 하지 않음, 포장 개선 4건(Topic 4)은 보류 — 사용자 결정 ([포장·QR](#packing-qr))
- 2026-12-03 — Item QR 수정분 커밋(d176754e) — 세용님 "커밋" 지시 ([포장·QR](#packing-qr))
- 2026-12-03 — 기존 위키에 accounting-kr 7개 페이지, team-monthly-report(KR 전용) 신설 — 회계 앱·팀장 월간 보고 사용법 안내 ([기존 eClestra 위키](#wiki-existing))
- 2026-12-03 — AI 태그와 Additional Features의 Auto Blind를 Blind로 합치고 Greenery에서 화분 제외 — 세용님 보드 댓글 ([프로젝트 사진](#project-photo))
- 2026-12-03 — Project Match "Document has been modified" 오류 수정(ea6f416f) — Link 칸 change가 두 번 와서 저장 요청이 두 번 나감 ([프로젝트 사진](#project-photo))

### 2026-12-02
- 2026-12-02 — 회계는 전표·장부·보고서까지 국가별로 분리, KC그린홀딩스부터, 코드보다 계획서를 먼저 확정 — 법인마다 세법·프로그램이 다름 ([회계](#accounting))
- 2026-12-02 — 회계 결정 1~3: 기준 제품은 더존 ERP-iU, 개발은 eClestra 사이트에서 하고 실제 이관 때 서버를 새로 구축, KC그린홀딩스의 다른 계열사는 제외 — 세용님 결정, 자료 이관 범위는 개발 후 결정 ([회계](#accounting))
- 2026-12-02 — "Change Contract No" 버튼(a4980cf6): Project·DR·Draft CSO 이름을 함께 바꾸고, 제출 CSO가 있으면 Cancel + Amend를 거치게 함 — Contract No 잠금 후 정정 수단이 필요 ([Project](#project))
- 2026-12-02 — MPR Region `7 = Oversea Project` 추가, `1V7`·`2V7` 생성 — FB-00353, 해외 프로젝트 구분 ([코드·ID 체계](#codes))
- 2026-12-02 — Project에 레퍼런스 필드 4개(disclosure, industry, reference_link, reference_remark) 추가(d8c2e99a), Project References 앨범은 유지 — 레퍼런스 관리를 Project에서도 하기 위해 ([Project](#project))
- 2026-12-02 — gumi 서버 사용 계획 주제를 닫고 Oracle 백업·CRM 파일·JSON 사본의 S3 보관 승인, S3 검증 전 gumi 포맷 금지 — 세용님 지시 ([One Clestra](#one-clestra))

### 2026-12-01
- 2026-12-01 — 사용자 company 변경을 System Manager로 제한(`block_company_change`) — 회사별 데이터 경계 보호 ([권한](#permissions))
- 2026-12-01 — oc-mirror 중지 — 11-19 이후 로그인 없음 ([One Clestra](#one-clestra))
- 2026-12-01 — SO Scan은 Clestra Korea 직원 전용, 관련 hooks·`_is_korea`·권한 예외를 한 세트로 커밋(11-27~12-01) — 다른 회사 파일 노출 방지 ([One Clestra](#one-clestra))
- 2026-12-01 — FB-00352: 태창 P95·C45 도어도 Hinge Type 자동 채움(8ca7678d) — 사용자 요청 ([PBM](#pbm))
- 2026-12-01 — Leaf 수식을 `A-COND(...)` 베이스로 통합 — Formula Library 작성자 작업, 이후 행 순서 문제가 생겨 12-04에 보정 ([Formula Library](#formula-library))

## 2026-11: 예산서(PCS)·수식 파생·Project 정리가 들어왔다

### 2026-11-30
- 2026-11-30 — PCS(예산서) 신설: 4단계(Initial/Agreed/Revised/Final), 서명 5단계, PCS Cost Code는 별도 마스터 — 기존 Cost Code에 넣으면 SO Computation 인쇄 행이 늘어남 ([견적·PCS](#quotation))
- 2026-11-30 — PCS 권한은 영업·설계·PM 역할에 delete/share 없이, Initial "prepared"만 Sales 역할 — 한국 PM 프로필에도 Sales User가 있어 Sales Manager/Estimate Manager로 구분 ([견적·PCS](#quotation))
- 2026-11-30 — PCS 자동 갱신은 Redis SET NX로 합침 — `enqueue(deduplicate)`는 작업 중 마지막 저장을 놓침 ([견적·PCS](#quotation))
- 2026-11-30 — PCS의 SO 금액은 (sub_no, serial_no)별 최신 revision, 공장 할인 후 sales, 인쇄 필터·딜러 VP는 끄고 계산 — 중복 revision과 표시용 옵션 제외 ([견적·PCS](#quotation))
- 2026-11-30 — PBM 단계 버튼 속도 개선(d74c329e), 추가 제안(Topic 29) 닫음 — 남은 느림은 수용 가능하다는 사용자 판단 ([PBM](#pbm))
- 2026-11-30 — FB-00344는 사용자 미회신으로 Closed — 승인 때 "잘못 설정한 조건은 반드시 설명"하라는 지시는 유지 ([PBM](#pbm))
- 2026-11-30 — 베이스 수식 저장 시 자동 전파를 없애고 "동의 후 갱신"(확인창)으로, "Conditions is required" 오류 수정(b153764d, f434f5d5) — Formula Library 작성자 요청, 저장마다 복사로 되돌리지 말 것 ([Formula Library](#formula-library))
- 2026-11-30 — 수식 빌더 영어화(200cceda), formula-library 위키 4개 언어 게시 — 다른 디비전 사용자용 ([Formula Library](#formula-library))
- 2026-11-30 — 블루그레이 테마 v2 적용(b2c0c2cf), 기존 위키 스크린샷은 유지하고 고칠 때만 다시 촬영 — 재촬영 부담 ([기존 eClestra 위키](#wiki-existing))

### 2026-11-27
- 2026-11-27 — One Clestra SO를 CSO와 같은 형태로 쓰고 Oracle은 수정하지 않으며, 같은 job_id는 Project Group으로 묶음 — 세용님 의도 ([One Clestra](#one-clestra))
- 2026-11-27 — Project 이름은 바꾸지 않고 선택 화면에 "계약번호 · 연도"를 표시: 이름 변경 1,012건 취소, 중복 47쌍·APPLE 054건·Project Group 2건 병합, `oc_project_name` 3,955건 채움 — 링크·복사본 11,000여 건 영향 회피, 세용님 결정 ([Project](#project))
- 2026-11-27 — SO Scan으로 신규 Project 590건 생성(customer `UNKNOWN MIGRATED`, 계약번호·연도 비움, MPR은 PDF에서 판독) — SO Scan 문서를 Project에 연결하기 위해, 사용자 확인 ([Project](#project))
- 2026-11-27 — `oc_project_name`·`project_year` 필드 추가, 저장 시 공백 정리(55598634) — 원본 이름 보존, 공백 불일치 방지 ([Project](#project))
- 2026-11-27 — Project Match 후보에 contract_no·project_year를 보여 주고 연도 가까운 순 정렬(e813390d) — 같은 Job의 여러 계약 구분 ([프로젝트 사진](#project-photo))
- 2026-11-27 — Job ID 대상에서 Clestra Crissier/UK 제외 — 사용자 결정 ([코드·ID 체계](#codes))
- 2026-11-27 — DHS에 Project Group 필드 추가(FB-00166, b682db0a) — DHS를 Project Group 단위로 공유 ([Sales Order](#sales-order))
- 2026-11-27 — 베이스·파생 수식(`base_formula` + `{BASE}`) 구현, 오프셋 29쌍 중 25건 변환(값 차이 0, 4건 보류) — 사용자 승인, 조건행 복제와 드리프트 제거 ([Formula Library](#formula-library))
- 2026-11-27 — Packing QR `on_trash`에 잘못 붙은 whitelist를 `check_packed_vs_billing`으로 되돌림(47b564d6) — Check Qty vs Billing 403 오류와 11-11~11-27 권한 구멍 ([포장·QR](#packing-qr))
- 2026-11-27 — PBM 문서 응답 gzip 배포 — 큰 PBM 응답 속도, 백업 후 진행 승인 ([PBM](#pbm))
- 2026-11-27 — `/pack` 한국어 번역 78개 추가, KR 위키 `/pack` 화면 교체 — 한국 화면이 영어로 보임 ([포장·QR](#packing-qr))
- 2026-11-27 — `clestra.t`가 없는 폼은 영문 스크린샷 1벌을 4개 언어가 공유 — 해당 폼 라벨이 항상 영문 ([기존 eClestra 위키](#wiki-existing))
- 2026-11-27 — Clea 봇 파일은 봇 브랜치에 경로 단위로 미러 — 봇 브랜치를 merge·checkout하지 않기 위해 ([Clea·AI](#clea-ai))

### 2026-11-26
- 2026-11-26 — 기존 위키 item-qr을 Print (PBM Style) 중심으로 재작성, Remark·Zone 표시 버그 수정 — 실제 인쇄 화면과 맞추기 ([기존 eClestra 위키](#wiki-existing))
- 2026-11-26 — AI 사진 태그 v2 규칙(LED Profile 제거, Glass Film·Pair Door·색 태그 등 추가) — 세용님 지시 ([프로젝트 사진](#project-photo))
- 2026-11-26 — 앨범 안 `Hidden` 하위 폴더도 숨김(ca651138) — 숨겨야 할 사진 187장이 전체 공개로 들어옴 ([프로젝트 사진](#project-photo))
- 2026-11-26 — NAS 일일 동기화 Scheduled Job을 수동 등록(03:00 KST) — 11-23 이후 migrate가 없어 한 번도 돌지 않음 ([프로젝트 사진](#project-photo))
- 2026-11-26 — 사진 태그 권한은 나중에 결정(보드 9 On Hold) — 세용님 "권한은 나중에" ([프로젝트 사진](#project-photo))
- 2026-11-26 — 포장 ± 버튼 태블릿 수정(5852d6e7) — 태블릿에서 눌리지 않음, 12-03 현장 확인 후 종료 ([포장·QR](#packing-qr))

### 2026-11-03 ~ 11-20
- 2026-11-20 — clea.com 도메인은 바로 살 수 없다고 판단(이미 등록돼 있음), 매입 여부는 미결 — 도메인 조회 결과 ([Clea·AI](#clea-ai))
- 2026-11-19 — Drawing Matcher를 벡터 기반(DXF/SVG/PDF/DWG)으로 구현 — 래스터보다 정확하고 크기·회전·대칭에 불변 ([도면 자동화](#drawing-automation))
- 2026-11-19 — FB-00339 해결은 엔진 수정 대신 저장 시점 파생(`base_formula`)으로 제안 — 오프셋 문서 54건·조건행 273개 복제와 드리프트 ([Formula Library](#formula-library))
- 2026-11-12 — 상세도면(Detail Drawing) 설계 검토와 영문 메일 초안 작성, go/no-go는 세용님이 결정 — 요청자의 목록·샘플 대기 ([도면 작도 규칙](#drawings))
- 2026-11-11 — 상세도면 목록은 SharePoint + PowerShell 대신 eClestra 안 Detail Drawing DocType으로 권장, PR #1 작성(테스트는 eClestra 환경) — M365 앱 승인이 오래 걸리고 SharePoint가 느림 ([도면 작도 규칙](#drawings))
- 2026-11-10 — Formula Library `track_changes` 켬(85ff73b7) — 사용자 요청 ([Formula Library](#formula-library))
- 2026-11-10 — Leaf 속성(leaf_glazing 등)을 PBM·SOF 수식 변수로 공급(f793b450, 23ca2776) — FB-00341, Leaf Glazing을 조건으로 쓰기 위해 ([Formula Library](#formula-library))
- 2026-11-09 — `open_width`/`open_height`를 결과식 허용 변수에 추가(4167d082) — 미허용 변수 오탐 ([Formula Library](#formula-library))
- 2026-11-09 — 태창 새 포장 문서는 기본 Bottom-up, Top-down 행 삭제 비활성화(Assign Pallet → Unassigned로 대체) — 태창 회신 반영 ([포장·QR](#packing-qr))
- 2026-11-03 — 리눅스 커널 취약점(CVE-2026-98432)은 앱 저장소와 무관한 서버 커널 조치 대상으로 판단 — 저장소에 인프라 파일이 없음, 적용 여부는 확인 필요 ([보안 원칙](#security))

## 2026-08 ~ 10: 포장 모드·수식 체계·Item 코드가 정리됐다
- 2026-10-15 — 기존 포장 흐름을 바꾸지 않고 두 번째 모드(Bottom-up) 추가, 포장 문서별로 모드 지정, 품목 바코드는 Item 코드가 아닌 짧은 고유 번호 — 태창 품목 코드가 길어 카메라 판독이 어려움 ([포장·QR](#packing-qr))
- 2026-10-13 — QR은 완제품 단위로 유지(부품별 라벨 없음), 중국어 품명 라벨·포장 시 수량 입력을 우선 과제로 — 태창 피드백 ([포장·QR](#packing-qr))
- 2026-10-13 — Clestra Quotation EN/KR 인쇄 서식 작성 — 견적 출력 ([견적·PCS](#quotation))
- 2026-09-15 — Clestra Korea 도어 Leaf 폭 수식 5개를 도어 속성 조건으로 전환(27484d5), 태창 수식은 유지 — 코드 세트 관리 부담. 세션 기록은 10월로 적음(확인 필요) ([Formula Library](#formula-library))
- 2026-09-10 — Formula Code Set 도입, 수식 74개를 결과 동일하게 재작성 — 프레임 추가 시 수식 대신 세트만 편집 ([Formula Library](#formula-library))
- 2026-09-10 — 재작성 중 발견한 기존 수식 오류 5건은 자동 수정하지 않고 결정 대기 — 고치면 계산값이 바뀜 ([Formula Library](#formula-library))
- 2026-08-17 — One Clestra 사용자 접속 차단(08-16), 매일 cron 이관 중단 — eClestra로 전환 ([One Clestra](#one-clestra))
- 2026-08-13 — Item 코드 접두어 전면 통일(`item_code` = `name` = `{abbr}-{pure}`) — PBM·Formula가 접두어 코드를 요구. 실행 결과는 다른 출처 확인 필요 ([Item](#item))
- 2026-08-07 — 기존 위키에 QR Code 사이드바 그룹 신설, Job ID 국가표에서 France·USA 제거·Singapore 6 추가(코드에는 7·8 유지) — QR 기능을 한곳에 모음, 사용자 지시 ([코드·ID 체계](#codes))
- 2026-08-06 — job-id 위키 신설(KR) — One Clestra 번호를 이어 쓰는 규칙과 "같은 Job = 같은 사양" 안내 ([기존 eClestra 위키](#wiki-existing))

## 2026-04 ~ 07: 코어 수정을 앱으로 옮기고 레거시를 이관했다
- 2026-07-31 — oc-mirror(One Clestra 읽기 전용 웹) 구축 — 레거시 데이터 조회 ([One Clestra](#one-clestra))
- 2026-07-30 — 기존 위키 KR·번역본을 구조 기준으로 동기화, hinge-auto-assignment는 KR 전용 유지 — 언어 간 내용 차이 제거, 한국 공장 규칙 ([기존 eClestra 위키](#wiki-existing))
- 2026-06-10 — One Clestra Project를 eClestra로 이관 — 이때 생긴 "-001" 쌍둥이 Project 99쌍의 병합은 미결 ([One Clestra](#one-clestra))
- 2026-05-14 — Frappe CSS/JS 직접 수정분을 앱 include로 이관 — 코어 drift 제거 ([전체 데이터 모델](#data-model))
- 2026-05-13 — BOM Creator / BOM Creator Item을 클래스·RPC override로 이관 — 코어 수정 제거 ([전체 데이터 모델](#data-model))
- 2026-05-10 — Item Custom Field를 ERPNext 직접 수정에서 패치로 이관, `item_code` unique 해제 — upstream 복원, 회사별 Item 분리 ([Item](#item))
- 2026-05-07 — ALTO(AT-*) Item 코드 56건 변경 — 신규 코드 체계 ([Item](#item))
- 2026-04-24 — KR Item 코드 85건 신규 체계로 변경, BOM 도어 프레임·Formula Library 코드 일괄 갱신 — 신규 코드 체계(예 MP-P1B-P-…) ([Item](#item))
- 2026-04-24 — 환율 자동화와 Customer 대시보드를 ERPNext 직접 수정에서 clestra_app(scheduler, override)으로 이관 — upstream 복원 ([전체 데이터 모델](#data-model))

## 날짜가 기록되지 않은 결정
- (날짜 확인 필요) — Item docname에 회사 약어 접두어를 붙이고 이중 접두어는 되돌림 — 여러 회사 운영 ([Item](#item))
- (날짜 확인 필요) — Project 이름 규칙을 `PRO-{division}-YY-###`에서 `PROJ-{mpr}-{job}-{contract}-###`로 변경, 옛 이름 192건은 유지 — MPR·Job·Contract 기반 ID 통일 ([코드·ID 체계](#codes))
- (날짜 확인 필요) — Product Color 자동 생성은 `_validate_links` monkey-patch로 구현 — 링크 검증이 before_validate 훅보다 먼저 실행됨 ([Item 속성](#item-attributes))
- (날짜 확인 필요) — SO Door의 Ceiling Visible이 비어 있으면 PBM에서 자동 채우지 않고, SO 값이 있으면 유지 — 사용자 결정 ([PBM](#pbm))

## 관련 페이지
- [미결 사항](#open-issues) — 아직 결정되지 않은 것
- [멀티 세션 운영 규칙](#session-protocol) · [서버·배포 운영](#server-ops) · [Clea·AI](#clea-ai)
- [Project](#project) · [Sales Order](#sales-order) · [PBM](#pbm) · [Formula Library](#formula-library) · [회계](#accounting)
- [출처](#sources)

## 출처
- 세션 "Wiki" (2026-07-30 ~ 12-14), "Photo" (11-26 ~ 12-14)
- 세션 "eClestra Main" (2026-12-03 ~ 12-14), "Account" (2026-12), "Clea" (2026-11 ~ 12-14), "clea.com" (2026-11-20), "CVE" (2026-11-03)
- 세션 "Sales Order" (2026-08-25 ~ 12-14), "Quotation" (11-30 ~ 12-14), "One Clestra" (08-21 ~ 12-14)
- 세션 "PBM (Project Billing Master)" (2026-11-30 ~ 12-14), "QR" (11-30 ~ 12-14), "Formula Library" (10-16 ~ 12-14)
- 세션 "Drawings management", "Drawing list automation setup", "vector drawing matcher", "Design Request", "Netflix Seoul 프로젝트 파일 검증" (2026-11-11 ~ 12-14)
- 세션 "Project & Project Group" (2026-11-12 ~ 12-14)
- 아티팩트 "eClestra 도면 기반 견적·설계·SO 자동화 분석" — https://claude.ai/artifact/J616Wes64QbETGaamBYsTW (2026-12-14)
- 아티팩트 "eClestra 회계관리 구축 계획 (한국 · KC그린홀딩스 1차)" — https://claude.ai/artifact/5vVGnShotXRvRogDoCcpj9 (2026-12-02)
- 아티팩트 "Door Attribute Conditions" — https://claude.ai/artifact/2bFhntbKfaJYiAtQfepNy6 (2026-09-15)
- 아티팩트 "Formula Code Sets" — https://claude.ai/artifact/M6AF1e2guyqSnrKZkgp5GF (2026-09-10)
- 아티팩트 "item_reversal_plan.md" — https://claude.ai/artifact/LYJrJ9qRAmPv8g7SEt83S6 (2026-08-13)
- 아티팩트 "Reply to Freddy — QR Label feedback" — https://claude.ai/artifact/MbPjPgK4NS4g4SYFFTnEic (2026-10-13)
- 아티팩트 "Reply to Freddy — bottom-up packing implemented" — https://claude.ai/artifact/SPDKUDSyZEXbFhp5grL87y (2026-10-15)
- 아티팩트 "Taicang Packing Reply" — https://claude.ai/artifact/4GYjHzhSqMX4TPsGqEpSsd (2026-11-09)
- GitHub `unspaces/clestra_app` `main` (코드 커밋 2026-02-06 ~ 2026-05-15, 마지막 `9d1ae84`)
