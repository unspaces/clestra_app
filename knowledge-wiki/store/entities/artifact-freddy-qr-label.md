---
name: artifact-freddy-qr-label
description: Freddy의 QR 라벨·포장 현장 피드백에 대한 Seyong의 영문 항목별 답장(2026-10-13). PBM Amend, 팔레트 스캔+포장 시 수량 입력, 완제품 단위 QR 원칙을 정리한 문서
aliases: ["Reply to Freddy — QR Label feedback", "Reply to Freddy", "QR Label feedback 답장"]
metadata:
  type: document
---
## 문서 개요
- claude.ai 아티팩트 "Reply to Freddy — QR Label feedback", 마지막 수정 2026-10-13, Outlook에 붙여넣어 보내는 영문 메일 본문이다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 발신자는 [[seyong]], 수신자는 [[freddy]]이며 Freddy가 보낸 상세 피드백과 현장 워크플로 다이어그램에 항목별(1~5)로 답한다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 주제는 [[packing-and-qr-labels]]: PBM 제출·잠금 후 수정, eClestra에 없는 특수 품목, 현장 작업자의 포장 단위 생성과 실제 수량 입력, 라벨 가독성이다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]

## 항목별 답변(운용 규칙 요약)
- 1번(PBM 잠금 후 수정): 승인된 [[doctype-project-billing-master]]는 잠기지만 "Amend"로 수정할 수 있고, Amend는 새 revision을 만들고 QR 라벨을 다시 생성한다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 1번: 현장 변경이나 공장 문제로 청구 변경이 필요하면 PBM을 Amend하고 갱신된 라벨을 뽑으며, 따로 다시 만들 것은 없다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 2번(특수·임시 품목): Packing QR([[doctype-packing-qr]])에서 품목을 수동으로 추가하고 스캔할 수 있으나, QR이 생성되려면 품목이 [[doctype-item]] 마스터에 있어야 한다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 2번: 반복되는 품목은 Item에 한 번 등록하는 것이 최선이고, 진짜 일회성 품목은 수요가 잦으면 가벼운 수동 옵션을 검토하기로 했다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 3·5번(작업자의 포장 생성·실제 수량): 미리 설계된 분할은 현장에서 실용적이지 않다는 데 동의했다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 3·5번: 현재 시스템은 작업자가 품목 QR을 스캔해 팔레트에 배정할 수 있다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 3·5번: 스캔·포장 시 수량 입력을 추가하기로 했다 — 작업자가 품목을 스캔하고 이 팔레트에 들어가는 개수를 입력하면 남은 수량은 다음 팔레트용으로 남는다(부품마다 별도 바코드 불필요). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- Freddy 다이어그램의 3단계 모델(부품 바코드 → 패키지 → 팔레트)에 대해: 완제품은 의도적으로 완제품 단위(door unit, door leaf, panel, 각 sub-item line)에 QR을 두고, 원자재 프로파일·소형 부품에는 두지 않는다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 프로파일·브래킷·나사마다 QR을 찍으면 라벨이 너무 많아 관리할 수 없으므로 완제품 단위 방식을 유지하고, 현장 요구는 팔레트+스캔+포장 시 수량 흐름으로 해결하기로 했다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 4번(라벨 가독성): 중국어 품명은 라벨에 인쇄 가능하며, [[taicang-factory]] 프린터가 이미 중국어 글꼴을 지원하고 필드도 시스템에 있다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 4번: Freddy 팀에 각 Item 페이지의 "Item Name (Chinese)" 필드를 채워 달라고 요청했고, 값이 들어가면 라벨에 중국어 품명이 찍힌다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 4번: 라벨에 프로파일 이미지를 넣는 것은 감열 라벨 해상도가 낮아 식별 효과가 제한적일 수 있어 시험해 보기로 했고, 그동안은 스캔 페이지가 품목 이미지를 선명하게 보여 준다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 4b(완제품 QR만): QR은 완제품 단위(door unit / leaf / panel / sub-line)로 생성되고 개별 프로파일·소형 부품은 따로 인쇄하지 않으며, 라벨 이름은 제품명에 type / floor 정보를 붙인 것이다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]

## 다음 단계
- 우선순위: (a) 라벨의 중국어 품명, (b) 포장 시 수량 입력. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 10월 26일 시작하는 일본 주문([[clestra-kk]] 관련)은 현재 흐름 — PBM 제출·승인 → 라벨 준비 → 인쇄·부착 — 으로 바로 쓸 수 있다고 안내했다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
