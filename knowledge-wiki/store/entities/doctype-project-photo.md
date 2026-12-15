---
name: doctype-project-photo
description: Project Photo. NAS에 있는 프로젝트 현장 사진(원본)을 eClestra Project에 연결해 썸네일·미리보기·태그로 보여 주는 DocType
aliases: ["Project Photo", "프로젝트 사진", "project_photo"]
metadata:
  type: doctype
---
## 구조
- 원본은 [[synology-nas]]에 두고 로컬 썸네일을 쓰며, Project Reference를 앨범으로 쓴다 [source: session-photo-part2 | as-of: 2026-12-07]
- 이미지 크기: thumb 480px, preview 1920px; 원본은 `download()`로만 받는다 [source: session-photo-part2 | as-of: 2026-12-07]
- 코드 위치: `apps/clestra_app/clestra_app/clestra_app/doctype/project_photo/project_photo.py`, `project_photo.js` [source: session-photo-part2 | as-of: 2026-12-07]
- 앨범과 [[doctype-project]]의 연결은 [[project-match]] 페이지에서 한다 [source: session-photo-part2 | as-of: 2026-12-07]
- 필드: name, album, division, year, company, industry, nas_path, is_primary, restricted, image, _user_tags, project [source: session-photo-part2 | as-of: 2026-12-08]
- 썸네일 위치 `~/photo-cache/thumbs/<name>.jpg`(480x320) [source: session-photo-part2 | as-of: 2026-12-08]
- `nas.py` 함수: `get_thumb(path, size="medium")`(Synology 썸네일, medium 480 / large 1920), `cached_thumb(name, nas_path)`, `open_original(path)`(timeout 120), `propagate(album=None)`, `refresh_primary()`, `prefetch_thumbs` [source: session-photo-part2 | as-of: 2026-12-11]
- `nas.cached_thumb`, `nas.get_thumb`, `open_original`, `Project References.disclosure`를 바꿀 때는 외부 호출자에게 먼저 알린다: Marketing Post 사진 선택 도구 담당이 [[session-clea]]였다(~2026-12-15까지), 2026-12-15부터 [[session-marketing]] [source: session-photo-part2 | as-of: 2026-12-15]
- 경로 표시(breadcrumb)는 "eClestra Wiki > Project Photo"였다(~2026-12-11까지). 2026-12-11 사용자 요청("eClestra Wiki 가 아닌 Project로 바꿔주시겠어요?")으로 "Projects › Project Photo"로 바꿨다(`project_photo.js`, `project_photo_list.js` 맨 위에 Clea의 `marketing_breadcrumbs.js` include + `frappe.breadcrumbs.clestra_workspace["Project Photo"] = "Projects"`) [source: session-photo-part2 | as-of: 2026-12-11]
- 테스트: `test_project_photo.py` 6개 통과(MPR 후보 사례 포함) [source: session-photo-part2 | as-of: 2026-12-11]
## 사진 수
- 사진 30,312장(photo 폴더 21,576 + pictures 폴더 8,736), 비공개 1,557장 [source: session-photo-part2 | as-of: 2026-12-11]
- Project가 비어 있는 사진 28,078장 [source: session-photo-part2 | as-of: 2026-12-08]
- Project가 연결된 사진 3,665장 [source: session-photo-part2 | as-of: 2026-12-14]
## 사진 수집 계획 (Dropbox)
- 2026-12-11 [[seyong]]의 계획: 아시아 전 지역 사무실이 프로젝트 사진을 Dropbox에 올리고, Dropbox 사진은 서울 사무실 NAS로 이중 백업한다 [source: session-photo-part2 | as-of: 2026-12-11]
- 새로 올린 앨범의 폴더명이 새로 등록된 Project 이름과 완전히 일치하지 않으면 [[project-match]]를 요청할 수 있다; 폴더 이름을 eClestra Project 이름과 똑같이 지으면 피할 수 있다 [source: session-photo-part2 | as-of: 2026-12-11]
## 마케팅 게시물 사진 선택 규칙
- 2026-12-09 Clea가 만든 Marketing Post 사진 자동 선택 도구([[doctype-marketing-post]])는 Photo 세션 의견을 반영해 disclosure = 'Visible' 앨범만 쓰고, 이름에 내부|internal|대외비|비공개가 있는 앨범을 빼며, 앨범 하나·프로젝트 하나당 게시물 하나, NAS 오류 시 그 사진은 건너뛰고, 1920px 이미지를 게시물에 저장하며 원본은 받지 않는다 [source: session-photo-part2 | as-of: 2026-12-09]
- 숨김(restricted)이 아니라고 공개가 허락된 것은 아니라는 것이 Photo 세션의 지적이다; 공개 여부가 빈 앨범을 쓸지는 세용님 결정 대기(그때까지 Visible만) [source: session-photo-part2 | as-of: 2026-12-09]
- 사진 태그가 아직 없어 사람 얼굴이 나온 사진을 자동으로 거르지 못한다; Clea AI가 얼굴·화면이 나온 사진을 건너뛰고 모든 게시물은 사람이 승인한 뒤 나간다 [source: session-photo-part2 | as-of: 2026-12-09]
- 비고(Photo 메모): NC 앨범은 AI로 편집해 고객명을 밝히지 않고 쓴다는 12-09 세용님 언급이 기록되어 있다 [source: session-photo-part2 | as-of: 2026-12-09]
## 권한·비공개 사진
- 비공개(restricted) 사진 보호는 훅 두 개(permission_query_conditions + has_permission)로 되어 있어서, `hooks.py`가 깨지면 숨긴 사진이 드러난다 [source: session-photo-part2 | as-of: 2026-12-07]
- 비공개 사진은 권한 훅으로만 숨겨져 있어 코드로 직접 조회하면 그대로 나온다; Marketing 도구가 SNS용 사진을 고를 때는 비공개 사진을 반드시 걸러야 한다 [source: session-photo-part2 | as-of: 2026-12-07]
- 비공개 사진 수 1,557장 [source: session-photo-part2 | as-of: 2026-12-06]
- KC Auditor 역할([[role-kc-auditor]])은 사진은 보지만 원본은 받지 못한다: `NO_ORIGINAL_ROLE = "KC Auditor"`, `can_download_original()`은 역할에 KC Auditor가 없거나 System Manager가 있으면 True [source: session-photo-part2 | as-of: 2026-12-03]
- 차단 시 오류 문구: "Original photos cannot be downloaded with this account." (PermissionError) [source: session-photo-part2 | as-of: 2026-12-03]
- JS에서 "Download Original" 버튼은 비활성, "Other Versions" 항목은 `disabled` 클래스로 회색 처리한다(숨기지 않음, 세용님 요청) [source: session-photo-part2 | as-of: 2026-12-03]
- KC Auditor 차단은 커밋 `70c5533f`로 들어갔고, 감사 계정 두 개(역할 KC Auditor만)로 다운로드 거부·사진 열람 가능·직원 영향 없음을 확인했다. 회색 버튼은 코드로만 확인했다 [source: session-photo-part2 | as-of: 2026-12-07]
- Project의 Disclosure 칸이 사진 숨김에 반영되지 않는 문제가 보드 62번 주제로 세용님 결정 대기다(Disclosure/Industry의 기준이 Project인지 앨범인지) [source: session-photo-part2 | as-of: 2026-12-07]
## 사진 태그
- AI 사진 태그는 [[photo-ai-labeling]]에서 시험 중이며, 2026-12-07 시점에 30,312장 중 태그가 붙은 사진은 1장뿐이다 [source: session-photo-part2 | as-of: 2026-12-07]
- 사진에서 읽을 수 없는 정보(단판/이중유리, Acoustic, Fire-rated, Clestra 색상 코드, CL300 같은 제품 코드, 프로젝트 사양)는 사진 태그로 두지 않고 Project에서 Sales Order 데이터를 바탕으로 확인하게 개선한다는 것이 [[seyong]]의 원칙이다 [source: session-photo-part2 | as-of: 2026-12-07]
- 도면·시공 상세 보기는 Project Photo가 아니라 Project의 확장 기능 중 하나다 [source: session-photo-part2 | as-of: 2026-12-07]
- 사진은 division(KR, CN, JP, HK, SG, EU)으로 필터링할 수 있어 국가별 비교 태그는 따로 두지 않는다 [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-11-23 [[session-photo]]가 새 도크타입 Project Photo와 Project References 필드를 migrate로 올렸고, 이어 Project Photo 컬럼 1개와 Project Connections의 Photos 그룹을 추가했다 [source: session-formula-library-part1 | as-of: 2026-11-23]
- 2026-11-23 `project_photo.json`에 새 Link 필드 `project`(search_index)를 넣고 restart만 하려던 계획에 대해, restart는 JSON을 DB에 반영하지 않으므로 `reload-doc`이 필요하다는 지적이 있었다 [source: session-formula-library-part1 | as-of: 2026-11-23]
