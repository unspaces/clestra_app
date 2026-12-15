---
name: doctype-formula-variable
description: Formula Variable. Formula Library 수식에서 쓸 수 있는 변수의 레지스트리 DocType; 등록된 변수는 저장 시 미등록 경고를 받지 않으므로 오타 변수를 등록하면 안 된다
aliases: ["Formula Variable", "수식 변수", "변수 레지스트리", "formula variable registry"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Formula Variable`은 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `field:variable_name`, DocType JSON 권한 역할은 System Manager뿐 [source: repo-doctypes | as-of: 2026-12-14]
- 필드 5개: variable_name:Data(필수), category:Select(General / Condition / Both), used_in:Select(Project Billing Master / Quotation / Sales Order), description:Small Text, source_hint:Data("Supplied By (source hint)") [source: repo-doctypes | as-of: 2026-12-14]

## 역할
- [[doctype-formula-library]] 저장 시 미등록 변수 경고가 나오면 General 수식은 Register 버튼, Conditional 수식은 빌더의 + Variable로 변수를 등록한다([[formula-builder]]) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 오타 변수(예: `penel_crh`)를 등록하면 경고만 사라지고 엔진이 그 값을 공급하지 않아 결과가 계속 빈다; 그래서 오타에는 Register를 누르지 않는다 [source: session-formula-library-part2 | as-of: 2026-12-04]

## 권한
- 2026-12-03부터 Formula Variable에는 Custom DocPerm이 있어 권한은 Role Permission Manager(`/app/permission-manager`)에서만 바꾼다([[role-kc-auditor]] 읽기 권한 부여 때 Clestra DocType 27개에 함께 생김) [source: session-formula-library-part2 | as-of: 2026-12-03]

## 변경 이력
- 2026-09-23 SOF([[doctype-sales-order-formula]]) Leaf 속성 변수 7개가 레지스트리에 등록됐다(da1b80f3) [source: repo-git-log-part2 | as-of: 2026-09-23]
- 475a0a3d: `used_in` 필드(Select: Project Billing Master / Quotation / Sales Order) 추가, 기존 5건 백필(leaf_* → Sales Order, transom_* → Quotation), reload-doc로 반영 [source: repo-git-log-part2 | as-of: 2026-09-30]
