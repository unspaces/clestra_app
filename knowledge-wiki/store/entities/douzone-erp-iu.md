---
name: douzone-erp-iu
description: 더존 ERP-iU 회계관리. 모회사 KC그린홀딩스의 현행 회계 시스템이자 accounting_kr의 모방·이관 원본(정보 유출 피해로 eClestra 이관 예정)
aliases: ["더존", "더존 ERP-iU", "ERP-iU", "Douzone", "더존 회계관리"]
metadata:
  type: system
---
## 개요
- [[kc-green-holdings]]가 쓰는 회계 시스템이며 제품이 ERP-iU임을 사용자가 확인했다. [source: session-account | as-of: 2026-12-02]
- 더존이 최근 정보 유출 피해를 입어, 모회사는 추가 해킹 피해를 줄이려고 [[eclestra]] 안의 회계관리([[accounting-kr]])로 이관할 예정이다. [source: session-account | as-of: 2026-12-02]
- accounting_kr은 더존 ERP-iU 회계관리 사용매뉴얼(2019년 7월 기준, 493쪽, 메뉴 약 250개)을 참고해 더존 사용자 친화도를 위해 메뉴·용어·단축키를 맞췄다. [source: session-account | as-of: 2026-12-02]
- 이관 가능 여부 판단에는 ERP-iU DB 백업, 안 되면 계정등록·관리항목등록·거래처·전표(한 달 치) 화면의 엑셀 내보내기 표본이 필요하다. [source: session-account | as-of: 2026-12-02]
- 더존 메뉴 10개 묶음(전표관리 ~ 전자신고)을 회계관리 워크스페이스의 3열 상자 메뉴로 옮겼다. [source: session-account | as-of: 2026-12-02]
- 더존의 결의서관리는 그룹웨어 결재와 연결되는 기능이다. [source: session-account | as-of: 2026-12-02]

## 회계 계획 문서에서 본 더존
- 더존 거래처 마스터는 매출처·매입처·금융기관·카드사·개인을 한 마스터에 담는다. [source: artifact-accounting-plan | as-of: 2026-12-02]
- 더존 권한은 회사/회계단위/부서/사원 4단계이며, eClestra에서는 Role과 User Permission으로 구현할 계획이다. [source: artifact-accounting-plan | as-of: 2026-12-02]
- 세무와 은행연동은 더존이 자사 서비스(전자세금계산서 발행 Bill36524, 계좌·카드 조회 CMS)에 연결해 둔 영역이라, 이관 시 외부 연결 수단을 새로 정해야 한다. [source: artifact-accounting-plan | as-of: 2026-12-02]
- 참고한 더존 매뉴얼은 2019년 7월 기준이라 신고 서식과 세율은 현재 법령으로 다시 확인해야 한다. [source: artifact-accounting-plan | as-of: 2026-12-02]
