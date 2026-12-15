---
name: artifact-freddy-bottom-up-packing
description: Taicang 공장용 bottom-up 포장(품목 바코드 → 패키지 → 팔레트) 구현 완료를 Freddy에게 알린 Seyong의 영문 답장(2026-10-15). 구미 top-down과 나란한 두 번째 포장 모드의 설계 근거
aliases: ["Reply to Freddy — bottom-up packing implemented", "bottom-up packing 답장"]
metadata:
  type: document
---
## 문서 개요
- claude.ai 아티팩트 "Reply to Freddy — bottom-up packing implemented", 마지막 수정 2026-10-15, Outlook에 붙여넣는 영문 메일 본문이다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 발신 [[seyong]], 수신 [[freddy]]; Freddy의 설명과 워크플로 차트를 바탕으로 [[taicang-factory]]용 bottom-up 포장 흐름을 만들었다고 항목별(1~6)로 알린다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 앞선 답장 [[artifact-freddy-qr-label]](2026-10-13)의 후속이다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]

## 두 가지 포장 모드
- 기존 포장 흐름은 [[gumi-factory]]와 함께 설계한 것으로, billing master에서 미리 포장을 계획하고 완제품 단위를 한 단위로 포장한다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- Taicang은 도어 단위를 세트가 아니라 따로 포장하고 현장이 미리 계획한 포장을 100% 따를 수 없어, 기존 흐름을 바꾸지 않고 두 번째 모드(bottom-up: 품목 바코드 → 패키지 → 팔레트)를 추가했다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 포장 문서마다 한 모드로 설정하며, 구미는 계획형(top-down) 흐름을 그대로 쓰고 Taicang은 bottom-up을 쓴다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]

## 구현 항목(모두 done)
- 1) Taicang [[doctype-project-billing-master]]의 모든 품목 행(door, door leaf, panel, 각 sub-item line)에 바코드를 인쇄한다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 1) 바코드는 품목마다 한 번 발급되는 짧은 고유 번호로 바뀌지 않고, 프로젝트나 billing 문서와 무관해 미리 인쇄해 통·선반에 붙일 수 있다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 1) item code 자체를 인코딩하지 않은 이유: Taicang item code 다수가 최대 93자의 긴 설명문이라 1D 바코드가 폰 카메라로 읽기에 너무 조밀하며, 짧은 번호가 약 3배 안정적으로 읽힌다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 2) 작업자가 스마트폰 포장 페이지([[pack-page]])에서 새 패키지([[doctype-packing-package]])를 만들고 이름을 자유롭게 붙이며(예: "FGD 908x2700, LH, 14F"), 인쇄된 billing master의 품목 바코드를 스캔할 때마다 이 패키지에 들어갈 개수를 묻고 남은 수량은 다음 패키지용으로 남는다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 2) 패키지를 마치면 QR이 자동 생성되고 라벨에 패키지 번호, 이름, 내용물·수량 목록이 인쇄되며, 중국어 품명이 있으면 중국어로 인쇄된다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 3) Taicang 흐름에서는 billing master에 없는 품목도 거부하지 않고 작업자 확인 후 포장하며 마지막에 extra item으로 따로 보고한다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 4) 패키지 QR을 스캔하면 그 패키지가 팔레트에 실리고, 권한 있는 사람은 상자를 열지 않고 어느 팔레트에 어느 패키지·내용물이 있는지 본다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 5) 패키지 QR을 다시 스캔하면 열려서 품목 추가·변경·삭제가 되고, 라벨에 버전 번호가 있어 변경 후 재인쇄 라벨은 다음 버전이 되며(옛 라벨 식별 가능), 같은 내용 재인쇄(찢어진 라벨 등)는 버전을 바꾸지 않는다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 6) 출하 전 버튼 하나로 실제 포장 수량을 billing 합계와 비교해 부족 포장(누락 가능 자재), 초과 포장, billing에 없는 extra item, 팔레트에 안 실린 패키지 네 가지를 보여 주며, 막지 않고 경고만 한다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 라벨 사진은 제외: 감열 라벨이 203 dpi라 사진이 거친 회색 덩어리로 나오고 내용 목록 공간을 차지하므로, 스캔 페이지에서 폰으로 품목 사진을 보게 했다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]

## Taicang 측 요청
- Item([[doctype-item]]) 페이지의 "Item Name (Chinese)" 필드를 채워 달라(채우면 라벨이 중국어 인쇄) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- billing master에 현재 쓰이는 품목 1,560개에 바코드를 발급했으며, 더 넓게 미리 붙이려면 전체 품목에 발급하겠다고 했다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 현장의 보통 폰으로 시험해 불편한 점을 알려 달라(스캔 창, 버튼 크기, 소리는 한 손으로 쓰는 저가 폰 기준으로 설계) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 제안: 일부 Taicang 품목은 짧은 코드 대신 긴 문장을 item code로 쓰므로, 검색·보고·인쇄를 위해 짧은 코드로 검토할 만하다 [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
