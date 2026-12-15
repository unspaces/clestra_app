---
name: doctype-item-image
description: Item Image. 품목에 붙이는 이미지 행(활성·기본·위/아래 캡션·미리보기) 자식 표; 조건별 이미지는 Item Image Variant가 따로 맡는다
aliases: ["Item Image"]
metadata:
  type: doctype
---
## DocType 정의
- `Item Image`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 7개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: is_active:Check, is_default:Check, attach_image:Attach Image, top_caption:Small Text, bottom_caption:Small Text, image_preview:HTML, image_name:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-item]]에는 `image` 필드와 자식 표 `Item Image`(`clestra_app/doctype/item_image/item_image.json`)가 있으며, 2026-04-16 시점 PNG/JPG/SVG를 받지만 일반 첨부로만 취급했다 [source: session-drawing-matcher | as-of: 2026-04-16]
