---
name: doctype-quotation-master
description: Quotation Master. 견적 기준 마스터
aliases: ["Quotation Master", "Quotation Pricing", "quotation_pricing", "quotation_master"]
metadata:
  type: doctype
---

## 변경 이력 (repo-git-log-part1)
- 2026-02-25 Quotation Pricing(quotation_pricing) doctype의 가격 계산과 Clestra Quotation 자식 표(clestra_quotation_child) 연동을 개선했다 [source: repo-git-log-part1 | as-of: 2026-02-25]
- 2026-03-09 Quotation Pricing과 Quotation Value Settings(quotation_value_settings)를 갱신했다 [source: repo-git-log-part1 | as-of: 2026-03-09]
- 2026-04-15 `91a94504`: Quotation Pricing을 Quotation Master로 리네임했다(doctype·파일·참조 일괄 변경); 같은 커밋에서 Zone/QBOM Item/Quotation Cost Code Item/Value Settings 필드를 조정했다 [source: repo-git-log-part1 | as-of: 2026-04-15]
- 2026-07-13 Quotation Master의 [[doctype-vp-management]] 조회도 order_by='start_date desc, creation…'로 최신 start_date 요율을 쓰게 했다 [source: repo-git-log-part1 | as-of: 2026-07-13]
## ID Code와 이름 규칙
- Panel ID Code는 기본 코드 + 하이픈 + 변형이다(예: `PC-J6`, `WC-A`, `KVSC-N`) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 레코드 이름은 `QP-MP-<ID Code>-<YYMM>` 형식이다(운영 Panel 코드 43개 기준) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- [[doctype-clestra-quotation]] Item의 `quotation_master` 필드가 ID Code를 가리킨다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 원가 코드(AA10~SP1)가 엑셀 견적과 Quotation Master/Item에 같은 이름으로 나온다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 운영 데이터 현황(2026-12-14)
- Quotation Master는 181건이고 라운드 코드는 없다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 양개 프레임 P1B-P-*의 door_set_type이 "Single Door"로 되어 있어 데이터 오류로 보인다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 라운드 품목 ID Code 제안(문서 제안, 운영 미반영)
- `KDV-R200` = Mplus Double Glazed Round Partition (R200), 단위 Nos, 기준 단가 751,000원(260710 견적 시트); 라운드 코너 1개 = 1 Nos, 원가 AA10 395,200, AB20 100,000, AD43 11,856, AD41 11,856, AB52 29,323, SP1 16,756 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `KDV-R200`을 폭이 있는 Panel 행으로 넣으면 기존 로직이 Wall LM에서 자동으로 빼 주며, 근거는 견적의 "Plus Round profile" 행과 설계팀 엑셀의 "Curved Steel KLP+KDV set (R200)" 25개다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `PC-R` = Mplus Power Column Round Panel, Nos, 620,000원(근거: 견적 8F "W300~650mm module" 행, 원가 구성 미확인) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `KDV-R700`(선택) = Mplus Double Glazed Round Partition (R700), 단가 미정(근거: 설계 폴더의 `NETFLIX MPLUS KDV(R700)-R.dwg`) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 코드를 만들지 않은 것: 견적의 "Minus Glass (M2)" 행(197,000/M2, 최종 견적 수량 모두 0), 도면의 "ROUND(by Int.)"(인테리어 공급분) [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 변경 이력
- 2bdb3515: `quotation_title`(견적 표기명) 필드 추가 — CQ 행에서 QM 선택 시 품명으로 자동 사용 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 4aaecb36: 도어 마스터(C26/C32 FSDU)에 AC40 행(Q-MP-AGD-S/DGAGD-S)을 추가해 유리 옵션을 마스터 엔진(면적×유리단가×glass_rate)에서 계산하도록 데이터 전환 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 2af48a61: CQ 행의 Q-Master 자동 배정은 `is_default` 최우선(이전: 설명 보유→최신순); French GHL-2602의 is_default 해제 [source: repo-git-log-part2 | as-of: 2026-09-28]
- d4f70f44: QM의 Point Value 조회는 Active 최신 1건 기준(company 필터 제거) [source: repo-git-log-part2 | as-of: 2026-09-28]
- 1d095f6b: QM 저장 시 유리 단가 자동 채움(`fill_glass_costs`); 데이터: QP-MP-P1B-C26-DG-4054(44)-2609 유리 단가 0 → 54,318/45,923, AC40 105,253, target 806,000 → 964,000 재산출 [source: repo-git-log-part2 | as-of: 2026-09-29]
- d667da73: Company 아래 Factory(`set_warehouse`, 기본 GUMI) 추가, 기존 86건 GUMI 백필; Factory로 Item Price VP 가격표를 매핑(GUMI/TC/Pune) [source: repo-git-log-part2 | as-of: 2026-09-30]
- d667da73: `vp_rate`를 Int에서 [[doctype-point-value]] Link로 바꿨다(기본 GUMI-DO-26-01=304, Active만 선택, 기존 숫자 304 → GUMI-DO-26-01 매핑); 엔진은 Link 이름을 `point_value_rate()`로 해석(86건 재계산 결과 전환 전과 동일) [source: repo-git-log-part2 | as-of: 2026-09-30]
- 변수 접미사 규칙: `*_vp` = VP Management, `*_price` = Item Price [source: repo-git-log-part2 | as-of: 2026-09-30]

## 마스터 데이터 현황과 결정 대기 (session-quotation, 2026-11-30)
- 활성 판넬 마스터 43개는 모두 단위가 비어 있고, 면적 단가 판넬 마스터 중 어느 것을 M2로 지정할지 결정 대기다(보드 66). [source: session-quotation | as-of: 2026-11-30]
- 활성 Door 마스터 40개의 프레임 설명이 `{width}mm`로 되어 있어 `W{width}mm`로 일괄 변경할지 결정 대기다(보드 67). [source: session-quotation | as-of: 2026-11-30]
- `HW-BKS-MORTISE`가 2605와 2610 두 건으로 중복돼 모두 활성·기본값이고 품목·원가·목표가가 같다. 어느 것을 남길지 결정 대기다(보드 68). [source: session-quotation | as-of: 2026-11-30]
- ID Code 검색에서 "PC"를 입력하면 정확히 일치하는 `PC`가 8개 중 7번째로 나온다. 정확히 일치하는 항목을 맨 위로 올리는 것은 한 줄 수정이며 결정 대기다(보드 65). [source: session-quotation | as-of: 2026-11-30]
- 활성 문짝 마스터 45개는 모두 폭 1000이다(예전 폭 3000 문제는 해결됨). [source: session-quotation | as-of: 2026-11-30]
- 양개 도어 마스터의 설치비는 모두 195,500원이다(예전 0원 문제는 해결됨). [source: session-quotation | as-of: 2026-11-30]
- 활성 견적 마스터에는 원가 코드 AC35, AD37, AD71 항목이 없다. 수식을 등록하고 Quotation Master에 연결하면 PCS에도 반영된다. [source: session-quotation | as-of: 2026-11-30]
- 견적 수식에는 시공 1.15, 유리 1.05, 자재 1.2 계수가 곱해져 있다. [source: session-quotation | as-of: 2026-11-30]
- `*_price`는 처음(d667da73) 회사 통화 판매가 → 없으면 공장 VP 가격표 × vp_rate로 원화 환산했다(~2026-09-30 6934e1b7까지); 6934e1b7부터 환산 없이 그대로 — 회사 통화 판매가가 있으면 원화 그대로, 없으면 공장 VP 가격표의 VP 포인트 그대로(사용자가 수식에서 vp_rate를 직접 곱함, item_price_krw → item_price_value) [source: repo-git-log-part2 | as-of: 2026-09-30]
