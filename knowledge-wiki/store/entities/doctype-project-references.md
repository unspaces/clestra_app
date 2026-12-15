---
name: doctype-project-references
description: Project References. NAS 사진 폴더당 하나인 사진 앨범 DocType으로, 사진의 공개 여부·필터 값의 기준이며 Project에 연결되지만 Project로 완전히 통합되지는 않았다
aliases: ["Project References", "Project Reference", "앨범", "사진 앨범", "project_references"]
metadata:
  type: doctype
---
## Current picture
- Project References는 [[doctype-project-photo]]의 앨범이며 NAS 폴더마다 하나씩 [[nas-photo-sync]]가 매일 만든다; 사진 30,312장이 모두 앨범을 가리킨다 [source: session-project | as-of: 2026-11-30]
- 이름 `field:proj_name`; 공개 여부(disclosure Visible/Hidden)·업종·연도·NAS 경로·제품 태그(Table MultiSelect 5종)를 두며, 사진의 비공개·필터는 이 앨범 값으로 정해진다 [source: repo-doctypes | as-of: 2026-12-14] [source: session-project | as-of: 2026-11-30]
- 앨범은 [[project-match]] 또는 폼 "Find Project"로 [[doctype-project]]에 연결한다; 이름 완전 일치·연도 ±1·같은 회사·Project 1건이면 자동 연결된다 [source: session-project | as-of: 2026-11-30] [source: repo-git-log-part2 | as-of: 2026-11-23]
- Project로 "완전 통합" 요청은 2026-11-23 연결 방식으로 구현되어 앨범이 남았다; 앨범 967개 중 연결은 14개였고, 2026-11-30 재대조에서 같은 법인 안 이름 일치 앨범 178개가 나왔다 [source: session-project | as-of: 2026-11-30]
- 앨범 disclosure 분포(2026-12-11): Visible 84, Hidden 104, 빈 값 약 779; `Project.disclosure`와 어느 쪽이 정본인지는 보드 62 [[seyong]] 결정 대기다 [source: session-photo-part2 | as-of: 2026-12-11]
- 연결된 Project의 Delivered Products 값은 앨범 저장 때와 매일 동기화 때 앨범에 합집합으로 더해진다(사람이 넣은 값은 유지) [source: repo-git-log-part2 | as-of: 2026-11-23]
- 미결: "내부용" 앨범 2개 숨김 미처리, 사진이 똑같은 중복 앨범, 화면 경로 표시(breadcrumb) 변경 제안 답 대기 [source: session-photo-part2 | as-of: 2026-12-09] [source: session-photo-part2 | as-of: 2026-12-11]
- 이 노드의 다른 절: DocType 정의 · 필드 · 역할과 구조 · 공개 여부와 비공개 전파 · 화면과 후보 찾기 · Project로 "통합" 요청의 경위 · 앨범↔Project 재대조 · 변경 이력 [source: session-project | as-of: 2026-11-30]

## DocType 정의 (repo 기준)
- `Project References`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 이름 규칙 `field:proj_name`, title_field `proj_name` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Administrator, Projects Manager, Projects User, Sales Manager, Sales Master Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 23개; 필수(*): `proj_name` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project`; Link → [[doctype-company]]: `company`; `no_project`("No Matching Project") 체크 [source: repo-doctypes | as-of: 2026-12-14]
- `disclosure` 값: Visible / Hidden; `division` 값: KR / CN / JP / HK / SG / EU; `industry` 값: Aerospace & Defense / Agriculture / Automotive / Apparel / Chemicals / Construction / Consulting / Education / Energy / Finance / Food & Be…(잘림) [source: repo-doctypes | as-of: 2026-12-14]
- Table MultiSelect 태그: `door` → [[doctype-door-combi-multiselect]], `color` → [[doctype-color-multiselect]], `panel_type` → [[doctype-panel-type-multiselect]], `add_feat` → [[doctype-additional-features-multiselect]], `product_type` → [[doctype-product-type-multiselect]](Link 대상은 Product Name) [source: repo-doctypes | as-of: 2026-12-14]
- 필터 사본 필드: product_type_filter, door_filter, panel_type_filter, color_filter, additional_features_filter; 기타 year, remark, link("SharePoint Link"), open_link(Button), photo_count("Photos"), nas_path("NAS Folder") [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 참조: [[doctype-project-photo]](`album`, 필수), [[doctype-marketing-post]](`album`) [source: repo-doctypes | as-of: 2026-12-14]

## 역할과 구조
- Project References는 [[doctype-project-photo]]의 앨범이다. 사진 30,312장이 모두 앨범을 가리키고, 매일 [[nas-photo-sync]]가 NAS 폴더마다 앨범을 하나씩 만든다 [source: session-project | as-of: 2026-11-30]
- 앨범에는 공개 여부(Disclosure: Hidden이면 Project Photo Confidential 역할만 사진을 봄), 업종(Industry), 연도, NAS 경로, 비고 칸이 있다 [source: session-project | as-of: 2026-11-30]
- `Project Photo.restricted`는 `nas.py`가 앨범의 disclosure와 NAS 경로만 보고 정한다; 사진 업종 필터도 앨범 값을 쓴다 [source: session-project | as-of: 2026-11-30]
- 앨범은 [[project-match]] 페이지(`/app/project-match`)에서 [[doctype-project]]에 연결한다 [source: session-project | as-of: 2026-11-30]
- Project의 Details 탭 값은 앨범으로 복사되어 사진 필터로 이어지고, CSO가 승인되면 Product Type이 자동으로 채워진다. Project 화면 연결 탭에서 사진을 본다 [source: session-project | as-of: 2026-11-30]

## 공개 여부(disclosure)와 비공개 전파 (session-photo-part2)
- `Project References.disclosure`는 Select(Visible/Hidden)이다; 앨범 수 Visible 84, Hidden 104, 빈 값 약 779 [source: session-photo-part2 | as-of: 2026-12-11]
- `nas.propagate()`는 앨범 disclosure가 Hidden이거나, 앨범 nas_path에 `[ND]`가 있거나, `/Hidden/` 하위 폴더이면 사진을 restricted=1로 둔다 [source: session-photo-part2 | as-of: 2026-12-11]
- `Project.disclosure`(Select Visible/Hidden)도 있으며, 어느 쪽이 정본인지는 보드 62번 주제로 [[seyong]] 결정 대기다 [source: session-photo-part2 | as-of: 2026-12-11]
- 2026-12-09 시점 공개 표시(Visible) 앨범은 63개(사진 2,721장), 공개 여부가 빈 앨범은 656개(25,414장)였다(~2026-12-11까지; 위 2026-12-11 분포 참조) [source: session-photo-part2 | as-of: 2026-12-09]
- "내부용" 앨범 2개("네이버1784(내부용)" 67장, "아마존(내부활용)- 휠체어폰부스" 36장)는 숨김 처리가 되어 있지 않다 [source: session-photo-part2 | as-of: 2026-12-09]
- 앨범 이름 형식: /photo 앨범은 "이름, 지역 연도 (제품)"을 따르지만 /pictures 앨범 142개는 "20180530 KB증권폰부스" 같은 이름이다 [source: session-photo-part2 | as-of: 2026-12-09]
- 사진이 똑같은 앨범이 둘씩 있는 경우가 있다(MITSUBISHI 279장, 폭스바겐 293장) [source: session-photo-part2 | as-of: 2026-12-09]

## 화면과 후보 찾기
- 커밋 e813390d부터 `project_candidates`가 `contract_no`·`project_year`를 돌려주고, Find Project 후보 이름은 `project_name · job_id · contract_no · project_year · company`로 보인다 [source: session-photo-part1 | as-of: 2026-11-28]
- Find Project 후보는 [[project-match]]와 같은 MPR 국가 기준(`rank_candidates`, `_fits`)을 따른다; 코드 `project_references.py`의 `DIVISION_MPR`, `DIVISION_COMPANY` [source: session-photo-part2 | as-of: 2026-12-11]
- Project References 화면의 경로 표시(breadcrumb)도 eClestra Wiki로 나올 것이라 Projects로 바꿀지 Photo 세션이 제안했다(답 대기) [source: session-photo-part2 | as-of: 2026-12-11]

## Project로 "통합" 요청의 경위
- 사용자는 Project References 내용을 모두 Project로 통합해 달라고 요청했으나, 2026-11-23 [[session-photo]]가 이를 연결 방식으로 구현해 Project References가 남아 있다 [source: session-project | as-of: 2026-11-30]
- 그때 Photo 세션 제안: 연결(추천), 완전 통합(없는 Project를 새로 만들고 Project References 삭제), 앞으로만 Project에 입력. 사용자 답: "Project Photo 에서 연결해야할 정보는 Project Reference → Project 여야 합니다. Project가 없는 840 건은 사용자가 직접 채워야할 것 같아요" [source: session-project | as-of: 2026-11-23]
- 완전 이관이 어려운 이유: 앨범 967개 중 Project에 연결된 건 14개뿐이고, 나머지 953개는 대부분 One Clestra 이관 범위 밖인 2024년 이전 프로젝트라 Project 약 950건을 새로 만들어야 한다(그러면 Job ID·계약번호가 자동으로 매겨지고 운영 Project 목록에 옛 프로젝트가 섞인다) [source: session-project | as-of: 2026-11-30]
- 2026-11-30 납품 제품 5칸에 더해 Disclosure·Industry·Reference Link·Reference Remark를 Project에 추가했지만, 사진 비공개·필터는 여전히 앨범 값을 쓴다. 어느 쪽을 정본으로 할지는 [[seyong]] 결정 대기다 [source: session-project | as-of: 2026-11-30]

## 앨범↔Project 재대조 (2026-11-30)
- 연결 안 된 앨범 953개(사진 29,029장)를 Project 4,949건과 이름(Project 이름, 현지어 이름, One Clestra 원래 이름, 그룹 이름)과 연도로 대조했다. 11-27에 만든 옛 job Project 590건도 포함했다 [source: session-project | as-of: 2026-11-30]
- 같은 법인 안에서 이름이 일치하는 앨범은 178개(사진 약 8,300장)였다; 이전에는 연결 14개에 후보 35개였다 [source: session-project | as-of: 2026-11-30]
- "연도 비교 불가, Project 1건" 66개 중 38개는 11-27에 만든 옛 job Project와 맞았다(예: Open Text HK 2018 → OPEN TEXT 20596, Farfetch Tokyo 2018 → FARFETCH) [source: session-project | as-of: 2026-11-30]
- 이름·연도가 다 맞아도 오연결 위험이 있다(예: "Amazon, HK 2022"가 "Amazon 4 E-COM 14 Floor(2023)"에 붙음). 고객이 같은 다른 공사일 수 있어 사람이 확인해야 한다 [source: session-project | as-of: 2026-11-30]
- 후보 없음 550개 중 229개는 2019년 이전, 256개는 연도 없음(유럽 프로젝트, 제품군 폴더 등)이고 131개는 사진이 없다 [source: session-project | as-of: 2026-11-30]
- 2019년 이후 앨범 중 아직 연결되지 않은 건 159개였다 [source: session-project | as-of: 2026-11-30]

## 변경 이력
- d0720e8a: Project References에 project·photo_count·nas_path 필드, Sales 역할 read, "Photos" 버튼 추가 [source: repo-git-log-part2 | as-of: 2026-11-23]
- e9a282c5: One Clestra SO(project_name·expected_onsite 연도·job_id)로 Project 후보를 찾아 이름 완전 일치·연도 ±1·같은 회사·Project 1건인 것만 자동 연결(첫 실행 14건, 매일 동기화 때 새 앨범도), 나머지는 폼 "Find Project" 후보 선택; Project Connections에 Photos 그룹 [source: repo-git-log-part2 | as-of: 2026-11-23]
- bf623354/5f796e04: 앨범 저장 시와 매일 NAS 동기화 때 연결된 Project의 Delivered Products(같은 child 도크타입 5종) 행을 앨범에 합집합으로 더한다(사람이 넣은 값은 지우지 않음) → 사진 필터에 반영 [source: repo-git-log-part2 | as-of: 2026-11-23]
