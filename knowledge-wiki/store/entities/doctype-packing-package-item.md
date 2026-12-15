---
name: doctype-packing-package-item
description: Packing Package Item. 포장 패키지에 든 품목 행(스캔 코드·PBM·원본 행)
aliases: ["Packing Package Item"]
metadata:
  type: doctype
---
## DocType 정의
- `Packing Package Item`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 11개; 필수(*): `item_code`, `qty` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project-billing-master]]: `pbm_name` ("Project Billing Master") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-uom]]: `uom` ("UOM") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: item_name:Data, qty:Float, scanned_code:Data, source_row_name:Data, zone:Data, color:Data, size:Data, remark:Small Text [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-packing-package]](`items`) [source: repo-doctypes | as-of: 2026-12-14]
