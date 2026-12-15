---
name: doctype-vp-caculated-data
description: VP Caculated Data. VP Management 계산 결과 행(원가 유형·품목·치수·요율·수량·금액)
aliases: ["VP Caculated Data", "VP Calculated Data"]
metadata:
  type: doctype
---
## DocType 정의
- `VP Caculated Data`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable), 제출형(is_submittable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 11개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-vp-caculated-data]]: `amended_from` ("Amended From") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `cost_type`: Material Cost/Labor Cost [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: item_name:Data, width:Int, height:Int, rate:Float, unit:Data, qty:Float, amount:Float, description:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- DocType 이름 철자가 "Caculated"로 틀려 있고, istable이면서 is_submittable 플래그도 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-vp-management]](`calculated_data`) [source: repo-doctypes | as-of: 2026-12-14]
