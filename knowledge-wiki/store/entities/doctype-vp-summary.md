---
name: doctype-vp-summary
description: VP Summary. VP Management 요약 행(원가 유형·품목·치수·MFG·OH·VP·재료·인건비)
aliases: ["VP Summary"]
metadata:
  type: doctype
---
## DocType 정의
- `VP Summary`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 11개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `cost_type`: Material Cost/Labor Cost/Sub Total [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: description:Data, item_name:Data, width:Int, height:Int, mfg_cost:Float, oh_cost:Float, vp:Int, mt_cost:Float, labor_cost:Float [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-vp-management]](`summary`) [source: repo-doctypes | as-of: 2026-12-14]
