---
name: doctype-quotation-master
description: Quotation Master(QM, 옛 Quotation Pricing). 제품 ID Code별 견적 원가·요율·VP 기준 마스터로, Clestra Quotation 행이 이것을 골라 원가 코드별 금액을 계산한다
aliases: ["Quotation Master", "Quotation Pricing", "quotation_pricing", "quotation_master", "QM", "Q-Master"]
metadata:
  type: doctype
---
## Current picture
- Quotation Master(QM)는 2026-04-15 Quotation Pricing에서 이름이 바뀐 견적 기준 마스터이며, [[doctype-clestra-quotation]] 행의 `quotation_master`가 ID Code(마스터)를 직접 고른다 [source: repo-git-log-part1 | as-of: 2026-04-15] [source: repo-git-log-part2 | as-of: 2026-10-13] [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 운영 레코드 이름은 `QP-MP-<ID Code>-<YYMM>`(예 QP-MP-P1B-C26-DG-4054(44)-2609)로 JSON autoname 식과 다르고, 링크에는 id_code가 보인다 [source: session-netflix-seoul-check | as-of: 2026-12-14] [source: repo-doctypes | as-of: 2026-12-14] [source: repo-git-log-part2 | as-of: 2026-10-13]
- 구성: 원가 코드 행(`cost_code_items` → [[doctype-quotation-cost-code-item]], AA10~SP1), 계산 변수 입력(`aa10_item`), 견적 BOM(`items` → [[doctype-qbom-item]]), 요율 10종, 치수·VP 필드 [source: repo-doctypes | as-of: 2026-12-14]
- 계산 엔진(quotation_engine)은 계산 시점에 설치 단가([[doctype-estimate-installation-cost]], 2026-10-01부터)와 item_vp(VP Management → Item Price 폴백, 2026-10-08부터)를 다시 읽는다 [source: repo-git-log-part2 | as-of: 2026-10-01] [source: repo-git-log-part2 | as-of: 2026-10-08]
- `vp_rate`는 2026-09-30부터 [[doctype-point-value]] Link(기본 GUMI-DO-26-01=304)이고, Factory(`set_warehouse`, 기본 GUMI)로 VP 가격표를 고른다 [source: repo-git-log-part2 | as-of: 2026-09-30]
- `*_price` 변수는 원화 환산했다(~2026-09-30 6934e1b7까지); 이후 회사 통화 판매가 → 없으면 공장 VP 가격표 값을 환산 없이 쓰고 vp_rate는 수식에서 곱한다 [source: repo-git-log-part2 | as-of: 2026-09-30]
- CQ 행의 Q-Master 자동 배정은 2026-09-28부터 `is_default` 최우선이다 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 2026-12-14 운영 레코드는 181건이고 라운드 코드는 없으며, 라운드 품목 ID Code(`KDV-R200`, `PC-R`, `KDV-R700`)는 문서 제안 단계다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 결정 대기(2026-11-30): 판넬 마스터 M2 단위 지정(보드 66), Door 프레임 설명 `W{width}mm` 변경(보드 67), `HW-BKS-MORTISE` 중복(보드 68), ID Code 검색 정확 일치 우선(보드 65) [source: session-quotation | as-of: 2026-11-30]
- 데이터 의심: 양개 프레임 P1B-P-*의 door_set_type이 "Single Door"; 활성 마스터에 원가 코드 AC35·AD37·AD71 항목이 없다 [source: session-netflix-seoul-check | as-of: 2026-12-14] [source: session-quotation | as-of: 2026-11-30]
- 이 노드의 다른 절: DocType 정의 · 필드 · ID Code와 이름 규칙 · 변경 이력 · 운영 데이터 현황 · 마스터 데이터 현황과 결정 대기 · 라운드 품목 ID Code 제안 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## DocType 정의 (repo 기준)
- 모듈은 Clestra Quotation(폴더 `clestra_quotation`)이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그는 track_changes이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname)은 `expression:"QP-" + str(doc.id_code) + frappe.utils.today()[2:4] + frappe.utils.today()[5:7]`(QP-+ID Code+연도 2자리+월 2자리)이고 제목 필드는 id_code이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이 JSON 표현식대로면 이름은 `QP-<ID Code><YYMM>`(MP 자리·YYMM 앞 하이픈 없음)인데, 운영 레코드 이름은 `QP-MP-<ID Code>-<YYMM>` 형식으로 기록돼 있어(아래 ID Code와 이름 규칙 절, 예 QP-MP-P1B-C26-DG-4054(44)-2609) JSON autoname과 다르다; 실제 이름을 정하는 코드는 이 자료에 없다 [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할은 Sales Manager, Sales Master Manager, Sales User, System Manager이다 [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 65개이며 필수 필드는 item_code(→[[doctype-item]]), company(→[[doctype-company]])이다 [source: repo-doctypes | as-of: 2026-12-14]
- Item Link 필드: item_code, clch_item_code("Ceiling Channel Code"), base_item_code("Base Code"), joint_item_code("Joint Code"), leveler_item_code("Leveler Code") 모두 →[[doctype-item]] [source: repo-doctypes | as-of: 2026-12-14]
- 그 밖의 Link 필드: uom→[[doctype-uom]], set_warehouse("Factory")→[[doctype-warehouse]], vp_rate→[[doctype-point-value]], unit_type("Door Unit Type")·height_type→[[doctype-quotation-value-settings]], glass_type_a·glass_type_b→[[doctype-selection-library]], amended_from→[[doctype-quotation-master]] [source: repo-doctypes | as-of: 2026-12-14]
- 자식 표: aa10_item("Calc Variable Inputs")→[[doctype-clestra-quotation-child]], cost_code_items→[[doctype-quotation-cost-code-item]], items→[[doctype-qbom-item]] [source: repo-doctypes | as-of: 2026-12-14]
- Select: door_set_type(Single Door/Pair Door), glass_thk_a·glass_thk_b(5/6/8/10/12), inst_type("AB20 (Install Type)": Metro - New Installation/Metro - Dismantle/Metro - Reinstallation/Regional - New Installation/Regional - Dismantle/Regi…, 원본 목록이 잘림) [source: repo-doctypes | as-of: 2026-12-14]
- 요율 필드: margin_rate, mat_margin, mat_rate, glass_rate, inst_rate, ch_surcharge_rate, other_rate, buffer_rate, pm_reserve_rate, royalty_rate [source: repo-doctypes | as-of: 2026-12-14]
- 치수 필드: stnd_ch, ch, lh, crh, trh, width, buffer_width, unit_width("Door Unit Width"), height [source: repo-doctypes | as-of: 2026-12-14]
- 그 밖의 필드: product_section, id_code, quotation_title("Quotation Display Name"), item_vp, refresh_vp(버튼), is_active, is_default, total_cost, base_total_cost, target_price, difference, clch_vp·base_vp·joint_vp·leveler_vp, is_tempered_a/b, glass_cost_a/b, is_double_partitions, inst_cost, desc_variables_html("Available Variables"), quotation_desc, item_name, description [source: repo-doctypes | as-of: 2026-12-14]
- 이 DocType을 Link로 가리키는 곳: [[doctype-qbom-item]](qbom_no), [[doctype-clestra-quotation-item]](quotation_master) [source: repo-doctypes | as-of: 2026-12-14]

## ID Code와 이름 규칙
- Panel ID Code는 기본 코드 + 하이픈 + 변형이다(예: `PC-J6`, `WC-A`, `KVSC-N`) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 레코드 이름은 `QP-MP-<ID Code>-<YYMM>` 형식이다(운영 Panel 코드 43개 기준) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- [[doctype-clestra-quotation]] Item의 `quotation_master` 필드가 ID Code를 가리킨다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 원가 코드(AA10~SP1)가 엑셀 견적과 Quotation Master/Item에 같은 이름으로 나온다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 변경 이력
- 2026-02-25 Quotation Pricing(quotation_pricing) doctype의 가격 계산과 Clestra Quotation 자식 표(clestra_quotation_child) 연동을 개선했다 [source: repo-git-log-part1 | as-of: 2026-02-25]
- 2026-03-09 Quotation Pricing과 Quotation Value Settings(quotation_value_settings)를 갱신했다 [source: repo-git-log-part1 | as-of: 2026-03-09]
- 2026-04-15 `91a94504`: Quotation Pricing을 Quotation Master로 리네임했다(doctype·파일·참조 일괄 변경); 같은 커밋에서 Zone/QBOM Item/Quotation Cost Code Item/Value Settings 필드를 조정했다 [source: repo-git-log-part1 | as-of: 2026-04-15]
- 2026-07-13 Quotation Master의 [[doctype-vp-management]] 조회도 order_by='start_date desc, creation…'로 최신 start_date 요율을 쓰게 했다 [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2bdb3515: `quotation_title`(견적 표기명) 필드 추가 — CQ 행에서 QM 선택 시 품명으로 자동 사용 [source: repo-git-log-part2 | as-of: 2026-09-22]
- 4aaecb36: 도어 마스터(C26/C32 FSDU)에 AC40 행(Q-MP-AGD-S/DGAGD-S)을 추가해 유리 옵션을 마스터 엔진(면적×유리단가×glass_rate)에서 계산하도록 데이터 전환 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 2af48a61: CQ 행의 Q-Master 자동 배정은 `is_default` 최우선(이전: 설명 보유→최신순); French GHL-2602의 is_default 해제 [source: repo-git-log-part2 | as-of: 2026-09-28]
- d4f70f44: QM의 Point Value 조회는 Active 최신 1건 기준(company 필터 제거) [source: repo-git-log-part2 | as-of: 2026-09-28]
- 1d095f6b: QM 저장 시 유리 단가 자동 채움(`fill_glass_costs`); 데이터: QP-MP-P1B-C26-DG-4054(44)-2609 유리 단가 0 → 54,318/45,923, AC40 105,253, target 806,000 → 964,000 재산출 [source: repo-git-log-part2 | as-of: 2026-09-29]
- d667da73: Company 아래 Factory(`set_warehouse`, 기본 GUMI) 추가, 기존 86건 GUMI 백필; Factory로 Item Price VP 가격표를 매핑(GUMI/TC/Pune) [source: repo-git-log-part2 | as-of: 2026-09-30]
- d667da73: `vp_rate`를 Int에서 [[doctype-point-value]] Link로 바꿨다(기본 GUMI-DO-26-01=304, Active만 선택, 기존 숫자 304 → GUMI-DO-26-01 매핑); 엔진은 Link 이름을 `point_value_rate()`로 해석(86건 재계산 결과 전환 전과 동일) [source: repo-git-log-part2 | as-of: 2026-09-30]
- 변수 접미사 규칙: `*_vp` = VP Management, `*_price` = Item Price [source: repo-git-log-part2 | as-of: 2026-09-30]
- `*_price`는 처음(d667da73) 회사 통화 판매가 → 없으면 공장 VP 가격표 × vp_rate로 원화 환산했다(~2026-09-30 6934e1b7까지); 6934e1b7부터 환산 없이 그대로 — 회사 통화 판매가가 있으면 원화 그대로, 없으면 공장 VP 가격표의 VP 포인트 그대로(사용자가 수식에서 vp_rate를 직접 곱함, item_price_krw → item_price_value) [source: repo-git-log-part2 | as-of: 2026-09-30]
- 6934e1b7 동반 데이터 정리: Q-DOOR FRAME-ST-CUTOUT X-AA10 수식을 원래 구조 `(item_vp+transom_cladding_price*2)*vp_rate+...`로 복원하고 SCT 마스터 변수값 114 VP(품목 KR-PS-092 = VP from GUMI 114)를 복원 — AA10 496,371.20 동일 [source: repo-git-log-part2 | as-of: 2026-09-30]
- 5d7e4d2a: 설치 단가를 계산 시점에 [[doctype-estimate-installation-cost]]에서 서버 조회한다(quotation_engine `INST_TYPE_COLUMNS`·`installation_cost`·`fill_install_cost`, calculate()에서 호출) — QM 저장/재계산과 견적 행 계산이 모두 단가표 현재값을 써 스냅샷 드리프트 제거; `quotation_master.get_installation_cost` 삭제(엔진으로 이동) [source: repo-git-log-part2 | as-of: 2026-10-01]
- 5d7e4d2a: 단가표에 품목이 없으면 inst_cost 입력값을 유지하고 경고(0으로 덮지 않음), AB20 행 Missing 표시; QM 폼에서 Install Type 선택은 재계산만 호출, 단가표 값일 때 Install Cost 읽기 전용 [source: repo-git-log-part2 | as-of: 2026-10-01]
- f6ae3de0: VP Management가 없는 품목(하드웨어 KR-SC-* 등)의 item_vp를 Item Price 값 그대로(회사 통화 판매가 → 없으면 공장 VP 가격표) 쓴다 — `get_vp`는 VP Management 다음 순서로 Item Price 폴백(company·set_warehouse 인자), `quotation_engine.fill_item_vp`가 계산 시점에 같은 규칙으로 갱신, 가격 없음 + item_vp 0일 때만 경고 [source: repo-git-log-part2 | as-of: 2026-10-08]
- e65a9b54: VP 변수의 빈칸=미입력, 0=입력값으로 구분 — QM `clch_vp`/`base_vp`/`joint_vp`/`leveler_vp` Int→Data, Clestra Quotation Child.value Float→Data(빈칸 저장 가능); 엔진은 빈칸을 0으로 계산하되 Missing 표시, item_vp(Int)는 기존처럼 0=미입력; 패치로 품목 없이 0인 변수 행 11건 등 정리 [source: repo-git-log-part2 | as-of: 2026-10-08]
- e65a9b54 배경: 숫자 필드(NOT NULL DEFAULT 0)는 빈칸을 저장할 수 없어 0이 '미입력'을 겸했고, 의도적 0(예: KR-No-VP-Item)에도 미입력 경고가 떴다 [source: repo-git-log-part2 | as-of: 2026-10-08]
- 0554f340: Quotation Master `title_field=id_code` + `show_title_field_in_link` — 링크가 id_code로 보인다; 한 Item에 QM이 여럿(AL/SL, Active/Inactive)이라 견적 행은 ID Code(마스터)를 직접 고른다 [source: repo-git-log-part2 | as-of: 2026-10-13]

## 운영 데이터 현황(2026-12-14)
- Quotation Master는 181건이고 라운드 코드는 없다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 양개 프레임 P1B-P-*의 door_set_type이 "Single Door"로 되어 있어 데이터 오류로 보인다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- Netflix 품목은 라운드를 빼면 모두 Quotation Master에 있다: KDV(판넬), P1B-C26-4054(44)(단일 프레임), P1B-P-C26-4054(44)(양개 프레임), 54T FGD A/I(문짝), PC, KABDV, KT1DV, ABM30, ABL. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- 제안 라운드 코드(KDV-R200 등)에 연결할 Item 코드는 API 권한(Item 403)으로 확인하지 못해 설계팀 확인이 필요하다. [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]

## 마스터 데이터 현황과 결정 대기 (session-quotation, 2026-11-30)
- 활성 판넬 마스터 43개는 모두 단위가 비어 있고, 면적 단가 판넬 마스터 중 어느 것을 M2로 지정할지 결정 대기다(보드 66). [source: session-quotation | as-of: 2026-11-30]
- 활성 Door 마스터 40개의 프레임 설명이 `{width}mm`로 되어 있어 `W{width}mm`로 일괄 변경할지 결정 대기다(보드 67). [source: session-quotation | as-of: 2026-11-30]
- `HW-BKS-MORTISE`가 2605와 2610 두 건으로 중복돼 모두 활성·기본값이고 품목·원가·목표가가 같다. 어느 것을 남길지 결정 대기다(보드 68). [source: session-quotation | as-of: 2026-11-30]
- ID Code 검색에서 "PC"를 입력하면 정확히 일치하는 `PC`가 8개 중 7번째로 나온다. 정확히 일치하는 항목을 맨 위로 올리는 것은 한 줄 수정이며 결정 대기다(보드 65). [source: session-quotation | as-of: 2026-11-30]
- 활성 문짝 마스터 45개는 모두 폭 1000이다(예전 폭 3000 문제는 해결됨). [source: session-quotation | as-of: 2026-11-30]
- 양개 도어 마스터의 설치비는 모두 195,500원이다(예전 0원 문제는 해결됨). [source: session-quotation | as-of: 2026-11-30]
- 활성 견적 마스터에는 원가 코드 AC35, AD37, AD71 항목이 없다. 수식을 등록하고 Quotation Master에 연결하면 PCS에도 반영된다. [source: session-quotation | as-of: 2026-11-30]
- 견적 수식에는 시공 1.15, 유리 1.05, 자재 1.2 계수가 곱해져 있다. [source: session-quotation | as-of: 2026-11-30]

## 라운드 품목 ID Code 제안(문서 제안, 운영 미반영)
- `KDV-R200` = Mplus Double Glazed Round Partition (R200), 단위 Nos, 기준 단가 751,000원(260710 견적 시트); 라운드 코너 1개 = 1 Nos, 원가 AA10 395,200, AB20 100,000, AD43 11,856, AD41 11,856, AB52 29,323, SP1 16,756 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `KDV-R200`을 폭이 있는 Panel 행으로 넣으면 기존 로직이 Wall LM에서 자동으로 빼 주며, 근거는 견적의 "Plus Round profile" 행과 설계팀 엑셀의 "Curved Steel KLP+KDV set (R200)" 25개다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `PC-R` = Mplus Power Column Round Panel, Nos, 620,000원(근거: 견적 8F "W300~650mm module" 행, 원가 구성 미확인) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `KDV-R700`(선택) = Mplus Double Glazed Round Partition (R700), 단가 미정(근거: 설계 폴더의 `NETFLIX MPLUS KDV(R700)-R.dwg`) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 코드를 만들지 않은 것: 견적의 "Minus Glass (M2)" 행(197,000/M2, 최종 견적 수량 모두 0), 도면의 "ROUND(by Int.)"(인테리어 공급분) [source: session-netflix-seoul-check | as-of: 2026-12-14]
