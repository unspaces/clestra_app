---
name: nas-photo-sync
description: 매일 03:00 KST에 Synology NAS의 사진 공유 폴더를 eClestra Project Photo로 동기화하는 정기 작업
aliases: ["NAS 동기화", "NAS sync", "NAS 사진 동기화", "photo sync"]
metadata:
  type: process
---
## 동작·확인 방법
- 매일 03:00 KST에 [[synology-nas]]의 photo 공유 폴더를 [[doctype-project-photo]]로 동기화한다 [source: session-photo-part2 | as-of: 2026-12-07]
- "Job OK"는 성공을 뜻하지 않는다; `logs/worker.log`에 찍힌 결과(`'share': 'photo'` 줄의 files, complete)를 읽어야 한다; `thumbs failed 4/4`는 정상이다 [source: session-photo-part2 | as-of: 2026-12-07]
- NAS 자격 증명은 권한 600의 자격 증명 파일에서만 읽고 명령줄이나 대화에 두지 않는다 [source: session-photo-part2 | as-of: 2026-12-07]
- 야간 NAS 동기화도 Clea 이름으로 기록할지는 사용자 확인 전이라 Administrator로 두었다 [source: session-photo-part2 | as-of: 2026-12-07]
## 결과 기록
- 2026-12-03 ~ 12-06 03:00 KST 실행 모두 complete True, 30,312 파일, 추가·삭제 0 [source: session-photo-part2 | as-of: 2026-12-06]
- 2026-12-07 03:00 실행 정상 완료, 30,312장, 추가·삭제 없음 [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-08 03:00 정상: photo 폴더 21,576, pictures 폴더 8,736, 새로 생기거나 바뀌거나 지워진 파일 없음, 썸네일 같은 4장 계속 실패 [source: session-photo-part2 | as-of: 2026-12-08]
- 2026-12-10 03:00 정상(추가·변경·삭제 0, 썸네일 4장 실패); 2026-12-11·12-12·12-13·12-14 03:00 동기화도 정상, 30,312장·숨김 1,557장 변동 없음 [source: session-photo-part2 | as-of: 2026-12-14]
- 2026-12-10 01:36 UTC부터 worker.log, .1, .2, .3이 동시에 쓰이므로(root 소유) 동기화 확인은 `logs/worker.log*` 전체를 grep해야 한다(동기화 줄이 worker.log.4에서 발견된 적 있음) [source: session-photo-part2 | as-of: 2026-12-11]

## 구성과 등록 (part1)
- 대상 공유 폴더는 `photo`와 `pictures` 두 개다(SHARES) [source: session-photo-part1 | as-of: 2026-11-26]
- `sync_all()`은 공유 폴더마다 `sync_share`를 돌린 뒤 `refresh_primary`, `fill_projects_from_oc`, `fill_all_from_projects`, `propagate`, `prefetch_thumbs` 순으로 실행한다 [source: session-photo-part1 | as-of: 2026-11-26]
- `enqueue_sync()`는 동기화를 long 큐에 job_id `project_photo_nas_sync`로 넣으며, 동기화는 별도 프로세스라 서버 재시작에 끊기지 않는다 [source: session-photo-part1 | as-of: 2026-11-26]
- `sync_share`는 NAS 경로가 사라지면 문서를 지우고 다시 넣으므로, 파일을 옮기거나 이름을 바꾸면 그 사진의 태그가 사라진다 [source: session-photo-part1 | as-of: 2026-11-26]
- `hooks.py` `scheduler_events`에 `"0 3 * * *": ["clestra_app.clestra_app.doctype.project_photo.nas.enqueue_sync"]`가 있다 [source: session-photo-part1 | as-of: 2026-11-26]
- 사고: `hooks.py`에 넣은 scheduler 항목은 migrate(`sync_jobs`) 때에만 Scheduled Job Type으로 등록되는데, 2026-11-23 추가 후 migrate가 없어 11-23~11-26 매일 동기화가 한 번도 돌지 않았다(사용자가 NAS Pictures에 올린 사진이 안 보인다고 보고) [source: session-photo-part1 | as-of: 2026-11-26]
- 조치: 2026-11-26 수동 동기화를 돌렸고, Scheduled Job Type 등록(Method `clestra_app.clestra_app.doctype.project_photo.nas.enqueue_sync`, Frequency Cron, Cron Format `0 3 * * *`)은 자동 권한 검사가 막아 사용자 승인 뒤 2026-11-26 07:02 이전에 등록됐다 [source: session-photo-part1 | as-of: 2026-11-26]

## 결과 기록 (part1)
- 2026-11-26 수동 동기화: photo 공유 21,576 파일(추가 0), pictures 공유 8,736 파일 중 3,334 추가(`/pictures/2022` 101, `2023` 1,004, `2024` 1,303, `2025` 756, `2026` 170) → 새 앨범 42개, 자동 Project 연결 0, 썸네일 3,336 성공·4 실패, 전체 Project Photo 30,312장 [source: session-photo-part1 | as-of: 2026-11-26]
- 새 앨범 예: 20240610_쇼룸오프닝이벤트 350, Volkswagen (2023) 293, 202305 MITSUBISHI (2023) 279, Seoul Showroom 248, 2310_DLA PIPER 207, 2501_S&I Corp 205, EY KOREA 197, JYP Entertainment, 2506_SYNOPSYS [source: session-photo-part1 | as-of: 2026-11-26]
- 이 동기화에서 `/pictures/2024/EY KOREA/Hidden/` 사진 187장이 모두에게 보이게 들어온 문제가 드러나 비공개 규칙을 고쳤다([[doctype-project-photo]]) [source: session-photo-part1 | as-of: 2026-11-26]

## hooks.py 현재 등록 (repo, 2026-12-14)
- 2026-12-14 hooks.py `scheduler_events.cron`에 `"0 3 * * *": ["clestra_app.clestra_app.doctype.project_photo.nas.enqueue_sync"]`가 있고 주석은 "매일 03:00 — 서울 NAS 사진 폴더 → Project Photo 동기화(long 큐에 넣기만 한다)"다 [source: repo-hooks | as-of: 2026-12-14]
- 같은 NAS를 쓰는 SO Scan 동기화(`so_scan.enqueue_sync`)는 겹치지 않게 매일 4시(KST)에 돈다([[doctype-so-scan]]) [source: repo-hooks | as-of: 2026-12-14]

## nas.py 동작 (session-photo-part1, 커밋 8798e4c3)
- Synology가 아직 색인하지 않은 새 사진은 썸네일 API가 큰 BMP(목록용 약 2MB, 미리보기 약 8MB)를 준다; 커밋 8798e4c3의 `as_jpeg(data, box)`가 JPEG가 아니면 JPEG(quality 85)로 줄이고, `get_thumb`는 medium이면 480, 그 외 1920 크기로 돌려준다 [source: session-photo-part1 | as-of: 2026-11-28]
- 이 BMP 때문에 AI 라벨 시험에서 400 "Image format image/jpeg not supported" 오류가 났고, `as_jpeg` 수정과 함께 이미 저장된 썸네일도 그 자리에서 변환했다 [source: session-photo-part1 | as-of: 2026-11-28]
- `_login` 실패는 5분간 기억해 재시도를 막고, 세션 오류 코드 `SESSION_ERRORS={105,106,107,119}`면 다시 로그인한다; `_post` 시간 제한은 30초, SID는 캐시 키 `nas_photo:sid`에 둔다; 접속 주소는 site config `nas_photo_url`에서 읽는다 [source: session-photo-part1 | as-of: 2026-11-28]
- SO Scan이 `nas.py`의 `open_original`·`_login`·`call`을 재사용하므로, 이 함수들의 시그니처를 바꾸려면 먼저 #2 One Clestra 세션에 알려야 한다 [source: session-photo-part1 | as-of: 2026-11-28]
- 매일 동기화는 2026-11-27 03:00(KST)에 정상 실행됐다(Job OK, 29분, 새 사진 0장) [source: session-photo-part1 | as-of: 2026-11-28]
- NAS가 2026-11-27 16시(KST)께부터 Tailscale에서 꺼져 DSM API가 시간 초과됐고, NAS가 돌아오기 전까지는 그날 밤 03:00 동기화와 사진 미리보기·다운로드도 실패할 것으로 안내됐다 [source: session-photo-part1 | as-of: 2026-11-28]
