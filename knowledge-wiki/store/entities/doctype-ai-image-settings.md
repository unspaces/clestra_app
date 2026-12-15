---
name: doctype-ai-image-settings
description: AI Image Settings. AI 이미지 생성(Gemini)의 API 키 자리·모델 id·해상도별 단가·기본값을 두는 Single 설정 DocType. 키·단가가 들어가야 실제 생성이 돈다
aliases: ["AI Image Settings", "ai_image_settings"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `AI Image Settings`는 Clestra App 모듈(폴더 `clestra_app`)의 Single(issingle) 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-ai-image-generation]]에서 쓰인다 [source: session-photo-part2 | as-of: 2026-12-07]

## 필드
- Gemini([[nano-banana]]) API 키, 모델 id(기본값 `gemini-nano-banana-2.1`, 미검증), 2K·4K 단가, 기본 해상도(2K)를 둔다 [source: session-photo-part2 | as-of: 2026-12-07]
- 필드 11개; 필수(*): `model` [source: repo-doctypes | as-of: 2026-12-14]
- `model` 선택지: gemini-nano-banana-2.1 / gemini-3.1-flash-image; `default_resolution`: 1K/2K/4K; `default_aspect_ratio`: 16:9/3:2/4:3/1:1/3:4/9:16 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: api_key:Password, timeout_seconds:Int, max_reference_images:Int, input_price_per_mtok:Float("Input Price per 1M Tokens (USD)"), image_price_1k/2k/4k:Float(이미지당 USD), base_rules:Long Text [source: repo-doctypes | as-of: 2026-12-14]

## 권한
- 권한은 System Manager만이었다(~2026-12-10까지: b71fca07 "Marketing Manager 전용" 커밋이 ai_image_settings.json을 바꿨고, 2026-12-14 repo JSON 역할은 Marketing Manager·System Manager — 아래 repo 기준 줄) [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-14 repo head 기준 권한 역할은 Marketing Manager, System Manager다(2026-12-07 기록의 "System Manager만"에서 Marketing Manager가 더해짐) [source: repo-doctypes | as-of: 2026-12-14]

## 변경 이력 (repo-git-log-part2)
- f22c9320: model Select + 모델별 단가 자동 입력(Google AI Studio 단가표) [source: repo-git-log-part2 | as-of: 2026-12-07]

## 대기 작업
- API 키 입력·모델 id 확인·단가 입력은 보드 105번 주제로 [[seyong]] 대기 [source: session-photo-part2 | as-of: 2026-12-07]
