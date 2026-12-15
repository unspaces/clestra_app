---
name: doctype-vp-dimension-definition
description: VP Dimension Definition. VP Management의 폭·높이 치수 정의 행(Width 1~20 칸)
aliases: ["VP Dimension Definition"]
metadata:
  type: doctype
---
## DocType 정의
- `VP Dimension Definition`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 23개 [source: repo-doctypes | as-of: 2026-12-14]
- Select 값 — `type`: Width/Height [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: code:Data, value:Int, width_1:Int, width_2:Int, width_3:Int, width_4:Int, width_5:Int, width_6:Int, width_7:Int, width_8:Int, width_9:Int, width_10:Int, width_11:Int, width_12:Int, width_13:Int, width_14:Int, width_15:Int, width_16:Int, width_17:Int, width_18:Int, width_19:Int, width_20:Int [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-vp-management]](`width_definition`), [[doctype-vp-management]](`height_definition`), [[doctype-vp-management]](`vp_matrix`) [source: repo-doctypes | as-of: 2026-12-14]
