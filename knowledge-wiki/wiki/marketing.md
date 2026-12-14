# 마케팅 (Marketing Post · Social Media Campaign · Instagram)

> **요약** eClestra 안에서 Instagram 게시물을 만들고 승인·게시한다. 텍스트·사진 선택은 Claude API, AI 이미지는 Google Gemini로 처리하고, 게시는 Meta API로 한다. 기능 전체는 Clea 세션 소유다.
> Clea 채팅으로도 캠페인·게시물·승인을 요청할 수 있지만, Clea는 **확인 카드만** 만들고 사용자가 Confirm해야 본인 권한으로 실행된다.
> 2026-12-14 기준 Instagram 토큰이 회사 계정에 접근하지 못해 **승인해도 게시가 실패**한다(새 토큰 입력 대기). 사진 사용 규칙은 [프로젝트 사진](#project-photo)에 있다.

## 구성과 권한

| 구성 | 내용 |
|---|---|
| 메뉴 | Marketing 워크스페이스 `/app/marketing` > Social Media(Marketing Post, Marketing Settings, Social Media Campaign) |
| DocType | Marketing Post, Marketing Post Slide(child), Marketing Settings, Social Media Campaign, Marketing User |
| Instagram Settings | Single(2026-12-10). 숫자 계정 ID와 토큰. Marketing Settings에 있던 Instagram 칸 3개를 옮겨 옴. `/app/integrations`(Integrations 워크스페이스, System Manager) |
| AI 이미지 | AI Image Generation / AI Image Result(child) 등 3개 doctype(2026-12-07 ~ 08) |
| 예약 작업 | Scheduled Job Type 3개 |
| Role | Marketing Manager(Custom DocPerm 6개 doctype) |
| 소유 세션 | Clea(Marketing Post, Social Media Campaign, Instagram, AI Image Generation, Clea bot) |

- 권한: Marketing Manager와 System Manager만 쓴다. Marketing Settings의 Approvers 목록이 비어 있으면 모든 Marketing Manager가 승인할 수 있다.
- Clea 채팅으로 마케팅 동작을 쓰려면 Clestra Bot User + Marketing Manager가 필요하고, 승인은 승인자만 한다. Division Manager (Marketing) Role Profile에 Clestra Bot User가 들어 있다(2026-12-11). 역할 체계는 [계정·권한·HR](#permissions).
- 마케팅 기능은 Claude Code 세션이 아니라 **Claude API**로 처리한다. 세션 위임은 매번 세용님 승인이 필요하고, 느리고, 세션이 켜져 있어야 하고, 비싸서 기각했다(2026-12-11).

## 게시물 종류

| 종류 | 내용 | 1건 비용(2026-12-11) |
|---|---|---|
| Project Showcase | 프로젝트 사진 중심 | 약 $0.07(후보 20장) |
| Product Focus | 제품 소개. Product, Facts 입력. Show Pointer 기본 해제(2026-12-11) | |
| Insight | 주제형 글 + Gemini AI 이미지 | 약 $0.09(AI 이미지 약 $0.05 포함) |
| Infographic | 2026-12-10 추가. Infographic Points를 "Label: text" 줄로, 마지막 줄 "Source:" | 약 $0.04(추정) |
| Announcement | 사진 업로드가 필요해 **폼에서만** 생성(Clea 채팅 불가) | 약 $0.05(추정) |

- 공개 미확인(NC) 앨범 사진을 AI 편집해 쓰는 게시물은 Opus + Gemini로 약 $0.12.
- 샘플: MKT-2026-0001(P&G Beijing), 0002(AI 이미지), 0005(VISA Korea 캐러셀), 0006(Police HQ, HK 2024), 0007(Infographic).

## 게시물 상태 흐름

```
Draft → Generating → Ready for Review → Approved → Scheduled → Publishing → Posted
                                                                        ↘ Failed
```

1. Generate로 본문·이미지를 만든다(Generating → Ready for Review).
2. 검토자가 Approve하면 Scheduled가 된다. 게시 시각은 기본 18:00 KST이거나 "Right after approval".
3. 게시 시각에 Publishing → Posted. 실패하면 Failed.
- 버튼: Publish Now, Back to Review. 날짜 필드: Made On / Posting Time / Posted On.

## 캠페인 (Social Media Campaign)

| 항목 | 값 |
|---|---|
| Status | Active / Paused / Ended |
| Frequency | Once / Weekly / Monthly |
| 세트당 개수 | 기본 2+1 |
| 구성 옵션 | Product Focus Posts, Infographic Posts, Carousel |
| 실행 | Generate Posts 버튼, 자동 실행 09:00 |

- 주 3회 게시 기준 AI 비용은 월 약 $1이다.

## 이미지·본문 규격

### 이미지는 eClestra가 레이아웃을 그린다

- 크기 1440×1800(4:5). Banner Template PNG도 1440×1800.
- 레이아웃: Rajdhani 글꼴, 색 막대, CLESTRA 로고, Banner Title / Banner Text, Country / City, 오른쪽 위 AI 표시.
- **이미지 위 글자는 AI가 그리지 않는다.** eClestra가 색 막대·도시·제목 폰트·로고를 그리므로 철자가 틀리지 않는다.
- Carousel은 2~5장이며 Visible 앨범만 쓴다.
- 폼 옵션: Photo Age Limit(기본 3년), Auto Enhance.

### 본문

| 항목 | 규칙 |
|---|---|
| caption | 400자, 끝에 "Click link in bio…" 링크 안내 문구 |
| 해시태그 | 5 + 5 |
| Alt Text | 있음 |
| Tag Accounts / Collaborators | Collaborators 3명까지 |
| Copy Text | Instagram / Facebook / LinkedIn용 복사 텍스트 |

### 파일 저장 규칙

- 파일 이름에 해시를 붙인다(`MKT-2026-0006-eb85af.jpg`처럼 `<stem>-<hash6>.<ext>`). Private file 응답이 `Cache-Control: private,max-age=3600,stale-while-revalidate=86400`이라, 같은 이름으로 다시 만들면 브라우저가 예전 이미지를 보여 준다.
- Frappe File insert는 `.jpg`를 quality 75로 재인코딩한다. 그래서 디스크에 직접 쓴 뒤 File을 insert한다(`_save_file`, `flags.copy_from_existing_file=True`, `file_url`·`content_hash` 지정).
- 큰 이미지(1920px 미리보기)를 게시물에 저장하고, NAS 원본은 받지 않는다.

## Instagram 게시 규격 (Meta API)

| 항목 | 규격 |
|---|---|
| 형식 | JPEG, 8MB 이하 |
| 비율 | 4:5 ~ 1.91:1(3:4는 API가 허용하지 않음) |
| 너비 | 320 ~ 1440 → eClestra는 1440×1800(4:5) 사용 |
| 프로필 그리드 | 3:4라서 4:5 이미지는 좌우 45px씩 잘려 보임 |
| 게시 한도 | API 게시 24시간에 100건 |
| 계정 ID | Instagram Settings에 이름이 아니라 **숫자 ID** 입력 |

- 토큰은 사용자가 Instagram Settings 화면에 직접 입력한다. 채팅으로 받거나 위키·로그에 남기지 않는다([보안 원칙](#security)).
- Facebook·LinkedIn은 복사 텍스트만 있고 게시 코드는 아직 없다.

## 사진은 프로젝트 사진 규칙을 따른다

- 사진 선택기는 Project Photo에서 Visible 앨범부터 고른다. NC 앨범은 AI 편집 1장만·고객명 없이, Hidden·내부용 앨범 제외, 2024년 이후 사진, 앨범 4장 이상. 전체 규칙과 근거는 [프로젝트 사진](#project-photo)의 "마케팅에 쓸 수 있는 사진 규칙".
- 공개 미확인 앨범 사진에는 "AI-edited image" 라벨을 붙인다. 라벨 크기·제거는 검토 중(아래 미결).
- 썸네일·미리보기는 `nas.py`의 `cached_thumb`, `get_thumb(..., "large")`로 가져온다. NAS가 응답하지 않으면 그 사진은 건너뛴다.
- 매일 밤 NAS에서 새 사진을 가져온다. NAS 폴더 이름 규칙 "Project, City Year (Products)".

## Clea 채팅으로 마케팅 동작 요청하기 (2026-12-11 도입)

1. 사용자가 `/app/clea`에서 자연어로 요청한다. 예: "자연광과 집중을 주제로 Insight 게시물 만들어 줘", "MKT-2026-0007 승인해 줘".
2. Clea가 `propose_campaign` / `propose_post` / `propose_approval` 도구를 부르면 **Pending Action과 카드만** 생긴다. 실제 문서는 만들지 않는다.
   - 카드 문구(할 일, 비용, 게시 시각)는 모델이 아니라 서버가 확인한 값으로 쓴다.
3. 사용자가 **Confirm**을 누르면 `api.confirm_action` → `marketing.apply()`가 **요청자 권한으로** 실행된다. Cancel을 누르면 Cancelled.
   - 본인 카드이고 Pending 상태일 때만 실행된다.
   - 승인 카드는 준비 뒤 게시물이 바뀌었으면(`modified` 비교) 실패한다.
4. Approve가 끝나면 게시 시각(18:00)에 Instagram에 게시된다.

- 비용: 마케팅 요청 1회 답 $0.004 ~ 0.03(Clea 채팅은 Claude Sonnet 5.5).
- 대화 기록을 모델에 넘길 때 카드 상태를 `[Card under this answer: <action>, <status> (<name>)]` 줄로 넣어 같은 카드를 다시 만들지 않게 한다(`runner._cards`).
- 2026-12-11 Clestra Bot Settings 허용 doctype에 Marketing Post와 Social Media Campaign을 추가했다.
- 입력창 안내문: "Clea can also prepare Instagram posts, campaigns and approvals: nothing runs until you press Confirm."

### Clestra Bot Pending Action 필드

| 필드 | 값 |
|---|---|
| `conversation`, `message` | 원 대화·메시지(Link) |
| `action` | Create Campaign / Create Post / Approve Post |
| `status` | Pending / Done / Cancelled / Failed |
| `summary`, `payload`(JSON) | 카드 내용 |
| `result_doctype`, `result_name` | 만든 문서(Dynamic Link) |
| `error` | 실패 사유 |

- autoname hash, System Manager만 읽기. Clea 일반 동작은 [Clea·AI](#clea-ai).

## 리포트

- 월간/주간 마케팅 리포트, "Send Report Now" 버튼.

## AI 비용·모델 (2026-12-11 실측·추정)

| 항목 | 모델 | 비용 |
|---|---|---|
| 텍스트·사진 선택 | Claude Opus 5.5(Claude API, $4/$20 per MTok) | Showcase 약 $0.07 |
| NC 앨범(AI 편집 포함) | Opus + Gemini | 약 $0.12 |
| Insight | — | 약 $0.09 |
| Infographic / Announcement | — | 약 $0.04 / $0.05(추정) |
| AI 이미지 | Google Gemini nano-banana-2.1(2K) | $0.0504/장 |
| Clea 채팅 | Claude Sonnet 5.5($2/$10) | 마케팅 요청 $0.004 ~ 0.03, 30답 평균 $0.13 |
| 기존 게시물 5건 재생성 | | $0.38(2026-12-11), 사진 선택 개선 후 $0.39 |

- Anthropic·Gemini API 키와 Instagram 토큰은 DB Password 필드에 있으며 출력하지 않는다.

## AI 이미지 (Gemini)

- AI Image Generation 1단계 패키지는 Photo 세션이 설치(`13de1041`)한 뒤 2026-12-07 Clea 세션으로 넘겼다(보드 105, 세용님 "이 건은 Clea 세션에서 진행할게요").
- 2026-12-08: 사진 1,000장 + POD 53장 분석으로 AI 이미지 옵션 4가지(회의실 구성, POD 크기·환기, 촬영 시점, 문 색 12색)를 제안했고 세용님이 모두 채택했다.

## 테스트·위키 촬영 때 금지 사항

- Instagram 실제 게시 금지.
- Confirm 카드 누르기 금지(Cancel하거나 화면에만 그려서 찍는다).
- Marketing Post에서 Approve / Publish / Generate / Regenerate 누르기 금지.
- 사용자 없이 Gemini 크레딧 사용 금지.
- 운영 DB에서 봇 테스트 스위트 실행 금지(Settings를 덮어쓰고 커밋함). 승인자 알림은 mute한다.
- 위키 스크린샷은 값을 예시로 바꾸고 빨간 배지 "예시 값 (실제 자료 아님)"을 붙인다. 파일 이름 `wiki-mkt-*.png`.

## 위키 `marketing-post` 페이지

- 2026-12-10 EN·KR 신설(`eclestra.com/wiki-kr/marketing-post`), CN·JP는 나중에 만든다. 사이드바 그룹 "Marketing".
- 내용: 메뉴, Instagram Settings(토큰은 넣지 않음), 권한, 게시물 종류, 상태, 캠페인, 이미지, 본문, 사진 규칙, 리포트.
- 2026-12-11 "Clea 채팅" 절을 추가했다. 위키 운영 규칙은 [기존 eClestra 위키](#wiki-existing).

## 로고 (eClestra FreshMint)

2026-12-09 eClestra 로고와 파비콘을 FreshMint 로고로 바꿨다. 설정 방법과 코어 수정은 [서버·배포 운영](#server-ops).

| Website Settings 필드 | 파일 |
|---|---|
| `app_logo` | `/files/eClestra_logo_A_FreshMint.svg` |
| `favicon` | `/files/eClestra_logo_A_FreshMint_192px.png` |
| `banner_image` | `/files/eClestra_lockup_1_horizontal.svg` |
| `splash_image` | `/files/eClestra_logo_A_FreshMint_150px.png` |
| apple-touch-icon | `/files/eClestra_apple_touch_180.png`(흰 바탕 민트 막대, 180px) |

- 로그인 전에도 보여야 하므로 공개 `/files/` 사본을 쓰고 원본은 private에 둔다. 공개 SVG에는 width/height(1080×1080)를 넣어야 navbar에서 0×0으로 그려지지 않는다.
- 레터헤드·인쇄 서식·메일 서명과 마케팅 이미지의 회사 "CLESTRA" 로고는 eClestra 로고와 별개이며 바꾸지 않았다.
- 브랜드 색상 코드 정의는 기록에 없다.

## 결정 이력

- 2026-12-07 — AI Image Generation(Gemini) 작업을 Photo 세션에서 Clea 세션으로 이관 — 세용님 지시
- 2026-12-08 — AI 이미지 옵션 4가지 채택 — 사진 1,000장 + POD 53장 분석 결과
- 2026-12-09 — 게시 사진은 Visible 앨범 먼저, NC 앨범은 AI 편집 1장·고객명 없이 — 세용님 결정
- 2026-12-09 — eClestra 로고·파비콘을 FreshMint로 교체 — 이 과정에서 코어 파일 2곳을 고쳐 "코어 수정 목록"에 기록
- 2026-12-10 — 게시 사진은 2024년 이후로 제한 — 세용님 결정
- 2026-12-10 — Instagram 설정을 Marketing Settings에서 Instagram Settings(Single)로 분리, Infographic 종류 추가, `marketing-post` 위키 EN·KR 신설
- 2026-12-11 — Clea 채팅에 마케팅 3기능(캠페인·게시물·승인) 추가, Claude Code 세션 위임 방식 기각 — 요청자 권한 실행, 서버 접근 없음, Confirm 필수, 저비용
- 2026-12-11 — 마케팅 이미지는 고유 파일명으로 저장하고 JPEG 재인코딩 우회 — 브라우저 캐시로 예전 이미지가 보였고 quality 75로 화질 저하
- 2026-12-11 — Product Focus의 Show Pointer 기본 해제, Clea 허용 doctype에 Marketing Post·Social Media Campaign 추가

## 미결 사항

- [ ] 2026-12-11 — Instagram 토큰이 회사 Instagram 계정에 접근하지 못함(Meta 400). 세용님이 Meta Business Settings에서 게시용 시스템 사용자에 회사 IG 자산을 할당하고 새 토큰을 Instagram Settings에 입력한 뒤, 읽기 전용 점검(`GET /{id}?fields=username`, `/{id}/content_publishing_limit`). 그전까지 승인해도 게시 실패 — Waiting on Seyong (보드 #Clea)
- [ ] 2026-12-11 — Marketing/Clea 변경 미커밋(`marketing_post`, `marketing_settings`, `social_media_campaign`, `marketing_post_slide`, `fonts/rajdhani`, `clestra_bot/*`, `page/clea`), 봇 브랜치 미러 필요 — 커밋 승인 대기 (보드 #Clea)
- [ ] 2026-12-11 — Chris 피드백 반영 범위: HK 고객명 비공개(코드 변경 필요), AI-edited 라벨 크기·제거(Gilles와 검토), Clea 카드에 album 필드, 맞는 사진이 없을 때 알림, Facebook·LinkedIn 게시 코드 없음, 막대 색 반복, 첫 문장이 서로 비슷함 — Waiting on Seyong (보드 #topic 113)
- [ ] 2026-12-11 — `marketing-post` 위키 CN·JP 번역 — 미작성 (보드 #Wiki)
- [ ] 2026-12-11 — Clea 전용 위키 페이지(4개 언어 모두 없음) 생성 여부 — 세용님 결정 대기
- [ ] 2026-12-09 — "내부용" 앨범 2개가 숨김 처리되지 않음(마케팅은 이름 필터로 제외 중) — [프로젝트 사진](#project-photo) 참고

## 관련 페이지

- [프로젝트 사진](#project-photo) — 사진 사용 규칙, NAS 연동
- [Clea·AI](#clea-ai) — Clea 채팅 동작 원칙, Pending Action
- [계정·권한·HR](#permissions) — Marketing Manager, Clestra Bot User
- [보안 원칙](#security) — 토큰·키 처리
- [서버·배포 운영](#server-ops) — 로고 설정·코어 수정
- [기존 eClestra 위키](#wiki-existing) · [결정 로그](#decisions) · [미결 사항](#open-issues)

## 출처

- 세션 "Clea" — 2026-12-11 ~ 2026-12-14(2026-11-19 ~ 12-11 초반은 요약으로만 반영)
- 세션 "Wiki" — 2026-12-10 ~ 2026-12-14(`marketing-post` 위키)
- 세션 "Photo" — 2026-12-07 ~ 2026-12-11(사진 사용 규칙, AI 이미지 이관)
- 세션 "eClestra Main" — 2026-12-03 ~ 2026-12-14(로고·파비콘, Role Profile)
- 아티팩트 A2 "이번 주 세션 보드별 정하실 주제" — https://claude.ai/artifact/EfQY1qHnYkkKyPp1PYMMnd — 2026-12-14
