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
