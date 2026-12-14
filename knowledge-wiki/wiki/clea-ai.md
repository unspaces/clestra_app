# Clea·AI

> **요약** Clea는 eClestra 안의 AI 비서(채팅 `/app/clea`)이면서, 같은 이름의 **시스템 계정**이다. 시스템 계정은 세션이 스크립트로 데이터를 고칠 때의 기록자이고 기본 발신 메일 계정이기도 하다.
> 채팅 Clea는 **요청한 사용자의 권한으로만** 답하고, 쓰기 동작은 Pending Action 카드에서 사용자가 **Confirm**을 눌러야 실행된다.
> 회사 차원의 AI 전략은 2026-11 EXCOM용 덱 두 개(내용이 서로 다름)에 있다. 핵심은 "데이터 표준화 먼저 → Clea 파일럿 → 확대"다.

## Clea는 세 가지 역할을 한다

| 역할 | 무엇 | 담당 |
|---|---|---|
| AI 비서 | eClestra 채팅 페이지 `/app/clea`, 모듈 Clestra Bot(코드 `clestra_bot/`, `page/clea`) | Clea 세션 |
| 데이터 수정 기록자 | 세션이 스크립트·콘솔로 문서를 고칠 때 Administrator 대신 Clea 이름으로 기록(`as_clea()`) | 모든 세션 |
| 기본 발신 메일 | 기본 outgoing Email Account. 발신자 이름은 항상 "Clea" | eClestra Main |

- Clea 세션은 Marketing Post·Social Media Campaign·Instagram·AI Image Generation도 맡는다. 기능 설명은 [마케팅](#marketing).
- Clea 전용 eClestra 위키 페이지는 아직 없다([기존 eClestra 위키](#wiki-existing)).

## 데이터 모델

| DocType | 내용 |
|---|---|
| Clestra Bot Conversation | 대화 1건. Document Request 첨부파일(private)이 여기에 붙는다 |
| Clestra Bot Message | 메시지 |
| Clestra Bot Tool Call | 도구 호출 기록 |
| Clestra Bot Settings (Single) | 조회 허용 doctype 목록, Anthropic API 키(Password 필드) |
| Clestra Bot Pending Action | 쓰기 동작 확인 카드(12-11 신설) |

- 2026-12-04 기준 건수: Tool Call 150, Message 38, Conversation 11.

**Clestra Bot Pending Action 필드**

| 필드 | 값 |
|---|---|
| `conversation`, `message` | Link |
| `action` | Create Campaign / Create Post / Approve Post |
| `status` | Pending / Done / Cancelled / Failed |
| `summary`, `payload`(JSON) | 카드 문구와 실행 인자 |
| `result_doctype`, `result_name` | 결과 문서(Dynamic Link) |
| `error` | 실패 사유 |

- autoname은 hash, System Manager만 읽을 수 있다.

## 채팅 Clea는 사용자가 볼 수 있는 것만 답한다

- runner는 **요청한 사용자로 실행**된다. 도구는 `frappe.get_list` / `has_permission`을 쓰므로 그 사용자가 화면에서 볼 수 있는 범위 안에서만 답한다. 서버 셸 접근은 없다.
- Clestra Bot Settings의 허용 doctype 목록에 있는 것만 조회한다. 추가 이력: 12-08 OC SO·OC Hardware Spec, 12-11 Marketing Post·Social Media Campaign.
- 사용 조건은 역할 Clestra Bot User다(12-11 Division Manager (Marketing) Role Profile에 추가). 마케팅 동작은 Marketing Manager도 필요하고, 승인은 승인자만 할 수 있다.
- 답 아래에 근거 문서를 나열한다. 입력창 안내문:
  > "Answers come from the documents listed under each reply; check them before relying on a number. Clea can also prepare Instagram posts, campaigns and approvals: nothing runs until you press Confirm. To have documents created from an Excel file, attach it."
- 대화 기록을 모델에 넘길 때 카드 상태를 `[Card under this answer: <action>, <status> (<name>)]` 줄로 함께 넣는다(`runner._cards`). 같은 카드를 다시 만들지 않게 하기 위해서다.
- API 키는 Settings에서 `get_password`로만 읽고 출력하지 않는다([보안 원칙](#security)).

## 도구

| 도구 | 동작 | 비고 |
|---|---|---|
| `project_specs` | 프로젝트 사양(제품·색상·DHS·수량) 답변 | 규칙 아래, 12-08 Sales Order 세션과 합의 |
| `propose_campaign` | Social Media Campaign 생성 카드 | Pending Action만 생성 |
| `propose_post` | Marketing Post 생성 카드 | Announcement 유형은 사진 업로드가 필요해 폼에서만 |
| `propose_approval` | Marketing Post 승인 카드 | 예 "MKT-2026-0007 승인해 줘" |
| 첨부 → Document Request | Excel/CSV 첨부 시 모델 호출 없이 Feedback 생성 | 절차는 [멀티 세션 운영 규칙](#session-protocol) |

- 그 밖의 조회 도구 목록은 기록에 없다(확인 필요).

**`project_specs` 규칙** (커밋 `6f947b09`, `a4a75b82`)
- docstatus < 2인 SO만 쓰고, revision은 최고값만 쓴다.
- 같은 (job, contract, sub, serial)이면 CSO를 OC SO보다 우선한다.
- 색상은 `finished_items.color`(Panel/Door/Leaf 행). `TBC`는 미정이다.
- 제품은 `item_type` + `product_type`. `item_type`이 Option / Price Study / Sub Contract인 행은 뺀다.
- DHS는 `hw_spec_code` 기준으로 keeper/hinge 쌍으로 보여 준다.
- 수량은 indent 0 행의 `planned_qty`와 LM만 쓴다 — **"Never expose sub item planned_qty"**.
- Leaf는 `fg_reference_id`로 묶는다.

## 쓰기 동작은 Confirm 카드를 거친다

1. 사용자가 자연어로 요청한다. 예: "자연광과 집중을 주제로 Insight 게시물 만들어 줘".
2. Clea가 `propose_*` 도구를 부르면 **Pending Action과 카드만 생긴다.** 실제 문서는 만들지 않는다.
   - 카드 문구는 모델이 아니라 서버가 확인한 값으로 쓴다(할 일, 비용, 게시 시각).
3. 사용자가 **Confirm**을 누르면 `api.confirm_action` → `marketing.apply()`가 **요청자 권한으로** 실행된다. Cancel이면 Cancelled.
   - 본인 카드이고 Pending일 때만 실행된다.
   - 승인 카드는 준비한 뒤 게시물이 바뀌었으면(`modified` 비교) Failed가 된다.
4. 승인이 끝난 게시물은 게시 시각(기본 18:00 KST)에 Instagram에 올라간다([마케팅](#marketing)).

- 마케팅 요청 한 번의 채팅 비용은 $0.004~0.03이다.

## `as_clea()`: 세션의 데이터 수정은 Clea 이름으로

- 2026-12-03 세용님 요청: "문서 관리·편집 시 Clea 계정으로 처리해서 Administrator로 남지 않게".
- 스크립트·콘솔: `frappe.connect()` 직후 `from clestra_app.utils.clea import as_clea; as_clea()`.
- bench:
  ```bash
  bench --site eclestra execute clestra_app.utils.clea.run --kwargs '{"method": "<dotted.path>", "kwargs": {...}}'
  ```
- `utils/clea.py` 동작:
  ```python
  CLEA = "<Clea 시스템 계정>"
  def as_clea():
      # 콘솔·스크립트(웹 요청 아님)에서 Administrator일 때만 바꾼다
      if frappe.session.user == "Administrator" and not getattr(frappe.local, "request", None):
          frappe.set_user(CLEA)
  def run(method, kwargs=None, args=None):
      as_clea(); return frappe.get_attr(method)(*(args or []), **(kwargs or {}))
  ```
- 자동으로 Clea가 되는 곳: `feedback.apply()`, `session_topic.note()`, BMP 생성(`generate_preview`가 `set_user(CLEA)`), 위키 수정 스크립트.
- **예외(Administrator 그대로)**
  - 스키마 작업: migrate, `reload-doc`, `sync_menu`, DocType 생성.
  - Email Queue 삭제(Administrator만 가능).
  - SO Scan 조회: 코드가 Administrator만 예외로 두므로 Clea로 조회하면 0건이다(야간 동기화는 영향 없음). 필요하면 세용님 승인 후 코드에 Clea를 추가한다.
  - 야간 NAS 사진 동기화를 Clea로 기록할지는 미정.
- 메모리: `feedback_edit_as_clea.md`(Main), `feedback_write_as_clea.md`(Account).

**Clea 계정 설정**
- System User, 자동 역할과 KC Auditor를 뺀 68개 역할 + System Manager. System Manager만으로는 Item·Customer·BOM 권한이 부족해서 업무 역할을 전부 붙였다.
- **disabled 상태로 둔다.** 로그인과 비밀번호 재설정이 막혀 Clea 메일함을 통한 관리자 계정 탈취 경로가 없다. disabled여도 `frappe.set_user`는 동작한다.
- 역할 기반 Notification은 disabled 사용자를 건너뛴다.
- User 폼 저장은 `user_image`의 `/assets` 경로 때문에 실패한다. 그래서 Has Role 행을 직접 insert하고 `clear_cache(user)`를 했다.
- Clea에는 Company User Permission을 주지 않는다(SO Scan `_is_korea` 예외가 아님, [계정·권한](#permissions)).

## 기본 발신 메일 계정

- 기본 outgoing Email Account는 Clea이고 Amazon SES로 보낸다. 발신자 이름은 항상 "Clea"로 바뀐다.
- 첫 테스트 메일이 수신 측(Clestra)에서 격리된 적이 있다.
- M365 계정 신청 메일(2026-12-14): From Clea, CC·Reply-To 신청자, 서명은 "Best regards, Seyong EOM"으로 고정. 잠깐 만든 "Seyong EOM" Email Account는 세용님 요청으로 되돌리고 삭제했다. 신청 절차는 [계정·권한](#permissions).

## 모델과 실측 비용 (2026-12-11 기준)

| 용도 | 모델 | 비용 |
|---|---|---|
| Clea 채팅 | Claude Sonnet 5.5 (Claude API, $2/$10 per MTok) | 마케팅 요청 $0.004~0.03, 30답 평균 $0.13 |
| 게시물 글·사진 선택 | Claude Opus 5.5 (`claude-opus-5-5`, $4/$20 per MTok) | Project Showcase(후보 20장) 약 $0.07, Insight 약 $0.09, Infographic/Announcement 약 $0.04/$0.05(추정) |
| 공개 미확인 앨범(AI 편집 포함) | Opus + Gemini | 약 $0.12 |
| AI 이미지 | Google Gemini nano-banana-2.1 (2K) | $0.0504/장 |
| 기존 게시물 5건 재생성 | — | $0.38(12-11), 사진 선택 개선 후 $0.39 |
| 사진 AI 태그 시범 | Claude Haiku 5.5 (`claude-haiku-5-5`), json_schema 출력, effort medium, 예시 7장 prompt cache, 480×320 입력 | 전체 약 3만 장 약 $10(Batch 약 $5) — [프로젝트 사진](#project-photo) |

- 주 3회 게시 기준 마케팅 비용은 월 약 $1이다.
- 마케팅 기능은 Claude Code 세션 위임이 아니라 **Claude API**로 처리한다. 위임하면 매번 세용님 승인이 필요하고, 느리고, 세션이 켜져 있어야 하고, 비싸다(12-11 기각).

## AI 전략 덱 두 개는 내용이 다르다

2026-09 회장 요청으로 IT(세용님, Clestra Asia Division)가 EXCOM에 AI 도입안을 보고하기 위해 만든 덱이다. 둘 다 2026-11-16 생성.

| 항목 | "AI at Clestra — EXCOM" | "Clestra AI Adoption Plan" |
|---|---|---|
| 최종 버전 | 2026-11-17, 23장, 표지 "November 2026" | 2026-11-19, 16장, 표지 날짜 미기입 |
| 비서 이름 | Clea | 없음 |
| 예산 | 2027 로컬 AI ₩76.9M | 개발 PC ₩24M + 클라우드 파일럿 약 ₩1.6M |
| 구조 | 분기별 로드맵(Q4 2026~H2 2027) | Select → Standardize → Pilot(6–8주) → Expand |
| 직원용 상용 AI | 지금 전원 M365 Copilot Chat + 선택적으로 파워유저 15명 ChatGPT Business 6개월 | 견적·중국 대안을 갖고 다음 EXCOM에 |
| EXCOM 요청 | 5건 | 4건 |
| Defender 보안 운영 시작 | 10월 | 11월 |

- 어느 쪽이 최종 발표본인지, EXCOM 승인 결과는 기록에 없다(확인 필요).
- 핵심 메시지: "AI는 eClestra를 쉽게 쓰게 만드는 입구이고, 일이 eClestra에 들어오면 진짜 효율이 따라온다."

### Clea 구상 (EXCOM 덱)

- 채널: Teams + eClestra 내부 채팅 패널, 중국 포함 전 법인.
- 기능: Search(평이한 질문으로 eClestra 데이터 답변) / Generate(요약, 경영 분석 보고서, 이미지·짧은 영상) / Assist(품목 제안, 오류 검사, 레코드 수정 — 사용자 확인 후).
- 내장 규칙 4가지: 사용자가 이미 볼 수 있는 데이터만, 모든 답에 출처, 확인 없이는 저장 안 함, 중국 사용자에게도 eClestra 안에서 같은 서비스. 삭제 권한 없음, 모든 변경 로그.
- AI 역할 분담: 회사 데이터 = Clea, M365 업무 = Copilot, 일반 작업·에이전트 = 회사 승인 Claude/ChatGPT 비즈니스 플랜(학습 안 하는 플랜). 개인 계정에 회사 데이터 금지.
- 팀별 활용: 영업 CRM 봇(Customer, Project, Sales Order), PM 현장 정보 수정·알림, 설계 과거 도면 검색·반복 CAD 단계 로깅(설계자 PC에 RTX 5060, 설계자 동의·사전 고지 필요), 오더 입력 고객 PDF → 오더 라인 초안, 재무 Billing Master 요약, 경영 법인 간 분석, 전원 4개 언어 위키 how-to.

### 로드맵

| 시기 | eClestra 이관(표준화) | AI |
|---|---|---|
| Q4 2026 | 법인별 엑셀 양식·승인 단계 조사, 우선순위 | AI 사용 가이드라인, 전 직원 Copilot Chat |
| Q1 2027 | 첫 워크플로 이관 | 개발 PC 구축, AWS 8주 파일럿, Clea 소프트 런칭(10–20명) |
| Q2 2027 | 안정화, 2차 이관 | 파일럿 평가, 로컬 서버 결정 |
| H2 2027 | 범위 확대 | Clea 전 법인 확대, 영업 CRM 봇, CAD 반복작업 자동화 |

### 근거 수치 (운영 DB, 2026-09-29까지 30/90일)

- 활성 사용자 51명(7개 법인·공장), 그중 17명(1/3) 중국.
- 전체 편집의 51%가 Sales Order, 오더당 평균 40라인(고객 PDF에서 수기 입력).
- 과거 오더 21,000건 검색 가능(신·구 시스템), 데이터 확인용 PDF·리포트 내보내기 하루 65건.
- VP 예시: 2012년 원가 시트 1장(제품 5개, 수식 316개) → Clea가 읽고 Item·현재 단가 매칭(사용자 확인) → VP Management 문서 저장. VP Management에는 VP 문서 1,000건 이상, 시스템 267개, 자재 단가 610개, VP 값 4,987개가 있다.

### 파일럿 성공 기준

- 오더 라인(PDF) 추출 정확도 90%, 데이터 질문 정답률 85%, 주간 활성 사용자 15명 이상, 권한 위반 0.
- 측정용 과거 오더 105건(PDF + 실제 입력 라인).
- 실패하면 서버 예산은 집행하지 않는다(개발 PC는 개발·테스트용으로 유지).

### 2027 로컬 AI 예산 (EXCOM 덱, 단위 천 원)

| 항목 | 금액 | 시기 |
|---|---|---|
| 개발 PC 2× NVIDIA DGX Spark(128GB) | 24,000 | Q1 2027 |
| 파일럿 AWS 서울 GPU(g6e.xlarge, 업무시간만, 8주) | 1,883 | Q1 2027 |
| 로컬 AI 서버(2× RTX PRO 6000 Blackwell Max-Q 96GB, Threadripper PRO 256GB RAM, UPS, 12개월 전력) | 51,061 | Q2 2027 이후, 파일럿 성공 시만 |
| 합계 | 76,945 | |

- 100명 풀사용 기준으로 잡았다(올해 Windows Pro·Defender 라이선스 예상외 비용 재발 방지). 상용 AI 구독은 IT 예산에 별도.

### 3년 비용 비교 (80명, $20/석, $1 = ₩1,400)

| 경로 | 3년 비용 |
|---|---|
| ChatGPT Business만(중국 미포함) | ₩80.6M |
| ChatGPT 먼저, 나중에 Clea | ₩177M |
| Clea 먼저 | ₩79.4M |

- "ChatGPT 먼저"의 추가 비용 ₩99.0M = 1년 구독 26.9 + 3개월 병행 6.7 + 재교육 25.6(80명×8h×₩40,000) + 재입력 16.0(80명×5h) + IT 재구축 12.8(40일) + eClestra 1년 지연 11.0(오더 입력 월 23h). 시간당 ₩40,000은 가정값.
- 호스팅 3년: 상용 API(사용량 비례, 마스킹 데이터만, 중국 데이터 금지) / AWS GPU 2개 24/7 월 약 ₩4.7M → 약 ₩168M / 로컬 서버 ₩49.8M + 전력 월 약 ₩0.1M → 약 ₩54M. 용도: API = 복잡 분석, 클라우드 = 8주 파일럿, 로컬 = 파일럿 뒤 메인.

### 모델 구성 (제안)

- 일상 업무: 오픈 모델(Google Gemma, Alibaba Qwen, OpenAI gpt-oss 등)을 Ollama/vLLM으로 자체 서버에서. 표준 인터페이스라 교체가 쉽다.
- 고난도 분석: Claude(Opus) API — 마스킹·집계 데이터만, 중국 법인 데이터 제외.
- 개발·테스트: DGX Spark 2대. 사무 업무: M365 Copilot.
- 기존 구미 서버는 GPU가 없어 LLM을 돌릴 수 없다.
- 덱 간 비교(Adoption Plan): 구독(사용자당 월 과금, 수동 업로드, 중국 제한) / 외주 개발(고비용, 상세 사양, 수개월) / eClestra 로컬 LLM(고정비, 최신 eClestra 데이터, 외부 전송 없음, 6–8주 파일럿).

### EXCOM 요청 사항

- "AI at Clestra — EXCOM" 5건: ① Clea 먼저 + 지금 Copilot Chat ② 2027 로컬 AI 예산 ₩76.9M(서버는 파일럿 성공 후) ③ 엑셀 업무의 eClestra 이관을 모든 Division KPI로, 법인별 data owner 지정 ④ Q4 2026 AI 사용 가이드라인 ⑤ IT 인력 검토(1명이 보안·eClestra·AI를 순차 수행).
- "Clestra AI Adoption Plan" 4건: ① AI 사용 가이드라인(Q4 2026) ② 데이터 표준화를 부서 KPI로, 부서별 business owner ③ 로컬 LLM 개발·파일럿 예산(DGX Spark 2대 ₩24M + 클라우드 약 ₩1.6M) ④ 직원용 상용 AI는 견적과 중국 대안을 갖고 다음 EXCOM에.
- 배경 문제: 중국은 상용 AI(ChatGPT, Claude, Gemini)가 제한돼 Clea가 중국 법인의 유일한 동일 서비스다. 직원이 회사 메일박스를 ChatGPT에 연결해 달라고 요청한 사례가 있었다(규칙 없는 개인 AI 사용).

## 로컬 LLM 환경 (세용님 MacBook, 2026-12-04~12-09)

- 장비: Apple M2 Max, 32GB, arm64. 작업 지시는 Dispatch로 들어왔다.
- Python이 두 벌이다: `python3` → python.org 3.10(arm64), `pip3` → Homebrew python@3.13 x86_64(externally managed). 그래서 패키지는 **`python3 -m pip install ...`**로 설치해야 3.10에 들어간다.
- 3.10: huggingface_hub 2.6.0, transformers 5.20.2, PyTorch 2.14.1(MPS 가속 OK). 3.13 쪽은 transformers 5.26.0만 있고 PyTorch MPS wheel이 없다.
- `huggingface-cli`는 없어지고 **`hf`**로 바뀌었다. 로그인은 `hf auth login`, 토큰은 사용자가 직접 입력한다. 터미널에서는 3.13 쪽 `hf`가 먼저 잡힌다.
- Ollama 0.32.5(`localhost:11434`): `qwen3:30b-a3b`(18GB)가 GPU 100%로 약 74 tok/s, 65k 컨텍스트에서 메모리 24GB. 짧은 답에는 `--think=false`.

## clea.com 도메인 검토 (2026-11-20)

- 이미 등록돼 있다(2000년부터, 만료 2027-01-07). 웹사이트는 없고 MX 메일 포워딩만 살아 있다.
- 매입한다면 브로커 + 에스크로, 회사 신원은 숨기는 방식을 제안했다. 제시가 $5k~8k, 상한 약 $30k로 추정했지만 실거래 근거는 없다.
- 매입 여부는 미결이다.

## 테스트할 때 하지 않는 것

- Instagram 실제 게시, Confirm 카드 누르기, 사용자 없이 Gemini 크레딧 쓰기.
- 운영 DB에서 봇 테스트 스위트 실행(Settings를 덮어쓰고 commit한다).
- 승인자 알림은 mute한다. 위키 스크린샷에서도 카드는 Cancel하거나 화면에만 그려 찍는다.

## 결정 이력

- 2026-11-17 — EXCOM 덱 권고 경로: 지금 전원 Copilot Chat, Q1 2027 Clea 소프트 런칭, Q2 2027 측정 결과로 확대 결정 — 제안 단계(승인 결과 확인 필요)
- 2026-11-20 — clea.com은 바로 살 수 없다고 판단 — 등록 유지 중, 매입은 브로커 경유만 가능
- 2026-11-27 — Clea 봇 파일을 봇 브랜치에 경로 단위로 미러 — 봇 브랜치 merge·checkout 회피
- 2026-12-03 — Clea 계정을 System Manager + 업무 역할 전부(KC Auditor 제외)로 만들되 disabled, 세션 데이터 수정은 Clea 이름으로 — Administrator 기록 제거, 탈취 경로 차단
- 2026-12-08 — `project_specs` 규칙 확정, OC SO·OC Hardware Spec 허용 목록 추가(`6f947b09`, `a4a75b82`) — 프로젝트 사양 정확도
- 2026-12-08 — Excel 첨부 → Document Request 도입 — 대량 입력 요청 통로
- 2026-12-11 — Clea 채팅에 마케팅 3기능(캠페인·게시물·승인)과 Pending Action 카드 도입, Claude Code 세션 위임 방식 기각 — 요청자 권한 실행, 서버 접근 없음, 저비용
- 2026-12-11 — Division Manager (Marketing) Role Profile에 Clestra Bot User 추가 — 마케팅 담당의 Clea 사용
- 2026-12-14 — M365 신청 메일은 Clea로 보내고 서명만 "Best regards, Seyong EOM" — 세용님 요청으로 원복

## 미결 사항

- [ ] 2026-12-11 — Marketing/Clea 변경 미커밋(`marketing_post`, `marketing_settings`, `social_media_campaign`, `marketing_post_slide`, `fonts/rajdhani`, `clestra_bot/*`, `page/clea`) + 봇 브랜치 미러 — 세용님 커밋 승인 대기 (보드 Clea)
- [ ] 2026-12-11 — Instagram 토큰이 회사 계정에 접근하지 못함(Meta 400), 승인해도 게시 실패 — 세용님 Meta 설정 후 새 토큰 입력([마케팅](#marketing))
- [ ] 2026-12-11 — Chris 피드백 반영 범위(HK 고객명 비공개, AI-edited 라벨, 카드에 album 필드, 맞는 사진 없을 때 알림, Facebook·LinkedIn 게시 코드 없음) — 세용님 결정 (보드 #113)
- [ ] 2026-12-11 — Jenny의 Clea 권한 유지 여부 — 세용님 결정
- [ ] 2026-12-11 — Clea 전용 위키 페이지(4개 언어 모두 없음) 생성 여부 — 세용님 결정([기존 eClestra 위키](#wiki-existing))
- [ ] 2026-11 — 최종 EXCOM 발표본과 승인 결과, Defender 운영 시작 월(10월/11월) — 확인 필요
- [ ] 2026-11-20 — clea.com 매입 여부 — 미결
- [ ] 상시 — SO Scan을 Clea로 조회하면 0건(Administrator만 예외) — 필요 시 세용님 승인 후 코드 수정
- [ ] 상시 — 야간 NAS 사진 동기화 기록자를 Clea로 바꿀지 — 미정

## 관련 페이지

- [마케팅](#marketing) — Marketing Post, 캠페인, Instagram, AI 이미지
- [멀티 세션 운영 규칙](#session-protocol) — Document Request, Feedback, 봇 브랜치 미러
- [계정·권한](#permissions) — Clestra Bot User, Role Profile, M365 신청
- [프로젝트 사진](#project-photo) — AI 태그 시범
- [Sales Order](#sales-order) — `project_specs`가 읽는 CSO 구조
- [보안 원칙](#security) — API 키·토큰 처리
- [서버·배포 운영](#server-ops)

## 출처

- Clea 세션 — 2026-12-11 ~ 12-14
- eClestra Main 세션 — 2026-12-03 ~ 12-14
- Account 세션 — 2026-12-03 ~ 12-14
- Project & Project Group 세션 — 2026-12-08 (`project_specs`), 2026-12-14 (메일 계정)
- Photo 세션 — 2026-11-26 ~ 12-14 (AI 태그 시범, 마케팅 사진 규칙)
- Wiki 세션 — 2026-12-10 ~ 12-11 (marketing-post 위키)
- "clea.com 도메인 구매 가능성" 세션 — 2026-11-20
- "Install Hugging Face tools" 세션 — 2026-12-04 ~ 12-09
- 아티팩트 "AI at Clestra — EXCOM" (2026-11-17) — https://claude.ai/artifact/HCnzNNVkhUXvEjGgc84exZ
- 아티팩트 "Clestra AI Adoption Plan" (2026-11-19) — https://claude.ai/artifact/FQHXJ1oGkp1eUjvifCYLSv
