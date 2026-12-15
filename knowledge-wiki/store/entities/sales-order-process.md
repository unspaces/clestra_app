---
name: sales-order-process
description: 수주(Sales Order) 업무 흐름. 한국 SO는 설계팀 선제작 엑셀을 보고 Clestra Sales Order에 손으로 입력하며, 승인 뒤 amend 리비전과 PBM으로 이어진다
aliases: ["수주 프로세스", "SO 작성 경로"]
metadata:
  type: process
---
## SO 작성 경로 (Sales Order 세션 기준)
- 한국 SO는 설계팀이 만든 선제작 요청 엑셀의 발주 차수별 시트를 PDF로 출력해 [[doctype-clestra-sales-order]]에 손으로 입력하는 경우가 많고, SO의 Zone은 발주 차수(시트 이름)를 따른다([[preproduction-request]]) [source: session-sales-order | as-of: 2026-12-14]
- 다른 경로로 SO의 "Get Items from Design Request" 버튼이 [[doctype-design-request]]의 제품·zone을 SO로 가져온다 [source: session-sales-order | as-of: 2026-12-14]
- 일부 SO 행(추가 PC, Inactive Leaf만 등)은 엑셀 없이 메일 요청으로 들어온다 [source: session-sales-order | as-of: 2026-12-14]
- SO 행은 Panel/Door가 맨 위, Door 아래 Leaf(Pair는 Active·Inactive 2개), 그 아래·옆에 옵션(Option·Sub Contract·Price Study)이 달리는 트리다. 옵션 자리는 품목 Product Section으로 자동 배치된다(2026-12-03부터) [source: session-sales-order | as-of: 2026-12-07]
- 하드웨어는 프로젝트의 [[doctype-door-hardware-spec]]에 구조화돼 있고 옵션·외주 행은 2026-12-14 시점 사람이 손으로 넣는다(자동 생성은 설계 단계) [source: session-sales-order | as-of: 2026-12-14]

## 승인·수정·하류
- 승인된 SO는 직접 고치지 않고 amend로 다음 리비전(-01, -02 …)을 만들어 고친다. amend하는 동안 이전 Approved 문서는 취소 상태가 된다 [source: session-sales-order | as-of: 2026-12-08]
- 승인된 SO에서 [[doctype-project-billing-master]]를 만들며, PBM은 SO 각 행의 color와 옵션 행을 그대로 쓴다. SO를 고치면 PBM의 Get BOM Items를 다시 돌려야 한다 [source: session-sales-order | as-of: 2026-12-14]
- 색이 미정이면 TBC로 공장에 먼저 발주하고, 색이 확정되면 amend로 고친다(Taicang 운용, [[taicang-factory]]) [source: session-sales-order | as-of: 2026-12-03]
- SO 복제는 보통 같은 프로젝트 안에서 하며, 2026-12-11부터 복제 창 기본값이 원본 프로젝트다 [source: session-sales-order | as-of: 2026-12-11]
- 2022년 4월 이전 SO는 [[one-clestra]] 데이터 없이 [[doctype-so-scan]] 스캔 파일로만 남아 있다 [source: session-sales-order | as-of: 2026-12-08]
