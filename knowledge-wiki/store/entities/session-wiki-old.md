---
name: session-wiki-old
description: Claude Code 작업 세션 "Wiki(보관된 첫 세션)". 2026-11-26까지 4개 언어 위키 QR 페이지 정리와 Job ID 국가 매핑 통일을 한 첫 Wiki 세션(이후 session-wiki가 이어받음)
aliases: ["Wiki(보관된 첫 세션) 세션", "Wiki(보관된 첫 세션)", "Wiki (archived)"]
metadata:
  type: workstream
---
## 범위·기간
- 보관된 첫 Wiki 세션("Wiki (archived)")이며, eClestra Frappe Wiki([[eclestra-wiki]], 4개 언어 Space)와 Job ID 로직([[code-job-id]])을 함께 다뤘다. [source: session-wiki-old | as-of: 2026-11-26]
- 이 자료가 다루는 기간: 2026-11-26 11:33~11:52 UTC(압축 요약에 그 이전 작업 포함). [source: session-wiki-old | as-of: 2026-11-26]

## 주요 산출물
- Item QR·Packing QR 위키 4개 언어 QR Code 사이드바 그룹 정리와 번역 미러링. [source: session-wiki-old | as-of: 2026-11-26]
- Project Group job_id stale preview 충돌 수정, One Clestra 정본 우선 재부여 정책(`reassign_native_group_job_id` + 알림), 뒤 4자리 편집 허용·첫 자리 고정 검증, job_id description 갱신([[doctype-project-group]]). [source: session-wiki-old | as-of: 2026-11-26]
- 전 회사 Job ID 생성 전수조사와 job-id·project-codification 위키(4개 언어) 매핑 통일(1=China, France/USA 문서에서 제거). [source: session-wiki-old | as-of: 2026-11-26]
- Item QR 위키 스크린샷 추가와 촬영 중 발견한 버그 2건 수정(Remark `<br>`, Zone 수량 `[object Object]`)([[doctype-item-qr]]). [source: session-wiki-old | as-of: 2026-11-26]
- 작업 기록은 메모리 `project_job_id_division_rule.md`에 이어 붙였다. [source: session-wiki-old | as-of: 2026-11-26]

## 결정·교훈
- 세션은 앞서 "플래그가 코드 어디에도 없다"고 잘못 보고했다가(`apps/`만 검색) `analysis_scripts/`에서 확인해 바로잡았다. [source: session-wiki-old | as-of: 2026-11-26]

## 끝 상태(2026-11-26)와 이후
- Item QR 버그 수정 3개 파일(`item_qr.js`, `zebra_print.py`, `www/qr_item.html`)은 미커밋이었다(~2026-12-03까지). [source: session-wiki-old | as-of: 2026-11-26]
- 세 파일은 2026-12-03 00:21 UTC 커밋 d176754e로 커밋됐다(Remark `<br>` 줄바꿈 표시, 라벨 한 줄에서는 " / ", /qr-item Zone 수량 `[object Object]` 수정) [source: repo-git-log-part2 | as-of: 2026-12-03]

## 미결(이 세션 종료 시점)
- Packing QR 위키 스크린샷은 QR 세션 작업이 끝날 때까지 보류 제안, 사용자 답 대기. [source: session-wiki-old | as-of: 2026-11-26]
- Clestra Crissier·Clestra UK를 `COMPANY_COUNTRY`에 넣을지 사용자 미답이었다(~2026-11-27까지). [source: session-wiki-old | as-of: 2026-11-26]
- 2026-11-27 [[session-wiki]]에서 보드 주제 2(Crissier/UK를 Job ID 국가 목록에서 제외)가 Done이 됐다. [source: session-wiki | as-of: 2026-11-27]
