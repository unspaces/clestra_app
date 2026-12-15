---
name: doctype-vp-matrix-import
description: VP Matrix Import. Excel VP 매트릭스로 VP Management 레코드를 일괄 생성·교체하는 가져오기 DocType(2026-07-05 신설) — 공장별 import 기록이자 감사 로그이며, Replace All 삭제 범위 사고(2026-08-19) 이력이 있다
aliases: ["VP Matrix Import", "vp_matrix_import", "VP 매트릭스 가져오기"]
metadata:
  type: doctype
---

## 역할
- 2026-07-05 신설: Excel → [[doctype-vp-management]] 일괄 생성, 매핑 CSV(mapping/)로 값 정규화 [source: repo-git-log-part1 | as-of: 2026-07-05]

## DocType 정의 (repo 기준)
- `VP Matrix Import`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다; 플래그 track_changes, 이름 규칙 `naming_series:` [source: repo-doctypes | as-of: 2026-12-14]
- naming series 선택지: `VP-IMP-TC-.YYYY.-.###` / `VP-IMP-GUMI-.YYYY.-.###` / `VP-IMP-PUNE-.YYYY.-.###` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Manufacturing Manager, System Manager, VP Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 15개; 필수(*): naming_series, factory(Gumi / Taicang / Pune), start_date, company → [[doctype-company]], import_mode(Update Existing (Replace) / Insert New Only / Replace All), excel_file(Attach .xlsx) [source: repo-doctypes | as-of: 2026-12-14]
- 상태·기록 필드: outdated, imported_on, product_types, status(Pending / Processing / Completed / Failed), log, error_log, import_log_html, log_json, amended_from [source: repo-doctypes | as-of: 2026-12-14]

## README 기준 구조 (vp_matrix_import/README.md, 작성 2026-06-16, 최종 커밋 2026-07-05)
- 사용자가 VP 매트릭스 엑셀을 올리면 item_code를 정규화하고 Product No별로 묶어 그룹마다 [[doctype-vp-management]] 1개를 만든다. 한 번의 import 기록이자 감사 로그 역할이며 모듈은 Clestra Manufacturing, README 시점 naming은 `VP-IMP-.YYYY.-.###`였다(2026-07-13 공장별 series로 바뀜, 아래 변경 이력). [source: repo-docs | as-of: 2026-07-05]
- 입력 필드: factory(Select Gumi/Taicang/Pune, Company로 자동: [[clestra-korea]]→Gumi, [[clestra-india]]→Pune, Taicang Factory→Taicang), start_date(오늘), company(사용자 기본 회사), excel_file(.xlsx), status(Pending/Processing/Completed/Failed), log(생성 문서 목록·skip 사유), error_log(실패 traceback). 기본값은 JS `set_defaults()`와 서버 `get_default_factory(company)`가 채운다. [source: repo-docs | as-of: 2026-07-05]
- 전처리 4단계: ① `_`→`-` ② `mp-` 시작이면 mp mapping CSV 1열→2열 치환(대문자 키) ③ `at-` 시작이면 at mapping CSV로 같은 방식 ④ 결과가 Item.name에 없으면 `{Company.abbr}-{code}`(예: KR-MP-...)를 시도. mapping CSV는 BOM 포함 utf-8-sig이고, 새 버전 파일이 오면 컨트롤러 상수 `MAPPING_FILES`의 경로만 바꾼다. [source: repo-docs | as-of: 2026-07-05]
- 엑셀 컬럼 매핑(헤더는 밑줄·공백 양쪽 허용): Product No→VP Management.product_name(Item 매칭 후), Height/Width From·To→VP Table([[doctype-vp-table]]) 범위, Panel_Type·Unit·Include_LM_Flag→Select, VP→Int, Activation_Column→dimension_rule(HEIGHT/WIDTH/ALL/NONE); Product_Description·Remarks는 무시. factory·start_date·company는 Import 문서 값을 VP Management에 넣는다. [source: repo-docs | as-of: 2026-07-05]
- 처리 흐름: [Process & Import] 버튼 → whitelisted `process_import(name)`이 status Processing → mapping CSV 로드 → openpyxl로 첫 시트 읽기 → Product No별 그룹 → Item 매칭 실패는 skip(로그에 사유) → VP Management 생성·vp_table 행 추가·insert(권한 무시) → 요약 로그 → Completed 또는 Failed+error_log(`frappe.log_error`). [source: repo-docs | as-of: 2026-07-05]
- 권한은 System Manager 전부, Manufacturing User 읽기·쓰기·생성(삭제 없음)이었다(README 2026-07-05 기준; ~2026-12-14 이전 어느 시점까지 — 2026-12-14 repo JSON 역할은 Manufacturing Manager·System Manager·VP Manager이고 바뀐 날짜는 자료에 없음). [source: repo-docs | as-of: 2026-07-05]
- 알려진 한계(README 시점): Item 마스터가 없으면 skip되고 자동 생성 옵션이 없음; pandas 없이 openpyxl만 써 .xls는 미지원; 9,000행 이상도 enqueue 없이 동기 처리라 큰 파일은 timeout 위험(enqueue 도입 권장); mapping CSV 경로가 코드에 하드코딩(필드 분리 권장). [source: repo-docs | as-of: 2026-07-05]

## 변경 이력
- 2026-07-13 `e4963386` Download Template 버튼: 지정 헤더로 된 빈 xlsx를 내려받는다(controller download_template) [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-13 Import Mode 3종(필수): "Update Existing (Replace)" / "Insert New Only" / "Replace All" — 이전의 무조건 삭제+재생성 대신 사용자가 삭제 범위를 미리 정한다 [source: repo-git-log-part1 | as-of: 2026-07-13]
- 2026-07-13 공장(factory)별 naming series: `VP-IMP-TC` / `VP-IMP-GUMI` / `VP-IMP-PUNE`(JS가 factory에 따라 자동 설정) — [[taicang-factory]], [[gumi-factory]], [[pune-factory]] [source: repo-git-log-part1 | as-of: 2026-07-13]
- 사고(2026-08-19): Replace All purge가 (company, factory, start_date)만으로 전삭제해, Wall Cladding(019) 임포트가 2분 전 올린 Operable Wall(020) 84건을 지웠다 — "KR-OPW-KR-AL-STD-TELE 미존재" 문의의 원인 [source: repo-git-log-part1 | as-of: 2026-08-23]
- 2026-08-23 `441ac08a` Replace All purge 대상을 이번 파일의 product_type 집합에 속하는 문서(+product_name 없는 고아)로 한정했고, 020 재실행으로 OPW 84건을 복원했다(타 제품군 무손실 검증) [source: repo-git-log-part1 | as-of: 2026-08-23]
- 2026-09-02 Desk에서 company 표준 필터와 imported_on 리스트 표시를 켰다(2026-09-15 `8c43f763`이 Desk 자동 내보내기 JSON으로 기록) [source: repo-git-log-part1 | as-of: 2026-09-15]
- 2026-09-15 VP Management 품목 필드가 product_name → item_name → item_code로 바뀌면서 임포트/purge 코드와 설명 문구의 필드명도 item_code로 갱신됐다(`ca82d94f`, `03783c6d`, `c0787648`) — 위 README의 "Product No→VP Management.product_name"은 ~2026-09-15까지의 필드명 [source: repo-git-log-part1 | as-of: 2026-09-15]
