---
name: doctype-qbom-explosion-item
description: QBOM Explosion Item. QBOM 전개 품목(품목·설명·이미지·단가·금액) 자식 표
aliases: ["QBOM Explosion Item"]
metadata:
  type: doctype
---
## DocType 정의
- `QBOM Explosion Item`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 7개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: item_name:Data, description:Text Editor, image:Attach, image_view:Image, rate:Currency, amount:Currency [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
