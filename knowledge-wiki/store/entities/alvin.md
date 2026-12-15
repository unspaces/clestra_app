---
name: alvin
description: Alvin ZHAO. Taicang 공장 포장 현장 사용자; /pack·Packing QR·PBM 문제를 현장에서 보고해 Scan pallet 버튼, Check Qty 수정, PBM 자재 수정 등의 계기가 된 사람
aliases: ["Alvin", "Alvin ZHAO"]
metadata:
  type: person
---
## 역할
- Alvin은 [[taicang-factory]] 포장 현장 사용자로, [[seyong]]을 거쳐 [[session-qr]]에 요청을 전달했다. [source: session-qr | as-of: 2026-12-10]

## 포장 현장 요청·보고 (시간순)
- 2026-11-09 [[freddy]]와 같은 Packing QR 문서 PPL-PROJ-1V4-11941-000-001-0101을 1분 남짓 간격(11:59·12:01 현지시각)으로 저장했다 — 데스크 품목 표를 함께 저장하는 top-down 방식의 동시 저장 충돌 사례로 지적됐다([[artifact-taicang-packing-reply]]) [source: artifact-taicang-packing-reply | as-of: 2026-11-09]
- 2026-11-27 [[doctype-packing-qr]]에서 "Check Qty vs Billing" 버튼이 "Method Not Allowed"로 막힌 화면을 보냈고("he said I can't use the "check Qty VS Billing""), [[session-project]]가 whitelist 위치 오류를 고쳤다(commit 47b564d6) [source: session-project | as-of: 2026-11-27]
- 12-10: "now only allow the camera to scan QR code for the pallet", "can`t switch to scan gun"이라고 알려, 팔레트 QR을 손 스캐너(scan gun, [[honeywell-voyager-1472g]])로 찍을 수 없는 문제를 제기했다. [source: session-qr | as-of: 2026-12-10]
- 그 요청으로 [[pack-page]]에 "Scan pallet" 버튼(중국어 "扫描托盘")이 생겼다(커밋 `37426b83`). [source: session-qr | as-of: 2026-12-10]
- 12-10: 태블릿에서 손 스캐너로 찍은 값이 깨지는 영상을 보냈고, 원인은 태블릿 중국어 입력기(스캐너 글자를 병음으로 조합)로 밝혀졌다. 현장에서 입력기를 영문으로 바꿔야 한다(세션 보드 116번, [[doctype-session-topic]]). [source: session-qr | as-of: 2026-12-10]

## 변경 이력 (repo-git-log-part2)
- 2026-11-19 Alvin 요청으로 Packing QR Add Billing Line에 수량 앞머리 Prefix(예 "RH")와 Remove Billing Line이 추가됐고, 같은 인쇄 그룹이 표 세 개로 흩어지던 문제가 고쳐졌다 [source: repo-git-log-part2 | as-of: 2026-11-19]

## PBM Feedback (session-pbm)
- [[doctype-feedback]] 요청자 이름은 "Alvin ZHAO"로 나온다 [source: session-pbm | as-of: 2026-12-01]
- FB-00344(Keeper 조건 설정 설명): 11-23부터 Resolved였고, 2026-11-30 요청자 미회신으로 보드 28을 닫았으며 Alvin에게 알림은 가지 않았다 [source: session-pbm | as-of: 2026-11-30]
- FB-00352(2026-12-01 15:24 KST, PBM-TC-26-177 "Wrong data in PBM"): CL-300과 CL-300AS 자재가 함께 나온다고 보고했다; 원인은 Taicang P95·C45 도어의 빈 Hinge Type이었고 8ca7678d로 고쳐 같은 날 Resolved, 승인된 회신(1,056자)이 들어갔다; 메일 발송 여부는 확인되지 않았다([[doctype-project-billing-master]], [[session-pbm]]) [source: session-pbm | as-of: 2026-12-01]
- Top Cover 두 종류가 모두 필요한지 Alvin에게 묻는 안은 승인된 회신에서 빠졌다 [source: session-pbm | as-of: 2026-12-01]
- FB-00363("items for pair door leafs do not displayed", PBM-TC-26-200 인쇄): SO의 Equal Leaf Width 때문에 Pair Leaf BOM 자식이 빠졌던 것으로, 2026-12-14 PBM 쪽 수정(29a75f81)과 PBM-TC-26-200 재생성 뒤 설명을 담아 회신했다 [source: session-pbm | as-of: 2026-12-14]
