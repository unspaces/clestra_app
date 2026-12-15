---
name: doctype-item-bom-alias
description: Item BOM Alias. 자체 BOM이 없는 품목(예 IN- 완제품)을 BOM을 빌려 쓸 원본 품목(KR-)에 연결하는 매핑; PBM BOM 조회·수식 조건 비교가 원본으로 폴백한다
aliases: ["Item BOM Alias"]
metadata:
  type: doctype
---
## DocType 정의
- `Item BOM Alias`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:alias_item` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design Master, Design User, Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 2개; 필수(*): `alias_item`, `source_item` [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `alias_item` ("Alias Item"), `source_item` ("Source Item") [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- DocType 설명: 자체 BOM이 없는 품목을 BOM을 쓸 원본 품목에 연결한다(예: Clestra India([[clestra-india]]) IN- 완제품이 Clestra Korea([[clestra-korea]]) KR- BOM을 재사용) [source: repo-doctypes | as-of: 2026-12-14]
## 변경 이력 (repo-git-log-part1)
- 2026-08-27 `fcc7289f` 신규 doctype(alias_item→source_item): [[clestra-india]] 완제품은 KR- 완제품의 접두어 교체판이라 BOM이 같다; [[doctype-project-billing-master]]의 resolve_active_bom은 자체 활성 BOM이 없으면 알리아스 소스 BOM으로 폴백하고, fill_missing으로 po행의 빈 bom_no를 채우며(비-OSP), SO 로더 default_bom 폴백·bom_no 검색 쿼리·JS Leaf 자동 등록 BOM 조회도 소스 아이템을 포함한다 [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 시드 85건(IN- Item이 없는 17건 제외: Hinge/Keeper 계열 등) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `2753aa2c` 권한을 PBM 실효 권한(Custom DocPerm)과 같게: System Manager·Manufacturing Manager rwcd, Manufacturing User rwc, Design Manager/User/Master read [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-27 `24850513` PBM po_items에 item_code를 직접 넣을 때도 알리아스 BOM을 지정한다(ERPNext get_item_details의 'Default BOM not found' 예외를 skip_bom_info로 건너뜀; IN-MP-KSVO3030@India → B-MP-KSVO3030-002) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 2026-08-31 `8bb9f39e` Formula Library([[doctype-formula-library]]) 조건식·BOM 조건 비교 때 알리아스 아이템 코드를 소스 코드로 치환한다(resolve_compare_code; 표시·저장 값은 그대로) [source: repo-git-log-part1 | as-of: 2026-08-31]
- 2026-09-09 [[doctype-formula-code-set]] 이름으로 Item BOM Alias 이름은 쓸 수 없다(door_frame이 비교 전에 정규화되기 때문) [source: repo-git-log-part1 | as-of: 2026-09-09]
