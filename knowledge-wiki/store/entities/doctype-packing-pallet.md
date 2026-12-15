---
name: doctype-packing-pallet
description: Packing Pallet. Packing QR의 팔레트 행(번호·선적 번호·라벨·크기·QR)
aliases: ["Packing Pallet"]
metadata:
  type: doctype
---
## DocType 정의
- `Packing Pallet`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 6개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: pallet_no:Int, shipment_no:Int, label:Data, pallet_size:Data, qr_token:Data, qr_image:Attach Image [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-packing-qr]](`pallets`) [source: repo-doctypes | as-of: 2026-12-14]
