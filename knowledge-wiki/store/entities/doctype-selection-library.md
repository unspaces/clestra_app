---
name: doctype-selection-library
description: Selection Library. 선택 속성 마스터
aliases: ["Selection Library"]
metadata:
  type: doctype
---

## Item Mapping (Korea 하드웨어 검토)
- Selection Library 문서마다 Item Mapping 자식 표에서 하드웨어 스펙 값 → 구매 Item을 확정한다; 2026-09-28 [[artifact-korea-hardware-item-mapping]]이 Korea용 후보 초안을 냈다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- DHS에서 실제로 쓰인 하드웨어 스펙 값은 187종이고, 그중 47종은 이름에 브랜드·모델이 없어(lever Handle, Pull Handle, Standard 등) 자동 후보를 낼 수 없었다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 같은 모델이 표기만 다른 값으로 여러 개 있다(예: CMH 701 Lever Handle, GU701, GU-701 HANDLE, GU 701 HANDLE, GU CMH-701 HANDLE, GU-701 Lever, CMH-701 HANDLE …) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 스펙 값 분류(필드): Auto Drop Seal, Tape & Seal Color, Mortise, Handle, Fixing Screw Cap, Door Closer, Key Cylinder [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]

## 변경 이력
- 2026-08-14 제품 적용범위 자식 표 Selection Library Product Type([[doctype-selection-library-product-type]])을 두어 CSO clch_type/base_type 드롭다운을 finished_items.product_type 기준으로 거른다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 기존 related_product(Table MultiSelect)를 쓰지 않은 이유: 그 자식(Product Type Multiselect)은 Project References 226행·SO Archive Index 813행과 공유하고 링크 대상이 Product Name(15건)인데, 필터 기준 finished_items.product_type은 Product Type(30건)이라 이름부터 다르다('M1' vs 'M1 (P94)'); 당시 related_product 값은 CL CH Type·Base Type 11건뿐 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-14 `numeric_value`가 CSO·DR의 clch_type → ceiling_visible, base_type → base_visible_h 자동 입력값이 된다 [source: repo-git-log-part1 | as-of: 2026-08-14]
- 2026-08-24 PBM/BOM Condition Settings의 CL/CH Type·Base Type이 Selection Library Link가 됐다 [source: repo-git-log-part1 | as-of: 2026-08-24]
- 2026-08-25 auto_drop_seal을 쓰는 Link 계열 5개 doctype(DHS, DHS Child, Design Request Product, BOM Item, PBM Item)이 Selection Library의 opt_name='Auto Drop Seal' 하나를 옵션 소스로 본다 [source: repo-git-log-part1 | as-of: 2026-08-25]
- b12e54be: 하드웨어 → 구매 Item 매핑 자식 테이블(`selection_library_item_map`) 추가 — SL 행마다 '어느 회사에서 어느 Item으로 사는가'를 마스터 담당자가 적는다; SL과 Item Price는 이름 체계가 달라 자동 매칭이 안 된다 [source: repo-git-log-part2 | as-of: 2026-09-28]
- b12e54be: Link 하나가 아니라 회사별 자식 테이블인 이유 — 같은 모델이 회사마다 다른 Item이다(예: GU CMH701 → IN-S-HW-003 · KR-SC-101 · TC-S-HW-075) [source: repo-git-log-part2 | as-of: 2026-09-28]
- 0376cf69: DHS에서 실제로 쓰이는 Selection Library 187종에 Korea 하드웨어 Item 자동매핑 후보를 붙였다 — 확정이 아닌 담당자 검토용 초안, 모든 행 Note에 [AUTO]와 점수·근거 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 0376cf69 매칭 방법: 브랜드 목록을 손으로 관리하지 않고 카테고리별 Item 풀의 토큰 빈도로 드문 토큰에 큰 가중치(IDF), 알파/숫자 경계 부분 토큰('ECO510'↔'ECO 510'), 백셋 불일치 감점(BS30≠BS35) [source: repo-git-log-part2 | as-of: 2026-09-28]

## hooks.py 연결 (repo, 2026-12-14)
- `validate` → `clestra_app.utils.selection_library_map.validate_item_map`: item_map(구매 Item 매핑) 행을 점검해 비활성 Item은 막고, 회사 불일치나 한 회사 중복 행은 경고만 한다 — 238종 입력 중 저장이 끊기지 않게 하려는 것 [source: repo-hooks | as-of: 2026-12-14]
- `doctype_list_js`: `public/js/selection_library_list.js` [source: repo-hooks | as-of: 2026-12-14]
- 관련 패치: `add_selection_library_item_map`, `seed_korea_hw_item_map` [source: repo-hooks | as-of: 2026-12-14]
