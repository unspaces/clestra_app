---
name: doctype-ai-image-product
description: AI Image Product. AI 이미지 생성에서 제품별 규칙(유리·문 치수 범위)·부품 GLB·상세 렌더를 두는 DocType. 이 레코드가 있는 제품만 생성 화면에서 고를 수 있다
aliases: ["AI Image Product", "ai_image_product"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `AI Image Product`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 이름 규칙(autoname) `field:product_name` [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-ai-image-generation]]에서 쓰인다 [source: session-photo-part2 | as-of: 2026-12-07]

## 필드 (repo 기준)
- 필드 12개; 필수(*): `product_name` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-product-name]]: `product_name` ("Product") [source: repo-doctypes | as-of: 2026-12-14]
- Table `detail_images` ("Detail Images") → [[doctype-ai-image-reference]] (자식 표 필드 3개: image, role, description) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: description:Small Text, sample_model:Attach("Sample Section Model (GLB)"), door_model:Attach("Door Model (GLB)"), max_glass_width:Int, equal_panel_width:Check, door_width_min/max:Int, door_height_min/max:Int, product_prompt:Long Text("Product Conditions") [source: repo-doctypes | as-of: 2026-12-14]

## 권한
- 권한은 System Manager/Design Manager rwcd, Design User r였다(~2026-12-10까지: b71fca07 "Marketing Manager 전용" 커밋이 ai_image_product.json을 바꿨고, 2026-12-14 repo JSON 역할은 Marketing Manager·System Manager — 아래 repo 기준 줄) [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-14 repo head 기준 권한 역할은 Marketing Manager, System Manager다(2026-12-07 기록의 Design Manager/Design User 권한과 다름) [source: repo-doctypes | as-of: 2026-12-14]

## 레코드·대기 작업
- 레코드 "ALTO"([[alto]])를 규칙 기본값으로 만들었다(유리 최대 1100, 문 700–1200 × 2500–3000), [[clea]] 이름으로 생성 [source: session-photo-part2 | as-of: 2026-12-07]
- 상세 렌더 3장(head track, floor track, glass joint)을 설명과 함께 첨부하는 일은 세용님([[seyong]]) 대기 [source: session-photo-part2 | as-of: 2026-12-07]
