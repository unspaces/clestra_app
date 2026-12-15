---
name: doctype-quotation-value-settings
description: Quotation Value Settings(QVS). 견적 계산 기준값(마진·요율·폭·CH 등) 설정 마스터
aliases: ["Quotation Value Settings", "QVS"]
metadata:
  type: doctype
---
## DocType 정의
- `Quotation Value Settings`는 Clestra Quotation 모듈(폴더 `clestra_quotation`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `QVS-.door_set_type..door_open_type..category.-.YY.-.##` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 11개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-company]]: `company` ("Company") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: value:Float, valid_from:Date, valid_up_to:Date, is_active:Check, is_default:Check, note:Small Text, description_template:Text Editor [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- `category` 값: Material Margin / Material Rate / Glass Rate / Installation Rate / PM Reserve Rate / Royalty Rate / Buffer Rate / Other Rate / Width / CH [source: repo-doctypes | as-of: 2026-12-14]
- `door_open_type` 값: Swing- / Sliding- / Telescopic-; `door_set_type`: Single- / Pair-; 이름에 이 접두어가 붙는다 [source: repo-doctypes | as-of: 2026-12-14]
- 유효 기간(`valid_from`, `valid_up_to`), 활성·기본 여부, 설명 템플릿을 둔다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 참조하는 커스텀 DocType(2곳): [[doctype-quotation-master]](`unit_type`), [[doctype-quotation-master]](`height_type`) [source: repo-doctypes | as-of: 2026-12-14]
