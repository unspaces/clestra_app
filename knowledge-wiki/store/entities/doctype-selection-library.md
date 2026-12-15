---
name: doctype-selection-library
description: Selection Library. 선택 속성 마스터
aliases: ["Selection Library"]
metadata:
  type: doctype
---

## Item Mapping (Korea 하드웨어 검토)
- Selection Library 문서마다 Item Mapping 자식 표에서 하드웨어 스펙 값 → 구매 Item을 확정한다; 2026-09-28 [[artifact-korea-hardware-item-mapping]]이 Korea용 후보 초안을 냈다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- DHS에서 실제로 쓰인 하드웨어 스펙 값은 187종이고, 그중 47종은 이름에 브랜드·모델이 없어(lever Handle, Pull Handle, Standard 등) 자동 후보를 낼 수 없었다 [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 같은 모델이 표기만 다른 값으로 여러 개 있다(예: CMH 701 Lever Handle, GU701, GU-701 HANDLE, GU 701 HANDLE, GU CMH-701 HANDLE, GU-701 Lever, CMH-701 HANDLE …) [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]
- 스펙 값 분류(필드): Auto Drop Seal, Tape & Seal Color, Mortise, Handle, Fixing Screw Cap, Door Closer, Key Cylinder [source: artifact-korea-hardware-item-mapping | as-of: 2026-09-28]

## 변경 이력
- b12e54be: 하드웨어 → 구매 Item 매핑 자식 테이블(`selection_library_item_map`) 추가 — SL 행마다 '어느 회사에서 어느 Item으로 사는가'를 마스터 담당자가 적는다; SL과 Item Price는 이름 체계가 달라 자동 매칭이 안 된다 [source: repo-git-log-part2 | as-of: 2026-09-28]
- b12e54be: Link 하나가 아니라 회사별 자식 테이블인 이유 — 같은 모델이 회사마다 다른 Item이다(예: GU CMH701 → IN-S-HW-003 · KR-SC-101 · TC-S-HW-075) [source: repo-git-log-part2 | as-of: 2026-09-28]
- 0376cf69: DHS에서 실제로 쓰이는 Selection Library 187종에 Korea 하드웨어 Item 자동매핑 후보를 붙였다 — 확정이 아닌 담당자 검토용 초안, 모든 행 Note에 [AUTO]와 점수·근거 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 0376cf69 매칭 방법: 브랜드 목록을 손으로 관리하지 않고 카테고리별 Item 풀의 토큰 빈도로 드문 토큰에 큰 가중치(IDF), 알파/숫자 경계 부분 토큰('ECO510'↔'ECO 510'), 백셋 불일치 감점(BS30≠BS35) [source: repo-git-log-part2 | as-of: 2026-09-28]
