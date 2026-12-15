---
name: doctype-qr-item-detail
description: QR Item Detail. Item QR의 QR 행(QR 토큰·PBM 행·품목·위치·조립 순서·인쇄 수)
aliases: ["QR Item Detail"]
metadata:
  type: doctype
---
## DocType 정의
- `QR Item Detail`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 24개; 필수(*): `qr_token` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: print_no:Int, group_label:Data, qr_token:Data, pbm_child_name:Data, item_name:Data, product_section:Data, product_type:Data, zone:Data, color:Data, size:Data, qty:Int, product_position_desc:Data, drawing_ref:Data, floor_level:Data, grid_ref:Data, position_note:Small Text, assembly_sequence:Int, assembly_group:Data, assembly_notes:Small Text, qr_image:Attach Image, print_count:Int, last_printed:Datetime, auto_position_data:JSON [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 위치 정보(위치 설명, 도면 참조, 층, 그리드, 위치 메모)와 조립 순서·그룹·메모, 자동 위치 데이터(JSON)를 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-item-qr]](`items`) [source: repo-doctypes | as-of: 2026-12-14]
