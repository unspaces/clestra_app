---
name: doctype-drawing-annotation
description: Drawing Annotation. 품목 코드당 1건으로 도면 이미지와 그 위 주석 위치를 정의하는 문서; 같은 pure 코드면 다른 회사 Item의 템플릿을 재사용한다
aliases: ["Drawing Annotation", "drawing_annotation"]
metadata:
  type: doctype
---
## DocType 정의
- `Drawing Annotation`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:item_code` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 7개; 필수(*): `item_code` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- Table `annotations` ("Annotations") → [[doctype-drawing-annotation-position]] (자식 표 필드 15개, Link 대상 [[doctype-annotation-field]], [[doctype-item]]) [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: disabled:Check, image_width:Int, image_height:Int, drawing_image:Attach Image, editor_html:HTML [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 이미지 크기(px)와 편집기 HTML을 두고, 주석 위치는 Drawing Annotation Position 행으로 저장한다 [source: repo-doctypes | as-of: 2026-12-14]
- Drawing Annotation은 이미지 파일만 쓰고, Item에 붙은 DXF 도면은 읽지 않는다(2026-12-07 시점) [source: session-drawings-management | as-of: 2026-12-07]
## 회사 간 템플릿 재사용 (Item 역전 계획)
- `drawing_annotation.py`(48–58행)는 다른 회사의 같은 pure 코드 Item 템플릿을 재사용하는데, Item 역전([[artifact-item-reversal-plan]]) 뒤에는 `item_code={pure}` 필터가 안 맞으므로 `name LIKE '%-{suffix}'`로 바꿔 재사용을 유지하기로 했다(2026-08-13 결정 YES) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 바꾸지 않으면 크래시가 아니라 재사용만 안 되는 열화다; primary 조회(42–44행)는 변경 없음 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
