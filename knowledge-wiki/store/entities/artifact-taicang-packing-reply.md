---
name: artifact-taicang-packing-reply
description: Taicang 포장 피드백 5개 항목에 대한 Seyong의 영문 답장(2026-11-09). /pack 작업자 화면 버그 수정, bottom-up 전환, 동시 저장 충돌을 막는 작업 방식(문서 소유자 1명) 결정 요청의 근거 문서
aliases: ["Taicang Packing Reply", "Reply to Freddy — Taicang packing", "Packing QR — the worker screen was broken"]
metadata:
  type: document
---
## 문서 개요
- claude.ai 아티팩트 "Taicang Packing Reply", 마지막 수정 2026-11-09; 제목 "Packing QR — the worker screen was broken, and what has to change at TC"의 Outlook용 영문 메일이다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 발신 [[seyong]], 수신 [[freddy]]([[taicang-factory]]); 주제는 [[packing-and-qr-labels]]의 Taicang bottom-up 포장([[artifact-freddy-bottom-up-packing]] 참조)이며, 시각은 Freddy 기준(Asia/Shanghai)이고 위키(중문/영문) 절 링크 표를 포함한다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 위키 링크 대상: Bottom-up packing 전체 절, 0) 사무실 준비(3단계 Packing Mode를 Bottom-up으로, 4단계 Pallet 먼저 생성), 1) billing master의 바코드 위치, 2) 작업자 화면(New package → Scan item → quantity → Close) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]

## 발견한 버그
- 작업자 화면 /pack([[pack-page]])은 첫 로딩마다 실패해 "Loading…"만 보였고, 두 결함이 겹쳐 화면·브라우저 콘솔 어디에도 오류가 나오지 않았다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 그 페이지는 10월 19일부터 수정일(11월 9일)까지 한 버전만 있었으므로 위키를 보내기 이틀 전부터 이미 깨져 있었고, 캐시 삭제로는 고칠 수 없었다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- Seyong은 10월 30일 Teams 피드백 이후 연락이 없다가 2주 묵은 문제 5개가 한꺼번에 메일로 온 점을 지적하고, 오류·로딩 실패는 즉시 Teams로(스크린샷과 화면 이름) 보내고 메일은 결정 사항에만 쓰라고 요청했다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]

## 현재 상황 지적
- [[doctype-packing-qr]] 문서 PPL-PROJ-1V4-11941-000-001-0101에서 08:52, 08:53, 11:59, 12:01(현지시각)에 품목 행이 손으로 추가됐고 11:59·12:01에는 Freddy와 Alvin이 같은 문서를 1분 남짓 간격으로 저장했다 — 옛 top-down 방식이자 5번 충돌 그 자체다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 그 시점 시스템의 Package([[doctype-packing-package]])는 0개였고, Freddy와 함께 저장한 사람은 [[alvin]]이다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- Seyong은 그 문서를 Bottom-up으로 설정하고 두 선택지를 제시했다: 이 프로젝트는 옛 방식으로 마치고 Top-down으로 되돌려 Check Qty vs Billing이 맞게 동작하게 한 뒤 다음 프로젝트부터 새 흐름, 또는 지금 전환해 이미 입력한 행은 계획 데이터로 무시하고 스캔으로 다시 구성 — "Do not leave it half and half." [source: artifact-taicang-packing-reply | as-of: 2026-11-09]

## Freddy의 5개 항목에 대한 답
- 1) 사전 계획·수동 입력: 기존 모드 기준으로는 맞는 지적이며, Taicang은 이제 bottom-up이고 새 Taicang 문서는 모두 bottom-up으로 시작해 설정을 기억할 필요가 없다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 2) 웹링크가 어렵고 영어이며 브라우저가 멈춤: 페이지 버그는 고쳤고 중국어로 바꿨으며, 작업자는 컴퓨터 지식이 필요한 데스크 화면을 열지 말고 한 페이지짜리 큰 버튼의 폰 카메라 작업자 화면(eclestra.com/pack)만 쓴다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 3) Delete가 전체 수량을 지움: top-down에서는 각 행이 billing master의 자재 행이라 행 삭제가 그 자재의 전체 수량을 지우므로, 행 삭제를 막고 팔레트에서 빼려면 Assign Pallet → "— Unassigned —"를 쓰게 했다; bottom-up에서는 패키지가 별도 레코드라 품목 제거는 수량을 0으로 하는 것이다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 4) 포장 중 바코드 미사용: billing master 출력물의 각 품목명 아래 바코드가 있고 Door와 Leaf는 따로 바코드를 가져, 작업자가 그 종이를 스캔하고(프로파일에는 붙이지 않음) 수량 입력 후 패키지를 닫으면 상자당 QR 라벨 한 장이 인쇄된다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 5) 한 packing list에 2~4개 계정: 두 사람이 같은 문서를 열고 두 번째 사람이 새로고침 없이 저장하면 첫 사람 내용을 덮어쓰며, 이는 SAP·Odoo에서도 같은 현상으로 계정 설정으로 바뀌지 않는다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 5) 작업자 화면은 폼을 열어 두지 않고 스캔마다 즉시 서버로 보내며 서버가 그 순간 상자를 다시 읽으므로, 같은 상자에 두 사람이 스캔하면 덮어쓰지 않고 수량이 합산된다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]

## Taicang에 요구한 작업 방식(결정 요청)
- packing 문서마다 소유자 1명: 그 사람이 문서를 만들고 PBM을 추가하고 Pallet을 만들며 데스크 화면에서 저장하는 유일한 사람이다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 각 팀은 폰에서 자기 Package 안에서만 작업한다(솔리드 패널, 프로파일, 부속, 도어 리프 — 4팀, 4묶음 상자, 공유 레코드 없음) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 아무도 데스크 품목 표로 포장하지 않는다(충돌이 나는 곳이 그 표다) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 남은 합의 사항: 같은 상자의 같은 행 수량을 두 사람이 고치면 나중 사람이 경고 없이 이기므로 누가 수량을 고칠 수 있는지 정해야 한다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 네 사람이 한 공유 문서를 저장하는 방식을 유지하면 무엇을 만들어도 문제가 되돌아오므로, 이것은 코드가 아니라 Freddy의 결정이 필요한 사항이라고 했다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
