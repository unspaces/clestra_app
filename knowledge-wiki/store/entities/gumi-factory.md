---
name: gumi-factory
description: Clestra Korea의 구미 공장(생산·포장 현장). eClestra 기존 top-down 포장 흐름의 기준 공장이며, One Clestra용 Windows 서버(gumi-server 노드)와는 다른 실체
aliases: ["Gumi Factory", "Gumi", "구미 공장", "구미공장"]
metadata:
  type: site
---
## 품목 도면
- Item에 DXF 도면이 붙은 46개 아이템은 모두 구미 KR- 아이템(반제품 프로파일 CL-319 캡핑·씰, 도어 프레임 P1B Single/Pair, C26/C32)이며, 2026-12-07부터 Item `drawing_dxf` 필드로 private 연결된다([[doctype-item]]). [source: session-drawings-management | as-of: 2026-12-07]

## 포장 방식
- eClestra의 기존(top-down) 포장 흐름은 구미 공장과 함께 설계했으며, billing master에서 포장을 미리 계획하고 완제품 단위를 한 단위로 포장한다; 2026-10-15 Taicang용 bottom-up 모드가 추가된 뒤에도 구미는 이 흐름을 그대로 쓴다([[packing-and-qr-labels]]) [source: artifact-freddy-bottom-up-packing | as-of: 2026-10-15]

## hooks.py 연결 (2026-12-14 main 5e52238b 기준)
- Item `before_insert` 훅 `item_rename.before_insert_remap_company`가 Gumi Factory 사용자의 새 Item company를 [[clestra-korea]](카탈로그)로 보정하고, 그 뒤 `item_code_series.assign_item_code_series`가 보정된 회사 약어로 채번해 `GUMI-` 접두사가 생기지 않는다([[doctype-item]]) [source: repo-hooks | as-of: 2026-12-14]
- `additional_timeline_content`(`project_dashboard.get_timeline`)로 Project Activity에 공사·디자인·구미공장 일정이 보인다(2026-12-04 [[seyong]] 요청) [source: repo-hooks | as-of: 2026-12-14]

## BMP 알림 (PBM 세션)
- Notification "BMP - Generated (PDF)"는 [[doctype-billing-master-preview]] `preview_status` Value Change에 걸리고 조건이 Gumi 창고이며 PDF를 첨부한다(attach_print) [source: session-pbm | as-of: 2026-12-03]
