---
name: doctype-packing-package
description: Packing Package. Taicang Bottom-up 포장에서 바코드를 찍어 만드는 상자(패키지) 문서. 팔레트에 실리고 패키지 QR 라벨을 가진다
aliases: ["Packing Package", "패키지", "상자", "박스", "包件", "package", "box"]
metadata:
  type: doctype
---
## 역할·구조
- Packing Package는 [[taicang-factory]]의 Bottom-up 포장 방식(포장할 때 바코드를 찍어 상자를 만드는 방식)에서 만드는 상자 문서이며, 자식 표 Packing Package Item([[doctype-packing-package-item]])에 품목과 qty가 들어간다. [source: session-qr | as-of: 2026-12-10]
- 상자는 [[doctype-packing-qr]](Packing QR)의 팔레트에 `package_api.load_onto_pallet(package, pallet_no, packing_qr=None)`로 실린다. [source: session-qr | as-of: 2026-12-10]
- 패키지 QR(상자 라벨) URL은 `{site}/pkg?t={package name}`이다. [source: session-qr | as-of: 2026-12-10]
- Packing QR Quantity check의 "packed" 수량은 취소되지 않은 Packing Package의 Packing Package Item qty 합이다. [source: session-qr | as-of: 2026-12-09]
- 다른 포장 명세서에 속한 상자를 싣으려 하면 "That package belongs to another packing list"로 거절된다. [source: session-qr | as-of: 2026-12-10]
- Packing Package에는 `packing_qr`(소속 포장 명세서)와 `company` 칸이 있고, Taicang 상자의 company는 Taicang이다. [source: session-qr | as-of: 2026-12-10]

## DocType 정의 (repo 기준)
- `Packing Package`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `field:package_token`, title_field `package_label` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Manufacturing Manager, Manufacturing User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 22개; 필수(*): `status`(Open / Closed / Loaded / Cancelled), `company` → [[doctype-company]], `packing_qr` → [[doctype-packing-qr]] [source: repo-doctypes | as-of: 2026-12-14]
- Link → [[doctype-project]]: `project`; [[doctype-user]]: `loaded_by` [source: repo-doctypes | as-of: 2026-12-14]
- Table `items` → [[doctype-packing-package-item]] (자식 표 11개 필드: item_code(필수) → [[doctype-item]], qty(필수), uom → [[doctype-uom]], scanned_code, pbm_name → [[doctype-project-billing-master]], source_row_name, zone, color, size, remark) [source: repo-doctypes | as-of: 2026-12-14]
- 라벨 관리 필드: package_no, pallet_no, loaded_on, line_count, total_qty, photo, qr_image, content_hash, printed_hash, label_version, label_stale("Label Out Of Date"), print_count, last_printed, remarks [source: repo-doctypes | as-of: 2026-12-14]

## 권한
- 12-03 Custom DocPerm 전환 때 기존 권한이 그대로 복사되고 읽기 전용 KC Auditor([[role-kc-auditor]]) 한 줄만 더해졌다. 이후 권한은 Role Permission Manager에서만 바꾼다. [source: session-qr | as-of: 2026-12-03]
- 12-10 커밋 `556ee75e`부터 상자 만들기·복사·이름 바꾸기·품목 추가·수량 변경·팔레트 싣기·삭제는 소속 Packing QR 쓰기 권한이 있어야 하며(`package_api._check_write`), 없으면 "You can view this package but not change it."가 뜬다. CHKK([[clestra-kk]])처럼 받는 쪽은 보기만 한다. [source: session-qr | as-of: 2026-12-10]
- 패키지 QR(`/pkg`)로 여는 Taicang 박스 화면은 로그인이 필요하다. [source: session-qr | as-of: 2026-12-10]

## 변경 이력 (repo-git-log-part2)
- 033e8bf5: Packing Package / Packing Package Item 신규 doctype(Taicang 상향식 포장) [source: repo-git-log-part2 | as-of: 2026-10-19]
- 529880e8: 문서명(`package_token`)은 라벨 QR이 가리키는 값이라 바꾸지 않고 `package_label`만 수정한다; 이름은 content_hash에 들어가므로 인쇄 이력이 있으면 자동으로 stale 표시 [source: repo-git-log-part2 | as-of: 2026-11-09]
- ff437e33: 라벨 인쇄 프린터는 서버가 `Packing Package.company`로 해석한다(Taicang Factory = Agent transport), ZPL 생성·전송은 `zebra_print.print_package_label` [source: repo-git-log-part2 | as-of: 2026-11-09]
- 5182ffa3: Package 라벨의 검정 No 뱃지(y 0.045~0.160)가 "v1 · n items" 버전 줄(y 0.135, x=margin)을 덮던 문제 — 버전 줄을 이름 줄과 같은 x_offset(뱃지 오른쪽 열)으로 옮겼고, `line(full=True)`가 x_offset을 폭 계산에서 빼지 않아 긴 Package 이름이 오른쪽 끝을 넘던 것도 고쳤다(`zebra_print.py`) [source: repo-git-log-part2 | as-of: 2026-11-09]
- 2774cdc3: 인쇄 전 Package 삭제를 /pack([[pack-page]])에서 허용 — 규칙은 on_trash와 같다: 라벨이 인쇄돼 박스에 붙은 뒤에는 지우지 않고 Cancelled로 폐기(404가 된 라벨은 현장이 내용을 확인할 방법을 잃는다); 데스크는 전 역할 delete 권한이 0이었다 [source: repo-git-log-part2 | as-of: 2026-11-10]
- 317f2e3b: 팔레트 적재 화면에서 Package 하차(Remove) — `load_onto_pallet(pallet_no=0)`이 status/loaded_on/loaded_by 원복(출하 취소 통보 시) [source: repo-git-log-part2 | as-of: 2026-11-10]
- b2f7a0b4/37c7ab99: System Manager조차 delete=0이던 권한을 고쳐 System Manager와 Manufacturing Manager(현장 책임자 [[freddy]])에게 삭제 권한 — 라벨 인쇄된 Package는 on_trash가 여전히 막는다 [source: repo-git-log-part2 | as-of: 2026-11-11]
- e83e360c: 바코드 값은 item_code라 길이(size)·색(color)을 구분하지 못한다 — 같은 바코드가 규격이 다른 여러 라인에 걸리면(size/color 조합 둘 이상일 때만) `resolve_scan`이 candidates를 돌려주고 작업자가 /pack 수량창 드롭다운에서 고른다, `add_item`은 source_row_name으로 그 라인 확정 [source: repo-git-log-part2 | as-of: 2026-11-11]
- d103fafc: /pack 박스 복사 — 같은 내용의 包件을 한 번에 여러 개(Freddy, 일본 출하 100+ 박스); 복사는 내용물과 이름만 가져가고 토큰·순번·라벨 인쇄 이력·팔레트 적재는 새로(토큰을 복사하면 같은 라벨이 여러 박스에 붙어 /pkg 스캔이 엉킨다), status는 원본을 따라간다 [source: repo-git-log-part2 | as-of: 2026-11-24]
- 34cfce79: Close/Reopen 버튼 폐지 — 라벨 인쇄가 封包(Closed)을 찍고, 封包된 박스에 더 담으면 `_editable`이 조용히 다시 연다(Freddy 2026-11-25 현장 의견; Closed가 막던 것은 화면 안 스캔·수량수정 두 곳뿐이었다), close_package/reopen_package 삭제 [source: repo-git-log-part2 | as-of: 2026-11-25]
- 4377c4ae: 박스 라벨 — 새 包件은 이름을 묻지 않고 번호(#3)로 바로 만들고(이름은 박스 화면 제목에서 rename_package), 내용물 줄 높이를 줄 수에 맞춰 키움(31→46dot), 영문 줄은 내장 폰트, 박스 안 색상을 모아 COLOR 줄을 푸터 위에; 이름 없는 박스는 큰 제목에 첫 품명 [source: repo-git-log-part2 | as-of: 2026-11-25]
- 46f8a2bd: COLOR 줄이 라벨 한 줄(42자)을 넘으면 색 코드(첫 토큰)로 줄인다(예: 'COLOR: J19-70F, R7099') [source: repo-git-log-part2 | as-of: 2026-11-25]
- bea90867: 라벨 예시 "MP32-TOP FRAME（70T)  LH x2" — `lr_prefix()`로 "RH:"의 콜론 제거; 규격·색이 같고 좌/우만 다른 줄은 그동안 후보로 아예 안 떠서 작업자가 고를 수 없었다 [source: repo-git-log-part2 | as-of: 2026-11-25]
- bea90867: 라벨·선택 목록에 LH/RH 표시 — LH/RH는 빌링 줄 `qty_prefix`에만 있고 Packing Package Item에는 없어, 저장하지 않고 인쇄·조회 시점에 source_row_name으로 읽어 붙인다(스키마 변경 없음); resolve_scan 후보 구분 기준에 qty_prefix 추가 [source: repo-git-log-part2 | as-of: 2026-11-25]

## 사례
- 0106의 Package #60 "C2SG 1083*2294"(11-27 포장, 15개 품목)와 #87 "accy box4"(12-09 포장, 9개 품목)에 TC-SCREW-M4x8 M/C-C2SG 7개와 TC-SCREW-M4x19 Flat Self-Drilling-C2SG 5개가 중복 기록돼, PBM 청구(7·5)보다 포장이 두 배(14·10)로 나왔다. [source: session-qr | as-of: 2026-12-09]
- 12-10 15:28 중복 나사가 상자 #87에서 빠져 #60에만 남았다(세션 보드 111번 Done). [source: session-qr | as-of: 2026-12-10]
