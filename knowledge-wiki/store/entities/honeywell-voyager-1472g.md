---
name: honeywell-voyager-1472g
description: Taicang 포장 현장에서 쓰는 Honeywell Voyager XP 1472g 손 스캐너(scan gun). 팔레트·패키지 QR을 읽는지가 현장 확인 대상
aliases: ["Honeywell 1472g", "Voyager XP 1472g", "1472g", "scan gun", "손 스캐너", "핸드 스캐너"]
metadata:
  type: product
---
## 현장 사용
- [[taicang-factory]] 포장 현장은 Honeywell 1472g 손 스캐너를 휴대폰에 블루투스로 연결해 [[pack-page]]에서 쓴다(HID 키보드 입력, Enter 접미사). [source: session-qr | as-of: 2026-12-10]
- 1472g가 QR을 읽는지는 Honeywell 공식 자료로 확인하지 못했고, 판매처 자료에는 2D 스캐너이며 QR Code·Micro QR을 지원한다고 나온다. [source: session-qr | as-of: 2026-12-10]
- Honeywell 스캐너는 코드 종류별로 켜고 끌 수 있어, 누가 설정을 바꿨다면 QR만 안 읽힐 수 있다. [source: session-qr | as-of: 2026-12-10]
- 다른 기종 Voyager 1400g에는 1D 전용 판이 따로 있으나, 1472g에 그런 판이 있는지는 찾지 못했다. [source: session-qr | as-of: 2026-12-10]
- Honeywell 일본어 제품 페이지에 휴대폰 화면의 코드도 읽는다고 나와 있어, 기본 상태로도 QR이 읽힐 가능성이 높다고 봤다(안 읽힐 때만 설정으로 QR을 켠다). [source: session-qr | as-of: 2026-12-10]

## 설정 방법
- 스캐너의 코드 종류 설정은 폰의 블루투스 설정이 아니라 스캐너 안에 저장되며, 설명서의 설정 바코드를 스캐너로 찍거나 Windows용 EZConfig-Scanning(USB 연결)으로 바꾼다. [source: session-qr | as-of: 2026-12-10]
- QR 켜기 바코드는 전체 사용자 설명서(Voyager 147X Series User Guide, VG147X-UG)의 Symbologies → QR Code 쪽에 있을 것으로 보이나 직접 확인하지 못했다. [source: session-qr | as-of: 2026-12-10]
- "Default"·"Reset" 설정 바코드를 찍으면 블루투스 연결과 Enter 자동 입력 설정까지 사라질 수 있어 피한다. [source: session-qr | as-of: 2026-12-10]
- 현장 확인 방법: 메모장에 커서를 두고 팔레트 QR([[doctype-packing-qr]])을 찍어 `https://eclestra.com/pallet?id=...&pallet=1` 같은 주소가 찍히는지 본다. [source: session-qr | as-of: 2026-12-10]
