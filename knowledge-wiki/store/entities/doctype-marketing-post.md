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
