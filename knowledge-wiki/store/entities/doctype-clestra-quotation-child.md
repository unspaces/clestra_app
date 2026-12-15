---
name: doctype-clestra-quotation-child
description: Clestra Quotation Child. Quotation Master의 계산 변수 입력 행(품목·VP 사용·값·변수·CH·폭·원가 코드). 견적 단가 계산 엔진의 입력
aliases: ["Clestra Quotation Child"]
metadata:
  type: doctype
---
## DocType 정의
- `Clestra Quotation Child`는 Clestra Selling 모듈(폴더 `clestra_selling`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 플래그: 자식 테이블(istable) [source: repo-doctypes | as-of: 2026-12-14]
## 필드
- 필드 7개 [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-item]]: `item_code` ("Item Code") [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: use_vp:Check, value:Data, variable:Data, ch:Int, width:Int, cost_code:Data [source: repo-doctypes | as-of: 2026-12-14]
## 구조와 쓰임
- 부모 DocType(이 표를 Table로 쓰는 곳): [[doctype-quotation-master]](`aa10_item`) [source: repo-doctypes | as-of: 2026-12-14]
## 변경 이력 (커밋 기록)
- 2026-02-25 `e5850eef` Quotation Pricing(뒤의 [[doctype-quotation-master]]) 가격 계산 개선과 함께 이 자식 표(`clestra_quotation_child.json/py`) 연동이 들어갔다 [source: repo-git-log-part1 | as-of: 2026-02-25]
- 2026-03-09 `46519b2c`·`cb5e6db7` Sales Order·Quotation Pricing 갱신 커밋에서 `clestra_quotation_child.json`이 다시 바뀌었다(파일 목록 기준, 내용은 커밋 기록에 없음) [source: repo-git-log-part1 | as-of: 2026-03-09]
