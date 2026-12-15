---
name: doctype-marketing-post
description: Marketing Post. eClestra에서 SNS(Instagram) 게시물 이미지·문구를 만들고 승인·예약 게시하는 DocType
aliases: ["Marketing Post", "marketing_post", "마케팅 포스트", "SNS 게시물"]
metadata:
  type: doctype
---
## 담당·구성
- 담당 세션은 [[session-clea]]였다(~2026-12-15까지); 2026-12-15부터 [[session-marketing]]이 맡는다. [source: session-marketing | as-of: 2026-12-15]
- 관련 DocType: [[doctype-marketing-post-slide]], [[doctype-social-media-campaign]], [[doctype-marketing-settings]], [[doctype-instagram-settings]]; 이미지 글꼴은 `public/fonts/rajdhani`(Rajdhani). [source: session-marketing | as-of: 2026-12-15]
- 이름 예: MKT-2026-0003 (MKT-연도-번호 형식). [source: session-marketing | as-of: 2026-12-15]
- 게시물 종류에 Infographic 등이 있으며 [[clea]]의 `clestra_bot/marketing.py`가 이 종류를 쓰고 `_can_approve`, `_settings`, `_next_posting_time` 함수를 호출한다. [source: session-marketing | as-of: 2026-12-15]
- 2026-12-15 시점 `marketing_post/`(js·json·py) +683줄 규모 변경이 커밋되지 않은 채 운영에 반영돼 있었다. [source: session-marketing | as-of: 2026-12-15]

## 사진 출처
- NAS 사진은 [[session-photo]] 소유 `project_photo/nas.py`를 통해서만 가져온다: 후보 20장을 Claude에게 보여 줄 때 480px 캐시 썸네일(`nas.cached_thumb`), 고른 사진·캐러셀에는 1920px(`nas.get_thumb(..., "large")`), 원본(`nas.open_original`)은 쓰지 않는다([[synology-nas]]). [source: session-marketing | as-of: 2026-12-15]

## 게시(Instagram)
- 게시 대상은 [[instagram]] 계정(clestra_asia 등)이며, 2026-12-15 시점 Meta가 저장 토큰의 모든 요청을 "API access blocked"로 막아 승인해도 게시가 실패하는 상태다. [source: session-marketing | as-of: 2026-12-15]

## 이미지 색
- Marketing Post 이미지의 세로 막대 색은 Instagram clestra_asia 게시물에서 잰 값(#EF9966, #83CAC2 등)이다. [source: session-marketing | as-of: 2026-12-15]
- 이 값은 [[clestra-brand-guide]] 값(Orange #E5A76D, Green #97C7BF)과 조금 달라, 가이드 값으로 바꿀지 유지할지 세용님 결정 대기다(2026-12-15). [source: session-marketing | as-of: 2026-12-15]

## 알려진 문제(2026-12-15 인계 시점)
- 함께 다시 만든 게시물들의 막대 색이 같아진다. [source: session-marketing | as-of: 2026-12-15]
- MKT-2026-0003에서 회의실 예약 패널 사진이 주인공이 됐다. [source: session-marketing | as-of: 2026-12-15]
- 게시물마다 첫 문장이 비슷하다. [source: session-marketing | as-of: 2026-12-15]
- [[chris-lai]]에게 약속한 "HK 프로젝트는 고객명 없이 업종+도시만" 규칙이 아직 구현되지 않았다. [source: session-marketing | as-of: 2026-12-15]

## 게시물 종류·생성 방식 (Clea 세션, 2026-12-11)
- Post Type: Project Showcase, Product Focus, Insight, Infographic, Announcement. Announcement는 직접 올린 사진과 사실로 만들며 Clea 카드로는 만들 수 없다. [source: session-clea | as-of: 2026-12-11]
- 사용법: Post Type을 고르고 Topic을 넣어 저장하면 약 1분 안에 게시물이 준비된다; 모든 게시물은 승인을 기다리고, 승인되면 게시 시각(18:00)에 Instagram에 올라간다. [source: session-clea | as-of: 2026-12-11]
- 생성 구조: Claude(Opus 5.5, Claude API)가 프로젝트와 사진(앨범에서 최대 20장 검토)을 고르고 메시지·제목·캡션·해시태그·이미지 설명을 쓴다; Nano Banana(Google Gemini nano-banana-2.1)가 AI 이미지와 AI 편집을 만든다; eClestra가 clestra_asia 레이아웃(색 막대, 도시, clestra.com 제목 글꼴의 제목, 로고)으로 최종 이미지를 그려 글자 철자가 항상 맞다. [source: session-clea | as-of: 2026-12-11]
- 기준 자료: Marketing Settings의 전략, Clestra Asia 소셜 미디어 계획과 승인된 게시물, clestra_asia Instagram 계정(레이아웃·캡션 스타일·해시태그), [[clestra-vademecum]](FR Rev2)의 브랜드 메시지, clestra.com 제품명·링크. [source: session-clea | as-of: 2026-12-11]
- 숫자를 지어내지 않는다: STC·dB 같은 수치는 사용자가 준 사실에서만 쓰며, AI가 만들거나 편집한 이미지는 항상 그렇게 표시한다. [source: session-clea | as-of: 2026-12-11]
- 사진 규칙: 최근 3년 사진만 쓴다; Hidden 앨범은 쓰지 않는다; 공개가 확인되지 않은 앨범(NC)은 AI 편집(배경·색·로고 변경) 뒤에만 쓰고 고객명을 밝히지 않으며 "AI-edited image" 표시를 단다. [source: session-clea | as-of: 2026-12-11]
- 사진 선택 기준(2026-12-11 세용님 "좀 더 화려하거나 모던한 느낌"): 후보 CANDIDATES를 12장에서 20장으로 늘리고, PICK 문구를 "디자인 잡지 표지감"의 현대적 공간·파티션/유리/도어가 주인공·강한 원근·유리 겹침·과감한 색 등으로 바꾸고 평범한 복도·빈 방·간판·공사 현장은 피하게 했다. [source: session-clea | as-of: 2026-12-11]
- Project Album 필드로 특정 앨범을 지정해 게시물을 만들 수 있다(Clea 카드에는 앨범 필드가 없음, 2026-12-11 기준). [source: session-clea | as-of: 2026-12-11]
- 예시 게시물: MKT-2026-0001(자사 게시 형식 기반, AI가 사진·문구·배치 선택), MKT-2026-0002(이미지부터 문구까지 AI 생성), MKT-2026-0007(AI 인포그래픽), MKT-2026-0009(일본 Palantir 앨범, NC라 AI 편집·고객명 없음). [source: session-clea | as-of: 2026-12-11]

## 이미지 규격·파일 (Clea 세션, 2026-12-11)
- 이미지는 1440×1800(4:5)으로 Instagram API 최대이며 3:4는 API가 허용하지 않는다; 프로필 그리드는 3:4라 4:5 이미지는 1440 폭에서 좌우 45px씩 잘려 보인다. [source: session-clea | as-of: 2026-12-11]
- 지시선(pointer) 규칙(2026-12-11 세용님): 모든 이미지에서 지시선(리더선·링)을 빼고, Product Focus에서 새 체크박스 `show_pointer`("Show Pointer", 기본 0)를 켠 경우에만 그린다; callout_style·callout_x/y는 이 조건에서만 보인다. [source: session-clea | as-of: 2026-12-11]
- 브라우저 캐시 때문에 옛 이미지가 보이던 문제(같은 파일 이름 재사용)를 `_attach`에서 파일 이름에 무작위 6자 접미어를 붙여 고치고 모든 게시물 이미지를 다시 그렸다. [source: session-clea | as-of: 2026-12-11]
- Frappe File insert가 .jpg를 품질 75로 다시 인코딩하는 문제를 `_save_file`(EXIF 없으면 디스크에 직접 쓰고 `copy_from_existing_file`·content_hash로 File 등록)로 피했다(세용님 "Clea 이미지만 다시 저장되지 않게"). [source: session-clea | as-of: 2026-12-11]
- MKT-2026-0001~0005를 현재 기준으로 다시 생성하는 데 $0.38, 사진 선택 개선 후 프로젝트 게시물 재생성에 $0.39가 들었다. [source: session-clea | as-of: 2026-12-11]

## 비용 (2026-12-11 실측·추정)
- Project Showcase·Product Focus(실사진 3장 캐러셀) 약 $0.07, 미확인 앨범(AI 편집) 약 $0.12, Insight(AI 이미지) 약 $0.09, Infographic 약 $0.04(추정), Announcement 약 $0.05(추정), Clea에 준비 요청 약 $0.01~0.03 + 게시물 비용; 이미지 글자 편집·게시·월간 보고는 무료. 주 3건이면 월 약 $1. [source: session-clea | as-of: 2026-12-11]

## 접근 권한·소개 메일 (2026-12-11)
- Marketing Post·Social Media Campaign·Marketing Settings 사용과 게시물 승인은 Marketing Manager 4명(Gilles, Chris, Jenny, Jung-min)이 할 수 있다. [source: session-clea | as-of: 2026-12-11]
- 세용님이 직원들에게 보낼 영문 소개 메일 "Introducing the Clestra Asia AI marketing tool"을 Clea 세션이 썼다(첫 결과 링크, 사용법, Ask Clea, 권한, 사진 규칙, 별도 메일로 소개할 AI Image Generation 도구, 동작 방식, 비용표, 사용 안내 위키 링크). [source: session-clea | as-of: 2026-12-11]
- 사용 안내 위키: `/wiki-en/marketing-post`, Clea 요청 절 `#ask-clea-in-a-chat`. [source: session-clea | as-of: 2026-12-11]

## Chris 피드백과 회신 (2026-12-11)
- [[chris-lai]]가 도구를 시험하고 의견을 보냈고, 세용님 지시로 회신을 썼다: AI-edited 표시는 SNS의 AI 생성 콘텐츠 규제 강화에 맞추려 붙였으며 빼거나 작게 할 수 있다(Gilles와 검토 요청). [source: session-clea | as-of: 2026-12-11]
- 특정 프로젝트 선택은 Project Photos 앨범-프로젝트 연결 작업([[project-match]])과 관련이 있다: 홍콩은 앨범 155개 중 5개만 연결돼 있고, CRA 앨범(사진 136장)은 프로젝트 연결·공개 여부가 없어 쓰지 못했다. [source: session-clea | as-of: 2026-12-11]
- 결정(회신에 명시): 고객 기밀을 존중해 홍콩 프로젝트 게시물은 앨범 공개가 확인돼도 업종과 도시만 쓰고 고객명은 쓰지 않는다(코드 변경 필요, 2026-12-11 미구현). [source: session-clea | as-of: 2026-12-11]
- Facebook 자동 게시도 가능하고 LinkedIn도 가능하지만 먼저 Instagram 게시를 검토한다; eClestra는 아직 Facebook에 게시할 수 없고 새 코드와 Facebook Page 접근 토큰이 필요하다. [source: session-clea | as-of: 2026-12-11]
- Chris 제안(미반영): 맞는 사진이 없으면 다른 나라 프로젝트를 쓰지 말고 그렇다고 알릴 것. [source: session-clea | as-of: 2026-12-11]
## DocType 정의 (repo 기준)
- `Marketing Post`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `MKT-.YYYY.-.####`, title_field `topic` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Marketing Manager, System Manager; DocType 설명은 "Project Photo 또는 AI 이미지로 만든 소셜 미디어 게시물(이미지+캡션)이며 승인 후 Instagram에 게시된다" [source: repo-doctypes | as-of: 2026-12-14]
## 필드 (repo 기준)
- 필드 27개; 필수(*): `post_type`(Project Showcase / Insight — 2026-12-14 repo head 선택지는 이 둘뿐) [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project-references]]: `album` ("Project Album"); [[doctype-project-photo]]: `project_photo`; [[doctype-social-media-campaign]]: `campaign`; [[doctype-user]]: `approved_by` [source: repo-doctypes | as-of: 2026-12-14]
- `status` 값: Draft / Generating / Ready for Review / Approved / Scheduled / Publishing / Posted / Failed [source: repo-doctypes | as-of: 2026-12-14]
- 내용 필드: topic, headline·subline(배너), caption, link(웹사이트), instagram_hashtags, linkedin_hashtags, image·source_image(Attach Image), crop_x, image_prompt, selection_note("Why This Photo"), ai_label, preview(HTML) [source: repo-doctypes | as-of: 2026-12-14]
- 기록 필드: approved_on, generated_on("Made On"), scheduled_for("Posting Time"), posted_on, instagram_url, instagram_media_id, error_message [source: repo-doctypes | as-of: 2026-12-14]

## hooks.py 스케줄러 (2026-12-14 main 5e52238b 기준)
- scheduler_events cron `"*/5 * * * *"`(5분마다)에 `marketing_post.publish_due`가 등록돼, 게시 시각(Marketing Settings의 Posting Time)이 된 승인 게시물을 Instagram에 올린다 [source: repo-hooks | as-of: 2026-12-14]
- scheduler_events cron `"0 9 * * *"`(매일 09:00)에 `marketing_post.send_scheduled_report`가 등록돼 Marketing Settings 리포트(매월 1일 / 매주 월요일)를 보낸다 [source: repo-hooks | as-of: 2026-12-14]
