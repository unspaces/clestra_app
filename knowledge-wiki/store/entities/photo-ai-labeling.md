---
name: photo-ai-labeling
description: Project Photo 사진(약 3만 장)에 AI로 태그(라벨·색)를 붙이는 시험(pilot)과 그 라벨 체계(현재 v4: 38개 + 색 14개). 사진 검색·필터의 기반이며 전체 실행은 결정 대기
aliases: ["AI 사진 태그", "AI photo labeling", "AI 라벨링", "photo label pilot", "AI 사진 태그 100장 재시험", "label pilot"]
metadata:
  type: process
---
## Current picture
- [[doctype-project-photo]] 사진에 AI로 라벨·색 태그를 붙이는 시험이며, 모델은 Haiku 5.5(`claude-haiku-5-5`, [[claude-api]])이고 480x320 썸네일을 입력한다 [source: session-photo-part2 | as-of: 2026-12-07]
- 현재 라벨 체계는 v4: 라벨 38개 + 색 14개이며, v2 16개에 Chris 제안 9개, Takako 제안 8개, 공통 3개를 더하고 Handle·Hinge를 둘로 나눴다 [source: session-photo-part1 | as-of: 2026-12-07]
- 사진 태그에서 뺀 것: 단판/이중유리, Acoustic, Fire-rated, Clestra 색상 코드, CL300 같은 제품 코드, 프로젝트 사양 — Project에서 Sales Order 데이터로 확인한다([[seyong]] 원칙) [source: session-photo-part2 | as-of: 2026-12-07]
- 바뀐 규칙(2026-12-03): Auto Blind → Blind(칸막이에 달린 블라인드, 수동·전동), Greenery는 설계로 들어간 식물만이고 화분은 제외 [source: session-photo-part1 | as-of: 2026-12-03]
- 라벨 변경은 시험용 라벨 규칙에만 들어갔고 운영 태그 데이터는 바뀌지 않았다 [source: session-photo-part1 | as-of: 2026-12-03]
- v4 2차 패스: 손잡이 사진 15장 중 14장을 유지하고 5장을 더 찾았다; 약한 것은 Steel Door 오탐, Steel Partition 누락, 480px에서 못 찾는 Butt Hinge [source: session-photo-part2 | as-of: 2026-12-07]
- 비용: v4 두 패스 합계 100장 $0.065, 약 30k장 전체 실행 추정 약 $10(Batch API면 약 $5) — 앞선 v3 기준 $3~7 추정을 대체 [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-11 전체 대상 영문 메일 초안: v4 결과 CSV의 마지막 열에 틀리거나 빠진 태그를 표시해 회신받은 뒤 약 30,000장 전체에 태그를 붙인다 [source: session-photo-part2 | as-of: 2026-12-11]
- 결정 대기: v4 결과 검토와 전체 실행(보드 5번), AI 사진 태그 권한(보드 9번, On Hold), Switchable Glass 규칙 변경안 [source: session-photo-part2 | as-of: 2026-12-07]
- 태그가 없어서 Marketing Post 사진 선택에서 사람 얼굴이 나온 사진을 자동으로 거를 수 없다 [source: session-photo-part2 | as-of: 2026-12-09]
- 다른 절: 방식, v4 라벨 체계, 이력(시작과 v1~v3, v4 준비와 실행), v4 시험 결과, 외부 피드백 답장, 전체 실행 비용 추정, 문제·미결 [source: session-photo-part2 | as-of: 2026-12-07]

## 방식
- 모델은 Haiku 5.5(`claude-haiku-5-5`, [[claude-api]]), `output_config`의 effort medium과 json_schema 형식으로 호출하고, `~/photo-cache/thumbs/<name>.jpg`의 480x320 썸네일을 입력한다 [source: session-photo-part2 | as-of: 2026-12-07]
- 참고 사진 7장을 예시로 캐시해 함께 주고, API 키는 Clestra Bot Settings([[doctype-clestra-bot-settings]])에서 읽는다 [source: session-photo-part2 | as-of: 2026-12-07]
- 실행: `sites`에서 `../env/bin/python <script> <outdir> [dry|apply]`; dry는 API 호출 없음, apply는 태그를 [[clea]] 이름으로 기록 [source: session-photo-part2 | as-of: 2026-12-07]
- 스크립트·결과 보관: `/home/frappe/backup-local/photo-label-pilot/` (`label_pilot_v3.py`, `label_pilot_v4.py`, `label_pilot_v4.csv`, `label_pilot_v4.html` 등) [source: session-photo-part2 | as-of: 2026-12-07]
- 교훈: 참고 답안은 보이는 것(손잡이 등)을 모두 적어야 한다. 아니면 모델이 빠뜨리는 법을 배운다; "절대 추측하지 말라" 문구는 하드웨어 재현율을 떨어뜨렸다 [source: session-photo-part2 | as-of: 2026-12-07]
- 2차 패스 시스템 문장: "For every door in the photo, look closely at its edge and frame: handles, hinges, locks, closers, card readers and booking screens are small but must be tagged whenever they can be seen. Do not tag hardware that is hidden or out of view." [source: session-photo-part2 | as-of: 2026-12-07]

## v4 라벨 체계 (38개 + 색 14개)
- v4 라벨 38개: Steel Partition, Switchable Glass, Translucent Glass, Color Glass, Corrugated Glass, Mosaic Glass, Glass Film, Curved Glass, French Window (Crittall 포함), Transom, Sliding Door, Swing Door, Pair Door, Glass Door, Wood Door, Steel Door, Blind (칸막이에 달린 베니션 포함), Roller Blind, Lever Handle, Pull Handle, Pivot Hinge, Butt Hinge, Lock / Cylinder (기계식만), Security Lock, Door Closer, Room Booking System, Operable Wall, POD, Cleanroom, Equipment Opening, Greenery, Detail Close-up, Carpet Floor, Wood Floor, Concrete Floor, Tile / Stone Floor, Suspended Ceiling, Open Ceiling [source: session-photo-part2 | as-of: 2026-12-07]
- 색 14개는 v3와 같다 [source: session-photo-part2 | as-of: 2026-12-07]
- v4에서 바뀐 것: Handle을 Lever Handle·Pull Handle로 나눔, Auto Blind를 Blind로 이름 바꾸고 수동 베니션 블라인드까지 포함, French Window가 Crittall 스타일 유리도 포함 [source: session-photo-part2 | as-of: 2026-12-07]
- 사진 태그에서 뺀 것: 단판/이중유리, Acoustic, Fire-rated, Clestra 색상 코드, CL300 같은 제품 코드, 프로젝트 사양 — 이 정보는 Project에서 Sales Order 데이터로 확인하게 한다([[seyong]] 원칙) [source: session-photo-part2 | as-of: 2026-12-07]
- Crittall은 French Window로 처리되지만 그 단어로 검색되지는 않는다 [source: session-photo-part2 | as-of: 2026-12-07]
- v4 추가 요청은 [[chris-lai]](HK 영업팀)와 [[takako-suzuki]](CHKK 팀) 이메일에서 왔다 [source: session-photo-part2 | as-of: 2026-12-07]

## 이력: 시작과 v1~v3 (part1, 2026-11-26~12-03)
- 시작 요청(사용자): "NAS에 있는 사진들에 Labeling 작업을 할 수 있을까요? eClestra 에서 태그로 Handle, Roombooking 등으로 검색에 나와야할 사진들이 있어요" — 이어 "100장 정도 Haiku 로 테스트해봐주세요"([[synology-nas]], [[nas-photo-sync]]) [source: session-photo-part1 | as-of: 2026-11-26]
- v1 오탐: LED Profile이 천장 조명에, Room Booking이 실내 모니터에 붙어 "do NOT count" 정의를 넣었고, LED Profile은 사용자 요청으로 뺐다 [source: session-photo-part1 | as-of: 2026-11-26]
- 2026-11-26 사용자 라벨 규칙: LED Profile 제거; 일부만 가린 유리 = Glass Film(Manifestation 대신); 전체가 탁한 유리 = Switchable Glass; 색 태그를 색별로(Wood 포함); Sliding 추가; Greenery 추가; 폰부스 = POD; 격자 창 = French Window; 양개 = Pair Door(Double Door 아님); 모듈 벽 = Operable Wall; 앨범·Project Reference에 Curved glass가 있으면 Curved Glass [source: session-photo-part1 | as-of: 2026-11-26]
- v2 라벨(16개): Handle, Room Booking System(실내 TV·모니터 제외), Door Closer, Hinge, Lock / Cylinder, Sliding Door, Pair Door, Auto Blind, Switchable Glass, Glass Film, Curved Glass, French Window, Operable Wall, POD, Greenery, Detail Close-up [source: session-photo-part1 | as-of: 2026-11-26]
- 색 14개: White, Black, Grey, Silver, Wood, Beige, Brown, Bronze, Gold, Blue, Green, Red, Orange, Yellow — 파티션 프레임·패널·도어·POD 색이며 가구·바닥·천장 색이 아니다 [source: session-photo-part1 | as-of: 2026-11-26]
- Greenery는 화분 하나는 제외하고 벽면 녹화나 붙박이 플랜터만 세며, 사용자가 원하면 화분을 포함하기로 했었다(~2026-12-03까지; 12-03 화분 제외로 확정) [source: session-photo-part1 | as-of: 2026-11-26]
- 사용자가 준 참고 사진 7장을 예시(이미지 + JSON, 마지막 블록에 `cache_control` ephemeral)로 주고, 앨범 이름과 Project의 Additional Features를 힌트로 주되 사진에 보일 때만 태그한다 [source: session-photo-part1 | as-of: 2026-11-26]
- 표본: 참고 앨범 20장 + 하드웨어 기능 앨범 30장 + 무작위 50장(is_primary=1, restricted=0), ThreadPoolExecutor(6), 재시도 3회; 결과 `label_pilot.csv`(photo, album, ai labels, error, correct?)와 `label_pilot.html`; `apply` 인자로 `DocTags("Project Photo").add(...)` 기록 [source: session-photo-part1 | as-of: 2026-11-26]
- 모델 `claude-haiku-5-5`(입력 $0.10 / 출력 $0.50 per M tokens, Batch 50% 할인), anthropic SDK 2.10.0, 프롬프트 캐시 동작 확인(cache_read 298,800) [source: session-photo-part1 | as-of: 2026-11-26]
- v2 100장 시험 비용 $0.02; 점검 결과 KB증권 폰부스 → POD, Farfetch → French Window·Switchable Glass, GSK 이동벽 → Operable Wall, 경찰청 → Switchable Glass [source: session-photo-part1 | as-of: 2026-11-26]
- 전체 실행 비용 추정: 26,345장 기준 약 $6(Batch 약 $3), 이후 30,312장 기준 $3~7로 안내했었다(~2026-12-07까지; v4 기준 추정은 약 $10) [source: session-photo-part1 | as-of: 2026-11-26]
- v3 무작위 100장(2026-11-26): 85장이 태그 1개 이상, 오류 0, 비용 $0.02; 많이 나온 태그 Silver 37, White 24, Glass Film 24, Black 22, Handle 19, Wood 12, Detail Close-up 10, Switchable Glass 6, Auto Blind 6, Room Booking 5, Curved Glass 4 [source: session-photo-part1 | as-of: 2026-11-26]
- v3 드문 태그 12개를 눈으로 보니 10개가 맞았고(Curved Glass(Baosteel), French Window, Operable Wall 등), 틀린 2개는 벽·문의 작은 흰 상자를 예약 패널로 본 Room Booking이었다 [source: session-photo-part1 | as-of: 2026-11-26]
- 검토 방식: 사용자가 CSV 마지막 칸에 틀린 줄은 N, 빠진 태그는 직접 적으면 정의를 고친다 [source: session-photo-part1 | as-of: 2026-11-26]
- 태그 권한은 사용자가 정할 때까지 바꾸지 않는다(사용자: 나중에 정함) [source: session-photo-part1 | as-of: 2026-11-27]
- 2026-12-03 사용자 결정(보드 9번 댓글 "화분은 제외할게요"): Greenery는 벽이나 칸막이에 설계로 들어간 식물만이며 화분은 개수와 상관없이 제외한다; 위 "사용자가 원하면 화분 포함" 단서는 이로써 닫혔다. v3 100장에는 Greenery가 없어 시험 결과는 그대로다 [source: session-photo-part1 | as-of: 2026-12-03]
- 2026-12-03 사용자 결정(보드 5번 댓글 "Auto Blind 는 Blind로 명칭을 변경할게요."): AI 태그 Auto Blind를 Blind로 바꾸고 뜻을 유리 칸막이 안쪽·뒤에 달린 블라인드(수동·전동 모두)로 넓혔다; 건물 창문 블라인드는 넣지 않았다. v3 100장 중 6장에 이 태그가 있었고 이미 보낸 CSV에는 옛 이름이 남았다 [source: session-photo-part1 | as-of: 2026-12-03]
- 같은 날 선택 목록 Additional Features의 Auto Blind 값도 Blind로 바꿔 앨범 필터와 AI 태그 이름을 맞췄다([[doctype-additional-features]]) [source: session-photo-part1 | as-of: 2026-12-03]
- 위 라벨 변경은 시험용 라벨 규칙(16개 라벨)에만 들어갔고 운영 태그 데이터는 바꾸지 않았다; 보드 9번에는 태그 권한만 남아 보류, 보드 5번에는 v3 CSV 검토(틀린 행 N 표시)와 전체 약 3만 장 실행 여부(약 $6, Batch 약 $3)가 남았다 [source: session-photo-part1 | as-of: 2026-12-03]

## 이력: v4 준비와 실행 (part1, 2026-12-07)
- 2026-12-07 사용자 지시: [[chris-lai]]·[[takako-suzuki]] 두 이메일을 참고해 v4 100장 재시험을 준비하되 반영이 어려운 것은 빼고 무엇을 뺐는지 알리며, 두 이메일 답장을 쓰고, Takako에게는 도면·Construction details는 Project Photo가 아닌 Project의 확장 기능이며 CL300 같은 정보는 사진으로 분석하기 어려워 Sales Order 정보를 바탕으로 Project에서 확인하도록 개선될 것이라 알리라고 했다 [source: session-photo-part1 | as-of: 2026-12-07]
- v4에서 라벨은 16개 → 38개가 됐다: Chris 제안 9개(Steel Partition, Transom, Swing/Glass/Wood/Steel Door, Roller Blind, Security Lock, Cleanroom), Takako 제안 8개(Mosaic Glass, Equipment Opening, 바닥 4종, Suspended/Open Ceiling), 공통 3개(Translucent·Color·Corrugated Glass), 나눔 2개(Handle → Lever/Pull, Hinge → Pivot/Butt) [source: session-photo-part1 | as-of: 2026-12-07]
- Chris의 "feature glass"는 한 태그로 두지 않고 Translucent/Color/Corrugated Glass 셋으로 나눴고, Color Glass·Corrugated Glass는 Additional Features 마스터에 이미 있는 이름을 그대로 썼다; Tile / Stone Floor는 메일에 없었지만 Takako의 "etc."를 채우려 넣었다 [source: session-photo-part1 | as-of: 2026-12-07]
- 제외 이유: 단판/이중유리는 정면 사진에서 겹 수를 알 수 없고 Sales Order 제품 정보가 정확함; Acoustic·Fire-rated는 사진에서 일반 칸막이와 같아 보임; 나라별 시공 방식은 새 태그 대신 기존 Division 필터와 함께 쓰면 됨 [source: session-photo-part1 | as-of: 2026-12-07]
- 확인 요청 사항: Blind·Roller Blind는 칸막이에 달린 것만(건물 외벽 창 블라인드 제외); 480px 썸네일 분석이라 힌지·카드 리더 같은 작은 철물은 크게 보일 때만 붙음; 참고 사진 7장의 정답은 새 라벨로 다시 붙였다 [source: session-photo-part1 | as-of: 2026-12-07]
- 점검 모드(API 미호출)로 라벨 38개와 표본 100장을 확인한 뒤 예상 비용은 약 $0.03이었고, 사용자는 "v4 실행하고 나서 답장 보낼게요"라고 해 바로 실행했다 [source: session-photo-part1 | as-of: 2026-12-07]

## v4 시험 결과 (100장)
- 표본: v3와 같은 70장 + 목표 표본 30장(클린룸 앨범 12, "2.All Steel(AS)" 6, Credit Suisse 블라인드 앨범 6, "202308 폭스바겐그룹코리아 (Mplus DV & Sliding Door)" 6) [source: session-photo-part2 | as-of: 2026-12-07]
- v4 1차 패스는 하드웨어 재현율이 떨어졌다(v3 사진에서 Handle 15 → 7); 문구와 정의를 고치고 참고 답안 3개에 Pull/Lever Handle과 Glass Door를 더한 2차 패스는 15개 중 14개를 유지하고 5개를 더 찾았다 [source: session-photo-part2 | as-of: 2026-12-07]
- v4 결과 라벨별 장수(약 20장 직접 대조, 전체 정확도 아님): Lever/Pull Handle 20/12, Blind 9(v3의 Auto Blind 4장 모두 유지), Cleanroom 13(클린룸 앨범 12장 중 10장), 바닥 4종 70·천장 2종 82, Translucent Glass 9(v3 Switchable Glass 5장이 모두 옮겨 옴), Steel Door 17, Steel Partition 9, Corrugated/Mosaic Glass 1/1, Butt Hinge 0 [source: session-photo-part1 | as-of: 2026-12-07]
- v3보다 나빠진 점(같은 70장 기준): Glass Film 20장 중 17장, Room Booking System 4장 중 3장, Detail Close-up 7장 중 5장만 유지됐다; Equipment Opening은 1회만 붙었다 [source: session-photo-part1 | as-of: 2026-12-07]
- 잘 된 것: Lever/Pull Handle, Blind, Cleanroom, 바닥, 천장, Translucent Glass [source: session-photo-part2 | as-of: 2026-12-07]
- 약한 것: Steel Door(검은 유리문 오탐), Steel Partition(누락·의심), Corrugated·Mosaic Glass(각 1회, 둘 다 인쇄 필름), Butt Hinge는 480px에서 못 찾음 [source: session-photo-part2 | as-of: 2026-12-07]
- 한 번도 안 쓰인 라벨: Switchable Glass, Color Glass, Transom, Roller Blind, Butt Hinge, Door Closer, POD, Greenery [source: session-photo-part2 | as-of: 2026-12-07]

## 외부 피드백 답장
- 2026-12-07 Chris와 Takako에게 보낼 답장은 단체 발송이라 한 통으로 합쳤다(사용자 지적) [source: session-photo-part2 | as-of: 2026-12-07]
- 결과 HTML에는 공개 사진만 들어 있어 외부 두 사람에게 첨부해도 된다고 안내됐다; 사용자는 단체 발송이라 답장을 한 번에 두 사람에게 보내야 한다고 지적했다 [source: session-photo-part1 | as-of: 2026-12-07]
- 답장에서 [[chris-lai]]에게 `/app/project-match?division=HK`에서 eClestra Project에 아직 연결되지 않은 HK 사진 폴더 150개를 연결해 달라고 부탁했다 [source: session-photo-part2 | as-of: 2026-12-07]
- 답장에서 [[takako-suzuki]]에게 모자이크 유리와 장비 패널 개구부 예시 사진을 부탁했다 [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-11 전체 대상("Dear all") 영문 메일 초안: v4 결과 공유(손잡이 15장 중 14장 + 새로 5장), 첨부 CSV의 마지막 열에 틀리거나 빠진 태그를 표시해 회신 요청, 검토 뒤 약 30,000장 전체에 태그를 붙인다 [source: session-photo-part2 | as-of: 2026-12-11]
- 첨부 파일: `label_pilot_v4.csv`(열: photo, album, set, v4 ai labels, v3 ai labels, error, correct?), 사진 보기용 `label_pilot_v4.html` [source: session-photo-part2 | as-of: 2026-12-11]

## 전체 실행 비용 추정
- v4 2차 패스 비용 $0.034, 두 패스 합계 $0.065(100장, 95장 라벨, 오류 0) [source: session-photo-part2 | as-of: 2026-12-07]
- 약 30k장 전체 실행 추정 약 $10(Batch API면 약 $5) [source: session-photo-part2 | as-of: 2026-12-07]

## 문제·미결
- 태그가 없어서 [[doctype-marketing-post]] 사진 선택에서 사람 얼굴이 나온 사진을 자동으로 거를 수 없다 [source: session-photo-part2 | as-of: 2026-12-09]
- Switchable Glass 규칙 변경안(불투명 판 = Translucent Glass, 앨범에 언급이 있을 때만 Switchable)은 세용님 확인 대기다 [source: session-photo-part2 | as-of: 2026-12-07]
- 결정 대기(2026-11-26): 전체 실행 여부, 태그 권한을 Projects User·Sales 역할에 줄지 [source: session-photo-part1 | as-of: 2026-11-26]
- v4 결과 검토(CSV 오답 표시)와 전체 실행 여부는 보드 5번 주제로 [[seyong]] 결정 대기다 [source: session-photo-part2 | as-of: 2026-12-07]
- AI 사진 태그 권한은 보드 9번 주제로 보류(On Hold) 상태다 [source: session-photo-part2 | as-of: 2026-12-07]
