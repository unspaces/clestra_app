---
name: artifact-accounting-plan
description: eClestra 회계관리 구축 계획(한국 · KC그린홀딩스 1차) 아티팩트. 더존 ERP-iU 회계관리를 국가별 회계 모듈 Accounting KR로 옮기는 0~9단계 계획서로, 국가별 분리·KR 접두 doctype·승인 상태 필드 같은 설계 결정을 담는다
aliases: ["eClestra 회계관리 구축 계획 (한국 · KC그린홀딩스 1차)", "eClestra 회계관리 구축 계획", "회계관리 구축 계획", "회계관리 구축 계획서", "Accounting plan"]
metadata:
  type: document
---
## Current picture
- 2026-12-02 작성된 계획서로, [[douzone-erp-iu]] 회계관리 매뉴얼(493쪽, 메뉴 약 250개)을 한국 전용 회계 모듈 [[accounting-kr]]로 옮기며 0~9단계로 나눠 [[kc-green-holdings]]부터 적용한다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 2026-12-02 확정: 전표·장부·보고서까지 국가별로 따로 만들고, KC그린홀딩스부터 시작하며, 코드보다 이 계획서를 먼저 확정한다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 10절 결정 1~3번은 2026-12-02에 정해졌다: 제품은 ERP-iU, 개발은 eClestra 사이트에서 하고 실제 이관 때 서버를 새로 구축, 다른 계열사는 제외(자료 이관 범위는 개발 후 결정) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 한국 모듈은 ERPNext([[frappe-erpnext]])의 Account·Journal Entry·GL Entry를 쓰지 않고, doctype은 `KR` 접두어로 만들며 다른 나라 모듈과 이름·필드·규칙을 공유하지 않는다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 공유하는 것은 회계 규칙이 없는 조직 정보(Company, Department·Employee, Project, User·Role·User Permission, Currency Exchange)뿐이고, 거래처는 `KR Partner`로 따로 둔다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 장부는 별도 테이블 없이 승인된 전표 라인을 그대로 쓰고, 승인 상태는 Frappe 제출(docstatus)이 아니라 상태 필드로 둔다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 1~3단계가 끝나면 전표 입력과 재무제표 조회가 되고, 4단계에서 더존 데이터를 옮겨 월별 시산표를 맞춘 뒤 세무·결산·자금·예산을 붙이며 9단계에 [[clestra-korea]]·[[gumi-factory]]([[ecount]] 이관)로 넓힌다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 진행 현황(2026-12-02): 1~3단계 뼈대(기준정보, 전표입력·승인·마감, 건별 반제, 장부 5종, 재무제표 양식과 재무제표, 메뉴 화면)가 eClestra 사이트 회계관리 워크스페이스에 있고 표본 데이터는 Clestra Korea 회사에 들어 있다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 미결(10절 4~7번): 전자세금계산서 발행 경로, 은행·법인카드 거래내역 수집 수단, 세무 대리인, KC그린홀딩스 화면 검토자 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 매뉴얼은 2019년 7월 기준이라 신고 서식과 세율은 현재 법령으로 다시 확인해야 한다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 이 노드의 다른 절: 개요 / 확정된 방향 / 공유 코어와 비공유 원칙 / 핵심 doctype 설계 / 전표 동작 규칙 / 단계별 순서 / 화면 대응표(시스템관리·회계기준정보, 재무관리, 자산·자금·예산, 세무·은행연동) / 더존 데이터 이관 절차 / 다른 나라 확장 / 진행 현황 / 결정 필요 항목 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 개요
- 2026-12-02 작성, 작성자 표기 @Se yong([[seyong]]); 더존 ERP-iU 회계관리 매뉴얼(493쪽, 메뉴 약 250개)을 한국 전용 회계 모듈로 옮기며 9단계로 나눠 [[kc-green-holdings]]부터 적용하는 계획서다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 독자는 회계 모듈 구축 결정권자([[seyong]])와 [[kc-green-holdings]] 회계 담당자·세무 대리인이다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 대상 모듈은 [[accounting-kr]](모듈 이름 `Accounting KR`), 원본 시스템은 [[douzone-erp-iu]]이다 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 확정된 방향 (2026-12-02)
- 2026-12-02에 세 가지가 정해졌다: 전표·장부·보고서까지 국가별로 따로 만든다, KC그린홀딩스부터 시작한다, 코드보다 이 계획서를 먼저 확정한다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 모듈 원칙: 국가별로 앱을 따로 둔다(한국은 accounting_kr); 지금은 [[eclestra]] 사이트에 설치해 개발·확인하고 실제 이관 때는 새로 구축하는 서버에 설치한다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 모듈 이름은 한국 `Accounting KR`, 이후 `Accounting JP`·`HK`·`SG`·`IN`·`CN`을 같은 방식으로 추가한다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- doctype 이름 규칙: 국가 접두어를 붙인다(예: `KR Voucher`, `KR Account`); 다른 나라 모듈과 이름·필드·규칙을 공유하지 않는다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 한국 모듈은 ERPNext의 Account·Journal Entry·GL Entry를 쓰지 않고, 기존 회계 doctype은 건드리지 않고 그대로 둔다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 화면은 더존의 메뉴 구성·용어·입력 순서·단축키를 따르되 그래픽·로고는 복제하지 않고 eClestra 테마를 쓴다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 언어: 필드 라벨은 영문으로 정의하고 한국어 번역을 더존 용어 그대로 붙인다(전표입력, 관리항목, 반제 등) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 10절 결정 1~3번이 2026-12-02에 정해졌다: 제품은 ERP-iU, 개발은 eClestra 사이트에서 하고 실제 이관 때 서버를 새로 구축, 다른 계열사는 제외; 자료 이관과 이관 범위는 개발 후에 정한다 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 공유 코어와 비공유 원칙
- 국가 모듈이 함께 쓰는 것은 회계 규칙이 없는 조직 정보뿐이다: Company(회사정보 등록), Department·Employee(부서등록·사원관리), Project(프로젝트 기본정보), User·Role·User Permission(사용자·그룹·권한관리), Currency Exchange(환율정보등록, [[doctype-currency-exchange]]) [source: artifact-accounting-plan | as-of: 2026-12-02]
- Company는 권한 분리 기준이고, KC그린홀딩스를 새 Company로 만든다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- KC그린홀딩스 프로젝트는 Clestra 프로젝트와 섞이지 않게 Company로 구분한다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 더존의 회사/회계단위/부서/사원 권한 4단계는 Role과 User Permission으로 구현한다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 거래처는 공유하지 않는다: 더존 거래처는 매출처·매입처·금융기관·카드사·개인을 한 마스터에 담아 Clestra의 Customer([[doctype-customer]]) 6,415건과 성격이 달라 `KR Partner`를 따로 만들고 필요할 때만 Customer·Supplier에 연결한다 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 핵심 doctype 설계
- 장부는 따로 테이블을 두지 않고 승인된 전표 라인을 그대로 장부로 쓴다(더존도 같은 방식이라 이관·대사가 1:1) [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Accounting Settings`(회계환경설정, [[doctype-kr-accounting-settings]]): 회사별 설정 1건, 전표·회계번호 채번 방식, 마감 단위, 이월이익잉여금 처리 방식, 부가세 신고 유형 등 [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Accounting Unit`(회계단위 관리): 본점·지점 단위, 본지점 계정 연결 [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Business Place`(사업장정보 등록): 사업자등록번호 단위, 부가세 신고와 세금계산서 발행의 기준 [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Partner`(거래처정보관리, [[doctype-kr-partner]]): 구분(주요·금융·개인·신용·기타), 사업자등록번호, 대표자, 업태·종목, 세금계산서 담당자, 계좌 [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Account`(계정등록, [[doctype-kr-account]]): 코드(기본 5자리, 최대 10자리), 레벨(과목·항목·세목), 차대구분, 기표여부, 계정구분, 외화 여부, 연동항목, 건별반제, 자금계획, 관리항목 표(최대 8개, 필수 A·D·C·X) [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Management Item`(관리항목등록, [[doctype-kr-management-item]]): A·B·C·D 타입 코드, 형태(일반·날짜·금액·수량·율), 코드 여부 [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Management Value`(관리내역등록): 사용자 정의 관리항목(A21~A25, D 타입)의 내역 코드 [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Account Remark`(계정별적요등록): 계정별 표준 적요 [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Fiscal Period`(회계기수/차기이월, [[doctype-kr-fiscal-period]]): 기수와 회계기간, 이월 상태 [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Voucher`(전표입력·승인, [[doctype-kr-voucher]]): 회계단위, 작성부서·사원, 회계일자, 전표구분(대체·입금·출금), 전표유형, 상태(미결·승인), 회계번호, 승인자 [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Voucher Line`(전표 분개 라인): 차대, 계정, 금액, 적요, 거래처, 관리항목 1~8(코드·내역), 외화·환율, 예산, 자금과목, 반제 원인 라인, 연동 문서 [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Opening Balance`(초기이월입력, 차기이월, [[doctype-kr-opening-balance]]): 기수 초 잔액(계정 × 관리항목) [source: artifact-accounting-plan | as-of: 2026-12-02]
- `KR Voucher Closing`(전표마감): 일·월·년, 결의마감·승인마감, 회계단위·전표유형·작성부서별 마감 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 전표 동작 규칙 (매뉴얼 그대로)
- 미결 전표는 장부에 반영되지 않고, 승인하면 회계번호를 받아 장부에 반영되며, 승인해제하면 다시 수정할 수 있다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 사용자별 입력방식(미결입력·승인입력·승인수정)에 따라 저장과 동시에 승인될 수 있다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 대체전표는 차변 합계와 대변 합계가 같아야 저장되고, 입금·출금 전표는 현금 계정이 자동으로 반대편에 들어간다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 계정에 연결한 관리항목 중 필수 항목이 비면 저장되지 않는다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 건별반제 계정은 반제 전표 입력 때 원인전표를 고르는 보조창이 뜨고 일부 금액 반제가 된다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 연동항목 계정(부가세·받을어음·지급어음·자산·차입금·유가증권·선급비용)은 보조창에서 입력한 내용이 해당 관리 문서로 함께 저장된다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 마감된 기간에는 입력·수정·삭제가 막히고, 승인마감이면 승인·승인해제도 막힌다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 전표 삭제와 수정은 이력으로 남긴다(Frappe Version과 삭제 이력 doctype) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 결정: 승인 상태는 Frappe의 제출(docstatus)을 쓰지 않고 상태 필드로 둔다; 제출 방식은 승인해제 때 문서 번호가 바뀌어 더존 흐름과 맞지 않기 때문이다 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 단계별 순서 (0~9단계)
- 1~3단계가 끝나면 전표를 입력하고 재무제표를 볼 수 있고, 4단계에서 더존 데이터를 옮겨 숫자를 맞춘 뒤 나머지 영역을 붙인다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 0단계 준비: `Accounting KR` 모듈, KC그린홀딩스 Company, 역할(Role) 3종, 더존 데이터 표본 입수; 완료 기준은 표본으로 계정·거래처·전표 구조 확인 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 1단계 기준정보: 회계환경설정, 회계단위·사업장, 거래처, 계정·관리항목·적요, 회계기수(매뉴얼 2절, 3절 1~2); 완료 기준은 더존 계정과목과 관리항목을 그대로 등록 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 2단계 전표: 입력·승인·조회출력·복사·삭제이력·변경내역, 전표마감, 초기이월(3절 4, 4절 1); 완료 기준은 더존의 한 달 치 전표를 같은 순서로 입력해 저장·승인 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 3단계 장부·재무제표: 분개장, 일(월)계표, 총계정원장, 계정별원장, 현금출납장, 거래처원장, 보조부원장, 건별 반제, 외화 장부, 시산표, 재무상태표, 손익계산서, 재무제표 양식; 완료 기준은 같은 전표로 더존과 시산표·재무제표 금액 일치 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 4단계 더존 데이터 이관과 병행 검증; 완료 기준은 이관 기수 전체의 월별 시산표가 더존과 일치 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 5단계 세무: 부가세 연동, 세금계산서, 부가세 신고서, 합계표, 부속명세, 전자세금계산서, 전자신고 파일(8절); 완료 기준은 한 분기 신고서가 더존 출력과 일치하고 세무 대리인 확인 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 6단계 결산·자산: 결산전표(기간손익·외화평가), 결산대체(원가·손익), 고정자산, 감가상각(4절 7, 5절); 완료 기준은 더존 직전 기수 결산 결과 재현 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 7단계 자금·지급·은행: 자금계획, 예적금, 어음, 차입금, 유가증권, 지급관리, 은행 거래내역(4절 11, 6절, 9절); 완료 기준은 자금일보와 지급 전표 처리 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 8단계 예산·손익·원가·배부(4절 8~10, 7절); 완료 기준은 예실 대비 현황, C/C·프로젝트별 손익 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 9단계 [[clestra-korea]]·[[gumi-factory]] 적용([[ecount]] 이관); 완료 기준은 한국 법인 전체가 같은 모듈 사용 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 단계 진행 절차: ①해당 절 매뉴얼 화면을 doctype·보고서 단위로 확정 ②신규 doctype만 추가(기존 doctype JSON은 수정하지 않아 다른 세션 작업과 겹치지 않음) ③더존 실제 데이터로 입력·조회 재현해 금액 대조 ④KC그린홀딩스 회계 담당자가 화면을 써 보고 의견 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 5단계 신고 서식과 6단계 감가상각·결산 규칙은 세법 판단이 들어가므로 세무 대리인 확인을 거쳐야 완료로 본다 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 화면 대응표: 시스템관리·회계기준정보 (매뉴얼 2~3절)
- 시스템관리는 대부분 eClestra에 이미 있는 기능(코어=Frappe·ERPNext 기본)으로 대신하고, 회계기준정보는 전부 신규 doctype으로 만든다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- DD 관리·다국어 입력 → 번역(Translation, 코어); 자료 IMPORT → Data Import + 더존 이관 스크립트(4단계); 리포트 관리 등록 → Print Format(3단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 코드관리 → `KR Code`(금융기관·전표유형 등 공통 코드, 1단계); 자동채번등록·통제/시스템/도움창 환경설정 → `KR Accounting Settings`(1단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 회계환경설정(공통·재무·자산·예산·세무·지급) → `KR Accounting Settings` 탭별 구성(1단계, 이후 단계마다 탭 추가); 결의서(증빙유형·결의코드·부서연결) → `KR Evidence Type`, `KR Resolution Code`(7단계); 전자세금계산서 → `KR Business Place`의 발행 설정(5단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 거래처정보관리·거래처조회 → `KR Partner` + 목록 화면(1단계); 거래처정보 변경내역 → Version 보고서 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 그룹·사용자·권한·메뉴관리 → Role, Role Profile, User, 워크스페이스(코어, 0단계); 세부권한·처리버튼 권한 → Role Permission Manager, User Permission, 버튼별 Role 검사 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 사용자 입력방식(미결입력·승인입력·승인수정) → 신규 Role 3종으로 구분(0단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 회사정보 등록 → Company; 회계단위 관리 → `KR Accounting Unit`; 사업장정보 등록 → `KR Business Place`; C/C 정보등록·그룹 → `KR Cost Center`(그룹 포함); 부서·사원 → Department, Employee; 프로젝트 → Project(Company로 구분) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 예적금계좌등록 → `KR Deposit Account`; 신용카드등록 → `KR Credit Card`; 사업자등록번호 → `KR Partner` 번호 변경 이력 보고서; 휴일정보등록 → Holiday List(7단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 계정등록 → `KR Account`(트리 화면); 관리항목·관리내역 → `KR Management Item`, `KR Management Value`; 계정별적요 → `KR Account Remark`; 관리항목일괄변경 → 일괄 변경 도구(기존 전표 소급, 3단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 자금과목등록 → `KR Fund Item`(7단계); 작성부서·코스트센터-계정과목 연결 → `KR Account`의 연결 표; 재무제표양식·계정그룹·계정과목연결 → `KR Statement Format`([[doctype-kr-statement-format]], 양식 × 행 × 계정 범위, 3단계); 현금흐름항목 → `KR Cash Flow Item`(6단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 회계기수/차기이월 → `KR Fiscal Period` + 이월·해제 버튼; 초기이월입력 → `KR Opening Balance`; 전표마감(일·월·년) → `KR Voucher Closing`(달력 화면), 모두 2단계 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 화면 대응표: 재무관리 (매뉴얼 4절)
- 재무관리 메뉴 약 80개는 입력 doctype 10여 개와 보고서 약 35개로 정리되고, 번호만 다른 같은 성격의 장부는 보고서 하나에 조회 옵션으로 합친다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 전표입력 → `KR Voucher` 입력 화면(분개 그리드 + 관리항목 패널, 차액채움·전표복사·상세검색, 단축키); 전표승인 → 승인 화면(일괄 선택, 승인·승인해제, 회계번호 재채번, 번호 지정, 일자 변경), 2단계 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 전표조회출력 → 전표 목록 + 전표 인쇄 양식; 전표체크리스트 → 체크리스트 보고서(자동전표 구분 옵션); 전표삭제이력관리 → `KR Voucher Delete Log`; 전표변경내역 → Version 보고서, 2단계 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 본지점 전표 일괄처리·정리현황 → 보조창 + 현황 보고서(3단계); 결의서입력(자동전표입력) → `KR Resolution`(증빙유형·결의코드로 전표 자동 생성, 7단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 3단계 보고서: 분개장, 일계표·월계표, 총계정원장, 계정별원장, 현금출납장, 주요계정 증감현황, 거래처원장(잔액·상세 탭), 보조원장잔액 1개·보조부원장상세 1개(1~6을 관리항목 조합 옵션으로 통합), 반제 현황·계정잔액 명세서, 채권연령분석, 외화 장부 3개, 합계잔액 시산표, 기간별 손익계산서 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 재무상태표·손익계산서 → `KR Statement Format` 기반 재무제표(제출용·관리용, 과목·항목·세목, 국문·영문), 3단계 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 매입매출장(부가세 연동 자료 기준)은 5단계; 제조원가보고서·현금흐름표·이익잉여금처분계산서·자본변동표는 6단계 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 결산전표처리 → `KR Prepaid Expense`(선급비용 계산, [[doctype-kr-closing-data]]), 외화평가, 결산 전표 자동 생성; 결산대체(원가/손익) → 대체 전표 자동 생성 화면, 6단계 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 8단계: C/C·관리항목·월별 손익현황 1개(축 옵션), 프로젝트별 손익현황, 원가현황 1개, 배부 `KR Allocation Unit`·`KR Allocation Basis`, 배부계산 화면 + 보고서 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 7단계 지급: 채무계정 관리항목·지급조건 → `KR Payment Term`([[doctype-kr-payment]], 상계 대상 계정 포함); 지급내역등록·전표처리 → `KR Payment`(채무 선택 → 지급 → 전표 생성) [source: artifact-accounting-plan | as-of: 2026-12-02]

## 화면 대응표: 자산·자금·예산 (매뉴얼 5~7절)
- 세 영역 모두 전표입력의 연동항목 보조창에서 자료가 시작되므로 입력 doctype은 2단계 전표 화면과 연결해 만든다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 자산(6단계): `KR Asset`([[doctype-kr-asset]]), `KR Asset Type`(내용연수·상각방법·업종), `KR Asset Change`(자본적 지출·매각·폐기·이동), 보험·담보 표, 고정자산 대장 1개, 감가상각비 보고서 1개, 자산변동현황, 일괄 처리 도구 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 자금(7단계): `KR Fund Plan`(일·월·년), 자금 계획·실적 보고서, 자금일보·계좌별 자금현황, 예적금 보고서 2개, `KR Note`(받을·지급·전자어음 구분), `KR Note Book`, 받을어음·지급어음 보고서, `KR Loan`, 차입금 보고서, `KR Security`, 유가증권 보고서 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 예산(8단계): `KR Budget Unit`, `KR Budget Account`(연결 표 포함), `KR Business Plan`(사용할 때만), `KR Budget`([[doctype-kr-budget]], 신청 → 승인 → 배정, 마감 상태), `KR Budget Adjustment`, 예산 보고서 4개 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 감가상각은 정액법·정률법과 한국 세법의 내용연수·상각률 표를 따르고, 상각률 표와 월할 계산 규칙은 세무 대리인 확인 대상이다 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 화면 대응표: 세무·은행연동 (매뉴얼 8~9절)
- 세무와 은행연동은 더존이 자사 서비스(Bill36524, CMS)에 연결해 둔 영역이라 외부 연결 수단을 새로 정해야 한다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 부가세 보조창 → `KR Tax Invoice`: 세무구분(과세·영세·면세·불공제·수입·수출·신용카드·기타), 공급가액, 세액, 거래처, 사업장, 기재사항(5단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 부가세 신고서 → `KR VAT Return`(신고 기간 × 사업장, 집계 후 수정 가능); 합계표 보고서 3개; 홈택스 전자신고 파일 생성 도구; 납부서 인쇄 양식; 영세율·공제·신용카드 부속명세(5단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 부동산 임대·재활용폐자원 등 특수 서식은 KC그린홀딩스가 실제로 제출하는 서식만 구현한다(확인 후 결정) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 접대비 → `KR Entertainment Expense`; 전자세금계산서(36524) → 발행 사업자 API 연동 + 비교 보고서; 업무용승용차 → `KR Business Vehicle`(운행기록·관련 비용) (5단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 은행거래내역·법인카드 승인내역 → `KR Bank Transaction`, `KR Card Transaction`(수집 → 전표 처리); 이체내역 → `KR Payment`의 이체 파일 생성 (7단계) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 매뉴얼은 2019년 7월 기준이라 신고 서식과 세율은 현재 법령으로 다시 확인해야 한다 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 더존 데이터 이관 절차
- 이관 순서는 기준정보 → 기초 잔액 → 전표이고, 기수마다 월별 시산표가 더존과 일치해야 다음 기수로 넘어간다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- ①더존 자료 입수(DB 백업이 가장 좋고 안 되면 메뉴별 엑셀 내보내기) ②기준정보(계정과목, 관리항목·관리내역, 거래처, 부서·사원, 회계단위·사업장, 예적금계좌, 적요) ③이관 시작 기수 기초 잔액을 `KR Opening Balance`에(계정 × 관리항목) [source: artifact-accounting-plan | as-of: 2026-12-02]
- ④전표를 전표번호·회계번호·승인 상태 그대로, 관리항목 1~8과 반제 연결도 함께 ⑤연동 자료(부가세, 고정자산·감가상각 누계, 어음, 차입금) ⑥기수별 대사(월별 합계잔액 시산표, 거래처원장 잔액, 재무상태표·손익계산서) [source: artifact-accounting-plan | as-of: 2026-12-02]
- 이관 스크립트는 여러 번 다시 돌려도 결과가 같게(멱등) 만들고, 운영 반영 전에 건수와 합계만 출력하는 모의 실행을 먼저 한다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 받은 자료는 더존 화면이 닫힌 뒤에도 원본 확인이 되도록 가공 전 상태로 따로 보관한다 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 다른 나라 확장
- 나라마다 같은 절차를 처음부터 반복한다: 현지 프로그램 화면·데이터 기준으로 전용 모듈을 만들고 현지 회계 담당자와 세무 대리인이 확인한다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 한국 `Accounting KR`: 이관 원본 더존·이카운트([[ecount]]), 대상 KC그린홀딩스·Clestra Korea·Gumi Factory [source: artifact-accounting-plan | as-of: 2026-12-02]
- 일본 `Accounting JP`: 이관 원본 [[xero]], 대상 [[clestra-kk]], 먼저 정할 것은 회계연도·소비세 방식 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 홍콩 `Accounting HK`: 이관 원본 [[m18-erp]], 대상 [[clestra-hong-kong]], 먼저 정할 것은 회계연도 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 싱가포르 `Accounting SG`: 이관 원본 M18, 대상 [[clestra-singapore]], 먼저 정할 것은 기본 통화(현재 HKD)·GST [source: artifact-accounting-plan | as-of: 2026-12-02]
- 인도 `Accounting IN`: 이관 원본 [[tally]], 대상 [[clestra-india]]·[[pune-factory]], 먼저 정할 것은 기본 통화(현재 USD, 법정 장부는 INR)·회계연도 4~3월·GST [source: artifact-accounting-plan | as-of: 2026-12-02]
- 중국 `Accounting CN`: 이관 원본 [[kingdee-k3]], 대상 [[clestra-china]]·[[taicang-factory]], 먼저 정할 것은 Taicang 기본 통화(현재 HKD, 장부는 RMB)·发票 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 장부가 나라별로 나뉘므로 Clestra Asia 전체 연결 재무제표는 자동으로 나오지 않고, 필요하면 나라별 계정을 그룹 공통 계정에 대응시키는 연결 보고서를 별도 단계로 만든다 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 진행 현황
- 2026-12-02 기준 1~3단계 뼈대가 만들어졌다: 기준정보, 전표입력·승인·마감, 건별 반제, 장부 5종, 재무제표 양식과 재무제표, 메뉴 화면이 eClestra 사이트의 회계관리 워크스페이스에 있다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 확인용 표본 데이터는 Clestra Korea 회사에 들어 있다 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 결정 필요 항목 (10절)
- 1: KC그린홀딩스가 쓰는 더존 제품이 ERP-iU인지, DB 백업 또는 엑셀 내보내기를 받을 수 있는지(0단계 전) → 2026-12-02 ERP-iU로 정해짐 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 2: KC그린홀딩스 자료를 지금의 eClestra 사이트에 함께 둘지 같은 서버 별도 사이트로 분리할지(모회사 회계 자료가 Clestra 직원 계정과 같은 DB에 들어감) → 개발은 eClestra 사이트, 실제 이관 때 서버 새로 구축으로 정해짐 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 3: 이관 범위(회계단위·사업장 수, 사용자 수, 몇 기수, 다른 계열사 포함 여부) → 다른 계열사 제외로 정해짐, 자료 이관 범위는 개발 후 결정 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 4: 전자세금계산서 발행 경로(더존은 Bill36524로 발행, 팝빌 같은 발행 사업자 API 계약 필요), 5단계 전 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 5: 은행·법인카드 거래내역 수집 수단(더존 CMS 대체 조회 서비스 계약, 없으면 은행 엑셀 업로드), 7단계 전 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 6: 세무 서식·감가상각 규칙을 확인할 세무 대리인, 5단계 전 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 7: KC그린홀딩스 회계 담당자 중 화면 검토자, 1단계 전 [source: artifact-accounting-plan | as-of: 2026-12-02]
