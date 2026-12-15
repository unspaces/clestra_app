---
name: _index
description: 이 지식 위키의 첫 화면. 맨 위 "Where to start" 지도에서 주제별로 먼저 열 노드를 고르고, 아래 목록에서 파일마다 한 줄 설명을 찾는다.
---
## Where to start

한 줄에 한 영역. 먼저 열 노드 1~3개와 각 노드가 답하는 것.
- 처음이라면: [[eclestra]](사내 ERP 전체 모습) · [[clestra]](그룹과 법인) · `escalations.md`(지금 위험한 것·결정 대기)
- 법인·공장: [[clestra-korea]](한국 법인·설계·구미) · [[clestra-china]](중국·태창) · [[taicang-factory]](포장 현장)
- 서버·배포·여러 세션 운영: [[server-operations]](배포·재시작·백업) · [[session-protocol]](사전 통보·hold 규약) · [[frappe-erpnext]](기반 버전·업데이트)
- 견적: [[quotation-process]](흐름) · [[doctype-clestra-quotation]](견적 문서) · [[quotation-drawing-rules]](견적 도면 표시 규칙)
- 수주(SO): [[doctype-clestra-sales-order]](SO 필드·규칙·이력) · [[sales-order-process]](흐름) · [[preproduction-request]](선제작 요청)
- 프로젝트·번호 체계: [[doctype-project]](Project·Project Group) · [[code-project-number]](MPR+Job ID+Contract) · [[code-job-id]](Job ID 규칙)
- 청구·BOM: [[doctype-project-billing-master]](PBM) · [[bom-explosion]](BOM 전개) · [[doctype-formula-library]](수식 라이브러리)
- 도어 수식: [[leaf-dimension-formulas]](Leaf 치수) · [[code-formula-code]](수식 코드 이름) · [[formula-builder]](작성 도구)
- 품목(Item): [[doctype-item]](필드·규칙) · [[code-item-code]](코드 체계) · [[artifact-item-reversal-plan]](item_code 되돌리기)
- 설계 요청·도면: [[doctype-design-request]](설계 요청) · [[drawing-automation]](도면 기반 자동화) · [[design-drawing-standard]](DWG 작도 표준)
- 포장·QR·라벨: [[packing-and-qr-labels]](업무 전체) · [[pack-page]](/pack 화면) · [[label-print-agent]](라벨 인쇄 에이전트)
- 현장 사진: [[doctype-project-photo]](사진 문서) · [[nas-photo-sync]](NAS 동기화) · [[photo-ai-labeling]](AI 태그 시험)
- 레거시 이관: [[one-clestra]](옛 CRM/ERP) · [[one-clestra-migration]](이관 과정) · [[oc-mirror]](읽기 전용 화면)
- 회계: [[accounting-kr]](한국 회계 앱) · [[artifact-accounting-plan]](구축 계획) · [[kc-green-holdings]](1차 적용 대상)
- AI·Clea: [[clea]](사내 AI 도우미) · [[ai-adoption]](AI 도입 추진) · [[artifact-ai-adoption-plan]](EXCOM 발표)
- 마케팅·브랜드: [[doctype-marketing-post]](SNS 게시 도구) · [[clestra-brand-guide]](브랜드 가이드) · [[session-marketing]](작업 기록)
- 위키·사내 문서: [[eclestra-wiki]](다국어 사용 안내 위키) · [[wiki-kb]](비공개 지식 베이스)
- 권한·역할: [[artifact-permission-worksheet]](DocType 권한 배정) · [[role-kc-auditor]](감사인 계정) · [[role-kr-design-team]](설계팀)
- 사람: [[seyong]](변경을 결정·승인하는 사용자) · [[hye-jin-kim]](수식 작성) · [[jenny-lee]](한국 영업본부)
- 고객 프로젝트 사례: [[netflix-seoul]](파일 검증 사례)
- 작업 세션별 기록: 아래 "작업 세션(워크스트림)" 절의 session-* 노드(범위·기간·결과·미결)
- 출처별 관계·수치·질문: 아래 relations/·metrics/·open_questions/ 절(자료 한 건당 파일 하나)


# 목록(catalog)

파일마다 한 줄. 실체 노드는 `entities/<slug>.md`이고 [[slug]]로 링크한다. 출처별 파일은 맨 아래에 있다.


## 회사·사이트·조직·사람 (34)

- [[alvin]] — Taicang 공장 포장 현장 사용자. 팔레트 QR을 손 스캐너로 찍게 해 달라고 요청한 사람
- [[chris-lai]] — Chris LAI. Clestra Hong Kong(HK) 쪽 담당자; AI 사진 태그에 의견을 보내고 HK 미연결 사진 폴더 검토를 제안
- [[clestra]] — Clestra 그룹(Clestra Hauserman). 시스템 파티션·도어를 설계·생산·시공하는 회사 그룹
- [[clestra-asia-division]] — 아시아 법인들을 묶는 조직 단위. eClestra 개발·IT(1명)가 소속되어 AI 도입을 EXCOM에 제안한 주체
- [[clestra-china]] — 중국 법인. 중국 영업과 태창 공장
- [[clestra-france]] — 프랑스 법인(Illkirch/Paris, CIC FRANCE)
- [[clestra-hong-kong]] — 홍콩 법인
- [[clestra-india]] — 인도 법인과 푸네 공장
- [[clestra-kk]] — 일본 법인 Clestra K.K.
- [[clestra-korea]] — 한국 법인. 영업·설계(디자인팀)·PM, 구미 공장 운영
- [[clestra-singapore]] — 싱가포르 법인
- [[dae-chun-yun]] — 영업 담당(Sales) 사용자. 인도(Mumbai) 프로젝트도 맡으며 2026-12 SO 복제 관련 Feedback FB-00359·00360·00361 요청자
- [[excom]] — Clestra 경영위원회(EXCOM). 2026-11 IT의 AI 도입 제안과 예산 결정 요청을 받은 의사결정 기구
- [[freddy]] — QR 라벨·포장 현장 흐름에 대해 워크플로 다이어그램과 함께 상세 피드백을 보낸 사람(Seyong이 2026-10-13 항목별 답장)
- [[gilles]] — Gilles. Clestra Asia 마케팅 관계자로 Marketing Manager 역할과 Clea 권한을 가진 사용자
- [[gumi-factory]] — 한국 구미 공장. 생산·포장
- [[hye-jin-kim]] — Hye Jin Kim. Formula Library 수식(leaf 치수 조건 등)을 직접 작성하고 FL 관련 Feedback을 올리는 eClestra 사용자
- [[jenny-lee]] — Jenny LEE(LEE S.J). Clestra Korea 영업본부(Sales Division - KR) 책임 임원; 2027-01-01부터 조직도상 겸직 표시
- [[jung-min]] — Jung-min. Marketing Manager 역할로 Marketing Post 도구를 쓰고 게시물을 승인할 수 있는 사용자
- [[kc-green-holdings]] — 모회사 KC그린홀딩스. 회계관리 1차 적용 대상
- [[nam-nguyen-trinh]] — Clestra K.K.(일본) 사용자. FB-00362로 Job ID를 현지 ID에 맞춰 직접 정하게 해 달라고 요청한 사람
- [[olivier-fleitz]] — eClestra 사용자(해외 프로젝트 담당). FB-00353으로 MPR Region "Oversea Project"(셋째 자리 7) 추가를 요청한 사람
- [[pune-factory]] — 인도 푸네 공장
- [[role-factory-technical-support-team]] — Factory Technical Support Team 역할. 공장 기술지원팀 사용자 역할로 Item Price 등 참조 doctype 읽기 권한을 가진다
- [[role-kc-auditor]] — KC Auditor 역할. 모회사 KC그린홀딩스 감사인용 eClestra 계정 역할(사진 열람은 되고 원본 다운로드는 막힘)
- [[role-kr-accounting-manager]] — accounting_kr의 승인 역할 KR Accounting Manager. 전표 승인·승인해제·예산 승인
- [[role-kr-accounting-user]] — accounting_kr의 입력 역할 KR Accounting User. 전표·기준정보 입력
- [[role-kr-design-team]] — Clestra Korea 설계팀(디자인팀). 품목 Product Section 정리, 선제작 요청서 작성, HW Spec 규칙 표 담당 후보
- [[role-kr-team-leader]] — KR Team Leader 역할. 한국 팀장(팀 월간보고 작성자)에게 Business Review KR 워크스페이스를 열어 주는 Frappe Role
- [[seyong]] — eClestra 변경을 결정·승인하는 사용자. 각 작업 세션의 요청자
- [[taicang-factory]] — 중국 태창(Taicang) 공장. 포장·QR·라벨 운영
- [[takako-suzuki]] — Takako SUZUKI. Clestra K.K.(일본, CHKK) 쪽 담당자; AI 사진 태그에 CHKK 팀 의견을 보냄
- [[unknown-migrated]] — 고객이 확인되지 않은 이관 Project에 넣는 자리표시 고객 "UNKNOWN MIGRATED
- [[vladimir-popovic]] — 상세도면(Detail Drawing) 검색 목록을 SharePoint로 만들자고 요청한 외부/해외 측 연락 상대. "Vladimir"로 부른다

## 시스템·인프라·외부 서비스 (25)

- [[aws-s3]] — eClestra가 쓰는 AWS S3(서울 리전). 파일 저장 버킷과 One Clestra 원본 보관(아카이브) 버킷
- [[claude-api]] — Anthropic Claude API. Clea 답변(Sonnet)과 Marketing Post 문구·사진 선택(Opus)에 쓰는 외부 LLM API
- [[clea]] — eClestra 안의 AI 도우미(Clestra Bot)
- [[clestra-server]] — 사무실 tailnet에 있는 사내 GPU 서버. 도면 매칭 서버와 DWG 수량 산출·규칙 분석 도구가 돈다
- [[douzone-erp-iu]] — 더존 ERP-iU 회계관리. 모회사 KC그린홀딩스의 현행 회계 시스템이자 accounting_kr의 모방·이관 원본
- [[eclestra]] — Clestra의 ERP. Frappe/ERPNext 15 위에 커스텀 앱을 얹은 사내 시스템(eclestra.com)
- [[eclestra-wiki]] — eClestra 안의 Frappe Wiki 앱 위키(다국어 사용 안내)
- [[ecount]] — 이카운트 ERP. 한국 회계 비교·이관 대상
- [[frappe-erpnext]] — eClestra의 기반 프레임워크 Frappe / ERPNext
- [[gumi-server]] — One Clestra의 Oracle DB(CH)와 첨부파일 폴더가 있는 Windows 서버 "gumi". 원본 보존 백업 대상이며 사용자가 다른 용도로 재활용할 계획
- [[instagram]] — Instagram(Meta). Marketing Post가 게시하는 SNS 채널(clestra_asia 등 계정); Meta 앱·시스템 사용자 토큰으로 연결
- [[jitsi-meet]] — Jitsi 화상회의 시범 서버(meet.eclestra.com)와 eClestra /meet 진입점(JWT 발급). eClestra 사용자만 사내 화상회의에 들어가게 하는 관문
- [[kingdee-k3]] — Kingdee K3. 중국 법인의 현행 회계 프로그램(eClestra 이관 대상)
- [[libredwg]] — DWG를 DXF·SVG로 바꾸는 오픈소스 라이브러리. eClestra 도면 미리보기와 DWG 수량 산출·규칙 분석에 쓰인다
- [[m18-erp]] — M18 ERP. 홍콩·싱가포르 법인의 현행 회계 프로그램(eClestra 이관 대상)
- [[microsoft-copilot]] — Microsoft 365 안의 Copilot·Copilot Chat. AI 도입 계획에서 M365 사무 업무용 AI로 역할을 나눈 도구
- [[nano-banana]] — Google Gemini 이미지 모델 Nano Banana(nano-banana-2.1). Marketing Post의 AI 이미지·AI 편집에 쓰는 외부 모델
- [[nvidia-dgx-spark]] — NVIDIA DGX Spark 워크스테이션. AI 도입 계획에서 로컬 LLM·Clea 개발·시험용 PC 2대로 예산에 올린 장비
- [[oc-mirror]] — eclestra.com/oneclestra/ 에서 One Clestra 화면을 읽기 전용으로 보여 주던 웹 미러(FastAPI). 2026-12-01 정지, 2026-12-14 정리(폴더 삭제·nginx 경로 제거)
- [[one-clestra]] — 2020~2026에 쓴 레거시 CRM/ERP. eClestra로 이관
- [[raven]] — Raven. Frappe용 채팅 앱; 2026-11-23 eClestra 벤치에 v2.8.11을 설치해 apps.txt에 등록했다(앱 코드는 별도 clone)
- [[synology-nas]] — 사내 Synology NAS. 사진·SO 스캔·디자인팀 자료 저장
- [[tally]] — Tally 회계 소프트웨어. 인도 법인의 현행 회계 프로그램(eClestra 이관 대상)
- [[wiki-kb]] — eClestra 위키 안의 비공개 회사 지식 베이스(Wiki Space "지식 베이스", 주소 wiki-kb); System Manager만 열람
- [[xero]] — Xero 회계 소프트웨어. 일본 법인의 현행 회계 프로그램(eClestra 이관 대상)

## eClestra 앱·모듈·화면 (10)

- [[accounting-kr]] — 국가별 회계 커스텀 앱 accounting_kr
- [[business-review-kr]] — Business Review KR 워크스페이스(옛 Management KR). 한국 팀장용 월간 경영회의·팀 보고 화면 모음
- [[clestra-app]] — eClestra의 주 커스텀 Frappe 앱 clestra_app
- [[fabrication-project-match]] — Fabrication Project Match 페이지(/app/fabrication-project-match). 디자인 스케줄(Fabrication Schedule) 프로젝트 줄을 eClestra Project에 짝짓는 화면
- [[formula-builder]] — Formula Library 폼의 수식 작성 도구(조건·결과·수식 빌더, `/` 선택 창, 변수 검사, 변수 카탈로그). 사용자가 조건식을 손으로 쓰지 않고 고르게 해 준다
- [[label-print-agent]] — 로컬 라벨 인쇄 에이전트(print_agent). 프린터와 같은 LAN의 상시 기기가 eClestra 인쇄 큐를 바깥으로 폴링해 Zebra 프린터(9100)로 출력하는 파이썬 스크립트와 Taicang 설치 런북
- [[org-chart]] — eClestra 조직도 페이지(/app/org-chart). Department 커스텀 필드와 Department Member 자식표로 그린다
- [[pack-page]] — eClestra 웹 페이지 /pack. Taicang 현장에서 바코드·QR을 찍어 상자(패키지)를 만들고 팔레트에 싣는 포장 화면
- [[print-attachments]] — CSO·PBM 인쇄 시 첨부 PDF/이미지를 페이지 이미지로 변환해 인쇄 HTML에 넣는 모듈(print_attachments.py)
- [[project-match]] — Project Match 페이지(/app/project-match). NAS 사진 앨범(폴더)을 eClestra Project에 연결하는 화면

## 제품 (3)

- [[alto]] — ALTO. Clestra 파티션 제품군 이름; AI 이미지 생성의 첫 제품 레코드
- [[chatgpt-business]] — OpenAI의 구독형 업무용 ChatGPT. 2026-11 AI 도입 논의에서 Clea(로컬 LLM)와 비교된 대안
- [[honeywell-voyager-1472g]] — Taicang 포장 현장에서 쓰는 Honeywell Voyager XP 1472g 손 스캐너(scan gun). 팔레트·패키지 QR을 읽는지가 현장 확인 대상

## 업무 프로세스 (16)

- [[ai-adoption]] — Clestra 아시아의 AI 도입 추진(데이터 표준화, 로컬 LLM 파일럿, Clea, 사용 가이드라인, 예산). IT가 2026-11 EXCOM에 제안한 전사 계획
- [[bom-explosion]] — PBM에서 Formula Library로 BOM을 전개하는 과정
- [[design-drawing-standard]] — 한국 디자인팀 설계 DWG의 실제 작도 표준(레이어·도곽·파일 이름·PC 위치·모듈·유리 공제). 2011–2026 DWG 전수 분석으로 찾은 설계 자동화 기본값
- [[drawing-automation]] — 도면 기반 견적·설계·SO 자동화
- [[leaf-dimension-formulas]] — 도어 Leaf 폭·높이·open 치수와 그 오프셋을 계산하는 Formula Library 문서군(COND(leaf_width), COND (leaf_open_height) 등)의 규칙
- [[nas-photo-sync]] — 매일 03:00 KST에 Synology NAS의 사진 공유 폴더를 eClestra Project Photo로 동기화하는 정기 작업
- [[one-clestra-migration]] — One Clestra 레거시 데이터 eClestra 이관
- [[packing-and-qr-labels]] — 포장·QR·라벨(Zebra) 업무
- [[payment-approval]] — 법인 지급 결재(Payment Approval) 제안. 공장·현지 거래처·운송·자재 등 모든 지급 결재를 eClestra에서 하자는 해외 법인 요청과 그 설계 초안
- [[photo-ai-labeling]] — Project Photo 사진에 AI로 태그(라벨·색)를 붙이는 시험(pilot)과 그 라벨 체계. 사진 검색·필터의 기반
- [[preproduction-request]] — 설계팀 선제작 요청 엑셀(선제작요청서). 한국 SO의 실제 원천 문서이며, 이를 SO 초안으로 옮기는 기능(엑셀 가져오기 → CSO 시트 입력)이 2026-12 설계됐다
- [[quotation-drawing-rules]] — 영업이 견적 때 DWG에 품목·수량을 표시하는 작도 규칙(-CLESTRA-견적- 레이어 체계). 도면→견적 수량 자동 산출의 근거
- [[quotation-process]] — 견적 업무 흐름
- [[sales-order-process]] — 수주(Sales Order) 업무 흐름
- [[server-operations]] — eClestra 서버 배포·재시작·백업 운영
- [[session-protocol]] — 여러 Claude 세션이 한 서버를 함께 고치는 운영 규약(사전 통보·HUP·hold)

## 코드·번호 체계 (8)

- [[code-cad-block-name]] — 디자인팀 DWG 블록 이름 문법([계열]+코드+인필+변형)과 제품 세대별 계보. 블록 이름→eClestra Item 사전의 근거
- [[code-door-tag]] — 설계 DWG의 도어타입 텍스트 태그 형식과 그 변화. 2026 형식은 Door Hardware Spec 필드에 거의 그대로 대응
- [[code-formula-code]] — Formula Library 문서 이름(수식 코드) 관례. BOM 행이 이 이름으로 수식을 가리키므로 이름 패턴을 알면 수식 종류와 관계를 읽을 수 있다
- [[code-item-code]] — Item 코드 체계(회사 접두어 KR-/TC-/IN- 등)
- [[code-job-id]] — Job ID 번호 체계(국가 prefix 포함)
- [[code-kr-voucher-number]] — accounting_kr 전표번호·회계번호·자산번호 채번 규칙
- [[code-mpr]] — MPR 코드 체계(공장·국가·디비전)
- [[code-project-number]] — 프로젝트 식별 체계(MPR + Job ID + Contract No)

## 결정·사건·고객 프로젝트 (1)

- [[netflix-seoul]] — 고객 프로젝트 Netflix Seoul(넷플릭스 코리아 센트로폴리스 6-9F 사무실 파티션). 도면 기반 견적·설계·SO 자동화 분석을 실제 파일로 검증한 기준 사례

## DocType · 커스텀 · CRM(Clestra CRM) (3)

- [[doctype-company-multiselect]] — Company Multiselect. 회사(표준 Company)를 여러 개 고르는 자식 표(Opportunities 경쟁사)
- [[doctype-opportunities]] — Opportunities. 영업 기회
- [[doctype-service-request]] — Service Request. 현장 서비스 요청 DocType(2026-11-26 신규, Clestra CRM 모듈)

## DocType · 커스텀 · Clea(Clestra Bot) (7)

- [[doctype-clestra-bot-allowed-doctype]] — Clestra Bot Allowed DocType. Clea(Clestra Bot)가 조회할 수 있는 DocType 목록 행
- [[doctype-clestra-bot-conversation]] — Clestra Bot Conversation. Clea(Clestra Bot) 대화 1건
- [[doctype-clestra-bot-excluded-company]] — Clestra Bot Excluded Company. Clea(Clestra Bot) 조회에서 뺄 회사 행
- [[doctype-clestra-bot-excluded-field]] — Clestra Bot Excluded Field. Clea(Clestra Bot) 조회에서 뺄 DocType·필드 행
- [[doctype-clestra-bot-message]] — Clestra Bot Message. Clea 대화의 메시지 1건(역할·상태·내용·출처·모델·토큰·비용)
- [[doctype-clestra-bot-settings]] — Clestra Bot Settings. Clea(Clestra Bot)의 모델·API 키·한도·예산·단가·허용/제외 범위 설정(Single)
- [[doctype-clestra-bot-tool-call]] — Clestra Bot Tool Call. Clea 메시지가 실행한 도구 호출 기록(도구·입력·결과 행 수·소요 시간)

## DocType · 커스텀 · Clestra App (72)

- [[doctype-additional-features]] — Additional Features. 프로젝트 레퍼런스·Design Request에서 고르는 추가 기능(옵션) 값 마스터
- [[doctype-additional-features-multiselect]] — Additional Features Multiselect. Additional Features 값을 여러 개 고르는 자식 표(Table MultiSelect용)
- [[doctype-ai-image-generation]] — AI Image Generation. 파티션 벽 3D 모델(GLB) 화면 캡처와 옵션으로 Gemini에 실사 이미지를 생성시키는 DocType(1단계 패키지)
- [[doctype-ai-image-product]] — AI Image Product. AI 이미지 생성에서 제품별 규칙(유리·문 치수 범위)과 상세 렌더를 두는 DocType
- [[doctype-ai-image-reference]] — AI Image Reference. AI 이미지 생성에 넣는 참고 이미지(제품 상세·마감·하드웨어) 자식 표
- [[doctype-ai-image-result]] — AI Image Result. AI 이미지 생성 결과 1건(이미지·토큰·비용·모델·프롬프트)을 담는 자식 표
- [[doctype-ai-image-settings]] — AI Image Settings. AI 이미지 생성(Gemini)의 API 키·모델 id·해상도별 단가·기본값을 두는 Single 설정 DocType
- [[doctype-applicable-country-multiselect]] — Applicable Country Multiselect. 적용 국가(표준 Country)를 여러 개 고르는 자식 표
- [[doctype-color-multiselect]] — Color Multiselect. 표준 Color를 여러 개 고르는 자식 표(Project References 색상 태그)
- [[doctype-condition-formula-detail]] — Condition Formula Detail. Formula Library 조건부 수식의 조건·결과 수식 행
- [[doctype-conditional-color-rules]] — Conditional Color Rules. Product Color의 조건부 색상 규칙 행
- [[doctype-costing-rate]] — Costing Rate. 공장(Gumi/Taichang)별 VP·MFG·Overhead 요율을 적용 기간과 상태로 관리하는 마스터
- [[doctype-department-member]] — Department Member. 부서 구성원(이름·직함·책임자 여부·근무지·상태·eClestra 사용자·기간) 자식 표
- [[doctype-door-combi]] — Door Combi. 도어 조합 값 마스터(Project References의 Door 태그 값)
- [[doctype-door-combi-multiselect]] — Door Combi Multiselect. Door Combi 값을 여러 개 고르는 자식 표
- [[doctype-door-type]] — Door Type. 현장 점검(Site Check)용 도어 종류 체크(싱글·페어·슬라이딩·기타) 자식 표
- [[doctype-fabrication-schedule]] — Fabrication Schedule. 디자인팀 엑셀 "Expected Fabrication Schedule"을 옮긴 문서; 디자인팀 Team Monthly Report의 원천
- [[doctype-fabrication-schedule-week]] — Fabrication Schedule Week. Fabrication Schedule의 주별 제작 수량 행(week, week_start, qty)
- [[doctype-feedback]] — Feedback(FB-xxxxx). eClestra 사용자 피드백·요청 티켓; 페이지별 담당 Claude 세션으로 전달되고 상태·회신이 요청자에게 메일로 간다
- [[doctype-final-product]] — Final Product. 완제품(Panel/Door/Etc.) 트리 구조와 하위 조립품(Sub Assembly) 표를 두는 DocType
- [[doctype-finish-material-details]] — Finish Material Details. 마감재(재료·상세·적용 부위 Ceiling/Wall/Floor) 자식 표
- [[doctype-formula-code-set]] — Formula Code Set. 같은 수식 규칙을 따르는 도어 프레임 item code 묶음. Formula Library 조건 행이 프레임 목록 대신 세트 이름을 쓴다
- [[doctype-formula-code-set-item]] — Formula Code Set Item. Formula Code Set에 든 Item Code 행
- [[doctype-formula-library]] — Formula Library. BOM 전개 수식 라이브러리
- [[doctype-formula-variable]] — Formula Variable. Formula Library 수식에서 쓸 수 있는 변수의 레지스트리 DocType(등록된 변수는 저장 시 미등록 경고를 받지 않는다)
- [[doctype-inspection-list]] — Inspection list. 점검표 종류(checklist_type)와 날짜만 가진 간단한 DocType
- [[doctype-instagram-settings]] — Instagram Settings. Marketing Post를 Instagram에 게시하는 연결 설정 DocType(토큰 저장)
- [[doctype-item-image]] — Item Image. 품목 이미지(활성·기본·위/아래 캡션·미리보기) 자식 표
- [[doctype-m365-account-request]] — M365 Account Request. Microsoft 365 계정 생성·삭제/정지·플랜/라이선스 변경 요청서(제출형)
- [[doctype-marketing-post]] — Marketing Post. eClestra에서 SNS(Instagram) 게시물 이미지·문구를 만들고 승인·예약 게시하는 DocType
- [[doctype-marketing-settings]] — Marketing Settings. Marketing Post 설정 Single DocType
- [[doctype-marketing-user]] — Marketing User. Marketing Settings의 승인자·보고 수신자 사용자 행
- [[doctype-monthly-business-review]] — Monthly Business Review(MBR, 옛 Operation Meeting/운영회의). 한국 팀장들이 월간 실적·계획을 보고하는 경영 회의 문서; 팀별 Team Monthly Report를 묶는다
- [[doctype-multiple-print-group]] — Multiple Print Group. 제품 타입·인쇄 그룹·순서·도어 세트/개폐 방식 조합 행(인쇄 그룹 지정용 자식 표)
- [[doctype-operation-meeting-action]] — Operation Meeting Action. 월간 운영회의(Monthly Business Review) 결정·조치 행
- [[doctype-operation-report-team]] — Operation Report Team. Monthly Business Review 팀 월간보고의 팀 목록과 팀별 작성자(Report Writers) 설정
- [[doctype-operation-report-team-writer]] — Operation Report Team Writer. Operation Report Team의 보고 작성자 사용자 행
- [[doctype-panel-type]] — Panel Type. 패널 종류 값 마스터(Project References의 Panel Type 태그 값)
- [[doctype-panel-type-multiselect]] — Panel Type Multiselect. Panel Type 값을 여러 개 고르는 자식 표
- [[doctype-point-value]] — Point Value. 공장(Factory)별 VP 포인트 환산 단가(예: GUMI-DO-26-01=304); Quotation·Quotation Master의 vp_rate 원천
- [[doctype-pricing-variable]] — Pricing Variable. 가격 계산 변수(이름·라벨·값·출처) 자식 표
- [[doctype-print-group]] — Print Group. 품목의 라벨·인쇄 묶음 분류(QR 세션 담당 doctype)
- [[doctype-product-color]] — Product Color 마스터
- [[doctype-product-color-multiselect]] — Product Color Multiselect. Product Color를 여러 개 고르는 자식 표
- [[doctype-product-features]] — Product Features. 현장 점검용 제품 특징 체크(Offset/Center/Single/Double Glazing·기타) 자식 표
- [[doctype-product-name]] — Product Name. 제품명·제품 코드·naming series·표시 방식 마스터(제품 계열 이름)
- [[doctype-product-options]] — Product Options. Product Type Checklist를 Link로 가리키는 제품 옵션 자식 표
- [[doctype-product-thickness]] — Product Thickness. 유리·리프 두께 값 마스터(Panel Glass/Leaf Glass/Leaf 등 유형별)
- [[doctype-product-type]] — Product Type. 제품 타입 마스터; Item.product_type 등 여러 필드가 Link로 참조
- [[doctype-product-type-checklist]] — Product Type Checklist. 제품 계열 체크(BaYa·P61A·LOFT·M1·Mplus·BTJ6·pleinAir·OPW·기타) 자식 표
- [[doctype-product-type-multiselect]] — Product Type Multiselect. 제품(Product Name)을 여러 개 고르는 자식 표
- [[doctype-product-type-table]] — Product Type Table. Product Name을 Link로 담는 자식 표
- [[doctype-production-schedule]] — Production Schedule. 생산팀 주간 생산 계획·실적 문서(엑셀 Yps49.xlsx 대체); 생산팀 Team Monthly Report의 원천
- [[doctype-production-schedule-item]] — Production Schedule Item. 주간 생산 일정의 주문(SO) 행: 계획·실적 L/M·SQM·SQE와 납기
- [[doctype-project-photo]] — Project Photo. NAS에 있는 프로젝트 현장 사진(원본)을 eClestra Project에 연결해 썸네일·미리보기·태그로 보여 주는 DocType
- [[doctype-project-references]] — Project References. 사진 앨범 역할을 하는 DocType(NAS 폴더당 하나). Project에 연결되며 Project로 완전 통합되지 않은 채 남아 있다
- [[doctype-project-summary-table]] — Project Summary Table. 프로젝트 요약(공개·디비전·산업·제품·도어·색상) 자식 표
- [[doctype-qbom-creator]] — QBOM Creator. 견적용 BOM(QBOM)을 만드는 제출형 문서(완제품·회사·통화·자재 행·VP)
- [[doctype-qbom-creator-item]] — QBOM Creator Item. QBOM Creator의 자재 행(품목·완제품·창고·수량·단가·전개 여부)
- [[doctype-qbom-explosion-item]] — QBOM Explosion Item. QBOM 전개 품목(품목·설명·이미지·단가·금액) 자식 표
- [[doctype-qbom-item]] — QBOM Item. Quotation Master의 견적 BOM 품목 행
- [[doctype-rps]] — RPS. 직원 이름별로 '패한 날'과 결과를 적는 업무 외 기록용 DocType
- [[doctype-rps-mania]] — RPS Mania. 사람·구분(Coffee/Churros)·날짜·비용을 적는 업무 외 기록용 DocType
- [[doctype-session-topic]] — Session Topic. 세션 보드 주제
- [[doctype-social-media-campaign]] — Social Media Campaign. SNS 마케팅 캠페인 DocType(Marketing Post 묶음)
- [[doctype-sub-assembly]] — Sub Assembly. Final Product의 하위 조립품(이름·수량·폭·높이·깊이) 행
- [[doctype-team-monthly-report]] — Team Monthly Report(팀 월간보고). Monthly Business Review 회의마다 팀별로 만드는 월간 실적·계획 보고서
- [[doctype-team-report-number]] — Team Report Number. Team Monthly Report의 수치 셀 행(구역·행·열·값·단위)
- [[doctype-whats-new]] — Whats New. 피드백 처리 때 만드는 eClestra 변경 소식; Notifications의 What's New 탭에 나온다
- [[doctype-worldcup-bet]] — Worldcup Bet. 경기별 참가자의 한국·상대 점수 예측(베팅)을 담는 업무 외 DocType
- [[doctype-worldcup-chat]] — Worldcup Chat. 작성자와 메시지를 담는 업무 외 채팅 DocType
- [[doctype-worldcup-nickname]] — Worldcup Nickname. 기기(client) ID별 닉네임과 잠금 여부를 담는 업무 외 DocType

## DocType · 커스텀 · One Clestra 이관 (7)

- [[doctype-oc-hardware-spec]] — OC Hardware Spec. One Clestra SO의 하드웨어 행을 문서로 만든 읽기 전용 DocType; Project Connections에서 Door Hardware Spec 옆에 보인다
- [[doctype-oc-hardware-spec-so]] — OC Hardware Spec SO. OC Hardware Spec을 쓴 One Clestra SO 리비전 행
- [[doctype-one-clestra-signature]] — One Clestra Signature. One Clestra에서 옮긴 직원 서명 이미지(직원 코드·이름·사용자)
- [[doctype-one-clestra-so]] — One Clestra SO. One Clestra에서 이관한 레거시 Sales Order(머리글 + Zone·품목·BOQ·원가·하드웨어·코드 합계·결재 표)
- [[doctype-one-clestra-so-approval]] — One Clestra SO Approval. One Clestra SO 결재 행(결재 종류·순서·직원 코드·결재자·승인·서명)
- [[doctype-one-clestra-so-codes-sum]] — One Clestra SO Codes Sum. One Clestra SO의 코드별 합계 행(코드·문구·회계 ID·수량·LM·M2·포인트·가격)
- [[doctype-so-scan]] — SO Scan. One Clestra 시절 SO(수주) 스캔 파일(NAS 보관)을 eClestra 문서로 보여 주는 DocType; Clestra Korea 전용

## DocType · 커스텀 · 견적(Clestra Quotation) (12)

- [[doctype-clestra-quotation]] — Clestra Quotation. 견적 문서
- [[doctype-estimate-direct-cost]] — Estimate Direct Cost(EDC). 견적 직접비(설치 인건비·물류·장비 운반·현장 자재·폐기물) 단가 마스터
- [[doctype-estimate-glass-costing]] — Estimate Glass Costing. 공급사·유리 종류·두께·가공 조건별 견적 유리 단가 마스터
- [[doctype-estimate-installation-cost]] — Estimate Installation Cost. 설치 그룹별 설치·해체·재설치 단가(수도권 Metro / 지방 Regional)
- [[doctype-estimate-installation-cost-item]] — Estimate Installation Cost Item. 설치 단가 그룹에 속한 품목 행
- [[doctype-pcs]] — PCS(Project Cost Sheet 계열) 견적 원가 문서
- [[doctype-pcs-budget]] — PCS Budget. PCS의 예산 단계 행(Initial/Agreed/Revised/Final)과 작성·확인·검토·승인·관리 서명
- [[doctype-pcs-cost]] — PCS Cost. PCS의 원가 행(예산·파티션 타입·원가 코드·출처·금액)
- [[doctype-pcs-cost-code]] — PCS Cost Code. PCS(예산서) 시트의 원가 코드 목록 마스터(엑셀 A21:B66 46개 + SV70). 비율·SO 매핑·노무 여부를 정한다
- [[doctype-pcs-product]] — PCS Product. PCS의 파티션 타입별 수량 행(LM/M2, 이중·단판 유리·솔리드 LM, 도어 수)
- [[doctype-quotation-master]] — Quotation Master. 견적 기준 마스터
- [[doctype-quotation-value-settings]] — Quotation Value Settings(QVS). 견적 계산 기준값(마진·요율·폭·CH 등) 설정 마스터

## DocType · 커스텀 · 구매(Clestra Buying) (2)

- [[doctype-glass-blind-purchase-order]] — Glass Blind Purchase Order. 유리·블라인드 발주서(프로젝트·SO·공급사·유리 사양·치수 표)
- [[doctype-glass-purchase-order-table]] — Glass Purchase Order Table. 유리 발주 치수 행(Zone·두께·폭·높이·수량·도면 번호)

## DocType · 커스텀 · 영업(Clestra Selling) (37)

- [[doctype-clestra-commercial-invoice]] — Clestra Commercial Invoice. 수출용 상업 송장 DocType(2026-07-05 신설)
- [[doctype-clestra-commercial-invoice-item]] — Clestra Commercial Invoice Item. 송장 코드별 행(전체 수량·이전 청구·이번 수량·포인트·단가·금액)
- [[doctype-clestra-quotation-child]] — Clestra Quotation Child. Quotation Master의 계산 변수 입력 행(품목·VP 사용·값·변수·CH·폭·원가 코드)
- [[doctype-clestra-quotation-item]] — Clestra Quotation Item. Clestra Quotation의 견적 품목 행(Quotation Master·VP·유리·원가 코드별 결과·Zone·도어 세트)
- [[doctype-clestra-sales-order]] — Clestra Sales Order(CSO). 수주 문서
- [[doctype-clestra-sales-order-attachment]] — Clestra Sales Order Attachment. CSO·Design Request의 인쇄 첨부 파일 행(분류·설명·인쇄 여부)
- [[doctype-clestra-sales-order-drawing-preview]] — Clestra Sales Order Drawing Preview. CSO 첨부 도면의 PNG 미리보기 변환 기록 행
- [[doctype-clestra-selling-settings]] — Clestra Selling Settings. 판매 모듈 설정(Single): CSO 아카이브 기준일
- [[doctype-cost-code]] — Cost Code. 원가 코드 마스터(cost_group A~D). Item.cost_code와 CSO Computation 탭 보고 구조의 기준(2026-07-15 신설)
- [[doctype-design-request]] — Design Request. 설계 요청 문서
- [[doctype-design-request-door]] — Design Request Door. 설계 요청의 도어 사양 행(유리·락셋·핸들·실린더·힌지·도어클로저·도색 필요)
- [[doctype-design-request-finished-items]] — Design Request Finished Items. Design Request의 제품(완제품) 행: 제품 타입·품목·치수·리프·색·유리·하드웨어
- [[doctype-design-request-glass]] — Design Request Glass. 설계 요청 유리 사양 행(표준/주문·단판/이중·그루빙·두께·유리 종류·실링)
- [[doctype-design-request-paint]] — Design Request Paint. 설계 요청 도색 색상 행(전체·CL/CH·베이스·패널·프레임·리프·기타)
- [[doctype-design-request-product]] — Design Request Product. Design Request의 제품 사양 행(제품 타입·높이·색·유리·패널 모듈·도어·하드웨어)
- [[doctype-design-request-size]] — Design Request Size. 설계 요청 높이 치수 행(CH·PH·CL/CH H·Base H·LSH·CRH·TRH)
- [[doctype-door-hardware-spec]] — Door Hardware Spec(DHS). 프로젝트별 도어 하드웨어(힌지·모티스·클로저·드롭씰 등) 사양 문서로, CSO·PBM의 도어 옵션·BOM 조건·인쇄가 이 값을 읽는다
- [[doctype-drawing-type]] — Drawing Type. 설계 요청에서 고르는 도면 종류 값 마스터
- [[doctype-drawing-type-multiselect]] — Drawing Type Multiselect. Drawing Type 값을 여러 개 고르는 자식 표
- [[doctype-exchange-rate-hedge]] — Exchange Rate Hedge. 주문의 공장통화↔현지통화 환율을 고정(헤지)하는 DocType(2026-07-05 신설)
- [[doctype-item-bundle]] — Item Bundle. 도어 품목과 리프 품목 조합 및 함께 쓰인 품목 추천(지지도) 기록
- [[doctype-item-bundle-recommendation]] — Item Bundle Recommendation. 도어·리프 조합에 함께 쓰인 품목 추천 행(종류·설명·횟수·지지율·평균 수량·최근 사용일)
- [[doctype-one-clestra-so-boq]] — One Clestra SO BOQ. One Clestra에서 이관한 SO의 BOQ 행(원래 컬럼명 그대로)
- [[doctype-one-clestra-so-computation]] — One Clestra SO Computation. One Clestra에서 이관한 SO의 원가 계산 행(시스템·공장·원가·마진·판매가)
- [[doctype-one-clestra-so-hw]] — One Clestra SO HW. One Clestra에서 이관한 SO의 하드웨어 탭 행(도어별 하드웨어 입력값, 84개 컬럼)
- [[doctype-one-clestra-so-item-main]] — One Clestra SO Item Main. One Clestra에서 이관한 SO의 주 품목 행
- [[doctype-one-clestra-so-item-sub]] — One Clestra SO Item Sub. One Clestra에서 이관한 SO의 하위 품목(구성 요소) 행
- [[doctype-one-clestra-so-zone]] — One Clestra SO Zone. One Clestra에서 이관한 SO의 Zone 행(시스템·높이·마감·색·CL/CH·베이스·유리 두께)
- [[doctype-option-master]] — Option Master. 도어 옵션을 Level 1~5 계층으로 정리한 마스터
- [[doctype-quotation-cost-code-item]] — Quotation Cost Code Item. Quotation Master의 원가 코드별 수식·결과 행
- [[doctype-quotation-costing-template]] — Quotation Costing Template. 제품 구분별 원가 코드→수식 템플릿
- [[doctype-quotation-costing-template-item]] — Quotation Costing Template Item. 원가 계산 템플릿의 원가 코드별 수식 행
- [[doctype-sales-order-finished-items]] — Clestra Sales Order의 finished_items 자식 테이블(Sales Order Finished Items). 완제품 행 트리(Door·Leaf·Panel·Option 등)와 VP·금액 계산의 단위
- [[doctype-sales-order-finished-items-new]] — Sales Order Finished Items New. 주문 상세 행의 간소화 신형(34개 필드: 구분·품목·치수·수량·가격·VP·색)
- [[doctype-sales-order-formula]] — Sales Order Formula(SOF). 수주(Sales Order) 단계에서 Formula Library 수식으로 leaf 치수 등을 계산하는 엔진/DocType
- [[doctype-sales-order-zone]] — Sales Order Zone. CSO의 Zone 요약 행(제품 타입·LM·M²·부위별 색·CH/PH·CL/CH·베이스·할인)
- [[doctype-so-archive-index]] — SO Archive Index. SO 목록(아카이브) 색인 DocType — SO 리스트 화면의 열·수기 입력 칸을 담는다

## DocType · 커스텀 · 제조·포장(Clestra Manufacturing) (41)

- [[doctype-annotation-field]] — Annotation Field. 도면 주석에 넣을 값의 출처(DocType·필드) 정의 마스터
- [[doctype-billing-master-preview]] — Billing Master Preview(BMP). CSO 승인 때 자동 생성되어 PDF와 함께 메일로 나가는 Project Billing Master 미리보기 문서
- [[doctype-door-hardware-spec-child]] — Door Hardware Spec Child. 도어 하드웨어 사양(락셋·힌지·도어클로저·오토드롭씰 등) 자식 표 형태
- [[doctype-door-summary]] — Door Summary. 도어 요약 행(세트 타입·치수·좌우 수량·하드웨어 사양 값)
- [[doctype-drawing-annotation]] — Drawing Annotation. 품목별 도면 이미지와 주석 위치 정의(품목 코드당 1건)
- [[doctype-drawing-annotation-position]] — Drawing Annotation Position. 도면 이미지 위 주석 1개의 필드·위치(%)·글꼴·회전·조건
- [[doctype-grid-test]] — Grid Test. Project Billing Master Sub Item 표 하나만 가진 시험용으로 보이는 DocType
- [[doctype-item-bom-alias]] — Item BOM Alias. 자체 BOM이 없는 품목을 BOM을 빌려 쓸 원본 품목에 연결하는 매핑
- [[doctype-item-qr]] — Item QR. PBM 승인 시 자동 생성되는 생산팀용 품목 QR 라벨 생성·인쇄 문서(PBM당 1문서)
- [[doctype-label-print-job]] — Label Print Job. 라벨 인쇄 작업 큐(회사·상태·프린터·라벨 수·ZPL)
- [[doctype-label-print-settings]] — Label Print Settings. Zebra 라벨 규격·릴레이·프린터·dpi·폰트를 UI에서 바꾸는 단일(Single) DocType(2026-07-09 신설)
- [[doctype-label-printer]] — Label Printer. Zebra 라벨 프린터 등록 문서. 회사별로 프린터를 두고 zebra_print가 인쇄할 프린터를 고른다
- [[doctype-mpr-code]] — MPR Code 마스터
- [[doctype-ncr]] — NCR. 월간 운영회의에서 보는 부적합 보고서(트러블 리포트): 문제·원인·시정·예방 조치와 비용
- [[doctype-packing-list-detail]] — Packing List Detail. Packing QR의 포장 품목 행(PBM 번호·그룹·팔레트·QR 토큰·치수)
- [[doctype-packing-list-pbm-item]] — Packing List PBM Item. Packing QR에 포함된 PBM 목록 행(도어·리프·패널·서브 품목 수와 배정 현황)
- [[doctype-packing-package]] — Packing Package. Taicang Bottom-up 포장에서 바코드를 찍어 만드는 상자(패키지) 문서. 팔레트에 실리고 패키지 QR 라벨을 가진다
- [[doctype-packing-package-item]] — Packing Package Item. 포장 패키지에 든 품목 행(스캔 코드·PBM·원본 행)
- [[doctype-packing-pallet]] — Packing Pallet. Packing QR의 팔레트 행(번호·선적 번호·라벨·크기·QR)
- [[doctype-packing-qr]] — Packing QR. 포장 현장에서 QR로 포장 수량을 기록·확인하는 DocType(QR 세션 담당)
- [[doctype-packing-shipment]] — Packing Shipment. Packing QR의 선적 행(선적 번호·날짜·상태 Draft/Packed/Shipped)
- [[doctype-panel-cover]] — Panel Cover. 패널 커버(표지) 행: 제품 타입·치수·베이스 타입·설치 방식
- [[doctype-pbm-annotation-override]] — PBM Annotation Override. PBM에서 품목별 도면 주석 값을 덮어쓰는 행
- [[doctype-product-cover]] — Product Cover. PBM 제품 요약(표지) 행: 제품·LM·높이·설치 방식·베이스·CL/CH
- [[doctype-production-order-no]] — Production Order No. 국가·공장·자릿수·생산 지시 번호·프로젝트를 담는 번호 기록
- [[doctype-project-billing-master]] — Project Billing Master(PBM). 생산·청구 기준 BOM 문서
- [[doctype-project-billing-master-attachment]] — Project Billing Master Attachment. PBM(및 BMP)의 첨부 파일 행(설명·인쇄 여부)
- [[doctype-project-billing-master-item]] — Project Billing Master Item. PBM의 완제품(po_items) 행: 품목·BOM·SO 행·치수·색·유리·하드웨어·리프 정보
- [[doctype-project-billing-master-sub-item]] — Project Billing Master Sub Item. PBM의 하위 품목 행(패널·도어 커버, 상세 BOM, sub items 공용): 치수·하드웨어·Zone 수량·QR 토큰
- [[doctype-qr-item-detail]] — QR Item Detail. Item QR의 QR 행(QR 토큰·PBM 행·품목·위치·조립 순서·인쇄 수)
- [[doctype-qr-label]] — QR Label. PBM 승인 시 완제품 단위로 만들어지는 품목 QR 라벨 문서(QR 세션 담당)
- [[doctype-qr-label-bundle]] — QR Label Bundle. QR Label의 묶음 번호·수량·Zone 행
- [[doctype-selection-library]] — Selection Library. 선택 속성 마스터
- [[doctype-selection-library-product-type]] — Selection Library Product Type. Selection Library 값이 적용되는 Product Type 행
- [[doctype-vp-bom]] — VP BOM. VP Management의 원가 품목 행(재료비/인건비·품목·수식)
- [[doctype-vp-caculated-data]] — VP Caculated Data. VP Management 계산 결과 행(원가 유형·품목·치수·요율·수량·금액)
- [[doctype-vp-dimension-definition]] — VP Dimension Definition. VP Management의 폭·높이 치수 정의 행(Width 1~20 칸)
- [[doctype-vp-management]] — VP Management. 공장별 VP 관리
- [[doctype-vp-matrix-import]] — VP Matrix Import. Excel VP 매트릭스로 VP Management 레코드를 일괄 생성·교체하는 가져오기 DocType(2026-07-05 신설)
- [[doctype-vp-summary]] — VP Summary. VP Management 요약 행(원가 유형·품목·치수·MFG·OH·VP·재료·인건비)
- [[doctype-vp-table]] — VP Table. VP Management의 치수 구간별 VP 표 행(높이·폭 범위·패널 유형·VP·단위)

## DocType · 커스텀 · 품목(Items) (3)

- [[doctype-item-image-variant]] — Item Image Variant. 조건별 품목 이미지 행(조건·설명·이미지)
- [[doctype-selection-library-item-map]] — Selection Library Item Map. 회사별로 선택 값에 대응하는 품목과 도어당 수량 행
- [[doctype-sub-item]] — Sub Item. 하위 품목

## DocType · 커스텀 · 프로젝트(Clestra Project) (3)

- [[doctype-job-id]] — Job ID DocType
- [[doctype-project-customer]] — Project Customer. 프로젝트 고객 행(고객 유형·고객·담당자)
- [[doctype-project-group]] — Project Group. 프로젝트 묶음(Job ID 계층)

## DocType · 커스텀 · 한국 회계(Accounting KR) (12)

- [[doctype-kr-account]] — accounting_kr 계정등록(KR Account). 회사별 계정과목과 계정별 관리항목(최대 8개)을 정의
- [[doctype-kr-accounting-settings]] — accounting_kr 회계환경설정(KR Accounting Settings). 회사별 현금계정·화면 방식·자동승인·결산 계정 설정
- [[doctype-kr-asset]] — accounting_kr 고정자산등록(KR Asset)·자산유형(KR Asset Type)·자산변동(KR Asset Change)
- [[doctype-kr-budget]] — accounting_kr 예산(KR Budget). 신청·배정·조정과 승인, 예실대비 보고서의 기준
- [[doctype-kr-closing-data]] — accounting_kr 결산자료입력(KR Closing Data)과 기간비용(KR Prepaid Expense). 결산전표 생성의 입력
- [[doctype-kr-fiscal-period]] — accounting_kr 회계기수(KR Fiscal Period)와 전표마감(KR Voucher Closing)
- [[doctype-kr-management-item]] — accounting_kr 관리항목(KR Management Item)과 관리내역(KR Management Value). 더존식 계정별 보조 관리 차원
- [[doctype-kr-opening-balance]] — accounting_kr 초기이월입력(KR Opening Balance). 회계기수별 기초 잔액
- [[doctype-kr-partner]] — accounting_kr 거래처(KR Partner). Clestra Customer와 분리된 회계용 거래처 마스터
- [[doctype-kr-payment]] — accounting_kr 지급내역입력(KR Payment)과 지급조건(KR Payment Term). 미지급 건 지급 전표 생성
- [[doctype-kr-statement-format]] — accounting_kr 재무제표양식지정(KR Statement Format). 재무상태표·손익계산서·제조원가보고서의 행 정의
- [[doctype-kr-voucher]] — accounting_kr의 전표(KR Voucher, 분개 라인 KR Voucher Line). 승인된 라인이 곧 장부가 되는 한국 회계의 핵심 DocType

## DocType · 커스텀 · 현장 운영(Site Operations) (7)

- [[doctype-finish-material-list-builder]] — Finish Material List Builder. 마감재 목록 템플릿(이름 + Finish Material Details 표)
- [[doctype-inspection]] — Inspection. 프로젝트 현장 검수 기록(검수 종류·검사자·시공팀·제품 타입·체크 항목, 제출형)
- [[doctype-inspection-items]] — Inspection Items. 현장 검수 체크 항목(구역·O/X·상세·사진) 자식 표
- [[doctype-inspection-list-builder]] — Inspection List Builder. 검수 종류(자재 검수·최종 검수)별 체크 항목 템플릿
- [[doctype-site-check]] — Site Check. 현장 점검 DocType(Site Operations 모듈); 하자는 Site Check Defect, 후속 요청은 Service Request로 연결
- [[doctype-site-check-defect]] — Site Check Defect. 현장 점검 결함 행(Zone·품목·CSO 행·결함 분류·하드웨어·유리 면·사진·도면 핀 위치)
- [[doctype-work-schedule]] — Work Schedule. 공사팀(PM팀) 공사 스케줄 엑셀을 옮긴 DocType(공사 1건 = 문서 1개), 설치 기간을 간트 막대로 보여 준다

## DocType · Frappe/ERPNext 기본(Core) (1)

- [[doctype-user]] — Frappe User. eClestra 사용자 계정; `company` 값이 화면 언어·접근 제한 등 여러 Clestra 기능의 기준이 된다

## DocType · Frappe/ERPNext 기본(Manufacturing) (1)

- [[doctype-bom-creator]] — ERPNext BOM Creator와 Clestra 포크(치수·하드웨어·유리 Custom Field, BOM Configurator 트리 UI). 도어·패널 BOM 작성 도구

## DocType · Frappe/ERPNext 기본(Projects) (1)

- [[doctype-project]] — ERPNext Project(Clestra 확장). 모든 거래 문서가 매달리는 단위

## DocType · Frappe/ERPNext 기본(Selling) (1)

- [[doctype-customer]] — ERPNext Customer. 고객 마스터; Clestra는 폼 JS·대시보드·커스텀 필드를 clestra_app에서 덧붙인다

## DocType · Frappe/ERPNext 기본(Setup) (1)

- [[doctype-currency-exchange]] — ERPNext Currency Exchange. 환율 레코드. Clestra는 ECOS(한국은행) 등에서 매일 적재하고 CSO 환산·헤지가 조회한다

## DocType · Frappe/ERPNext 기본(Stock) (2)

- [[doctype-item]] — ERPNext Item과 Clestra 커스텀 필드. 회사별 품목 마스터
- [[doctype-item-price]] — ERPNext Item Price. 품목별 가격목록 단가(price_list_rate); CSO VP 요율·단가의 원천

## DocType · 저장소 main에서 정의 확인 안 됨(작업 중·삭제·미커밋) (7)

- [[doctype-clestra-bot-pending-action]] — Clestra Bot Pending Action. Clea 채팅에서 승인 대기 중인 동작(마케팅 승인 카드 등)을 담는 DocType
- [[doctype-detail-drawing]] — Detail Drawing. 표준 상세도(약 3,000→5,000장 PDF)를 스펙으로 필터해 Sales가 찾게 하는 eClestra 문서 유형. SharePoint 리스트 대안으로 제안·구현(미배포)
- [[doctype-drawing-import]] — Drawing Import(제안 DocType, 2026-12-14 운영 미반영). 설계 도면에서 추출한 품목으로 Design Request / SO 초안을 만드는 가져오기 문서
- [[doctype-drawing-takeoff-rule]] — Drawing Takeoff Rule(제안 DocType, 2026-12-14 운영 미반영). 도면 레이어·블록 이름 패턴과 태그 별칭을 Quotation Master ID Code / item_type으로 매핑해 도면 물량 산출을 코드 수정 없이 늘리는 규칙 표
- [[doctype-marketing-post-slide]] — Marketing Post Slide. Marketing Post의 슬라이드(캐러셀) 행 DocType
- [[doctype-project-packing-list]] — Project Packing List(PPL). 포장 목록
- [[doctype-zone]] — Zone. 판매 주문·견적의 구역(zone) 단위. Sales Order Zone 자식 표와 Zone doctype 사이를 오간 이력이 있다

## 작업 세션(워크스트림) (22)

- [[session-account]] — Claude Code 작업 세션 "Account(회계)". 이 영역의 작업 기록
- [[session-clea]] — Claude Code 작업 세션 "Clea". 이 영역의 작업 기록
- [[session-clea-domain]] — Claude Code 작업 세션 "clea.com 도메인 검토". 이 영역의 작업 기록
- [[session-cve-check]] — Claude Code 작업 세션 "CVE 확인". 이 영역의 작업 기록
- [[session-design-request]] — Claude Code 작업 세션 "Design Request". 이 영역의 작업 기록
- [[session-drawing-list-automation]] — Claude Code 작업 세션 "Drawing list automation". 이 영역의 작업 기록
- [[session-drawing-matcher]] — Claude Code 작업 세션 "Drawing Matcher". 이 영역의 작업 기록
- [[session-drawings-management]] — Claude Code 작업 세션 "Drawings management". 이 영역의 작업 기록
- [[session-eclestra-main]] — Claude Code 작업 세션 "eClestra Main". 이 영역의 작업 기록
- [[session-formula-library]] — Claude Code 작업 세션 "Formula Library". 이 영역의 작업 기록
- [[session-hf-tools]] — Claude Code 작업 세션 "Hugging Face 도구 설치". 이 영역의 작업 기록
- [[session-marketing]] — Claude Code 작업 세션 "Marketing". 이 영역의 작업 기록
- [[session-netflix-seoul-check]] — Claude Code 작업 세션 "Netflix Seoul 프로젝트 파일 검증". 이 영역의 작업 기록
- [[session-one-clestra]] — Claude Code 작업 세션 "One Clestra". 이 영역의 작업 기록
- [[session-pbm]] — Claude Code 작업 세션 "PBM". 이 영역의 작업 기록
- [[session-photo]] — Claude Code 작업 세션 "Photo". 이 영역의 작업 기록
- [[session-project]] — Claude Code 작업 세션 "Project & Project Group". 이 영역의 작업 기록
- [[session-qr]] — Claude Code 작업 세션 "QR". 이 영역의 작업 기록
- [[session-quotation]] — Claude Code 작업 세션 "Quotation". 이 영역의 작업 기록
- [[session-sales-order]] — Claude Code 작업 세션 "Sales Order". 이 영역의 작업 기록
- [[session-wiki]] — Claude Code 작업 세션 "Wiki". 이 영역의 작업 기록
- [[session-wiki-old]] — Claude Code 작업 세션 "Wiki(보관된 첫 세션)". 이 영역의 작업 기록

## 문서 (20)

- [[artifact-accounting-plan]] — eClestra 회계관리 구축 계획 (한국 · KC그린홀딩스 1차)" 아티팩트. 더존 ERP-iU 회계관리를 국가별 회계 모듈 Accounting KR로 옮기는 9단계 계획서
- [[artifact-ai-adoption-plan]] — EXCOM 발표 슬라이드 Clestra AI Adoption Plan(16장, 2026-11-16 수정). 데이터 표준화를 먼저 하고 로컬 LLM 파일럿을 하자는 제안과 4개 결정 요청을 담은 문서
- [[artifact-ai-excom]] — EXCOM 발표 슬라이드 AI at Clestra(23장, 2026-11-17 수정). ChatGPT Business 구독 대신 Clea(로컬 LLM+eClestra)를 먼저 하자는 제안, 3년 비용 비교, 2027 로컬 AI 예산 ₩76.9M과 5개 결정 요청
- [[artifact-door-attribute-conditions]] — Formula Library 조건식에서 도어 프레임 Item 속성(Product Type, Door Set Type, Frame Code, Applicable Leaf Thickness 등)으로 조건을 쓰는 법을 설명한 영문 안내 페이지(2026-09-15)
- [[artifact-drawing-automation-analysis]] — 분석 문서 "eClestra 도면 기반 견적·설계·SO 자동화 분석"(2026-12-14, Seyong 대상). Netflix Seoul 실제 파일로 검증한 도면→견적·설계·SO 자동화 가능성, 작도 규칙, 필드 매핑, 단계별 진행안
- [[artifact-ecount-accounting-guide]] — 이카운트 ERP 상황별 회계관리 설명서" 아티팩트. ECOUNT 공식 YouTube 「상황별 회계관리」 영상 11편을 메뉴 경로·입력 순서로 정리한 한국어 사용 안내서
- [[artifact-formula-code-sets]] — Formula Library 조건 행이 도어 프레임 목록 대신 Formula Code Set 이름을 쓰도록 바꾼 변경 안내와 결정 필요 항목 정리(2026-09-10)
- [[artifact-freddy-bottom-up-packing]] — Taicang 공장용 bottom-up 포장(품목 바코드 → 패키지 → 팔레트) 구현 완료를 Freddy에게 알린 Seyong의 영문 답장(2026-10-15)
- [[artifact-freddy-qr-label]] — Freddy의 QR 라벨·포장 현장 피드백에 대한 Seyong의 영문 항목별 답장(2026-10-13). PBM Amend, 팔레트 스캔+포장 시 수량 입력, 완제품 단위 QR 원칙을 정리한 문서
- [[artifact-item-attribute-coverage]] — Item Attribute Coverage" 아티팩트. 품목 검색 메일에 붙일, Item Type별 속성(필터) 값 채움률 표(Outlook 붙여넣기용)
- [[artifact-item-reversal-plan]] — item_reversal_plan.md" 아티팩트. Item의 item_code를 name({abbr}-{pure_code})과 같게 만드는 역전 마이그레이션 실행 계획(2026-08-13, 검토용)
- [[artifact-korea-hardware-item-mapping]] — Korea 하드웨어 Item 매핑 검토" 아티팩트. Door Hardware Spec에서 쓰이는 하드웨어 187종에 Clestra Korea Item 후보를 자동으로 붙인 검토용 초안 표
- [[artifact-one-clestra-project]] — claude.ai 아티팩트 "ONE CLESTRA — Project". 레거시 One Clestra CRM의 Project 목록·상세 화면을 그대로 옮긴 화면 캡처(2026-07-31); Project 화면 필드·팝업·상태 값의 기준 자료
- [[artifact-one-clestra-sales-order]] — claude.ai 아티팩트 "ONE CLESTRA — Sales Order". 레거시 One Clestra CRM의 Sales Order 화면(Cover Page·Information·Items·Computation·Report·List와 팝업)을 텍스트로 옮긴 화면 캡처(2026-0…
- [[artifact-permission-worksheet]] — eClestra DocType 권한·승인 담당 배정 워크시트(2026-07-31). 5개 문서의 8개 권한 유형과 Clestra Sales Order·Design Request 승인 워크플로 표를 사용자에게 채우게 한 웹 페이지
- [[artifact-session-board-topics]] — 이번 주 세션 보드별 정하실 주제" 아티팩트. 2026-12-14(월) 기준 각 작업 세션이 사용자 결정을 기다리는 주제를 모은 주간 요약
- [[artifact-taicang-packing-reply]] — Taicang 포장 피드백 5개 항목에 대한 Seyong의 영문 답장(2026-11-09). /pack 작업자 화면 버그 수정, bottom-up 전환, 동시 저장 충돌을 막는 작업 방식 결정 요청
- [[clestra-brand-guide]] — Clestra 브랜드·디자인 가이드(로고·색·글꼴·템플릿 정의). 실제 정의는 Marketing/Templates 폴더의 PPTX에 있고 wiki-kb/brand 페이지로 정리됨
- [[clestra-vademecum]] — Clestra Vademecum. 프랑스 Workspaces 사업부 신입 안내서(2023-03 개정판, 기밀); wiki-kb/vademecum 페이지로 요약됨
- [[repo-docs]] — eClestra 저장소에 커밋된 프로젝트 문서 묶음(작업 보고서, TASKS, 동기화·업데이트·드리프트 노트, Clea README, VP 적재 노트, Taicang 인쇄 런북, 환율 안내서, accounting_kr README)

## 저장소 안내 파일

- `escalations.md` — 순위를 매긴 위험·차단 목록: 보안(일반 서술), 결정 대기, 데이터 불일치, CONFLICT.
- `_schema.md` — 이 저장소의 구조와 작성 규칙(slug, 줄 형식, 시간 규율). 고치지 않는다.

## 출처별 관계(relations/) (46)

- `relations/artifact-accounting-plan.md` — [[artifact-accounting-plan]] 자료에서 찾은 관계 20줄.
- `relations/artifact-ai-adoption-plan.md` — [[artifact-ai-adoption-plan]] 자료에서 찾은 관계 19줄.
- `relations/artifact-ai-excom.md` — [[artifact-ai-excom]] 자료에서 찾은 관계 28줄.
- `relations/artifact-door-attribute-conditions.md` — [[artifact-door-attribute-conditions]] 자료에서 찾은 관계 5줄.
- `relations/artifact-drawing-automation-analysis.md` — [[artifact-drawing-automation-analysis]] 자료에서 찾은 관계 25줄.
- `relations/artifact-ecount-accounting-guide.md` — [[artifact-ecount-accounting-guide]] 자료에서 찾은 관계 2줄.
- `relations/artifact-formula-code-sets.md` — [[artifact-formula-code-sets]] 자료에서 찾은 관계 6줄.
- `relations/artifact-freddy-bottom-up-packing.md` — [[artifact-freddy-bottom-up-packing]] 자료에서 찾은 관계 9줄.
- `relations/artifact-freddy-qr-label.md` — [[artifact-freddy-qr-label]] 자료에서 찾은 관계 7줄.
- `relations/artifact-item-attribute-coverage.md` — [[artifact-item-attribute-coverage]] 자료에서 찾은 관계 1줄.
- `relations/artifact-item-reversal-plan.md` — [[artifact-item-reversal-plan]] 자료에서 찾은 관계 15줄.
- `relations/artifact-korea-hardware-item-mapping.md` — [[artifact-korea-hardware-item-mapping]] 자료에서 찾은 관계 8줄.
- `relations/artifact-one-clestra-project.md` — [[artifact-one-clestra-project]] 자료에서 찾은 관계 8줄.
- `relations/artifact-one-clestra-sales-order.md` — [[artifact-one-clestra-sales-order]] 자료에서 찾은 관계 11줄.
- `relations/artifact-permission-worksheet.md` — [[artifact-permission-worksheet]] 자료에서 찾은 관계 7줄.
- `relations/artifact-session-board-topics.md` — [[artifact-session-board-topics]] 자료에서 찾은 관계 9줄.
- `relations/artifact-taicang-packing-reply.md` — [[artifact-taicang-packing-reply]] 자료에서 찾은 관계 8줄.
- `relations/repo-docs.md` — [[repo-docs]] 자료에서 찾은 관계 46줄.
- `relations/repo-doctypes.md` — [[repo-doctypes]] 자료에서 찾은 관계 484줄.
- `relations/repo-git-log-part1.md` — [[repo-git-log]] 1부 자료에서 찾은 관계 49줄.
- `relations/repo-git-log-part2.md` — [[repo-git-log]] 2부 자료에서 찾은 관계 105줄.
- `relations/repo-hooks.md` — [[repo-hooks]] 자료에서 찾은 관계 36줄.
- `relations/session-account.md` — [[session-account]] 자료에서 찾은 관계 52줄.
- `relations/session-clea-domain.md` — [[session-clea-domain]] 자료에서 찾은 관계 1줄.
- `relations/session-clea.md` — [[session-clea]] 자료에서 찾은 관계 37줄.
- `relations/session-cve-check.md` — [[session-cve-check]] 자료에서 찾은 관계 2줄.
- `relations/session-design-request.md` — [[session-design-request]] 자료에서 찾은 관계 18줄.
- `relations/session-drawing-list-automation.md` — [[session-drawing-list-automation]] 자료에서 찾은 관계 6줄.
- `relations/session-drawing-matcher.md` — [[session-drawing-matcher]] 자료에서 찾은 관계 5줄.
- `relations/session-drawings-management.md` — [[session-drawings-management]] 자료에서 찾은 관계 28줄.
- `relations/session-eclestra-main.md` — [[session-eclestra-main]] 자료에서 찾은 관계 50줄.
- `relations/session-formula-library-part1.md` — [[session-formula-library]] 1부 자료에서 찾은 관계 47줄.
- `relations/session-formula-library-part2.md` — [[session-formula-library]] 2부 자료에서 찾은 관계 47줄.
- `relations/session-hf-tools.md` — [[session-hf-tools]] 자료에서 찾은 관계 2줄.
- `relations/session-marketing.md` — [[session-marketing]] 자료에서 찾은 관계 25줄.
- `relations/session-netflix-seoul-check.md` — [[session-netflix-seoul-check]] 자료에서 찾은 관계 23줄.
- `relations/session-one-clestra.md` — [[session-one-clestra]] 자료에서 찾은 관계 39줄.
- `relations/session-pbm.md` — [[session-pbm]] 자료에서 찾은 관계 33줄.
- `relations/session-photo-part1.md` — [[session-photo]] 1부 자료에서 찾은 관계 26줄.
- `relations/session-photo-part2.md` — [[session-photo]] 2부 자료에서 찾은 관계 30줄.
- `relations/session-project.md` — [[session-project]] 자료에서 찾은 관계 38줄.
- `relations/session-qr.md` — [[session-qr]] 자료에서 찾은 관계 36줄.
- `relations/session-quotation.md` — [[session-quotation]] 자료에서 찾은 관계 25줄.
- `relations/session-sales-order.md` — [[session-sales-order]] 자료에서 찾은 관계 35줄.
- `relations/session-wiki-old.md` — [[session-wiki-old]] 자료에서 찾은 관계 14줄.
- `relations/session-wiki.md` — [[session-wiki]] 자료에서 찾은 관계 27줄.

## 출처별 수치(metrics/) (44)

- `metrics/artifact-accounting-plan.md` — [[artifact-accounting-plan]] 자료에서 찾은 수치 7줄.
- `metrics/artifact-ai-adoption-plan.md` — [[artifact-ai-adoption-plan]] 자료에서 찾은 수치 15줄.
- `metrics/artifact-ai-excom.md` — [[artifact-ai-excom]] 자료에서 찾은 수치 49줄.
- `metrics/artifact-door-attribute-conditions.md` — [[artifact-door-attribute-conditions]] 자료에서 찾은 수치 2줄.
- `metrics/artifact-drawing-automation-analysis.md` — [[artifact-drawing-automation-analysis]] 자료에서 찾은 수치 42줄.
- `metrics/artifact-ecount-accounting-guide.md` — [[artifact-ecount-accounting-guide]] 자료에서 찾은 수치 4줄.
- `metrics/artifact-formula-code-sets.md` — [[artifact-formula-code-sets]] 자료에서 찾은 수치 8줄.
- `metrics/artifact-freddy-bottom-up-packing.md` — [[artifact-freddy-bottom-up-packing]] 자료에서 찾은 수치 4줄.
- `metrics/artifact-item-attribute-coverage.md` — [[artifact-item-attribute-coverage]] 자료에서 찾은 수치 14줄.
- `metrics/artifact-item-reversal-plan.md` — [[artifact-item-reversal-plan]] 자료에서 찾은 수치 14줄.
- `metrics/artifact-korea-hardware-item-mapping.md` — [[artifact-korea-hardware-item-mapping]] 자료에서 찾은 수치 17줄.
- `metrics/artifact-one-clestra-project.md` — [[artifact-one-clestra-project]] 자료에서 찾은 수치 9줄.
- `metrics/artifact-one-clestra-sales-order.md` — [[artifact-one-clestra-sales-order]] 자료에서 찾은 수치 7줄.
- `metrics/artifact-permission-worksheet.md` — [[artifact-permission-worksheet]] 자료에서 찾은 수치 3줄.
- `metrics/artifact-taicang-packing-reply.md` — [[artifact-taicang-packing-reply]] 자료에서 찾은 수치 3줄.
- `metrics/repo-docs.md` — [[repo-docs]] 자료에서 찾은 수치 38줄.
- `metrics/repo-doctypes.md` — [[repo-doctypes]] 자료에서 찾은 수치 20줄.
- `metrics/repo-git-log-part1.md` — [[repo-git-log]] 1부 자료에서 찾은 수치 137줄.
- `metrics/repo-git-log-part2.md` — [[repo-git-log]] 2부 자료에서 찾은 수치 151줄.
- `metrics/repo-hooks.md` — [[repo-hooks]] 자료에서 찾은 수치 17줄.
- `metrics/session-account.md` — [[session-account]] 자료에서 찾은 수치 36줄.
- `metrics/session-clea-domain.md` — [[session-clea-domain]] 자료에서 찾은 수치 6줄.
- `metrics/session-clea.md` — [[session-clea]] 자료에서 찾은 수치 31줄.
- `metrics/session-cve-check.md` — [[session-cve-check]] 자료에서 찾은 수치 3줄.
- `metrics/session-design-request.md` — [[session-design-request]] 자료에서 찾은 수치 16줄.
- `metrics/session-drawing-list-automation.md` — [[session-drawing-list-automation]] 자료에서 찾은 수치 4줄.
- `metrics/session-drawing-matcher.md` — [[session-drawing-matcher]] 자료에서 찾은 수치 2줄.
- `metrics/session-drawings-management.md` — [[session-drawings-management]] 자료에서 찾은 수치 67줄.
- `metrics/session-eclestra-main.md` — [[session-eclestra-main]] 자료에서 찾은 수치 42줄.
- `metrics/session-formula-library-part1.md` — [[session-formula-library]] 1부 자료에서 찾은 수치 47줄.
- `metrics/session-formula-library-part2.md` — [[session-formula-library]] 2부 자료에서 찾은 수치 34줄.
- `metrics/session-hf-tools.md` — [[session-hf-tools]] 자료에서 찾은 수치 6줄.
- `metrics/session-marketing.md` — [[session-marketing]] 자료에서 찾은 수치 14줄.
- `metrics/session-netflix-seoul-check.md` — [[session-netflix-seoul-check]] 자료에서 찾은 수치 45줄.
- `metrics/session-one-clestra.md` — [[session-one-clestra]] 자료에서 찾은 수치 52줄.
- `metrics/session-pbm.md` — [[session-pbm]] 자료에서 찾은 수치 49줄.
- `metrics/session-photo-part1.md` — [[session-photo]] 1부 자료에서 찾은 수치 34줄.
- `metrics/session-photo-part2.md` — [[session-photo]] 2부 자료에서 찾은 수치 73줄.
- `metrics/session-project.md` — [[session-project]] 자료에서 찾은 수치 80줄.
- `metrics/session-qr.md` — [[session-qr]] 자료에서 찾은 수치 35줄.
- `metrics/session-quotation.md` — [[session-quotation]] 자료에서 찾은 수치 54줄.
- `metrics/session-sales-order.md` — [[session-sales-order]] 자료에서 찾은 수치 59줄.
- `metrics/session-wiki-old.md` — [[session-wiki-old]] 자료에서 찾은 수치 14줄.
- `metrics/session-wiki.md` — [[session-wiki]] 자료에서 찾은 수치 40줄.

## 출처별 미결 질문(open_questions/) (46)

- `open_questions/artifact-accounting-plan.md` — [[artifact-accounting-plan]] 자료에서 찾은 질문 0줄, 그중 결정 대기 5.
- `open_questions/artifact-ai-adoption-plan.md` — [[artifact-ai-adoption-plan]] 자료에서 찾은 질문 9줄, 그중 결정 대기 2.
- `open_questions/artifact-ai-excom.md` — [[artifact-ai-excom]] 자료에서 찾은 질문 12줄, 그중 결정 대기 3.
- `open_questions/artifact-door-attribute-conditions.md` — [[artifact-door-attribute-conditions]] 자료에서 찾은 질문 0줄.
- `open_questions/artifact-drawing-automation-analysis.md` — [[artifact-drawing-automation-analysis]] 자료에서 찾은 질문 11줄, 그중 결정 대기 1.
- `open_questions/artifact-ecount-accounting-guide.md` — [[artifact-ecount-accounting-guide]] 자료에서 찾은 질문 0줄.
- `open_questions/artifact-formula-code-sets.md` — [[artifact-formula-code-sets]] 자료에서 찾은 질문 0줄, 그중 결정 대기 4.
- `open_questions/artifact-freddy-bottom-up-packing.md` — [[artifact-freddy-bottom-up-packing]] 자료에서 찾은 질문 1줄, 그중 결정 대기 1.
- `open_questions/artifact-freddy-qr-label.md` — [[artifact-freddy-qr-label]] 자료에서 찾은 질문 5줄.
- `open_questions/artifact-item-attribute-coverage.md` — [[artifact-item-attribute-coverage]] 자료에서 찾은 질문 0줄.
- `open_questions/artifact-item-reversal-plan.md` — [[artifact-item-reversal-plan]] 자료에서 찾은 질문 1줄.
- `open_questions/artifact-korea-hardware-item-mapping.md` — [[artifact-korea-hardware-item-mapping]] 자료에서 찾은 질문 0줄, 그중 결정 대기 2.
- `open_questions/artifact-one-clestra-project.md` — [[artifact-one-clestra-project]] 자료에서 찾은 질문 0줄.
- `open_questions/artifact-one-clestra-sales-order.md` — [[artifact-one-clestra-sales-order]] 자료에서 찾은 질문 1줄.
- `open_questions/artifact-permission-worksheet.md` — [[artifact-permission-worksheet]] 자료에서 찾은 질문 0줄, 그중 결정 대기 2.
- `open_questions/artifact-session-board-topics.md` — [[artifact-session-board-topics]] 자료에서 찾은 질문 3줄, 그중 결정 대기 7.
- `open_questions/artifact-taicang-packing-reply.md` — [[artifact-taicang-packing-reply]] 자료에서 찾은 질문 0줄, 그중 결정 대기 3.
- `open_questions/repo-docs.md` — [[repo-docs]] 자료에서 찾은 질문 13줄, 그중 결정 대기 3.
- `open_questions/repo-doctypes.md` — [[repo-doctypes]] 자료에서 찾은 질문 2줄.
- `open_questions/repo-git-log-part1.md` — [[repo-git-log]] 1부 자료에서 찾은 질문 5줄.
- `open_questions/repo-git-log-part2.md` — [[repo-git-log]] 2부 자료에서 찾은 질문 7줄.
- `open_questions/repo-hooks.md` — [[repo-hooks]] 자료에서 찾은 질문 2줄, 그중 결정 대기 1.
- `open_questions/session-account.md` — [[session-account]] 자료에서 찾은 질문 20줄, 그중 결정 대기 9.
- `open_questions/session-clea-domain.md` — [[session-clea-domain]] 자료에서 찾은 질문 0줄, 그중 결정 대기 1.
- `open_questions/session-clea.md` — [[session-clea]] 자료에서 찾은 질문 16줄, 그중 결정 대기 9.
- `open_questions/session-cve-check.md` — [[session-cve-check]] 자료에서 찾은 질문 0줄.
- `open_questions/session-design-request.md` — [[session-design-request]] 자료에서 찾은 질문 1줄, 그중 결정 대기 3.
- `open_questions/session-drawing-list-automation.md` — [[session-drawing-list-automation]] 자료에서 찾은 질문 0줄, 그중 결정 대기 1.
- `open_questions/session-drawing-matcher.md` — [[session-drawing-matcher]] 자료에서 찾은 질문 0줄, 그중 결정 대기 1.
- `open_questions/session-drawings-management.md` — [[session-drawings-management]] 자료에서 찾은 질문 0줄, 그중 결정 대기 5.
- `open_questions/session-eclestra-main.md` — [[session-eclestra-main]] 자료에서 찾은 질문 0줄, 그중 결정 대기 13.
- `open_questions/session-formula-library-part1.md` — [[session-formula-library]] 1부 자료에서 찾은 질문 23줄, 그중 결정 대기 8.
- `open_questions/session-formula-library-part2.md` — [[session-formula-library]] 2부 자료에서 찾은 질문 12줄, 그중 결정 대기 4.
- `open_questions/session-hf-tools.md` — [[session-hf-tools]] 자료에서 찾은 질문 0줄.
- `open_questions/session-marketing.md` — [[session-marketing]] 자료에서 찾은 질문 10줄, 그중 결정 대기 6.
- `open_questions/session-netflix-seoul-check.md` — [[session-netflix-seoul-check]] 자료에서 찾은 질문 0줄, 그중 결정 대기 4.
- `open_questions/session-one-clestra.md` — [[session-one-clestra]] 자료에서 찾은 질문 30줄, 그중 결정 대기 15.
- `open_questions/session-pbm.md` — [[session-pbm]] 자료에서 찾은 질문 3줄, 그중 결정 대기 3.
- `open_questions/session-photo-part1.md` — [[session-photo]] 1부 자료에서 찾은 질문 0줄, 그중 결정 대기 11.
- `open_questions/session-photo-part2.md` — [[session-photo]] 2부 자료에서 찾은 질문 2줄, 그중 결정 대기 11.
- `open_questions/session-project.md` — [[session-project]] 자료에서 찾은 질문 2줄, 그중 결정 대기 19.
- `open_questions/session-qr.md` — [[session-qr]] 자료에서 찾은 질문 11줄, 그중 결정 대기 1.
- `open_questions/session-quotation.md` — [[session-quotation]] 자료에서 찾은 질문 23줄, 그중 결정 대기 14.
- `open_questions/session-sales-order.md` — [[session-sales-order]] 자료에서 찾은 질문 4줄, 그중 결정 대기 11.
- `open_questions/session-wiki-old.md` — [[session-wiki-old]] 자료에서 찾은 질문 6줄, 그중 결정 대기 3.
- `open_questions/session-wiki.md` — [[session-wiki]] 자료에서 찾은 질문 16줄, 그중 결정 대기 10.
