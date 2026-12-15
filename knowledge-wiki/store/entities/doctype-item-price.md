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
- 225333df: `price_list_rate`를 소수 2자리로 표시하게 했다(patch `set_item_price_rate_precision`) — 저장값은 소수가 있는데 화면에서 반올림돼 보였다(DB 280187.73 → 화면 ₩ 280,188, 118.4 → 118); 서버 `get_field_precision`은 2를 쓰는데 클라이언트 formatters.js는 currency_precision으로 다르게 계산했다 [source: repo-git-log-part2 | as-of: 2026-09-17]
- Item Price의 소수 둘째자리 요율이 [[doctype-sales-order-finished-items]] vp 필드(precision 1)에 저장될 때 반올림되던 결함이 2026-09-17 감사에서 나와 precision 2로 고쳐졌다 [source: repo-git-log-part2 | as-of: 2026-09-17]
