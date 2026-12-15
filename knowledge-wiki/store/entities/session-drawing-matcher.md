---
name: session-drawing-matcher
description: Claude Code 작업 세션 "Drawing Matcher". CAD 조립 도면에서 부품을 벡터 기반으로 찾아 하이라이트하는 기능을 설계하고 2026-11-19 MVP를 별도 브랜치에 푸시한 기록
aliases: ["Drawing Matcher 세션", "Drawing Matcher", "도면 매칭", "claude/vector-images-drawing-matcher-rfr8h"]
metadata:
  type: workstream
---
## 범위·기간
- Drawing Matcher 세션은 CAD 완제품(조립) 도면 안에서 특정 부품(예: 어떤 Item의 도면)을 자동으로 찾아 하이라이트하는 "Drawing Matcher" 기능을 [[eclestra]] 코드베이스에 새로 만드는 작업이다 [source: session-drawing-matcher | as-of: 2026-04-16]
- 이 자료가 다루는 기간: 2026-04-16 23:37 ~ 2026-11-19 06:07 UTC(두 단위만 있음) [source: session-drawing-matcher | as-of: 2026-11-19]
- 대상 브랜치는 `claude/vector-images-drawing-matcher-rfr8h`이며 시작 시점에는 구현이 전혀 없는 신규 기능이었다 [source: session-drawing-matcher | as-of: 2026-04-16]
- 관련 영역: [[drawing-automation]], 도면 변환 [[libredwg]] [source: session-drawing-matcher | as-of: 2026-04-16]
## 사용자 확인 요구사항 (2026-04-16)
- 도면 종류: CAD·기술 도면(DWG, DXF, PDF, SVG); 주 입력은 CAD 내보내기(DWG/DXF/PDF) [source: session-drawing-matcher | as-of: 2026-04-16]
- 사용 시나리오: 부품 템플릿(특정 Item의 도면)과 조립 도면을 주면, 조립 도면 안에서 그 부품이 나타나는 곳을 찾아 시각적으로 하이라이트한다 [source: session-drawing-matcher | as-of: 2026-04-16]
- 이 시나리오에서는 벡터 접근이 라스터보다 압도적으로 유리하다고 판단해 벡터 기반으로 설계했다 [source: session-drawing-matcher | as-of: 2026-04-16]
## 설계 요청 내용 (Plan 에이전트)
- 당시 코드베이스 상태: 앱 구성 `apps/clestra_app/`, `apps/erpnext/`, `apps/frappe/`, `apps/print_designer/`; Item에 `image` 필드와 자식 표 `Item Image`(`clestra_app/doctype/item_image/item_image.json`)가 있으나 라스터 첨부로만 취급; 이미지 처리·CAD 라이브러리는 설치되어 있지 않았다 [source: session-drawing-matcher | as-of: 2026-04-16]
- 루트 package.json에는 puppeteer, frappe-gantt가, print_designer에는 html2canvas + interactjs가 있었다 [source: session-drawing-matcher | as-of: 2026-04-16]
- 검토한 파서 후보: DXF `ezdxf`, PDF `PyMuPDF`(fitz)/`pdfplumber`, SVG `svgpathtools`/`svgelements`; DWG는 순수 Python 파서가 없어 `libredwg` 또는 ODA/LibreCAD 변환이 필요 [source: session-drawing-matcher | as-of: 2026-04-16]
- 검토한 매칭 알고리즘 후보: geometric hashing, shape context, Hu moments / Fourier descriptors, `shapely` 기반 affine 불변 경로 매칭, RANSAC 변환 추정; 내부 공통 표현은 SVG 또는 정규화된 polyline/path 목록 [source: session-drawing-matcher | as-of: 2026-04-16]
- 제약: 과설계 금지(MVP 우선), DWG는 v1에서 DXF/PDF로 먼저 변환하는 것이 정직한 권고일 수 있음, Frappe whitelist 패턴과 File doctype 사용; 매처 모듈 경로 제안 `apps/clestra_app/clestra_app/clestra_app/drawing_matcher/` [source: session-drawing-matcher | as-of: 2026-04-16]
- 검증 계획 요청: DXF → SVG 파서 단위 테스트, 부품 3개가 든 DXF로 매칭·하이라이트 좌표 통합 테스트, bench start 후 수동 확인 [source: session-drawing-matcher | as-of: 2026-04-16]
- DocType 설계 검토 선택지: 새 `Drawing` doctype, `Part Template` doctype, 또는 Item에 `drawing_svg` 필드 추가; 매칭 결과는 조립 도면 레코드의 자식 표(좌표·변환)로 둘지; 하이라이트는 SVG 오버레이(매칭 경로 색 변경)로 폼·별도 페이지·보고서 중 어디서 볼지 [source: session-drawing-matcher | as-of: 2026-04-16]
- 요청한 산출물: 400–700단어 설계 문서(코드 없음), 파일 경로·라이브러리 버전·알고리즘 선택 근거·MVP/이후 범위 구분, `requirements.txt` 추가 의존성과 DWG용 시스템 패키지(`libredwg`) 목록 [source: session-drawing-matcher | as-of: 2026-04-16]
## 결과·상태 (2026-11-19)
- 2026-11-19 커밋 `7f91201 feat: Drawing Matcher 벡터 기반 부품 매칭 MVP 추가`를 `claude/vector-images-drawing-matcher-rfr8h` 원격 브랜치에 푸시했다(34개 파일 신규/수정) [source: session-drawing-matcher | as-of: 2026-11-19]

## 미결
- 2026-11-19 시점 PR은 만들지 않았다(사용자가 요청하면 만들기로 함) [source: session-drawing-matcher | as-of: 2026-11-19]
