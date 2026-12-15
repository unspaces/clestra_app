---
name: doctype-ai-image-generation
description: AI Image Generation. 파티션 벽 3D 모델(GLB) 화면 캡처와 옵션으로 Gemini에 실사 이미지를 생성시키는 DocType(1단계 패키지)
aliases: ["AI Image Generation", "AI 이미지 생성", "AI 이미지 생성(Gemini)", "AIIMG", "ai_image_generation"]
metadata:
  type: doctype
---
## 패키지·구성
- `eClestra_ai_image_package.zip` + `INSTALL.md`로 받은 1단계 패키지; 새 doctype 5개: AI Image Settings([[doctype-ai-image-settings]]), AI Image Product([[doctype-ai-image-product]]), AI Image Reference, AI Image Result, AI Image Generation [source: session-photo-part2 | as-of: 2026-12-07]
- 파일: `ai_image_generation.py/.js/.json`, `ai_image_core.py`, 뷰어 `public/js/vendor/clestra_glb_viewer.min.js`(three.js 묶음, `frappe.require`로 로드, `sites/assets/clestra_app` 심볼릭 링크로 제공되어 build 불필요) [source: session-photo-part2 | as-of: 2026-12-07]
- INSTALL.md 지시: "Do not change hooks.py or other doctypes. Report what you had to change." [source: session-photo-part2 | as-of: 2026-12-07]
- 원본 zip(Blender 스크립트 `tools/alto_assemble.py`와 뷰어 소스 `tools/clestra_glb_viewer.src.js` 포함, 둘 다 설치 안 함)과 시험 스크립트는 `/home/frappe/backup-local/ai-image-package/`에 보관 [source: session-photo-part2 | as-of: 2026-12-07]
## 동작
- 화면 흐름: 벽 GLB 업로드 → 3D 뷰어 → Capture View로 `input_view` 저장 → Build Prompt → Generate [source: session-photo-part2 | as-of: 2026-12-07]
- `generate()`는 쓰기 권한, `input_view`, API 키를 확인한 뒤 `run_generation`을 `long` 큐(timeout 900)에 넣고, Gemini `generateContent` 엔드포인트를 호출한다 [source: session-photo-part2 | as-of: 2026-12-07]
- 규칙 검사 예: 6000mm 벽에 6모듈이면 모듈 폭 1000mm로 "OK" [source: session-photo-part2 | as-of: 2026-12-07]
- 참고 이미지는 요청한 사용자가 읽을 수 있는 이미지 파일만 Gemini로 보낸다(`_read_image`에서 `file.check_permission("read")`와 image/ MIME 확인; 설치 때 추가한 보안 수정) [source: session-photo-part2 | as-of: 2026-12-07]
## 이름 규칙·필드
- naming: 원래 `format:AIIMG-{YYYY}-{#####}`였다(~2026-12-07 설치 중까지). `format:` 방식은 다른 doctype과 공용 카운터를 써서 첫 문서가 AIIMG-2026-00107로 나와 `AIIMG-.YYYY.-.#####`(naming_rule "Expression (old style)")로 바꿨다 [source: session-photo-part2 | as-of: 2026-12-07]
- `resolution` 옵션 `\n1K\n2K\n4K`, `aspect_ratio` 옵션 `\n16:9\n3:2\n4:3\n1:1\n3:4\n9:16`: 빈 첫 옵션을 둬서 Settings 기본값(2K)이 적용되게 했다 [source: session-photo-part2 | as-of: 2026-12-07]
## 권한
- AI Image Generation: System Manager/Design Manager rwcd, Design User rwc [source: session-photo-part2 | as-of: 2026-12-07]
## 설치·담당 변화
- 2026-12-07 Photo 세션이 migrate·build·restart 없이 `reload-doc`으로 5개 doctype만 등록해 설치·시험하고 커밋 `13de1041`로 `main`에 푸시했다 [source: session-photo-part2 | as-of: 2026-12-07]
- 시험: 폼·설정·제품·목록 화면 JS 오류 없음, GLB 뷰어("Model 6.00 × 2.70 m"), Capture View, Build Prompt(2,080자), Input View 없는 Generate 차단 확인. 실제 Gemini 호출은 API 키가 없어 미시험 [source: session-photo-part2 | as-of: 2026-12-07]
- 업로드 한도 50MB(System Settings `max_file_size` 50, nginx `client_max_body_size 50m`) 때문에 문까지 넣은 66MB 벽 GLB는 올라가지 않는다; 가벼운 문 모델이냐 한도 상향(nginx, sudo 필요)이냐는 세용님 결정 대기 [source: session-photo-part2 | as-of: 2026-12-07]
- 담당은 Photo 세션이었다(~2026-12-07 05:55까지). 이후 [[session-clea]]가 맡고 보드 105번 주제도 Clea 카드로 옮겼다 [source: session-photo-part2 | as-of: 2026-12-07]
- Clea 세션은 화면 옵션 이름을 [[photo-ai-labeling]]의 v4 라벨에 맞췄다 [source: session-photo-part2 | as-of: 2026-12-07]
## 옵션 (사진 1,000장 분석 반영)
- 2026-12-08 Photo 세션이 사진 1,000장 분석으로 추가 옵션 12가지·기본값 조정 3가지를 제안했다 [source: session-photo-part2 | as-of: 2026-12-08]
- 기본값 변경 결정([[seyong]], 2026-12-08): Partition Double glazed → Single glazed, Solid panel colour Light grey → White, Floor Light oak → Carpet [source: session-photo-part2 | as-of: 2026-12-08]
- 추가 옵션 4묶음 결정: 유리 필름+프레임 없는 유리, 실 종류+연출 소품, 조명+천장, 바닥·벽·패널·문·프레임 마감. 모듈 가로 분할(하부 솔리드+상부 유리)은 채택하지 않았다 [source: session-photo-part2 | as-of: 2026-12-08]
- 프레임 색 기본값 Black은 그대로 둔다(Silver 312장 대 Black 258장으로 차이가 크지 않음) [source: session-photo-part2 | as-of: 2026-12-08]
- Clea가 넣어 둔 문 색상 옵션 8가지: White, Light grey, Grey, Black, Silver, Oak, Walnut, Red [source: session-photo-part2 | as-of: 2026-12-08]
- "Steel"이 Partition에서는 솔리드 벽 종류, Solid panel colour에서는 스테인리스 색을 뜻해 헷갈릴 수 있다 [source: session-photo-part2 | as-of: 2026-12-08]
- `ai_image_core.py`의 `SPEC`이 옵션의 단일 정의다; 종류 buttons, toggle, swatch, slider, multi; 그룹 view, main, wall, detail [source: session-photo-part2 | as-of: 2026-12-08]
- 실제 필드: wall_length, wall_height, glass_panels, solid_panels, door_count; `modules()`는 유리·솔리드를 옆으로 섞는 구성을 이미 지원한다 [source: session-photo-part2 | as-of: 2026-12-08]
- 2026-12-08 SPEC 키: view_shot(close/standard/wide), view_angle(left/center/right), partition_type(기본 single), integral_blinds, feature_glass, glass_film, frameless, product_color, panel_color, door_color, handle_color, door_position, door_type, door_operation, door_leaves, hinge_side, swing_direction, sliding_style, handle, room_type, extras(multi), floor, wall_finish, ceiling, lighting, hinge_type, lock, transom, blinds, switchable, curved, cleanroom, cr_stainless, cr_hepa, acoustic, fire_rated, outside_view [source: session-photo-part2 | as-of: 2026-12-08]
## 2차 분석과 결정 (회의실 구성·POD·촬영 방식·문 색상)
- 2026-12-08 [[seyong]] 요청: 회의실은 벽과 이어지는 구조, 2·3·4면을 파티션으로 둘러싼 구조가 있고, POD는 천장면까지 5면이며 공조장치 연결이 필요하다; 다른 shot·angle과 문만 색이 다른 경우를 분석하라 [source: session-photo-part2 | as-of: 2026-12-08]
- 제안된 "구성" 옵션: 1면 / 2면 / 3면 / 4면 / POD 5면 / 복도형 연속, 칸막이 끝이 만나는 곳(벽·외창·기둥)과 모서리 형태 선택 [source: session-photo-part2 | as-of: 2026-12-08]
- 제안된 POD 옵션: 크기 1인 / 2~4인 / 6인 이상, 환기 내장 팬형 / 덕트 연결형, 내부 구성 토글 [source: session-photo-part2 | as-of: 2026-12-08]
- 제안된 문 색 12색: 기존 8색 White #EDEDED, Light grey #B8B3AE, Grey/charcoal #3A3C3F, Black #1E1E1E, Silver #C0C3C5, Light oak #CFA874, Walnut #4A3426, Red #C6262A + 추가 Mid wood #A0642F, Yellow #D9B830, Blue #1F40A8, Burgundy #6A2420 [source: session-photo-part2 | as-of: 2026-12-08]
- "더 보기" 색: Green #8DC48E, Pink #D98880, Navy #24365D, Light blue #9CCCDC, Bronze #4A3D33, Stainless #C0C0C0; "문틀도 문 색 따르기" 토글 제안 [source: session-photo-part2 | as-of: 2026-12-08]
- 2026-12-08 세용님이 2차 분석 네 가지(카메라 시점, 문 색상, 회의실 구성, POD 환기 두 가지 모두)를 모두 넣기로 했고 Clea가 구현 중이었다(AI Image Generation·AI Image Result에 자식 열 2개 + HTML 필드 1개 추가) [source: session-photo-part2 | as-of: 2026-12-08]
- 분석 원자료: `/home/frappe/backup-local/ai-image-option-scan/`(`scan_1000.jsonl`, `scan2_enclosure_camera_door.jsonl` 1,053줄, manifest, 지시문, 스크립트) [source: session-photo-part2 | as-of: 2026-12-08]
## DocType 정의 (repo 기준)
- `AI Image Generation`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `AIIMG-.YYYY.-.#####`, title_field `title` [source: repo-doctypes | as-of: 2026-12-14]
- 2026-12-14 repo head 기준 권한 역할은 Marketing Manager, System Manager다(2026-12-07 기록의 Design Manager/Design User 권한과 다름) [source: repo-doctypes | as-of: 2026-12-14]
## 필드 (repo 기준)
- 필드 25개; 필수(*): `product` → Link [[doctype-product-name]] ("Product") [source: repo-doctypes | as-of: 2026-12-14]
- `status` 값: Draft / Queued / Generating / Done / Failed; `resolution`: (빈값)/1K/2K/4K; `aspect_ratio`: (빈값)/16:9/3:2/4:3/1:1/3:4/9:16 [source: repo-doctypes | as-of: 2026-12-14]
- Table `references` ("Extra References") → [[doctype-ai-image-reference]] (자식 표 3개 필드: image, role, description) [source: repo-doctypes | as-of: 2026-12-14]
- Table `results` ("All Results") → [[doctype-ai-image-result]] (자식 표 12개 필드, generated_by → [[doctype-user]]) [source: repo-doctypes | as-of: 2026-12-14]
- 벽 구성 필드: wall_length, wall_height, glass_panels, door_count("Doors"), solid_panels, module_width, rule_check, config(JSON "Options"), include_product_details [source: repo-doctypes | as-of: 2026-12-14]
- 입력·결과 필드: title, error_message, viewer_html("Configurator"), extra_instructions, model_glb(Attach "Wall Model (GLB)"), input_view, prompt, result_image("Latest Result"), results_gallery(HTML), total_cost_usd [source: repo-doctypes | as-of: 2026-12-14]
