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

파일마다 한 줄. 실체 노드는 `entities/<slug>.md`이고 `[[slug]]`로 링크한다. 출처별 파일은 맨 아래에 있다.


## 회사·사이트·조직·사람 (34)

- [[alvin]] — Alvin ZHAO. Taicang 공장 포장 현장 사용자; /pack·Packing QR·PBM 문제를 현장에서 보고해 Scan pallet 버튼, Check Qty 수정, PBM 자재 수정 등의 계기가 된 사람
- [[chris-lai]] — Chris LAI. Clestra Hong Kong(HK) 쪽 Marketing Manager 사용자; AI 사진 태그·HK 앨범 연결·Marketing 도구에 현장 의견을 주는 HK 창구
- [[clestra]] — Clestra 그룹(Clestra Hauserman). 시스템 파티션·도어를 설계·생산·시공하는 회사 그룹
- [[clestra-asia-division]] — 아시아 법인들을 묶는 조직 단위. eClestra 개발·IT(1명)가 소속되어 AI 도입을 EXCOM에 제안한 주체
- [[clestra-china]] — 중국 법인 Clestra China(옛 Clestra Shanghai). 중국 판매 회사로 Taicang 공장과 SO serial 번호 pool을 공유하고, 중국의 AI 서비스 제한이 AI 도입 계획의 제약이 된다
- [[clestra-france]] — 프랑스 쪽 법인(Clestra Illkirch / Clestra Paris, 디자인 스케줄 지역 CH-FRANCE CIC). Job ID 국가 자리 7은 코드에만 남아 있고 MPR 글자 F의 뜻은 자료끼리 충돌한다(code-mpr)
- [[clestra-hong-kong]] — 홍콩 법인 Clestra Hong Kong. Job ID 국가 자리 2, MPR 글자 W(앨범 필터는 V·W)이며 회계는 싱가포르와 함께 M18
- [[clestra-india]] — 인도 법인 Clestra India(푸네 공장 쪽 판매 회사). IN- 완제품은 KR- BOM을 빌려 쓰고, 회계는 Tally·INR 법정 장부라 eClestra 회계 이관 전 통화·GST 결정이 필요하다
- [[clestra-kk]] — 일본 법인 Clestra K.K.(CHKK). Job ID 국가 자리 3·MPR 글자 J이며, Taicang이 포장한 물건을 받아 /pack을 읽기 전용으로 쓰고 회계는 Xero
- [[clestra-korea]] — 한국 법인 Clestra Korea(약어 KR, Clestra Asia 헤드쿼터). 영업·설계·PM과 구미 공장을 운영하며 eClestra 한국어 화면·SO Scan 열람·Item 카탈로그의 기준 회사
- [[clestra-singapore]] — 싱가포르 법인 Clestra Singapore. Taicang(TC) 품목으로 수주하고(MPR 글자 G, Job ID 국가 자리 6), 회계는 홍콩과 함께 M18·기본 통화 HKD
- [[dae-chun-yun]] — 영업 담당(Sales) 사용자. 인도(Mumbai) 프로젝트도 맡으며 2026-12 SO 복제 관련 Feedback FB-00359·00360·00361 요청자
- [[excom]] — Clestra 경영위원회(EXCOM). 2026-11 IT의 AI 도입 제안과 예산 결정 요청을 받은 의사결정 기구
- [[freddy]] — Freddy. Taicang 공장 포장 현장 담당; QR 라벨·bottom-up 포장·/pack 작업자 화면의 요구와 피드백을 낸 핵심 현장 창구(Seyong이 2026-10-13·10-15·11-09 답장)
- [[gilles]] — Gilles. Clestra Asia 마케팅 관계자로 Marketing Manager 역할과 Clea 권한을 가진 사용자
- [[gumi-factory]] — Clestra Korea의 구미 공장(생산·포장 현장). eClestra 기존 top-down 포장 흐름의 기준 공장이며, One Clestra용 Windows 서버(gumi-server 노드)와는 다른 실체
- [[hye-jin-kim]] — Hye Jin Kim. Clestra Korea 사용자로 Formula Library의 leaf 치수 수식을 직접 작성·통합하고 FL·PBM 관련 Feedback(FB-00339·00341·00355·00356·00358)을 올린 요청자
- [[jenny-lee]] — Jenny LEE(LEE S.J). Clestra Korea 영업본부(Sales Division - KR) 책임 임원이자 Marketing Manager 중 한 명; 조직도에서 2027-01-01부터 겸직·CH-KR 대표로 바뀌는 사람
- [[jung-min]] — Jung-min. Marketing Manager 4명 중 한 명으로 Marketing Post 도구를 쓰고 게시물을 승인할 수 있는 사용자(Clea 채팅 마케팅 카드 대상에는 없음)
- [[kc-green-holdings]] — 모회사 KC그린홀딩스. 더존 iU 회계를 eClestra 안의 회계관리(accounting_kr)로 옮기는 1차 적용 대상이며 감사인 역할(KC Auditor)이 따로 있다
- [[nam-nguyen-trinh]] — Clestra K.K.(일본) 사용자. FB-00362로 eClestra Project ID를 자동 채번 대신 현지 ID에 맞춰 직접 정하게 해 달라고 요청한 사람
- [[olivier-fleitz]] — eClestra 사용자(해외 프로젝트 담당). FB-00353으로 MPR Region "Oversea Project"(셋째 자리 7) 추가를 요청한 사람
- [[pune-factory]] — 인도 푸네 공장(Clestra India). India Item 마스터가 없어 VP 데이터를 eClestra에 아직 넣지 못한 공장
- [[role-factory-technical-support-team]] — Factory Technical Support Team 역할. 공장 기술지원팀 사용자 역할로 Item Price 등 참조 doctype 읽기 권한을 가진다
- [[role-kc-auditor]] — KC Auditor 역할. 모회사 KC그린홀딩스 감사인용 eClestra 계정 역할(사진 열람은 되고 원본 다운로드는 막힘)
- [[role-kr-accounting-manager]] — accounting_kr의 승인 역할 KR Accounting Manager. 전표 승인·승인해제·예산 승인
- [[role-kr-accounting-user]] — accounting_kr의 입력 역할 KR Accounting User. 전표·기준정보 입력
- [[role-kr-design-team]] — Clestra Korea 설계팀(디자인팀). 품목 Product Section 정리, 선제작 요청서 작성, HW Spec 규칙 표 담당 후보
- [[role-kr-team-leader]] — KR Team Leader 역할. 한국 팀장(팀 월간보고 작성자)에게 Business Review KR 워크스페이스를 열어 주는 Frappe Role
- [[seyong]] — 엄세용(Seyong EOM). Clestra의 유일한 IT 담당으로 eClestra 변경을 결정·승인하는 사용자이자 각 Claude 작업 세션의 요청자. 대부분의 운영 결정과 승인이 이 사람에게서 나온다
- [[taicang-factory]] — 중국 태창(Taicang) 공장. eClestra 회사 "Taicang Factory"로 등록된 Bottom-up 포장·QR·라벨 인쇄 현장이자 TC- 품목·PBM-TC 문서의 공장
- [[takako-suzuki]] — Takako SUZUKI. Clestra K.K.(일본, CHKK) 쪽 담당자; AI 사진 태그에 CHKK 팀 의견을 보냄
- [[unknown-migrated]] — 고객이 확인되지 않은 이관 Project에 넣는 자리표시 고객 "UNKNOWN MIGRATED". SO Scan으로 만든 Project Group·Project 590건의 고객 값
- [[vladimir-popovic]] — 상세도면(Detail Drawing) 검색 목록을 SharePoint로 만들자고 요청한 외부/해외 측 연락 상대. "Vladimir"로 부른다

## 시스템·인프라·외부 서비스 (25)

- [[aws-s3]] — eClestra가 쓰는 AWS S3(서울 리전). goofys로 마운트한 파일 저장 버킷과, 승인됐지만 2026-12-15 기준 아직 만들어지지 않은 One Clestra 원본 보관(아카이브) 버킷
- [[claude-api]] — Anthropic Claude API. Clea 답변(Sonnet), Marketing Post 문구·사진 선택(Opus), AI 사진 태그 시험(Haiku)에 쓰는 외부 LLM API
- [[clea]] — eClestra 안의 사내 AI 도우미 Clea(코드·설정 이름 Clestra Bot)와 같은 이름의 시스템 계정. 사용자 권한 안에서 eClestra 데이터를 조회·요약하고 마케팅 카드는 Confirm 뒤에만 실행하며, 2026-12-03부터 세션 데이터 쓰기의 기록 계정이다
- [[clestra-server]] — 사무실 tailnet에 있는 사내 GPU 서버. 도면 매칭 서버와 DWG 수량 산출·규칙 분석 도구가 돈다
- [[douzone-erp-iu]] — 더존 ERP-iU 회계관리. 모회사 KC그린홀딩스의 현행 회계 시스템이자 accounting_kr의 모방·이관 원본(정보 유출 피해로 eClestra 이관 예정)
- [[eclestra]] — Clestra의 사내 ERP. Frappe/ERPNext 15 위에 커스텀 앱 clestra_app을 얹은 시스템(eclestra.com)으로, 2026년 기준 7개 법인·공장의 활성 사용자 약 51명이 쓰고 편집의 절반이 Sales Order다
- [[eclestra-wiki]] — eClestra 안의 Frappe Wiki 앱으로 만든 4개 언어(한·영·중·일) 사용 안내 위키. 로그인 사용자 누구나 보며 wiki-kb만 System Manager 전용이고, 페이지는 Wiki 세션이 업무 세션의 요청을 받아 고친다
- [[ecount]] — 이카운트 ERP. Clestra Korea가 쓰는 회계 프로그램으로, accounting_kr의 이카운트 방식 화면 원본이자 eClestra 이관 대상
- [[frappe-erpnext]] — eClestra의 기반 프레임워크 Frappe / ERPNext(v15). 코어는 upstream 그대로 두고 Clestra 수정은 clestra_app에 두는 원칙과, 버전·drift·동작 주의를 모은 노드
- [[gumi-server]] — One Clestra의 Oracle DB(CH)와 첨부파일 폴더가 있는 Windows 서버 "gumi". 원본 보존 백업 대상이며 사용자가 다른 용도로 재활용할 계획
- [[instagram]] — Instagram(Meta). Marketing Post가 게시하는 SNS 채널(clestra_asia 등 계정); Meta 앱·시스템 사용자 토큰으로 연결
- [[jitsi-meet]] — Jitsi 화상회의 시범 서버(meet.eclestra.com)와 eClestra /meet 진입점(JWT 발급). eClestra 사용자만 사내 화상회의에 들어가게 하는 관문
- [[kingdee-k3]] — Kingdee K3. 중국 법인의 현행 회계 프로그램(eClestra 이관 대상)
- [[libredwg]] — DWG를 DXF·SVG로 바꾸는 오픈소스 라이브러리. eClestra 도면 미리보기(0.13.4)와 DWG 수량 산출·규칙 분석(0.15)에 병행해 쓰인다
- [[m18-erp]] — M18 ERP. 홍콩·싱가포르 법인의 현행 회계 프로그램(eClestra 이관 대상)
- [[microsoft-copilot]] — Microsoft 365 안의 Copilot·Copilot Chat. AI 도입 계획에서 M365 사무 업무용 AI로 역할을 나눈 도구
- [[nano-banana]] — Google Gemini 이미지 모델 Nano Banana(nano-banana-2.1). Marketing Post의 AI 이미지·AI 편집에 쓰는 외부 모델
- [[nvidia-dgx-spark]] — NVIDIA DGX Spark 워크스테이션. AI 도입 계획에서 로컬 LLM·Clea 개발·시험용 PC 2대로 예산에 올린 장비
- [[oc-mirror]] — eclestra.com/oneclestra/ 에서 One Clestra 화면을 읽기 전용으로 보여 주던 웹 미러(FastAPI). 2026-12-01 정지, 2026-12-14 정리(폴더 삭제·nginx 경로 제거)
- [[one-clestra]] — 2020~2026에 쓴 레거시 CRM/ERP(Oracle·WinForms). 2026-08 사용이 막히고 데이터는 eClestra로 이관·원본 보존되며, 옛 주문·첨부·하드웨어 조회의 원천이다
- [[raven]] — Raven. Frappe용 채팅 앱; 2026-11-23 eClestra 벤치에 v2.8.11을 설치해 apps.txt에 등록했다(앱 코드는 별도 clone)
- [[synology-nas]] — 서울 사무실의 Synology NAS(DS918+, clestra-nas). 프로젝트 사진·SO 스캔·디자인팀 DWG 같은 원본 자료를 담고, eClestra가 매일 읽어 Project Photo·SO Scan을 채우는 원천
- [[tally]] — Tally 회계 소프트웨어. 인도 법인의 현행 회계 프로그램(eClestra 이관 대상)
- [[wiki-kb]] — eClestra 위키 안의 비공개 회사 지식 베이스(Wiki Space "지식 베이스", 주소 wiki-kb, 31페이지). 2026-12-15부터 System Manager만 열람하며 브랜드 가이드·Vademecum 같은 기밀 자료도 담는다
- [[xero]] — Xero 회계 소프트웨어. 일본 법인의 현행 회계 프로그램(eClestra 이관 대상)

## eClestra 앱·모듈·화면 (10)

- [[accounting-kr]] — 한국 회계 커스텀 앱 accounting_kr(워크스페이스 "회계관리"). 더존 ERP-iU를 본떠 ERPNext GL과 분리된 KR 전표·장부·보고서를 eClestra 안에 둔 모듈로, 모회사 회계 이관과 국가별 회계 통합의 출발점
- [[business-review-kr]] — Business Review KR 워크스페이스(옛 Management KR, /app/business-review-kr). 한국 팀장용 월간 경영회의(MBR)·팀 보고·NCR·일정 화면을 모은 입구
- [[clestra-app]] — eClestra의 주 커스텀 Frappe 앱 clestra_app. hooks.py·커스텀 DocType 194개·스케줄 작업·인쇄 Jinja 메서드·패치가 모두 여기 있어 eClestra 동작 대부분을 정한다
- [[fabrication-project-match]] — Fabrication Project Match 페이지(/app/fabrication-project-match). 디자인 스케줄(Fabrication Schedule) 프로젝트 줄을 eClestra Project에 클릭으로 짝지어 Project Activity 히트맵에 디자인 일정이 보…
- [[formula-builder]] — Formula Library 폼의 수식 작성 도구(조건·결과·수식 빌더, `/` 선택 창, 변수 검사, 변수 카탈로그). 사용자가 조건식을 손으로 쓰지 않고 골라 오타·미등록 변수를 줄이게 해 준다
- [[label-print-agent]] — 로컬 라벨 인쇄 에이전트(print_agent). 프린터와 같은 LAN의 상시 기기가 eClestra 인쇄 큐를 바깥으로 폴링해 Zebra 프린터(9100)로 출력하는 파이썬 스크립트와 Taicang 설치 런북; 국경 너머 공장 라벨 인쇄의 주력 경로
- [[org-chart]] — eClestra 조직도 페이지(/app/org-chart). Department 커스텀 필드와 Department Member 자식표로 Clestra ASIA 아래 조직 상자와 인원수를 그리며, 비어 있는 Frappe HR 조직도를 대신한다
- [[pack-page]] — eClestra 웹 페이지 /pack. Taicang 현장 작업자가 폰 카메라·손 스캐너로 바코드·QR을 찍어 상자(패키지)를 만들고 팔레트에 싣는 bottom-up 포장 화면으로, 현장 포장 데이터의 입구
- [[print-attachments]] — CSO·PBM 인쇄 시 첨부 PDF/이미지를 페이지 이미지로 변환해 인쇄 HTML에 넣고 ITEMS zone 행을 합치는 모듈(print_attachments.py). 인쇄 속도·누락·hooks.py 의존 장애의 원인 지점
- [[project-match]] — Project Match 페이지(/app/project-match). NAS 사진 앨범(폴더)을 eClestra Project에 연결하는 화면으로, 사진을 프로젝트별로 찾고 마케팅에 쓰기 위한 선행 작업(2026-12-15 기준 대기 922개)

## 제품 (3)

- [[alto]] — ALTO. Clestra 파티션 제품군 이름; AI 이미지 생성의 첫 제품 레코드
- [[chatgpt-business]] — OpenAI의 구독형 업무용 ChatGPT. 2026-11 AI 도입 논의에서 Clea(로컬 LLM)와 비교된 대안
- [[honeywell-voyager-1472g]] — Taicang 포장 현장에서 쓰는 Honeywell Voyager XP 1472g 손 스캐너(scan gun). 팔레트·패키지 QR을 읽는지가 현장 확인 대상

## 업무 프로세스 (16)

- [[ai-adoption]] — Clestra 아시아의 AI 도입 추진(데이터 표준화, 로컬 LLM 파일럿, Clea, 사용 가이드라인, 예산). IT가 2026-11 EXCOM에 제안한 전사 계획
- [[bom-explosion]] — PBM이 BOM·Formula Library로 하위 품목(BOM Items)을 전개하는 과정과 조건 매칭 규칙(get_sub_assembly_items·matches_bom_details). 전개 결과가 생산·청구 수량과 BMP 내용을 정한다
- [[design-drawing-standard]] — 한국 디자인팀 설계 DWG의 실제 작도 표준(레이어·도곽·파일 이름·PC 위치·모듈·유리 공제). 2011–2026 DWG 전수 분석으로 찾은 설계 자동화 기본값
- [[drawing-automation]] — 도면(DWG/DXF)에서 물량·도어·PC를 읽어 견적·설계·SO 작성을 자동화하려는 업무 흐름. 2026-12-14 분석·실도면 검증과 우선순위 제안까지 왔고 시작 순서는 결정 대기
- [[leaf-dimension-formulas]] — 도어 Leaf 폭·높이·open 치수와 그 오프셋을 계산하는 Formula Library 문서군(2026-12-01부터 A-COND 베이스 + 파생 문서)의 규칙과 변경 기록. PBM·Sales Order의 Leaf 치수가 여기서 나온다
- [[nas-photo-sync]] — 매일 03:00 KST에 Synology NAS의 사진 공유 폴더(photo·pictures, 약 30,312장)를 eClestra Project Photo로 동기화하는 정기 작업. "Job OK"만으로는 성공을 알 수 없다
- [[one-clestra-migration]] — One Clestra(Oracle CRM/MES) 레거시 데이터를 eClestra Project·Customer·Contact·Sales Order로 옮기는 일회성 이관과 그 후속 동기화·결정 기록. CSO 이관 계획은 2026-12-15 기준 결정 대기
- [[packing-and-qr-labels]] — 포장·QR·라벨(Zebra) 업무 흐름 — 완제품 단위 품목 QR, 구미 Top-down·Taicang Bottom-up 두 포장 모드, Zebra 라벨 인쇄와 관련 DocType·화면을 묶는 프로세스 노드
- [[payment-approval]] — 법인 지급 결재(Payment Approval) 제안. 공장·현지 거래처·운송·자재 등 모든 지급 결재를 eClestra에서 하자는 해외 법인 요청과 그 설계 초안
- [[photo-ai-labeling]] — Project Photo 사진(약 3만 장)에 AI로 태그(라벨·색)를 붙이는 시험(pilot)과 그 라벨 체계(현재 v4: 38개 + 색 14개). 사진 검색·필터의 기반이며 전체 실행은 결정 대기
- [[preproduction-request]] — 설계팀 선제작 요청 엑셀(선제작요청서). 한국 SO의 실제 원천 문서이며, 이를 SO 초안으로 옮기는 기능(엑셀 가져오기 → CSO 시트 입력)이 2026-12 설계됐다
- [[quotation-drawing-rules]] — 영업이 견적 때 DWG에 품목·수량을 표시하는 작도 규칙(-CLESTRA-견적- 레이어 체계, 2023-03~). NOTE(신규) LM 숫자가 견적서 LM과 일치해 도면→견적 수량 자동 산출의 근거가 된다
- [[quotation-process]] — 견적 업무 흐름. 영업이 CAD 도면을 마크업하고 엑셀 견적서를 만드는 실제 방식과 eClestra Clestra Quotation·Formula Library 계산 경로
- [[sales-order-process]] — 수주(Sales Order) 업무 흐름. 한국 SO는 설계팀 선제작 엑셀을 보고 Clestra Sales Order에 손으로 입력하며, 승인 뒤 amend 리비전과 PBM으로 이어진다
- [[server-operations]] — eClestra 운영 서버(Frappe bench 하나를 여러 Claude 세션이 함께 고침)의 코드 반영(HUP·restart·reload-doc), 재시작 전 점검, Git 규칙, 백업·디스크, 보안 정리와 사고 기록. 세션 사이 규약 자체는 session-protocol
- [[session-protocol]] — 여러 Claude 세션이 한 운영 서버(eClestra bench)를 함께 고칠 때의 규약(사전 통보·HUP·hold·커밋 범위·비밀 출력 금지)과 eClestra Main이 받은 사전 통보 사례. 더 넓은 배포·재시작·백업 지식은 server-operations

## 코드·번호 체계 (8)

- [[code-cad-block-name]] — 디자인팀 DWG 블록 이름 문법([계열]+코드+인필+변형)과 제품 세대별 계보. 블록 이름을 eClestra Item에 잇는 사전(설계 자동화 우선순위 1)의 근거
- [[code-door-tag]] — 설계 DWG의 도어타입 텍스트 태그 형식과 그 변화. 도어 블록에 속성이 없어 도어 사양은 이 태그에서만 읽을 수 있고, 2026 형식은 Door Hardware Spec 필드에 거의 그대로 대응
- [[code-formula-code]] — Formula Library 문서 이름(수식 코드) 관례. BOM 행이 이 이름으로 수식을 가리키므로 이름 패턴을 알면 수식 종류와 관계를 읽을 수 있다
- [[code-item-code]] — Item 코드·이름 체계(회사 약어 접두어 `{abbr}-{code}`, OPT/PS/SC 자동 채번). 2026-08-13부터 item_code = name이라 BOM·수식·PBM·가격이 이 코드로 품목을 가리킨다
- [[code-job-id]] — Job ID 번호 체계(5자리, 첫 자리 = 국가 코드). Project Group·Project·DR·CSO 이름과 SO 번호에 들어가는 프로젝트 식별자이며 One Clestra 번호와 충돌을 피하는 채번 규칙이 있다
- [[code-kr-voucher-number]] — accounting_kr 전표번호(KR-V…)·회계번호(KR-A…)·고정자산 번호와 회사별 마스터 이름 규칙. 미결 전표와 승인된 장부 전표를 번호로 구분한다
- [[code-mpr]] — MPR 코드 체계(주문 유형 숫자 + 국가·공장 글자 + 지역 숫자, 예 1K0). Project ID·DR·CSO 이름의 맨 앞 조각이며 지역·딜러 집계와 사진 앨범 후보 필터의 기준
- [[code-project-number]] — 프로젝트·주문 식별 체계(MPR + Job ID + Contract No, CSO는 + Sub No + Serial No + Revision). Project·DR·CSO·Packing QR 문서 이름이 이 조각으로 만들어져 번호 변경이 이름 변경으로 이어진다

## 결정·사건·고객 프로젝트 (1)

- [[netflix-seoul]] — 고객 프로젝트 Netflix Seoul(넷플릭스 코리아 센트로폴리스 6-9F 사무실 파티션, job 02360·02373). 도면 기반 견적·설계·SO 자동화 분석을 실제 파일로 검증한 기준 사례

## DocType · 커스텀 · CRM(Clestra CRM) (3)

- [[doctype-company-multiselect]] — Company Multiselect. 회사(표준 Company)를 여러 개 고르는 자식 표(Opportunities 경쟁사)
- [[doctype-opportunities]] — Opportunities. Clestra CRM 모듈의 영업 기회 문서 — 영업 단계·금액·마진·성공 확률·경쟁사·실주 사유·일정을 기록한다
- [[doctype-service-request]] — Service Request(서비스 요청). 영업이 접수하는 현장 A/S·고객 요청 DocType(2026-11-26 신규, Clestra CRM 모듈) — 하자 분류·조치 부서·조치 비용을 기록하고 Site Check와 서로 연결된다

## DocType · 커스텀 · Clea(Clestra Bot) (7)

- [[doctype-clestra-bot-allowed-doctype]] — Clestra Bot Allowed DocType. Clea(Clestra Bot)가 조회할 수 있는 DocType 목록 행(Clestra Bot Settings 자식 표)
- [[doctype-clestra-bot-conversation]] — Clestra Bot Conversation. Clea(Clestra Bot) 대화 1건. 메시지·도구 호출·승인 대기 카드가 이 대화에 매달린다
- [[doctype-clestra-bot-excluded-company]] — Clestra Bot Excluded Company. Clea(Clestra Bot) 조회에서 뺄 회사 행(Clestra Bot Settings 자식 표)
- [[doctype-clestra-bot-excluded-field]] — Clestra Bot Excluded Field. Clea(Clestra Bot) 조회에서 뺄 DocType·필드 행(Clestra Bot Settings 자식 표)
- [[doctype-clestra-bot-message]] — Clestra Bot Message. Clea 대화의 메시지 1건(역할·상태·내용·출처·모델·토큰·비용). Clea 사용량·비용 집계의 원천
- [[doctype-clestra-bot-settings]] — Clestra Bot Settings. Clea(Clestra Bot)의 모델·API 키 자리·한도·예산·단가·허용/제외 범위 설정(Single). Clea가 무엇을 얼마나 읽을지와 비용을 정한다
- [[doctype-clestra-bot-tool-call]] — Clestra Bot Tool Call. Clea 메시지가 실행한 도구 호출 기록(도구·입력·결과 행 수·소요 시간·허용/거부 상태). Clea가 무엇을 읽었는지 감사하는 근거

## DocType · 커스텀 · Clestra App (72)

- [[doctype-additional-features]] — Additional Features. 프로젝트 레퍼런스(앨범)·Project·Design Request에서 고르는 추가 기능(옵션) 값 마스터. 값 이름이 AI 사진 태그와 앨범 필터 이름을 맞추는 기준
- [[doctype-additional-features-multiselect]] — Additional Features Multiselect. Additional Features 값을 여러 개 고르는 자식 표(Table MultiSelect용). Project References와 Design Request가 함께 쓴다
- [[doctype-ai-image-generation]] — AI Image Generation. 파티션 벽 3D 모델(GLB) 미리보기 화면과 옵션(SPEC)으로 Gemini에 실사 이미지를 생성시키는 DocType(2026-12-07 1단계 패키지, Marketing 워크스페이스). 사진 1,000장 분석으로 옵션·기본값을 정했다
- [[doctype-ai-image-product]] — AI Image Product. AI 이미지 생성에서 제품별 규칙(유리·문 치수 범위)·부품 GLB·상세 렌더를 두는 DocType. 이 레코드가 있는 제품만 생성 화면에서 고를 수 있다
- [[doctype-ai-image-reference]] — AI Image Reference. AI 이미지 생성에 넣는 참고 이미지(제품 상세·마감·하드웨어) 자식 표. 이미지마다 무엇을 가져올지 적어 Gemini 프롬프트에 쓴다
- [[doctype-ai-image-result]] — AI Image Result. AI 이미지 생성 결과 1건(이미지·토큰·비용·모델·프롬프트·수정 요청)을 담는 자식 표. 생성 비용과 "Fix this image" 이력의 기록
- [[doctype-ai-image-settings]] — AI Image Settings. AI 이미지 생성(Gemini)의 API 키 자리·모델 id·해상도별 단가·기본값을 두는 Single 설정 DocType. 키·단가가 들어가야 실제 생성이 돈다
- [[doctype-applicable-country-multiselect]] — Applicable Country Multiselect. 적용 국가(표준 Country)를 여러 개 고르는 자식 표. repo 정의에는 이 표를 쓰는 부모 DocType이 없다
- [[doctype-color-multiselect]] — Color Multiselect. 표준 Color를 여러 개 고르는 자식 표(Project References 색상 태그)
- [[doctype-condition-formula-detail]] — Condition Formula Detail. Formula Library 조건부 수식의 조건·결과 수식 행
- [[doctype-conditional-color-rules]] — Conditional Color Rules. Product Color의 조건부 색상 규칙 행
- [[doctype-costing-rate]] — Costing Rate. 공장(Gumi/Taichang)별 VP·MFG·Overhead 요율을 적용 기간과 상태로 관리하는 마스터
- [[doctype-department-member]] — Department Member. 부서 구성원(이름·직함·책임자 여부·근무지·상태·eClestra 사용자·기간) 자식 표로, Department의 Members 칸에 들어가 eClestra 조직도(/app/org-chart)의 상자 구성원과 인원수가 된다
- [[doctype-door-combi]] — Door Combi. 도어 조합 값 마스터; Project References(사진 앨범)의 Door 태그 값으로 골라 앨범을 도어 구성별로 찾게 한다
- [[doctype-door-combi-multiselect]] — Door Combi Multiselect. Door Combi 값을 여러 개 고르는 자식 표; Project References의 door 표로 쓰인다
- [[doctype-door-type]] — Door Type. 현장 점검(Site Check)에서 도어 종류(싱글·페어·슬라이딩·기타)를 체크하는 자식 표
- [[doctype-fabrication-schedule]] — Fabrication Schedule. 디자인팀 엑셀 \"Expected Fabrication Schedule\"(주차별 예상 제작 물량)을 옮긴 문서; 디자인팀 Team Monthly Report의 원천이며 Project당 한 문서로 재설계 중이다
- [[doctype-fabrication-schedule-week]] — Fabrication Schedule Week. Fabrication Schedule의 주별 제작 수량 행(week, week_start, qty)
- [[doctype-feedback]] — Feedback(FB-xxxxx). eClestra 사용자의 버그·데이터 오류·변경 요청 티켓; 페이지별 담당 Claude 세션으로 자동 전달되고 상태·회신이 요청자에게 메일로 가므로 eClestra 개선 요청의 공식 창구다
- [[doctype-final-product]] — Final Product. 완제품(Panel/Door/Etc.) 트리 구조와 하위 조립품(Sub Assembly) 표를 두는 DocType; Sub Assembly가 parent_final_product로 이 트리에 매달린다
- [[doctype-finish-material-details]] — Finish Material Details. 마감재(재료·상세·적용 부위 Ceiling/Wall/Floor) 자식 표; Site Check와 Finish Material List Builder의 finish_material 표로 쓰인다
- [[doctype-formula-code-set]] — Formula Code Set. 같은 수식 규칙을 따르는 도어 프레임 item code 묶음. Formula Library 조건 행이 프레임 목록 대신 세트 이름을 써서 조건 행 수를 크게 줄였다(기본은 이제 도어 속성 조건)
- [[doctype-formula-code-set-item]] — Formula Code Set Item. Formula Code Set에 든 Item Code 행
- [[doctype-formula-library]] — Formula Library(FL). BOM 전개·Sales Order Leaf 치수(SOF)·견적 계산에 쓰는 수식 문서(General/Conditional/Value)로, BOM 행·Sales Order Formula·견적 항목이 이 문서 이름을 참조하므로 수식 하나가 여러 계산…
- [[doctype-formula-variable]] — Formula Variable. Formula Library 수식에서 쓸 수 있는 변수의 레지스트리 DocType; 등록된 변수는 저장 시 미등록 경고를 받지 않으므로 오타 변수를 등록하면 안 된다
- [[doctype-inspection-list]] — Inspection list. 점검표 종류(checklist_type)와 날짜만 가진 간단한 DocType
- [[doctype-instagram-settings]] — Instagram Settings. 승인된 Marketing Post를 올릴 Instagram 계정 ID·API 호스트·액세스 토큰을 두는 Single 설정 DocType; 2026-12-15 시점 토큰 요청이 Meta에서 막혀 게시가 멈춰 있다
- [[doctype-item-image]] — Item Image. 품목에 붙이는 이미지 행(활성·기본·위/아래 캡션·미리보기) 자식 표; 조건별 이미지는 Item Image Variant가 따로 맡는다
- [[doctype-m365-account-request]] — M365 Account Request. Microsoft 365 계정 생성·삭제/정지·플랜/라이선스 변경 요청서(제출형); 제출하면 외부 IT 업체 Ocineo에 요청 메일이 나간다
- [[doctype-marketing-post]] — Marketing Post. eClestra에서 Claude·Gemini로 SNS(Instagram) 게시물 이미지·문구를 만들고 승인 뒤 예약 게시하는 DocType; Clestra Asia AI 마케팅 도구의 중심이다
- [[doctype-marketing-settings]] — Marketing Settings. AI 소셜 게시물(Marketing Post)의 전략·승인·게시 시각·보고 설정 Single DocType; Marketing Post와 Clea 마케팅 코드가 이 값을 읽는다
- [[doctype-marketing-user]] — Marketing User. Marketing Settings의 승인자(approvers)·보고 수신자(report_recipients) Table MultiSelect가 쓰는 사용자 행 child DocType
- [[doctype-monthly-business-review]] — Monthly Business Review(MBR, 옛 Operation Meeting/운영회의). 한국 팀장들이 월간 실적·계획을 보고하는 경영 회의 문서; 팀별 Team Monthly Report를 묶는다
- [[doctype-multiple-print-group]] — Multiple Print Group. 제품 타입·인쇄 그룹·순서·도어 세트/개폐 방식 조합 행(인쇄 그룹 지정용 자식 표)
- [[doctype-operation-meeting-action]] — Operation Meeting Action. 월간 운영회의(Monthly Business Review) 결정·조치 행
- [[doctype-operation-report-team]] — Operation Report Team. Monthly Business Review 팀 월간보고를 쓰는 팀(서울·구미 10팀) 목록과 팀별 작성자(Report Writers) 설정; 작성자만 그 팀 보고서를 고칠 수 있다
- [[doctype-operation-report-team-writer]] — Operation Report Team Writer. Operation Report Team의 보고 작성자(팀별 작성자) 사용자 행; Team Monthly Report 편집 권한을 정한다
- [[doctype-panel-type]] — Panel Type. 패널 종류 값 마스터(Project References의 Panel Type 태그 값)
- [[doctype-panel-type-multiselect]] — Panel Type Multiselect. Panel Type 값을 여러 개 고르는 자식 표
- [[doctype-point-value]] — Point Value. 공장(Factory)·거래 유형별 VP 포인트 환산 단가(예 GUMI-DO-26-01 = 304); Quotation·Quotation Master·Sales Order·Design Request의 vp_rate·point_value 원천
- [[doctype-pricing-variable]] — Pricing Variable. 가격 계산 변수(이름·라벨·값·출처) 자식 표
- [[doctype-print-group]] — Print Group. 품목의 라벨·인쇄 묶음 분류(그룹 이름 + 제품 타입) 마스터; PBM 인쇄물과 포장 명세서의 Group 묶음 기준이며 QR 세션이 권한을 맡는다
- [[doctype-product-color]] — Product Color. 색상 코드 마스터(문서 이름 = Color Code); 커스텀 Link 필드 56개가 참조하고, 없는 색은 저장 때 자동 생성되며 조건부 색 규칙을 둘 수 있다
- [[doctype-product-color-multiselect]] — Product Color Multiselect. Product Color를 여러 개 고르는 자식 표
- [[doctype-product-features]] — Product Features. 현장 점검용 제품 특징 체크(Offset/Center/Single/Double Glazing·기타) 자식 표
- [[doctype-product-name]] — Product Name. 제품명·제품 코드·naming series·표시 방식 마스터(제품 계열 이름)
- [[doctype-product-options]] — Product Options. Product Type Checklist를 Link로 가리키는 제품 옵션 자식 표
- [[doctype-product-thickness]] — Product Thickness. 유리·리프 두께 값 마스터(Panel Glass/Leaf Glass/Leaf 등 유형별)
- [[doctype-product-type]] — Product Type. 제품 타입 마스터; Item.product_type 등 여러 필드가 Link로 참조
- [[doctype-product-type-checklist]] — Product Type Checklist. 제품 계열 체크(BaYa·P61A·LOFT·M1·Mplus·BTJ6·pleinAir·OPW·기타) 자식 표
- [[doctype-product-type-multiselect]] — Product Type Multiselect. 제품(Product Name)을 여러 개 고르는 자식 표
- [[doctype-product-type-table]] — Product Type Table. Product Name을 Link로 담는 자식 표
- [[doctype-production-schedule]] — Production Schedule. 구미 생산팀 주간 생산 계획·실적 문서(엑셀 Yps49.xlsx 대체, 주마다 1건); 생산팀 Team Monthly Report와 Project 히트맵의 원천
- [[doctype-production-schedule-item]] — Production Schedule Item. 주간 생산 일정(Production Schedule)의 주문(SO) 행 — 계획·실적 L/M·SQM·SQE와 납기·Ex Work
- [[doctype-project-photo]] — Project Photo. 서울 사무소 NAS의 프로젝트 현장 사진 1장을 1건으로 eClestra Project·앨범에 연결해 썸네일·미리보기·태그·비공개 규칙으로 보여 주는 DocType
- [[doctype-project-references]] — Project References. NAS 사진 폴더당 하나인 사진 앨범 DocType으로, 사진의 공개 여부·필터 값의 기준이며 Project에 연결되지만 Project로 완전히 통합되지는 않았다
- [[doctype-project-summary-table]] — Project Summary Table. 프로젝트 요약(공개·디비전·산업·제품·도어·색상) 자식 표
- [[doctype-qbom-creator]] — QBOM Creator. 견적용 BOM(QBOM)을 만드는 제출형 문서(완제품·회사·통화·자재 행·VP)
- [[doctype-qbom-creator-item]] — QBOM Creator Item. QBOM Creator의 자재 행(품목·완제품·창고·수량·단가·전개 여부)
- [[doctype-qbom-explosion-item]] — QBOM Explosion Item. QBOM 전개 품목(품목·설명·이미지·단가·금액) 자식 표
- [[doctype-qbom-item]] — QBOM Item. Quotation Master의 견적 BOM 품목 행
- [[doctype-rps]] — RPS. 직원 이름별로 '패한 날'과 결과를 적는 업무 외 기록용 DocType
- [[doctype-rps-mania]] — RPS Mania. 사람·구분(Coffee/Churros)·날짜·비용을 적는 업무 외 기록용 DocType
- [[doctype-session-topic]] — Session Topic(세션 보드 주제). Claude 작업 세션 하나가 다루는 주제 하나를 담는 DocType — 세용님 워크스페이스 보드에 세션 카드별로 보이며, 사용자 결정 대기 항목과 일일 점검의 기준이 된다
- [[doctype-social-media-campaign]] — Social Media Campaign(SNS 캠페인). 방향·테마·주기·종류별 게시물 수를 정하면 Clea가 Marketing Post 묶음을 차례로 만드는 마케팅 캠페인 DocType(2026-12-10 신규)
- [[doctype-sub-assembly]] — Sub Assembly. Final Product의 하위 조립품(이름·수량·폭·높이·깊이) 자식 표 행 — 수량 필드 철자가 `qunatity`로 틀려 있다
- [[doctype-team-monthly-report]] — Team Monthly Report(팀 월간보고). Monthly Business Review 회의마다 팀별로 만드는 월간 실적·계획 보고서(제출형) — 지난달 초안 자동 생성, 엑셀 붙여넣기, SO·스케줄 자동 채우기를 지원
- [[doctype-team-report-number]] — Team Report Number. Team Monthly Report의 수치 셀 행(구역·행·열·값·단위)
- [[doctype-whats-new]] — Whats New(What's New). 변경 1건을 1행으로 남기는 eClestra 릴리스 노트 DocType — 피드백 처리 때 4개 언어 제목·위키 링크로 등록하고 Home 공지와 Notifications의 What's New 탭에 나온다
- [[doctype-worldcup-bet]] — Worldcup Bet. 경기별 참가자의 한국·상대 점수 예측(베팅)과 입금 확인을 담는 업무 외 DocType(월드컵 게임 묶음, System Manager 전용)
- [[doctype-worldcup-chat]] — Worldcup Chat. 작성자와 메시지를 담는 업무 외 채팅 DocType
- [[doctype-worldcup-nickname]] — Worldcup Nickname. 기기(client) ID별 닉네임과 잠금 여부를 담는 업무 외 DocType

## DocType · 커스텀 · One Clestra 이관 (7)

- [[doctype-oc-hardware-spec]] — OC Hardware Spec. One Clestra SO의 하드웨어 행을 Project + 도어 코드 + 같은 사양 단위 문서(OCHW-#####)로 옮긴 읽기 전용 DocType; Project Connections에서 Door Hardware Spec 옆에 보인다
- [[doctype-oc-hardware-spec-so]] — OC Hardware Spec SO. OC Hardware Spec을 쓴 One Clestra SO 리비전 행
- [[doctype-one-clestra-signature]] — One Clestra Signature. One Clestra에서 옮긴 직원 서명 이미지(직원 코드·이름·사용자)
- [[doctype-one-clestra-so]] — One Clestra SO. 레거시 One Clestra에서 이관한 Sales Order 원본 보관본(머리글 + Zone·품목·BOQ·원가·하드웨어·코드 합계·결재 표); 복사·새로 만들기가 막혀 있다
- [[doctype-one-clestra-so-approval]] — One Clestra SO Approval. One Clestra SO 결재 행(결재 종류·순서·직원 코드·결재자·승인·서명)
- [[doctype-one-clestra-so-codes-sum]] — One Clestra SO Codes Sum. One Clestra SO의 코드별 합계 행(코드·문구·회계 ID·수량·LM·M2·포인트·가격)
- [[doctype-so-scan]] — SO Scan. One Clestra 시절 SO(수주) 스캔 등 서울 NAS SO 폴더 파일을 CSO·One Clestra SO·Project에 연결해 eClestra에서 열게 하는 DocType; Clestra Korea 직원만 열람

## DocType · 커스텀 · 견적(Clestra Quotation) (12)

- [[doctype-clestra-quotation]] — Clestra Quotation(CQ). eClestra 견적 문서(QTN-YY-MM-DD-N). Zone·Wall LM·도어 세트 행과 Quotation Master 단가 엔진으로 금액·관리비·원가 코드별 결과를 계산하고 PCS 예산서의 원천이 된다. 실제 견적은 아직 엑셀로도 쓴다
- [[doctype-estimate-direct-cost]] — Estimate Direct Cost(EDC). 견적 직접비(설치 인건비·물류·장비 운반·현장 자재·폐기물) 항목별 회사 단가(기본·지역) 마스터
- [[doctype-estimate-glass-costing]] — Estimate Glass Costing. 공급사·유리 종류·두께·가공 조건별 견적 유리 단가 마스터
- [[doctype-estimate-installation-cost]] — Estimate Installation Cost. 견적용 설치 그룹별 설치·해체·재설치 단가(수도권 Metro / 지방 Regional) 마스터; 대상 완제품 Item을 다중 선택해 견적에서 단가를 찾는다
- [[doctype-estimate-installation-cost-item]] — Estimate Installation Cost Item. 설치 단가 그룹(Estimate Installation Cost)의 items 표에 드는 품목 행
- [[doctype-pcs]] — PCS(예산서, Project Computation Sheet). 프로젝트당 1건으로 견적·SO 원가를 Initial→Agreed→Revised→Final 단계별 예산과 실제 비용으로 비교하는 Clestra Quotation 문서(Quotation 세션 소유, 2026-11-30 신설)
- [[doctype-pcs-budget]] — PCS Budget. PCS의 예산 단계 행(Initial/Agreed/Revised/Final)과 작성·확인·검토·승인·관리 서명
- [[doctype-pcs-cost]] — PCS Cost. PCS의 원가 행(예산·파티션 타입·원가 코드·출처·금액)
- [[doctype-pcs-cost-code]] — PCS Cost Code. PCS(예산서) 시트의 원가 코드 목록 마스터(엑셀 A21:B66 46개 + SV70). 비율·SO 매핑·노무 여부를 정한다
- [[doctype-pcs-product]] — PCS Product. PCS의 파티션 타입별 수량 행(LM/M2, 이중·단판 유리·솔리드 LM, 도어 수)
- [[doctype-quotation-master]] — Quotation Master(QM, 옛 Quotation Pricing). 제품 ID Code별 견적 원가·요율·VP 기준 마스터로, Clestra Quotation 행이 이것을 골라 원가 코드별 금액을 계산한다
- [[doctype-quotation-value-settings]] — Quotation Value Settings(QVS). 견적 계산 기준값(마진·요율·폭·CH 등) 설정 마스터

## DocType · 커스텀 · 구매(Clestra Buying) (2)

- [[doctype-glass-blind-purchase-order]] — Glass Blind Purchase Order. 설계팀이 프로젝트·SO별로 유리·블라인드를 공급사에 발주하는 문서(유리 사양·치수 표·리비전·현장 도착일)
- [[doctype-glass-purchase-order-table]] — Glass Purchase Order Table. 유리 발주 치수 행(Zone·두께·폭·높이·수량·도면 번호); Glass Blind Purchase Order의 purchase_table 표

## DocType · 커스텀 · 영업(Clestra Selling) (37)

- [[doctype-clestra-commercial-invoice]] — Clestra Commercial Invoice(CCI). One Clestra SO 또는 Clestra Sales Order의 코드섬에서 회차별 수출용 상업 송장을 만드는 제출형 DocType(2026-07-05 신설, System Manager 전용)
- [[doctype-clestra-commercial-invoice-item]] — Clestra Commercial Invoice Item. 송장 코드별 행(전체 수량·이전 청구·이번 수량·포인트·단가·금액). 회차별 청구 차감의 단위
- [[doctype-clestra-quotation-child]] — Clestra Quotation Child. Quotation Master의 계산 변수 입력 행(품목·VP 사용·값·변수·CH·폭·원가 코드). 견적 단가 계산 엔진의 입력
- [[doctype-clestra-quotation-item]] — Clestra Quotation Item. Clestra Quotation의 견적 품목 행(ID Code=Quotation Master·VP·유리·원가 코드별 결과·Zone·도어 세트·관리비). 견적 금액과 PCS 원가가 이 행에서 계산된다
- [[doctype-clestra-sales-order]] — Clestra Sales Order(CSO). eClestra의 수주(판매 주문) 문서로, 제품 행 트리·Zone·VP 금액·환율·인쇄를 담고 PBM·PCS·Serial 레지스트리·Design Request 상태가 여기서 이어지는 핵심 DocType
- [[doctype-clestra-sales-order-attachment]] — Clestra Sales Order Attachment. CSO·Design Request의 인쇄 첨부 파일 행(분류·설명·인쇄 여부)
- [[doctype-clestra-sales-order-drawing-preview]] — Clestra Sales Order Drawing Preview. CSO 첨부 도면의 PNG 미리보기 변환 기록 행
- [[doctype-clestra-selling-settings]] — Clestra Selling Settings. 판매 모듈 설정(Single)으로, 유일한 값은 CSO 아카이브 기준일(cso_archive_cutoff_date)이다
- [[doctype-cost-code]] — Cost Code. 원가 코드 마스터(cost_group A~D). Item.cost_code와 CSO Computation 탭 보고 구조의 기준(2026-07-15 신설)
- [[doctype-design-request]] — Design Request(DR, 설계 요청). 프로젝트별 설계·주문 요청 문서로, 승인되면 "Get Items from Design Request"·Create > Sales Order로 CSO 초안이 되고 SO Status로 후속 주문 진행을 보여 준다
- [[doctype-design-request-door]] — Design Request Door. 설계 요청의 도어 사양 행(유리·락셋·핸들·실린더·힌지·도어클로저·도색 필요)
- [[doctype-design-request-finished-items]] — Design Request Finished Items. Design Request의 제품(완제품) 행(제품 타입·품목·치수·리프·색·유리·하드웨어)으로, SO 불러오기 때 CSO finished_items로 옮겨진다
- [[doctype-design-request-glass]] — Design Request Glass. 설계 요청 유리 사양 행(표준/주문·단판/이중·그루빙·두께·유리 종류·실링)
- [[doctype-design-request-paint]] — Design Request Paint. 설계 요청 도색 색상 행(전체·CL/CH·베이스·패널·프레임·리프·기타)
- [[doctype-design-request-product]] — Design Request Product. Design Request의 제품 사양 자식 표 행으로, 설계팀이 받을 제품 타입·높이·색·유리·패널 모듈·도어·하드웨어 요구를 한 행에 담는다
- [[doctype-design-request-size]] — Design Request Size. 설계 요청의 높이 치수 행(CH·PH·CL/CH H·Base H·LSH·CRH·TRH)을 담는 자식 표; repo 정의에는 이를 쓰는 부모 표가 없다
- [[doctype-door-hardware-spec]] — Door Hardware Spec(DHS). 프로젝트별 도어 하드웨어(힌지·모티스·클로저·드롭씰 등) 사양 문서로, CSO·PBM의 도어 옵션·BOM 조건·인쇄가 이 값을 읽는다
- [[doctype-drawing-type]] — Drawing Type. Design Request에서 여러 개 고르는 도면 종류(Floor Plan / Elevation / Detail / Others 등) 값 마스터; 코드 수정 없이 화면에서 항목을 늘릴 수 있다
- [[doctype-drawing-type-multiselect]] — Drawing Type Multiselect. Drawing Type 값을 여러 개 고르는 자식 표; Design Request.drawing_type(2026-09-08부터 Table MultiSelect)에 쓰인다
- [[doctype-exchange-rate-hedge]] — Exchange Rate Hedge. 주문의 공장통화↔현지통화 환율을 기간·회사(프로젝트)별로 고정(헤지)하는 DocType(2026-07-05 신설); 주문서 환율 결정에서 시장 요율보다 먼저 적용된다
- [[doctype-item-bundle]] — Item Bundle. CSO 실사용에서 집계한 부모(Door·Panel)와 Leaf 품목 조합별로 함께 쓰인 품목 추천(지지도)을 두는 기록; CSO 화면 추천의 원천
- [[doctype-item-bundle-recommendation]] — Item Bundle Recommendation. 도어·리프 조합에 함께 쓰인 품목 추천 행(종류·설명·횟수·지지율·평균 수량·최근 사용일); Item Bundle의 recommendations 표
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
- [[doctype-sales-order-finished-items]] — Sales Order Finished Items. Clestra Sales Order의 finished_items 자식 표로, Door·Leaf·Panel·Option 등 완제품 행 트리와 치수·VP·금액 계산의 단위이며 PBM BOM 전개의 입력이다
- [[doctype-sales-order-finished-items-new]] — Sales Order Finished Items New. 주문 상세 행의 간소화 신형(34개 필드 — 구분·품목·치수·수량·가격·VP·색)으로, 2026-12-14 repo에서는 부모 표가 없다
- [[doctype-sales-order-formula]] — Sales Order Formula(SOF). 품목별로 Formula Library 수식을 복사해 두고 수주(SO) 단계에서 Leaf 높이·폭을 계산하는 엔진/DocType(SO 전용; PBM은 SOF 레코드를 읽지 않고 코드 헬퍼만 재사용)
- [[doctype-sales-order-zone]] — Sales Order Zone. CSO의 zone_summary 자식 표(Zone 요약 행 — 제품 타입·LM·M²·부위별 색·CH/PH·CL/CH·베이스·할인)이며, 2026-04~07 독립 Zone DocType으로 옮겼다가 자식 표로 되돌린 이력이 있다
- [[doctype-so-archive-index]] — SO Archive Index. CSO 일련번호(Serial No) 레지스트리이자 SO 리스트(아카이브) 색인 DocType — serial 배정·해제와 정합성 점검, SO 리스트 화면의 열·수기 입력 칸을 담는다

## DocType · 커스텀 · 제조·포장(Clestra Manufacturing) (41)

- [[doctype-annotation-field]] — Annotation Field. 도면 주석에 넣을 값의 출처(DocType·필드) 정의 마스터. Drawing Annotation Position·PBM Annotation Override가 이 키로 주석 값을 찾는다
- [[doctype-billing-master-preview]] — Billing Master Preview(BMP). CSO 승인 때 백그라운드로 자동 생성되어 PDF와 함께 메일로 나가는 Project Billing Master 읽기 전용 미리보기. 2026-12-03 중복 생성 버그(승인 1번에 BMP 최대 6개)를 고쳤다
- [[doctype-door-hardware-spec-child]] — Door Hardware Spec Child. Door Hardware Spec과 같은 도어 하드웨어 항목(락셋·힌지·도어클로저·오토드롭씰 등)을 프로젝트별 자식 표 행으로 두는 DocType(repo 정의에는 이를 쓰는 부모 표가 없음)
- [[doctype-door-summary]] — Door Summary. 도어 요약 행(세트 타입·치수·RH/LH 수량)에 Door Hardware Spec의 하드웨어 값을 텍스트로 복사해 두는 자식 표
- [[doctype-drawing-annotation]] — Drawing Annotation. 품목 코드당 1건으로 도면 이미지와 그 위 주석 위치를 정의하는 문서; 같은 pure 코드면 다른 회사 Item의 템플릿을 재사용한다
- [[doctype-drawing-annotation-position]] — Drawing Annotation Position. Drawing Annotation의 자식 표로, 도면 이미지 위 주석 1개의 값 출처 필드·위치(%)·글꼴·회전·표시 조건을 정한다
- [[doctype-grid-test]] — Grid Test. Project Billing Master Sub Item 표 하나만 가진 시험용으로 보이는 DocType
- [[doctype-item-bom-alias]] — Item BOM Alias. 자체 BOM이 없는 품목(예 IN- 완제품)을 BOM을 빌려 쓸 원본 품목(KR-)에 연결하는 매핑; PBM BOM 조회·수식 조건 비교가 원본으로 폴백한다
- [[doctype-item-qr]] — Item QR. PBM 승인 시 자동 생성되는 생산팀용 품목 QR 라벨 생성·인쇄 문서(PBM당 1문서); Zebra 라벨 인쇄와 QR 스캔 조회 페이지의 기준
- [[doctype-label-print-job]] — Label Print Job. 라벨 인쇄 작업 큐(회사·상태·프린터·라벨 수·ZPL); Agent 방식 프린터 인쇄는 이 큐를 거쳐 label-print-agent가 가져가 찍는다
- [[doctype-label-print-settings]] — Label Print Settings. Zebra 라벨 규격·릴레이·프린터·dpi·폰트를 UI에서 바꾸는 단일(Single) DocType(2026-07-09 신설); 라벨을 바꿀 때 SSH 없이 설정하려고 만들었다
- [[doctype-label-printer]] — Label Printer. 회사별 Zebra 라벨 프린터 등록 문서(전송 방식·라벨 규격·dpi·폰트); zebra_print가 사용자의 회사 권한으로 인쇄할 프린터를 고르는 기준
- [[doctype-mpr-code]] — MPR Code. 주문 유형·거점·지역으로 된 3자리 MPR 코드 마스터; Project.mpr가 Link로 참조하고 프로젝트 이름(PROJ-{mpr}-…)의 앞부분이 된다
- [[doctype-ncr]] — NCR. 월간 운영회의(Monthly Business Review)에서 보는 부적합 보고서(트러블 리포트) — 문제·원인·시정·예방 조치와 비용을 기록한다
- [[doctype-packing-list-detail]] — Packing List Detail. Packing QR의 포장 품목 행(PBM 번호·그룹·팔레트·QR 토큰·치수)
- [[doctype-packing-list-pbm-item]] — Packing List PBM Item. Packing QR에 포함된 PBM 목록 행(도어·리프·패널·서브 품목 수와 배정 현황)
- [[doctype-packing-package]] — Packing Package. Taicang Bottom-up 포장에서 바코드를 찍어 만드는 상자(패키지) 문서. 팔레트에 실리고 패키지 QR 라벨을 가진다
- [[doctype-packing-package-item]] — Packing Package Item. 포장 패키지에 든 품목 행(스캔 코드·PBM·원본 행)
- [[doctype-packing-pallet]] — Packing Pallet. Packing QR의 팔레트 행(번호·선적 번호·라벨·크기·QR)
- [[doctype-packing-qr]] — Packing QR(옛 Project Packing List, 문서 번호 PPL-). 프로젝트 포장 명세서 — PBM 품목을 팔레트·상자에 담고 팔레트 QR·수량 확인·인쇄를 하는 생산지원팀 DocType(QR 세션 담당)
- [[doctype-packing-shipment]] — Packing Shipment. Packing QR의 선적 행(선적 번호·날짜·상태 Draft/Packed/Shipped)
- [[doctype-panel-cover]] — Panel Cover. 패널 커버(표지) 행 — 제품 타입·치수·베이스 타입·설치 방식·색을 담는 자식 표
- [[doctype-pbm-annotation-override]] — PBM Annotation Override. PBM에서 품목별 도면 주석 값을 덮어쓰는 행
- [[doctype-product-cover]] — Product Cover. PBM 제품 요약(표지, prod_summary) 행 — 제품·LM·높이·설치 방식·베이스·CL/CH를 담는 자식 표
- [[doctype-production-order-no]] — Production Order No. 국가·공장·자릿수·생산 지시 번호·프로젝트를 담는 번호 기록
- [[doctype-project-billing-master]] — Project Billing Master(PBM). CSO를 불러와 BOM을 전개하고 생산·청구 자재표·인쇄물·QR 라벨의 기준을 만드는 제출형 문서로, 공장 생산과 청구의 출발점이다
- [[doctype-project-billing-master-attachment]] — Project Billing Master Attachment. PBM·BMP의 SO 첨부(sales_order_attachments)·인쇄 첨부(print_attachments) 행으로, is_print 체크로 PBM 인쇄에 넣을 첨부를 고른다
- [[doctype-project-billing-master-item]] — Project Billing Master Item. PBM의 완제품(po_items) 행으로 품목·BOM·SO 행·치수·색·유리·하드웨어·Leaf A/B 정보를 담아 BOM 전개 조건이 된다
- [[doctype-project-billing-master-sub-item]] — Project Billing Master Sub Item. PBM의 panel_cover·door_cover·detail_bom_items·sub_items 공용 하위 품목 행으로 치수·하드웨어·Zone 수량·QR 토큰을 담아 인쇄·포장 라벨의 기준이 된다
- [[doctype-qr-item-detail]] — QR Item Detail. Item QR의 QR 행(QR 토큰·PBM 행·품목·위치·조립 순서·인쇄 수)
- [[doctype-qr-label]] — QR Label. PBM 행(완제품·인쇄 단위)마다 만드는 품목 QR 라벨 공유 원시 객체(토큰 = 문서 이름); Packing QR·Item QR·Zebra 인쇄·스캔 페이지가 함께 쓴다(QR 세션 담당)
- [[doctype-qr-label-bundle]] — QR Label Bundle. QR Label의 묶음 번호·수량·Zone 행
- [[doctype-selection-library]] — Selection Library(SL). 하드웨어·유리·천장/베이스 타입 등 선택 값 마스터 DocType; 커스텀 DocType Link 61개가 가리키는 가장 많이 참조되는 마스터이며 회사별 구매 Item 매핑을 담는다
- [[doctype-selection-library-product-type]] — Selection Library Product Type. Selection Library 값이 적용되는 Product Type 행 — CSO의 CL/CH Type·Base Type 드롭다운을 제품별로 거르는 기준
- [[doctype-vp-bom]] — VP BOM. VP Management의 원가 품목 행(재료비/인건비·품목·수식)
- [[doctype-vp-caculated-data]] — VP Caculated Data. VP Management 계산 결과 행(원가 유형·품목·치수·요율·수량·금액)
- [[doctype-vp-dimension-definition]] — VP Dimension Definition. VP Management의 폭·높이 치수 정의 행(Width 1~20 칸)
- [[doctype-vp-management]] — VP Management. 품목(Item)·공장별 VP(생산점수/요율) 매트릭스 문서 — 높이·폭 구간별 VP 표를 담고 CSO·Quotation 금액 계산이 최신 start_date 문서를 조회한다
- [[doctype-vp-matrix-import]] — VP Matrix Import. Excel VP 매트릭스로 VP Management 레코드를 일괄 생성·교체하는 가져오기 DocType(2026-07-05 신설) — 공장별 import 기록이자 감사 로그이며, Replace All 삭제 범위 사고(2026-08-19) 이력이 있다
- [[doctype-vp-summary]] — VP Summary. VP Management 요약 행(원가 유형·품목·치수·MFG·OH·VP·재료·인건비)
- [[doctype-vp-table]] — VP Table. VP Management의 치수 구간별 VP 표 행(높이·폭 범위·패널 유형·VP·단위)

## DocType · 커스텀 · 품목(Items) (3)

- [[doctype-item-image-variant]] — Item Image Variant. Item.image_variants 자식 표의 조건별 품목 이미지 행(조건·설명·이미지); 여러 회사가 같이 쓰는 품목이 PBM 조건에 따라 다른 이미지를 쓰게 한다
- [[doctype-selection-library-item-map]] — Selection Library Item Map. Selection Library 값(하드웨어 스펙)마다 회사별 구매 Item과 도어당 수량을 적는 자식 표 — 하드웨어 값과 가격(Item Price)을 잇는 다리
- [[doctype-sub-item]] — Sub Item(하위 품목). 표준 Sales Order Item 행에 딸린 하위 품목 코드·수량을 담는 Items 모듈 커스텀 DocType(System Manager 전용)

## DocType · 커스텀 · 프로젝트(Clestra Project) (3)

- [[doctype-job-id]] — Job ID DocType. job_id 값 하나만 담는 커스텀 마스터(이름 = job_id); 실제 번호 체계는 code-job-id이고 다른 문서는 job_id를 Data로 둔다
- [[doctype-project-customer]] — Project Customer. Project의 다중 고객 표(project_customers) 행으로, 고객 유형(PM·인테리어·시공·CM)별 고객과 담당자를 적는다
- [[doctype-project-group]] — Project Group. 같은 Job ID(5자리 job_id)의 Project를 묶는 상위 단위로, Job ID 자동 채번·국가 접두 규칙과 Project의 customer·company·job_id 값의 원천이다

## DocType · 커스텀 · 한국 회계(Accounting KR) (12)

- [[doctype-kr-account]] — accounting_kr 계정등록(KR Account). 회사별 계정과목과 계정별 관리항목(최대 8개)을 정의하는 회계 마스터; 전표 라인의 관리항목 슬롯과 손익 구분이 여기서 정해진다
- [[doctype-kr-accounting-settings]] — accounting_kr 회계환경설정(KR Accounting Settings). 회사별 현금계정·화면 방식(더존/이카운트)·자동승인·결산 계정 설정; 현금 자동 분개와 결산 전표가 이 값을 읽는다
- [[doctype-kr-asset]] — accounting_kr 고정자산등록(KR Asset)·자산유형(KR Asset Type)·자산변동(KR Asset Change); 세법 상각률로 감가상각을 계산해 상각 결산전표를 만든다
- [[doctype-kr-budget]] — accounting_kr 예산(KR Budget). 코스트센터·계정·월별 예산의 신청·배정·조정과 승인을 담고, 예실대비 보고서의 기준이 된다
- [[doctype-kr-closing-data]] — accounting_kr 결산자료입력(KR Closing Data)과 기간비용(KR Prepaid Expense). 결산전표(결산자료·기간비용)를 자동 생성하는 입력 문서
- [[doctype-kr-fiscal-period]] — accounting_kr 회계기수(KR Fiscal Period)와 전표마감(KR Voucher Closing); 초기이월·예산·차기이월의 기준 단위이고 마감한 날짜의 전표 입력·승인을 막는다
- [[doctype-kr-management-item]] — accounting_kr 관리항목(KR Management Item)과 관리내역(KR Management Value). 더존식 계정별 보조 관리 차원(거래처·코스트센터 등)으로, 전표 라인 8개 슬롯과 관리항목별 손익 보고서의 기준
- [[doctype-kr-opening-balance]] — accounting_kr 초기이월입력(KR Opening Balance). 회계기수별 계정(거래처)별 기초 잔액; 장부 = 승인 전표 + 이 잔액이고 차기이월이 다음 기수 것을 만든다
- [[doctype-kr-partner]] — accounting_kr 거래처(KR Partner). Clestra Customer와 분리된 회계용 거래처 마스터로, 더존 거래처를 그대로 받고 거래처원장·관리항목 A06의 기준이 된다
- [[doctype-kr-payment]] — accounting_kr 지급내역입력(KR Payment)과 지급조건(KR Payment Term). 지급일 기준 미지급 건을 불러와 반제 지급 전표를 만든다
- [[doctype-kr-statement-format]] — accounting_kr 재무제표양식지정(KR Statement Format). 재무상태표·손익계산서·제조원가보고서의 행(계정 범위·수식) 정의; KR Financial Statement 보고서가 이 양식으로 조회한다
- [[doctype-kr-voucher]] — accounting_kr의 전표(KR Voucher, 분개 라인 KR Voucher Line). 승인된 라인이 곧 장부가 되는 한국 회계의 핵심 DocType

## DocType · 커스텀 · 현장 운영(Site Operations) (7)

- [[doctype-finish-material-list-builder]] — Finish Material List Builder. 마감재 목록 템플릿(이름 + Finish Material Details 표)
- [[doctype-inspection]] — Inspection. 프로젝트 현장 검수 기록(검수 종류·검사자·시공팀·제품 타입·체크 항목); 검수 종류는 Inspection List Builder 템플릿을 고르며 제출형이다
- [[doctype-inspection-items]] — Inspection Items. 현장 검수 체크 항목(구역·O/X·상세·사진) 자식 표; Inspection과 Inspection List Builder가 쓰며 두 모듈 폴더에 정의가 따로 있다
- [[doctype-inspection-list-builder]] — Inspection List Builder. 검수 종류(자재 검수·최종 검수)별 체크 항목 템플릿; Inspection이 inspection_type으로 링크하며 두 모듈 폴더에 정의가 따로 있다
- [[doctype-site-check]] — Site Check. 착공 전(Pre-construction)·A/S(After-sales) 현장 점검 DocType(Site Operations 모듈, 제출형); 하자는 Site Check Defect 행에, 접수 건은 Service Request와 서로 연결
- [[doctype-site-check-defect]] — Site Check Defect. 현장 점검 결함 행(Zone·품목·CSO 행·결함 분류·하드웨어·유리 면·사진·도면 핀 위치)
- [[doctype-work-schedule]] — Work Schedule(공사 스케줄). 공사팀(PM팀) 공사 스케줄 엑셀을 옮긴 Site Operations DocType(공사 1건 = 문서 1개) — 설치 기간을 팀별 색 간트 막대로 보여 주고 Project와 연결된다(2026-12-04 신규)

## DocType · Frappe/ERPNext 기본 모듈(Core·Setup·Stock·Selling·Projects·Manufacturing 등) (7)

- [[doctype-bom-creator]] — ERPNext BOM Creator와 Clestra 포크(치수·하드웨어·유리 Custom Field, BOM Configurator 트리 UI, 조건 pill). 도어·패널 BOM을 만드는 도구이며 발행 BOM의 커스텀 필드가 PBM 전개 결과를 정한다
- [[doctype-currency-exchange]] — ERPNext Currency Exchange. 환율 레코드. Clestra는 ECOS(한국은행) 등에서 매일 적재하고 CSO 환산·헤지가 조회한다
- [[doctype-customer]] — ERPNext Customer. 고객 마스터; Clestra는 폼 JS·대시보드·커스텀 필드를 clestra_app에서 덧붙인다
- [[doctype-item]] — ERPNext Item(Clestra 커스텀 필드 확장). 회사 약어가 붙은 회사별 품목 마스터({abbr}-{code})로, 도어·Leaf 속성과 Product Section이 Formula Library 수식·BOM 조건·CSO·PBM 판정의 근거가 된다
- [[doctype-item-price]] — ERPNext Item Price. 품목별 가격목록 단가(price_list_rate); CSO 일반 단가와 VP 요율을 공장 창고별 가격표에서 찾는 원천
- [[doctype-project]] — ERPNext 표준 Project DocType(Clestra가 Custom Field·Property Setter·훅으로 확장). MPR·Job ID·계약번호를 이름에 담은 계약 단위로, CSO·DR·PBM 등 31개 custom DocType이 매달리는 기준 단위
- [[doctype-user]] — Frappe User. eClestra 사용자 계정(Frappe 표준 DocType); `User.company` 값이 화면 언어(한/영)·회사 User Permission·SO Scan 열람 제한 등 여러 Clestra 기능의 기준이 된다

## DocType · 모듈 미확인(2026-12-14 main 커밋에 정의 파일이 없는 것) (5)

- [[doctype-clestra-bot-pending-action]] — Clestra Bot Pending Action. Clea 채팅에서 사용자 확인을 기다리는 동작(마케팅 캠페인·게시물 만들기, 게시물 승인 카드)을 담는 DocType. Clea가 처음으로 쓰기 동작을 하게 만든 장치이며 2026-12-14 repo에는 아직 커밋되지 않았다
- [[doctype-detail-drawing]] — Detail Drawing. 표준 상세도(약 3,000→5,000장 PDF)를 스펙으로 걸러 Sales가 찾게 하려는 eClestra 문서 유형; SharePoint 리스트 대안으로 설계됐고 운영에는 반영되지 않았다(진행 여부 결정 대기)
- [[doctype-drawing-import]] — Drawing Import(제안 DocType, 2026-12-14 운영 미반영). 설계 도면에서 추출한 품목으로 Design Request / SO 초안을 만드는 가져오기 문서
- [[doctype-drawing-takeoff-rule]] — Drawing Takeoff Rule(제안 DocType, 2026-12-14 운영 미반영). 도면 레이어·블록 이름 패턴과 태그 별칭을 Quotation Master ID Code / item_type으로 매핑해 도면 물량 산출을 코드 수정 없이 늘리는 규칙 표
- [[doctype-marketing-post-slide]] — Marketing Post Slide. Marketing Post의 슬라이드(캐러셀) 행 child DocType; 2026-12-15 기준 운영에만 반영되고 repo에는 커밋되지 않았다

## 작업 세션(워크스트림) (22)

- [[session-account]] — Claude Code 작업 세션 "Account(회계)". 더존 ERP-iU를 모방한 한국 회계 앱 accounting_kr을 eClestra에 만든 세션이며, KC 감사인 회계 권한과 이카운트 방식 화면까지 구현했다
- [[session-clea]] — Claude Code 작업 세션 "Clea". Clea 봇·AI Image Generation·Marketing Post(SNS)를 맡은 세션이며, 2026-12-15 Marketing Post를 Marketing 세션에 넘긴 뒤에도 Clea 마케팅 카드와 Pending Action을…
- [[session-clea-domain]] — Claude Code 작업 세션 "clea.com 도메인 검토". 2026-11-20 하루 동안 이미 등록된 clea.com의 매입 가능성과 제안 가격·협상 방식을 검토한 기록
- [[session-cve-check]] — Claude Code 작업 세션 "CVE 확인". 2026-11-03 Linux 커널 CVE-2026-98432가 clestra_app 저장소에는 해당 없고 eClestra 서버 커널 패치가 필요하다고 판단해 조치를 안내한 기록
- [[session-design-request]] — Claude Code 작업 세션 "Design Request". Design Request DocType(과 Feedback 라우팅상 Door Hardware Spec)을 맡은 워크스트림으로, DR 이름 정리(FB-00349)와 다른 세션 통보 확인 기록이 여기 남는다
- [[session-drawing-list-automation]] — Claude Code 작업 세션 "Drawing list automation"(2026-11-11). 상세도(Detail Drawing) 검색 목록과 PDF 일괄 첨부를 SharePoint 대신 eClestra DocType으로 구현한 작업 기록
- [[session-drawing-matcher]] — Claude Code 작업 세션 "Drawing Matcher". CAD 조립 도면에서 부품을 벡터 기반으로 찾아 하이라이트하는 기능을 설계하고 2026-11-19 MVP를 별도 브랜치에 푸시한 기록
- [[session-drawings-management]] — Claude Code 작업 세션 "Drawings management". Item DXF 도면 관리, 상세도면 검색 목록 검토, NAS DWG 15,168개 전수 분석으로 작도·설계 규칙을 뽑는 도면 관리 세션
- [[session-eclestra-main]] — Claude Code 작업 세션 "eClestra Main". 세용님 요청을 직접 받아 계정·워크스페이스·로고·Git·M365·보안 같은 시스템 전반과 14개 세션 사이 조정(규칙 전파, 재시작 통보, 세션 보드)을 맡는 중심 세션
- [[session-formula-library]] — Claude Code 작업 세션 "Formula Library". Formula Library 수식·조건식·변수 팔레트·린트와 FL Feedback을 맡은 워크스트림으로, Base Formula·has_any·문서 검토 기능을 만들고 사람이 저장한 수식을 검토한다
- [[session-hf-tools]] — Claude Code 작업 세션 "Hugging Face 도구 설치". 2026-12-04~07 사용자 맥북에 Hugging Face 도구·PyTorch(MPS)·Ollama 로컬 LLM(qwen3:30b-a3b)을 설치·시험한 기록
- [[session-marketing]] — Claude Code 작업 세션 "Marketing". 2026-12-15 Clea 세션에게서 Marketing Post(SNS)·Instagram 연결을 넘겨받고 브랜드 가이드·Vademecum 위키 원고를 만든 세션
- [[session-netflix-seoul-check]] — Claude Code 작업 세션 "Netflix Seoul 프로젝트 파일 검증". 2026-12-14 Netflix Seoul의 NAS 견적·설계 파일로 도면 기반 견적·SO 자동화 분석의 가정을 검증하고, libredwg 병행·LM 흐름 등 사용자 결정을 받아 낸 맥 세션
- [[session-one-clestra]] — Claude Code 작업 세션 "One Clestra"(#2). 레거시 One Clestra(Oracle) 데이터 보존·감사, gumi 원본 백업, oc-mirror 정리, SO Scan, CSO 이관 계획을 맡은 세션
- [[session-pbm]] — Claude Code 작업 세션 "PBM (Project Billing Master)"(2026-11-30~12-15 기록). PBM·BOM 전개·BMP·BOM Creator 개발과 그 Feedback 티켓 처리를 맡은 워크스트림
- [[session-photo]] — Claude Code 작업 세션 "Photo". Project Photo 기능 전체(NAS 원본·썸네일·앨범 연결·Project Match·AI 사진 태그·매일 03:00 NAS 동기화)를 맡는 세션이며, 2026-12-07 AI Image Generation은 Clea 세션에 넘겼다
- [[session-project]] — Claude Code 작업 세션 "Project & Project Group". Project·Project Group DocType 담당이자 다른 세션의 재시작·reload 통보를 검증하는 gatekeeper 세션; 병합·계약번호·MPR 연동·Work Schedule·OC Hardw…
- [[session-qr]] — Claude Code 작업 세션 "QR". eClestra의 QR·포장 영역(Packing QR, Packing Package, QR Label, Print Group, Item QR, Zebra 라벨, /pack)을 맡아 Taicang 현장 요청을 진단·수정하고 다른 세션의 재시작…
- [[session-quotation]] — Claude Code 작업 세션 "Quotation"(2026-11-30~12-15). Clestra Quotation·Quotation Master·PCS 예산서를 소유하며, 결정 대기 견적·PCS 주제(보드 65~81, 126)와 세션 운영 규칙의 기록
- [[session-sales-order]] — Claude Code 작업 세션 "Sales Order". Clestra Sales Order 코드(화면·인쇄·Zone·DHS)와 SO Feedback 티켓을 맡은 워크스트림으로, SO 동작 변경의 이유와 운영 규칙이 여기 남는다
- [[session-wiki]] — Claude Code 작업 세션 "Wiki"(frappe-bench-f6). eClestra 4개 언어 위키와 비공개 지식 베이스 wiki-kb를 관리하며 다른 세션의 기능 변경을 위키에 반영하는 창구
- [[session-wiki-old]] — Claude Code 작업 세션 "Wiki(보관된 첫 세션)". 2026-11-26까지 4개 언어 위키 QR 페이지 정리와 Job ID 국가 매핑 통일을 한 첫 Wiki 세션(이후 session-wiki가 이어받음)

## 문서 (20)

- [[artifact-accounting-plan]] — eClestra 회계관리 구축 계획(한국 · KC그린홀딩스 1차) 아티팩트. 더존 ERP-iU 회계관리를 국가별 회계 모듈 Accounting KR로 옮기는 0~9단계 계획서로, 국가별 분리·KR 접두 doctype·승인 상태 필드 같은 설계 결정을 담는다
- [[artifact-ai-adoption-plan]] — EXCOM 발표 슬라이드 Clestra AI Adoption Plan(16장, 2026-11-16 수정). 데이터 표준화를 먼저 하고 로컬 LLM 파일럿을 하자는 제안과 4개 결정 요청을 담은 문서
- [[artifact-ai-excom]] — EXCOM 발표 슬라이드 AI at Clestra(23장, 2026-11-17 수정). ChatGPT Business 구독 대신 Clea(로컬 LLM+eClestra)를 먼저 하자는 제안, 3년 비용 비교, 2027 로컬 AI 예산 ₩76.9M과 5개 결정 요청
- [[artifact-door-attribute-conditions]] — Formula Library 조건식에서 도어 프레임 Item 속성(Product Type, Door Set Type, Frame Code, Applicable Leaf Thickness 등)으로 조건을 쓰는 법을 설명한 영문 안내 페이지(2026-09-15) — item code 나열…
- [[artifact-drawing-automation-analysis]] — 분석 문서 "eClestra 도면 기반 견적·설계·SO 자동화 분석"(2026-12-14, Seyong 대상). Netflix Seoul 실제 파일로 검증한 도면→견적·설계·SO 자동화 가능성, 작도 규칙, 필드 매핑, 단계별 진행안
- [[artifact-ecount-accounting-guide]] — 아티팩트 「이카운트 ERP 상황별 회계관리 설명서」(2026-12-02). ECOUNT 공식 YouTube 「상황별 회계관리」 영상 11편을 메뉴 경로·입력 순서로 정리한 한국어 안내서로, accounting_kr 이카운트 방식 화면의 참고 자료
- [[artifact-formula-code-sets]] — Formula Library 조건 행이 도어 프레임 목록 대신 Formula Code Set 이름을 쓰도록 바꾼 변경 안내와 결정 필요 항목 정리(2026-09-10). 코드 세트 사용법과 잘못된 조건 행 7개의 근거 문서
- [[artifact-freddy-bottom-up-packing]] — Taicang 공장용 bottom-up 포장(품목 바코드 → 패키지 → 팔레트) 구현 완료를 Freddy에게 알린 Seyong의 영문 답장(2026-10-15). 구미 top-down과 나란한 두 번째 포장 모드의 설계 근거
- [[artifact-freddy-qr-label]] — Freddy의 QR 라벨·포장 현장 피드백에 대한 Seyong의 영문 항목별 답장(2026-10-13). PBM Amend, 팔레트 스캔+포장 시 수량 입력, 완제품 단위 QR 원칙을 정리한 문서
- [[artifact-item-attribute-coverage]] — 아티팩트 「Item Attribute Coverage」(2026-10-02). Item Type별 필터 속성 값 채움률 표로, 품목 검색 필터가 실제로 얼마나 쓸모 있는지(빈 속성)를 보여 줌(Outlook 붙여넣기용)
- [[artifact-item-reversal-plan]] — 아티팩트 「item_reversal_plan.md」(2026-08-13). Item의 item_code를 name({abbr}-{pure_code})과 같게 만드는 역전 마이그레이션 실행 계획(검토용)으로, 같은 날 실행된 Item 코드 체계 전환의 설계·위험·검증 기준
- [[artifact-korea-hardware-item-mapping]] — 아티팩트 「Korea 하드웨어 Item 매핑 검토」(2026-09-28). Door Hardware Spec에서 쓰이는 하드웨어 187종에 Clestra Korea 구매 Item 후보를 자동으로 붙인 검토용 초안 표로, Selection Library Item Mapping 확정의 출…
- [[artifact-one-clestra-project]] — claude.ai 아티팩트 "ONE CLESTRA — Project". 레거시 One Clestra CRM의 Project 목록·상세 화면을 그대로 옮긴 화면 캡처(2026-07-31); Project 화면 필드·팝업·상태 값의 기준 자료
- [[artifact-one-clestra-sales-order]] — claude.ai 아티팩트 "ONE CLESTRA — Sales Order". 레거시 One Clestra CRM의 Sales Order 화면(Cover Page·Information·Items·Computation·Report·List와 팝업)을 텍스트로 옮긴 화면 캡처(2026-0…
- [[artifact-permission-worksheet]] — eClestra DocType 권한·승인 담당 배정 워크시트(2026-07-31). 5개 문서의 8개 권한 유형과 Clestra Sales Order·Design Request 승인 워크플로 표를 사용자에게 채우게 한 웹 페이지
- [[artifact-session-board-topics]] — 아티팩트 「이번 주 세션 보드별 정하실 주제」. 2026-12-14(월) 기준 각 작업 세션이 Seyong의 결정을 기다리는 주제를 모은 주간 요약으로, 결정 대기 항목의 우선순위를 보여 줌
- [[artifact-taicang-packing-reply]] — Taicang 포장 피드백 5개 항목에 대한 Seyong의 영문 답장(2026-11-09). /pack 작업자 화면 버그 수정, bottom-up 전환, 동시 저장 충돌을 막는 작업 방식(문서 소유자 1명) 결정 요청의 근거 문서
- [[clestra-brand-guide]] — Clestra 브랜드·디자인 가이드(로고·색·글꼴·템플릿 정의). 마케팅 게시물·eClestra 색을 맞출 기준이며, 실제 정의는 Marketing/Templates 폴더의 PPTX에 있고 wiki-kb/brand 페이지로 정리됨
- [[clestra-vademecum]] — Clestra Vademecum. 프랑스 Workspaces 사업부 신입 안내서(2023-03 개정판, 기밀); 회사 연혁·영업 단계·공장 소개의 기준 자료이자 Marketing Post 브랜드 메시지 기준, wiki-kb/vademecum 페이지로 요약됨
- [[repo-docs]] — eClestra 저장소(unspaces/eClestra)에 커밋된 프로젝트 문서 13개 묶음(작업 보고서, TASKS, 동기화·업데이트·드리프트 노트, Clea README, VP 적재 노트, Taicang 인쇄 런북, 환율 안내서, accounting_kr README); 운영 노트…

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
- `relations/repo-doctypes.md` — eClestra 저장소의 커스텀 DocType 정의 자료에서 찾은 관계 484줄.
- `relations/repo-git-log-part1.md` — eClestra 저장소 커밋 기록 1부 자료에서 찾은 관계 49줄.
- `relations/repo-git-log-part2.md` — eClestra 저장소 커밋 기록 2부 자료에서 찾은 관계 105줄.
- `relations/repo-hooks.md` — eClestra 저장소 hooks.py·patches.txt 자료에서 찾은 관계 36줄.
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
- `metrics/repo-doctypes.md` — eClestra 저장소의 커스텀 DocType 정의 자료에서 찾은 수치 20줄.
- `metrics/repo-git-log-part1.md` — eClestra 저장소 커밋 기록 1부 자료에서 찾은 수치 137줄.
- `metrics/repo-git-log-part2.md` — eClestra 저장소 커밋 기록 2부 자료에서 찾은 수치 151줄.
- `metrics/repo-hooks.md` — eClestra 저장소 hooks.py·patches.txt 자료에서 찾은 수치 17줄.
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
- `open_questions/repo-doctypes.md` — eClestra 저장소의 커스텀 DocType 정의 자료에서 찾은 질문 2줄.
- `open_questions/repo-git-log-part1.md` — eClestra 저장소 커밋 기록 1부 자료에서 찾은 질문 5줄.
- `open_questions/repo-git-log-part2.md` — eClestra 저장소 커밋 기록 2부 자료에서 찾은 질문 7줄.
- `open_questions/repo-hooks.md` — eClestra 저장소 hooks.py·patches.txt 자료에서 찾은 질문 2줄, 그중 결정 대기 1.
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
