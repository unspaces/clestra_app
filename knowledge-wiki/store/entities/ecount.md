---
name: ecount
description: 이카운트 ERP. 한국 회계 비교·이관 대상
aliases: ["이카운트", "ECOUNT", "eCount", "이카운트 ERP"]
metadata:
  type: system
---
## Clestra Korea의 회계 프로그램 (Account 세션)
- [[clestra-korea]]가 쓰는 회계관리 애플리케이션이 이카운트 ERP이며, 국가별 회계를 eClestra로 옮기는 계획의 한국 이관 대상이다. [source: session-account | as-of: 2026-12-02]
- 사용자 요청으로 [[accounting-kr]]에 이카운트 방식 화면을 더해, 같은 장부 위에서 더존/이카운트 메뉴 배치·입력 화면을 전환할 수 있게 했다. [source: session-account | as-of: 2026-12-02]
- 참고 자료: 이카운트 초급 교육 교재 PDF와 [[artifact-ecount-accounting-guide]]. [source: session-account | as-of: 2026-12-02]
- 이카운트 구성(교재 기준): 회계 I 기초등록 / Fast Entry(일반전표 1출·2입·3차·4대, 입금보고서, 지출결의서, 잔액조정입력, 가지급금정산서) / 매출매입거래(매출전표 I·매입전표 I) / 고정자산 / 계좌·카드 / 출력물(자금일보, 자금현황표, 매입매출장, 월별손익분석, 거래처관리대장, 채권채무잔액분석표), 회계 II 채권·채무 건별관리·수입비용. [source: session-account | as-of: 2026-12-02]
- 이카운트는 전표를 저장하면 즉시 장부에 반영되며, accounting_kr의 auto_approve 설정이 이를 흉내 낸다(기본 꺼짐). [source: session-account | as-of: 2026-12-02]
