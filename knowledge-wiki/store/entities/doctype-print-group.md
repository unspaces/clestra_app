---
name: doctype-print-group
description: Print Group. 품목의 라벨·인쇄 묶음 분류(그룹 이름 + 제품 타입) 마스터; PBM 인쇄물과 포장 명세서의 Group 묶음 기준이며 QR 세션이 권한을 맡는다
aliases: ["Print Group", "print_group"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Print Group`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 이름 규칙 `field:cat_name` [source: repo-doctypes | as-of: 2026-12-14]
- DocType JSON의 권한 역할: Manufacturing Manager, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 2개: cat_name:Data("Group Name", 필수), product_type → Link [[doctype-product-type]] [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-multiple-print-group]] 자식 표의 `group_name`(필수)이 Print Group을 Link로 참조한다 [source: repo-doctypes | as-of: 2026-12-14]

## 역할
- Print Group은 [[session-qr]]이 권한을 맡는 네 doctype(Packing QR, Packing Package, QR Label, Print Group — [[doctype-packing-qr]]·[[doctype-packing-package]]·[[doctype-qr-label]]) 중 하나다. [source: session-qr | as-of: 2026-12-03]

## 권한
- 12-03 Custom DocPerm 전환 때 기존 권한이 그대로 복사되고 읽기 전용 KC Auditor([[role-kc-auditor]]) 한 줄만 더해졌다. 이후 권한은 Role Permission Manager에서만 바꾼다. [source: session-qr | as-of: 2026-12-03]

## 미결(보류)
- print_group이 없는 품목 5개가 세션 보드 4번(제안만 한 개선 4건)에 들어 있고, 12-03 세용님([[seyong]])이 보류했다. [source: session-qr | as-of: 2026-12-03]
