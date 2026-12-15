---
name: doctype-marketing-post
description: "Marketing Post. eClestra에서 Claude·Gemini로 SNS(Instagram) 게시물 이미지·문구를 만들고 승인 뒤 예약 게시하는 DocType; Clestra Asia AI 마케팅 도구의 중심이다"
aliases: ["Marketing Post", "marketing_post", "마케팅 포스트", "SNS 게시물", "Clestra Asia AI marketing tool", "AI marketing tool"]
metadata:
  type: doctype
---
## Current picture
- Marketing Post는 Project Photo 또는 AI 이미지로 만든 소셜 미디어 게시물(이미지+캡션)이며 승인 후 Instagram에 게시된다; 이름 규칙 `MKT-.YYYY.-.####` [source: repo-doctypes | as-of: 2026-12-14]
- 담당 세션은 [[session-clea]]였다(~2026-12-15까지); 2026-12-15부터 [[session-marketing]]이 맡는다 [source: session-marketing | as-of: 2026-12-15]
- 운영 중인 게시물 종류: Project Showcase, Product Focus, Insight, Infographic, Announcement [source: session-clea | as-of: 2026-12-11]
- repo head 정의(2026-12-14)의 post_type은 Project Showcase / Insight뿐이다; 2026-12-10 이후 변경(+683줄)이 운영에 반영됐지만 2026-12-15 시점 커밋되지 않았다 [source: repo-doctypes | as-of: 2026-12-14] [source: session-marketing | as-of: 2026-12-15]
- Marketing 워크스페이스·DocType은 Marketing Manager(와 System Manager)만 열고, 승인자는 [[doctype-marketing-settings]]의 Approvers 목록(비면 모든 Marketing Manager)이다 [source: session-wiki | as-of: 2026-12-10]
- 승인하면 Scheduled가 되고 게시 시각(기본 한국 시간 18:00)에 hooks 스케줄러 `publish_due`(5분마다)가 Instagram에 올린다 [source: session-wiki | as-of: 2026-12-10] [source: repo-hooks | as-of: 2026-12-14]
- 이미지는 1440×1800(4:5) clestra_asia 레이아웃(색 막대·나라·도시·로고·Banner Title)이다; 첫 구현은 1080x1350이었다(~2026-12-10까지) [source: session-clea | as-of: 2026-12-11] [source: repo-git-log-part2 | as-of: 2026-12-10]
- 지시선(Pointer)은 2026-12-11부터 Product Focus에서 `show_pointer`를 켤 때만 그린다 [source: session-clea | as-of: 2026-12-11]
- 사진 규칙: 최근 3년 사진만, Hidden 앨범 제외, 공개 미확인(NC) 앨범은 AI 편집 뒤 고객명 없이 "AI-edited image" 표시 [source: session-clea | as-of: 2026-12-11]
- NAS 사진은 Photo 세션 소유 `project_photo/nas.py`로만 가져온다 [source: session-marketing | as-of: 2026-12-15]
- 숫자(STC·dB 등)는 사용자가 준 사실에서만 쓴다 [source: session-clea | as-of: 2026-12-11]
- 비용: 게시물당 약 $0.04~0.12, 주 3건이면 월 약 $1 [source: session-clea | as-of: 2026-12-11]
- 문제: 2026-12-15 시점 Meta가 저장 토큰의 모든 요청을 "API access blocked"로 막아 승인해도 게시가 실패한다 [source: session-marketing | as-of: 2026-12-15]
- 미결: 막대 색을 브랜드 가이드 값으로 바꿀지 유지할지 세용님 결정 대기 [source: session-marketing | as-of: 2026-12-15]
- 미결: HK 프로젝트 "고객명 없이 업종+도시만" 규칙이 아직 구현되지 않았다 [source: session-marketing | as-of: 2026-12-15]
- 다른 절: 담당·구성, DocType 정의, 필드, hooks.py 스케줄러, 게시물 종류·생성 방식, 사진 출처, 이미지 규격·파일, 이미지 색, 게시(Instagram), 비용, 접근 권한·소개 메일, 변경 이력, 사용 안내 위키와 2026-12-10 기능 변화, Chris 피드백과 회신, 알려진 문제 [source: session-marketing | as-of: 2026-12-15]

## 담당·구성
- 담당 세션은 [[session-clea]]였다(~2026-12-15까지); 2026-12-15부터 [[session-marketing]]이 맡는다. [source: session-marketing | as-of: 2026-12-15]
- 관련 DocType: [[doctype-marketing-post-slide]], [[doctype-social-media-campaign]], [[doctype-marketing-settings]], [[doctype-instagram-settings]]; 이미지 글꼴은 `public/fonts/rajdhani`(Rajdhani). [source: session-marketing | as-of: 2026-12-15]
- 이름 예: MKT-2026-0003 (MKT-연도-번호 형식). [source: session-marketing | as-of: 2026-12-15]
- 게시물 종류에 Infographic 등이 있으며 [[clea]]의 `clestra_bot/marketing.py`가 이 종류를 쓰고 `_can_approve`, `_settings`, `_next_posting_time` 함수를 호출한다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-15 시점 `marketing_post/`(js·json·py) +683줄 규모 변경이 커밋되지 않은 채 운영에 반영돼 있었다. [source: session-marketing | as-of: 2026-12-15]

## DocType 정의 (repo 기준)
- `Marketing Post`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `MKT-.YYYY.-.####`, title_field `topic` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Marketing Manager, System Manager; DocType 설명은 "Project Photo 또는 AI 이미지로 만든 소셜 미디어 게시물(이미지+캡션)이며 승인 후 Instagram에 게시된다" [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 27개; 필수(*): `post_type`(Project Showcase / Insight — 2026-12-14 repo head 선택지는 이 둘뿐) [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project-references]]: `album` ("Project Album"); [[doctype-project-photo]]: `project_photo`; [[doctype-social-media-campaign]]: `campaign`; [[doctype-user]]: `approved_by` [source: repo-doctypes | as-of: 2026-12-14]
- `status` 값: Draft / Generating / Ready for Review / Approved / Scheduled / Publishing / Posted / Failed [source: repo-doctypes | as-of: 2026-12-14]
- 내용 필드: topic, headline·subline(배너), caption, link(웹사이트), instagram_hashtags, linkedin_hashtags, image·source_image(Attach Image), crop_x, image_prompt, selection_note("Why This Photo"), ai_label, preview(HTML) [source: repo-doctypes | as-of: 2026-12-14]
- 기록 필드: approved_on, generated_on("Made On"), scheduled_for("Posting Time"), posted_on, instagram_url, instagram_media_id, error_message [source: repo-doctypes | as-of: 2026-12-14]
- 이 repo head 정의에는 2026-12-10 이후 운영 변경(Product Focus·Infographic·Announcement 종류, Carousel Slides 자식 표, `show_pointer` 등)에 해당하는 선택지·필드가 없다 — 그 변경은 운영에는 반영됐지만 2026-12-15 시점 커밋되지 않았으므로(위 담당·구성 절), 운영 DocType은 이 27개 필드 정의와 다르다 [source: repo-doctypes | as-of: 2026-12-14]

## hooks.py 스케줄러 (2026-12-14 main 5e52238b 기준)
- scheduler_events cron `"*/5 * * * *"`(5분마다)에 `marketing_post.publish_due`가 등록돼, 게시 시각(Marketing Settings의 Posting Time)이 된 승인 게시물을 Instagram에 올린다 [source: repo-hooks | as-of: 2026-12-14]
- scheduler_events cron `"0 9 * * *"`(매일 09:00)에 `marketing_post.send_scheduled_report`가 등록돼 Marketing Settings 리포트(매월 1일 / 매주 월요일)를 보낸다 [source: repo-hooks | as-of: 2026-12-14]

## 게시물 종류·생성 방식 (Clea 세션, 2026-12-11)
- Post Type: Project Showcase, Product Focus, Insight, Infographic, Announcement. Announcement는 직접 올린 사진과 사실로 만들며 Clea 카드로는 만들 수 없다. [source: session-clea | as-of: 2026-12-11]
- 사용법: Post Type을 고르고 Topic을 넣어 저장하면 약 1분 안에 게시물이 준비된다; 모든 게시물은 승인을 기다리고, 승인되면 게시 시각(18:00)에 Instagram에 올라간다. [source: session-clea | as-of: 2026-12-11]
- 생성 구조: Claude(Opus 5.5, [[claude-api]])가 프로젝트와 사진(앨범에서 최대 20장 검토)을 고르고 메시지·제목·캡션·해시태그·이미지 설명을 쓴다; [[nano-banana]](Google Gemini nano-banana-2.1)가 AI 이미지와 AI 편집을 만든다; eClestra가 clestra_asia 레이아웃(색 막대, 도시, clestra.com 제목 글꼴의 제목, 로고)으로 최종 이미지를 그려 글자 철자가 항상 맞다. [source: session-clea | as-of: 2026-12-11]
- 기준 자료: Marketing Settings의 전략, Clestra Asia 소셜 미디어 계획과 승인된 게시물, clestra_asia Instagram 계정(레이아웃·캡션 스타일·해시태그), [[clestra-vademecum]](FR Rev2)의 브랜드 메시지, clestra.com 제품명·링크. [source: session-clea | as-of: 2026-12-11]
- 숫자를 지어내지 않는다: STC·dB 같은 수치는 사용자가 준 사실에서만 쓰며, AI가 만들거나 편집한 이미지는 항상 그렇게 표시한다. [source: session-clea | as-of: 2026-12-11]
- 사진 규칙: 최근 3년 사진만 쓴다; Hidden 앨범은 쓰지 않는다; 공개가 확인되지 않은 앨범(NC)은 AI 편집(배경·색·로고 변경) 뒤에만 쓰고 고객명을 밝히지 않으며 "AI-edited image" 표시를 단다. [source: session-clea | as-of: 2026-12-11]
- 사진 선택 기준(2026-12-11 세용님 "좀 더 화려하거나 모던한 느낌"): 후보 CANDIDATES를 12장에서 20장으로 늘리고, PICK 문구를 "디자인 잡지 표지감"의 현대적 공간·파티션/유리/도어가 주인공·강한 원근·유리 겹침·과감한 색 등으로 바꾸고 평범한 복도·빈 방·간판·공사 현장은 피하게 했다. [source: session-clea | as-of: 2026-12-11]
- Project Album 필드로 특정 앨범([[doctype-project-references]])을 지정해 게시물을 만들 수 있다(Clea 카드에는 앨범 필드가 없음, 2026-12-11 기준). [source: session-clea | as-of: 2026-12-11]
- 예시 게시물: MKT-2026-0001(자사 게시 형식 기반, AI가 사진·문구·배치 선택), MKT-2026-0002(이미지부터 문구까지 AI 생성), MKT-2026-0007(AI 인포그래픽), MKT-2026-0009(일본 Palantir 앨범, NC라 AI 편집·고객명 없음). [source: session-clea | as-of: 2026-12-11]

## 사진 출처
- NAS 사진은 [[session-photo]] 소유 `project_photo/nas.py`를 통해서만 가져온다: 후보 20장을 Claude에게 보여 줄 때 480px 캐시 썸네일(`nas.cached_thumb`), 고른 사진·캐러셀에는 1920px(`nas.get_thumb(..., "large")`), 원본(`nas.open_original`)은 쓰지 않는다([[synology-nas]]). [source: session-marketing | as-of: 2026-12-15]
- NAS가 꺼져 있으면 그 사진은 건너뛴다; `nas.py`는 Photo 세션 소유라 Marketing 세션은 고치지 않고 변경을 Photo 세션에 부탁하며, Photo 세션은 `nas.py` 함수를 바꿀 때 Marketing 세션에 먼저 알린다(2026-12-15 인계 보충). [source: session-clea | as-of: 2026-12-15]

## 이미지 규격·파일 (Clea 세션, 2026-12-11)
- 이미지는 1440×1800(4:5)으로 Instagram API 최대이며 3:4는 API가 허용하지 않는다; 프로필 그리드는 3:4라 4:5 이미지는 1440 폭에서 좌우 45px씩 잘려 보인다. [source: session-clea | as-of: 2026-12-11]
- 지시선(pointer) 규칙(2026-12-11 세용님): 모든 이미지에서 지시선(리더선·링)을 빼고, Product Focus에서 새 체크박스 `show_pointer`("Show Pointer", 기본 0)를 켠 경우에만 그린다; callout_style·callout_x/y는 이 조건에서만 보인다. [source: session-clea | as-of: 2026-12-11]
- 브라우저 캐시 때문에 옛 이미지가 보이던 문제(같은 파일 이름 재사용)를 `_attach`에서 파일 이름에 무작위 6자 접미어를 붙여 고치고 모든 게시물 이미지를 다시 그렸다. [source: session-clea | as-of: 2026-12-11]
- Frappe File insert가 .jpg를 품질 75로 다시 인코딩하는 문제를 `_save_file`(EXIF 없으면 디스크에 직접 쓰고 `copy_from_existing_file`·content_hash로 File 등록)로 피했다(세용님 "Clea 이미지만 다시 저장되지 않게"). [source: session-clea | as-of: 2026-12-11]
- MKT-2026-0001~0005를 현재 기준으로 다시 생성하는 데 $0.38, 사진 선택 개선 후 프로젝트 게시물 재생성에 $0.39가 들었다. [source: session-clea | as-of: 2026-12-11]

## 이미지 색
- Marketing Post 이미지의 세로 막대 색은 Instagram clestra_asia 게시물에서 잰 값(#EF9966, #83CAC2 등)이다. [source: session-marketing | as-of: 2026-12-15]
- 이 값은 [[clestra-brand-guide]] 값(Orange #E5A76D, Green #97C7BF)과 조금 달라, 가이드 값으로 바꿀지 유지할지 세용님 결정 대기다(2026-12-15). [source: session-marketing | as-of: 2026-12-15]

## 게시(Instagram)
- 게시 대상은 [[instagram]] 계정(clestra_asia 등)이며, 2026-12-15 시점 Meta가 저장 토큰의 모든 요청을 "API access blocked"로 막아 승인해도 게시가 실패하는 상태다. [source: session-marketing | as-of: 2026-12-15]

## 비용 (2026-12-11 실측·추정)
- Project Showcase·Product Focus(실사진 3장 캐러셀) 약 $0.07, 미확인 앨범(AI 편집) 약 $0.12, Insight(AI 이미지) 약 $0.09, Infographic 약 $0.04(추정), Announcement 약 $0.05(추정), Clea에 준비 요청 약 $0.01~0.03 + 게시물 비용; 이미지 글자 편집·게시·월간 보고는 무료. 주 3건이면 월 약 $1. [source: session-clea | as-of: 2026-12-11]

## 접근 권한·소개 메일 (2026-12-11)
- Marketing Post·Social Media Campaign·Marketing Settings 사용과 게시물 승인은 Marketing Manager 4명([[gilles]], [[chris-lai]], [[jenny-lee]], [[jung-min]])이 할 수 있다. [source: session-clea | as-of: 2026-12-11]
- 세용님이 직원들에게 보낼 영문 소개 메일 "Introducing the Clestra Asia AI marketing tool"을 Clea 세션이 썼다(첫 결과 링크, 사용법, Ask Clea, 권한, 사진 규칙, 별도 메일로 소개할 AI Image Generation 도구([[doctype-ai-image-generation]]), 동작 방식, 비용표, 사용 안내 위키 링크). [source: session-clea | as-of: 2026-12-11]
- 사용 안내 위키: `/wiki-en/marketing-post`, Clea 요청 절 `#ask-clea-in-a-chat`. [source: session-clea | as-of: 2026-12-11]

## 변경 이력 (repo-git-log-part2)
- ed7d78a6: Marketing Post 신규 — 유형 Project Showcase(Visible 앨범 우선, NC 앨범은 Gemini로 배경·색 편집 + 고객명 없이) / Insight(AI 이미지); Claude가 앨범·사진·캡션(LinkedIn 해시태그 5, IG/FB 15)을 정하고 1080x1350 배너를 합성했다(~2026-12-10까지; 이후 이미지 1440×1800, 해시태그 5개); AI 이미지/편집 표시는 이미지 태그 + 캡션 끝줄 [source: repo-git-log-part2 | as-of: 2026-12-10]
- ed7d78a6: Approve & Publish(System Manager, Design Manager) → Instagram Graph 게시(컨테이너 → FINISHED → media_publish)였다(~2026-12-10 b71fca07까지); Marketing Settings에 전략 문구·기본 링크, Instagram 연결 정보는 Instagram Settings([[doctype-instagram-settings]], Integrations 워크스페이스)에 둔다 [source: repo-git-log-part2 | as-of: 2026-12-10]
- b71fca07: 작성일·게시 예정 시각·게시 시각·미디어 ID 필드와 Scheduled 상태 추가, Marketing Manager 전용 [source: repo-git-log-part2 | as-of: 2026-12-10]

## 사용 안내 위키와 2026-12-10 기능 변화 (Wiki 세션)
- 2026-12-10 [[clea]] 세션 요청(세용님이 영문 소개 메일을 보낼 예정이라 EN 필수)으로 [[session-wiki]]가 `wiki-en/marketing-post`, `wiki-kr/marketing-post`를 만들고 사이드바에 새 그룹 "Marketing"을 넣었다([[eclestra-wiki]]); CN/JP는 나중에 하기로 했다. 지금 있는 기능만 적고 캠페인·예약 게시·리포트(당시 설계 단계)는 빼는 조건이었다. [source: session-wiki | as-of: 2026-12-10]
- 첫 판(06:08 UTC)에 코드로 확인해 더한 내용: 게시된(Posted) 게시물은 삭제할 수 없고, 당시 Approve & Publish 버튼은 Ready for Review 또는 Failed 상태이고 이미지가 있을 때만 보였다. [source: session-wiki | as-of: 2026-12-10]
- 2026-12-10 08:09 기준 위키 EN·KR은 그림 6장·표 14개(어디서/누가, 게시물 만들기 4종, 캠페인, Clea가 만드는 것, 이미지 구성, AI 표시, 캐러셀과 태그, 검토, 승인과 게시, 상태, Facebook/LinkedIn, 설정, FAQ)였다. [source: session-wiki | as-of: 2026-12-10]
- b71fca07(2026-12-10) 변경: Marketing 워크스페이스·DocType은 Marketing Manager(와 System Manager)만 연다(Design Manager / Design User는 더 이상 못 엶); 승인자는 [[doctype-marketing-settings]]의 Approvers 목록, 비어 있으면 모든 Marketing Manager. [source: session-wiki | as-of: 2026-12-10]
- 같은 변경으로 버튼이 Approve로 바뀌어, 승인하면 Scheduled가 되고 게시 시각(기본 한국 시간 18:00)에 올라간다; Publish Now, Back to Review, 자동 승인·즉시 게시 설정, 날짜 칸 Made On / Posting Time / Posted On, 배너 템플릿, 리포트(월간·주간, Send Report Now)가 생겼다; Active [[doctype-social-media-campaign]]은 09:00에 다음 묶음을 스스로 만든다. Send Report Now가 System Manager 전용이라는 설명은 코드로 확인하지 않았다. [source: session-wiki | as-of: 2026-12-10]
- 3차 변경(2026-12-10): 게시물 종류가 Project Showcase, Product Focus(제품 하나; Product 칸 예 Mplus·M1·P81, 비우면 Clea가 고름; Facts = 인용 가능한 사양, 숫자는 여기서만), Insight(AI 이미지), Announcement(직접 넣은 Cover Photo·Facts·Carousel Slides 사진) 4가지가 됐다; Carousel, Photos per Carousel(2~5장), Carousel Slides([[doctype-marketing-post-slide]]), Tag Accounts, Collaborators가 생겼고 캐러셀은 Visible 앨범에서만 만든다. [source: session-wiki | as-of: 2026-12-10]
- 같은 3차 변경: Instagram 본문 마지막 줄이 "link in bio" 안내로 바뀌고 Alt Text가 생겼으며 해시태그가 5개로 줄었다; Copy Text가 Instagram·Facebook·LinkedIn 3종으로 나뉘었고 Instagram에 AI info 표시가 붙는다; 캠페인에 Product Focus Posts와 Carousel 설정이 생겼다. [source: session-wiki | as-of: 2026-12-10]
- 4차 변경(2026-12-10) 이미지 구성(clestra_asia Instagram과 같음): 사진이 전체를 채우고 아래로 어두워지며, 왼쪽에 색 세로 막대(Marketing Settings > Bar Colours를 차례로 사용), 막대 왼쪽에 나라·도시를 위로 쓰고, 왼쪽 위에 흰 CLESTRA 로고, 아래에 Banner Title(대문자)·Banner Text, Pointer; AI 표시는 오른쪽 위다. [source: session-wiki | as-of: 2026-12-10]
- Banner Title, Banner Text, Country / City, Bar Colour, Pointer 중 하나를 고쳐 저장하면 이미지와 모든 슬라이드를 다시 그린다; 슬라이드마다 Title, Text, Pointer가 따로 있다; 예전 게시물은 Regenerate 전까지 옛 띠 그대로다. [source: session-wiki | as-of: 2026-12-10]
- Banner Template: 선택 사항인 1440 × 1800(4:5) PNG로, 막대와 로고 대신 사진 위에 덧그린다(사진 자리는 투명); 나라·제목·글·Pointer는 같은 자리에 Banner Text Colour로 그리며 템플릿이 없으면 항상 흰색, 비우면 clestra_asia 레이아웃이다. 위키에 1080 × 1350으로 적혀 있던 이미지 크기는 코드(`W, H = 1440, 1800`)에 맞춰 고쳤다. [source: session-wiki | as-of: 2026-12-10]
- Marketing Settings에 Photos(사진 연도 제한 3년, 자동 보정), Caption(본문 400자, 이모지 선택), Bar Colours 설정이 있다. [source: session-wiki | as-of: 2026-12-10]
- Infographic 유형(2026-12-10 추가): 사진 없이 흰 배경에 제목, 짧은 설명, 번호 붙은 항목 3~4개를 그린다(clestra_asia "Why meeting rooms need acoustic planning" 게시물과 같은 형식, 오른쪽 아래 남색·주황 삼각형); Infographic Points 칸에 한 줄에 "Label: text" 하나씩, 마지막 줄을 "Source: ..."로 쓰면 아래에 작게 출처가 나오고 고쳐 저장하면 다시 그린다; 숫자는 Facts 칸의 것만 쓰며 캠페인이 만든 Infographic에는 숫자가 없다; Gemini 비용은 없다; 예시 MKT-2026-0007. [source: session-wiki | as-of: 2026-12-10]
- [[doctype-social-media-campaign]]에 Infographic Posts 칸(묶음당 개수)이 생겼다(2026-12-10). [source: session-wiki | as-of: 2026-12-10]
- 위키 "게시물에 쓰는 사진" 절(2026-12-10): 최근 3년 사진만, 앨범 Disclosure가 Visible / Hidden / 빈 값일 때의 차이, 앨범에 사진 4장 이상, photo NAS 폴더 이름 형식과 매일 밤 반영(이 두 가지는 Clea 세션 설명을 따랐고 Wiki 세션이 확인하지 않음). [source: session-wiki | as-of: 2026-12-10]
- 위키 그림은 읽기 전용으로 찍었고 Approve·Publish·Regenerate·Generate(Posts)는 누르지 않는다(실제 Instagram 게시·비용 발생); Access Token 값은 넣지 않고 공유 금지 주의만 적었다. 그림에 실제 프로젝트 이름·사진(P&G Beijing, VISA Korea, Police HQ HK 2024)이 보이며 위키는 로그인한 누구나 볼 수 있다. [source: session-wiki | as-of: 2026-12-10]
- 2026-12-11 Pointer(흰 지시선·링)를 어떤 이미지에도 그리지 않고 Product Focus의 "Show Pointer"(기본 꺼짐)를 켤 때만 그리는 변경에 맞춰 위키의 이미지 구성·Product Focus·Infographic·Carousel Slides·검토·Banner Template 설명을 고치고 그림 2장을 Pointer 없는 MKT-2026-0006으로 바꿨다(그림 8장·표 15개). [source: session-wiki | as-of: 2026-12-11]
- 게시물 이미지 파일 이름이 다시 그릴 때마다 바뀌어(예: `MKT-2026-0006-eb85af.jpg`) 옛 `/private/files/MKT-2026-000N.jpg` 직접 링크는 끊기지만, 위키 그림은 따로 올린 사본(`/files/wiki-mkt-*.png`)이라 영향이 없었다(2026-12-11 전체 위키 조회). [source: session-wiki | as-of: 2026-12-11]
- 2026-12-11 위키 EN·KR에 "Clea 채팅으로 요청"(Ask Clea in a chat) 절을 넣었다: 채팅으로 게시물(Project Showcase, Product Focus, Insight, Infographic)·캠페인 만들기와 승인을 요청할 수 있고 Announcement는 사진을 올려야 해서 폼에서 만든다; Clea는 Confirm / Cancel 카드만 보여 주고 Confirm 전에는 아무 일도 하지 않으며, 준비 뒤 게시물이 바뀌면 카드가 실패한다; 본인 권한으로 실행돼 Clestra Bot User와 Marketing Manager 역할이 필요하고 승인은 승인자만, 답 한 번에 약 $0.004~0.03. 그림은 실제 채팅 없이 화면에만 예시 메시지·카드를 그려 찍었다(그림 9장·표 16개). [source: session-wiki | as-of: 2026-12-11]
- Clea 세션은 Clea 위키 페이지에도 넣어 달라고 했지만 Clea 전용 위키 페이지는 4개 언어 어디에도 없어 Marketing Post 쪽에만 넣었다; Clea 페이지를 새로 만들지는 사용자 결정 대기(2026-12-11). [source: session-wiki | as-of: 2026-12-11]

## Chris 피드백과 회신 (2026-12-11)
- [[chris-lai]]가 도구를 시험하고 의견을 보냈고, 세용님 지시로 회신을 썼다: AI-edited 표시는 SNS의 AI 생성 콘텐츠 규제 강화에 맞추려 붙였으며 빼거나 작게 할 수 있다(Gilles와 검토 요청). [source: session-clea | as-of: 2026-12-11]
- 특정 프로젝트 선택은 Project Photos 앨범-프로젝트 연결 작업([[project-match]])과 관련이 있다: 홍콩은 앨범 155개 중 5개만 연결돼 있고, CRA 앨범(사진 136장)은 프로젝트 연결·공개 여부가 없어 쓰지 못했다. [source: session-clea | as-of: 2026-12-11]
- 결정(회신에 명시): 고객 기밀을 존중해 홍콩 프로젝트 게시물은 앨범 공개가 확인돼도 업종과 도시만 쓰고 고객명은 쓰지 않는다(코드 변경 필요, 2026-12-11 미구현). [source: session-clea | as-of: 2026-12-11]
- Facebook 자동 게시도 가능하고 LinkedIn도 가능하지만 먼저 Instagram 게시를 검토한다; eClestra는 아직 Facebook에 게시할 수 없고 새 코드와 Facebook Page 접근 토큰이 필요하다. [source: session-clea | as-of: 2026-12-11]
- Chris 제안(미반영): 맞는 사진이 없으면 다른 나라 프로젝트를 쓰지 말고 그렇다고 알릴 것. [source: session-clea | as-of: 2026-12-11]

## 알려진 문제(2026-12-15 인계 시점)
- 함께 다시 만든 게시물들의 막대 색이 같아진다. [source: session-marketing | as-of: 2026-12-15]
- MKT-2026-0003에서 회의실 예약 패널 사진이 주인공이 됐다. [source: session-marketing | as-of: 2026-12-15]
- 게시물마다 첫 문장이 비슷하다. [source: session-marketing | as-of: 2026-12-15]
- [[chris-lai]]에게 약속한 "HK 프로젝트는 고객명 없이 업종+도시만" 규칙이 아직 구현되지 않았다. [source: session-marketing | as-of: 2026-12-15]
