# 전체 업무 흐름 (Opportunity → 견적 → 수주 → 생산 → 포장·출하 → 청구)

> **요약** 영업 기회에서 견적·예산을 거쳐 Project를 만들고, 설계 자료로 Clestra Sales Order(CSO)를 입력·승인하면 PBM이 BOM을 전개해 생산·포장·출하로 이어진다.
> 먼저 알아 둘 것: ① 모든 문서 ID에는 Project의 `MPR-Job ID-Contract No`가 들어간다 ([코드·ID 체계](#codes)). ② CSO **Approved**가 생산 쪽의 출발 신호다(BMP 자동 생성, 환율 고정). ③ 한국의 실제 SO 입력 원천은 도면이 아니라 디자인팀 엑셀(선제작요청서)이다(2026-12-14 기준).

## 한눈에 보는 단계

```
[1 Opportunity] → [2 견적 Clestra Quotation ← Quotation Master·Formula Library]
      → [3 Project Group·Project (Job ID)] → [4 PCS 예산서]
      → [5 Design Request] → [6 도면·선제작요청서·유리발주서]
      → [7 Clestra Sales Order + DHS + Zone] ─Approved→ [8 BMP → PBM: BOM 전개]
      → [9 생산·선제작·유리 발주] → [10 Item QR·포장·팔레트] → [11 출하·수령] → [12 청구·회계]
```

| 단계 | DocType · ID 예 | 담당 | 다음 단계로 넘어가는 조건 |
|---|---|---|---|
| 1 [영업 기회](#quotation) | Opportunities (clestra_crm) | 영업 | 상태가 Offer 단계 → 견적 작성 |
| 2 [견적](#quotation) | Clestra Quotation `QTN-26-09-28-1`, Quotation Master `QP-{id_code}-{YYMM}` | 영업(Quotation 세션) | 수주(계약) 확정 → Project 등록 |
| 3 [Project 등록](#project) | Project Group(Job ID), Project `PROJ-1K0-02373-000-001` | 영업·PM | Project가 생기면 PCS·DR·CSO를 만들 수 있음 |
| 4 [예산서](#quotation) | PCS `PCS-26-0001` (Project당 1건) | Sales → PM | Initial 서명 → Agreed → … → Final |
| 5 [설계 의뢰](#design-request) | Design Request `DR-1K0-02386-000-01` | 영업 작성, 디자인팀 처리 | DR Approved → Create > Sales Order |
| 6 [도면·발주 자료](#drawings) | NAS DWG(PL·EL·DE·S-), 선제작요청서·유리발주서(엑셀) | 디자인팀 | SO 요청서 접수 → CSO 입력 |
| 7 [수주](#sales-order) | Clestra Sales Order `SO-1G0-62027-001-001-32267-01`, DHS `SW-S-GEN` | 디자인·영업 입력, Sales Order Approver 승인 | workflow_state = Approved |
| 8 [생산 전개](#pbm) | Billing Master Preview `BMP-KR-26-161`, PBM `PBM-TC-26-200` | 생산 담당(PBM 세션) | PBM Submit → Approve |
| 9 [생산·발주](#pbm) | Fabrication/Production Schedule, Glass Blind Purchase Order | 공장 | 생산 완료 → 포장 |
| 10 [포장](#packing-qr) | Item QR, Packing QR `PPL-PROJ-1J0-30560-001-001-0106`, Packing Package, Pallet | 공장 포장 담당 | 수량 점검(Check Qty vs Billing) 후 출하 |
| 11 [출하·수령](#packing-qr) | Packing Pallet(shipment_no), CSO shipping 필드 | 공장 → 수령 측(CHKK 등) | 현장 도착 → 박스·팔레트 QR 조회 |
| 12 [청구·회계](#accounting) | PBM Generate Billing, PCS Final, 국가별 회계 | PM·회계 | PCS Final 서명, 국가별 장부 |

## 1. 영업 기회는 Opportunities에서 시작한다
1. 영업이 `Opportunities`(clestra_crm)에 기회를 등록한다. 상태: `1-Contact` → `2-Meeting` → `3-Specification` → `4/5-Offer` → `6-Verbal Approval` → `7-Won` / `8-Lost` / `9-Postponed` / `10-Canceled`.
2. 주요 필드: products, volume_lm/m2/pcs, amount, margin, success(%), job_number, bid_date, fabrication·construction 일정, competitors, lost_against/lost_reason.
3. Customer 대시보드의 Pre Sales에는 표준 Opportunity/Quotation 대신 Opportunities가 나온다.
- Clestra Quotation에 `opportunity` 링크가 있지만, 실제 전환 절차는 세션 기록에 없다(확인 필요). 레거시 One Clestra는 Project Reg Number(`PRJYYYYMM-NNNN`)를 Sales Lead 단계부터 붙였다 ([One Clestra](#one-clestra)).

## 2. 견적은 Quotation Master 단가와 Formula Library 수식으로 계산한다
1. 영업이 인테리어 CAD 위에 **견적 표기 도면**을 만든다(2023-03~, 레이어 `-CLESTRA-견적-`, 층별 LM은 `NOTE(신규)` 숫자) ([도면 작도 규칙](#drawings)).
2. Clestra Quotation 행마다 Quotation Master(ID Code 검색)를 고르고 Zone·CH·Wall LM·폭·수량·유리를 넣는다.
3. 행 단가는 Cost Code별 Formula Library 수식(AA10 → AB20 → AC40 → … → SP1)을 차례로 계산해 마진을 붙인다 ([견적·PCS](#quotation), [Formula Library](#formula-library)).
4. 인쇄는 Clestra Quotation EN / KR.
- 2026-12-13 기준 운영 견적은 3건뿐이다. 실제 견적은 아직 엑셀 견적서(SCHEDULE OF RATES / 견적내역서)가 주류다.

## 3. 수주가 정해지면 Project Group과 Project를 만든다
1. Project Group(고객+현장 단위, Job ID 1개)을 만든다. Job ID는 비워 두면 국가 prefix별 다음 번호가 자동 배정된다.
2. Project(계약 단위)를 만든다: project_group_id 선택 → customer·job_id·company 자동, MPR 선택, Contract No 자동(같은 Job의 최대값+1, 3자리).
3. 저장하면 `PROJ-{mpr}-{job}-{contract}-###`. Contract No는 잠기고, 바꾸려면 "Change Contract No" 버튼을 쓴다.
- 이후 DR·CSO·PBM이 Project에서 MPR·Job·Contract를 가져와 각자 ID를 만든다 ([Project](#project), [코드·ID 체계](#codes)).

## 4. PCS 예산서는 견적과 SO 금액을 자동으로 받는다
1. Project당 PCS 1건(`project` unique). 견적을 연결하면 견적 금액이 채워진다.
2. 단계: Initial(Sales) → Agreed(PM) → Revised(여러 번) → Final(PM, 실제 원가 입력). 서명 prepared → checked → reviewed → approved → administration, approved 서명 시 그 단계 잠김.
3. CSO·견적이 바뀌면 PCS가 자동 갱신된다(SO는 sub_no·serial_no별 최신 revision, 공장 할인 후 금액).
- 2026-12-13 기준 PCS 문서 0건(실사용 전). 상세는 [견적·PCS](#quotation).

## 5. Design Request는 영업이 쓰고 디자인팀이 처리한다
1. 영업이 Project 기준으로 DR을 작성한다. request_type: Design / B/Q / B/Q + Design, drawing_type: Floor Plan / Elevation / Detail / Others.
2. 디자인팀이 처리하고 Approved가 되면 알림과 DocShare 공유가 자동으로 간다.
3. **Create > Sales Order** 또는 CSO의 **Get Items from Design Request**로 품목을 CSO로 옮긴다.
4. CSO 상태가 DR의 `so_status`로 되돌아온다(CSO `on_change`·`after_delete` hook).
- Netflix Seoul처럼 DR 없이 진행되는 프로젝트도 있다 ([Design Request](#design-request)).

## 6. 디자인팀 도면과 엑셀이 SO의 실제 원천이다
1. 수주 후 디자인팀이 견적 도면 위에 1차 평면(PL)·입면(EL)을 그린다.
2. 인테리어 변경은 프로젝트 폴더의 접수 폴더 `YYMMDD(사유)`로 쌓이고 도면 revision이 늘어난다.
3. 최종 평입면이 나오면 **SO 요청서**를 받는다.
4. 디자인팀이 **선제작요청서**(차수별 시트, TYPE/PART/NAME/CH/PH/UW/층별 수량/TOTAL/LM/Remark)와 **유리발주서**(Zone/Glass(t)/가로/세로/Q'ty)를 만든다.
5. 실측은 보통 세 번이고, 실측마다 revision과 추가 차수 SO가 생긴다. 마지막에 "발송" 도면을 배포한다.
- 규칙·레이어·블록은 [도면 작도 규칙](#drawings), 자동화 계획은 [도면 자동화](#drawing-automation).

## 7. Clestra Sales Order는 승인되는 순간 생산으로 넘어간다
1. 헤더: Project 선택 → mpr·job_id·contract_no 자동, Sub No·Serial No로 이름 확정, Revision `00`.
2. 품목 트리(`finished_items`): Panel·Door(indent 0) → Leaf(indent 1, Pair는 2장) → 옵션(OSP: Option / Sub Contract / Price Study). 옵션 자리는 Item의 Product Section이 정한다.
3. Zone(`zone_summary`)은 공간이 아니라 **발주 차수**다(예: 선제작2차-R2, PC add).
4. 하드웨어는 Door Hardware Spec(DHS, `SW-{S|P}-{TAG}`)으로 묶는다.
5. 금액: 행 VP × `point_value` = AA10(Fab), 그 밖의 Cost Code 합산(Computation 탭).
6. 워크플로: Draft →(Submit, Design User)→ Submitted →(Review)→ Reviewed →(Approve, Sales Order Approver)→ Approved. Reject·Cancel은 Design Manager.
7. 제출 시 행을 Zone 순으로 한 번 재정렬하고, **Approved로 저장되는 순간 환율 날짜가 고정**된다.
8. 고칠 때는 Amend(revision +1) 또는 Duplicate.
- 상세는 [Sales Order](#sales-order).

## 8. 승인된 SO는 BMP를 거쳐 PBM에서 BOM으로 전개된다
1. CSO가 Approved가 되면 `on_cso_workflow_change`가 BMP 생성 작업을 1회 등록한다 → BMP가 Clea 명의로 생성되고 "BMP - Generated (PDF)" 메일이 PDF 첨부로 나간다.
2. 생산 담당이 PBM(`PBM-{abbr}-{YY}-{###}`)을 만들고 SO를 불러온다. 행 번호·Zone은 SO와 같다.
3. **Get BOM Items**: 행마다 활성 BOM을 찾아 조건(쉼표 집합 비교, Check 조건, Product Section)으로 하위 부품을 전개한다. 치수는 BOM Item의 치수별 Formula Library 수식으로 계산한다.
4. 힌지 종류·개수는 DHS와 Formula Library "Hinge Type - Mplus" 등으로 자동 채운다.
5. **Generate Billing**: sub_items(같은 품목·SIZE 합산), door_cover, panel_cover를 만든다 → 저장 → 인쇄(Clestra PBM / EN / PBM Print).
6. PBM Submit → Approve.
- SO를 고치면 PBM에서 Get BOM Items를 다시 돌려야 한다 ([PBM](#pbm), [Formula Library](#formula-library)).

## 9. 생산·선제작·유리 발주는 공장과 엑셀이 많이 맡는다
- **선제작(Pre-production)**: 한국 디비전은 엑셀 선제작요청서를 PDF로 SO에 붙인다(7월 이후 한국 SO 131건 중 35건). CSO 안에서 엑셀처럼 입력하는 시트 기능을 설계 중이다(결정 대기, [미결 사항](#open-issues)).
- **유리 발주**: 디자인팀 유리발주서(엑셀). eClestra에는 `Glass Blind Purchase Order`(`PO-{order_item_code}-{abbr}-{YY}-###`)와 `Estimate Glass Costing`이 있다. 도면 유리 치수로 유리발주서를 자동 생성할 수 있음이 Netflix로 확인됐다 ([도면 자동화](#drawing-automation)).
- **생산 일정**: Fabrication Schedule / Production Schedule(월간 보고용, 2026-12-04), 공장 스케줄 행을 Project에 잇는 `/app/fabrication-project-match`(진행 중) ([Project](#project)).
- 공장 구분: 구미(`K`), 태창(`V`), 푸네(`P`). VP Management의 factory는 Gumi / Taichang.

## 10. 포장은 구미 Top-down, 태창 Bottom-up으로 나뉜다
1. PBM이 승인되면 Item QR이 자동 생성된다(Gumi는 Door Cover와 qr_print_include Sub Items, Taicang은 모든 섹션). `/qr_item`은 로그인 없이 열린다.
2. Packing QR(PPL) 문서를 만들고 "Add PBM"으로 PBM을 연결한다.
3. **Top-down(구미)**: billing master 기준으로 품목을 팔레트 번호에 직접 배정한다.
4. **Bottom-up(태창)**: 작업자가 `/pack`에서 박스(Packing Package)를 만들고 품목 바코드를 스캔해 수량을 넣은 뒤 라벨을 인쇄한다 → 팔레트 QR을 스캔하고 박스 라벨을 스캔해 적재한다.
5. 출하 전 **Check Qty vs Billing**으로 부족·초과·extra·미적재를 확인한다(경고만, 차단 없음).
6. 라벨은 Zebra 프린터(ZPL, 90x60mm). 프린터는 Packing QR의 회사(공장) 기준으로 정한다.
- 상세는 [포장·QR·라벨](#packing-qr).

## 11. 출하와 수령은 QR로 확인한다
- CSO의 `shipping_method`(Sea/Air/Truck/Courier), `incoterms`, `scope_of_supply`, `ex_work_date`, `on_site_date`가 출하 조건이다.
- 팔레트에는 `shipment_no`와 라벨("Shipment #N")이 있다. repo의 Project Packing List 상태는 Draft / In Progress / Packed / Shipped / Delivered이다.
- 수령 측(CHKK 등)은 박스 QR(`/pkg?t=`)·팔레트 QR(`/pallet?id=&pallet=`)을 스캔해 `/pack`에서 내용을 본다(로그인 필요, 보기 전용). Item QR·구미 팔레트 QR은 로그인 없이 열린다. 안내는 위키 `wiki-*/receiving-packing`, `wiki-*/qr-lookup`.
- `Clestra Commercial Invoice` DocType이 있으나 사용 흐름은 기록에 없다(확인 필요).

## 12. 청구·원가·회계는 PBM·PCS·국가별 회계로 이어진다
- PBM의 Generate Billing 행이 청구·포장 수량의 기준이다(포장 수량 점검이 이 행과 비교).
- PCS Final 단계에서 PM이 실제 원가를 입력해 예산 대비 실적을 닫는다 ([견적·PCS](#quotation)).
- 회계는 국가별로 분리한다. 한국은 `accounting_kr`(KR Voucher 승인 전표가 곧 장부)을 KC그린홀딩스부터 적용 중이다. 각 법인의 실제 장부는 아직 현지 프로그램(이카운트, 더존, Xero, M18, Tally, Kingdee K3)에 있다 ([회계](#accounting)).
- 지급 결재(Payment Approval)는 결재만 하는 1단계로 제안 중이다(2026-12-14 기준).

## 지원 흐름

### 요청(Feedback)은 세션을 거쳐 승인 후 배포된다
1. 사용자가 eClestra에서 Feedback(`FB-xxxxx`)을 등록한다. `eclestra_page`에 따라 담당 세션 inbox로 간다.
2. 세션이 In Progress로 바꾸고 원인을 찾는다. 정보가 부족하면 Additional Details Required.
3. 고친 뒤 **배포 전에 멈추고** Waiting for Approval + 알림.
4. 세용님 승인 → 다른 세션에 사전 통보 → gunicorn HUP(또는 bench restart) → 자기 파일만 커밋.
5. Resolved + 영어 2문장 회신 + What's New 4개 언어 → 위키 수정 요청.
- 규칙은 [멀티 세션 운영 규칙](#session-protocol), 배포 절차는 [서버·배포 운영](#server-ops).

### Session Board는 매일 00:00 KST에 열린 주제를 돌린다
1. 세션이 미결을 `session_topic.note`로 올린다(상태: In Progress / Waiting on Seyong / Waiting on Others / On Hold / Done).
2. 세용님이 `/app/private/seyong`에서 댓글로 지시 → 해당 세션으로 이벤트.
3. 매일 15:00 UTC(00:00 KST)에 각 세션이 열린 주제를 점검·갱신한다.

### Project Photo는 매일 새벽 NAS에서 동기화된다
1. 사진을 NAS 공유 `photo`·`pictures`에 올린다(2026-12-11 계획: 아시아 전 지역 Dropbox 업로드 + 서울 NAS 이중 백업).
2. 03:00 KST `sync_all`: 새 파일 → Project Photo, 새 폴더 → 앨범(Project References), 엄격 자동 연결, 숨김(restricted) 계산, 썸네일.
3. 직원이 `/app/project-match`에서 앨범마다 Project를 지정한다(2026-12-11 기준 967개 중 20개 연결).
4. Project 대시보드 Connections의 Photos, Marketing Post 사진 선택기가 이 사진을 쓴다 ([프로젝트 사진](#project-photo), [마케팅](#marketing)).

### Excel 문서 요청(Document Request)은 승인 뒤 Clea가 만든다
1. 사용자가 `/app/clea`에 Excel/CSV를 첨부해 요청 → Feedback(issue_type Document Request) → eClestra Main 세션.
2. 기존 DocType에 매핑, dry run(insert 후 rollback) → Waiting for Approval.
3. 세용님 승인 → Clea 명의로 생성, 삭제는 하지 않음 ([Clea·AI](#clea-ai)).

### ID 변경은 연쇄로 따라간다
- Contract No 변경: Project → 모든 DR(제출 포함) → Draft CSO 이름 변경, 제출 CSO가 있으면 차단.
- MPR 변경: Project·DR·Draft SO 이름 연쇄 변경, 제출 SO가 있으면 차단.
- Job ID 변경: 그룹·Project 이름만 바뀌고 PBM 등 복사본은 자동으로 바뀌지 않는다 → 공장과 먼저 협조 ([Project](#project)).

## 정기 작업 시간표 (KST)

| 시각 | 작업 | 페이지 |
|---|---|---|
| 00:00 | Session Board 일일 점검 이벤트 | [세션 운영](#session-protocol) |
| 03:00 | Project Photo NAS 동기화(`project_photo_nas_sync`) | [프로젝트 사진](#project-photo) |
| 04:00 | SO Scan NAS 동기화(`so_scan_sync`) | [One Clestra](#one-clestra) |
| 09:00 | 마케팅 캠페인 자동 생성 | [마케팅](#marketing) |
| 10:01 | 환율 갱신(한국은행 ECOS, APILayer CNY 기준) | [데이터 모델](#data-model) |
| 18:00 | 승인된 Instagram 게시물 기본 게시 시각 | [마케팅](#marketing) |
| 6시간마다 | DB 백업 cron | [서버·배포 운영](#server-ops) |

## 관련 페이지
- [회사·eClestra 개요](#overview) · [코드·ID 체계](#codes) · [용어집](#glossary)
- [견적·PCS](#quotation) · [Project](#project) · [Design Request](#design-request) · [Sales Order](#sales-order)
- [PBM](#pbm) · [Formula Library](#formula-library) · [포장·QR](#packing-qr) · [회계](#accounting)
- [미결 사항](#open-issues) · [결정 로그](#decisions)

## 출처
- 세션 "Sales Order" (2026-08-25 ~ 12-14), "Quotation" (11-30 ~ 12-14), "One Clestra" (08-21 ~ 12-14)
- 세션 "PBM (Project Billing Master)" (2026-11-30 ~ 12-14), "QR" (11-05 ~ 12-14), "Formula Library" (10-16 ~ 12-14)
- 세션 "Project & Project Group" (2026-11-12 ~ 12-14), "Design Request" (11-27 ~ 12-14), "Drawings management" (11-23 ~ 12-14), "Netflix Seoul 프로젝트 파일 검증" (12-14)
- 세션 "eClestra Main" (2026-12-03 ~ 12-14), "Photo" (11-26 ~ 12-14), "Wiki" (07-30 ~ 12-14)
- 아티팩트 "eClestra 도면 기반 견적·설계·SO 자동화 분석" — https://claude.ai/artifact/J616Wes64QbETGaamBYsTW (2026-12-14)
- 아티팩트 "eClestra Permission Assignment Worksheet" — https://claude.ai/artifact/LR2UZmFakdXAxsFebqFR4b (2026-07-31)
- 아티팩트 "Reply to Freddy — bottom-up packing implemented" — https://claude.ai/artifact/SPDKUDSyZEXbFhp5grL87y (2026-10-15)
- 아티팩트 "eClestra 회계관리 구축 계획 (한국 · KC그린홀딩스 1차)" — https://claude.ai/artifact/5vVGnShotXRvRogDoCcpj9 (2026-12-02)
- GitHub `unspaces/clestra_app` `main` (코드 기준 `9d1ae84`): Opportunities, Project Packing List, Glass Blind Purchase Order, hooks.py
