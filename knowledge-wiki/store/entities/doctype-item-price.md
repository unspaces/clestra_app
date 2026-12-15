---
name: doctype-item-price
description: ERPNext Item Price. 품목별 가격목록 단가(price_list_rate); CSO VP 요율·단가의 원천
aliases: ["Item Price", "price_list_rate"]
metadata:
  type: doctype
---

## item_code_display 제거 계획 (2026-08-13)
- Item Price에는 Custom Field `item_code_display`(pure 코드 표시용)가 있었고 `overrides/item_price.py`(hooks.py override)가 있었다; Item 역전 계획([[artifact-item-reversal-plan]])에서 둘 다 제거하기로 했다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 목록 보기 첫 열은 item_code(Link, prefixed Item.name 표시)로 바꾸고 `item_price_list.js` WIDTHS 키도 item_code로 바꾼다; 빠뜨리면 컬럼 폭이 무너져 Item Type이 잘린다(2026-08-04 'Sub Contra'/Rate 소실 회귀) [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- Item Price의 Item Type은 `item_hooks.propagate_item_type_to_item_price`로 Item에서 전파된다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 변경 이력
- 2026-08-13 item_code 역전 때 쓰이지 않던 overrides/item_price.py를 제거했다 [source: repo-git-log-part1 | as-of: 2026-08-13]
- 2026-08-17 CSO 일반 단가는 공장 창고별 가격표(Price List)의 Item Price에서 찾는다: TC → Standard Selling CN(CNY), GUMI → Standard Selling KR(KRW), PUNE → Standard Selling IN(INR), 그 외 KR 기본(이전엔 KR 하드코딩) [source: repo-git-log-part1 | as-of: 2026-08-17]
- 2026-08-25 VP 요율은 Item Price currency='VP' 가격표로도 폴백 조회하며 PUNE 창고용 VP 가격표 매핑이 이때 추가됐다(IN-OPT-137 VP 57) [source: repo-git-log-part1 | as-of: 2026-08-25]
- 2026-07-16 Factory Technical Support Team 역할에 Item Price 참조 doctype 읽기 권한을 주었다(Item/Currency/Supplier/Customer는 Custom DocPerm, Page/Price List/Brand/Batch는 standard) [source: repo-git-log-part1 | as-of: 2026-07-16]
- 225333df: `price_list_rate`를 소수 2자리로 표시하게 했다(patch `set_item_price_rate_precision`) — 저장값은 소수가 있는데 화면에서 반올림돼 보였다(DB 280187.73 → 화면 ₩ 280,188, 118.4 → 118); 서버 `get_field_precision`은 2를 쓰는데 클라이언트 formatters.js는 currency_precision으로 다르게 계산했다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- Item Price의 소수 둘째자리 요율이 [[doctype-sales-order-finished-items]] vp 필드(precision 1)에 저장될 때 반올림되던 결함이 2026-09-17 감사에서 나와 precision 2로 고쳐졌다 [source: repo-git-log-part2 | as-of: 2026-09-17]
