---
name: doctype-product-cover
description: Product Cover. PBM 제품 요약(표지, prod_summary) 행 — 제품·LM·높이·설치 방식·베이스·CL/CH를 담는 자식 표
aliases: ["Product Cover"]
metadata:
  type: doctype
---
## DocType 정의
- `Product Cover`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 22개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-name]]: `product` ("Product") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: lm:Float, unit_height:Float, standard:Check, free_standing:Check, gap_15:Check, bi_block:Check, top:Float, base:Float, conti_base:Float, old:Check, image_qrvt:Image, new:Check, image_xtah:Image, zone:Data, ceiling_type:Data, cl_vh:Int, base_type:Data, base_vh:Int, cl_h:Int, color:Data, cl_vh_door:Int [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-billing-master-preview]](`prod_summary`), [[doctype-project-billing-master]](`prod_summary`) [source: repo-doctypes | as-of: 2026-12-14]
