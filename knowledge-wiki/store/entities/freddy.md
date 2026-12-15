---
name: freddy
description: Freddy. Taicang 공장 포장 현장 담당; QR 라벨·bottom-up 포장·/pack 작업자 화면의 요구와 피드백을 낸 핵심 현장 창구(Seyong이 2026-10-13·10-15·11-09 답장)
aliases: ["Freddy"]
metadata:
  type: person
---
## QR 라벨 피드백
- Freddy는 QR 라벨·포장([[packing-and-qr-labels]])에 대한 상세 피드백과 현장 실정을 반영한 워크플로 다이어그램을 [[seyong]]에게 보냈다([[artifact-freddy-qr-label]]). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- 피드백 주제: PBM 잠금 후 수정, eClestra에 없는 특수 품목, 작업자의 포장 생성·실제 수량 입력, 라벨 가독성(중국어 품명·프로파일 그림·완제품 QR만). [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- Freddy의 다이어그램은 부품 바코드 → 패키지 → 팔레트 3단계 모델이었고, 4b항에서는 완제품 QR만 찍자는 의견을 냈다. [source: artifact-freddy-qr-label | as-of: 2026-10-13]
- Seyong은 Freddy 팀에 각 Item([[doctype-item]])의 "Item Name (Chinese)" 필드를 채워 달라고 요청했다(라벨 중국어 품명 인쇄용, [[taicang-factory]] 프린터). [source: artifact-freddy-qr-label | as-of: 2026-10-13]

## Bottom-up 포장 구현과 11월 피드백
- Freddy의 설명과 워크플로 차트가 Taicang bottom-up 포장 흐름(품목 바코드 → 패키지 → 팔레트)의 근거가 되어 2026-10-15 구현 완료 답장을 받았다([[artifact-freddy-bottom-up-packing]]) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]
- 2026-10-30까지 Teams로 피드백을 주고받은 뒤, 11월 초 5개 문제(사전 계획·수동 입력, 웹링크·영어·브라우저 멈춤, Delete가 전체 수량 삭제, 바코드 미사용, 한 문서에 2~4개 계정)를 메일로 한꺼번에 보냈다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 2026-11-09 Seyong은 오류는 Teams로 즉시 알리라고 요청했고, packing 문서 소유자 1명·팀별 Package 작업 등 작업 방식 변경을 Freddy가 결정해 달라고 했다([[artifact-taicang-packing-reply]]) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 2026-11-09 Freddy와 [[alvin]]이 같은 Packing QR 문서([[doctype-packing-qr]], PPL-PROJ-1V4-11941-000-001-0101)를 1분 남짓 간격으로 저장한 기록이 있다 [source: artifact-taicang-packing-reply | as-of: 2026-11-09]

## 변경 이력 (repo-git-log-part2)
- 2026-11 Freddy(Taicang)의 피드백("barcode seems no any use during the packing", /pack 영어가 작업자에게 어렵다, 박스 QR을 현장에서 뽑을 길이 없다)으로 Taicang Bottom-up 시딩(c9cd4dae), /pack 중국어(ba057edc), Package 라벨 인쇄(ff437e33)가 커밋됐다 [source: repo-git-log-part2 | as-of: 2026-11-09]
- 2026-11-09~13 Freddy 요청·피드백으로 팔레트 연속 적재 스캔(407a8d12), 상향식 실적 인쇄·검증(f3009fd2), Taicang PBM 문틀·리프 바코드 비인쇄(bb02aec6), Packing Package([[doctype-packing-package]]) 삭제 권한(37c7ab99), Add Billing Line 인쇄 그룹 복사(973ce31a)가 반영됐다 [source: repo-git-log-part2 | as-of: 2026-11-13]

## Taicang 포장 현장 요청(QR 세션, 2026-12)
- Freddy는 [[taicang-factory]] 포장 현장 담당으로, [[seyong]]을 거쳐 [[session-qr]]에 현장 문제를 전달한다(Teams 메시지·스크린샷). [source: session-qr | as-of: 2026-12-10]
- 12-03: 포장 화면 ± 버튼 태블릿 수정(v26.11.26j)이 잘 눌린다고 확인해 줬다. [source: session-qr | as-of: 2026-12-03]
- 12-09: PPL-PROJ-1J0-30560-001-001-0106 Quantity check에서 TC-MP-FGS70A-IG 부족과 나사 2종 초과를 문의했다. 부족은 검사 버그로 고쳐졌고, 초과는 상자 #60·#87에 중복 기록된 실제 데이터라 Freddy가 /pack([[pack-page]])에서 한 상자에서 빼야 한다. [source: session-qr | as-of: 2026-12-09]
- 12-10: 팔레트 인쇄 "Multiple printers available" 오류, 태블릿 Pallets 체크박스 미동작, "Pallet QR not generated yet"를 보고했고 세 가지 모두 수정됐다. [source: session-qr | as-of: 2026-12-10]
