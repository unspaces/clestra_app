---
name: code-item-code
description: Item 코드·이름 체계(회사 약어 접두어 `{abbr}-{code}`, OPT/PS/SC 자동 채번). 2026-08-13부터 item_code = name이라 BOM·수식·PBM·가격이 이 코드로 품목을 가리킨다
aliases: ["Item Code", "품목 코드", "item_code", "{abbr}-{code}", "KR-OPT", "KR-PS", "KR-SC", "OPT/PS/SC 채번"]
metadata:
  type: code_scheme
---
## 현재 형식
- Item 이름 규칙은 `{abbr}-{item_code}`이고 `item_rename.autoname`이 ERPNext autoname 뒤에 다시 찍는다; item_code나 company가 바뀌면 `rename_on_item_code_change`가 name을 따라 바꾼다 [source: repo-hooks | as-of: 2026-12-14]
- 2026-08-13부터 `item_code == name == {abbr}-{code}`(예: KR-OPT-084)로 통일했다; [[doctype-item]] 14,074건 전량에 적용 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-11-30 실측: Item 15,286건 모두 item_code == name [source: session-pbm | as-of: 2026-11-30]
- [[gumi-factory]] 사용자 신규 Item은 company를 [[clestra-korea]]로 먼저 보정해야 "GUMI-" 접두가 생기지 않는다(remap_company를 채번보다 앞에 둠) [source: repo-hooks | as-of: 2026-12-14]
- [[clestra-india]] 완제품(IN-)은 KR- 완제품의 접두어만 바꾼 것이라 BOM이 같다; 그 대응은 [[doctype-item-bom-alias]]로 관리한다(2026-08-27~) [source: repo-git-log-part1 | as-of: 2026-08-27]
- 품목 코드 예: KR-OPT-084(한국 옵션), OPT-038·OPT-047·OPT-064(옵션 코드), Keeper-/Hinge- 프리픽스 하드웨어 코드(예: …-WC, …-WC-C) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 품목 코드 예([[doctype-project-billing-master]] 자료): KR-MP-KT1DV, TC-REIN.-CL300-P95C32-70, TC-REIN.-CL300AS-P95C32-70, TC-P95-NON-WD-GL-LEAF, TC-DROP-SEAL-ALAGD, TC-OPT-012, TC-S-HW-145, TC-S-HW-221, KR-FGD70T-SIDE-SQUARE [source: session-pbm | as-of: 2026-12-14]

## Korea 하드웨어 Item 코드 계열 (2026-09-28)
- KR-SC-xxx: 하드웨어 후보 대부분이 속한 SC 계열 품목으로 [[doctype-item-price]]가 있다; 이름 형식 "<분류> - <브랜드 모델> (<용도>)(for KR|for Overseas)(<개정 연월>) (by FAC|by DIV)", 예 "Door Closer - GEZE Boxer EN2-4 (for KR)(Rev.2025.08) (by DIV)" [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 옛 하드웨어 코드 계열(가격 없음): KR-HANDLE-GUCMH701, KR-MORTISE-BKS30, KR-CLOSER-HAFELE-DCL33, KR-KEYCLINDER-CDCM-MK- DOUBLE, KR-MIATHMERAUTODROP898, KR-MZZDORMAITS96 등 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- KR-PS-xxx(자재: 테이프, 커버 플레이트 등), KR-OPT-xxx(옵션·추가비, 예 KR-OPT-031 Dead lock mortise cut-out), KR-M1-3M-4941-10MM(3M 테이프 폭별), KR-PIECE-MP-...(MPLUS 프레임 부품) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]

## OPT/PS/SC 자동 채번
- 2026-08-27 `2867e26a` OPT/PS/SC 순번 자동 채번 도입: 토큰만 입력하면 {회사약어}-{토큰}-{다음번호}(당시 다음 번호 KR-OPT-127, KR-PS-329, KR-SC-251); 토큰별 item_type은 OPT=Option, PS=Price Study, SC=Sub Contract, item_group은 Sub Assemblies; 시드 패치 seed_item_code_series·seed_opt_item_series [source: repo-git-log-part1 | as-of: 2026-08-27]
- 시리즈 채번: 새 Item의 item_code에 "OPT"/"PS"/"SC"(또는 "KR-OPT")만 넣으면 `{약어}-{토큰}-{다음번호}`(예: KR-PS-331)로 채번하고 item_type/item_group을 채운다(`item_code_series.assign_item_code_series`) [source: repo-hooks | as-of: 2026-12-14]
- 2026-09-02 `466a0343` 끝번호 삭제 시 카운터 되돌리기 규칙 도입(중간 빈 번호는 재사용 안 함, 패치 resync_item_code_series) — 이전엔 tabSeries가 단조 증가만 해 KR-PS-331을 지워도 다음이 332였다(~2026-09-02까지) [source: repo-git-log-part1 | as-of: 2026-09-02]
- 끝번호를 지우면 `release_item_code_series`가 카운터를 되돌려 그 번호를 재사용하고, 위에 살아 있는 번호가 있으면 되돌리지 않는다(중간 빈 번호 재사용 없음) [source: repo-hooks | as-of: 2026-12-14]
- 관련 패치: `seed_opt_item_series`, `seed_item_code_series`, `resync_item_code_series`, `rename_items_append_company_abbr`, `item_autoname_expression` [source: repo-hooks | as-of: 2026-12-14]

## item_code := name 역전 (2026-08-13)
- 2026-08-13 결정: "prefix 전면 통일 — item_code = name = {abbr}-{pure_code}, resolver passthrough"; 계획서는 [[artifact-item-reversal-plan]] [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 2026-08-13 이전에는 "순수 item_code"(회사 약어 없는 코드)와 name(`{abbr}-{code}`)을 구분하는 설계였다(~2026-08-13까지) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 역전 전 상태: Item.name은 `{abbr}-{code}`로 prefix가 붙었으나 item_code는 pure 코드로 남았고, `after_rename_item`의 strip 블록이 rename 때마다 item_code를 pure로 되돌렸다(~2026-08-13까지) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 역전 전 실측: clean 13,360, irregular 698(non-collider 376, collider 322) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 역전 뒤 [[doctype-formula-library]]·PBM CSV 리터럴도 prefixed(`{abbr}-{pure}`)를 쓰고, [[doctype-selection-library]] 링크 값(astragal, keeper, hinge 등)은 prefix가 없다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 이름 규칙 구현: `utils/item_rename.py`(`autoname`, `expected_name`, `before_rename_item`, `after_rename_item`, `rename_on_item_code_change`, `before_insert_remap_company`); autoname Property Setter는 `expression:` 방식 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 2026-08-13 get_item_value는 순수 code가 오면 회사 약어를 붙인 `{abbr}-{code}` name으로 폴백 조회한다 [source: repo-git-log-part1 | as-of: 2026-08-13]

## 변경 이력
- 2026-04-15 Item 이름에 회사 약어를 덧붙이는(append) 패치가 들어갔다(rename/revert 패치 포함) [source: repo-git-log-part1 | as-of: 2026-04-15]
