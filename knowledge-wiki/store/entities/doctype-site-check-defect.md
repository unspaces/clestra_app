---
name: doctype-site-check-defect
description: Site Check Defect. 현장 점검 결함 행(Zone·품목·CSO 행·결함 분류·하드웨어·유리 면·사진·도면 핀 위치)
aliases: ["Site Check Defect"]
metadata:
  type: doctype
---
## DocType 정의
- `Site Check Defect`는 Site Operations 모듈(폴더 `site_operations`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 20개; 필수(*): `defect_category`, `detail` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-door-hardware-spec]]: `door_hw_spec` ("Door Hardware Spec") [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: zone_label:Data, zone:Data, item_label:Data, item_row:Data, hardware_part:Data, hardware_spec:Data, glass_spec:Data, detail:Small Text, photo:Attach Image, photo_2:Attach Image, photo_after:Attach Image, drawing_file:Data, drawing_page:Int, drawing_image:Data, pin_x:Float, pin_y:Float [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `defect_category`(필수) 값: Door / Panel / Profile / Hardware / Auto Drop Seal / Glass / Blind / Others; `glass_side`: Outer (Glass A) / Inner (Glass B) [source: repo-doctypes | as-of: 2026-12-14]
- 도면 파일·페이지·이미지와 핀 위치(X/Y %)로 결함 위치를 표시하고 조치 후 사진을 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-site-check]](`defects`) [source: repo-doctypes | as-of: 2026-12-14]
