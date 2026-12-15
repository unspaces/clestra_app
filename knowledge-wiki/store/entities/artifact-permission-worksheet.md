---
name: artifact-permission-worksheet
description: eClestra DocType 권한·승인 담당 배정 워크시트(2026-07-31). 5개 문서의 8개 권한 유형과 Clestra Sales Order·Design Request 승인 워크플로 표를 사용자에게 채우게 한 웹 페이지
aliases: ["eClestra Permission Assignment Worksheet", "Permission Worksheet", "Doctype Permission & Approval Assignment Worksheet", "권한 배정 워크시트"]
metadata:
  type: document
---
## 문서 개요
- claude.ai 아티팩트 "eClestra Permission Assignment Worksheet"(eClestra · Access Design), 마지막 수정 2026-07-31 [source: artifact-permission-worksheet | as-of: 2026-07-31]
- 목적: 문서(Doctype)마다 User 이름이나 Role을 적고 줄 권한을 체크해, Print/PDF 또는 Export JSON으로 돌려받아 [[eclestra]]에 적용하기 위한 입력 양식이다 [source: artifact-permission-worksheet | as-of: 2026-07-31]
- 입력값은 브라우저 localStorage에만 저장되고 기기 간에 공유되지 않는다 [source: artifact-permission-worksheet | as-of: 2026-07-31]
- 구성: 권한 유형 8개 · 문서 5개 · 승인표 2개(Clestra Sales Order · Design Request) [source: artifact-permission-worksheet | as-of: 2026-07-31]

## 권한 유형 정의
- Read = 조회(목록/열기), Write = 편집(저장), Create = 새로 만들기, Submit = 제출(확정), Cancel = 취소, Revise = Amend(취소 후 재생성), Print = 인쇄, Export = 내보내기(Excel 등) [source: artifact-permission-worksheet | as-of: 2026-07-31]
- Submit / Cancel / Revise는 제출형 문서(Design Request, Clestra Sales Order)에만 적용되고 Customer · Project · Project Group에는 해당 없음(—)이다 [source: artifact-permission-worksheet | as-of: 2026-07-31]

## 대상 문서
- [[doctype-customer]] — Non-submittable — 고객 마스터 [source: artifact-permission-worksheet | as-of: 2026-07-31]
- [[doctype-project]] — Non-submittable — 프로젝트 [source: artifact-permission-worksheet | as-of: 2026-07-31]
- [[doctype-project-group]] — Non-submittable — 프로젝트 그룹(job_id 단위) [source: artifact-permission-worksheet | as-of: 2026-07-31]
- [[doctype-design-request]] — Submittable — 설계 요청(Clestra Sales Order와 같은 승인 기준) [source: artifact-permission-worksheet | as-of: 2026-07-31]
- [[doctype-clestra-sales-order]] — Submittable — 수주 문서 [source: artifact-permission-worksheet | as-of: 2026-07-31]

## 승인 워크플로(Clestra Sales Order, 현재 설정 반영)
- 흐름: Draft → Submitted → Reviewed → Approved, 분기 Rejected / Cancelled [source: artifact-permission-worksheet | as-of: 2026-07-31]
- Draft —Submit→ Submitted: 기본 역할 Design User [source: artifact-permission-worksheet | as-of: 2026-07-31]
- Submitted —Review→ Reviewed, Submitted —Approve→ Approved, Reviewed —Approve→ Approved: 기본 역할 Sales Order Approver [source: artifact-permission-worksheet | as-of: 2026-07-31]
- Submitted/Reviewed/Approved —Reject→ Rejected, Approved —Cancel→ Cancelled: 기본 역할 Design Manager [source: artifact-permission-worksheet | as-of: 2026-07-31]
- 이 승인 흐름은 현재 Clestra Sales Order Approval 워크플로를 반영한 것이다 [source: artifact-permission-worksheet | as-of: 2026-07-31]

## 승인 워크플로(Design Request, 초안)
- Design Request 승인 절차는 운영에서 아직 강제되지 않으며, Clestra Sales Order와 같은 상태·전이·기본 역할로 초안을 잡았다 [source: artifact-permission-worksheet | as-of: 2026-07-31]
