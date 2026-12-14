# 프로젝트 사진 (Project Photo · Project References · Project Match)

> **요약** NAS 사진 1장이 `Project Photo` 문서 1개이고, NAS 폴더 1개가 앨범(`Project References`) 1개이다. 매일 03:00 KST에 NAS와 동기화한다(원본은 NAS, 썸네일만 서버 캐시).
> 숨김(`restricted`) 사진은 권한 훅으로만 가려지므로 **hooks.py가 깨지면 노출**되고, 코드에서 직접 조회할 때도 `restricted = 0`으로 걸러야 한다. KC Auditor는 사진을 보지만 원본은 받을 수 없다.
> 2026-12-11 기준 사진 30,312장, 앨범 약 967개 중 Project에 연결된 앨범은 20개뿐이다. 연결은 `/app/project-match`에서 사람이 한다.

## 개념 — 사진 1장 = 문서 1개, 앨범 = NAS 폴더 1개

| 용어 | 뜻 |
|---|---|
| Project Photo | NAS 사진 1장 = 문서 1개. 원본은 NAS, 썸네일은 서버 로컬 캐시 |
| Project References | 앨범 doctype(원래 프로젝트 레퍼런스 기록). 앨범 = NAS 폴더 하나 |
| Project Match | `/app/project-match?division=XX`. 앨범마다 Project를 클릭으로 지정하는 페이지 |
| restricted | Project Photo의 숨김 플래그. 권한 훅으로만 숨긴다 |
| Disclosure | 앨범(및 Project)의 공개 여부 Select: Visible / Hidden / 빈 값(NC, 공개 미확인) |
| Project Photo Confidential | 숨김 사진을 볼 수 있는 역할(System Manager도 가능) |
| is_primary | 같은 사진의 대표본. 저해상도·TIF 사본은 0 |

### 규모 (2026-12-11 기준)

| 항목 | 값 |
|---|---|
| 사진 | 30,312장(NAS 공유 `photo` 21,576 + `pictures` 8,736) |
| 숨김 사진 | 1,557장 |
| 앨범 | 약 967개. `photo` 공유 618 폴더, `pictures` 앨범 142개 |
| Project 연결 앨범 | 20개(대기 945: KR 213, HK 150, CN 127, JP 169, SG 86, division 없음 200) |
| 연도 0인 미연결 앨범 | 410개 |

- 담당: Photo 세션(Project Photo, NAS 연동, `project_match`). 2026-12-03 세용님 지시로 사진 관련 일은 Photo 세션이 맡는다.
- 화면 경로(breadcrumb)는 2026-12-11부터 "Projects"이다(이전 "eClestra Wiki").

## 데이터 모델

### Project Photo

| 필드 | 내용 |
|---|---|
| `name` | 무작위 해시(예 `s579u1hgm3`). `eclestra.com/app/project-photo/<name>`으로 참조 |
| `album` | Link Project References |
| `division`, `year`, `company`, `industry` | 앨범에서 전파 |
| `project` | Link Project(앨범에서 전파) |
| `nas_path` | NAS 경로 |
| `is_primary` | 대표본. 목록 기본 필터 `is_primary = 1` |
| `restricted` | 숨김 |
| `image` | 썸네일 |
| `_user_tags` | Frappe 태그(AI 태그 포함) |
| 필터용 텍스트 | Additional Features 등 |

- **모든 필드가 read_only**다. 그래서 쓰기 권한은 사실상 "태그 권한"이다.
- 썸네일: 서버 `~/photo-cache/thumbs/<name>.jpg`(480×320). 미리보기 1920px, 원본은 NAS.

### Project References (앨범)

| 필드 | 내용 |
|---|---|
| `proj_name` | 앨범(프로젝트) 이름 |
| `disclosure` | Visible / Hidden / 빈 값 |
| `division` | KR / CN / JP / HK / SG / EU |
| `industry` | Select: Aerospace & Defense … Transportation |
| `door`, `color`, `panel_type`, `add_feat`, `product_type` | Table MultiSelect |
| `*_filter` | Data: `product_type_filter`, `door_filter`, `panel_type_filter`, `color_filter`, `additional_features_filter` |
| `remark`, `link`, `open_link`(Button), `company`(Link), `year`(Int) | |
| `nas_path`, `project`(Link Project), no_project | 운영본에만 있음(정확한 필드명 확인 필요) |

- `validate`: `additional_features_filter = ", ".join(row.add_feat …)`.
- `on_update`: `flags.skip_photo_propagation`이 아니면 `propagate(self.name)`으로 사진에 반영한다.
- 앨범 이름 규칙(`photo` 공유): "Project, City Year (Products)". 예 "OCBC, HK 2025 (Mplus)". `pictures` 앨범은 "20180530 KB증권폰부스"처럼 날짜+이름.
- 필드 목록은 2025-12 저장소 스냅샷 기준이며 운영본과 다를 수 있다.

### Project 쪽 필드

| 필드 | 내용 |
|---|---|
| `reference_section`, `reference_column` | 레퍼런스 영역(패치 `add_project_reference_fields`, 2026-11-30, 커밋 `d8c2e99a`) |
| `disclosure`, `industry`, `reference_link`, `reference_remark` | 레퍼런스 정보. 비어 있던 값은 앨범 값으로 채움 |
| `project_year` | 4자리, 읽기 전용. `oc_proj_no`가 `PRJYYYYMM-NNNN`이면 그 YYYY, 아니면 생성 연도. 4,352건 |
| `oc_project_name` | Oracle 원래 이름. 3,955건 |
| `contract_no` | 후보 표시에 사용 |

- 사진 숨김은 아직 **앨범** disclosure만 본다. Project의 Disclosure를 반영할지는 미결(보드 62).
- Project 대시보드 Connections의 Photos 그룹에 Project References·Project Photo가 나온다([Project · Project Group · Job ID](#project)).
- Additional Features 마스터: 2026-12-03 값 "Auto Blind"를 "Blind"로 바꿨다.

### 권한

- 2026-12-03부터 Project Photo, Project References, Additional Features는 Custom DocPerm으로 관리한다(Role Permission Manager에서만 변경).
- KC Auditor에게는 read/print만 추가했다. 전체 권한 체계는 [계정·권한·HR](#permissions).

## NAS 연동 (`nas.py`)

- 서버는 Tailscale로 Synology NAS(DS918+, DSM 7.3.2-86009 Update 6)에 붙는다. **SMB 마운트가 아니라 DSM HTTPS FileStation API**를 쓴다(SYNO.API.Auth v6, FileStation.List / Search / Download).
- 주소는 `frappe.conf.nas_photo_url`. 계정은 관리자가 아닌 읽기 전용 NAS 계정이다. 자격 증명은 서버의 권한 600 파일에서만 읽고 명령줄·채팅에 쓰지 않는다([보안 원칙](#security)).
- **DSM 로그인 실패를 루프로 재시도하지 않는다.** 여러 번 틀리면 DSM이 서버를 자동 차단한다. 실패한 로그인은 5분간 캐시한다. NAS 비밀번호를 바꿀 때는 미리 알린다.

| 함수 | 역할 |
|---|---|
| `sync_all()` | 공유별 `sync_share` → `refresh_primary` → `fill_projects_from_oc`(엄격 자동 연결) → `fill_all_from_projects` → `propagate` → commit → `prefetch_thumbs`. 결과를 worker.log에 출력 |
| `enqueue_sync()` | long 큐, job_id `project_photo_nas_sync`. 매일 03:00 KST(cron `0 3 * * *`) |
| `sync_share(share)` / `walk()` | SHARES = `photo`, `pictures`. NAS 오류는 잡아서 `complete=False` → 삭제 단계 건너뜀 |
| `propagate(album=None)` | 앨범 값을 사진에 반영하고 restricted 계산 |
| `refresh_primary()` | 대표 사진(is_primary) 재계산 |
| `get_thumb(path, size="medium")` | Synology Thumb API. medium 480 / large 1920. `as_jpeg()`로 BMP → JPEG |
| `cached_thumb(name, nas_path)` | 로컬 썸네일 캐시 |
| `open_original(path)` | 원본 다운로드(timeout 120). `download()`가 유일한 원본 경로 |
| `_login` / `call(params, timeout=30)` / `_post` | DSM API. SID 캐시 키 `nas_photo:sid`, SESSION_ERRORS {105,106,107,119}에서 1회 재시도 |
| `prefetch_thumbs()` | 새 사진 썸네일 미리 받기 |

- 외부 호출처: One Clestra 세션의 SO Scan(`open_original`, `_login`, `call`), Clea 세션의 Marketing Post(`cached_thumb`, `get_thumb(..., "large")`). **시그니처를 바꾸려면 두 세션에 먼저 알린다.**

## 업무 절차

1. **NAS 업로드**: 사진을 NAS 공유 `photo` 또는 `pictures`에 올린다. 2026-12-11 계획: 아시아 전 지역이 Dropbox에 올리고 서울 사무실 NAS로 이중 백업한다. 폴더 이름과 Project 이름이 다르면 Project Match를 요청한다.
2. **매일 03:00 KST 동기화**(`enqueue_sync` → `sync_all`): 새 파일은 Project Photo로 만들고 썸네일을 받는다. 새 폴더면 Project References를 만든다. 엄격 자동 연결(`fill_projects_from_oc`)은 회사와 One Clestra 정보가 일치할 때만 Project를 넣는다.
3. **숨김 계산**(`propagate`): 아래 숨김 규칙 참고.
4. **Project Match에서 수동 연결**: 직원이 `/app/project-match?division=KR`(HK, CN, JP, SG)에서 앨범마다 후보 Project 클릭, Project 칸 직접 선택, 또는 "No project"를 고른다. Year 필터로 한 해씩 처리한다. 지정하면 앨범 사진 전체에 `project`가 들어간다(예: 2026-12-03 앨범 4개 지정 → 사진 1,144장).
5. **사진 보기**: Project Photo 목록·이미지 뷰에서 Division·Year·Industry·태그로 거른다. 사진 화면에서 미리보기(1920px), Download Original, Other Versions를 쓴다. Project 대시보드 Connections의 Photos에서도 연다.
6. **태그**: Frappe 기본 태그(왼쪽 사이드바). 여러 장은 이미지 뷰에서 체크 → Actions → Add Tags.
7. **외부 사용**: Clea의 Marketing Post 사진 선택기가 Visible 앨범부터 고른다(아래 마케팅 사진 규칙).

## 동기화 결과는 worker.log로 판정한다

- "Job OK"는 성공이라는 뜻이 아니다. worker.log에 찍힌 결과(`'share': 'photo'`, files, complete)를 읽는다.
- `'thumbs': 0, 'failed': 4, 'todo': 4`는 매번 나오는 정상 값이다(같은 4장이 계속 실패, 원인 미조사).
- 2026-12-10 01:36 UTC부터 worker.log, .1, .2, .3에 동시에 기록된다. `logs/worker.log*` 전체를 grep한다. worker.log 시각은 UTC, DB 시각은 KST.
- 일일 동기화 Scheduled Job Type은 2026-11-26에 수동 등록했다(cron `0 3 * * *`). 2026-11-23 이후 migrate가 없어 한 번도 돌지 않았기 때문이다.
- 야간 동기화는 Administrator 명의로 기록된다. Clea 명의로 바꿀지는 미정이다.
- **태그 손실 위험**: NAS에서 파일을 옮기거나 이름을 바꾸면 `sync_share`가 문서를 지우고 새로 만든다. 그 사진의 태그는 사라진다.
- **썸네일**: Synology가 아직 색인하지 않은 새 사진은 큰 BMP(목록용 약 2MB, 미리보기 약 8MB)를 준다. `as_jpeg(data, box)`로 JPEG(quality 85)로 바꾼다. 2026-11-26에 3,144장을 4.98GB → 87MB로 줄였다(`8798e4c3`).
- NAS 장애(2026-11-27 19:50 KST ~ 11-30 약 00:00 KST, 원인 불명): 11-28·11-29 동기화는 files 0, complete False. 썸네일 목록은 로컬 캐시라 계속 보였고, 미리보기·원본은 안 됐다.

## 숨김(restricted) 사진은 권한 훅으로만 가린다

- 계산식: `ifnull(r.disclosure,'')='Hidden' or ifnull(r.nas_path,'') like '%[ND]%' or p.nas_path like '%/Hidden/%'`
  - 앨범 disclosure가 Hidden
  - 앨범 `nas_path`에 `[ND]`
  - 사진 경로에 `/Hidden/` 하위 폴더(2026-11-26 추가, `ca651138` — EY KOREA/Hidden 187장이 공개로 들어온 사건 때문)
- 보기 권한: `Project Photo Confidential` 역할 또는 System Manager.
- 구현: 권한 훅 2개 — `get_permission_query_conditions`(조건 "`tabProject Photo`.`restricted` = 0")와 `has_permission`.
- **hooks.py가 깨지면 숨김 사진이 노출된다.** HUP 전 점검 때 Photo 세션은 project_photo 훅 3곳이 있는지 확인한다. 2026-12-03 hooks.py가 33초 동안 비었던 사고 때 Project Photo 요청은 0건이라 노출은 없었다.
- 코드에서 직접 SQL로 조회할 때도 반드시 `restricted = 0`으로 거른다.

## KC Auditor는 원본을 받을 수 없다

- 2026-12-03 구현(`70c5533f`), 모회사 감사 대응.
- `NO_ORIGINAL_ROLE = "KC Auditor"`. `can_download_original()`은 KC Auditor가 없거나 System Manager면 True.
- `download()` 첫머리에서 거절한다: "Original photos cannot be downloaded with this account."(PermissionError).
- 화면: Download Original 버튼은 회색(disabled), Other Versions 항목에는 disabled 클래스. 숨기지 않고 회색으로 둔 것은 세용님 요청이다.
- 480px 썸네일과 1920px 미리보기는 그대로 보인다. 미리보기를 480px로 줄일지는 미결(보드 92, 권장 480px).

## Project Match 페이지

| 항목 | 내용 |
|---|---|
| 위치 | `clestra_app/clestra_app/page/project_match/`, 화면 `/app/project-match?division=XX` |
| `get_queue(division=None, start=0, year=None)` | project가 비어 있고 no_project가 아닌 앨범. 반환: `division`, `year`, `years`(그 division의 연도 목록), `total`, `rows`. 다른 division에 없는 연도는 해제 |
| `set_project(name, project)` | 앨범에 Project 지정 → 사진으로 전파. "No project" 버튼도 있음 |
| 후보 표시 | `[p.mpr, p.job_id, p.contract_no, p.project_year]`. 예 "MITSUBISHI (미쓰비시) · 02191 · 000 · 2023" |
| 앨범 폼 "Find Project" | `project_candidates`, 같은 `rank_candidates` 사용 |

### 후보 순위와 국가 거르기 (2026-12-11, `project_references.py`)

- `rank_candidates`: 이름·키 일치 점수 순. 점수가 같으면(같은 Job의 여러 계약) `project_year`가 앨범 연도에 가까운 쪽이 위(예: "202305 MITSUBISHI" 앨범 → 2023 계약 000이 맨 위).
- `DIVISION_MPR = {"KR": "K", "HK": "VW", "JP": "J", "SG": "G", "CN": "V"}`. KR=K, HK=V·W는 세용님이 정했고, JP·SG·CN은 Photo 세션이 데이터 분포로 정했다(확인 대상).
- `_fits(p, ref, company)`: MPR 2번째 글자가 알파벳이면 그 글자로 판단, MPR이 없거나 숫자(000·001·110·113)면 회사로 판단. 회사와 MPR 글자가 다르면 MPR을 따른다(예: Clestra Hong Kong 소속 G Project 34건은 SG 앨범 후보). V는 HK와 CN 양쪽 후보에 나온다.
- 밤마다 도는 엄격 자동 연결은 여전히 회사 기준이다. Project 직접 입력 칸은 거르지 않는다.
- MPR 분포(2026-12-11): K 1,637; V 1,054(모두 China); W HK 455·Korea 81; G Singapore 477·HK 34·Korea 33; J K.K. 385·Korea 41; P India 21·Korea 18; F France; 숫자 MPR 7건; MPR 없음 735건(443건 Korea). MPR 문자 정의는 [코드·ID 체계](#codes).
- 2026-12-03 수정: Link 칸 change가 두 번 와서 저장 요청이 둘 나가 "Document has been modified" 오류 → `r.saving` 가드(`ea6f416f`).

## AI 사진 태그 (v4, 시험 단계)

### v4 라벨 38개

| 그룹 | 라벨 |
|---|---|
| 유리·칸막이 | Steel Partition, Switchable Glass, Translucent Glass, Color Glass, Corrugated Glass, Mosaic Glass, Glass Film, Curved Glass, French Window(Crittall 포함), Transom |
| 문 | Sliding Door, Swing Door, Pair Door, Glass Door, Wood Door, Steel Door |
| 블라인드 | Blind(칸막이에 달린 가로 살 블라인드, 수동·전동), Roller Blind |
| 철물 | Lever Handle, Pull Handle, Pivot Hinge, Butt Hinge, Lock / Cylinder(기계식만), Security Lock, Door Closer, Room Booking System |
| 공간 | Operable Wall, POD, Cleanroom, Equipment Opening, Greenery, Detail Close-up |
| 바닥 | Carpet Floor, Wood Floor, Concrete Floor, Tile / Stone Floor |
| 천장 | Suspended Ceiling, Open Ceiling |

- **색 태그 14개**: White, Black, Grey, Silver, Wood, Beige, Brown, Bronze, Gold, Blue, Green, Red, Orange, Yellow. 칸막이 프레임·패널·문·POD 색만 붙이고, 가구·바닥·천장 색은 붙이지 않는다.

### 태그 규칙 (세용님 결정 포함)

- LED Profile은 제거. Manifestation 대신 Glass Film(유리 일부만 가림).
- Double Door 대신 Pair Door. Auto Blind는 Blind(2026-12-03).
- Greenery는 벽·화단에 심은 식물만. 화분은 개수와 상관없이 제외(2026-12-03).
- 앨범 이름과 Additional Features는 힌트로만 쓰고, **사진에 보이는 것만** 태그한다.
- Switchable Glass 정의 변경안(미확인): 뿌연 유리는 Translucent Glass. Switchable Glass는 앨범 이름이나 Additional Features에 switchable이 있을 때만.
- 사진으로 판단할 수 없어 태그로 만들지 않는 것 — 세용님 원칙 "Sales Order 정보로 Project에서 보여 준다":
  - single/double glazed, Acoustic, Fire-rated, Clestra 색 코드, CL300 같은 제품 코드, 프로젝트별 사양
  - 도면·Construction details(Project의 확장 기능)
  - 나라별 태그(Division 필터 사용)

### 시범 운용

| 항목 | 값 |
|---|---|
| 모델 | Claude Haiku 5.5(`claude-haiku-5-5`), json_schema 구조화 출력, effort medium |
| 입력 | 480×320 썸네일, 예시 사진 7장에 prompt cache |
| API 키 | Clestra Bot Settings에서 `get_password`로 읽고 출력하지 않음 |
| 실행 | `cd sites && ../env/bin/python label_pilot_v4.py <outdir> dry`(시험) 또는 `... apply`. apply는 Clea 명의로 `DocTags` 태그를 붙임 |
| 비용 | 전체 약 3만 장 실행 시 약 $10(Batch 약 $5) |
| 결과물 | 서버 `backup-local/photo-label-pilot/`(label_pilot_v3/v4 .py/.csv/.html) |

- v4 약점: Steel Door / Steel Partition 오탐, Corrugated·Mosaic Glass가 무늬 필름에 반응, 480px에서 Butt Hinge를 못 찾음.
- 표본 100장에 없던 라벨: Transom, Roller Blind, Color Glass, POD, Greenery, Door Closer, Switchable Glass.
- 전체 실행은 세용님 결정 대기(보드 5). 태그 쓰기 권한도 보류(보드 9).

### 이미지 뷰 체크박스

- 코어 버그로 썸네일 img가 체크박스를 덮는다. `project_photo_list.js` 최상단에서 `.image-view-item .list-row-checkbox{position:relative;z-index:2}`를 넣는다(`0facfca6`).
- ImageView는 `listview_settings.onload`를 부르지 않으므로 파일 최상단에 둔다.

## 마케팅에 쓸 수 있는 사진 규칙

Clea 세션이 구현한 Marketing Post 사진 선택기의 규칙이다(2026-12-09 세용님 결정). 게시물 자체는 [마케팅](#marketing).

1. Visible 앨범을 먼저 쓴다. Visible을 다 쓴 뒤에만 NC(Disclosure 빈 값) 앨범을 쓴다.
2. NC 앨범은 AI로 배경·색·로고를 바꾼 **1장만** 쓴다. 고객 이름과 고객을 짐작할 단서를 넣지 않고 "AI-edited image" 라벨을 붙인다.
3. 숨김 사진, Hidden 앨범, 이름에 `내부`·`internal`·`대외비`·`비공개`가 들어간 앨범은 제외한다.
4. 앨범 하나·프로젝트 하나에 한 번만 게시한다.
5. 앨범은 사진 4장 이상이어야 한다. 캐러셀(2~5장)은 Visible 앨범만.
6. 게시 사진은 2024년 이후로 제한한다(2026-12-10 결정). 폼의 Photo Age Limit 기본값은 3년.
7. NAS가 응답하지 않으면 그 사진은 건너뛴다. 큰 이미지(1920px)는 게시물에 저장하고 원본은 받지 않는다.

- 2026-12-08: 사진 1,000장 + POD 53장 분석으로 AI 이미지 옵션(회의실 구성, POD 크기·환기, 촬영 시점, 문 색 12색)을 제안해 Clea 세션에 넘겼고, 세용님이 네 가지 모두 채택했다.

## 운영 메모

- 테스트: `test_project_photo.py` 6개. `cd sites && ../env/bin/python -m clestra_app.clestra_app.doctype.project_photo.test_project_photo`(모두 통과).
- 데이터 수정은 Clea 명의(`as_clea()` / `clea.run`), 스키마 작업만 Administrator([Clea·AI](#clea-ai)).
- 서버 백업 폴더(`/home/frappe/backup-local/`): `photo-label-pilot/`, `ai-image-option-scan/`(scan_1000.jsonl 등), `ai-image-package/`, `additional-features-rename-20261203/`, `project-merge-20261127/`.
- NAS 보안 점검(보드 54, 2026-12-03 Done): 필요한 DSM 버전 이상을 충족. 세용님이 PHP 8.2·Node.js를 지워 관련 공지가 해당되지 않음. 사진 기능은 정상([보안 원칙](#security)).
- AI Image Generation(Gemini) 1단계 패키지는 Photo 세션이 설치(`13de1041`)한 뒤 Clea 세션으로 넘겼다(2026-12-07, 보드 105).
- 위키에는 Project Photo 전용 페이지가 없다. 사진 링크는 `eclestra.com/app/project-photo/<name>` 형식을 쓴다.

## 결정 이력

- 2026-11-26 — 앨범 안 `Hidden` 하위 폴더도 숨김(`ca651138`) — EY KOREA/Hidden 187장이 공개로 들어옴
- 2026-11-26 — 일일 NAS 동기화 Scheduled Job Type 수동 등록(cron `0 3 * * *`) — migrate가 없어 한 번도 돌지 않았음
- 2026-11-26 — AI 태그 v2: LED Profile 제거, Glass Film, Pair Door, Sliding/Curved/French Window/Operable Wall/POD/Greenery, 색 태그(Wood 포함) — 세용님 지시
- 2026-11-26 — 태그 권한은 나중에 결정 — 세용님 "권한은 나중에 생각할게요" (보드 9 On Hold)
- 2026-11-26 — 썸네일 BMP → JPEG 변환(`8798e4c3`) — 캐시 4.98GB → 87MB
- 2026-11-27 — 프로젝트 이름은 바꾸지 않고 후보에 "계약번호 · 연도" 표시, 연도 가까운 순 정렬(`e813390d`) — 링크·복사본 11,000여 건 영향 회피, 같은 Job의 여러 계약 구분
- 2026-12-03 — Project Photo 관련 일은 Photo 세션이 맡음 — 세용님 지시
- 2026-12-03 — KC Auditor는 사진은 보고 원본은 못 받음, 버튼은 회색(`70c5533f`) — 모회사 감사 대응
- 2026-12-03 — Auto Blind → Blind(AI 태그·Additional Features 모두), Greenery에서 화분 제외 — 세용님 보드 댓글
- 2026-12-03 — Project Match 이중 저장 오류 수정(`ea6f416f`) — Link change 이벤트 중복
- 2026-12-07 — AI 태그 v4(라벨 38개) 시험, 사진으로 못 보는 항목 제외 — HK 영업팀·CHKK 피드백
- 2026-12-09 — 마케팅은 Visible 앨범 먼저, NC 앨범은 AI 편집 1장·고객명 없이 — 세용님 결정
- 2026-12-10 — 게시 사진은 2024년 이후 — 세용님 결정
- 2026-12-11 — Project Match 후보를 MPR 2번째 글자로 거름(KR=K, HK=V·W), Year 필터 추가, 경로 표시 "Projects" — 세용님 요청
- 2026-12-11 — 아시아 전 지역 사진은 Dropbox 업로드 + 서울 NAS 이중 백업, 폴더명 ≠ Project 이름이면 Project Match 요청 — 세용님 계획

## 미결 사항

- [ ] 2026-11-23 — 새 앨범 Project 연결: 967개 중 20개 완료, 945개 대기, 연도 0 앨범 410개 — Waiting on Seyong, division 담당자에게 메일 요청 예정 (보드 #Photo 6)
- [ ] 2026-11-26 — AI 태그 100장 재시험 v4 결과 검토: CSV "correct?" 표시, Switchable Glass 정의 변경 확인, 전체 약 3만 장 실행 여부 — Waiting on Seyong (보드 #Photo 5)
- [ ] 2026-11-26 — AI 태그 쓰기 권한을 Projects User·Sales에 열지 — On Hold (보드 #Photo 9)
- [ ] 2026-11-30 — Project의 Disclosure가 사진 숨김에 반영되지 않음. Disclosure/Industry 원천을 Project로 할지 앨범으로 할지(권장 Project). 결정 전에는 `nas.py`를 고치지 않음 — Waiting on Seyong (보드 #Photo 62)
- [ ] 2026-12-03 — KC 감사 계정 미리보기 1920px 유지 또는 480px 축소(권장 480px) — Waiting on Seyong (보드 #Photo 92)
- [ ] 2026-12-09 — "내부용" 앨범 2개("네이버1784(내부용)" 67장, "아마존(내부활용)- 휠체어폰부스" 36장)가 숨김 처리 안 됨. 마케팅은 이름 필터로 제외 중 — 숨김 전환 미정
- [ ] 2026-12-09 — 사진이 똑같은 중복 앨범(MITSUBISHI 279장, 폭스바겐 293장) — 정리 미정
- [ ] 2026-12-11 — Photo 변경 미커밋(`project_references.py`, `page/project_match/*.py·js`, `test_project_photo.py`, `project_photo.js`, `project_photo_list.js`) — 커밋 승인 대기 (보드 #Photo)
- [ ] 2026-12-11 — Project References(앨범) 화면 경로도 "Projects"로 바꿀지 — 세용님 답 대기
- [ ] 2026-12-11 — JP=J, SG=G, CN=V 후보 매핑 확인 — 세용님 확인 필요
- [ ] 2026-11-28 — NAS에 연결할 수 없을 때 동기화를 오류로 기록하는 개선 — 제안만, 요청 없음
- [ ] 상시 — 썸네일 4장이 매번 실패 — 원인 미조사
- [ ] 상시 — 야간 NAS 동기화를 Clea 명의로 기록할지 — 미정

## 관련 페이지

- [마케팅](#marketing) — Marketing Post가 사진을 쓰는 방식
- [Project · Project Group · Job ID](#project) — Project 레퍼런스 필드, 대시보드 Connections
- [One Clestra 레거시 이관](#one-clestra) — SO Scan이 같은 `nas.py`를 씀
- [계정·권한·HR](#permissions) — KC Auditor, Custom DocPerm
- [코드·ID 체계](#codes) — MPR 문자
- [Clea·AI](#clea-ai) · [보안 원칙](#security) · [서버·배포 운영](#server-ops)
- [결정 로그](#decisions) · [미결 사항](#open-issues)

## 출처

- 세션 "Photo" — 2026-11-26 ~ 2026-12-14(2026-11-23 ~ 11-25 최초 구현은 요약으로만 반영)
- 세션 "Wiki" — 2026-11-27 ~ 2026-12-14
- 세션 "eClestra Main" — 2026-12-03 ~ 2026-12-14(NAS 접근 방식, 숨김 사진 노출 사고 분석)
- 세션 "Project & Project Group" — 2026-11-27 ~ 2026-12-14(Project 레퍼런스 필드)
- 세션 "Clea" — 2026-12-11 ~ 2026-12-14(마케팅 사진 규칙 구현)
- 보조: 로컬 저장소 스냅샷의 `project_references.json`(앨범 기본 필드, 운영본과 다를 수 있음)
