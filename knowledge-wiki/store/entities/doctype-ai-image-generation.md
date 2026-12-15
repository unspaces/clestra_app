---
name: doctype-ai-image-generation
description: AI Image Generation. 파티션 벽 3D 모델(GLB) 미리보기 화면과 옵션(SPEC)으로 Gemini에 실사 이미지를 생성시키는 DocType(2026-12-07 1단계 패키지, Marketing 워크스페이스). 사진 1,000장 분석으로 옵션·기본값을 정했다
aliases: ["AI Image Generation", "AI 이미지 생성", "AI 이미지 생성(Gemini)", "AIIMG", "ai_image_generation", "ai_image_core", "SPEC", "GLB 뷰어"]
metadata:
  type: doctype
---
## Current picture
- 1단계 패키지로 새 doctype 5개(Settings·Product·Reference·Result·Generation)가 2026-12-07 커밋 `13de1041`로 들어왔다 [source: session-photo-part2 | as-of: 2026-12-07]
- 흐름: 벽 GLB 업로드 → 3D 뷰어 → Capture View → Build Prompt → Generate(`long` 큐, Gemini `generateContent`) [source: session-photo-part2 | as-of: 2026-12-07]
- 옵션의 단일 정의는 `ai_image_core.SPEC`이고 선택값은 JSON 필드 `config`에 저장된다 [source: repo-git-log-part2 | as-of: 2026-12-07]
- 이름 규칙은 `AIIMG-.YYYY.-.#####`이다(`format:`은 공용 카운터 문제로 버림) [source: repo-doctypes | as-of: 2026-12-14]
- 권한은 2026-12-14 repo 기준 Marketing Manager·System Manager다(설치 때의 Design Manager/Design User 권한은 2026-12-10까지) [source: repo-doctypes | as-of: 2026-12-14]
- 담당은 Photo 세션에서 2026-12-07 [[session-clea]]로 넘어갔다 [source: session-photo-part2 | as-of: 2026-12-07]
- 업로드 한도는 50MB에서 150MB로 올렸다(nginx `client_max_body_size`) [source: repo-git-log-part2 | as-of: 2026-12-07]
- 기본값(사진 분석 반영): 단판 유리, 흰 솔리드 패널, 카펫 바닥; 프레임 색 Black은 유지 [source: session-photo-part2 | as-of: 2026-12-08]
- 2차 분석 반영(Layout·POD·카메라·문 색 12색·Fix this image)이 2026-12-08 `30f786c0`로 들어갔다 [source: repo-git-log-part2 | as-of: 2026-12-08]
- 실제 Gemini 호출은 API 키가 없어 설치 시험에서 하지 못했고, 키·모델 id·단가 입력은 세용님 대기다([[doctype-ai-image-settings]]) [source: session-photo-part2 | as-of: 2026-12-07]
- 다른 절: 패키지·구성 · DocType 정의 · 필드 · 권한 · 동작 · 옵션(SPEC) · 1차 분석 반영 · 2차 분석과 결정 · 설치·담당 변화 · 변경 이력 [source: session-photo-part2 | as-of: 2026-12-08]

## 패키지·구성
- `eClestra_ai_image_package.zip` + `INSTALL.md`로 받은 1단계 패키지; 새 doctype 5개: AI Image Settings([[doctype-ai-image-settings]]), AI Image Product([[doctype-ai-image-product]]), AI Image Reference, AI Image Result, AI Image Generation [source: session-photo-part2 | as-of: 2026-12-07]
- 파일: `ai_image_generation.py/.js/.json`, `ai_image_core.py`, 뷰어 `public/js/vendor/clestra_glb_viewer.min.js`(three.js 묶음, `frappe.require`로 로드, `sites/assets/clestra_app` 심볼릭 링크로 제공되어 build 불필요) [source: session-photo-part2 | as-of: 2026-12-07]
- INSTALL.md 지시: "Do not change hooks.py or other doctypes. Report what you had to change." [source: session-photo-part2 | as-of: 2026-12-07]
- 원본 zip(Blender 스크립트 `tools/alto_assemble.py`와 뷰어 소스 `tools/clestra_glb_viewer.src.js` 포함, 둘 다 설치 안 함)과 시험 스크립트는 `/home/frappe/backup-local/ai-image-package/`에 보관 [source: session-photo-part2 | as-of: 2026-12-07]

## DocType 정의 (repo 기준)
- `AI Image Generation`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `AIIMG-.YYYY.-.#####`, title_field `title` [source: repo-doctypes | as-of: 2026-12-14]
- naming: 원래 `format:AIIMG-{YYYY}-{#####}`였다(~2026-12-07 설치 중까지). `format:` 방식은 다른 doctype과 공용 카운터를 써서 첫 문서가 AIIMG-2026-00107로 나와 `AIIMG-.YYYY.-.#####`(naming_rule "Expression (old style)")로 바꿨다 [source: session-photo-part2 | as-of: 2026-12-07]

## 필드 (repo 기준)
- 필드 25개; 필수(*): `product` → Link [[doctype-product-name]] ("Product") [source: repo-doctypes | as-of: 2026-12-14]
- `status` 값: Draft / Queued / Generating / Done / Failed; `resolution`: (빈값)/1K/2K/4K; `aspect_ratio`: (빈값)/16:9/3:2/4:3/1:1/3:4/9:16 [source: repo-doctypes | as-of: 2026-12-14]
- `resolution` 옵션 `\n1K\n2K\n4K`, `aspect_ratio` 옵션 `\n16:9\n3:2\n4:3\n1:1\n3:4\n9:16`: 빈 첫 옵션을 둬서 Settings 기본값(2K)이 적용되게 했다 [source: session-photo-part2 | as-of: 2026-12-07]
- Table `references` ("Extra References") → [[doctype-ai-image-reference]] (자식 표 3개 필드: image, role, description) [source: repo-doctypes | as-of: 2026-12-14]
- Table `results` ("All Results") → [[doctype-ai-image-result]] (자식 표 12개 필드, generated_by → [[doctype-user]]) [source: repo-doctypes | as-of: 2026-12-14]
- 벽 구성 필드: wall_length, wall_height, glass_panels, door_count("Doors"), solid_panels, module_width, rule_check, config(JSON "Options"), include_product_details [source: repo-doctypes | as-of: 2026-12-14]
- 입력·결과 필드: title, error_message, viewer_html("Configurator"), extra_instructions, model_glb(Attach "Wall Model (GLB)"), input_view, prompt, result_image("Latest Result"), results_gallery(HTML), total_cost_usd [source: repo-doctypes | as-of: 2026-12-14]

## 권한
- AI Image Generation 권한은 System Manager/Design Manager rwcd, Design User rwc였다(~2026-12-10까지: b71fca07 "Marketing Manager 전용" 커밋이 ai_image_generation.json을 바꿨고, 2026-12-14 repo JSON 역할은 Marketing Manager·System Manager — 아래 repo 기준 줄) [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-14 repo head 기준 권한 역할은 Marketing Manager, System Manager다(2026-12-07 기록의 Design Manager/Design User 권한과 다름) [source: repo-doctypes | as-of: 2026-12-14]

## 동작
- 화면 흐름: 벽 GLB 업로드 → 3D 뷰어 → Capture View로 `input_view` 저장 → Build Prompt → Generate [source: session-photo-part2 | as-of: 2026-12-07]
- `generate()`는 쓰기 권한, `input_view`, API 키를 확인한 뒤 `run_generation`을 `long` 큐(timeout 900)에 넣고, Gemini([[nano-banana]]) `generateContent` 엔드포인트를 호출한다 [source: session-photo-part2 | as-of: 2026-12-07]
- 규칙 검사 예: 6000mm 벽에 6모듈이면 모듈 폭 1000mm로 "OK" [source: session-photo-part2 | as-of: 2026-12-07]
- 참고 이미지는 요청한 사용자가 읽을 수 있는 이미지 파일만 Gemini로 보낸다(`_read_image`에서 `file.check_permission("read")`와 image/ MIME 확인; 설치 때 추가한 보안 수정) [source: session-photo-part2 | as-of: 2026-12-07]

## 옵션 정의 (SPEC)
- `ai_image_core.py`의 `SPEC`이 옵션의 단일 정의다; 종류 buttons, toggle, swatch, slider, multi; 그룹 view, main, wall, detail [source: session-photo-part2 | as-of: 2026-12-08]
- 실제 필드: wall_length, wall_height, glass_panels, solid_panels, door_count; `modules()`는 유리·솔리드를 옆으로 섞는 구성을 이미 지원한다 [source: session-photo-part2 | as-of: 2026-12-08]
- 2026-12-08 SPEC 키: view_shot(close/standard/wide), view_angle(left/center/right), partition_type(기본 single), integral_blinds, feature_glass, glass_film, frameless, product_color, panel_color, door_color, handle_color, door_position, door_type, door_operation, door_leaves, hinge_side, swing_direction, sliding_style, handle, room_type, extras(multi), floor, wall_finish, ceiling, lighting, hinge_type, lock, transom, blinds, switchable, curved, cleanroom, cr_stainless, cr_hepa, acoustic, fire_rated, outside_view [source: session-photo-part2 | as-of: 2026-12-08]
- "Steel"이 Partition에서는 솔리드 벽 종류, Solid panel colour에서는 스테인리스 색을 뜻해 헷갈릴 수 있다 [source: session-photo-part2 | as-of: 2026-12-08]

## 1차 분석 반영 (사진 1,000장)
- 2026-12-08 Photo 세션([[session-photo]])이 사진 1,000장 분석으로 추가 옵션 12가지·기본값 조정 3가지를 제안했다 [source: session-photo-part2 | as-of: 2026-12-08]
- 기본값 변경 결정([[seyong]], 2026-12-08): Partition Double glazed → Single glazed, Solid panel colour Light grey → White, Floor Light oak → Carpet [source: session-photo-part2 | as-of: 2026-12-08]
- 추가 옵션 4묶음 결정: 유리 필름+프레임 없는 유리, 실 종류+연출 소품, 조명+천장, 바닥·벽·패널·문·프레임 마감. 모듈 가로 분할(하부 솔리드+상부 유리)은 채택하지 않았다 [source: session-photo-part2 | as-of: 2026-12-08]
- 프레임 색 기본값 Black은 그대로 둔다(Silver 312장 대 Black 258장으로 차이가 크지 않음) [source: session-photo-part2 | as-of: 2026-12-08]
- Clea가 넣어 둔 문 색상 옵션 8가지: White, Light grey, Grey, Black, Silver, Oak, Walnut, Red [source: session-photo-part2 | as-of: 2026-12-08]

## 2차 분석과 결정 (회의실 구성·POD·촬영 방식·문 색상)
- 2026-12-08 [[seyong]] 요청: 회의실은 벽과 이어지는 구조, 2·3·4면을 파티션으로 둘러싼 구조가 있고, POD는 천장면까지 5면이며 공조장치 연결이 필요하다; 다른 shot·angle과 문만 색이 다른 경우를 분석하라 [source: session-photo-part2 | as-of: 2026-12-08]
- 제안된 "구성" 옵션: 1면 / 2면 / 3면 / 4면 / POD 5면 / 복도형 연속, 칸막이 끝이 만나는 곳(벽·외창·기둥)과 모서리 형태 선택 [source: session-photo-part2 | as-of: 2026-12-08]
- 제안된 POD 옵션: 크기 1인 / 2~4인 / 6인 이상, 환기 내장 팬형 / 덕트 연결형, 내부 구성 토글 [source: session-photo-part2 | as-of: 2026-12-08]
- 제안된 문 색 12색: 기존 8색 White #EDEDED, Light grey #B8B3AE, Grey/charcoal #3A3C3F, Black #1E1E1E, Silver #C0C3C5, Light oak #CFA874, Walnut #4A3426, Red #C6262A + 추가 Mid wood #A0642F, Yellow #D9B830, Blue #1F40A8, Burgundy #6A2420 [source: session-photo-part2 | as-of: 2026-12-08]
- "더 보기" 색: Green #8DC48E, Pink #D98880, Navy #24365D, Light blue #9CCCDC, Bronze #4A3D33, Stainless #C0C0C0; "문틀도 문 색 따르기" 토글 제안 [source: session-photo-part2 | as-of: 2026-12-08]
- 2026-12-08 세용님이 2차 분석 네 가지(카메라 시점, 문 색상, 회의실 구성, POD 환기 두 가지 모두)를 모두 넣기로 했고 Clea가 구현 중이었다(AI Image Generation·AI Image Result에 자식 열 2개 + HTML 필드 1개 추가) [source: session-photo-part2 | as-of: 2026-12-08]
- 분석 원자료: `/home/frappe/backup-local/ai-image-option-scan/`(`scan_1000.jsonl`, `scan2_enclosure_camera_door.jsonl` 1,053줄, manifest, 지시문, 스크립트) [source: session-photo-part2 | as-of: 2026-12-08]

## 설치·담당 변화
- 2026-12-07 Photo 세션이 migrate·build·restart 없이 `reload-doc`으로 5개 doctype만 등록해 설치·시험하고 커밋 `13de1041`로 `main`에 푸시했다 [source: session-photo-part2 | as-of: 2026-12-07]
- 시험: 폼·설정·제품·목록 화면 JS 오류 없음, GLB 뷰어("Model 6.00 × 2.70 m"), Capture View, Build Prompt(2,080자), Input View 없는 Generate 차단 확인. 실제 Gemini 호출은 API 키가 없어 미시험 [source: session-photo-part2 | as-of: 2026-12-07]
- 업로드 한도 50MB(System Settings `max_file_size` 50, nginx `client_max_body_size 50m`) 때문에 문까지 넣은 66MB 벽 GLB는 올라가지 않는다; 가벼운 문 모델이냐 한도 상향(nginx, sudo 필요)이냐는 세용님 결정 대기였다(~2026-12-07까지) [source: session-photo-part2 | as-of: 2026-12-07]
- 같은 날 커밋 f22c9320(2026-12-07 06:53 UTC)에서 업로드 한도를 150MB로 올렸다(nginx `client_max_body_size`, 적용은 nginx reload 뒤) [source: repo-git-log-part2 | as-of: 2026-12-07]
- 담당은 Photo 세션이었다(~2026-12-07 05:55까지). 이후 [[session-clea]]가 맡고 보드 105번 주제도 Clea 카드로 옮겼다 [source: session-photo-part2 | as-of: 2026-12-07]
- Clea 세션은 화면 옵션 이름을 [[photo-ai-labeling]]의 v4 라벨에 맞췄다 [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-07 Clea 세션의 reload-doc으로 DB에만 있던 칸 9개(`room_type`, `panel_finish`, `outside_view` 등)가 지워지고 새 칸 `config` 하나가 생겼다; 문서가 0건이라 잃은 데이터는 없었다. AI Image Settings·Product·Reference·Result는 DB와 JSON 칸이 같았고 문서는 Product 1건뿐이었다. [source: session-qr | as-of: 2026-12-07]
- 2026-12-08 reload-doc으로 AI Image Generation에 `results_gallery`, [[doctype-ai-image-result]]에 `fix_of`·`fix_request`가 더해졌다(지워진 칸 없음). [source: session-qr | as-of: 2026-12-08]

## 변경 이력 (repo-git-log-part2)
- 13de1041: Gemini로 칸막이 실사 이미지 생성 1단계 — AI Image Settings·Product·Generation, GLB 3D 뷰어; 뷰어에서 잡은 화면과 참고 이미지를 Gemini 이미지 모델에 보낸다(long 큐); 요청 사용자가 읽을 수 있는 이미지 파일만 외부로 보내고(`_read_image`), 번호는 `AIIMG-.YYYY.-.#####`(format:은 모든 doctype이 한 카운터를 같이 써서), 해상도 기본 2K [source: repo-git-log-part2 | as-of: 2026-12-07]
- f22c9320: 화면을 텍스트 입력 대신 버튼·스와치·슬라이더로 재구성 — 옵션 정본 `ai_image_core.SPEC`(라벨·선택지·표시 조건·프롬프트 문구), 선택값은 JSON 필드 config; 미리보기는 샷(클로즈업/스탠다드/와이드) × 각도(좌/중/우) 9개 고정 시점; 업로드 한도 150MB(nginx client_max_body_size); Marketing 워크스페이스 [source: repo-git-log-part2 | as-of: 2026-12-07]
- c4c59245: 사진 1000장 분석 반영 — 기본값을 단판 유리·흰 솔리드 패널·회색 카펫으로, 유리 필름/그래픽·프레임리스 이음·방 종류 6개·장면 소품·조명·마감 옵션, Door colour(선택 시 Handle colour), AI Image Product가 있는 모델만 선택, 회전 카메라를 방 안으로 제한; 뷰어 파일명 clestra_wall_viewer.4.min.js(/assets 캐시 회피) [source: repo-git-log-part2 | as-of: 2026-12-08]
- 30f786c0: 사진 2차 분석 반영 — Layout(한 벽 / 코너 룸 / 3면 / 독립 4면 / 지붕 있는 포드 / 복도에 늘어선 방), 방 깊이·방 수, 모서리·벽 끝 옵션, 포드 크기(1인·2-4인·6인 이상, 치수 자동)·환기·내부 소품, 결과 이미지 수정 버튼 [source: repo-git-log-part2 | as-of: 2026-12-08]
- 30f786c0: 카메라 옵션(Detail·Establishing 샷, 벽 따라 보기·복도 가운데·방 모서리·방 안에서 보기), 문 색 4개 추가(Mid wood·Yellow·Blue·Burgundy — 사진 중앙값 색, 문틀도 문 색), 결과 갤러리 "Fix this image": 고칠 내용을 적으면 그 이미지만 Gemini로 수정해 새 결과 행(`fix_of`·`fix_request`) [source: repo-git-log-part2 | as-of: 2026-12-08]
- 57bccd3d: 칸막이 = 유리 하나 + 스틸 동시 선택(혼합 벽), 유리만 고르면 전부 유리, 스틸만 고르면 전부 솔리드 [source: repo-git-log-part2 | as-of: 2026-12-08]
- 90fb47c2: 제품 부품 GLB(Sample Section·Door Model)로 미리보기를 조립 — 프로파일은 실제 크기, 가운데만 늘림; Align(P95)에 처음 적용 [source: repo-git-log-part2 | as-of: 2026-12-08]
- bb06e56e: AI 이미지 문서·목록·설정의 breadcrumb을 eClestra Wiki([[eclestra-wiki]]) 대신 Marketing 워크스페이스로 [source: repo-git-log-part2 | as-of: 2026-12-08]
- 9f763d4d: Preview를 화면 전체 폭으로 확대(1920x1080 기준 면적 약 3배), 옵션 묶음(Product/Wall/Layout/Door/Room/More) 접기·요약, 벽 길이·높이·개수 숫자 입력, 모듈 폭과 규칙 경고(유리 폭, 문 폭·높이 — `check_rules`와 같은 규칙)를 저장 전 실시간 표시, 준비된 모델만 버튼, 해상도·비용·Generate를 Preview 아래 한 막대로 [source: repo-git-log-part2 | as-of: 2026-12-09]
- 2f22ab18: [[alto]] 부품 미리보기 — 제품 GLB에 solid가 있으면 스틸 패널 모듈 = head_track + floor_track + solid, 유리와 스틸이 맞닿는 곳에만 30 mm post(문 옆·유리 사이에는 없음), panel/joint 재질에 패널 색 옵션(클린룸 스테인리스 포함) [source: repo-git-log-part2 | as-of: 2026-12-09]
