---
name: doctype-drawing-import
description: Drawing Import(제안 DocType, 2026-12-14 운영 미반영). 설계 도면에서 추출한 품목으로 Design Request / SO 초안을 만드는 가져오기 문서
aliases: ["Drawing Import", "도면 가져오기"]
metadata:
  type: doctype
---
## 제안 내용
- 필드안: project, 원본(NAS 경로 또는 첨부), 상태, 추출 결과 JSON, 매칭 안 된 행, 만들어진 [[doctype-design-request]] / [[doctype-clestra-sales-order]] 링크(2026-12-14 제안, 운영 미반영). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 변환·추출은 frappe.enqueue로 백그라운드에서 하고, [[doctype-item]]이 매칭되지 않은 행은 표시해 사용자가 고른 뒤 "Design Request 만들기"를 누른다; 자동 생성 문서는 항상 Draft. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 우선순위는 설계팀 엑셀([[preproduction-request]]) 차수별 가져오기 다음 단계로 밀렸다(2026-12-14 개정, [[drawing-automation]], [[artifact-drawing-automation-analysis]]). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
