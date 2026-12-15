---
name: doctype-label-print-settings
description: Label Print Settings. Zebra 라벨 규격·릴레이·프린터·dpi·폰트를 UI에서 바꾸는 단일(Single) DocType(2026-07-09 신설); 라벨을 바꿀 때 SSH 없이 설정하려고 만들었다
aliases: ["Label Print Settings", "label_print_settings", "라벨 인쇄 설정"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `Label Print Settings`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 Single(issingle) 커스텀 DocType이고 권한 역할은 Manufacturing User, System Manager다 [source: repo-doctypes | as-of: 2026-12-14]
- 필드 8개: item_label_width_mm, item_label_height_mm, label_note(HTML), zebra_enabled("Zebra Printing Enabled"), zebra_relay_url, zebra_printer_ip, zebra_printer_dpi(203 / 300), zebra_font [source: repo-doctypes | as-of: 2026-12-14]

## 역할과 동작
- 값이 없으면 zebra_print는 site_config 값으로 폴백한다 [source: repo-git-log-part1 | as-of: 2026-07-09]
- zebra_print는 크기 비례 ZPL 레이아웃을 쓰며 90x60@203dpi에서 검증한 값을 재현한다; PC(브라우저) 인쇄도 같은 규격을 쓴다(기존 40x40 하드코딩 제거) [source: repo-git-log-part1 | as-of: 2026-07-09]
- 사용처: [[doctype-item-qr]] 라벨 인쇄와 [[packing-and-qr-labels]] 흐름; 이후 회사별 프린터 등록은 [[doctype-label-printer]]가 다룬다 [source: repo-git-log-part1 | as-of: 2026-07-10]

## 변경 이력
- 2026-07-09 커밋 `803b3681`로 신설된 단일 DocType이다: 라벨 규격(기본 90x60mm), relay_url, printer_ip, dpi를 UI에서 바꿔 라벨 교체 때 SSH가 필요 없게 했다 [source: repo-git-log-part1 | as-of: 2026-07-09]
- 2026-07-10 Printer Font 필드를 추가했다(ZT230에 올린 NanumGothic, E:NANUM.TTF) [source: repo-git-log-part1 | as-of: 2026-07-10]
