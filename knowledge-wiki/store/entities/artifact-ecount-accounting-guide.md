---
name: artifact-ecount-accounting-guide
description: 아티팩트 「이카운트 ERP 상황별 회계관리 설명서」(2026-12-02). ECOUNT 공식 YouTube 「상황별 회계관리」 영상 11편을 메뉴 경로·입력 순서로 정리한 한국어 안내서로, accounting_kr 이카운트 방식 화면의 참고 자료
aliases: ["이카운트 ERP 상황별 회계관리 설명서", "이카운트 회계관리 설명서", "ECOUNT 상황별 가이드"]
metadata:
  type: document
---
## Current picture
- 2026-12-02 작성된 [[ecount]] 사용 안내서이며, ECOUNT 공식 영상 11편을 1편 = 1개 장으로 정리했다(메뉴 이름은 영상 촬영 시점 기준) [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- [[accounting-kr]]의 이카운트 방식 화면(입금보고서·지출결의서·매출/매입전표 I)을 만들 때 참고 자료로 쓰였다 [source: session-account | as-of: 2026-12-02]
- 기본 흐름: 매출전표 → 입금보고서(외상매출금) → 채권채무잔액분석표, 매입전표 I → 지출결의서(외상매입금) → 채무 검색 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 핵심 규칙: 기초잔액 기준일자 이전 날짜로 전표를 입력하지 않는다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 핵심 규칙: 카드매출은 부가세 유형 카드매출 + 입금계좌 카드사로 넣어야 미수금이 카드사로 잡히고, 수수료는 월 마감 일반전표(지급수수료/미수금)로 정리한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 재고관리 구매·판매·외주비는 회계반영(건별 또는 일괄)을 해야 매입매출장·손익계산서에 나타난다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 건별 채권·채무 관리는 기능설정에서 채권번호·채무번호 관리를 켜야 한다(기본은 거래처별 전체 금액) [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 다른 절: 개요, 01 자금관리 흐름, 02 기초잔액, 03 은행/카드사, 04 거래처 관계, 05~07 회계반영, 08 카드매출, 09 건별 채권채무, 10 고정자산, 11 수입비용 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]

## 개요
- 2026-12-02 작성; 원본은 ECOUNT ERP 공식 YouTube 채널 「상황별 회계관리」 영상 11편이고, 영상 1편 = 1개 장(메뉴 경로, 입력 순서, 화면 캡처, 주의사항, 요약)으로 구성된다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 대상 시스템은 [[ecount]]이다; 설명서 자체에는 작성 목적·대상 독자가 적혀 있지 않다(Account 세션([[session-account]])에서 이카운트 참고 자료로 쓰인 기록은 [[ecount]]·[[accounting-kr]] 참고) [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 구성: 1부 개요(01 자금관리의 일반적 흐름), 2부 기초등록(02 기초잔액·잔액 변경, 03 은행/카드사 통합관리, 04 거래처 간 관계 설정), 3부 전표입력(05 구매, 06 판매, 07 외주비용, 08 카드매출), 4부 실무활용(09 건별 채권채무, 10 고정자산, 11 수입비용) [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 각 장은 영상 자동 생성 자막을 바탕으로 정리했고, 메뉴 이름은 영상 촬영 시점 기준이며 메뉴 경로는 "회계 I > Fast Entry > 입금보고서" 형태로 표기한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]

## 01 자금관리의 일반적 흐름
- 매출 흐름: 매출전표(회계 I > 매출매입거래 > 매출전표 I 또는 Fast Entry > 일반전표에서 구분 매출전표) → 수금 입금보고서(Fast Entry, 계정 외상매출금) → 잔액 확인 채권채무잔액분석표(출력물, 채권 선택) [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 매출전표를 저장하면 해당 거래처의 외상매출금이 그만큼 늘어난다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 매입 흐름: 매입전표 I → 지급 지출결의서(Fast Entry, 계정 외상매입금) → 채권채무잔액분석표 채무 검색 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 지출결의서에서 추가정보 > 입력 > 부가세 정보 탭에 매입 내역을 넣으면 매입전표를 따로 만들 필요가 없다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 매출·매입과 동시에 돈이 오가면 매출·매입전표의 입금(출금) 계좌를 통장 또는 현금으로 선택해 입금보고서·지출결의서를 생략한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]

## 02 기초잔액 설정·잔액 변경
- 기초잔액은 회계 I > Fast Entry > 잔액조정입력에서 기준일자(이전 재무제표대로면 작년 말일)를 고르고 계정별 조정 버튼으로 실잔액을 넣는다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 보통예금은 거래처 코드에 등록 통장, 외상매출금은 거래처별 미수 금액을 넣고, 통장·거래처는 기초등록(계좌등록·거래처등록)에 먼저 있어야 선택된다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 원재료(재고자산)는 자동생성전표로 기초+증가 금액과 기말 금액을 넣고, 차이(대체금액)는 제품매출원가로 처리된다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 규칙: 기준일자 이전 날짜로 전표를 입력하면 잔액이 달라지므로 입력하지 않는다(현금및현금성자산이 마이너스로 보이는 식으로 출력물이 틀어짐) [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 사용 중 잔액 강제 조정도 같은 잔액조정입력 메뉴에서 조정 날짜를 골라 거래처별 실잔액을 고친다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]

## 03 은행/카드사 통합관리
- 통장: 기초등록 계좌등록(계정 보통예금) → 계좌/카드 > 입출금계좌조회 → 즉시조회 → 입금은 입금보고서, 출금은 지출결의서 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 법인·체크카드: 카드등록(계정 미지급금) → 카드매입내역조회(인증정보 관리에서 카드사 등록) → 지출결의서 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 카드 매출: 카드사등록(계정 미수금, 수수료율) → 카드매출조회(여신금융협회 계정으로 연동대상 등록) → 매출전표 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 은행 연동은 각 은행 사이트의 빠른계좌조회 서비스에 먼저 등록되어 있어야 하고, 연동 등록 때 "이카운트 연결" 항목에 기초등록한 계좌·카드·카드사를 반드시 지정한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]

## 04 거래처 간 관계 설정
- 본사업장·부사업장을 거래처등록에 모두 등록한 뒤 하단 관계설정에서 대표 거래처(본사업장)와 연결 거래처(부사업장)를 묶는다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 회계반영 거래처는 세금계산서 발행 방식을, 미수금관리 거래처는 채권 집계 방식을 결정한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 네 방식: ①대표 거래처 합산/대표 → 전표 1장 ②대표 거래처 분할/대표 → 본사업장 명의 전표 2장 ③개별/대표 → 거래처별 전표, 채권은 본사업장 ④개별/개별 → 전표·채권 모두 거래처별(필요할 때 거래처별채권에서 연결거래처합산 조회) [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 확인 경로: 재고 I > 영업관리 > 판매일괄회계반영에서 본사업장·부사업장 판매 건을 함께 체크해 하단 매출전표 I로 반영 → 회계 I > 전표관리에서 전표 확인 → 재고 I > 영업관리 > 거래처별채권에서 미수금이 어느 거래처로 잡혔는지 확인(검색 조건 "대표거래처로 합산 > 연결거래처합산") [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]

## 05~07 구매·판매·외주비 회계반영
- 재고관리에서 입력한 구매·판매 내역은 회계반영을 해야 매입매출장과 손익계산서에 나타난다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 1건 = 전표 1장: 구매입력/구매조회(판매입력/판매조회)의 + 탭 → 매입전표(매출전표) [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 여러 건: 구매일괄회계반영·판매일괄회계반영에서 구분 "전표별"이면 건별 1장, "거래처별"이면 거래처별로 묶어 1장 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 세금계산서 금액이 총액과 다르면 상세 버튼 또는 일부반영으로 품목만 골라 반영하고, 남은 금액은 일괄회계반영 화면에 남는다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 매출 세금계산서는 회계반영 후 회계 I > 전자(세금)계산서 > 세금계산서진행단계에서 인증서 첨부로 국세청에 발행한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 외주비는 재고 I > 생산/외주 > 생산입고 II 입력화면설정에 단가·공급가액·부가세 항목을 추가해야 입력할 수 있고, 외주비일괄회계반영(전표별/거래처별)으로 매입전표를 만든다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 외주비 단가가 항상 같으면 품목등록 단가/원가 탭에 넣어 두면 생산입고 때 자동으로 불러온다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 구매 회계반영 결과는 회계 I > 출력물 > 손익계산서에서 제품매출원가 또는 상품매출원가로 자동 반영된 것을 확인한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 외주비일괄회계반영 메뉴 경로는 재고 I > 생산/외주 > 외주비회계반영 > 외주비일괄회계반영이며, 반영 후 손익계산서에서 제품매출원가 금액을 확인한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]

## 08 카드매출 회계처리
- 순서: 카드사 등록(계정 미수금) → 매출전표 I(부가세 유형 카드매출, 입금계좌 카드사) → 카드사 입금(카드매출대금회수 또는 입금보고서 미수금/카드사) → 월 마감 시 수수료 정리 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 반드시 지킬 규칙: 부가세 유형은 카드매출, 입금계좌는 카드사로 해야 매출은 매출처로, 미수금은 카드사로 잡히고 매출처 외상매출금이 남지 않는다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 수수료 정리 분개: 월 마감 일자로 일반전표에 차변 지급수수료 / 대변 미수금(카드사); 예시 매출 100,000원, 입금 97,000원, 잔액 3,000원이 수수료 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 카드사별 관리가 필요 없으면 "통합카드" 하나로 등록하고 수수료율은 넣지 않는다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 카드사별 등록 + 수수료율 입력한 경우 입금은 회계 I > 현금거래 > 카드매출대금회수에서 카드사·입금계좌·실제 통장 입금액을 넣어 저장한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 카드사 미수금 잔액은 회계 I > 출력물 > 계정별 거래처별 원장(계정 미수금, 거래처 카드사)에서 확인하며, 수수료 정리 후 다시 보면 잔액이 0이 된다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]

## 09 건별 채권채무 관리
- 이카운트는 기본적으로 거래처별 채권·채무를 전체 금액으로 관리하며, 건별 수금 관리는 채권번호(채무번호)를 부여해야 한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 예: 같은 업체에 100만·200만·300만 원 매출이 있으면 거래처관리대장·채권채무잔액분석표에는 600만 원으로만 보인다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 입금 전표가 필요 없으면 "채권만 감소" 버튼으로 채권만 줄일 수 있다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 켜기: Self-Customizing > 환경설정 > 기능설정 > 회계 탭 > 채권채무관리에서 채권번호·채무번호 관리를 필수입력 또는 선택입력으로 설정 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 채권번호는 직접 입력, Fn > 번호생성(연월일 + 일련번호), 또는 기능설정 자동 코드번호 생성(메뉴 오픈 시)으로 부여한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 수금 시 회계 II > 채권관리 > 채권감소등록 또는 입금보고서 추가정보의 금액배분으로 건별 채권을 줄이고, 매입은 채무감소등록·지출결의서로 같은 방식이다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]

## 10 고정자산 관리
- 목적은 감가상각 계산·전표 처리와 고정자산 수불(수량 증감) 관리이고, 메뉴는 회계 I > 고정자산 아래다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 흐름: 고정자산등록(자산·감가상각충당금·감가상각비 계정, 정액법/정률법, 내용연수, 잔존가치, 수량관리) → 고정자산증가/감소 → 감가상각계산 → 전표 생성 → 고정자산대장·수불부·손익계산서 확인 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 이카운트 사용 전 취득·매각 내역은 고정자산전표조회 하단 내역등록으로 분개 없이 기록한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 처분손익 숫자가 양수면 유형자산처분이익, 음수면 유형자산처분손실 계정을 쓴다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 고정자산 유형등록에 유형명·각 계정·계산 방법을 미리 저장해 두면 고정자산등록에서 유형만 골라 감가상각 계산 여부와 수량관리만 추가로 넣으면 된다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 감가상각계산: 메뉴 하단 신규 → 계산할 기간 선택 → 저장 → 계산 처리의 전체 계산으로 내역 확인 → 전표 생성 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]

## 11 수입비용 관리
- 수입 한 건의 물품 대금과 부대비용을 관리번호로 묶어 모으고 통관이 끝나면 자산 계정으로 대체하며, 메뉴는 회계 II > 수입비용 아래다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 흐름: 관리번호등록(코드는 임의 숫자 또는 수입신고번호) → 서류(매입대금 청구서·세금계산서·일반영수증 수령) → 지급(거래대금 지급/관세사 지급) → 통관 완료 시 본계정대체 → 수입관리대장 확인 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 외화 청구서는 Fn에서 외화를 골라 외화 금액과 환율을 넣으면 원화로 환산되고, 관세사가 대신 출금하면 세금계산서 수령 때 출금계좌를 관세사로 넣는다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 원하는 비용 항목이 없으면 왼쪽 비용항목등록에서 추가하거나 불필요한 항목을 삭제한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 본계정대체: 수입관리대장에서 수입 건의 총 금액을 확인한 뒤 통관된 날짜, 구입 자산(대체할 자산 계정), 관리번호, 통관 완료까지의 총 수입비용을 넣어 저장하면 수입관리대장 잔액이 0이 되고 전액이 대체 금액으로 이관된다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 수입 관련 전표의 확인·수정·삭제는 수입비용전표검색에서 한다 [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
