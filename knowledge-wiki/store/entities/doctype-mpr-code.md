---
name: doctype-mpr-code
description: MPR Code. 주문 유형·거점·지역으로 된 3자리 MPR 코드 마스터; Project.mpr가 Link로 참조하고 프로젝트 이름(PROJ-{mpr}-…)의 앞부분이 된다
aliases: ["MPR Code", "mpr_code", "MPR Code 마스터"]
metadata:
  type: doctype
---
## DocType 정의 (repo 기준)
- `MPR Code`는 Clestra Manufacturing 모듈(폴더 `clestra_manufacturing`)의 커스텀 DocType이다; 이름 규칙 `field:mpr`(MPR 코드 값이 이름), 번호 체계는 [[code-mpr]] [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Design Manager, Design User, Manufacturing Manager, Manufacturing User, Sales Manager, Sales User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 필드 5개; 필수(*): `order_type`, `country_code`, `local_currency`("Region") [source: repo-doctypes | as-of: 2026-12-14]
- `order_type` 값: Partition - New / Ceiling / After Sales (AS) / Clean Room / Interior / Wall Cladding (WC) / Dealer [source: repo-doctypes | as-of: 2026-12-14]
- `country_code` 값: Gumi / Pune / Taicang / Japan / HongKong / Singapore / France / USA / Germany [source: repo-doctypes | as-of: 2026-12-14]
- `local_currency`("Region") 값: Without Region / Shanghai / Beijing / Other Cities in China / BOYA Project / Guangzhou / Shenzen / Greenfloor Project / Oversea Project [source: repo-doctypes | as-of: 2026-12-14]
- 나머지 필드: mpr(Data "MPR Code"), disabled [source: repo-doctypes | as-of: 2026-12-14]
- 다른 커스텀 DocType(CSO·PBM·DR·One Clestra SO 등 — [[doctype-clestra-sales-order]]·[[doctype-project-billing-master]]·[[doctype-design-request]]·[[doctype-one-clestra-so]])은 MPR을 Link가 아니라 Data 필드(`mpr`, `mpr_code`)로 둔다 [source: repo-doctypes | as-of: 2026-12-14]

## 구조와 코드
- `mpr` = 주문 유형 숫자(order_type) + 국가 글자 + 지역(region) 숫자다. 지역 칸의 필드명은 `local_currency`이고 label이 "Region"이다; Region 값→셋째 자리 숫자 매핑은 `mpr_code.js`에 있다 [source: session-project | as-of: 2026-12-02]
- 코드 위치: `clestra_manufacturing/doctype/mpr_code/mpr_code.json`·`mpr_code.js`(Manufacturing 모듈, Project 세션 영역 밖) [source: session-project | as-of: 2026-12-02]
- 레코드 예: `1V7` = Partition - New / Taicang / Oversea Project, `2V7` = Ceiling / Taicang / Oversea Project [source: session-project | as-of: 2026-12-02]

## 레코드
- "MPR Code" 레코드는 37건이고 `Project.mpr`([[doctype-project]])가 이 DocType으로 가는 Link다 [source: session-project | as-of: 2026-11-27]
- 1V0과 3U0은 등록되어 있지 않아, 이 값을 넣으면 LinkValidationError "Could not find MPR: 3U0"이 난다. SO Scan([[doctype-so-scan]]) 새 Project 생성 때 3U0·1V0인 5개 job은 MPR을 비웠다 [source: session-project | as-of: 2026-11-27]

## 변경 이력 (repo-git-log-part1)
- 2026-09-09 `d482d84f` disabled 체크박스를 추가했다 — Frappe 코어는 disabled Check 필드를 가진 doctype을 링크 검색에서 자동 제외한다(관례 이름) [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-09 `84446a5a` Project 이관에서 나온 잘못된 코드 000/001/110/113의 order_type/country_code/local_currency를 비우고 disabled=1로 감췄다(넷 다 "Partition - New / Gumi / Without Region"으로 뭉뚱그려져 있었다); 지우지 않은 이유: Project 7건이 mpr로 물고 있고(000×3, 001×1, 110×2, 113×1) 이름 PROJ-{mpr}-…에도 박혀 있다 — 코어 _validate_links는 존재만 보고 disabled는 보지 않아 기존 문서 저장은 통과한다 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-09 `3c45daf6` 죽은 중복 doctype 폴더 clestra_app/doctype/mpr_code/(Clestra App 모듈로 선언된 옛 스냅샷)를 지웠다; 라이브는 clestra_manufacturing/doctype/mpr_code/(DocType.module = Clestra Manufacturing) — modules.txt 순서상 Clestra App이 먼저 동기화돼 매 migrate마다 7필드짜리 옛 정의가 DocType을 덮어 disabled 필드를 지웠다가 다시 넣는 상태였다 [source: repo-git-log-part1 | as-of: 2026-09-09]
- 2026-09-09 `f6ee56fb` MPR Code.country_code는 나라가 아니라 공장/거점 라벨(Gumi, Pune, Taicang, Japan, HongKong, Singapore, France, USA)이고, Project.mpr 드롭다운은 사용자 회사의 거점 MPR을 위로 정렬한다(`COUNTRY_TO_MPR_SITE`, mpr_query.py) [source: repo-git-log-part1 | as-of: 2026-09-09]

## FB-00353: Region "Oversea Project" 추가 (2026-12-02)
- [[olivier-fleitz]]가 아부다비 프로젝트 목업(파티션 1, 천장 1)을 [[taicang-factory]]에 발주하려고 셋째 자리 7을 "Oversea project"로 쓰기로 했다며 Region 선택지 추가를 요청했다(FB-00353, 페이지 project-group 목록 — [[doctype-project-group]]) [source: session-project | as-of: 2026-12-02]
- 사용자 "승인합니다" 뒤 Region 선택지에 "Oversea Project"를 넣고 JS 매핑에 `'Oversea Project': '7'`을 더했으며, MPR Code만 reload-doc(삭제 필드 0)하고 재시작은 하지 않았다 [source: session-project | as-of: 2026-12-02]
- `1V7`(Partition - New)·`2V7`(Ceiling) 레코드를 DB에 만들고 티켓을 Resolved로 닫았으며 What's New([[doctype-whats-new]])에 한 줄 올렸다; 변경은 commit 6fd6bcad("feat(mpr-code): Region 에 "Oversea Project"(셋째 자리 7) 추가 — FB-00353") [source: session-project | as-of: 2026-12-02] [source: repo-git-log-part2 | as-of: 2026-12-02]
- 셋째 자리 숫자를 제한하는 다른 코드는 찾지 못했다 [source: session-project | as-of: 2026-12-02]

## 운영: patches.txt (repo-hooks, main 5e52238b)
- patches.txt post_model_sync에 MPR Code 관련 패치 `disable_bogus_mpr_codes`가 등록돼 있다(내용·실행일은 이 자료에는 없음) [source: repo-hooks | as-of: 2026-12-14]
