# 출처·커버리지

> **요약** 이 위키는 2026-12-14에 Claude 작업 세션 22개와 claude.ai 아티팩트 17개의 기록, 그리고 GitHub 저장소 `unspaces/clestra_app`의 코드를 읽어 정리했습니다.
> 세션 기록을 끝까지 다 읽지 못한 경우가 있습니다. 특히 8~11월 초기 구축 이력이 그렇습니다. 그런 부분은 아래 "읽은 범위"에 적어 두었고, 본문에는 "(확인 필요)"로 표시했습니다.
> 저장소 코드는 운영 서버(live bench)보다 오래된 스냅샷입니다. 운영 서버에만 있는 doctype·필드는 세션 기록을 기준으로 적었습니다.

## 어떻게 만들었나

1. 최근 Claude Code 세션 목록을 가져와 회사 업무 세션 22개를 골랐습니다.
2. 세션을 주제별 6묶음으로 나눠 병렬로 읽었습니다. 사용자 요청과 턴 종료 보고(긴 답변)에서 오래 쓸 지식만 뽑았습니다. 대상은 업무 흐름, doctype·필드, 규칙·공식, 결정, 미결 사항입니다.
3. 기존 아티팩트 17개(문서·슬라이드·웹 페이지)를 따로 읽어 주제별로 나눴습니다.
4. 저장소 코드에서 데이터 모델을 정리했습니다. 대상은 Item 커스텀 필드, 커스텀 doctype 103개, Link 관계, hooks, 웹 라우트, API, 패치입니다.
5. 주제별 원천 노트를 합쳐 페이지마다 하나의 주제를 담도록 다시 썼습니다. 같은 사실은 한 페이지에만 두고, 다른 페이지에서는 링크로 연결했습니다.
6. 비밀번호·API 키·토큰·IP·개인 연락처는 모두 뺐습니다. 보안 문제는 일반적인 설명만 남겼습니다([보안 원칙](#security)).

## 세션별 읽은 범위

| 세션 | 영역 | 직접 읽은 범위 | 요약으로만 본 범위 |
|---|---|---|---|
| eClestra Main | 서버·운영 총괄 | 12-03 05:22 → 12-14 | 11-13 → 12-03 (자동 요약 6개) |
| Wiki | 기존 eClestra 위키 | 07-30, 08-06, 08-07, 11-27 → 12-14 (끝까지) | — |
| Wiki (보관됨) | 위키 스크린샷 | 08-07, 11-26 (전체) | — |
| Photo | 프로젝트 사진 | 11-26 → 12-14 | 11-23 → 11-25 |
| Account | 회계관리(accounting_kr) | 12-03 → 12-14 | 12-02 → 12-03 |
| Clea | Clea AI 비서 | 12-11 → 12-14 | 11-19 → 12-11 (페이지가 이미지로 커서 범위 제한) |
| Quotation | 견적·PCS | 11-30 → 12-14 (거의 전체) | — |
| Sales Order | Clestra Sales Order | 12-03 → 12-14 | 08-25 → 12-03 |
| One Clestra | 레거시 이관 | 12-01 → 12-14 | 08-21 → 12-01 |
| PBM (Project Billing Master) | 생산 BOM | 11-30 → 12-14 | 08-27 → 11-29 |
| QR | Item QR·Packing QR | 11-30 → 12-14 | 11-05 → 11-30 |
| Formula Library | 공식 라이브러리 | 10-16 → 12-14 | 09-04 → 10-15 (일부만 요약) |
| Formula Library (보관됨) | — | 전체 (내용 없음) | — |
| Project & Project Group | Project·Job ID | 11-27 → 12-14 | 11-12 → 11-27 |
| Drawings management | 도면 관리 | 11-23 → 12-14 | 11-12 → 11-22 |
| Design Request | DR | 11-27 → 12-14 | 08-27 → 11-26 (초기 설계 미확인) |
| Drawing list automation setup | Detail Drawing (PR #1) | 11-11 (전체) | — |
| Use vector images for drawing matcher accuracy | Drawing Matcher | 04-16 → 11-19 (사실상 전체) | — |
| Netflix Seoul 프로젝트 파일 검증 | 도면·견적 검증 예시 | 12-14 (전체) | — |
| CVE-2026-98432 확인 및 조치 | 보안 점검 | 11-03 (전체) | — |
| clea.com 도메인 구매 가능성 | 도메인 | 11-20 (전체) | — |
| Install Hugging Face tools | 로컬 LLM | 12-04 → 12-09 (전체) | — |

이 표의 날짜는 모두 2026년입니다. 내용이 없는 자동 생성 세션 1개와 이 위키를 만든 세션은 출처에서 뺐습니다.

## 아티팩트

| 아티팩트 | 형식 | 마지막 수정 | 다룬 페이지 |
|---|---|---|---|
| [eClestra 도면 기반 견적·설계·SO 자동화 분석](https://claude.ai/artifact/J616Wes64QbETGaamBYsTW) | Docs | 2026-12-14 | [도면 자동화](#drawing-automation), [도면 작도 규칙](#drawings) |
| [이번 주 세션 보드별 정하실 주제](https://claude.ai/artifact/EfQY1qHnYkkKyPp1PYMMnd) | Docs | 2026-12-14 | [미결 사항](#open-issues) |
| [이카운트 ERP 상황별 회계관리 설명서](https://claude.ai/artifact/DfcDGRY3BZ4fhePMwZmZoC) | 웹 페이지 | 2026-12-02 | [회계](#accounting) |
| [eClestra 회계관리 구축 계획 (한국 · KC그린홀딩스 1차)](https://claude.ai/artifact/5vVGnShotXRvRogDoCcpj9) | Docs | 2026-12-02 | [회계](#accounting) |
| [Clestra AI Adoption Plan](https://claude.ai/artifact/FQHXJ1oGkp1eUjvifCYLSv) | Slides | 2026-11-16 | [Clea·AI](#clea-ai) |
| [AI at Clestra — EXCOM](https://claude.ai/artifact/HCnzNNVkhUXvEjGgc84exZ) | Slides | 2026-11-17 | [Clea·AI](#clea-ai) |
| [Taicang Packing Reply](https://claude.ai/artifact/4GYjHzhSqMX4TPsGqEpSsd) | 웹 페이지 | 2026-11-09 | [포장·QR·라벨](#packing-qr) |
| [Reply to Freddy — bottom-up packing implemented](https://claude.ai/artifact/SPDKUDSyZEXbFhp5grL87y) | 웹 페이지 | 2026-10-15 | [포장·QR·라벨](#packing-qr) |
| [Reply to Freddy — QR Label feedback](https://claude.ai/artifact/MbPjPgK4NS4g4SYFFTnEic) | 웹 페이지 | 2026-10-13 | [포장·QR·라벨](#packing-qr) |
| [Item Attribute Coverage](https://claude.ai/artifact/1ujzkEdaFcan5YWmAc2nT3) | 웹 페이지 | 2026-10-02 | [Item 속성](#item-attributes) |
| [Korea 하드웨어 Item 매핑 검토](https://claude.ai/artifact/2Uuxodr8vZ7cNWvL65TnvE) | 웹 페이지 | 2026-09-28 | [Item 속성](#item-attributes) |
| [Door Attribute Conditions](https://claude.ai/artifact/2bFhntbKfaJYiAtQfepNy6) | 웹 페이지 | 2026-09-15 | [Formula Library](#formula-library), [Item 속성](#item-attributes) |
| [Formula Code Sets](https://claude.ai/artifact/M6AF1e2guyqSnrKZkgp5GF) | 웹 페이지 | 2026-09-10 | [Formula Library](#formula-library) |
| [item_reversal_plan.md](https://claude.ai/artifact/LYJrJ9qRAmPv8g7SEt83S6) | 웹 페이지 | 2026-08-13 | [Item](#item) |
| [eClestra Permission Assignment Worksheet](https://claude.ai/artifact/LR2UZmFakdXAxsFebqFR4b) | 웹 페이지 | 2026-07-31 | [계정·권한](#permissions) |
| [ONE CLESTRA — Sales Order](https://claude.ai/artifact/HmPdGr9YA2VP7wSDBfpLyV) | 웹 페이지 | 2026-07-31 | [One Clestra 레거시 이관](#one-clestra) |
| [ONE CLESTRA — Project](https://claude.ai/artifact/DqDfuJbuPYzTE3Ez2BoiQF) | 웹 페이지 | 2026-07-31 | [One Clestra 레거시 이관](#one-clestra) |

이 링크는 소유자만 열 수 있습니다. 다른 사람과 보려면 claude.ai의 각 아티팩트 페이지에서 공유해야 합니다.

## 코드

- 저장소: GitHub `unspaces/clestra_app`, `main` 브랜치(최신 커밋 `9d1ae84`, Frappe/ERPNext upstream 복원 Wave 14까지).
- 운영 서버의 실제 저장소는 GitHub `unspaces/eClestra`(`main`)입니다. `unspaces/clestra_app`은 2026-05-15 스냅샷이라 운영 서버보다 오래됐습니다.
- 운영 서버에는 이 스냅샷보다 새 코드가 있습니다. 운영 서버에만 있는 예: Feedback, Session Topic, Work Schedule, OC Hardware Spec, SO Archive Index, `codification.py`. 자세한 내용은 [전체 데이터 모델](#data-model)에 있습니다.

## 이 위키를 고치는 방법

- eClestra 위키에도 사본이 있습니다. Wiki Space "지식 베이스", route `wiki-kb/<id>`, 29페이지. 2026-12-15 Wiki 세션이 올렸습니다. 세용님 결정으로 **System Manager만** 웹(`/wiki-kb/<id>`)에서 볼 수 있습니다. 페이지는 published=0이고, clestra_app의 렌더러(`utils/kb_wiki.py`, hooks `page_renderer`)가 System Manager에게만 보여 줍니다. 다른 사용자·게스트는 404이고 위키 검색에도 나오지 않습니다. 이유: eClestra 위키 자체는 역할별로 막을 수 없어 그냥 공개하면 외부 감사 계정도 읽게 됩니다. (`kb` 대신 `wiki-kb`를 쓴 이유: Frappe 기본 `/kb` 경로와 겹침.)
- 원본(이 저장소)을 고친 뒤에는 Wiki 세션에 사본 갱신을 요청합니다. 사본은 eClestra 렌더링에 맞춰 형식만 바꿨습니다(첫 줄 제목 제거, 내부 링크 `/wiki-kb/<id>`, 굵게를 `<strong>`으로, 자리표시 `<…>` 이스케이프). eClestra Markdown은 목록 앞에 빈 줄이 있어야 목록으로 그리므로, 원본에서도 목록 앞에는 빈 줄을 둡니다.

- 원본은 저장소의 `knowledge-wiki/wiki/*.md`입니다. 목차는 `knowledge-wiki/wiki/manifest.json`, 뷰어는 `knowledge-wiki/index.html`입니다.
- 페이지 하나에 주제 하나를 둡니다. 다른 페이지의 사실은 `[제목](#page-id)` 링크로 가리킵니다.
- 새 세션에서 결정이 나오면 [결정 로그](#decisions)에 한 줄을 추가하고, 해당 주제 페이지의 "결정 이력"에도 적습니다.
- 업무 매뉴얼(화면 사용법, 스크린샷)은 [기존 eClestra 위키](#wiki-existing)에 둡니다. 이 위키에는 여러 세션에 걸친 배경·규칙·결정을 둡니다.
