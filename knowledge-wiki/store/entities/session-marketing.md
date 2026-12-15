---
name: session-marketing
description: Claude Code 작업 세션 "Marketing". 2026-12-15 Clea 세션에게서 Marketing Post(SNS)·Instagram 연결을 넘겨받고 브랜드 가이드·Vademecum 위키 원고를 만든 세션
aliases: ["Marketing 세션", "Marketing"]
metadata:
  type: workstream
---
## 범위·기간
- Marketing 세션은 2026-12-15 [[session-clea]]에게서 Marketing Post(SNS) 담당을 넘겨받았다([[seyong]] 요청). [source: session-marketing | as-of: 2026-12-15]
- 넘겨받은 범위: DocType [[doctype-marketing-post]], [[doctype-marketing-post-slide]], [[doctype-social-media-campaign]], [[doctype-marketing-settings]], [[doctype-instagram-settings]], 폰트 `public/fonts/rajdhani`, Marketing 워크스페이스, 위키 marketing-post 페이지(위키 본문은 [[session-wiki]] 담당). [source: session-marketing | as-of: 2026-12-15]
- Clea 세션이 계속 맡는 것: `clestra_bot/marketing.py`(Clea 채팅의 캠페인·게시물·승인 카드)와 DocType [[doctype-clestra-bot-pending-action]]; 이 코드는 marketing_post의 `_can_approve`, `_settings`, `_next_posting_time` 등을 부른다. [source: session-marketing | as-of: 2026-12-15]
- 이 자료가 다루는 기간: 2026-12-15 00:21~01:18 UTC. [source: session-marketing | as-of: 2026-12-15]

## 협업 세션
- 사진은 [[session-photo]] 소유의 `nas.py`를 통해서만 가져오며, 바꿀 일이 있으면 Photo 세션에 요청한다. [source: session-marketing | as-of: 2026-12-15]
- Wiki 세션(세션 이름 frappe-bench-f6)이 wiki-kb 페이지 게시를 맡는다([[wiki-kb]]). [source: session-marketing | as-of: 2026-12-15]

## 주요 산출물
- Vademecum 문서와 Templates 폴더의 브랜드 가이드 PPTX를 읽고 위키 원고 두 페이지(브랜드·디자인 가이드 `wiki-kb/brand`, Vademecum 요약 `wiki-kb/vademecum`)를 만들어 Wiki 세션에 넘겼다([[clestra-brand-guide]], [[clestra-vademecum]]). [source: session-marketing | as-of: 2026-12-15]
- 첫 원고(01:04 UTC)는 서버에 "knowledge-wiki"라는 도구가 없어 클라우드 세션 "Knowledge-wiki 회사 지식 베이스 정리"가 [[wiki-kb]]를 만든 형식을 따랐고, 01:10 사용자 정정 뒤 managed-agents/knowledge-wiki 형식으로 다시 정리했다. [source: session-marketing | as-of: 2026-12-15]
- 사용자가 "knowledge-wiki"는 anthropics/claude-quickstarts의 managed-agents/knowledge-wiki 형식을 뜻한다고 정정해, 같은 두 문서를 그 형식(파일 32개: `_index.md`, `SKILL.md`, `escalations.md`, 노드 23개, 문서별 관계·숫자·빈칸 파일)으로 다시 정리했다. [source: session-marketing | as-of: 2026-12-15]
- Wiki 세션이 고친 원고로 `/wiki-kb/brand`와 `/wiki-kb/vademecum`을 덮어쓰고 브라우저로 확인했다(출처 줄 brand 8개·vademecum 16개, CONFLICT 표시, 레이아웃 이름 `1_Intertitre_CR` 수정, 그림 11개 유지, 게스트 404). [source: session-marketing | as-of: 2026-12-15]
- knowledge-wiki 형식 파일 32개는 서버의 wiki-kb-inbox 폴더(2026-12-15-marketing/knowledge-wiki/)에만 있고 위키 페이지로 올리지 않았다. [source: session-marketing | as-of: 2026-12-15]

## 결정·교훈
- knowledge-wiki 형식 정리는 Managed Agents 자동 실행 없이 세션이 직접 했다; 이유는 두 문서를 다 읽었고, 자동 실행은 API 비용이 들며 기밀 Vademecum을 Anthropic memory store에 올려야 하고, 색 값·로고가 이미지라 글자만 읽는 자동 실행이 놓치기 때문이다. [source: session-marketing | as-of: 2026-12-15]
- 원고에 넣을 그림에서 개인 연락처가 보이는 것(명함, 메일 서명)은 뺐고, Vademecum 표지의 "기밀, 복제 금지" 때문에 Wiki 세션에 로그인 사용자만 보게(allow_guest=0) 해 달라고 했다. [source: session-marketing | as-of: 2026-12-15]
- 커밋에서 뺄 것: `hooks.py`(파일 권한만 바뀜), `patches.txt`에 추가된 줄(다른 세션의 Item 도면 작업); Clea의 `clestra_bot` 파일이 새 게시물 종류(Infographic 등)를 쓰므로 Marketing 쪽을 먼저 커밋해야 한다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-15 00:56 UTC Claude Code가 2.1.347로 업데이트되면서 이 세션의 `grep`이 "native binary not installed" 오류를 냈고, 원래 `grep` 명령을 직접 실행해 피했다; 오래 켜 둔 다른 세션도 같은 오류를 볼 수 있다고 보고했다. [source: session-marketing | as-of: 2026-12-15]

## 상태 (2026-12-15 01:18 기준)
- Instagram 연결이 통째로 막힘: 저장된 토큰의 모든 요청(clestra_asia, unspace, `/me`)에 Meta가 "API access blocked"로 답한다; 2026-12-11에는 clestra_asia만 실패했으니 그 뒤 악화됐다([[instagram]]). [source: session-marketing | as-of: 2026-12-15]
- Meta 쪽 앱 또는 게시용 시스템 사용자가 차단·제한된 것으로 보이며, 세용님이 Meta Business Settings와 개발자 페이지에서 앱 상태를 확인해야 하고, 이 상태에서 게시물을 승인하면 게시가 실패한다. [source: session-marketing | as-of: 2026-12-15]
- 3~6차 작업이 커밋되지 않은 채 운영에 반영돼 있다: `marketing_post/`(js·json·py, +683줄 규모), `marketing_settings.json`, `social_media_campaign/`, 새 폴더 `marketing_post_slide/`, `public/fonts/rajdhani/`. [source: session-marketing | as-of: 2026-12-15]

## 미결
- 세용님 답을 기다리는 것: Marketing 파일 main 커밋 승인, Instagram 앱 상태 확인, Marketing Post 막대 색, brand 페이지를 Marketing Manager에게 열지, brand.md·vademecum.md를 wiki-kb 원본 브랜치에 커밋·push할지, 실제 Managed Agents로 비교 실행할지. [source: session-marketing | as-of: 2026-12-15]
