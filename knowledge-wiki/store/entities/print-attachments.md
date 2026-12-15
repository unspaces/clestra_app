---
name: print-attachments
description: CSO·PBM 인쇄 시 첨부 PDF/이미지를 페이지 이미지로 변환해 인쇄 HTML에 넣는 모듈(print_attachments.py)
aliases: ["print_attachments", "print_attachments.py", "인쇄 첨부", "첨부 인쇄"]
metadata:
  type: module
---

## 변경 이력
- 2026-08-10 CSO 인쇄 ITEMS 섹션의 합산(zone 행 consolidation) 기준을 넓혔고, 2026-08-11 합산 시 부모 행을 인식하게 했다(print_attachments.py, test_consolidate_zone_rows.py) [source: repo-git-log-part1 | as-of: 2026-08-11]
- 첨부 PDF는 pdftoppm으로 페이지마다 PNG 렌더 후 base64로 인쇄 HTML 안에 통째로 넣는다 [source: repo-git-log-part2 | as-of: 2026-09-18]
- c5b48c1f: 첨부 PDF 페이지 이미지를 팔레트 256색 PNG로 담아 인쇄 HTML을 절반으로 줄였다 — 4.6MB 도면 PDF가 붙은 62005의 인쇄 HTML이 5.8MB(95%가 이미지), 서버 렌더 10.6초로 "인쇄가 안 뜬다"로 보였다 [source: repo-git-log-part2 | as-of: 2026-09-18]
- ad0c4268: 첨부 변환 결과를 redis에 캐시한다 — 키는 `File.content_hash`(첨부를 바꾸면 자동으로 다른 키, 무효화 코드 불필요), TTL 7일 + allkeys-lru; `_attachment_to_images` 한 곳을 감싸 CSO 인쇄와 PBM door_cover가 함께 빨라졌다 [source: repo-git-log-part2 | as-of: 2026-09-18]
- ad0c4268: 코어 스켈레톤(회색 A4)이 11초간 정지해 멈춘 것처럼 보이던 문제에 진짜 진행률 표시("Preparing print" 모달)를 붙였다 [source: repo-git-log-part2 | as-of: 2026-09-18]
- 384567be: 진행률은 HTTP 요청 처리 중(`frappe.local.request` 있음)일 때만 만든다 — bench 스크립트·백그라운드 잡의 세션 사용자는 대개 Administrator이고 이 사이트의 Administrator는 여러 사람이 동시에 써서, 실행하지 않은 사람들 화면에 모달이 떴다 [source: repo-git-log-part2 | as-of: 2026-09-21]
- f589f91f: A4보다 큰 첨부 PDF 쪽은 A4에 맞춘 해상도로 렌더한다 — pdfinfo로 쪽 크기를 읽어 DPI를 낮춤(A3는 약 106 DPI = 1240×1754 px, A4 150 DPI와 같은 화소), A4 이하 쪽은 150 DPI 그대로, 크기를 못 읽으면 150; 첨부 이미지는 max-height 165mm 칸에 들어간다; 캐시 버전 v2 [source: repo-git-log-part2 | as-of: 2026-09-29]

## hooks.py Jinja 등록 (2026-12-14 main 5e52238b 기준)
- `jinja.methods`에 `utils.print_attachments`의 함수 5개가 등록돼 인쇄 포맷에서 부를 수 있다 [source: repo-hooks | as-of: 2026-12-14]
- `get_attachment_pages(doc)`: 첨부 파일을 이미지 페이지로 바꿔 인쇄 포맷에 넣는다 [source: repo-hooks | as-of: 2026-12-14]
- `consolidate_zone_rows`: ITEMS 섹션에서 zone별로 같은 (item_code, height, width) 행을 합친다(qty 합산) [source: repo-hooks | as-of: 2026-12-14]
- `get_cover_attachments`: Cover 페이지 ATTACHMENT 박스에 파일명과 Description 목록을 낸다 [source: repo-hooks | as-of: 2026-12-14]
- `get_print_image`: 단일 이미지 첨부를 data URI로 바꾼다([[doctype-project-billing-master]] door_cover 이미지 인쇄용) [source: repo-hooks | as-of: 2026-12-14]
- `parse_zone_qty`: PBM Panel 섹션 zone별 표에서 zone_qty JSON을 파싱한다 [source: repo-hooks | as-of: 2026-12-14]
- 같은 jinja 목록에 `drawing_annotation.render_annotated_drawing`, `barcode_print.item_barcode_svg`·`item_barcode_value`, `item_image_variant.pick_image`도 등록돼 있다 [source: repo-hooks | as-of: 2026-12-14]

## hooks.py가 비었을 때의 장애 (PBM 세션)
- 2026-12-03 eClestra Main이 hooks.py를 약 30초간 비웠을 때 14:39~14:40 KST 사이 [[doctype-billing-master-preview]] 메일 11통이 PDF 렌더에 실패했다(`get_print_image` undefined) — Jinja 메서드가 hooks.py 등록에 의존하기 때문이다; 재시도 횟수를 1번 쓰고 hooks.py 복구 뒤 다음 발송에서 다시 시도됐다 [source: session-pbm | as-of: 2026-12-03]
