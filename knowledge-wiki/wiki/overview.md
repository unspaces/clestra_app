# 회사·eClestra 개요

> **요약** Clestra는 아시아 여러 법인과 구미·태창(Taicang)·푸네(Pune) 공장에서 시스템 파티션과 도어를 설계·생산·시공하는 회사이고, eClestra는 그 업무를 한곳에 모은 Frappe/ERPNext 기반 사내 ERP(`eclestra.com`)이다.
> 먼저 알아 둘 것: ① 모든 거래 문서는 **Project(= MPR + Job ID + Contract No)**에 매달린다 ([코드·ID 체계](#codes)). ② 시스템 변경은 **세용님이 결정·승인**하고, 영역별 Claude 세션이 구현한다 ([멀티 세션 운영 규칙](#session-protocol)). ③ 이 Knowledge Wiki는 규칙·결정·미결을 모은 관리용 위키이고, 사용 방법은 기존 [eClestra 위키](#wiki-existing)에 있다.

## Clestra는 7개 법인과 3개 공장으로 움직인다

eClestra의 Company와 MPR 코드 기준으로 정리한다(2026-12-14 기준). MPR 2번째 글자가 공장·국가를 뜻한다. 상세 규칙은 [코드·ID 체계](#codes).

| 회사(eClestra Company) | 국가 | 역할·특징 | MPR / 생산 디비전 |
|---|---|---|---|
| Clestra Korea | 한국 | 한국 영업·설계(디자인팀)·PM. 구미 공장(Gumi Factory) 운영. Item 접두어 `KR-` | `1K0`(KOREA), `7K0`(Dealer) / CHROK |
| Gumi Factory (구미 공장) | 한국 | 생산·포장(Top-down 방식). VP Management의 factory `Gumi` | MPR 글자 `K` |
| Clestra China / Taicang Factory (태창) | 중국 | 중국 영업과 태창 공장. 포장은 Bottom-up 방식, Item 접두어 `TC-` | `1V1`~`1V7` / CHTC |
| Clestra Hong Kong | 홍콩 | 홍콩 영업 | `1W0` / CHHK |
| Clestra Singapore | 싱가포르 | 싱가포르 영업 | `1G0` / CHHK |
| Clestra K.K. | 일본 | 일본 영업. 수령 측 사용자 그룹 **CHKK** | `1J0` / CHKK |
| Clestra India / Pune Factory | 인도 | 인도 영업과 푸네 공장. Item 접두어 `IN-` | `1P0` / CHINDIA |
| Clestra Illkirch 또는 Clestra Paris | 프랑스 | CH-FRANCE CIC. 어느 Company로 둘지 미결 ([미결 사항](#open-issues)) | `1F0` / CIC FRANCE |
| KC그린홀딩스 (KC Green Holdings) | 한국 | **모회사**. 감사인 2명이 역할 KC Auditor로 eClestra를 열람. 회계관리(Accounting KR) 1차 적용 대상 | — |

- **레거시 One Clestra의 7개 회사**: China, Korea, Singapore, HK, Japan(K.K.), Taicang, India. One Clestra는 2020~2026-06에 쓴 Oracle 기반 CRM/ERP이고 화면 표기 회사명은 "Clestra Hauserman" 계열이었다 ([One Clestra](#one-clestra)).
- **Job ID 국가 prefix**: 0 Korea, 1 China, 2 Hong Kong, 3 Japan, 5 India, 6 Singapore(7 France, 8 USA는 코드에만 남음). Clestra Crissier/UK는 Job ID 대상에서 제외됐다 ([코드·ID 체계](#codes)).
- **Clestra Asia Division**: 위 아시아 법인을 묶는 조직 단위. eClestra 개발·IT 담당은 이 디비전 소속이다.
- **사용 규모**(2026-09-29까지 30/90일, AI 보고서 기준): 활성 사용자 51명(7개 법인·공장), 그중 1/3(17명)이 중국. 전체 편집의 51%가 Sales Order, 오더당 평균 40라인, 과거 오더 21,000건 검색 가능 ([Clea·AI](#clea-ai)).

### 제품은 시스템 파티션·도어·부속이다

| 구분 | 대표 값 | 페이지 |
|---|---|---|
| 제품 라인(`product_type`, 26종) | Mplus (P94+), M1 (P94), ALTO, Align (P95), pleinAir (P81), P85A, BTJ6, Operable Wall, Wall Cladding, P89L (Clean Room) 등 | [Item](#item) |
| 블록 세대(도면) | `[M+]` 2021~ 벽 83mm, `[M1]` 2016~2019 89mm, `[P81]` 2014~2016 | [도면 작도 규칙](#drawings) |
| 판넬·프로파일 | KDV(복층 유리), KLS·KLP(프로파일), PC(Power Column), KAB·KABDV(벽 끝 마감), KT1(T 접합재), ABM·ABL | [용어집](#glossary) |
| 도어 | 프레임 C26·C32·C42·P1B(Single/Pair), 문짝 FGD·AL·ASD(스틸), 두께 40T~70T | [Item 속성](#item-attributes) |
| 하드웨어 | Mortise, Handle, Key Cylinder, Door Closer, Auto Drop Seal 등 → Door Hardware Spec(DHS) | [Sales Order](#sales-order) |

## eClestra는 Frappe/ERPNext 위에 커스텀 앱 두 개를 얹은 ERP다

| 항목 | 내용 |
|---|---|
| 주소 | `eclestra.com` (데스크 `eclestra.com/app`) |
| 기반 | Frappe / ERPNext v15 + HRMS. 세부 버전은 출처마다 표기가 다름(15.33·15.29 / 15.110 — 확인 필요) |
| 커스텀 앱 | `clestra_app`(주 앱), `accounting_kr`(국가별 회계, Account 세션 소유) |
| 서버 | AWS(로드밸런서 뒤, 서울 리전 추정). 사이트 이름 `eclestra`, `developer_mode=1` ([서버·배포 운영](#server-ops)) |
| 실행 구조 | gunicorn `--preload`(코드 반영에 HUP 필요), RQ 워커(작업마다 fork), 스케줄러 |
| 언어 | 데스크 라벨은 `clestra.t(en, ko)`로 Clestra Korea 사용자만 한글. 위키·What's New는 EN·KR·CN·JP 4개 언어 |
| 외부 연결 | Synology NAS(사진·SO 스캔·디자인팀 자료), SES 메일(발신 계정 Clea), 한국은행 ECOS·APILayer 환율, Instagram, Claude API, Gemini |
| 디자인 | 2026-11-30 블루그레이 테마 v2, 2026-12-09 FreshMint 로고·파비콘 |

### 모듈과 주요 DocType

GitHub `unspaces/clestra_app` `main`(코드 기준 `9d1ae84`, 2026-05-15) 기준 모듈 8개에 커스텀 DocType JSON 103개가 있다(같은 이름 폴더 중복 5쌍 포함, 고유 98개). live 서버에는 repo에 없는 모듈·DocType이 더 있다 ([전체 데이터 모델](#data-model)).

| 모듈 | 주요 DocType | 비고 |
|---|---|---|
| Clestra Selling | Clestra Sales Order, Sales Order Finished Items, Sales Order Zone, Design Request, Door Hardware Spec, Clestra Quotation, Quotation Master | 영업·설계 문서 |
| Clestra Manufacturing | Project Billing Master(+Item/Sub Item), Selection Library, MPR Code, VP Management, QR Item Lookup, Project Packing List | 생산·QR·포장 |
| Clestra App | Product Color, Formula Library, Print Group, Project References, Zone, QBOM Creator, VP Rate | 속성 마스터 |
| Clestra Project | Job ID, Project Group | 프로젝트 계층 |
| Clestra Buying | Glass Blind Purchase Order, Estimate Glass Costing | 유리·블라인드 발주 |
| Clestra CRM | Opportunities | 영업 기회 |
| Site Operations | Site Check, Inspection | 현장 점검 |
| Items | Sub Item | |
| (live 전용) One Clestra | One Clestra SO, SO Scan, One Clestra Signature | 레거시 이관 |
| (live 전용) Clestra Quotation | PCS, PCS Cost Code | 2026-11-30 신설 |
| (live 전용) Clestra Bot | Clestra Bot Conversation/Message/Tool Call/Settings/Pending Action | Clea 채팅 |
| (live 전용) Accounting KR | `KR ` 접두 DocType 26개, 리포트 19개 | [회계](#accounting) |
| (live 전용) 운영 | Feedback, Session Topic, Whats New, M365 Account Request, Marketing Post 등 | [세션 운영](#session-protocol) |

### 업무 영역별 진입점

| 업무 영역 | 핵심 문서 | 페이지 |
|---|---|---|
| 영업·견적 | Opportunities → Clestra Quotation(Quotation Master) → PCS | [견적·PCS](#quotation) |
| 프로젝트 등록 | Project Group(Job ID) → Project | [Project](#project) |
| 설계 | Design Request, 설계 도면(NAS), 선제작요청서·유리발주서 | [Design Request](#design-request), [도면 작도 규칙](#drawings) |
| 수주 | Clestra Sales Order(+DHS, Zone) | [Sales Order](#sales-order) |
| 생산 | Billing Master Preview → Project Billing Master → BOM 전개(Formula Library) | [PBM](#pbm), [Formula Library](#formula-library) |
| 포장·출하 | Item QR, Packing QR(PPL), Packing Package, Pallet, Zebra 라벨, `/pack` | [포장·QR](#packing-qr) |
| 마스터 | Item(회사별), Selection Library, Product Color, Product Thickness | [Item](#item), [Item 속성](#item-attributes) |
| 회계 | Accounting KR(국가별 전표·장부) | [회계](#accounting) |
| 사진·마케팅 | Project Photo(NAS 연동), Marketing Post(Instagram) | [프로젝트 사진](#project-photo), [마케팅](#marketing) |
| 레거시 | One Clestra SO, SO Scan, OC Hardware Spec | [One Clestra](#one-clestra) |

전체 순서는 [전체 업무 흐름](#flow)에 단계별로 있다.

## 세용님이 결정하고, 영역별 세션이 구현한다

### 사람과 역할

| 누구 | 맡는 일 |
|---|---|
| 세용님 (Seyong EOM, Clestra Asia Division IT) | eClestra 개발·운영 책임자이자 사실상 유일한 IT 담당. 기능 결정, 배포·커밋 승인, 권한 부여, sudo 작업, Session Board 검토. eClestra 계정은 Administrator |
| Clea | eClestra AI 비서(채팅 `/app/clea`)이자 시스템 계정. 로그인 불가(disabled). 2026-12-03부터 세션의 데이터 수정 기록자, 기본 발신 메일 계정 ([Clea·AI](#clea-ai)) |
| 영업 | Opportunity, 견적, 견적 표기 도면, Project 등록, Design Request 작성 |
| 디자인팀(설계팀) | 설계 도면(PL·EL·DE·S-), 선제작요청서·유리발주서. CSO 워크플로의 Submit 기본 역할은 Design User ([Design Request](#design-request)) |
| Sales Order Approver | CSO 승인(Approve). Reject·Cancel 기본 역할은 Design Manager ([Sales Order](#sales-order)) |
| PM | PCS Agreed·Final 단계, 현장 일정(Work Schedule) |
| 공장(구미·태창) | PBM, 생산, 포장. 태창 현장 피드백은 IT가 Teams로 받아 전달 |
| CHKK | 일본 수령 측 사용자 10명. `/pack`은 보기 전용 |
| KC Auditor | 모회사 감사인 역할. 297개 DocType 읽기, 회계관리는 읽기+수정 ([권한](#permissions)) |
| Ocineo | Microsoft 365 테넌트를 관리하는 외부 업체. M365 계정 신청 메일 수신처 |

### Claude 세션이 영역을 나눠 맡는다

한 서버 bench 위에서 Claude Code 세션 약 14개가 동시에 일한다. 세션 이름이 곧 개발 영역이고, Session Board도 세션별로 나뉜다. 재시작·커밋 규칙은 [멀티 세션 운영 규칙](#session-protocol)에 있다.

| 세션 | 소유 영역 |
|---|---|
| eClestra Main | 공통 파일(hooks.py, workspace JSON), Feedback, Session Board, M365, 로고, 권한, Clea 계정, Document Request |
| Sales Order | Clestra Sales Order, Pair Door, 선제작 시트 설계 |
| Quotation | Clestra Quotation, Quotation Master, PCS |
| Project & Project Group | Project 필드·생성, Project Group, Job ID, Work Schedule, Fabrication 매칭 |
| Design Request | Design Request |
| Drawings management | Item DXF, 상세도면 목록, 도면 전수 분석 |
| PBM (Project Billing Master) | PBM, BMP, BOM Creator override |
| Formula Library | Formula Library, Sales Order Formula |
| QR | Item QR, Packing QR, `/pack`, Zebra 인쇄 |
| Photo | Project Photo, NAS 연동, Project Match |
| Clea | Clea 봇, Marketing Post, Instagram, AI Image Generation |
| Account | `accounting_kr` 앱 전체 |
| One Clestra(#2 One Clestra) | 레거시 이관, SO Scan |
| Wiki (`frappe-bench-f6`) | eClestra 위키 페이지·스크린샷 |
| 기타 | eCount(역할 확인 필요), 클라우드 세션 3개, 세용님 MacBook의 원격 세션(예: Netflix Seoul 파일 검증) |

## 자료는 eClestra·NAS·GitHub·아티팩트에 나뉘어 있다

| 위치 | 무엇이 있나 | 주소·경로 |
|---|---|---|
| eClestra 데스크 | 모든 업무 문서, 워크스페이스 | `eclestra.com/app` |
| eClestra 위키 | 4개 언어 사용 설명서(로그인 필요) | `eclestra.com/wiki-kr/…`, `/wiki-en/`, `/wiki-cn/`, `/wiki-jp/` |
| Session Board | 세션별 미결 주제, 세용님 검토 화면 | `eclestra.com/app/private/seyong`, `/app/session-topic/<번호>` |
| Clea 채팅 | 질문·마케팅 요청·Excel 문서 요청 | `eclestra.com/app/clea` |
| 현장 화면 | 작업자 포장, QR 조회 | `/pack`, `/qr_item`, `/pkg`, `/pallet` |
| Synology NAS | 프로젝트 사진(공유 `photo`·`pictures`), SO 스캔 PDF, 디자인팀 자료(DWG 약 7.9만 개), 영업 견적 도면 | 공유 "Clestra Korea" 아래 `SO Scan/디자인팀 자료/…`, `Quotation/# Project (영업_견적)/…` |
| GitHub | 운영 서버의 앱 저장소는 `unspaces/eClestra`(2026-12-07부터 `main` 브랜치). `unspaces/clestra_app`은 2026-05-15에서 멈춘 옛 스냅샷이고 이 Knowledge Wiki 원본(`knowledge-wiki/`)이 있다 | PR 예: 상세도면 PR #1 |
| 서버 로컬 | Claude 세션 공용 메모리(운영 규칙 메모, 색인 `MEMORY.md`), 로컬 백업(`backup-local`) | [서버·배포 운영](#server-ops) |
| 원격 분석 서버 | GPU·분석용 서버. DWG 전수 분석 도구와 데이터 | [도면 자동화](#drawing-automation) |
| 레거시 | One Clestra Oracle(구미 Windows 서버, 접속 금지·보존), S3 콜드 아카이브(생성 대기) | [One Clestra](#one-clestra) |
| claude.ai 아티팩트 | 분석 문서·계획서·회신 초안 17개 | [출처·커버리지](#sources) |
| Teams / 메일 | 공장·해외 사용자 요청 접수, 회신(영문, 주어 "I") | — |

## 이 Knowledge Wiki와 eClestra 위키는 읽는 사람이 다르다

| 구분 | eClestra 위키 | 이 Knowledge Wiki |
|---|---|---|
| 독자 | eClestra 사용자(영업·설계·공장·감사인) | 세용님, Claude 세션, 관리자, 신규 담당자 |
| 내용 | 화면 사용법(버튼, 입력 순서, 스크린샷) | 규칙·계산·데이터 모델·결정 이유·미결 사항 |
| 언어 | KR 원본 + EN·CN·JP 번역 | 한국어(필드명·doctype명은 영어) |
| 위치 | eClestra 안(Frappe Wiki 앱) | 이 뷰어 |
| 갱신 | Wiki 세션이 기능 변경 때 | 2026-12-14 일괄 작성 |

- 사용자에게 "어떻게 하나요?"를 안내할 때는 eClestra 위키 route를 알려 준다. 목록은 [기존 eClestra 위키](#wiki-existing).
- 이 위키는 "왜 이렇게 됐나, 무엇이 남았나"를 찾을 때 쓴다. 결정은 [결정 로그](#decisions), 남은 일은 [미결 사항](#open-issues)이 모아 둔다.
- 읽는 순서: [전체 업무 흐름](#flow) → [코드·ID 체계](#codes) → 영역 페이지 → [용어집](#glossary).
- 표기 약속: "(확인 필요)"는 출처끼리 다르거나 직접 확인하지 못한 사실이다. 상태가 바뀔 수 있는 내용에는 "2026-12-14 기준"을 붙였다.
- 비밀 값(비밀번호·키·토큰·계정 ID)은 이 위키에 없다. 보안 관련 사항은 [보안 원칙](#security)만 본다.

## 이 위키는 어떻게 만들었나

1. 2026-12-14에 Claude 작업 세션 기록 22개(Wiki, Photo, eClestra Main, Account, Clea, Sales Order, Quotation, One Clestra, PBM, QR, Formula Library, Drawings management, Design Request, Project & Project Group, Netflix 검증 등)를 읽었다.
2. 사용자의 claude.ai 아티팩트 17개(도면 자동화 분석, 회계 구축 계획, AI 도입안, Formula Code Set 안내, 레거시 화면 사본 등)를 읽기 전용으로 열람했다.
3. GitHub `unspaces/clestra_app` `main`(2026-05-15 `9d1ae84` 기준 코드)를 데이터 모델 참고로 분석했다. live 서버 코드와 다를 수 있다.
4. 이 자료를 주제별 메모 8개로 정리한 뒤 페이지로 합쳤다. 같은 사실은 한 페이지에만 두고 링크로 잇는다.
5. 세션마다 읽지 못한 기간이 있다(예: 여러 세션의 11월 이전 원문). 범위와 공백은 [출처·커버리지](#sources)에 있다.

## 관련 페이지
- [전체 업무 흐름](#flow) · [용어집](#glossary) · [코드·ID 체계](#codes)
- [멀티 세션 운영 규칙](#session-protocol) · [서버·배포 운영](#server-ops) · [보안 원칙](#security)
- [기존 eClestra 위키](#wiki-existing) · [결정 로그](#decisions) · [미결 사항](#open-issues) · [출처·커버리지](#sources)

## 출처
- 세션 "eClestra Main" (2026-12-03 ~ 12-14), "Account" (12-03 ~ 12-14), "Clea" (12-11 ~ 12-14)
- 세션 "Sales Order" (2026-08-25 ~ 12-14), "Quotation" (11-30 ~ 12-14), "One Clestra" (08-21 ~ 12-14)
- 세션 "Project & Project Group" (2026-11-12 ~ 12-14), "PBM (Project Billing Master)" (11-30 ~ 12-14), "QR" (11-05 ~ 12-14), "Formula Library" (10-16 ~ 12-14)
- 세션 "Wiki" 2개 (2026-07-30 ~ 12-14), "Photo" (11-26 ~ 12-14), "Drawings management" (11-23 ~ 12-14), "Design Request" (11-27 ~ 12-14), "Netflix Seoul 프로젝트 파일 검증" (12-14)
- 아티팩트 "AI at Clestra — EXCOM" — https://claude.ai/artifact/HCnzNNVkhUXvEjGgc84exZ (2026-11-17)
- 아티팩트 "eClestra 회계관리 구축 계획 (한국 · KC그린홀딩스 1차)" — https://claude.ai/artifact/5vVGnShotXRvRogDoCcpj9 (2026-12-02)
- 아티팩트 "이번 주 세션 보드별 정하실 주제" — https://claude.ai/artifact/EfQY1qHnYkkKyPp1PYMMnd (2026-12-14)
- 아티팩트 "ONE CLESTRA — Project" — https://claude.ai/artifact/DqDfuJbuPYzTE3Ez2BoiQF (2026-07-31)
- GitHub `unspaces/clestra_app` `main` (마지막 코드 커밋 `9d1ae84`, 2026-05-15)
