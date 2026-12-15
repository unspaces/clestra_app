---
name: doctype-detail-drawing
description: Detail Drawing. 표준 상세도(약 3,000→5,000장 PDF)를 스펙으로 걸러 Sales가 찾게 하려는 eClestra 문서 유형; SharePoint 리스트 대안으로 설계됐고 운영에는 반영되지 않았다(진행 여부 결정 대기)
aliases: ["Detail Drawing", "상세도 목록", "detail drawing list", "Drawing list", "상세도면 검색 목록", "Detail Drawing doctype"]
metadata:
  type: doctype
---
## 배경
- 설계 쪽 동료가 기존에 만든 약 3,000장(향후 5,000장 이상) 상세도의 검색 가능한 목록을 Sales와 공유하려 했고, SharePoint 리스트에 PDF를 하나씩 첨부하는 수작업은 수백 장에 맞지 않는다고 했다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- ChatGPT가 제안한 SharePoint 방식(PnP.PowerShell 임포터, DETAIL CODE로 매칭해 Attachments에 PDF 첨부)은 IT 관리자가 승인한 Microsoft Entra 앱 ID가 필요했다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 기존 예시 리스트는 "Mplus/Alto Swing Single Doors List"(FSDU 계열)이며 파일럿 패키지에는 PDF 12장, 그중 006·012는 기술 검토 대상이었다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 대안으로 [[eclestra]] 안에 Detail Drawing DocType을 두는 방식이 추천됐다: IT 승인 불필요, 기존 마스터(Door Type, [[doctype-panel-type]], [[doctype-product-thickness]], [[doctype-product-color]], Hardware Options, [[doctype-product-name]])로 스펙 값 통일, 기존 역할 권한 재사용, 견적·[[doctype-design-request]](Drawing Type = Detail)에서 링크 가능 [source: session-drawing-list-automation | as-of: 2026-11-11]

## 설계(브랜치 구현, 2026-11-11)
- DETAIL CODE가 고유 키이고, 상태(Draft/Review/Approved 제안 → 구현은 CHECK 값 Pending/Review/Done 색 표시), 리비전, PDF 첨부 칸을 둔다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 리스트 상단 필터: Door Type/Frame/Leaf, Hinge, Lock Set, Door Closer, Cylinder, Hardware, Installation, Ceiling, KLPKLS; "Mplus"는 Product Series, "Pair door"는 Door Configuration 칸에 넣는다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 임의로 정한 부분: Column12(RH/LH 값)는 "Handing"으로 이름 붙이고, 빈 Column13·16·17은 넣지 않았으며, 뜻을 모르는 KLPKLS는 이름 그대로 두었다(확인 요청) [source: session-drawing-list-automation | as-of: 2026-11-11]
- **Bulk Upload PDFs** 버튼: PDF 여러 개를 선택하거나 끌어다 놓으면 파일명이 DETAIL CODE와 같을 때(대소문자 무시) 해당 도면에 자동 첨부된다(예: `+D-FPDU-C26-FGD54N-001.pdf`) [source: session-drawing-list-automation | as-of: 2026-11-11]
- 같은 코드로 새 PDF를 올리면 버전이 +1 되고 이전 파일은 첨부 이력으로 남으며, 똑같은 파일 재업로드는 건너뛰고, 끝나면 신규/교체/코드 없음 결과 표가 나오며 코드 없을 때 새 도면 생성은 옵션이다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 기존 엑셀·SharePoint 스펙 데이터는 CSV로 저장해 Frappe 기본 Data Import로 들여온다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 권한: Design 역할은 편집, Sales 역할은 조회·필터·엑셀 내보내기만 하며, 리스트 각 줄의 **PDF** 버튼으로 도면을 바로 연다; PDF는 비공개 파일로 로그인 사용자만 본다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 파일명으로 Item 이미지를 자동 연결하는 기존 패치 `set_item_image_from_tc_files`와 같은 원리다([[doctype-item]]) [source: session-drawing-list-automation | as-of: 2026-11-11]
- Detail Code 형식은 `+D-FPDU-C26-FGD54N-…`이고, 구미([[gumi-factory]]) Item 프레임 DXF 파일 이름(`MP-FPDU-C26`, `MP-FSDU-C32`…)과 같은 체계다. [source: session-drawings-management | as-of: 2026-12-07]

## 상태와 적용 전 확인
- CONFLICT: 2026-11-11 브랜치 `claude/bold-lamport-linfxg`에 푸시했으나 실제 사이트에서 돌려보지 않았고, Frappe가 없는 환경이라 문법 검사만 통과하고 자동 테스트는 실행하지 못했다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 반영하려면 `bench migrate`가 필요하고, Frappe 기본 업로드 한도는 파일당 10MB라 더 큰 도면이 있으면 사이트 설정 `max_file_size`를 늘려야 한다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- PDF 약 5,000개(장당 약 1MB)면 약 5GB라 서버 디스크와 백업 공간 확인이 필요하다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 레코드 수는 5,000건 이상이어도 성능 문제가 없다고 보았고, PDF 첫 페이지 썸네일 자동 생성은 선택 사항으로 제안됐다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 테스트 사이트에서 PDF 12장으로 먼저 시험하기를 권했다 [source: session-drawing-list-automation | as-of: 2026-11-11]

## Drawings management 세션의 검토와 상태
- 2026-11-12 [[session-drawings-management]]에서 [[vladimir-popovic]]가 요청한 SharePoint 목록(PDF 3,000–5,000개, 자동 업로드) 대신 eClestra 신규 doctype으로 하는 설계 검토(한국어)와 회신 영문 이메일 초안을 만들었다. 이유는 SharePoint가 매우 느리고 데이터 연결이 까다롭다는 사용자 판단이다. [source: session-drawings-management | as-of: 2026-11-12]
- CONFLICT: Session Board topic 33([[doctype-session-topic]]) "상세도면 검색 목록(Detail Drawing doctype) — Vladimir 요청"은 설계는 준비됐지만 구현되지 않은 채 Waiting on Seyong([[seyong]])이다(진행 여부 미결정, Vladimir의 엑셀 목록·PDF 샘플 수신 여부 미확인); 이 자료는 2026-11-11 브랜치 구현을 언급하지 않는다. [source: session-drawings-management | as-of: 2026-12-14]
- 목록을 만들게 되면 Door Frame 필드를 [[doctype-item]]에 Link로 걸어 상세도면에서 프레임 DXF로 바로 가게 하자는 안이 있다. [source: session-drawings-management | as-of: 2026-12-07]
