---
name: photo-ai-labeling
description: Project Photo 사진에 AI로 태그(라벨·색)를 붙이는 시험(pilot)과 그 라벨 체계. 사진 검색·필터의 기반
aliases: ["AI 사진 태그", "AI photo labeling", "AI 라벨링", "photo label pilot", "AI 사진 태그 100장 재시험", "label pilot"]
metadata:
  type: process
---
## 방식
- 모델은 Haiku 5.5(`claude-haiku-5-5`), `output_config`의 effort medium과 json_schema 형식으로 호출하고, `~/photo-cache/thumbs/<name>.jpg`의 480x320 썸네일을 입력한다 [source: session-photo-part2 | as-of: 2026-12-07]
- 참고 사진 7장을 예시로 캐시해 함께 주고, API 키는 Clestra Bot Settings에서 읽는다 [source: session-photo-part2 | as-of: 2026-12-07]
- 실행: `sites`에서 `../env/bin/python <script> <outdir> [dry|apply]`; dry는 API 호출 없음, apply는 태그를 Clea 이름으로 기록 [source: session-photo-part2 | as-of: 2026-12-07]
- 스크립트·결과 보관: `/home/frappe/backup-local/photo-label-pilot/` (`label_pilot_v3.py`, `label_pilot_v4.py`, `label_pilot_v4.csv`, `label_pilot_v4.html` 등) [source: session-photo-part2 | as-of: 2026-12-07]
- 교훈: 참고 답안은 보이는 것(손잡이 등)을 모두 적어야 한다. 아니면 모델이 빠뜨리는 법을 배운다; "절대 추측하지 말라" 문구는 하드웨어 재현율을 떨어뜨렸다 [source: session-photo-part2 | as-of: 2026-12-07]
- 2차 패스 시스템 문장: "For every door in the photo, look closely at its edge and frame: handles, hinges, locks, closers, card readers and booking screens are small but must be tagged whenever they can be seen. Do not tag hardware that is hidden or out of view." [source: session-photo-part2 | as-of: 2026-12-07]
## v4 라벨 체계 (38개 + 색 14개)
- v4 라벨 38개: Steel Partition, Switchable Glass, Translucent Glass, Color Glass, Corrugated Glass, Mosaic Glass, Glass Film, Curved Glass, French Window (Crittall 포함), Transom, Sliding Door, Swing Door, Pair Door, Glass Door, Wood Door, Steel Door, Blind (칸막이에 달린 베니션 포함), Roller Blind, Lever Handle, Pull Handle, Pivot Hinge, Butt Hinge, Lock / Cylinder (기계식만), Security Lock, Door Closer, Room Booking System, Operable Wall, POD, Cleanroom, Equipment Opening, Greenery, Detail Close-up, Carpet Floor, Wood Floor, Concrete Floor, Tile / Stone Floor, Suspended Ceiling, Open Ceiling [source: session-photo-part2 | as-of: 2026-12-07]
- 색 14개는 v3와 같다 [source: session-photo-part2 | as-of: 2026-12-07]
- v4에서 바뀐 것: Handle을 Lever Handle·Pull Handle로 나눔, Auto Blind를 Blind로 이름 바꾸고 수동 베니션 블라인드까지 포함, French Window가 Crittall 스타일 유리도 포함 [source: session-photo-part2 | as-of: 2026-12-07]
- v4 추가 요청은 [[chris-lai]](HK 영업팀)와 [[takako-suzuki]](CHKK 팀) 이메일에서 왔다 [source: session-photo-part2 | as-of: 2026-12-07]
- Crittall은 French Window로 처리되지만 그 단어로 검색되지는 않는다 [source: session-photo-part2 | as-of: 2026-12-07]
- 사진 태그에서 뺀 것: 단판/이중유리, Acoustic, Fire-rated, Clestra 색상 코드, CL300 같은 제품 코드, 프로젝트 사양 — 이 정보는 Project에서 Sales Order 데이터로 확인하게 한다([[seyong]] 원칙) [source: session-photo-part2 | as-of: 2026-12-07]
- Switchable Glass 규칙 변경안(불투명 판 = Translucent Glass, 앨범에 언급이 있을 때만 Switchable)은 세용님 확인 대기다 [source: session-photo-part2 | as-of: 2026-12-07]
## v4 시험 (100장)
- 표본: v3와 같은 70장 + 목표 표본 30장(클린룸 앨범 12, "2.All Steel(AS)" 6, Credit Suisse 블라인드 앨범 6, "202308 폭스바겐그룹코리아 (Mplus DV & Sliding Door)" 6) [source: session-photo-part2 | as-of: 2026-12-07]
- v4 1차 패스는 하드웨어 재현율이 떨어졌다(v3 사진에서 Handle 15 → 7); 문구와 정의를 고치고 참고 답안 3개에 Pull/Lever Handle과 Glass Door를 더한 2차 패스는 15개 중 14개를 유지하고 5개를 더 찾았다 [source: session-photo-part2 | as-of: 2026-12-07]
- 잘 된 것: Lever/Pull Handle, Blind, Cleanroom, 바닥, 천장, Translucent Glass [source: session-photo-part2 | as-of: 2026-12-07]
- 약한 것: Steel Door(검은 유리문 오탐), Steel Partition(누락·의심), Corrugated·Mosaic Glass(각 1회, 둘 다 인쇄 필름), Butt Hinge는 480px에서 못 찾음 [source: session-photo-part2 | as-of: 2026-12-07]
- 한 번도 안 쓰인 라벨: Switchable Glass, Color Glass, Transom, Roller Blind, Butt Hinge, Door Closer, POD, Greenery [source: session-photo-part2 | as-of: 2026-12-07]
- v4 결과 검토(CSV 오답 표시)와 전체 실행 여부는 보드 5번 주제로 [[seyong]] 결정 대기다 [source: session-photo-part2 | as-of: 2026-12-07]
- AI 사진 태그 권한은 보드 9번 주제로 보류(On Hold) 상태다 [source: session-photo-part2 | as-of: 2026-12-07]
## 외부 피드백 답장
- 2026-12-07 Chris와 Takako에게 보낼 답장은 단체 발송이라 한 통으로 합쳤다(사용자 지적) [source: session-photo-part2 | as-of: 2026-12-07]
- 답장에서 [[chris-lai]]에게 `/app/project-match?division=HK`에서 eClestra Project에 아직 연결되지 않은 HK 사진 폴더 150개를 연결해 달라고 부탁했다 [source: session-photo-part2 | as-of: 2026-12-07]
- 답장에서 [[takako-suzuki]]에게 모자이크 유리와 장비 패널 개구부 예시 사진을 부탁했다 [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-11 전체 대상("Dear all") 영문 메일 초안: v4 결과 공유(손잡이 15장 중 14장 + 새로 5장), 첨부 CSV의 마지막 열에 틀리거나 빠진 태그를 표시해 회신 요청, 검토 뒤 약 30,000장 전체에 태그를 붙인다 [source: session-photo-part2 | as-of: 2026-12-11]
- 첨부 파일: `label_pilot_v4.csv`(열: photo, album, set, v4 ai labels, v3 ai labels, error, correct?), 사진 보기용 `label_pilot_v4.html` [source: session-photo-part2 | as-of: 2026-12-11]
- 태그가 없어서 Marketing Post 사진 선택에서 사람 얼굴이 나온 사진을 자동으로 거를 수 없다 [source: session-photo-part2 | as-of: 2026-12-09]
## 전체 실행 비용 추정
- v4 2차 패스 비용 $0.034, 두 패스 합계 $0.065(100장, 95장 라벨, 오류 0) [source: session-photo-part2 | as-of: 2026-12-07]
- 약 30k장 전체 실행 추정 약 $10(Batch API면 약 $5) [source: session-photo-part2 | as-of: 2026-12-07]
