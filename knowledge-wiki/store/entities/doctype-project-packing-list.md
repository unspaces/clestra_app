---
name: doctype-project-packing-list
description: Project Packing List(PPL). 포장 목록
aliases: ["Project Packing List", "PPL", "Packing List"]
metadata:
  type: doctype
---
## Packing QR와의 관계
- [[session-qr]] 자료에서 포장 명세서 DocType은 "Packing QR"([[doctype-packing-qr]])로 불리며 문서 이름이 `PPL-`로 시작한다(예: PPL-PROJ-1J0-30560-001-001-0106). Project Packing List와 같은 DocType(이름 변경)인지는 이 자료에는 없음. [source: session-qr | as-of: 2026-12-10]
- 2026-07-09 커밋 `1b77bdd0`에서 Project Packing List를 Packing QR로 rename했다(DB rename_doc으로 테이블·자식 parenttype·File 참조 자동 이전, 1/97/3건 검증) — 즉 같은 DocType이며 2026-07-09 이후 사실은 [[doctype-packing-qr]]에 있다 [source: repo-git-log-part1 | as-of: 2026-07-09]
- 이름 변경 이유: 생산팀 = Item QR(아이템 QR 스티커), 생산지원팀 = Packing QR(패킹리스트+팔레트 QR)로 팀별 대칭 명명 [source: repo-git-log-part1 | as-of: 2026-07-09]

## 변경 이력 (Project Packing List 시절, repo-git-log-part1)
- 2026-04-10 Project Packing List UI용 CSS, Packing List Detail/Packing List Item 자식 doctype, QR 코드 생성 유틸 `qr_generator.py`가 추가됐다 [source: repo-git-log-part1 | as-of: 2026-04-10]
- 2026-04-20 PBM 항목을 담는 packing_list_pbm_item 자식 표와 project_packing_list.js 변경이 들어갔다 [source: repo-git-log-part1 | as-of: 2026-04-20]
- 2026-07-09 rename 때 고아 doctype Packing List Pallet / Packing List Item(0행·0참조) 2종을 삭제했다 [source: repo-git-log-part1 | as-of: 2026-07-09]
