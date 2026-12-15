---
name: doctype-project-photo
description: Project Photo. 서울 사무소 NAS의 프로젝트 현장 사진 1장을 1건으로 eClestra Project·앨범에 연결해 썸네일·미리보기·태그·비공개 규칙으로 보여 주는 DocType
aliases: ["Project Photo", "프로젝트 사진", "project_photo"]
metadata:
  type: doctype
---
## Current picture
- Project Photo 1건 = 서울 사무소 NAS([[synology-nas]]) 사진 1장이며, 레코드는 매일 03:00 NAS 동기화([[nas-photo-sync]])가 만들고 원본은 NAS에만 둔다(서버에는 480px 썸네일만 캐시, 1920px 미리보기·원본은 요청 시) [source: repo-doctypes | as-of: 2026-12-14] [source: repo-git-log-part2 | as-of: 2026-11-23] [source: repo-hooks | as-of: 2026-12-14]
- 앨범은 [[doctype-project-references]](필수 Link `album`)이고, 사진의 필터 칸(연도·업종·제품 등)과 `project`는 앨범 값에서 복사된다; 앨범과 Project의 연결은 [[project-match]]에서 한다 [source: repo-doctypes | as-of: 2026-12-14] [source: repo-git-log-part2 | as-of: 2026-11-23] [source: session-photo-part2 | as-of: 2026-12-07]
- 사진 30,312장(photo 21,576 + pictures 8,736), 비공개 1,557장; Project가 연결된 사진은 2026-12-14 3,665장 [source: session-photo-part2 | as-of: 2026-12-11] [source: session-photo-part2 | as-of: 2026-12-14]
- 비공개(restricted)는 `nas.propagate()`가 앨범 disclosure=Hidden, 앨범 경로 `[ND]`, `/Hidden/` 하위 폴더(2026-11-26부터)로 정하고, 권한 훅 두 개가 "Project Photo Confidential" 역할만 보게 한다 [source: session-photo-part1 | as-of: 2026-11-26] [source: session-photo-part2 | as-of: 2026-12-11]
- 주의: 비공개 사진은 권한 훅으로만 숨겨져 코드로 직접 조회하면 그대로 나오고, `hooks.py`가 깨지면 숨긴 사진이 드러난다 [source: session-photo-part2 | as-of: 2026-12-07]
- KC Auditor([[role-kc-auditor]])는 사진·미리보기는 보지만 원본 다운로드는 막힌다(2026-12-03 70c5533f, System Manager 겸직 예외); 미리보기 저장은 막지 못해 480px 축소가 권고됐다 [source: repo-git-log-part2 | as-of: 2026-12-03] [source: session-photo-part1 | as-of: 2026-12-03]
- Project의 Disclosure·Industry 칸은 사진 숨김·필터에 반영되지 않으며, 기준을 Project로 할지 앨범으로 할지는 보드 62 [[seyong]] 결정 대기다 [source: session-photo-part2 | as-of: 2026-12-07]
- 사진 태그는 Frappe 기본 태그(`_user_tags`)이고 AI 태그([[photo-ai-labeling]])는 시험 중이다(2026-12-07 태그된 사진 1장) [source: session-photo-part1 | as-of: 2026-11-26] [source: session-photo-part2 | as-of: 2026-12-07]
- 외부 호출자: [[doctype-marketing-post]] 사진 선택 도구가 `nas.py` 썸네일 함수만 쓰고(원본은 받지 않음) Visible 앨범만 쓴다; 담당 세션은 [[session-clea]]였고(~2026-12-15까지) 2026-12-15부터 [[session-marketing]] [source: session-clea | as-of: 2026-12-15] [source: session-photo-part2 | as-of: 2026-12-15]
- 경로 표시는 2026-12-11부터 "Projects › Project Photo"(이전 "eClestra Wiki > Project Photo") [source: session-photo-part2 | as-of: 2026-12-11]
- 담당 세션은 [[session-photo]](2026-12-03 세용님 지시로 Project Photo 관련 일 전담) [source: session-photo-part1 | as-of: 2026-12-03]
- 이 노드의 다른 절: DocType 정의 · 필드 · 구조 · 사진 수 · 비공개 규칙 · 권한·비공개 사진 · hooks.py 연결 · 태그 기능과 이미지 보기 · 사진 태그 원칙 · 썸네일 용량 문제 · 마케팅 게시물 사진 선택 규칙 · 마케팅 관점의 앨범 상태 · 사진 수집 계획 · 변경 이력 · Project Disclosure 불일치와 권한 변화 [source: session-photo-part2 | as-of: 2026-12-11]

## DocType 정의 (repo 기준)
- `Project Photo`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 이름 규칙 `hash`, title_field `album` [source: repo-doctypes | as-of: 2026-12-14]
- DocType 설명: 서울 사무소 NAS([[synology-nas]])에 있는 사진 1장이며 레코드는 매일 밤 NAS 동기화([[nas-photo-sync]])가 만든다; eClestra 서버에는 썸네일만 두고 원본은 필요할 때 NAS에서 가져오며, 필터 필드는 연결된 Project References 앨범에서 복사한다 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Project Photo Confidential, Projects Manager, Projects User, Sales Manager, Sales Master Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 20개; 필수(*): `album` → Link [[doctype-project-references]] ("Project Reference") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project`; Link → [[doctype-company]]: `company` [source: repo-doctypes | as-of: 2026-12-14]
- `division` 값: KR / CN / JP / HK / SG / EU Div [source: repo-doctypes | as-of: 2026-12-14]
- 필터 사본 필드: year, industry, product_type_filter, door_filter, panel_type_filter, color_filter, additional_features_filter [source: repo-doctypes | as-of: 2026-12-14]
- 파일 필드: file_name, nas_path, file_size(bytes), nas_mtime, is_primary("Primary Version"), restricted, variant_key, image(Data "Thumbnail"), preview(HTML) [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-marketing-post]]의 `project_photo`가 Project Photo를 Link로 참조한다 [source: repo-doctypes | as-of: 2026-12-14]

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
- 사진 30,312장(photo 폴더 21,576 + pictures 폴더 8,736), 비공개 1,557장 [source: session-photo-part2 | as-of: 2026-12-11] [source: session-photo-part2 | as-of: 2026-12-06]
- Project가 비어 있는 사진은 28,078장이었다(~2026-12-14까지; 아래 연결 수 참조) [source: session-photo-part2 | as-of: 2026-12-08]
- Project가 연결된 사진 3,665장 [source: session-photo-part2 | as-of: 2026-12-14]

## 비공개(restricted) 규칙과 변경
- `Project Photo.restricted`는 `nas.propagate()`가 정하고, 권한 쿼리(`project_photo.py`)와 has_permission이 이 값을 써서 역할 "Project Photo Confidential"(`_can_see_restricted`)만 비공개 사진을 본다 [source: session-photo-part1 | as-of: 2026-11-26]
- 2026-11-26 전까지는 앨범 이름이 Hidden 표시이거나 [ND]를 포함할 때만 숨겼다(~2026-11-26까지) [source: session-photo-part1 | as-of: 2026-11-26]
- 2026-11-26부터 앨범 안 `Hidden` 하위 폴더 사진도 숨긴다: `p.restricted = (ifnull(r.disclosure, '') = 'Hidden' or ifnull(r.nas_path, '') like '%%[ND]%%' or p.nas_path like '%%/Hidden/%%')`(커밋 ca651138); EY KOREA 앨범에서 187장이 비공개, 10장이 공개로 확인됐다 [source: session-photo-part1 | as-of: 2026-11-26]

## 권한·비공개 사진
- 비공개(restricted) 사진 보호는 훅 두 개(permission_query_conditions + has_permission)로 되어 있어서, `hooks.py`가 깨지면 숨긴 사진이 드러난다 [source: session-photo-part2 | as-of: 2026-12-07]
- 비공개 사진은 권한 훅으로만 숨겨져 있어 코드로 직접 조회하면 그대로 나온다; Marketing 도구가 SNS용 사진을 고를 때는 비공개 사진을 반드시 걸러야 한다 [source: session-photo-part2 | as-of: 2026-12-07]
- KC Auditor 역할([[role-kc-auditor]])은 사진은 보지만 원본은 받지 못한다: `NO_ORIGINAL_ROLE = "KC Auditor"`, `can_download_original()`은 역할에 KC Auditor가 없거나 System Manager가 있으면 True [source: session-photo-part2 | as-of: 2026-12-03]
- 차단 시 오류 문구: "Original photos cannot be downloaded with this account." (PermissionError) [source: session-photo-part2 | as-of: 2026-12-03]
- JS에서 "Download Original" 버튼은 비활성, "Other Versions" 항목은 `disabled` 클래스로 회색 처리한다(숨기지 않음, 세용님 요청) [source: session-photo-part2 | as-of: 2026-12-03]
- KC Auditor 차단은 커밋 `70c5533f`로 들어갔고, 감사 계정 두 개(역할 KC Auditor만)로 다운로드 거부·사진 열람 가능·직원 영향 없음을 확인했다. 회색 버튼은 코드로만 확인했다 [source: session-photo-part2 | as-of: 2026-12-07]
- Project의 Disclosure 칸이 사진 숨김에 반영되지 않는 문제가 보드 62번 주제로 세용님 결정 대기다(Disclosure/Industry의 기준이 Project인지 앨범인지) [source: session-photo-part2 | as-of: 2026-12-07]

## hooks.py 연결 (repo, 2026-12-14)
- `permission_query_conditions`·`has_permission` → `clestra_app.clestra_app.doctype.project_photo.project_photo`의 `get_permission_query_conditions`·`has_permission`: Hidden·[ND] 앨범 사진은 Project Photo Confidential 역할만 본다(hooks.py 주석) [source: repo-hooks | as-of: 2026-12-14]
- cron `0 3 * * *`(매일 03:00) → `project_photo.nas.enqueue_sync`: 서울 NAS 사진 폴더 → Project Photo 동기화를 long 큐에 넣기만 한다([[nas-photo-sync]]) [source: repo-hooks | as-of: 2026-12-14]

## 태그 기능과 이미지 보기 (2026-11-26)
- 사진 태그는 Frappe 기본 태그(`_user_tags`, `DocTags(dt).add(dn, tag)`)로 저장하며 쓰기 권한이 필요하다; Project Photo 필드는 모두 read_only라 쓰기 권한이 사실상 태그 권한이다 [source: session-photo-part1 | as-of: 2026-11-26]
- 태그는 사진 폼의 왼쪽 사이드바에서 붙이고(오른쪽 "Add a tag"는 없음, 사용자 정정), 여러 장은 목록·이미지 보기 Actions → Add Tags로 붙인다 [source: session-photo-part1 | as-of: 2026-11-26]
- Frappe 코어 버그로 이미지 보기의 썸네일 img가 체크박스를 덮어 여러 장 선택이 안 됐고, `project_photo_list.js` 최상단에 `.image-view-item .list-row-checkbox{position:relative;z-index:2}` 스타일을 넣어 고쳤다(커밋 0facfca6) [source: session-photo-part1 | as-of: 2026-11-26]
- `ImageView.setup_view`는 `listview_settings.onload`를 부르지 않으므로 이미지 보기용 코드는 `*_list.js` 최상단에 두며, list js 변경은 clear-cache가 필요하다 [source: session-photo-part1 | as-of: 2026-11-26]
- 목록 기본 필터는 `is_primary = 1`로 같은 사진의 저해상도·TIF 사본을 숨긴다 [source: session-photo-part1 | as-of: 2026-11-26]

## 사진 태그 원칙
- AI 사진 태그는 [[photo-ai-labeling]]에서 시험 중이며, 2026-12-07 시점에 30,312장 중 태그가 붙은 사진은 1장뿐이다 [source: session-photo-part2 | as-of: 2026-12-07]
- 사진에서 읽을 수 없는 정보(단판/이중유리, Acoustic, Fire-rated, Clestra 색상 코드, CL300 같은 제품 코드, 프로젝트 사양)는 사진 태그로 두지 않고 Project에서 Sales Order 데이터를 바탕으로 확인하게 개선한다는 것이 [[seyong]]의 원칙이다 [source: session-photo-part2 | as-of: 2026-12-07]
- 도면·시공 상세 보기는 Project Photo가 아니라 Project의 확장 기능 중 하나다 [source: session-photo-part2 | as-of: 2026-12-07]
- 사진은 division(KR, CN, JP, HK, SG, EU)으로 필터링할 수 있어 국가별 비교 태그는 따로 두지 않는다 [source: session-photo-part2 | as-of: 2026-12-07]

## 썸네일 용량 문제와 변환 (2026-11-26~27)
- NAS가 아직 처리하지 않은 새 사진은 목록 썸네일 약 2MB, 미리보기 약 8MB의 원본급 이미지로 받아져, 20장씩 불러오는 이미지 보기가 느렸다 [source: session-photo-part1 | as-of: 2026-11-26]
- 2026-11-26 저장된 썸네일 3,144장을 일반 JPEG로 바꿔 4.98 GB → 87 MB가 됐고 디스크 약 5GB를 확보했다 [source: session-photo-part1 | as-of: 2026-11-26]
- 자동 변환 코드는 2026-11-27 서버 재시작으로 반영되어, 이후 동기화로 들어오는 새 사진도 작은 JPEG 썸네일·미리보기로 저장된다 [source: session-photo-part1 | as-of: 2026-11-27]

## 마케팅 게시물 사진 선택 규칙
- 2026-12-09 Clea가 만든 Marketing Post 사진 자동 선택 도구([[doctype-marketing-post]])는 Photo 세션 의견을 반영해 disclosure = 'Visible' 앨범만 쓰고, 이름에 내부|internal|대외비|비공개가 있는 앨범을 빼며, 앨범 하나·프로젝트 하나당 게시물 하나, NAS 오류 시 그 사진은 건너뛰고, 1920px 이미지를 게시물에 저장하며 원본은 받지 않는다 [source: session-photo-part2 | as-of: 2026-12-09]
- 숨김(restricted)이 아니라고 공개가 허락된 것은 아니라는 것이 Photo 세션의 지적이다; 공개 여부가 빈 앨범을 쓸지는 세용님 결정 대기(그때까지 Visible만) [source: session-photo-part2 | as-of: 2026-12-09]
- 사진 태그가 아직 없어 사람 얼굴이 나온 사진을 자동으로 거르지 못한다; Clea AI가 얼굴·화면이 나온 사진을 건너뛰고 모든 게시물은 사람이 승인한 뒤 나간다 [source: session-photo-part2 | as-of: 2026-12-09]
- 비고(Photo 메모): NC 앨범은 AI로 편집해 고객명을 밝히지 않고 쓴다는 12-09 세용님 언급이 기록되어 있다 [source: session-photo-part2 | as-of: 2026-12-09]

## 마케팅 관점의 앨범 상태 (Clea 세션, 2026-12-11)
- 홍콩 앨범 155개 중 프로젝트에 연결된 것은 5개뿐이다. [source: session-clea | as-of: 2026-12-11]
- CRA 앨범(사진 136장)은 CRA 프로젝트에 연결되지 않았고 Disclosure 값도 없어 Clea가 쓰지 못했다; 일본 Palantir 앨범도 Disclosure 값이 없어 NC(공개 미확인)로 처리되어 AI 편집 후 사용됐다. [source: session-clea | as-of: 2026-12-11]
- 계획: 먼저 아시아 사진 전부를 Dropbox에 올리게 하고, 그다음 사진 관리자에게 eClestra에서 앨범 폴더-프로젝트 연결과 라벨 수동 지정 작업을 부탁해 더 좋은 사진이 자동 선택되게 한다(소개 메일 기준). [source: session-clea | as-of: 2026-12-11]
- [[doctype-marketing-post]]는 NAS에 직접 붙지 않고 Photo 세션 `nas.py`의 썸네일 함수 두 개(후보 20장 480px, 사용 사진 1920px)만 쓰며 원본은 받지 않는다; NAS는 서울 사무실 Synology로 Tailscale 연결·읽기 전용 계정이고, 꺼져 있으면 그 사진은 건너뛴다. [source: session-clea | as-of: 2026-12-15]

## 사진 수집 계획 (Dropbox)
- 2026-12-11 [[seyong]]의 계획: 아시아 전 지역 사무실이 프로젝트 사진을 Dropbox에 올리고, Dropbox 사진은 서울 사무실 NAS로 이중 백업한다 [source: session-photo-part2 | as-of: 2026-12-11]
- 새로 올린 앨범의 폴더명이 새로 등록된 Project 이름과 완전히 일치하지 않으면 [[project-match]]를 요청할 수 있다; 폴더 이름을 eClestra Project 이름과 똑같이 지으면 피할 수 있다 [source: session-photo-part2 | as-of: 2026-12-11]

## 변경 이력
- 2026-11-23 [[session-photo]]가 새 도크타입 Project Photo와 Project References 필드를 migrate로 올렸고, 이어 Project Photo 컬럼 1개와 Project Connections의 Photos 그룹을 추가했다 [source: session-formula-library-part1 | as-of: 2026-11-23]
- 2026-11-23 `project_photo.json`에 새 Link 필드 `project`(search_index)를 넣고 restart만 하려던 계획에 대해, restart는 JSON을 DB에 반영하지 않으므로 `reload-doc`이 필요하다는 지적이 있었다 [source: session-formula-library-part1 | as-of: 2026-11-23]
- d0720e8a: Project Photo 신규 — 사진 1장 = 1건, 원본은 NAS에만 두고 Synology가 만든 480px 썸네일만 ~/photo-cache에 캐시(S3 마운트·git·백업 밖), 1920px 미리보기와 원본은 요청 시 DSM API로 바로 전달 [source: repo-git-log-part2 | as-of: 2026-11-23]
- d0720e8a: nas.py는 Tailscale 경유로 DSM FileStation API(읽기 전용 계정)를 쓰고, 매일 03:00 photo·pictures 폴더를 동기화하며 폴더 이름에서 연도·division·제품을 빈 칸에만 채운다; 목록이 끊긴 날엔 삭제하지 않고, 로그인 실패는 5분간 재시도하지 않는다 [source: repo-git-log-part2 | as-of: 2026-11-23]
- e9a282c5: Project Photo.`project`는 앨범(Project References)의 Project를 복사해 사진을 Project로 필터한다 [source: repo-git-log-part2 | as-of: 2026-11-23]
- ca651138: 앨범 안 'Hidden' 하위 폴더 사진도 비공개(restricted) — NAS /pictures/2024/EY KOREA/Hidden/ 187장이 전체 공개로 들어온 것을 막는다 [source: repo-git-log-part2 | as-of: 2026-11-26]
- 8798e4c3: Synology가 아직 색인하지 않은 새 사진은 Thumb API가 BMP(목록 2MB, 미리보기 8MB)를 줘 get_thumb에서 JPEG(480/1920px)로 변환; 기존 캐시 3,144장도 변환(4.98GB → 87MB) [source: repo-git-log-part2 | as-of: 2026-11-26]
- 70c5533f: KC Auditor 역할은 원본 다운로드 불가(썸네일·미리보기만, System Manager 겸직 예외), 버튼은 회색으로 보인다 [source: repo-git-log-part2 | as-of: 2026-12-03]

## Project Disclosure 불일치 발견과 권한 변화 (session-photo-part1, 2026-11-30 ~ 12-03)
- 2026-11-30 11:54 KST에 Project & Project Group 세션이 Project에 Disclosure·Industry·Reference Link·Reference Remark 칸을 추가했고 Project 4건이 Hidden이었다; Disclosure 설명은 "Hidden이면 사진은 Project Photo Confidential 역할에게만 보인다"였지만 실제 사진 숨김은 앨범 Disclosure와 NAS 경로만 보므로 Project에서 Hidden으로 바꿔도 사진은 계속 보였다(Industry 필터도 앨범 값 사용) [source: session-photo-part1 | as-of: 2026-11-30]
- Photo 세션은 "Project 값이 기준(Project가 Hidden이면 연결된 모든 앨범 사진 숨김)"을 권했고 "앨범 값 기준 + Project 칸 설명 수정"을 대안으로 보드 62번(Waiting on Seyong)에 올렸다; eClestra Main은 결정 전까지 `nas.py`를 바꾸지 말라고 했다 [source: session-photo-part1 | as-of: 2026-12-03]
- 2026-12-03 KC Auditor 역할 생성으로 Project Photo·Project References·Additional Features 권한이 Custom DocPerm(Role Permission Manager에서만 변경)으로 바뀌었다; 기존 행은 그대로이고 KC Auditor 읽기·인쇄 한 줄만 더해졌다 [source: session-photo-part1 | as-of: 2026-12-03]
- 감사 계정 두 개(역할 KC Auditor만)는 비공개 사진 1,557장을 볼 수 없고(Confidential 역할·System Manager만), 공개 사진과 앨범 목록은 본다; 숨김 앨범도 앨범 기록(이름·NAS 경로)은 보이는데 숨김 규칙이 앨범이 아니라 사진에만 걸려 있기 때문이며 영업 역할에도 원래 그렇게 보였다 [source: session-photo-part1 | as-of: 2026-12-03]
- 2026-11-30 블루그레이 테마 v2 전체 적용(18:00 KST) 뒤 Photo 세션이 이미지 보기·Project Match·Project References 리포트 보기를 확인했고 깨진 곳이 없었다(상단바 대비 9.5:1, 리포트 머리글 7.4:1); 어두운 모드와 휴대폰 폭은 확인하지 않았다 [source: session-photo-part1 | as-of: 2026-11-30]
- Project 이름이 `rename_doc`으로 바뀌어도 사진과 앨범의 Project 칸이 Link라 연결이 유지된다; 단 `rename_doc`은 `additional_features_filter` 같은 파생 텍스트 칸은 고치지 않는다 [source: session-photo-part1 | as-of: 2026-12-03]
- KC Auditor 원본 다운로드 차단은 2026-12-03 eClestra Main이 세용님 요청으로 만들어 12:10 KST 재시작 때 운영에 반영했고, 같은 날 세용님 지시로 Project Photo 관련 일은 Photo 세션([[session-photo]])이 맡게 되어 이 변경도 넘겨받았다 [source: session-photo-part1 | as-of: 2026-12-03]
- Photo 세션은 다른 세션의 전달만으로는 승인으로 보지 않아 Main 대화 기록에서 세용님이 직접 쓴 "커밋 해주세요"를 확인한 뒤 `70c5533f`로 커밋했다 [source: session-photo-part1 | as-of: 2026-12-03]
- 감사 계정에도 1920px 미리보기는 보이고 오른쪽 클릭으로 저장할 수 있어, 원본만 막아서는 사진 유출을 거의 막지 못한다는 것이 Photo 세션의 판단이며(크기를 줄여도 화면 캡처는 못 막음) 480px 축소를 권했다 [source: session-photo-part1 | as-of: 2026-12-03]
- 2026-12-03 사용자 "project match 건 커밋해주세요. 푸시해주세요." → Project Match 수정 `ea6f416f` 커밋 후 브랜치 `zone-child-table-migration`을 푸시했고, 함께 올라간 커밋은 ea6f416f·70c5533f(Photo), 5f2ff91f(운영회의 보고, eClestra Main), d49747a8(MPR·계약번호 변경 시 Project·DR·Draft CSO 이름 변경, Project & Project Group) 4개였다 [source: session-photo-part1 | as-of: 2026-12-03]
- 2026-12-03 14:40:02~14:40:35 KST(33초) `hooks.py` 빈 파일 사고 동안 Project Photo·SO Scan 요청과 저장 요청은 0건이어서 숨김 사진 노출은 없었다; 복구 뒤 웹 워커 5개가 훅을 다시 실은 것과 03:00 동기화 예약이 그대로인 것을 Photo 세션이 확인했다 [source: session-photo-part1 | as-of: 2026-12-03]
- 2026-12-03 새 규칙(스크립트·bench execute로 만든 문서는 Administrator 대신 [[clea]] 이름으로 기록)을 Photo 세션도 따르기로 했다; Clea는 System Manager라 숨김 사진·원본도 볼 수 있고, Photo 코드에는 Administrator만 예외로 두는 곳이 없다 [source: session-photo-part1 | as-of: 2026-12-03]
- 전체 캐시 삭제는 NAS 로그인 세션 값(SID)도 지우지만 다음 요청에서 자동으로 다시 로그인하므로 사진 보기·동기화에 영향이 없다 [source: session-photo-part1 | as-of: 2026-12-03]
