---
name: doctype-packing-list-detail
description: Packing List Detail. Packing QR의 포장 품목 행(PBM 번호·그룹·팔레트·QR 토큰·치수)
aliases: ["Packing List Detail"]
metadata:
  type: doctype
---
## DocType 정의
- `Packing List Detail`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 28개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: print_no:Int, group_label:Data, pallet_no:Int, qty:Float, item_name:Data, size:Data, color:Data, remark:Data, pbm_name:Data, source_table:Data, source_row_name:Data, item_code:Data, parent_item_code:Data, handle_direct:Data, product_section:Data, product_keyword:Data, zone:Data, combined_qty:Float, combined_from:Small Text, item_qr_token:Data, item_qr_image:Attach Image, detail_spec:Data, width:Float, ch:Float, leaf_width:Float [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: leaf_height:Float, pw:Float, ph:Float [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 행마다 원본 PBM·원본 표·원본 행 이름, 합친 수량(`combined_qty`, `combined_from`), QR 토큰·이미지를 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-packing-qr]](`items`) [source: repo-doctypes | as-of: 2026-12-14]
