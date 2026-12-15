---
name: repo-git-log-part1
description: eClestra main 커밋 기록 전반부(2026-02~2026-09-17)를 읽으며 남은 질문
---
[[doctype-project-packing-list]]와 [[doctype-packing-qr]]는 2026-07-09 이름이 바뀐 같은 DocType인데 노드가 둘로 나뉘어 있다 — 병합 단계에서 하나로 합칠지 확인 필요 [source: repo-git-log-part1]
2026-07-05 `66a0755f` 커밋 메시지가 잘려 Currency·Zone child-table 이관의 상세(무엇을 어느 방향으로 옮겼는지)가 이 자료에는 없음 [source: repo-git-log-part1]
upstream restoration 날짜가 자료 안에서 갈린다: Wave 커밋은 2026-05-13~15인데 2026-09-08 `69795685` 본문은 "2026-04-24 upstream restoration"이라고 적었다 — 어느 날짜가 방침 시작인지 이 자료에는 없음 [source: repo-git-log-part1]
2026-09-08 `4220b0c3` 미사용 Customer Group 삭제 건수가 커밋 제목은 8건인데 본문 목록에는 이름이 9개(Acoustic Consultant ~ Furniture) 있다 — 실제 삭제 수가 이 자료에는 없음 [source: repo-git-log-part1]
CSO serial 규칙 표현 정합: repo-hooks 기록은 "Revision(같은 job_id + contract + sub)은 원 주문의 serial을 재사용"이라 하고, 2026-08-26 `e811a3ad`는 amended_from이 있는 개정본만 원본 슬롯을 쓰고 키가 같아도 신규·복제는 새 번호라고 한다 — 노드 병합 때 "개정본 = amended_from" 기준으로 통일할지 확인 필요 [source: repo-git-log-part1] → 답: repo head 코드도 amended_from 기준이다 — `_find_revision_row`는 amended_from이 없으면 승계하지 않고(신규·복제는 키가 같아도 새 serial, 점유된 손입력 serial은 버림), 개정본만 MPR+Job+Contract+Sub가 같은 레지스트리 행의 serial을 재사용한다 [source: repo-code:utils/codification.py | as-of: 2026-12-14]
2026-09-07 `e100d07f`가 언급한 "2026-09-04에 HINGE_FORMULA_SCOPE 상수만 롤백"된 경위(어느 커밋·세션)가 이 자료에는 없음 [source: repo-git-log-part1]
커밋 본문이 '…'로 잘려 상세가 이 자료에는 없는 변경: Issue Job ID 3단 rename 절차(`1524716f`), DR 국내 Truck 자동 지정 규칙(`e727d5a7`), customer_type 옵션 정리 내용(`9babe16e`), Project Connections에서 뺀 항목 전체(`69795685`), Item.hinge_type 832건 이관 대상 구성(`7c70b2df`), DR 워크플로 버튼 중복 제거 내용(`6ac479c5`) [source: repo-git-log-part1]
표시 높이(ceiling_visible/base_visible_h) 자동 입력 규칙이 2026-08-26~09-10 사이 여러 세션에서 엇갈려 10번 넘게 바뀌었다; 2026-09-10 `5293f253`의 역할 분담(서버 = 기존 행 타입 변경, 화면 = 새 행 최초 선택)이 이후에도 유지되는지는 이 자료에는 없음 [source: repo-git-log-part1]
2026-08-27 `18d537e2`·2026-09-09 `95c12d01`처럼 여러 세션이 같은 파일(clestra_sales_order.py, patches.txt)을 동시에 고쳐 앞선 커밋이 덮이는 일이 있었다 — 세션 간 파일 소유·커밋 절차가 정해졌는지 이 자료에는 없음 [source: repo-git-log-part1]
[[doctype-bom-creator]] 노드를 이 추출 중 Write로 만들 때 다른 에이전트가 막 만든 내용을 덮었을 가능성이 있다(직후 확인 때 artifact-item-reversal-plan 절은 남아 있었음) — 병합 단계에서 다른 출처 사실이 빠졌는지 점검 필요 [source: repo-git-log-part1]
