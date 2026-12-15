---
name: accounting-kr
description: 한국 회계 커스텀 앱 accounting_kr(워크스페이스 "회계관리"). 더존 ERP-iU를 본떠 ERPNext GL과 분리된 KR 전표·장부·보고서를 eClestra 안에 둔 모듈로, 모회사 회계 이관과 국가별 회계 통합의 출발점
aliases: ["accounting_kr", "Accounting KR", "회계관리", "회계관리 워크스페이스", "apps/accounting_kr", "KR 회계 앱"]
metadata:
  type: module
---
## Current picture
- accounting_kr은 [[eclestra]] 안의 한국 회계 앱(모듈 "Accounting KR", doctype 접두어 `KR `)이며 ERPNext의 Account/Journal Entry/GL Entry는 쓰지도 건드리지도 않는다 [source: session-account | as-of: 2026-12-02]
- 목적: 모회사 [[kc-green-holdings]]의 [[douzone-erp-iu]] 정보 유출 피해 뒤 더존 회계관리를 본떠 eClestra 안에 만들고 모회사 데이터를 이관하기 위함이며, 장기적으로 각국 지사 회계도 eClestra로 옮길 계획이다 [source: session-account | as-of: 2026-12-02]
- 장부 = 승인(status=Approved)된 KR Voucher Line + KR Opening Balance이고, 전표 승인 상태는 docstatus가 아니라 status 필드로 관리한다 [source: session-account | as-of: 2026-12-02]
- 설치: 별도 사이트(`kc.eclestra.com`) 안은 번복됐고 eclestra 사이트에 함께 설치했다(실제 이관 때는 서버를 새로 구축할 예정) [source: session-account | as-of: 2026-12-02]
- 2026-12-03 기준 화면 doctype 26종 + 자식표 7개, 보고서 19개다 [source: session-account | as-of: 2026-12-03]
- 워크스페이스 "회계관리"(`/app/accounting-kr`)는 2026-12-03부터 System Manager, KR Accounting Manager, KR Accounting User, KC Auditor 역할에 보인다 [source: session-account | as-of: 2026-12-03]
- 화면 방식은 더존/이카운트 중 전환할 수 있으나 장부는 하나이고, 기본값은 더존이다 [source: session-account | as-of: 2026-12-02]
- 라벨·화면은 영어 계정에서도 한글로 나오며(`en.csv → ko.csv` 링크), 다른 앱과 겹치는 단어는 문맥 번역으로 처리한다 [source: session-account | as-of: 2026-12-02]
- [[role-kc-auditor]] 권한(커밋 `6bf30ced`): 문서 26종 읽기, 그중 23종 수정, 회계환경설정·전표마감·회계기수는 읽기 전용, 생성·삭제·공유·메일·가져오기 금지 [source: session-account | as-of: 2026-12-03]
- 승인 권한([[role-kr-accounting-manager]])을 가진 사용자가 없으며, 사용자는 필요한 User에게 추후 부여하기로 했다 [source: session-account | as-of: 2026-12-02]
- 데이터는 전부 가상의 표본이다(2026-12-03: KR Voucher 13건, 계정 30개, 거래처 4건 등) [source: session-account | as-of: 2026-12-03]
- 미구현(회색) 메뉴: 더존 — 부가가치세, 전자신고, 은행연동, 지급이체파일, 자동전표체크리스트, 결의서관리, 매입매출장; 이카운트 — 가지급금정산서, 수입비용, 계좌/카드 조회, 전자세금계산서, 매입/매출장 [source: session-account | as-of: 2026-12-02]
- 결정: 자료 이관은 추후에 하며, KC그린홀딩스 Company도 더존 자료를 넣어 볼 시점에 만든다 [source: session-account | as-of: 2026-12-02]
- 2026-12-04 기준 KR doctype 26개 중 12개는 어디에도 바로가기 링크가 없었다 [source: session-eclestra-main | as-of: 2026-12-04]
- 상태: 2026-12-03 이후 미커밋 변경도 명시적으로 남은 요청도 없다 [source: session-account | as-of: 2026-12-15]
- 지속 의무: 새 KR doctype·보고서에는 KC Auditor 권한 행을 함께 넣고, 메뉴·전표 규칙·보고서 조건이 바뀌면 [[session-wiki]]에 알린다 [source: session-account | as-of: 2026-12-03]
- 다른 절: 목적·배경, 구조 결정, 설치 사이트, 단계 계획, 앱 README, DocType 구성, 장부·보고서, 고정자산·감가상각, 결산·자금·지급·예산, 코드 모듈, 워크스페이스·메뉴, 더존 / 이카운트 화면 방식, 한글 표기, 역할·권한, KC Auditor 권한, 감사인용 한국어 위키, 표본 데이터, 데이터 작성자 규칙, 운영 규칙·함정, 커밋 이력, 변경 이력, 상태 [source: session-account | as-of: 2026-12-15]

## 목적·배경
- 모회사 [[kc-green-holdings]]가 쓰는 [[douzone-erp-iu]]가 정보 유출 피해를 입어, 추가 해킹 피해를 줄이려고 더존 회계관리를 참고·모방해 [[eclestra]] 안에 회계관리를 만들고 모회사 데이터를 이관하기로 했다(사용자는 모방이 법적으로 문제없음을 확인했다고 함). [source: session-account | as-of: 2026-12-02]
- 참고 자료는 더존 ERP-iU 회계관리 사용매뉴얼(2019년 7월 기준, 493쪽, 메뉴 약 250개)이며, 세무 서식·세율은 현행 법령으로 다시 확인해야 한다. [source: session-account | as-of: 2026-12-02]
- 장기 계획: 한국·중국·일본·홍콩·싱가포르·인도 지사의 개별 회계프로그램을 모두 eClestra로 이관할 계획이고, 국가별 세무·회계처리 차이 때문에 국가별 doctype을 만든다. [source: session-account | as-of: 2026-12-02]
- 국가별 현행 회계프로그램: 한국 [[ecount]], 일본 [[xero]], 홍콩·싱가포르 [[m18-erp]], 인도 [[tally]], 중국 [[kingdee-k3]]. [source: session-account | as-of: 2026-12-02]
- 계획서는 [[artifact-accounting-plan]](Claude Docs, 10개 절: 구조 원칙, 핵심 doctype, 0~9단계, 화면 대응표 4개, 이관, 타국 확장, 결정 항목). [source: session-account | as-of: 2026-12-02]
- 한국 회계 모듈 계획 문서는 [[artifact-accounting-plan]](2026-12-02)이다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 이카운트 회계 사용 안내는 ECOUNT 공식 영상 11편을 정리한 [[artifact-ecount-accounting-guide]](2026-12-02)에 있다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]

## 구조 결정
- 결정: 전표·장부·보고서까지 국가별로 전부 따로 만든다(공용 ERPNext GL을 다시 권하지 않기로 함). [source: session-account | as-of: 2026-12-02]
- 결정: 첫 적용 대상은 [[kc-green-holdings]](더존), 1단계 범위는 "매뉴얼 전체 계획부터". [source: session-account | as-of: 2026-12-02]
- 앱 `accounting_kr`, 모듈 "Accounting KR", doctype 접두어 `KR `; ERPNext([[frappe-erpnext]])의 Account/Journal Entry/GL Entry는 쓰지도 건드리지도 않는다. [source: session-account | as-of: 2026-12-02]
- 처음 계획은 clestra_app([[clestra-app]]) 안의 모듈이었으나, 별도 사이트 논의와 함께 새 앱 `apps/accounting_kr`로 만들었다(02:01 UTC). [source: session-account | as-of: 2026-12-02]
- 장부 = 승인(status=Approved)된 KR Voucher Line + KR Opening Balance. 더존처럼 승인된 전표 라인을 그대로 장부로 써서 이관·금액 대사가 1:1이 된다. [source: session-account | as-of: 2026-12-02]
- 전표 승인 상태는 docstatus가 아니라 status 필드(Pending/Approved)로 관리한다. [source: session-account | as-of: 2026-12-02]
- 거래처는 Clestra의 Customer와 섞지 않고 [[doctype-kr-partner]]를 따로 둔다. [source: session-account | as-of: 2026-12-02]
- 회사별 마스터 이름 규칙: `"<code> - <company abbr>"` (utils.scoped_name). [source: session-account | as-of: 2026-12-02]
- 회사·부서·사원 정보는 erpnext의 것을 쓴다(사이트에 frappe, erpnext, accounting_kr 필요). [source: session-account | as-of: 2026-12-02]
- 연결 재무제표: 장부가 나라별로 나뉘므로 Clestra Asia 전체 재무제표는 자동으로 나오지 않으며, 필요하면 별도 단계로 만든다. [source: session-account | as-of: 2026-12-02]
- 화면 대응표: 매뉴얼 메뉴 약 250개를 절별로 대응시키고, 번호만 다른 장부(보조원장잔액 1~6 등)는 보고서 하나에 옵션으로 합쳤다. [source: session-account | as-of: 2026-12-02]

## 설치 사이트
- 별도 사이트(`kc.eclestra.com` 제안, DB·로그인 분리로 Clestra 계정이 뚫려도 모회사 장부에 닿지 않게)로 하기로 했었다(~2026-12-02 02:04 UTC까지). [source: session-account | as-of: 2026-12-02]
- 별도 사이트 안의 절차(실행 전 번복됨): 주소 확정, DNS를 기존 ALB에 연결하고 ALB 인증서가 그 주소를 포함하는지 확인, MariaDB root 비밀번호와 sudo가 필요해 사용자가 `bench new-site kc.eclestra.com --install-app erpnext --install-app accounting_kr`을 직접 실행, 세션이 nginx 설정에 주소를 넣고 사용자가 nginx를 reload. [source: session-account | as-of: 2026-12-02]
- 결정 번복: eClestra 사이트에 함께 둔다. "실제 이관시에는 서버부터 새로 구축할테니 지금은 이관 가능 여부, 가능 범위를 먼저 확인하겠습니다." [source: session-account | as-of: 2026-12-02]
- `accounting_kr`을 eclestra 사이트에 설치했고(설치 전 14개 세션 통보, Quotation 세션([[session-quotation]]) 권고대로 캐시 비우기), 새 앱 doctype만 동기화했다. `sites/apps.txt` 끝에 accounting_kr 추가. [source: session-account | as-of: 2026-12-02]
- KC그린홀딩스 Company는 만들면 ERPNext가 기본 계정·코스트센터를 자동 생성하고 Company 목록에 노출되므로, 더존 자료를 넣어 볼 시점에 만들기로 했다. [source: session-account | as-of: 2026-12-02]

## 단계 계획
- 0~9단계: 1~3단계(기준정보 → 전표 → 장부·재무제표), 4단계 더존 데이터 이관(월별 시산표 맞춤), 5 세무, 6 결산·자산, 7 자금·지급·은행, 8 예산·손익·원가·배부, 9 Clestra Korea·Gumi 적용([[clestra-korea]], [[gumi-factory]]). [source: session-account | as-of: 2026-12-02]
- 1~3단계 뼈대가 2026-12-02 02:36 UTC에 섰고, 4단계(자료 이관)는 더존 자료 표본이 있어야 진행 가능하다. [source: session-account | as-of: 2026-12-02]
- 사용자 결정: 자료 이관은 추후에 한다. [source: session-account | as-of: 2026-12-02]
- 회색(미구현) 메뉴 54개의 순서 제안: 바로 가능(전표관리 나머지·현금출납장 5개) → 5단계 부가가치세·매입매출장 10개(현행 신고서 서식 필요)·전자신고 1개(국세청 전자신고 파일 규격) → 6단계 결산 5개·고정자산 12개 → 7단계 자금·지급 13개(지급이체파일만 은행별 규격)·은행연동 5개(은행·카드사 계약) → 8단계 예산·손익/원가 보고서 8개. 사용자가 "제안해준 순서대로" 승인. [source: session-account | as-of: 2026-12-02]
- 가장 오래 걸릴 부분은 은행연동과 전자신고(외부 계약·규격 필요)이고, 부가세는 전표입력에 부가세 보조창을 먼저 붙여야 한다. [source: session-account | as-of: 2026-12-02]

## 앱 README (apps/accounting_kr/README.md, 최종 커밋 2026-12-02)
- README의 앱 설명은 "Korean accounting (vouchers, ledgers, tax)"이며, 설치는 bench `get-app`(develop 브랜치)과 `install-app accounting_kr`로 안내한다. [source: repo-docs | as-of: 2026-12-02]
- 코드 형식·린트는 pre-commit(ruff, eslint, prettier, pyupgrade)을 쓰고 라이선스는 MIT다. 그 밖의 운영 내용은 README에 이 자료에는 없음. [source: repo-docs | as-of: 2026-12-02]

## DocType 구성 (1~3단계)
- 처음 doctype 14개: 회계환경설정, 회계단위, 사업장, 거래처, C/C, 관리항목·관리내역, 계정등록(계정별 관리항목 포함), 계정별적요, 회계기수, 전표마감, 전표(분개 라인 포함). [source: session-account | as-of: 2026-12-02]
- 이후 17개: [[doctype-kr-accounting-settings]], KR Accounting Unit, KR Business Place, [[doctype-kr-partner]], KR Cost Center, [[doctype-kr-management-item]], KR Management Value, [[doctype-kr-account]](+KR Account Management Item), KR Account Remark, [[doctype-kr-fiscal-period]], KR Voucher Closing, [[doctype-kr-voucher]](+KR Voucher Line), [[doctype-kr-opening-balance]], [[doctype-kr-statement-format]](+Row). [source: session-account | as-of: 2026-12-02]
- 고정자산 추가: [[doctype-kr-asset]], KR Asset Type, KR Asset Change. [source: session-account | as-of: 2026-12-02]
- 결산·자금·지급·예산용 doctype 13개 추가: [[doctype-kr-closing-data]], KR Prepaid Expense, KR Deposit Account, KR Card, KR Fund Plan, KR Note, KR Loan, KR Payment Term, [[doctype-kr-payment]], [[doctype-kr-budget]] 등(자식 테이블 포함). doctype 폴더 33개. [source: session-account | as-of: 2026-12-02]

## 장부·보고서
- 장부 보고서 5개: 분개장(KR Journal), 총계정원장(KR General Ledger, 월·일 단위), 계정별원장(KR Account Ledger, 거래처 필터 시 거래처원장 상세), 거래처원장(KR Partner Ledger, 잔액), 합계잔액 시산표(KR Trial Balance). 승인된 전표만 반영한다. [source: session-account | as-of: 2026-12-02]
- 초기이월입력([[doctype-kr-opening-balance]])의 기초 잔액이 장부의 이월 금액에 합산된다. [source: session-account | as-of: 2026-12-02]
- 재무제표 보고서(KR Financial Statement): 양식을 골라 조회, 재무상태표는 종료일 잔액(이월 포함), 손익계산서는 기간 발생액, Net Income은 account_class 기반. [source: session-account | as-of: 2026-12-02]
- 재무제표 한계(2026-12-02 02:25 시점): 양식 행 비어 있음(더존 계정과목 필요), 제조원가의 당기순이익 반영은 결산대체 전표 필요(6단계), 당기·전기 비교 열 없음. [source: session-account | as-of: 2026-12-02]
- 현금출납장(KR Cash Book): 회계환경설정의 현금계정 원장. 전표삭제수정이력관리(KR Voucher History): 입력·수정·승인·승인해제·삭제 이력. [source: session-account | as-of: 2026-12-02]
- 고정자산 보고서: KR Depreciation Schedule(감가상각비현황, group_by Asset/Asset Type, "상각 결산전표 생성" 버튼), KR Asset Changes(고정자산변동현황), 고정자산명세서·고정자산관리대장. [source: session-account | as-of: 2026-12-02]
- 보고서와 새 KR 문서의 회사는 사용자 계정의 회사(User.company)로 자동 입력된다(frappe.defaults 회사 기본값은 비어 있어서). [source: session-account | as-of: 2026-12-02]
- ledger.py 공용 함수: period_start, movements(by=…), opening, lines, accounts, signed. [source: session-account | as-of: 2026-12-02]

## 고정자산·감가상각
- 고정자산등록·자산유형등록: 정액법·정률법, 자산변동(자본적지출·매각·폐기·전부이동) 입력; 자산 목록에서 일괄이동·일괄매각폐기. [source: session-account | as-of: 2026-12-02]
- 감가상각 규칙(에이전트가 정함): 취득월·매각/폐기월 모두 1개월 상각; 정률법 상각률은 세법 표 값(5년 0.451); 다 상각된 자산에 1,000원 남김(비망가액); 정률법 기준 금액은 회계연도 시작 때만 다시 잡아 연중 자본적지출은 다음 연도부터 반영; 매각 처분손익 전표는 자동 생성하지 않음. [source: session-account | as-of: 2026-12-02]
- 사용자 결정: 감가상각 계산법은 추후 설정을 변경하겠다(현재 방식 유지). [source: session-account | as-of: 2026-12-02]
- 상각 결산전표: 감가상각비현황의 `상각 결산전표 생성` 버튼으로 Closing 유형 미결 전표를 만들고 `source_key="DEPR|from|to"`로 중복 생성을 막는다(assets.make_depreciation_voucher). [source: session-account | as-of: 2026-12-02]

## 결산·자금·지급·예산 (03:44 UTC 구현)
- 결산: 외화평가·기간비용 결산전표, 결산자료입력, 차기이월, 역분개, 결산부속명세서, 관리항목별·코스트센터별·프로젝트별 손익. [source: session-account | as-of: 2026-12-02]
- 설계: `posting.py`(관리항목 슬롯 채우기, 결산전표 생성 `post(...)` + source_key 겹침 검사, 관리항목별 집계 SQL), `closing.py`(역분개 `REV|name`, 차기이월 = 다음 기수 KR Opening Balance 생성·손익→retained_earnings_account, 외화평가 = 통화별 잔액×환율(입력 "USD=1380,…"), 기간비용 = KR Prepaid Expense 일할 `PREPAID|from|to`). [source: session-account | as-of: 2026-12-02]
- 지급관리: 지급조건등록, 지급내역입력(지급일 기준 미지급 건 불러오기), 지급전표 생성(Dr AP settles_line / Cr 예금). [source: session-account | as-of: 2026-12-02]
- 자금관리: 자금계획입력, 자금현황, 자금일보, 계획대비실적, 예적금계좌·대장, 어음, 차입금·대여금. [source: session-account | as-of: 2026-12-02]
- 예산관리: 신청·배정·조정과 승인, 예실대비현황, 예실대비손익계산서(예산 = 승인된 배정+조정). [source: session-account | as-of: 2026-12-02]
- 한계: 예적금대장은 계좌별 기초 잔액이 없어 기간 증감만; 어음·차입금·대여금은 대장만 있고 전표와 자동 연결 안 됨; 예산 승인은 KR Accounting Manager 필요; 역분개·차기이월·결산전표 생성·지급전표 생성 버튼은 화면에서 눌러 보지 않음. [source: session-account | as-of: 2026-12-02]
- 여전히 회색(03:44 UTC): 더존 — 부가가치세, 전자신고, 은행연동, 지급이체파일, 자동전표체크리스트, 결의서관리, 매입매출장; 이카운트 — 가지급금정산서, 수입비용, 계좌/카드 조회, 전자세금계산서, 매입/매출장. [source: session-account | as-of: 2026-12-02]

## 코드 모듈 (2026-12-03 기준)
- `posting.py`: slots(account, values), line(dc, account, amount, remark, partner, cost_center, deposit, **extra) — 관리항목 슬롯 A06 거래처·A02 C/C·A07 예적금계좌, post(company, date, lines, remark, tag, period, voucher_type, voucher_kind) — source_key 중복·기간 겹침 차단. [source: session-account | as-of: 2026-12-03]
- `closing.py`: reverse(역분개, settles_line=원 라인), carry_forward(다음 기수 KR Opening Balance, remark 마커로 재실행 시 교체), parse_rates, fx_rows(회사 기본통화 제외), make_fx_voucher, prepaid_rows(일할), make_prepaid_voucher. [source: session-account | as-of: 2026-12-03]
- `fast_entry.py`: options(company), save(kind, company, posting_date, money, rows, partner, account, supply, vat, remark) — receipt/payment/sales/purchase를 KR Voucher로 저장; Page route `kr-fast-entry/<kind>`. [source: session-account | as-of: 2026-12-03]
- 기타: budget.by_account, statements.INCOME/evaluate, reporting.col/money/total_row(번역 context 기본 "KR"), ledger.by_item(8슬롯 union), assets.make_depreciation_voucher(posting.post 사용). [source: session-account | as-of: 2026-12-03]
- 03:44 UTC 추가 보고서 9개: KR Account Schedule, KR Profit by Item, KR FX Revaluation, KR Monthly Profit, KR Fund Status(scope Cash and Deposits/All Funds; 자금일보·자금현황 겸용), KR Fund Plan vs Actual, KR Deposit Ledger, KR Budget vs Actual, KR Budget Income Statement. 전체 보고서는 19개. [source: session-account | as-of: 2026-12-03]
- `setup.py`: DOUZONE/ECOUNT 두 메뉴 정의와 전환 버튼(localStorage `kr_menu_style`, 없으면 회사 ui_style), `ROLES = ("System Manager", "KR Accounting Manager", "KR Accounting User", "KC Auditor")`; sync_menu가 메뉴 블록과 워크스페이스 roles를 설정한다. [source: session-account | as-of: 2026-12-03]
- `public/js/accounting_kr.js`(app_include_js): KR doctype Select 문맥 번역 포매터, 보고서 company 기본값(User.company)과 fiscal_period 기본값(오늘이 속한 기수). [source: session-account | as-of: 2026-12-03]
- 보고서 JSON은 `modified`를 올려야 reload-doc 때 roles가 다시 읽힌다; 번역 추가 후에는 `bench --site eclestra clear-cache`가 필요하다. [source: session-account | as-of: 2026-12-03]
- 2026-12-03 selfcheck 확장: 역분개·기간비용·외화·지급기일·예산·빠른입력·auto_approve·차기이월까지 검증, "selfcheck OK". [source: session-account | as-of: 2026-12-03]

## 워크스페이스·메뉴
- 워크스페이스 "회계관리"(Accounting KR), 주소 `/app/accounting-kr`. System Manager, [[role-kr-accounting-manager]], [[role-kr-accounting-user]] 역할에만 보였다(~2026-12-03까지; 이후 KC Auditor 추가). [source: session-account | as-of: 2026-12-02]
- 처음 구성: 바로가기 8개(전표입력, 합계잔액 시산표, 분개장, 계정별원장, 총계정원장, 거래처원장, 계정등록, 거래처정보관리) + 메뉴 카드 4개(전표관리, 장부관리, 계정설정, 기준정보)였다(~2026-12-02 02:47 UTC까지). [source: session-account | as-of: 2026-12-02]
- 02:47 UTC부터 사용자가 첨부한 더존 메뉴 그림대로 10개 묶음(전표관리 ~ 전자신고)을 3열 상자로 바꾸고 `회계기준정보`, `조직/이월/마감` 묶음을 더해 상자 12개. 만든 화면 24개는 링크, 미구현 메뉴는 회색. 기존 바로가기 8개는 없앴다. [source: session-account | as-of: 2026-12-02]
- 메뉴는 `setup.py`의 MENU 정의로 Custom HTML Block "Accounting KR Menu"를 만들고 Workspace content에 저장한다(`bench --site eclestra execute accounting_kr.setup.sync_menu`). 경로가 "/"로 시작하지 않으면 회색+괄호 메모. [source: session-account | as-of: 2026-12-02]
- 회색 메뉴 괄호 메모(사용자 요청, 커밋 c82507af): 부가가치세관리 (현행 신고서 서식 필요), 전자신고 (국세청 파일 규격 필요), 은행연동 (은행·카드사 연동 계약 필요), 지급관리·자금관리·예산관리 (개발 예정), 지급이체파일생성 (은행별 파일 규격 필요), 자동전표체크리스트 (자료 이관 때), 결의서관리 (승인 방식 결정 필요), 매입매출장 (부가세 기능 필요), 결산 나머지 8개 (개발 예정). [source: session-account | as-of: 2026-12-02]
- 사용자가 사이드바에서 Accounting KR 위치를 직접 옮겼고, 그 결과 frappe·erpnext·hrms 워크스페이스 파일 30여 개가 미커밋 수정 상태가 되었다(손대지 않음). [source: session-account | as-of: 2026-12-02]
- 결의서관리는 더존에서 그룹웨어 결재와 연결되는 기능이라 eClestra 기존 승인 흐름에 붙일지 따로 만들지 결정이 필요하다. [source: session-account | as-of: 2026-12-02]
- 2026-12-04 기준 KR doctype 26개 중 14개는 Accounting KR 카드에 링크가 있고, 12개(KR Asset, Asset Type, Budget, Card, Closing Data, Deposit Account, Fund Plan, Loan, Note, Payment, Payment Term, Prepaid Expense)는 어디에도 링크가 없었다 [source: session-eclestra-main | as-of: 2026-12-04]
- Business Review KR 워크스페이스는 왼쪽 메뉴에서 회계관리(Accounting KR) 바로 아래에 둔다([[business-review-kr]]) [source: session-eclestra-main | as-of: 2026-12-03]

## 더존 / 이카운트 화면 방식
- 사용자 요청(03:29 UTC): Clestra Korea의 회계 프로그램은 이카운트이므로 이카운트 자료([[artifact-ecount-accounting-guide]], 이카운트 초급 교재)를 참고해 만들고, '회계관리' doctype과 통합해도 되나 레이아웃·UI를 더존/이카운트 방식 중 선택할 수 있게 하라. [source: session-account | as-of: 2026-12-02]
- 장부는 하나: 두 방식이 같은 전표·장부·보고서를 쓰고 메뉴 배치와 입력 화면만 다르다. `/app/accounting-kr` 오른쪽 위 버튼으로 전환하며, 사용자가 고른 방식이 기억되고 고른 적이 없으면 회계환경설정의 "화면 방식"(ui_style: Douzone/eCount)을 따른다. [source: session-account | as-of: 2026-12-02]
- 기본값은 더존이며 Clestra Korea도 더존으로 두었다. [source: session-account | as-of: 2026-12-02]
- 저장 즉시 승인(auto_approve) 설정을 추가했으나 꺼져 있다(미결 → 승인 단계 유지). [source: session-account | as-of: 2026-12-02]
- 이카운트 입력 화면(Page `kr-fast-entry`, type=receipt|payment|sales|purchase): 입금보고서, 지출결의서, 매출전표 I, 매입전표 I — 저장하면 일반 KR Voucher가 만들어진다. 이카운트 기초등록·출력물로 계좌등록, 카드등록, 월별손익분석, 자금일보, 자금현황표를 추가했다. [source: session-account | as-of: 2026-12-02]

## 한글 표기
- 앱 번역(ko.csv)은 사이트 전체에 적용되므로(마지막 앱이 덮어씀) 일반 단어 47개(다른 앱 키 37개 + 일반 단어 10개)는 뺐고, 그래서 대체·입금·출금·미결이 ERPNext식(지불, 대기 중)으로 보였다(~2026-12-02 02:47 UTC까지). [source: session-account | as-of: 2026-12-02]
- 02:47 UTC: 대체·입금·출금·미결·회계일자·차변·대변 등 157개를 회계 화면에만 적용되는 문맥 번역으로 넣었다. [source: session-account | as-of: 2026-12-02]
- 사용자 지시(02:56 UTC): "accounting-kr 과 내부의 doctype들은 모두 한국 사용자들이 사용할 것이므로 라벨을 모두 한글로 표기해주세요." [source: session-account | as-of: 2026-12-02]
- 03:14 UTC부터 라벨·선택값·화면·보고서 이름·설명·오류 문구가 영어 계정에서도 한글로 나온다(`translations/en.csv → ko.csv` 심볼릭 링크; 사용자 대부분이 en-US). Save·Add Row·Status 같은 Frappe 코어 문구는 영어 계정에서 영어로 남는다. [source: session-account | as-of: 2026-12-02]
- 다른 앱과 겹치는 키·일반 단어는 문맥 번역(`X,한글,<doctype>` 또는 `X,한글,KR`; 코드 `_("X", context="KR")`, `__("X", null, "KR")`)으로 처리해 다른 화면 번역(Payment→지불 등)은 그대로 둔다. [source: session-account | as-of: 2026-12-02]
- 번역 주의: accounting_kr의 ko.csv가 "Add Line"을 "분개라인 추가"로 번역해 다른 앱 버튼에도 적용되므로, Production Schedule([[doctype-production-schedule]]) 화면 버튼은 "Add Order Line"으로 이름을 바꿨다 [source: session-eclestra-main | as-of: 2026-12-09]

## 역할·권한
- 역할 [[role-kr-accounting-user]](입력)와 [[role-kr-accounting-manager]](승인·승인해제)를 install.py(before_install)로 만들었다. [source: session-account | as-of: 2026-12-02]
- KR Accounting Manager를 가진 사용자가 없어 세용님 계정도 승인을 못 한다. 에이전트의 역할 부여 시도는 권한 분류기에서 차단됐고, 사용자가 "승인 권한은 필요한 User에게 추후 부여하겠습니다"라고 결정했다. [source: session-account | as-of: 2026-12-02]

## KC Auditor(모회사 감사인) 권한
- [[seyong]]이 [[kc-green-holdings]] 감사인 2명의 계정을 요청했고, [[session-eclestra-main]]이 역할 [[role-kc-auditor]]를 만들어 다른 모듈 업무 doctype 297개에 Custom DocPerm으로 읽기를 주었으나 Accounting KR은 건드리지 않았다(그곳에 Custom DocPerm 행을 만들면 JSON 권한이 작동하지 않게 되므로). [source: session-account | as-of: 2026-12-03]
- 피어 세션이 전한 "26개 Accounting KR doctype 읽기/쓰기" 요청은 외부 감사인에게 회계 쓰기 권한을 주는 변경이라 사용자에게 직접 확인받을 때까지 보류했다(피어 메시지는 사용자 승인으로 보지 않음). [source: session-account | as-of: 2026-12-03]
- 사용자가 Wiki 세션([[session-wiki]])에 직접 지시: "가상 데이터라고 표시를 넣어주세요. KC Auditor 에게 회계관리 문서, 보고서 권한도 같이 주세요. 회계관리 메뉴도 보여야 합니다." [source: session-account | as-of: 2026-12-03]
- 사용자 결정(직접 답): KC Auditor 권한은 "읽기 + 수정". 문서 26종 모두 읽기·보고서·인쇄·내보내기, 그중 23종 수정 가능; 회계환경설정·전표마감·회계기수 3종은 읽기 전용; 생성·삭제·공유·메일·가져오기 금지. 커밋 `6bf30ced`. [source: session-account | as-of: 2026-12-03]
- 화면 doctype 26종 외 자식표 7개는 부모 권한을 따른다. 보고서 19개와 워크스페이스·메뉴 블록에 KC Auditor 역할을 추가했다. [source: session-account | as-of: 2026-12-03]
- 생성 권한이 없어 감사인은 새 전표 입력·이카운트 빠른입력을 쓸 수 없고 승인·승인해제도 못 하며, 미결 전표는 고칠 수 있다. [source: session-account | as-of: 2026-12-03]
- 검증(감사인 계정 기준): 보고서 19/19 열람, 합계잔액시산표 19행, 전표 목록 13건, 사이드바에 회계관리 표시, 사용자 회사가 Clestra Korea라 회사 자동 입력됨. [source: session-account | as-of: 2026-12-03]
- 지속 의무: 새 KR doctype·보고서를 만들면 KC Auditor 권한 행을 함께 넣는다. [source: session-account | as-of: 2026-12-03]

## 감사인용 한국어 위키
- Wiki 세션(frappe-bench-f6)이 감사인 2명용 한국어 위키 7쪽을 올렸다: wiki-kr/accounting-kr(개요와 메뉴), -voucher, -ledgers, -master, -funds, -assets, -closing. 화면은 표본 데이터로 찍고 각 쪽에 표본(가상 데이터)이라고 적었다. [source: session-account | as-of: 2026-12-03]
- 개요 쪽에 "감사인(KC Auditor) 계정으로 할 수 있는 것" 절이 "읽기 + 수정" 기준으로 들어갔다. [source: session-account | as-of: 2026-12-03]
- 지속 의무: 메뉴 이름·묶음, 전표 상태·마감 규칙, 보고서 조회 조건·열 이름이 바뀌거나 회색 메뉴가 열리면 Wiki 세션([[session-wiki]])에 한 줄로 알린다. [source: session-account | as-of: 2026-12-03]
- 2026-12-03 회계관리의 자료(KR Voucher 13건, 계정 30개, 거래처 4건 등)는 전부 가상의 표본이다. [source: session-account | as-of: 2026-12-03]

## 표본(테스트) 데이터
- Clestra Korea 회사에 임의 코드의 표본 데이터를 넣었다(실제 계정과목표 아님): 계정 17, 거래처 4, 초기이월 7, 전표 8(2026-11-03~12-01, 승인 6·미결 2), 재무제표 양식 2, 회계단위·사업장 1, 코스트센터 2, 계정별적요 3. [source: session-account | as-of: 2026-12-02]
- 삭제 명령: `bench --site eclestra execute accounting_kr.sampledata.delete_all --kwargs '{"company":"Clestra Korea","confirm":"Clestra Korea"}'` (그 회사 회계 데이터만 삭제). [source: session-account | as-of: 2026-12-02]
- 03:14 UTC: 자산 3건·취득 전표 2건을 더해 전표 10건으로 재생성(sampledata.create: 계정 22·거래처 4·이월 7·전표 10[미결 2]·양식 2·자산유형 2·자산 3). [source: session-account | as-of: 2026-12-02]
- 03:44 UTC: 계좌 2개, 카드, 차입금, 선급보험료, 외화 매출, 자금계획, 어음, 예산, 지급 대기 1건, 결산자료 1건을 추가했다. [source: session-account | as-of: 2026-12-02]

## 데이터 작성자 규칙
- 2026-12-03부터 회계 표본 데이터 추가 같은 데이터 작업은 Administrator 대신 [[clea]] 이름으로 실행하고, reload-doc·sync_menu 같은 설정 작업은 그대로 한다. 12-02~03에 넣은 표본 데이터·전표는 Administrator 이름으로 남아 있다(소급 변경 안 함). [source: session-account | as-of: 2026-12-03]

## 운영 규칙·함정
- 새 doctype/report는 `bench --site eclestra reload-doc accounting_kr <doctype|report> <scrubbed_name>`로 개별 반영해 migrate가 필요 없다. [source: session-account | as-of: 2026-12-02]
- 워크스페이스는 reload-doc 하면 앱 JSON이 지워지므로 DB 문서를 save(setup.sync_menu)해 developer_mode가 파일을 쓰게 한다. [source: session-account | as-of: 2026-12-02]
- gunicorn은 자동 리로드가 없어 이미 import된 .py 수정은 웹 재적재가 필요하다 → 새 기능은 새 모듈 파일(api.py, voucher_api.py 등)에 두어 재시작을 피했다. [source: session-account | as-of: 2026-12-02]
- Frappe 함정: 빈 옵션 없는 Select는 새 문서에서 첫 옵션으로 채워짐(옵션을 `\n`으로 시작), Frappe가 페이지 버튼에 Alt+글자 단축키를 자동 배정. [source: session-account | as-of: 2026-12-02]
- 자체 점검: `bench --site eclestra execute accounting_kr.selfcheck.run` — 전표 규칙·마감·보고서·재무제표·일괄승인·반제·감가상각까지 검증하고 전부 rollback; 원문 대조를 위해 `frappe.local.lang="de"`로 실행. [source: session-account | as-of: 2026-12-02]

## 커밋 이력 (apps/accounting_kr)
- `9cd29ce1` 회계 앱 전체(기준정보, 전표, 장부 보고서 5개, 워크스페이스)와 앱 목록 파일; `1792546e` 재무제표·일괄 승인; `c4ce093c` 전표입력 더존식 조작; `ec3ac471` 라벨·테스트 데이터·워크스페이스 메뉴; `b034d04a`·`68d022b9` 한글 표기·전표복사·이력·현금출납장·고정자산; `c82507af` 회색 메뉴 괄호 메모; `56b1b00c` 결산·지급·자금·예산·이카운트 방식. [source: session-account | as-of: 2026-12-02]
- `6bf30ced` KC Auditor 권한(26개 doctype DocPerm, 보고서 19개 roles, 메뉴 ROLES). 커밋들은 origin `zone-child-table-migration`에 푸시되었고, 2026-12-07 브랜치가 `main`으로 바뀐 뒤 6bf30ced도 origin/main에 들어 있다. [source: session-account | as-of: 2026-12-07]

## 변경 이력 (repo-git-log-part2)
- 9cd29ce1: 한국 회계 앱 accounting_kr 첫 커밋 — [[douzone-erp-iu]] 회계관리 매뉴얼 기준, ERPNext 회계 doctype은 쓰지 않는다; doctype 15개(KR Account, KR Partner, KR Voucher 등), 역할 2개, 보고서 5개(분개장·원장·거래처원장·시산표 등) [source: repo-git-log-part2 | as-of: 2026-12-02]
- 9cd29ce1 전표 규칙: 대차 일치, 입금·출금 자동 현금 분개, 계정별 관리항목 필수, 미결→승인, 전표마감; 장부 = 승인 전표 라인 + 초기이월; 점검 `bench --site eclestra execute accounting_kr.selfcheck.run`(전부 rollback) [source: repo-git-log-part2 | as-of: 2026-12-02]
- 1792546e: KR Statement Format(행: 계정코드 범위·수식·당기순이익)으로 재무상태표·손익계산서 구성, KR Financial Statement 보고서, 전표 목록 선택 승인·승인해제(api.approve_many) [source: repo-git-log-part2 | as-of: 2026-12-02]
- ec3ac471: 워크스페이스를 더존 메뉴 구성의 Custom HTML Block 메뉴 하나로(setup.sync_menu, 미구현 메뉴는 회색), 일반 단어 라벨은 doctype 문맥 번역으로만 넣어 사이트 전체 번역을 덮지 않음, 표본 데이터 sampledata.create / delete_all [source: repo-git-log-part2 | as-of: 2026-12-02]
- b034d04a: KR Cash Book(현금출납장), KR Voucher History(입력·수정·승인·삭제 이력: Version + Deleted Document), 전표복사, 화면 전체 한글 표기(en.csv를 ko.csv에 연결해 영어 계정에도 적용) [source: repo-git-log-part2 | as-of: 2026-12-02]
- 68d022b9: 고정자산(KR Asset Type / KR Asset / KR Asset Change) — 정액법·정률법(세법 상각률), 비망가액 1,000원, 감가상각은 등록 값에서 매번 계산(월별 저장 없음), 상각 결산전표 생성(source_key로 같은 기간 중복 차단) [source: repo-git-log-part2 | as-of: 2026-12-02]
- 56b1b00c: 결산(역분개·차기이월·외화평가·기간비용 결산전표·결산자료입력·부속명세서·관리항목별 손익)·지급(지급조건·지급내역입력 → 지급전표)·자금(자금계획·자금일보·예적금·어음·차입금)·예산(신청/배정/조정 승인·예실대비) 메뉴와 [[ecount]] 방식 메뉴·빠른입력(입금보고서·지출결의서·매출/매입전표 I, 저장 즉시 승인 설정) 추가 [source: repo-git-log-part2 | as-of: 2026-12-02]
- 6bf30ced: [[role-kc-auditor]] 역할 — accounting_kr 문서 읽기·수정(설정·마감·기수는 읽기 전용), 보고서, 메뉴 [source: repo-git-log-part2 | as-of: 2026-12-03]

## 상태 (2026-12-15 기준)
- 2026-12-03 이후 accounting_kr에는 미커밋 변경이 없고 명시적으로 남은 요청도 없다; 12-15까지 다른 세션의 재시작·HUP 통보만 받았다. [source: session-account | as-of: 2026-12-15]
- [[artifact-accounting-plan]] 문서의 변경 감시가 2026-12-11 연결 끊김으로 종료되었고 다시 걸지 않았다. [source: session-account | as-of: 2026-12-11]
