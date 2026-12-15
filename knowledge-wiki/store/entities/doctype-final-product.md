---
name: doctype-final-product
description: Final Product. 완제품(Panel/Door/Etc.) 트리 구조와 하위 조립품(Sub Assembly) 표를 두는 DocType; Sub Assembly가 parent_final_product로 이 트리에 매달린다
aliases: ["Final Product"]
metadata:
  type: doctype
---
## DocType 정의
- `Final Product`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 트리 구조(is_tree) [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 9개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-final-product]]: `old_parent` ("Old Parent"), `parent_final_product` ("Parent Final Product") [source: repo-doctypes | as-of: 2026-12-14]
- Table `sub_assembly_table` ("Sub Assembly Table") → [[doctype-sub-assembly]] (자식 표 필드 6개, Link 대상 [[doctype-final-product]]) [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `item_type`: Panel/Door/Etc. [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: lft:Int, rgt:Int, is_group:Check, product_name:Data, specifications:Text [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 DocType을 Link로 참조하는 커스텀 DocType(3곳): [[doctype-final-product]](`old_parent`), [[doctype-final-product]](`parent_final_product`), [[doctype-sub-assembly]](`parent_final_product`) [source: repo-doctypes | as-of: 2026-12-14]
