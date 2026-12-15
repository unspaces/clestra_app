---
name: code-item-code
description: Item 코드 체계(회사 접두어 KR-/TC-/IN- 등)
aliases: ["Item Code", "품목 코드"]
metadata:
  type: code_scheme
---

## Korea 하드웨어 Item 코드 계열 (2026-09-28)
- KR-SC-xxx: 하드웨어 후보 대부분이 속한 SC 계열 품목으로 Item Price가 있다; 이름 형식 "<분류> - <브랜드 모델> (<용도>)(for KR|for Overseas)(<개정 연월>) (by FAC|by DIV)", 예 "Door Closer - GEZE Boxer EN2-4 (for KR)(Rev.2025.08) (by DIV)" [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 옛 하드웨어 코드 계열(가격 없음): KR-HANDLE-GUCMH701, KR-MORTISE-BKS30, KR-CLOSER-HAFELE-DCL33, KR-KEYCLINDER-CDCM-MK- DOUBLE, KR-MIATHMERAUTODROP898, KR-MZZDORMAITS96 등 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- KR-PS-xxx(자재: 테이프, 커버 플레이트 등), KR-OPT-xxx(옵션·추가비, 예 KR-OPT-031 Dead lock mortise cut-out), KR-M1-3M-4941-10MM(3M 테이프 폭별), KR-PIECE-MP-...(MPLUS 프레임 부품) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]

## item_code := name 역전 계획 (2026-08-13)
- 2026-08-13 결정: "prefix 전면 통일 — item_code = name = {abbr}-{pure_code}, resolver passthrough"; 계획서는 [[artifact-item-reversal-plan]] [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 역전 전 상태: Item.name은 `{abbr}-{code}`로 prefix가 붙었으나 item_code는 pure 코드로 남았고, `after_rename_item`의 strip 블록이 rename 때마다 item_code를 pure로 되돌렸다(~2026-08-13까지) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 역전 전 실측: clean 13,360, irregular 698(non-collider 376, collider 322) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 역전 뒤 Formula Library·PBM CSV 리터럴도 prefixed(`{abbr}-{pure}`)를 쓰고, Selection Library 링크 값(astragal, keeper, hinge 등)은 prefix가 없다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 이름 규칙 구현: `utils/item_rename.py`(`autoname`, `expected_name`, `before_rename_item`, `after_rename_item`, `rename_on_item_code_change`, `before_insert_remap_company`); autoname Property Setter는 `expression:` 방식 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 변경 이력
- 2026-04-15 Item 이름에 회사 약어를 덧붙이는(append) 패치가 들어갔다(rename/revert 패치 포함) [source: repo-git-log-part1 | as-of: 2026-04-15]
- 2026-08-13 이전에는 "순수 item_code"(회사 약어 없는 코드)와 name(`{abbr}-{code}`)을 구분하는 설계였다(~2026-08-13까지) [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13부터 `item_code == name == {abbr}-{code}`(예: KR-OPT-084)로 통일했다; [[doctype-item]] 14,074건 전량에 적용 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-13 get_item_value는 순수 code가 오면 회사 약어를 붙인 `{abbr}-{code}` name으로 폴백 조회한다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 품목 코드 예: KR-OPT-084(한국 옵션), OPT-038·OPT-047·OPT-064(옵션 코드), Keeper-/Hinge- 프리픽스 하드웨어 코드(예: …-WC, …-WC-C) [source: repo-git-log-part1 | as-of: 2026-08-13]
