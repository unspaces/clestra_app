---
name: doctype-pcs
description: PCS(예산서, Project Computation Sheet). 프로젝트당 1건으로 견적·SO 원가를 Initial→Agreed→Revised→Final 단계별 예산과 실제 비용으로 비교하는 Clestra Quotation 문서(Quotation 세션 소유, 2026-11-30 신설)
aliases: ["PCS", "예산서", "Project Computation Sheet", "pcs", "PCS-XXXX"]
metadata:
  type: doctype
---
## Current picture
- PCS(예산서)는 프로젝트의 예산과 실제 비용을 비교하는 영업/공사(PM)팀 문서이고, 2026-11-30 [[session-quotation]]이 추가해 운영에 올렸다 [source: session-quotation | as-of: 2026-11-30]
- 프로젝트당 1건이다: naming `PCS-.YY.-.####`(예 `PCS-26-0001`), `project`는 unique·set_only_once [source: session-quotation | as-of: 2026-11-30]
- 단계: Initial(영업) → Agreed(PM) → Revised(횟수 제한 없음) → Final(PM, 실제 비용); Approved By까지 서명하면 그 단계 금액이 잠기고 다음 단계로 이관된다 [source: session-quotation | as-of: 2026-11-30]
- 원가 코드 목록은 별도 마스터 [[doctype-pcs-cost-code]](엑셀 A21:B66 46줄 + SV70)에서 관리한다 [source: session-quotation | as-of: 2026-11-30]
- 칸마다 출처(Quotation / SO / % / Manual)가 있고 수기 금액은 자동 업데이트에도 유지된다 [source: session-quotation | as-of: 2026-11-30]
- 비율: AB52 4%, SP1 2%, AE96은 계약금액 3억 원 미만 0.7%·이상 0.5% [source: session-quotation | as-of: 2026-11-30]
- 자동 갱신: Clestra Sales Order·Clestra Quotation `on_change` → `pcs.on_source_change`가 커밋 뒤 백그라운드로 승인 전 단계만 고친다 [source: repo-hooks | as-of: 2026-12-14]
- 권한: DocType JSON은 System Manager뿐이고 실제 권한은 Custom DocPerm이다 — 2026-11-30 10행 → 12-03 11행(KC Auditor 읽기) → 12-14 12행(Read Only API) [source: session-quotation | as-of: 2026-12-14]
- 지켜야 할 규칙: `PCS.company`에 `ignore_user_permissions`를 켜지 않고 `check_quotation`의 견적 권한 확인을 지우지 않는다 [source: session-quotation | as-of: 2026-11-30]
- 회사 제한 없이 모든 회사 PCS를 보는 계정: 2026-11-30 3개였다 → 2026-12-03 5개(KC 감사 계정 2개 추가) [source: session-quotation | as-of: 2026-12-03]
- 운영 상태: PCS 문서는 2026-12-15까지 0건이고, 71번 승인자·79번 계정 결정 전에는 사용 시작을 미루도록 요청했다 [source: session-quotation | as-of: 2026-12-15]
- 결정 대기: 2026-12-14 만든 읽기 전용 API 계정(`Read Only API`)이 PCS까지 읽어야 하는지(Quotation 보드 126) [source: session-quotation | as-of: 2026-12-14]
- 한계: AA10·AC34·AC35·AC36·AC40은 SO 금액이 있으면 SO를 써서 일부만 발주한 프로젝트는 원가가 적게 나올 수 있고, 3억 원 기준·VAT 10%·할증률은 한국 기준이다 [source: session-quotation | as-of: 2026-11-30]
- 미확인(2026-11-30): 운영에서 실제 Save 클릭, 견적·SO 저장에서 시작하는 자동 업데이트 전 과정, 46줄 인쇄 PDF 재생성 [source: session-quotation | as-of: 2026-11-30]
- 다른 절: 개요·목적, DocType 정의, 필드, 구조(pcs.json), Project 연동, 원가 코드, 단계와 서명, 금액 계산 규칙, SO·견적 연동, Formula Library와의 관계, 엑셀형 시트 화면, 권한(2026-11-30), 열람 범위 변화와 운영 상태(2026-12), hooks.py·배포, 변경 이력, 검증과 한계 [source: session-quotation | as-of: 2026-12-15]

## 개요·목적
- PCS(예산서, Project Computation Sheet)는 프로젝트의 예산과 실제 비용을 비교할 때 쓰는 영업/공사(PM)팀 문서이며, Quotation·Sales Order 작성 단계마다 업데이트되고 일부 항목은 수기로 편집할 수 있어야 한다(사용자 요청). [source: session-quotation | as-of: 2026-11-30]
- 원본 엑셀 양식(PCS-XXXX)은 시트 "연동 관련 1, 2"에서 견적 금액이 들어가는 칸과 PM이 작성하는 칸을 색으로 구분하고, 3번째 시트 Cost Code Description, 4번째 시트 Initial Budget 처리 기준과 Agree/Revised Budget 전환 기준, 5번째 시트 예산서 Q&A를 담는다. [source: session-quotation | as-of: 2026-11-30]
- 사용자 방침: 현 단가표의 수식은 [[doctype-formula-library]]에 작성될 예정이고, 영업사원들이 eClestra 견적으로 같은 방식으로 물량을 산출하면 예산서 원가도 Formula Library 수식에 따라 일정하게 나온다. [source: session-quotation | as-of: 2026-11-30]
- PCS는 [[session-quotation]]이 소유하며, 2026-11-30 운영 사이트에 적용·커밋됐다(커밋 7e23f50a PCS, b3bc89f7 자동 업데이트·작업 병합, 0173cb82 엑셀형 시트, 0d100f27 견적 권한 가드). [source: session-quotation | as-of: 2026-11-30]
- PCS(예산서)는 [[session-quotation]]이 사용자 요청으로 2026-11-30 추가했다(commit 7e23f50a); 같은 날 PCS·PCS Cost Code·PCS 인쇄 서식 reload-doc와 PCS 역할 권한 추가가 있었다 [source: session-project | as-of: 2026-11-30]
- PCS DocType(`pcs`, `pcs_budget`, `pcs_cost`, `pcs_product`)은 2026-11-30 추가됐다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 화면 경로는 `/app/pcs`이고 코드는 `apps/clestra_app/clestra_app/clestra_quotation/`(모듈 Clestra Quotation) 아래에 있다. [source: session-quotation | as-of: 2026-11-30]
- NAS 견적 폴더에는 프로젝트별 PCS 엑셀(예: `PCS-...02373 000.xlsx`)이 견적서와 함께 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## DocType 정의 (repo 기준)
- 모듈은 Clestra Quotation(폴더 `clestra_quotation`)이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그는 track_changes이고 제출형(is_submittable)이 아니다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname)은 `PCS-.YY.-.####`이고 제목 필드는 project_name이다 [source: repo-doctypes | as-of: 2026-12-14]
- DocType 정의의 권한 역할은 System Manager 하나다 [source: repo-doctypes | as-of: 2026-12-14]

## 필드 (repo 기준)
- 필드 30개이며 필수 필드는 project(→[[doctype-project]]) 하나다 [source: repo-doctypes | as-of: 2026-12-14]
- Link 필드: quotation→[[doctype-clestra-quotation]], customer→[[doctype-customer]], company→[[doctype-company]], currency→[[doctype-currency]] [source: repo-doctypes | as-of: 2026-12-14]
- 자식 표: products("Quantities")→[[doctype-pcs-product]], budgets("Budgets")→[[doctype-pcs-budget]], costs("Costs")→[[doctype-pcs-cost]] [source: repo-doctypes | as-of: 2026-12-14]
- Select: night_surcharge(50% (day work + 18:00-22:00)/50% (18:00-24:00)/100% (22:00-06:00)), local_surcharge(27%/25% (10 days or more)) [source: repo-doctypes | as-of: 2026-12-14]
- 환율·할인 필드: vp_rate("VP to WON (Korea)"), won_to_hkd("WON to HKD (Korea)"), vp_to_rmb("VP to RMB (Taicang)"), factory_discount(Percent) [source: repo-doctypes | as-of: 2026-12-14]
- 합계 필드: sales_amount("Sales without VAT"), total_cost("Total Costs"), margin_pct("Margin %") [source: repo-doctypes | as-of: 2026-12-14]
- 그 밖의 필드: project_no, project_name, stage("Current Budget"), matrix_html, source_note("Not Included in the Budget"), sales_orders("Sales Orders Used"), customer_contact, customer_number, customer_address, payment_terms, start_date, end_date, division [source: repo-doctypes | as-of: 2026-12-14]

## 구조 (pcs.json)
- naming은 `PCS-.YY.-.####`(예: `PCS-26-0001`)이고, `project`는 unique·set_only_once라 PCS는 프로젝트당 하나다. [source: session-quotation | as-of: 2026-11-30]
- Budget 탭: project, quotation, 할증(surcharges), `matrix_html`(시트), notes. Details 탭: 제품·물량, 고객, 일정, 환율, 회사. [source: session-quotation | as-of: 2026-11-30]
- 숨김 자식 표 `budgets`([[doctype-pcs-budget]])와 `costs`([[doctype-pcs-cost]])가 있고, `products`는 [[doctype-pcs-product]]를 쓴다. [source: session-quotation | as-of: 2026-11-30]
- 원가 코드 목록은 별도 마스터 DocType [[doctype-pcs-cost-code]](PCS Cost Code)에서 관리한다. [source: session-quotation | as-of: 2026-11-30] [source: repo-doctypes | as-of: 2026-12-14]
- PCS의 Project No., 회사, 디비전은 저장할 때마다 Project에서 다시 가져오고, 고객은 처음 만들 때만 채운 뒤 직접 고친 값을 유지한다. Project가 다른 그룹으로 옮겨지면 고객 확인이 필요하다. [source: session-quotation | as-of: 2026-11-30]
- 견적서([[doctype-clestra-quotation]])에 Project 필드가 없어, PCS를 만들 때 견적은 사람이 직접 고른다. [source: session-quotation | as-of: 2026-11-30]

## Project 연동
- PCS는 [[doctype-project]]를 Link로 쓰고 mpr·job_id·contract_no·project_name·company·customer·general_contractor·contact_person·mobile_number·expected_start_date·expected_end_date를 읽기만 한다 [source: session-project | as-of: 2026-11-30]
- PCS에는 `project_no`(mpr+job_id+contract_no 이어 붙임)와 `project_name` 복사본이 있고, validate와 백그라운드 갱신 때마다 `set_project_info`가 Project에서 다시 읽어 맞춘다 [source: session-project | as-of: 2026-12-02]
- 코드 위치: validate에서 `self.set_project_info()`(mpr, job_id, contract_no, project_name, company, customer, general_contractor 읽기), 저장 커밋 뒤 `after_commit.add(partial(_queue_update, name))`, 병합 키 `pcs_update_queued:{pcs 이름}`, 백그라운드 `update_pcs`에서도 `set_project_info()`를 다시 부른다. `project_no`와 `project_name`은 읽기 전용 Data다. [source: session-quotation | as-of: 2026-12-02]
- `PCS.project`는 unique·set_only_once지만 rename_doc가 Link를 SQL로 바꾸므로 Project rename에 문제가 없다; 백그라운드 갱신은 PCS 이름으로 찾는다 [source: session-project | as-of: 2026-12-02]
- Project 계약번호·MPR 변경으로 Project 이름이 바뀌면 rename_doc이 PCS의 project Link도 새 이름으로 바꾸고, PCS의 project_no는 다음 저장이나 자동 갱신 때 새로 계산된다. [source: session-quotation | as-of: 2026-12-03]
- 2026-12-02 시점 PCS 문서는 0건이었다 [source: session-project | as-of: 2026-12-02]

## 원가 코드(AA10~SP1)
- 원가 코드: AA10 공장(factory), AC40 유리, AB20 설치, AB44 청소, AC33 코킹, AB30 운송, AC34 HW, AD43 폐기물, AD41 예비비(contingency), AB52 PM, SP1 로열티 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 같은 코드가 엑셀 견적과 eClestra [[doctype-quotation-master]]/[[doctype-item]]에 나오고, [[doctype-clestra-quotation]] Item에는 `aa10_result`~`sp1_result` 필드가 있다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 단계와 서명
- 단계 순서: Initial → Agreed → Revised(횟수 제한 없음) → Final. `NEXT_STAGES` = Initial→Agreed, Agreed·Revised→Revised 또는 Final. [source: session-quotation | as-of: 2026-11-30]
- `STAGE_TEAM` = Initial: Sales, Agreed: PM, Revised: Sales / PM, Final: PM. [source: session-quotation | as-of: 2026-11-30]
- 서명 단계 `SIGN_STEPS=("prepared","checked","reviewed","approved","administration")`이며, Approved By까지 서명하면 그 단계 금액이 잠기고 다음 단계를 만들면 금액이 모두 이관된다. [source: session-quotation | as-of: 2026-11-30]
- 잠긴 단계를 되돌리는 `reopen`은 System Manager만 할 수 있다. Project No., 물량, 계약금액, 원가가 없으면 서명할 수 없다. [source: session-quotation | as-of: 2026-11-30]
- 2026-11-30 기준 Initial의 첫 서명(Prepared By)만 `SALES_ROLES={"Sales Manager","Estimate Manager","System Manager"}`로 제한되고, 나머지 서명은 쓰기 권한이 있으면 누구나 순서대로 할 수 있다. 승인자 제한은 `sign()`에 넣게 된다. [source: session-quotation | as-of: 2026-11-30]
- 단계 함수는 문서를 DB에서 다시 읽어, 클라이언트가 보낸 서명·상태를 믿지 않는다. 위조된 서명·상태·단계 행·출처 금액은 `start_initial`과 `guard_saved`가 되돌리거나 거부하고, 중복 원가 행은 지워 합계가 두 번 잡히지 않게 한다. [source: session-quotation | as-of: 2026-11-30]
- Final(실제 비용)은 공사팀이 직접 입력하며 구매 내역이나 엑셀 숨김 시트 기성내역서와는 연동되지 않는다. 표의 Change 열은 바로 전 단계와의 차이다. [source: session-quotation | as-of: 2026-11-30]

## 금액 계산 규칙
- 각 칸 아래에 출처(Quotation / SO / % / Manual)가 표시된다. 수기 금액은 자동 업데이트에도 유지되고(굵게 표시), 칸을 비우면 자동 값으로 돌아간다. [source: session-quotation | as-of: 2026-11-30]
- pinned=0이면 자동(SO 금액이 있으면 SO, 없으면 코드의 기본 출처), pinned=1이면 사용자가 고른 출처를 유지한다. [source: session-quotation | as-of: 2026-11-30]
- 비율: AB52 4%, SP1 2%, AE96은 전체 계약금액 3억 원 미만 0.7%, 3억 원 이상 0.5%. AE96은 Sales Manager, Estimate Manager, System Manager만 수정할 수 있다. [source: session-quotation | as-of: 2026-11-30]
- 인건비 할증: 야간·지방 할증은 노무 코드 AB20, AB44, AC33, AD71의 견적 금액에만 적용되고, 둘 다 표준단가 기준이라 비율을 더한다(예: 50% + 27% = 77%). [source: session-quotation | as-of: 2026-11-30]
- 엑셀 이미지의 할증 규칙: 야간 50%/50%/100%, 지방 27%(10일 이상 작업이면 25%). [source: session-quotation | as-of: 2026-11-30]
- 상수: `SALES_CODE="SV70"`, `VAT_RATE=10`, `M2_PRODUCT_TYPES=("Operable Wall",)`. [source: session-quotation | as-of: 2026-11-30]
- 여러 제품이면 제품별 금액과 합계가 나오며, 화면에서 이전 단계는 합계만 보이고 인쇄에는 모두 나온다. [source: session-quotation | as-of: 2026-11-30]
- ID Code가 없는 견적 행은 원가를 계산할 수 없어 빠지고 `Not Included in the Budget`에 표시된다(예: APPLE 견적 QTN-26-09-22-1은 3행, 판매금액 약 9,414만 원). 환율이 없는 SO도 같은 곳에 표시된다. [source: session-quotation | as-of: 2026-11-30]
- Factory Discount는 엑셀에 계산식이 없어 참고용으로만 둔다. [source: session-quotation | as-of: 2026-11-30]
- 2026-11-30 기준 AA10, AC34, AC35, AC36, AC40은 SO 금액이 있으면 견적 대신 SO 금액을 쓴다. 일부만 발주한 프로젝트는 원가가 실제보다 적게 나올 수 있다. [source: session-quotation | as-of: 2026-11-30]
- 원가는 견적 결과를 그대로 쓰며, 견적 수식에 곱해진 계수(시공 1.15, 유리 1.05, 자재 1.2)가 포함된다. 엑셀의 AB20은 "표준단가×물량 Only"라 엑셀 기준이면 최소한 시공 계수는 빼야 한다. [source: session-quotation | as-of: 2026-11-30]
- 활성 견적 마스터에는 AC35, AD37, AD71 원가 항목이 없어 그 비용은 직접 입력해야 한다(AC35는 SO 금액이 있으면 자동). [source: session-quotation | as-of: 2026-11-30]
- AE96 3억 원 기준, 부가세 10%, 할증률은 한국 기준이라 해외 프로젝트에 쓰려면 나라별 기준이 필요하다. [source: session-quotation | as-of: 2026-11-30]
- PCS는 SO 금액을 원가 코드별 합계로 읽어 SO 품목 행 순서와 무관하다. [source: session-quotation | as-of: 2026-12-03]

## SO·견적 연동 (자동 업데이트)
- `hooks.py`에서 Clestra Sales Order([[doctype-clestra-sales-order]])와 Clestra Quotation의 `on_change`가 `clestra_app.clestra_quotation.doctype.pcs.pcs.on_source_change`를 부른다. [source: session-quotation | as-of: 2026-11-30]
- 견적이나 SO를 저장하면 승인 전 단계만 바뀐다. 첫 초안 SO는 무시하고 제출 뒤부터 반영하며, 리비전 초안은 반영한다. [source: session-quotation | as-of: 2026-11-30]
- SO 금액은 SO Computation(`get_computation_data`)의 공장 통화 금액이며 `exchange_rate_multiplier`는 공장 통화 1 = multiplier × 현지 통화다. PCS는 인쇄 필터와 딜러 대체 VP를 끄고 `sales`(공장 할인 후)를 쓴다. [source: session-quotation | as-of: 2026-11-30]
- SO 리비전 -00과 -01이 동시에 살아 있을 수 있어, PCS는 (sub_no, serial_no)마다 최신 리비전만 쓴다. [source: session-quotation | as-of: 2026-11-30]
- 초안 SO는 편집 중 약 1.5초마다 자동 저장되므로 업데이트 작업을 병합한다: 커밋 뒤 Redis 키를 SET NX(`ex=600`)로 잡고, 작업이 키를 지운 뒤 `frappe.db.rollback()`으로 새 스냅숏을 보고 갱신한다. `enqueue(deduplicate=True)`는 작업 중 마지막 저장을 놓치므로 쓰지 않았다. 저장 6번에 작업 1개가 쌓였다. [source: session-quotation | as-of: 2026-11-30]
- Formula Library의 파생(2차) 수식은 베이스를 저장해도 사용자가 "예"를 눌러야 바뀌므로, 견적 수식 변경이 예산에 반영되는 시점도 그 뒤다. [source: session-quotation | as-of: 2026-11-30]
- Sales Order 세션([[session-sales-order]]) 측정: SO 저장 안에서 PCS가 하는 일은 PCS 조회 한 번뿐이다(0.6ms, 당시 PCS 0건); 실제 갱신은 커밋 뒤 백그라운드 작업(`refresh_sources` + `get_computation_data`)이 한다. [source: session-quotation | as-of: 2026-11-30]
- PBM이 SO `billing_status`를 바꿀 때는 `frappe.db.set_value`로 직접 써서 PCS 갱신이 일어나지 않는다 [source: session-pbm | as-of: 2026-11-30]
- 견적 계산 엔진은 formula_helper나 formula_library 모듈에 의존하지 않는다(import는 math, re, frappe, flt, safe_eval, safe_exec). 그래서 Formula Library 코드 변경은 견적·PCS 원가 계산에 영향을 주지 않는다. [source: session-quotation | as-of: 2026-12-09]
- 2026-12-11 SO 복제 시 기존 DHS 재사용(FB-00359) 변경에서도 PCS가 쓰는 SO Computation 함수 `get_computation_data`는 바뀌지 않았다. [source: session-quotation | as-of: 2026-12-11]

## Formula Library와의 관계 (Quotation 세션 통보)
- PCS 원가는 견적 엔진이 계산한 [[doctype-formula-library]] 결과(Cost Code별)를 쓴다; 견적 수식이 바뀌면 승인 전 예산 금액도 다음 업데이트 때 바뀌고, 승인된 예산은 그대로다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-30 배포에는 새 DocType PCS(커밋 `7e23f50a`)와 hooks.py의 견적·SO `on_change` 훅이 함께 들어갔고, Formula Library 파일은 바뀌지 않았다 [source: session-formula-library-part2 | as-of: 2026-11-30]

## 엑셀형 시트 화면 (2026-11-30 0173cb82)
- 사용자 요청: 새 PCS를 처음 만들 때부터 엑셀 A21~B66 목록이 보이고(Inspection List Builder→Inspection처럼 — [[doctype-inspection-list-builder]]·[[doctype-inspection]]), 사용자는 정해진 목록에서 C·D·E열만 셀을 클릭해 업데이트하는 방식이 익숙하다. [source: session-quotation | as-of: 2026-11-30]
- 결과: 새 PCS를 열면 저장 전부터 46줄이 모두 보이고 셀을 클릭해 바로 입력한다. 기본 그리드로는 제품별 열·무제한 Revised·단계별 잠금을 함께 처리하기 어려워 엑셀형 시트(`pcs.js`의 `clestra.pcs`)를 따로 만들었다. [source: session-quotation | as-of: 2026-11-30]
- 네 단계(Initial·Agreed·Revised·Final) 열이 항상 보이고, 앞 단계 승인 뒤 다음 단계의 **Start**나 빈칸을 누르면 금액이 이관된다. [source: session-quotation | as-of: 2026-11-30]
- 흰 칸만 입력하고 회색 칸은 수정 불가, 코드가 회색 글씨인 줄은 평소 안 쓰는 코드지만 금액은 입력할 수 있다. [source: session-quotation | as-of: 2026-11-30]
- 키: Enter·↑·↓ 위아래, Tab 다음 칸, Esc 입력 취소, Alt+↓ 출처·메모 변경(Source 버튼). [source: session-quotation | as-of: 2026-11-30]
- 엑셀 붙여넣기: 여러 칸을 한 번에 붙여넣으며 엑셀 행 순서(46행 → TOTAL → SV70)를 따른다. `-`는 0, `(1,000)`은 음수, 빈칸은 자동 값이고, TOTAL·글자처럼 넣을 수 없는 값은 건너뛰고 개수를 알려 준다. [source: session-quotation | as-of: 2026-11-30]
- 시트는 첫 탭이고 고객 정보·물량·일정·환율은 Details 탭에 있다. 머리글과 왼쪽 열이 고정되고, 열 때 활성 단계로 가로 스크롤한다. [source: session-quotation | as-of: 2026-11-30]
- `paint()`는 구조가 같으면 바뀐 `data-key` 노드만 고친다(전체 재렌더는 입력 중 숫자를 지움). 입력은 focusout에서 `dataset.orig`와 비교해 확정한다. [source: session-quotation | as-of: 2026-11-30]
- 시험: 서버 응답을 0.8초 늦춘 상태에서 빠르게 넣은 값 4개가 모두 남았다. Tab 뒤 포커스가 출처 버튼으로 가던 문제는 출처 조작을 표 위 막대(Source 버튼, `Alt+↓`)로 옮겨 고쳤고, 칸을 선택하면 표 위에 항목 설명이 나온다. [source: session-quotation | as-of: 2026-11-30]
- 이미 PCS가 있는 프로젝트를 고르면 저장 전에 알려 준다. Project와 Quotation을 고르면 저장 전에도(`prepare_new`) Initial 금액이 채워진다. [source: session-quotation | as-of: 2026-11-30]
- 인쇄 서식 `print_format/pcs`는 `doc.matrix()`를 써서 46줄을 모두 찍고, 금액 열이 4개를 넘으면 가로 방향이 된다. [source: session-quotation | as-of: 2026-11-30]
- 블루그레이 테마 v2는 pcs-sheet thead 머리글에도 적용된다(세용님 — [[seyong]] 지정). [source: session-quotation | as-of: 2026-11-30]

## 권한 (2026-11-30)
- 처음에는 System Manager만 PCS를 쓸 수 있었다(~2026-11-30 06:08 UTC까지). [source: session-quotation | as-of: 2026-11-30]
- 사용자 요청: "PCS 권한은 Design Request, Site Check 각각의 사용자가 모두 사용할 수 있도록 권한을 부여해주기바랍니다." ([[doctype-design-request]]·[[doctype-site-check]]) [source: session-quotation | as-of: 2026-11-30]
- Custom DocPerm(Role Permission Manager 방식, DB에만 저장, 10행): Design Manager·Design Master·Design User·Sales Manager·Sales Master Manager·Sales Order Approver·Sales User·Projects Manager·Projects User에 read·write·create·report·export·print·email을 줬고, System Manager는 기존 권한(삭제·공유 포함)을 유지한다. 다른 doctype의 Custom DocPerm 316행은 그대로다. [source: session-quotation | as-of: 2026-11-30]
- 새 역할에서 삭제·공유는 뺐다: 공유하면 원래 볼 수 없는 다른 회사 사용자에게 원가·마진이 보일 수 있기 때문이다. [source: session-quotation | as-of: 2026-11-30]
- Design Request나 Site Check를 쓰는 활성 사용자 86명 모두 PCS를 쓸 수 있고, 허용되지 않은 회사의 PCS는 목록에 안 나오고 열 수도 없다(회사 격리 불일치 0). [source: session-quotation | as-of: 2026-11-30]
- 보안 가드(0d100f27): 86명 중 55명은 견적 조회 권한이 없어, 견적 번호를 서버에 직접 보내 권한 없는 견적의 원가를 볼 수 있었다. 권한 부여 전에 견적을 지정·변경할 때 `frappe.has_permission("Clestra Quotation", "read", doc=self.quotation, throw=True)`로 확인하게 고쳤다(`check_quotation`). [source: session-quotation | as-of: 2026-11-30]
- 이미 견적이 연결된 PCS는 견적 권한이 없어도 열 수 있고 그 원가·계약금액도 보인다. [source: session-quotation | as-of: 2026-11-30]
- 규칙: `PCS.company`에 `ignore_user_permissions`를 켜지 않고(원가·마진 노출), `check_quotation`의 견적 권한 확인을 지우지 않는다. [source: session-quotation | as-of: 2026-11-30]
- 공사팀(Project User)은 Agreed를 수정할 수 있고 Initial 수정과 삭제는 못 한다. 영업(Sales User)은 견적을 연결해 새 PCS를 저장할 수 있다. [source: session-quotation | as-of: 2026-11-30]
- Initial의 수기 금액·견적·할증 변경은 Sales Manager, Estimate Manager, System Manager만 할 수 있다. 다른 사용자도 PCS를 만들 수 있지만 Initial에는 자동 금액만 들어간다. [source: session-quotation | as-of: 2026-11-30]
- 견적 권한이 없는 55명(한국 28명 중 17명)은 견적을 연결하거나 바꿀 수 없으므로, 영업이 견적을 연결해 PCS를 만들고 공사팀이 이어 쓴다. [source: session-quotation | as-of: 2026-11-30]
- 한국 PCS를 볼 수 있는 한국 외 사용자는 9명이다: Korea가 허용된 6명(India 4, Taicang 2)과 회사 제한(Company User Permission)이 없어 모든 회사 PCS를 보는 3명. 사용자 계정 설정이라 바꾸지 않았다(2026-11-30 기준; 회사 제한 없는 계정 수는 아래 2026-12 절 참고). [source: session-quotation | as-of: 2026-11-30]
- 86명 중 58명은 한국 소속이 아니다. 계정 3개는 Customer 권한이 없어 고객을 직접 고를 수 없고, Project에 고객이 있으면 자동 입력된다. [source: session-quotation | as-of: 2026-11-30]
- 한국 PM 프로필에도 Sales User가 있고 영업 프로필에도 Projects User가 있어 역할이 겹친다. Sales Manager와 Estimate Manager는 Project Manager/User 프로필에 없어 영업·공사를 나누는 유일한 기준이다. [source: session-quotation | as-of: 2026-11-30]
- 역할 겹침 때문에 단계별 담당(`STAGE_TEAM`)이 완전히 지켜지지 않는다: Initial 수정은 세 역할(Sales Manager·Estimate Manager·System Manager)로 제한되지만 Agreed와 Final은 영업도 수정할 수 있다. [source: session-quotation | as-of: 2026-11-30]

## 열람 범위 변화와 운영 상태 (2026-12)
- 2026-12-01 User 회사·다중 회사 변경을 System Manager만 하게 막은 규칙은 회사별 열람 범위를 쓰는 PCS 원가 보호에도 필요하다(그 전에는 사용자가 자기 회사를 바꿔 다른 회사 권한을 얻을 수 있었다). [source: session-quotation | as-of: 2026-12-01]
- 회사 제한 없이 모든 회사 PCS를 볼 수 있는 계정은 2026-11-30 3개였다가, 2026-12-03 KC 감사 계정 2개가 더해져 5개가 됐다(보드 79). [source: session-quotation | as-of: 2026-12-03]
- [[clea]] 계정은 회사가 지정돼 있지 않고 회사 제한도 없어 모든 회사의 PCS를 다룰 수 있다. [source: session-quotation | as-of: 2026-12-03]
- PCS Custom DocPerm 행 수: 2026-11-30 10행 → 2026-12-03 KC Auditor([[role-kc-auditor]]) 읽기(read·report·print) 한 줄이 더해져 11행 → 2026-12-14 `Read Only API` 역할 한 줄이 더해져 12행. [source: session-quotation | as-of: 2026-12-14]
- 2026-12-14 만들어진 읽기 전용 API 계정(역할 `Read Only API`, 회사 Clestra Korea([[clestra-korea]])로 제한)은 PCS를 읽고 내보낼 수 있다. 이 계정이 PCS까지 읽어야 하는지는 결정 대기(Quotation 보드 126)다. [source: session-quotation | as-of: 2026-12-14]
- (해결 단계 보충) 이 계정은 [[session-eclestra-main]]이 만들었다: Netflix Seoul 검증 세션([[session-netflix-seoul-check]], 세용님 MacBook)의 eClestra 읽기 전용 로그인 요청에 세용님이 "New read-only user"를 고르자, 역할 `Read Only API`(desk_access 1)와 Custom DocPerm(read=1·report=1만; Clestra Quotation, Quotation Master, PCS, Clestra Sales Order, Design Request, Door Hardware Spec), Clestra Korea 회사 User Permission을 가진 System User와 API 키를 Clea 이름으로 만들었다 [source: session-eclestra-main | as-of: 2026-12-14]
- PCS 문서는 2026-12-15까지 0건이다(71번 승인자와 79번 계정 결정 전에는 사용 시작을 미루도록 요청). [source: session-quotation | as-of: 2026-12-15]

## hooks.py·배포
- Clestra Sales Order `on_change`의 세 번째 훅과 Clestra Quotation `on_change` → `clestra_app.clestra_quotation.doctype.pcs.pcs.on_source_change`: 그 프로젝트(견적)를 쓰는 예산서(PCS)에서 승인 전 단계를 백그라운드로 갱신한다 [source: repo-hooks | as-of: 2026-12-14]
- 관련 패치: `seed_pcs_cost_codes`(patches.txt 마지막 줄), `setup_cost_code_master`, `consolidate_quotation_cost_codes`(pre_model_sync) [source: repo-hooks | as-of: 2026-12-14]
- 2026-11-30 seed patch `seed_pcs_cost_codes`가 patches.txt 끝에 추가됐다 [source: session-project | as-of: 2026-11-30]
- 2026-11-30 Quotation 세션이 PCS·PCS Cost Code·PCS 인쇄 서식을 reload-doc한 뒤 `pcs.py`만 올리는 웹 재시작을 했고, 이어 PCS에서 견적을 추가·변경하는 사람은 그 견적의 읽기 권한이 있어야 한다는 권한 검사(자동 업데이트 때는 예외)를 넣었다; PCS 권한은 Role Permission Manager로 추가했다 [source: session-pbm | as-of: 2026-11-30]
- 2026-11-30 Quotation 세션의 hooks.py 미커밋 변경에는 PCS 훅과 eClestra Main의 SO Scan 권한 훅이 섞여 있어 커밋을 나누라는 요청이 있었다 [source: session-pbm | as-of: 2026-11-30]

## 변경 이력 (repo-git-log-part2)
- 7e23f50a: 예산서(PCS) 신규 — 견적·SO 원가를 단계별(Initial→Agreed→Revised n→Final)로 비교, 프로젝트당 한 문서, 금액은 단계 × 제품 × Cost Code, 수기로 고친 칸은 자동 갱신이 덮어쓰지 않음; 인쇄 서식 PCS(열이 많으면 가로) [source: repo-git-log-part2 | as-of: 2026-11-30]
- 7e23f50a 금액 원천: 견적 = 엔진 Cost Code 결과 × 수량, SO = Computation(공장 할인 후, 통화 환산, 최신 리비전만); 비율 AB52 4%, AE96 0.7%/0.5%(3억), SP1 2%, SO 매핑은 [[doctype-pcs-cost-code]] 마스터에서 관리 [source: repo-git-log-part2 | as-of: 2026-11-30]
- 7e23f50a: 승인 시 단계 잠금, 다음 단계는 직전 금액을 이관, AE96은 영업만 수정 [source: repo-git-log-part2 | as-of: 2026-11-30]
- b3bc89f7: Clestra Quotation / Clestra Sales Order 저장(on_change) 시 커밋 뒤 백그라운드 작업으로 예산서의 승인 전 단계를 갱신(저장을 막지 않음, 이어지는 SO 자동 저장은 대기 작업 하나로 합침, 첫 초안 SO는 제외, 개정된 견적은 작업이 직접 찾아감) [source: repo-git-log-part2 | as-of: 2026-11-30]
- 0173cb82: 엑셀형 입력 시트 — PCS Cost Code 전체 46줄(엑셀 A21:B66)을 새 문서에서도 표시, 프로젝트·견적을 고르면 저장 전에 금액 계산, Initial·Agreed·Revised·Final 열 항상 표시(시작 전 단계는 열 머리 Start), Enter·방향키·Tab 이동·엑셀 범위 붙여넣기·Alt+↓ 출처 선택, 고객·물량·환율은 Details 탭 [source: repo-git-log-part2 | as-of: 2026-11-30]
- 0d100f27: 견적을 지정·변경할 때 견적 조회 권한을 확인 — 견적 권한이 없어도 견적 번호만 보내면 원가를 볼 수 있던 문제; 이미 연결된 견적은 다시 확인하지 않아 공사팀도 그 PCS를 열고 고칠 수 있다 [source: repo-git-log-part2 | as-of: 2026-11-30]

## 검증과 한계 (2026-11-30)
- QTN-26-09-28-1 견적 출처: 복층유리 76.7 LM, 솔리드 4.0 LM, 도어 13, 합계 94.8 LM이며 손계산과 같았다. [source: session-quotation | as-of: 2026-11-30]
- PROJ-1K0-02377-000-718(Mplus와 Operable Wall)로 Initial→Final(Revised 2회) 전 과정을 시험하고 롤백했다. [source: session-quotation | as-of: 2026-11-30]
- `test_pcs.py` 7개 테스트가 통과한다(`sites`에서 `../env/bin/python -m unittest clestra_app.clestra_quotation.doctype.pcs.test_pcs`). [source: session-quotation | as-of: 2026-11-30]
- 확인하지 못한 것: 운영에서 실제 Save 클릭, 견적·SO 저장에서 시작하는 실제 자동 업데이트 전 과정, 46줄 인쇄 PDF 재생성. [source: session-quotation | as-of: 2026-11-30]
- PCS Cost Code 글을 바꾸면 이미 만든 PCS 목록에도 반영된다(승인된 금액은 그대로). 워크스페이스에 PCS 바로가기는 추가하지 않았다. [source: session-quotation | as-of: 2026-11-30]
