---
name: doctype-sub-assembly
description: Sub Assembly. Final Product의 하위 조립품(이름·수량·폭·높이·깊이) 자식 표 행 — 수량 필드 철자가 `qunatity`로 틀려 있다
aliases: ["Sub Assembly"]
metadata:
  type: doctype
---
## DocType 정의
- `Sub Assembly`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 6개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-final-product]]: `parent_final_product` ("Parent Final Product") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: sub_assembly_name:Data, qunatity:Int, width:Int, height:Int, depth:Int [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 수량 필드 이름과 라벨이 `qunatity`/"Qunatity"로 철자가 틀려 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-final-product]](`sub_assembly_table`) [source: repo-doctypes | as-of: 2026-12-14]
