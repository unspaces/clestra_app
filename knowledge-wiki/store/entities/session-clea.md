---
name: session-clea
description: Claude Code 작업 세션 "Clea". Clea 봇·AI Image Generation·Marketing Post(SNS)를 맡은 세션이며, 2026-12-15 Marketing Post를 Marketing 세션에 넘긴 뒤에도 Clea 마케팅 카드와 Pending Action을 계속 맡는다
aliases: ["Clea 세션", "Clea"]
metadata:
  type: workstream
---
## 범위·기간
- 이 자료는 2026-12-11 ~ 2026-12-15를 다룬다; 세션은 eClestra(앱 clestra_app, 사이트 eclestra, 브랜치 main)에서 AI Image Generation, [[clea]] 봇, Marketing Post(SNS)를 맡았다. [source: session-clea | as-of: 2026-12-11]
- CONFLICT: 이 세션 요약은 운영 버전을 Frappe 15.33 / ERPNext 15.29로 기록했다; 저장소 문서는 2026-06-08부터 둘 다 v15.110.0이라고 적는다([[frappe-erpnext]]). [source: session-clea | as-of: 2026-12-11]
- 요청자는 [[seyong]]이며 한국어로 답하고 영문 산출물(메일 등)은 영어로 유지한다. [source: session-clea | as-of: 2026-12-11]

## 담당 범위 변화·협업
- 2026-12-07 05:55 [[seyong]]이 "이 건은 Clea 세션에서 진행할게요"라고 해서 [[doctype-ai-image-generation]] 담당을 Photo 세션에게서 넘겨받았다(보드 105번 주제도 Clea 카드로 이동) [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-15 세용님 요청으로 Marketing Post(SNS) 담당(DocType Marketing Post·Marketing Post Slide·Social Media Campaign·Marketing Settings·Instagram Settings, rajdhani 폰트, Marketing 워크스페이스)을 [[session-marketing]]에 넘겼고, `clestra_bot/marketing.py`와 Clestra Bot Pending Action은 계속 맡는다. [source: session-marketing | as-of: 2026-12-15]
- [[session-marketing]]이 2026-12-15부터 Marketing Post 계열을 맡고, `marketing.py`가 쓰는 `_can_approve`, `_settings`, `_next_posting_time`, `approve()`, post_type 목록을 바꾸기 전에 Clea 세션에 먼저 알리기로 했다. [source: session-clea | as-of: 2026-12-15]
- [[session-photo]]의 project_match 화면 수정(앨범의 Project 후보를 MPR 2번째 글자로 거름, 연도 필터)은 Chris 회신 1번(앨범-프로젝트 연결)과 같은 흐름의 작업이다. [source: session-clea | as-of: 2026-12-11]

## 주요 산출물
- 2026-12-07~12-08 AI Image 문서 유형 reload-doc과 웹 HUP를 여러 번 사전 통보하고 진행했다(migrate·워커 재시작 없음) [source: session-photo-part2 | as-of: 2026-12-08]
- 화면 옵션 이름을 Photo의 v4 사진 라벨에 맞췄고, Photo 세션의 사진 1,000장 분석 두 번을 받아 세용님 결정대로 옵션을 추가했다 [source: session-photo-part2 | as-of: 2026-12-08]
- 2026-12-08 Feedback DocType에 issue type 옵션을 추가하고 Clea bot 코드를 바꿨다 [source: session-photo-part2 | as-of: 2026-12-08]
- 2026-12-09 세용님 요청으로 Marketing 워크스페이스에 Project Photo를 자동으로 고르는 SNS 게시물 도구(`marketing_post`)를 만들기 전에 Photo 세션에 계획을 알렸다 [source: session-photo-part2 | as-of: 2026-12-09]
- `public/js/marketing_breadcrumbs.js`는 `frappe.breadcrumbs.set_workspace`를 감싸 doctype별 워크스페이스 맵(`frappe.breadcrumbs.clestra_workspace`)을 쓰게 한다; 다른 doctype도 include해 재사용한다 [source: session-photo-part2 | as-of: 2026-12-11]
- [[doctype-marketing-post]] 개선: 0001~0005 재생성($0.38), 지시선 제거와 Product Focus `show_pointer`, 고유 파일 이름으로 브라우저 캐시 문제 해결, JPEG 품질 75 재인코딩 회피(`_save_file`), 사진 후보 20장·"화려하고 모던한" 선택 기준. [source: session-clea | as-of: 2026-12-11]
- Integrations 워크스페이스의 Instagram 설정 바로가기와 Marketing 워크스페이스의 campaign 바로가기가 안 보이던 문제는 브라우저 탭의 워크스페이스 캐시 때문이었다. [source: session-clea | as-of: 2026-12-11]
- [[clea]] 채팅에 마케팅 3동작(캠페인 만들기, 게시물 만들기, 승인·게시) 카드와 [[doctype-clestra-bot-pending-action]]을 만들어 웹에 반영했다(다른 세션 확인 후 웹만 재적재). [source: session-clea | as-of: 2026-12-11]
- Gilles 계정에 Clea 권한(Clestra Bot User)을 줬다([[gilles]]). [source: session-clea | as-of: 2026-12-11]
- 영문 소개 메일 "Introducing the Clestra Asia AI marketing tool"과 [[chris-lai]] 피드백 회신을 썼다. [source: session-clea | as-of: 2026-12-11]
- [[session-wiki]]가 Marketing Post 위키(EN·KR)에 "Ask Clea in a chat" 절을 넣었다(그림 9장, 표 16개, 실제 채팅·Confirm 없이 화면 예시로 촬영). [source: session-clea | as-of: 2026-12-11]
- 2026-12-15 Marketing 세션에 인계 메시지(대상 DocType·화면·폰트, 미커밋 파일 목록과 커밋 순서, Instagram 토큰 문제, Chris 약속 사항, 시험 규칙·비용)와 NAS 접근 보충을 보냈고 Marketing 세션이 확인했다. [source: session-clea | as-of: 2026-12-15]

## 결정·규칙·교훈
- 2026-12-11 두 번째 HUP를 너무 일찍 보내 Project 세션의 HOLD가 뒤늦게 도착했다(함께 올라간 Sales Order 코드 3a4f7c86은 이미 승인·커밋된 것이라 피해 없음). 이후 규칙: HUP 전 `git status`로 다른 세션의 미커밋 .py를 확인하고 답이나 OK를 기다린다([[session-protocol]]). [source: session-clea | as-of: 2026-12-11]
- 봇 시험에서 confirm 사이에 commit하지 않아 실패한 confirm의 rollback이 앞선 insert까지 되돌린 문제를 confirm마다 commit하는 래퍼로 고쳤다; 시험 데이터는 모두 지웠다. [source: session-clea | as-of: 2026-12-11]
- Photo 세션에 `nas.py` 함수를 바꿀 때 Clea가 아니라 Marketing 세션에 먼저 알리도록 했다. [source: session-clea | as-of: 2026-12-15]

## 상태 (2026-12-15 기준)
- Marketing·Clea 변경(Marketing 3~6차 + Clea 마케팅 기능)은 운영에 반영됐지만 커밋되지 않았고 세용님 승인을 기다린다; 승인 뒤 Marketing 세션이 Marketing 파일을 먼저, 그다음 Clea 세션이 Clea 파일을 커밋하기로 했다. [source: session-clea | as-of: 2026-12-15]
- 세션 보드 Clea 주제: 113 Marketing Post(SNS 게시물) - 사진 자동 선택, 배너, 승인 시 Instagram 게시 [Waiting on Seyong]; 105 AI 이미지 생성(Gemini) 1단계 설치 [Waiting on Seyong]; 32 encryption_key가 GitHub 이력에 남아 있음(미교체) [On Hold]. [source: session-clea | as-of: 2026-12-11]

## 미결
- 113이 기다리는 것: 커밋 승인, Instagram 새 토큰, Chris 피드백 반영 범위 결정, 막대 색 등 이미지 수정 여부. [source: session-clea | as-of: 2026-12-11]
- 113을 Marketing 세션으로 옮기려면 Session Topic의 세션 목록에 "Marketing"을 추가해야 하고(DocType 변경이라 세용님 승인 필요), 옮기지 않으면 보드 소식을 Clea 세션이 Marketing 세션에 전달한다. 2026-12-15 기준 답 대기. [source: session-clea | as-of: 2026-12-15]
- 인계 때 넘긴 미결 사항: 함께 다시 만든 게시물들의 막대 색이 같아지는 문제, MKT-2026-0003에서 회의실 예약 패널 사진이 주인공이 된 문제, 게시물 첫 문장이 비슷한 문제, Chris LAI에게 약속한 "HK 프로젝트는 고객명 없이 업종+도시만" 미구현. [source: session-marketing | as-of: 2026-12-15]
