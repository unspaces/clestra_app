---
name: doctype-packing-list-pbm-item
description: Packing List PBM Item. Packing QR에 포함된 PBM 목록 행(도어·리프·패널·서브 품목 수와 배정 현황)
aliases: ["Packing List PBM Item"]
metadata:
  type: doctype
---
## DocType 정의
- `Packing List PBM Item`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 15개; 필수(*): `project_billing_master` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project-billing-master]]: `project_billing_master` ("ID") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: project_name:Data, mpr:Data, job_id:Data, contract_no:Data, sub_no:Data, serial_no:Data, revision:Data, pbm_name:Data, door_count:Int, leaf_count:Int, panel_count:Int, sub_items_count:Int, assigned_count:Int, unassigned_count:Int [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-packing-qr]](`pbm_items`) [source: repo-doctypes | as-of: 2026-12-14]
