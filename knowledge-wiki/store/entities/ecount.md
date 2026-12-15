---
name: ecount
description: 이카운트 ERP. Clestra Korea가 쓰는 회계 프로그램으로, accounting_kr의 이카운트 방식 화면 원본이자 eClestra 이관 대상
aliases: ["이카운트", "ECOUNT", "eCount", "이카운트 ERP", "이카운트 방식"]
metadata:
  type: system
---
## Clestra Korea의 회계 프로그램 (Account 세션)
- [[clestra-korea]]가 쓰는 회계관리 애플리케이션이 이카운트 ERP이며, 국가별 회계를 [[eclestra]]로 옮기는 계획의 한국 이관 대상이다([[session-account]]). [source: session-account | as-of: 2026-12-02]
- 사용자 요청으로 [[accounting-kr]]에 이카운트 방식 화면을 더해, 같은 장부 위에서 더존/이카운트 메뉴 배치·입력 화면을 전환할 수 있게 했다. [source: session-account | as-of: 2026-12-02]
- 참고 자료: 이카운트 초급 교육 교재 PDF와 [[artifact-ecount-accounting-guide]]. [source: session-account | as-of: 2026-12-02]
- 이카운트 구성(교재 기준): 회계 I 기초등록 / Fast Entry(일반전표 1출·2입·3차·4대, 입금보고서, 지출결의서, 잔액조정입력, 가지급금정산서) / 매출매입거래(매출전표 I·매입전표 I) / 고정자산 / 계좌·카드 / 출력물(자금일보, 자금현황표, 매입매출장, 월별손익분석, 거래처관리대장, 채권채무잔액분석표), 회계 II 채권·채무 건별관리·수입비용. [source: session-account | as-of: 2026-12-02]
- 이카운트는 전표를 저장하면 즉시 장부에 반영되며, accounting_kr의 auto_approve 설정이 이를 흉내 낸다(기본 꺼짐). [source: session-account | as-of: 2026-12-02]

## 이카운트 회계 기능 요약 (상황별 회계관리 설명서)
- 메뉴는 회계 I(기초등록, Fast Entry, 매출매입거래, 계좌/카드, 고정자산, 출력물 등), 회계 II(채권·채무 건별관리, 수입비용), 재고 I(구매관리, 영업관리, 생산/외주)로 나뉜다; 자세한 경로는 [[artifact-ecount-accounting-guide]]. [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 재고 I에서 입력한 구매·판매·외주비 내역은 회계반영(일괄회계반영 또는 + 탭)을 해야 매입매출장·손익계산서에 나타난다. [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 기본은 거래처별 채권·채무를 총액으로 관리하고, 건별 수금 관리는 채권번호(채무번호) 기능을 켜야 한다. [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
- 카드매출은 부가세 유형 카드매출·입금계좌 카드사로 입력해 미수금을 카드사로 잡고, 월 마감 때 남은 미수금을 지급수수료로 정리한다. [source: artifact-ecount-accounting-guide | as-of: 2026-12-02]
