---
name: doctype-pcs-cost-code
description: PCS Cost Code. PCS(예산서) 시트의 원가 코드 목록 마스터(엑셀 A21:B66 46개 + SV70). 비율·SO 매핑·노무 여부를 정한다
aliases: ["PCS Cost Code", "pcs_cost_code", "PCS 원가 코드"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `PCS Cost Code`는 Clestra Quotation 모듈(폴더 `clestra_quotation`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `field:code`, title_field `description`, DocType JSON 권한 역할은 System Manager뿐 [source: repo-doctypes | as-of: 2026-12-14]
- 필드 12개: code(필수), description, guide, sort_order, is_active("Active"), source("Default Source": Manual / Quotation / % of Sales), so_codes("Sales Order Cost Codes"), rate(%), threshold("Sales Threshold"), rate_above("Rate from Threshold", %), is_labor("Labor Cost"), sales_only("Sales Team Only") [source: repo-doctypes | as-of: 2026-12-14]
- [[doctype-pcs-cost]] 자식 표의 `cost_code`가 이 DocType을 Link로 참조한다; PCS Cost Code는 [[doctype-pcs]]와 별개의 마스터 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]

## 구조
- PCS Cost Code는 PCS 시트 목록의 "Builder" 마스터로, 엑셀 A21:B66의 46개 코드와 SV70을 더한 47행이다(`/app/pcs-cost-code`). [source: session-quotation | as-of: 2026-11-30]
- 필드: code, description, guide, sort_order, is_active(끄면 회색이지만 입력 가능), source, so_codes, rate, threshold, rate_above, is_labor, sales_only. [source: session-quotation | as-of: 2026-11-30]
- 활성 코드는 19개(엑셀 빨간 글씨 18개 + SV70)이며, 나머지는 PCS([[doctype-pcs]]) 화면의 **Show All Codes**로 본다(엑셀형 시트 도입 뒤에는 46줄 모두 항상 표시). [source: session-quotation | as-of: 2026-11-30]
- 엑셀에서 설명이 빈 SP2에는 3번째 시트의 "별도 로열티"를 넣었다. 운영 화면 46줄은 코드·설명·순서가 엑셀과 같다. [source: session-quotation | as-of: 2026-11-30]
- 기존 `Cost Code` 마스터([[doctype-cost-code]])와 따로 둔 이유: 그곳에 코드를 더하면 SO Computation 인쇄에 행이 늘어나기 때문이다. [source: session-quotation | as-of: 2026-11-30]

## 비율과 SO 매핑 규칙
- 비율: AB52 4%, AE96 0.7%(총 계약금액 3억 원 이상이면 0.5%, sales_only), SP1 2%. 노무 코드: AB20, AB44, AC33, AD71. [source: session-quotation | as-of: 2026-11-30]
- SO 매핑: AA10 ← AA10, AA11, AA60, AD01_G–AD10_G; AC34 ← AD01_D–AD04_D, AD09_D, AD10_D; AC35 ← AD08_D; AC36 ← AD06_D, AD07_D; AC40 ← AD05_D. [source: session-quotation | as-of: 2026-11-30]
- 여기서 코드나 설명을 바꾸면 이미 만든 [[doctype-pcs]] 목록에도 반영되고 승인된 금액은 그대로다. [source: session-quotation | as-of: 2026-11-30]

## 변경 이력·운영
- 초기 데이터는 멱등 patch `patches/seed_pcs_cost_codes.py`로 넣었다(수동 실행 후 patches.txt 등록). [source: session-quotation | as-of: 2026-11-30]
- 7e23f50a/b3bc89f7: PCS Cost Code 시드 패치가 patches.txt에 등록됐고, SO→Cost Code 매핑과 비율(AB52 4%, AE96 0.7%/0.5%(3억), SP1 2%)을 이 마스터에서 관리한다 [source: repo-git-log-part2 | as-of: 2026-11-30]
- 2026-11-30 기준 PCS Cost Code에는 Custom DocPerm이 없고 표준 권한은 System Manager 한 줄뿐이었다. [source: session-quotation | as-of: 2026-11-30]
