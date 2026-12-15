---
name: session-wiki
description: Claude Code 작업 세션 "Wiki"(frappe-bench-f6). eClestra 4개 언어 위키와 비공개 지식 베이스 wiki-kb를 관리하며 다른 세션의 기능 변경을 위키에 반영하는 창구
aliases: ["Wiki 세션", "Wiki", "frappe-bench-f6", "tmux wiki"]
metadata:
  type: workstream
---
## 범위·기간
- [[seyong]]이 맡긴 [[eclestra-wiki]](사이트 `eclestra`, 4개 언어 Wiki Space wiki-kr/en/cn/jp) 관리 세션이다; 세션 보드 이름은 "Wiki"다. [source: session-wiki | as-of: 2026-11-27]
- 이 기록의 기간은 2026-11-27 ~ 2026-12-15이며, 그 앞(2026-11-26~27)은 [[session-wiki-old]]가 다룬다. [source: session-wiki | as-of: 2026-12-15]
- 2026-11-27 사용자가 "여기까지 할게요"로 직접 작업을 마친 뒤의 일은 대부분 다른 세션(Formula Library [[session-formula-library]], Project & Project Group [[session-project]], eClestra Main [[session-eclestra-main]], Account [[session-account]], Sales Order [[session-sales-order]], Clea [[session-clea]], Marketing [[session-marketing]])이 세용님 요청을 전해 온 것이다; 직접 받은 사용자 지시는 회계관리 가상 데이터·감사인 권한(12-03), wiki-kb 404 확인(12-15) 정도다. [source: session-wiki | as-of: 2026-12-15]
- 다른 세션의 재시작·HUP 사전 통보에 "막을 작업 없음"을 확인하는 일과 세션 보드 일일 점검도 맡았다. [source: session-wiki | as-of: 2026-12-15]

## 주요 산출물
- 2026-11-27: 위키 스크린샷 대량 추가(packing-qr 4개 언어 × 12장, project·item·design-request, SO 작성 2~6, sales-order-approval, item-price, door-hardware-spec, sales-order-archive), `/pack` 한국어 번역 `ko.csv` 78줄 커밋 `29554354`([[pack-page]]), `wiki-kr/job-id` 페이지([[code-job-id]]), 보드 주제 2(Crissier/UK를 Job ID 국가 목록에서 제외) Done. [source: session-wiki | as-of: 2026-11-27]
- 2026-11-30: Formula Library 위키 4개 언어(Base Formula → 전체 사용 안내로 확대, 보드 61 Done)([[doctype-formula-library]]). [source: session-wiki | as-of: 2026-11-30]
- 2026-12-02~03: project 페이지 Contract No 절·MPR 소절(보드 88)([[doctype-project]]), Item QR 버그 수정 3파일 커밋 `d176754e`(보드 1, [[doctype-item-qr]]), 회계관리 한국어 위키 7쪽·그림 34장(보드 89, [[accounting-kr]], [[role-kc-auditor]]), `wiki-kr/team-monthly-report`(보드 93, [[doctype-team-monthly-report]]), SO 옵션 자리 위키 검토(보드 96). [source: session-wiki | as-of: 2026-12-03]
- 2026-12-03~11: SO 색 규칙(FB-00357), Leaf 추가 순서 규칙, Formula Library `has_any`, Revision No Duplicate 절(FB-00359) 등 다른 세션 변경을 4개 언어에 반영했다. [source: session-wiki | as-of: 2026-12-11]
- 2026-12-10~11: Marketing Post 위키 EN·KR(`wiki-{en,kr}/marketing-post`, 사이드바 "Marketing")을 만들고 기능 변경마다 6차례 넘게 갱신했다([[doctype-marketing-post]]). [source: session-wiki | as-of: 2026-12-11]
- 2026-12-15: 비공개 지식 베이스 [[wiki-kb]] 29페이지(→ 31페이지) 게시와 System Manager 전용 열람 코드(`utils/kb_wiki.py`, hooks.py `page_renderer`). [source: session-wiki | as-of: 2026-12-15]

## 결정·작업 원칙 (이 세션이 지킨 규칙)
- 위키 페이지·그림은 DB와 public 파일이라 Git에 남지 않으며, 커밋은 자기 파일만 경로를 지정해 하고(`git add -A` 금지) 커밋·push·배포는 세용님 승인 때만 한다. [source: session-wiki | as-of: 2026-12-10]
- 운영 문서를 찍을 때 쓰기 요청을 막고 Save/Yes/Change/Approve를 누르지 않으며, 민감한 숫자는 예시 값으로 바꾸고 가상·예시 표시를 단다; 실제 감사인 계정으로 로그인하지 않는다; 2026-12-03부터 [[clea]] 이름으로 기록한다. [source: session-wiki | as-of: 2026-12-03]
- 한국어 산출물에는 CJK 한자를 쓰지 않고 중국어·일본어는 CN/JP 위키에만 쓴다; DocType·필드 설명은 영어로 쓴다. [source: session-wiki | as-of: 2026-11-30]
- 다른 세션이 전한 요청 문구가 코드와 다르면 코드 기준으로 쓰고 그 세션에 알렸다(예: 팀 월간보고 3곳, Marketing Post 이미지 크기). [source: session-wiki | as-of: 2026-12-10]

## 상태 (2026-12-15)
- 보드에 열린 주제는 없었다(12-09~12-14 일일 점검). [source: session-wiki | as-of: 2026-12-14]

## 미결
- 결정 대기: wiki-kb 표시 코드(`hooks.py`, `utils/kb_wiki.py`) main 커밋 여부, Clea 전용 위키 페이지 신설 여부, 회계관리·Marketing Post CN/JP(또는 EN) 페이지, 개념 페이지(job-id, revision-no, project-codification, mpr-code, point-value) 스크린샷, 옛 테마 스크린샷 일괄 재촬영, 사이드바 "운영회의" 묶음 이름 변경. [source: session-wiki | as-of: 2026-12-15]
