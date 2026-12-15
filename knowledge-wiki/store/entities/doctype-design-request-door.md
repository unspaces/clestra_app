---
name: doctype-design-request-door
description: Design Request Door. 설계 요청의 도어 사양 행(유리·락셋·핸들·실린더·힌지·도어클로저·도색 필요)
aliases: ["Design Request Door"]
metadata:
  type: doctype
---
## DocType 정의
- `Design Request Door`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 16개 [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: glass:Data, hardwares:Button, mortise:Data, handle:Data, handle_paint_needed:Check, key_cylinder:Data, key_cylinder_paint_needed:Check, mk:Data, hinge:Data, hinge_paint_needed:Check, door_closer:Data, auto_drop_seal:Data, etc:Data, door_name:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `leaf_thk` 값: 10T / 12T / 25T / 29T / 40T / 43T / 44T / 54T / 58T / 83T / 116T (OPW); `leaf_glass_thk`에 6+6, 8+6, 8.76+6.76, 8+8 같은 이중 유리 값이 있다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 자료(커스텀 DocType 정의)에는 이 표를 Table로 쓰는 부모 DocType이 없다 [source: repo-doctypes | as-of: 2026-12-14]
