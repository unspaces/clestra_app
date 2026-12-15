---
name: kc-green-holdings
description: 모회사 KC그린홀딩스. 더존 iU 회계를 eClestra 안의 회계관리(accounting_kr)로 옮기는 1차 적용 대상이며 감사인 역할(KC Auditor)이 따로 있다
aliases: ["KC그린홀딩스", "KC Green Holdings", "KC", "KC green holding", "모회사"]
metadata:
  type: company
---
## 회계 시스템 이관 (Account 세션)
- Clestra의 모회사이며 회계 시스템으로 [[douzone-erp-iu]]를 쓴다. [source: session-account | as-of: 2026-12-02]
- 더존의 정보 유출 피해 이후 추가 해킹 위험을 줄이려고 [[eclestra]] 안에 더존을 모방한 회계관리([[accounting-kr]])를 만들어 데이터를 이관하기로 했다. [source: session-account | as-of: 2026-12-02]
- 회계관리 1차 적용 대상으로 결정되었다("KC그린홀딩스 먼저"). [source: session-account | as-of: 2026-12-02]
- 이관 범위(회계단위·사업장 수, 사용자 수, 옮길 기수)는 회계 시스템 개발 후 정하기로 했고, 다른 계열사는 포함하지 않는다. [source: session-account | as-of: 2026-12-02]
- 모회사 장부를 별도 사이트(kc.eclestra.com)에 두기로 했다가 같은 날 eClestra 사이트에 함께 두는 것으로 바꿨다; 실제 이관 때는 서버부터 새로 구축한다. [source: session-account | as-of: 2026-12-02]
- KC그린홀딩스 Company 레코드는 2026-12-02 기준 만들지 않았다(ERPNext([[frappe-erpnext]])가 기본 계정·코스트센터를 자동 생성하므로 더존 자료를 넣어 볼 시점에 생성). [source: session-account | as-of: 2026-12-02]

## 회계 계획서 속 위치 (artifact-accounting-plan)
- 9단계 회계관리 구축 계획서 [[artifact-accounting-plan]]의 1차 적용 대상이며, 독자에 KC그린홀딩스 회계 담당자·세무 대리인이 포함된다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 계획서는 KC그린홀딩스를 새 Company로 만들어 권한을 분리하고, 그 프로젝트가 Clestra 프로젝트와 섞이지 않게 Company로 구분한다고 적는다 [source: artifact-accounting-plan | as-of: 2026-12-02]
- 각 단계 마지막에 KC그린홀딩스 회계 담당자가 화면을 써 보고 의견을 낸다; 부동산 임대·재활용폐자원 같은 특수 서식은 KC그린홀딩스가 실제로 제출하는 서식만 구현한다 [source: artifact-accounting-plan | as-of: 2026-12-02]

## 감사인 계정
- 2026-12-03 [[clea]] 계정에 업무 역할을 모두 주면서 감사인 역할 [[role-kc-auditor]]만은 뺐다 [source: session-eclestra-main | as-of: 2026-12-03]
