---
name: payment-approval
description: 법인 지급 결재(Payment Approval) 제안. 공장·현지 거래처·운송·자재 등 모든 지급 결재를 eClestra에서 하자는 해외 법인 요청과 그 설계 초안
aliases: ["Payment Approval", "지급 결재", "법인 지급 결재", "payment approval"]
metadata:
  type: process
---
## 요청 (2026-12-10)
- 해외 쪽에서 "all payment's approval to, factory, local suppliers, transport, materials, installation, handling, cleaning, stationaries, rent, etc will be managed by eClestra from May 1st 2026?"라고 범위와 기능 확인을 요청했다 [source: session-eclestra-main | as-of: 2026-12-10]
- [[seyong]] 의견: 모든 범위가 가능하고, 필요한 문서명·입력 필드·사용자·결재 절차·결재권자를 정의해 주면 된다 [source: session-eclestra-main | as-of: 2026-12-10]
- 2026-12-10 기준 eClestra에는 구매·지급 문서(주문서, 송장, 지급 기록)가 한 건도 없어 새로 만드는 일이다 [source: session-eclestra-main | as-of: 2026-12-10]
- 결재 흐름은 CSO([[doctype-clestra-sales-order]]), PBM([[doctype-project-billing-master]]), Design Request([[doctype-design-request]]), Site Check([[doctype-site-check]])에 이미 쓰고 있어 같은 방식으로 만들 수 있다 [source: session-eclestra-main | as-of: 2026-12-10]

## 제안 설계 (eClestra Main 세션, 2026-12-10)
- 문서 구성은 우리가 초안을 만들고 상대에게는 업무 규칙만 받는 편이 낫다(문서·필드 정의를 요청하면 회신이 늦고 나라마다 양식이 달라짐) [source: session-eclestra-main | as-of: 2026-12-10]
- 문서 하나 "Payment Approval"에 지급 유형 Select(Factory, Local Supplier, Transport, Materials, Installation, Handling, Cleaning, Stationery, Rent, Other) [source: session-eclestra-main | as-of: 2026-12-10]
- 입력 칸: 거래처, 금액, 통화, 지급 예정일, 관련 Project, 증빙 첨부(필수); 결재 단계는 금액 구간에 따라 늘어나는 Workflow [source: session-eclestra-main | as-of: 2026-12-10]
- ERPNext([[frappe-erpnext]]) 기본 구매 문서(주문서, 송장)는 거래처·품목·세금 설정이 먼저 있어야 해서 지금 시작하기에는 무겁다고 판단했다 [source: session-eclestra-main | as-of: 2026-12-10]
- 받아야 할 것 4가지: ①결재표(지급 유형별 결재권자와 단계별 금액 한도) ②요청자·결재권자·회계 담당자 이름과 이메일 ③지금 쓰는 종이·엑셀 결재 양식 샘플 ④범위(결재만, 또는 실제 지급일·은행 송금 번호 기록까지) [source: session-eclestra-main | as-of: 2026-12-10]
- 권고: 1단계는 "결재만 eClestra", 실제 지급과 장부는 현지 회계 프로그램(인도라면 [[tally]])에 두어, 나라별 회계([[accounting-kr]] 방식)가 옮겨 오기 전까지 병행한다 [source: session-eclestra-main | as-of: 2026-12-10]
- 시작일 "May 1st 2026"은 이미 지난 날짜라 2027년인지 확인해야 한다; 영어 회신 초안이 세용님께 전달됐다 [source: session-eclestra-main | as-of: 2026-12-10]

## 결정 대기
- 세션 보드([[doctype-session-topic]]) 119번(Waiting on Seyong)으로 범위·시작일 결정을 기다린다 [source: session-eclestra-main | as-of: 2026-12-14]
