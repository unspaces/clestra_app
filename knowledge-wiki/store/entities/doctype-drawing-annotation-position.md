---
name: doctype-drawing-annotation-position
description: Drawing Annotation Position. Drawing Annotation의 자식 표로, 도면 이미지 위 주석 1개의 값 출처 필드·위치(%)·글꼴·회전·표시 조건을 정한다
aliases: ["Drawing Annotation Position"]
metadata:
  type: doctype
---
## DocType 정의
- `Drawing Annotation Position`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 15개; 필수(*): `annotation_field` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-annotation-field]]: `annotation_field` ("Annotation Field"), `condition_field` ("Condition Field") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item") [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `caption_position`: top/bottom/left/right [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: label:Data, image:Data, width_pct:Float, image_only:Check, condition_value:Data, x_pct:Float, y_pct:Float, font_size:Int, rotation:Int, color:Color [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 위치는 이미지 대비 X/Y 백분율, `anchor`(left/center/right), `rotation`, `font_size`, `color`로 정하고 `condition_field`/`condition_value`로 표시 조건을 건다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-drawing-annotation]](`annotations`) [source: repo-doctypes | as-of: 2026-12-14]
