---
name: code-job-id
description: Job ID 번호 체계(국가 prefix 포함)
aliases: ["Job ID", "잡 아이디"]
metadata:
  type: code_scheme
---
## 형식과 사용 예
- job ID는 5자리 숫자다(예: 01693, 02337, 01745, 02152, 10839, 20596, 30557, 30560) [source: session-project | as-of: 2026-11-27]
- job_id는 [[doctype-project-group]]에 있고 [[doctype-project]]는 `fetch_from project_group_id.job_id`로 가져온다 [source: session-project | as-of: 2026-11-27]
- job ID가 아직 없는 그룹은 이름 끝을 `-X`로 둔다(예: `KR-TOSS BANK-X`) [source: session-project | as-of: 2026-11-27]

## 설계 도면과 Job ID
- 2011–2026 설계 DWG 도곽(CLESTRA FORM 등)에는 Job ID가 없다. 도곽 현장명이 있는 파일은 58%, 그중 eClestra Project 이름과 맞는 것은 34%다([[design-drawing-standard]]). [source: session-drawings-management | as-of: 2026-12-14]
- 도면을 프로젝트에 확실히 연결하려면 `CLESTRA FORM` 도곽에 Job ID 속성을 추가하자는 제안이 나왔고 디자인팀 결정을 기다린다. [source: session-drawings-management | as-of: 2026-12-14]

## 국가(Division) 첫 자리 매핑과 채번 (Wiki 세션)
- Job ID = 5자리 `[국가 자리][4자리 순번]`; `next_job_id(country)` = Project Group과 Project 전체에서 `^{d}[0-9]{4}$`에 맞는 기존 최댓값 + 1이다. [source: session-wiki-old | as-of: 2026-11-26]
- 그래서 새 eClestra Job ID는 DB에 이미 있는 [[one-clestra]] 레거시 번호를 항상 건너뛰며, 매핑 변경 뒤 China 신규분은 레거시 1xxxx 다음 번호(17787)부터 이어진다. [source: session-wiki-old | as-of: 2026-11-26]
- 코드 정본 `COUNTRY_CODE`(codification.py) = {"Korea":"0","China":"1","Hong Kong":"2","Japan":"3","India":"5","Singapore":"6","France":"7","USA":"8"}; Job ID 생성에만 쓰인다. [source: session-wiki-old | as-of: 2026-11-26]
- 옛 매핑은 1=Japan, 4=China, 6=India였다(~2026-11-26까지, project-codification 위키 표 기준). [source: session-wiki-old | as-of: 2026-11-26]
- Serial No 첫 자리는 별개인 `COMPANY_SERIAL_PREFIX`에서 오며 바뀌지 않았으므로, 이제 Job ID 첫 자리 ≠ Serial No 첫 자리다. [source: session-wiki-old | as-of: 2026-11-26]
- `COMPANY_COUNTRY`가 회사 → 국가를 매핑한다; Clestra Crissier와 Clestra UK는 매핑이 없어 이 회사로 Project Group을 만들면 job_id가 빈칸이다(2026-11-26 추가 여부 사용자 미답). [source: session-wiki-old | as-of: 2026-11-26]
- 사용자 확정 표기(위키·description): 0 Korea · 1 China · 2 Hong Kong · 3 Japan · 5 India · 6 Singapore; France(7)·USA(8)는 문서에서 지웠고 코드에는 남아 있다. [source: session-wiki-old | as-of: 2026-11-26]
- 1번은 사용자 요청으로 잠시 "Shanghai"로 표기했다가(2026-11-26) 같은 날 "China"로 되돌려 통일했다; 동작은 같다. [source: session-wiki-old | as-of: 2026-11-26]
- 전수조사(2026-11-26): 8개 국가 코드 모두 매핑 일치, 전 회사의 다음 job_id 첫 자리 OK. [source: session-wiki-old | as-of: 2026-11-26]

## 편집 규칙
- 새 Project Group에서 job_id는 자동 부여(회사 선택 시 preview + before_insert 채번)되지만, 첫 자리(국가)는 고정이고 뒤 4자리만 편집할 수 있다; 저장 뒤에는 잠긴다(2026-11-26부터). [source: session-wiki-old | as-of: 2026-11-26]
- 저장 뒤 job_id 편집은 이름(job_id 임베드)과 자식 링크가 어긋나므로 막고, 기존 그룹 변경은 merge/rename 도구를 쓴다. [source: session-wiki-old | as-of: 2026-11-26]

## One Clestra 정본 우선 규칙 (2026-11-26 사용자 결정)
- 사용자 결정 문구: "one clestra 에서 유입되는 job id 및 관련 프로젝트는 정본으로 유지하고 eclestra에서 생성된 job_id 가 one clestra의 것과 중복된 경우 eclestra에서 생성된 문서의 job_id를 부여하고 이를 사용자에게 알려줘". [source: session-wiki-old | as-of: 2026-11-26]
- 구현: `from_oracle_migration=True` 그룹은 자기 job_id를 유지하고, 같은 번호를 가진 eClestra 생성 그룹은 `reassign_native_group_job_id`로 다음 번호를 받고 Notification Log 알림이 간다. [source: session-wiki-old | as-of: 2026-11-26]
- 다운스트림 SO serial 안의 옛 job_id는 다시 쓰지 않는다(`merge()`와 같은 깊이: 그룹 + 자식 Project까지만). [source: session-wiki-old | as-of: 2026-11-26]
- 기존 레거시 중복(`99999`×6, `11227`×3 등)은 초기 일괄 이관이 `db_insert`로 validate를 우회해 넣은 것이다. [source: session-wiki-old | as-of: 2026-11-26]

## One Clestra 화면의 Job ID 표기
- One Clestra Project 목록의 Job ID 열은 MPR 3자리 + job 5자리 + 계약번호 3자리를 구분자 없이 붙인 11자리다(예: 3K001985003, 1P060018000, 7K001582045)([[artifact-one-clestra-project]]) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- One Clestra Order 표기는 점으로 나눈 `3K0.01985.003.001.01184-00`에 공장 코드 `(CHKORGUMI)`를 붙인다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- One Clestra의 인도 프로젝트 Job ID 예는 60016~60018(MPR 1P0)이다 [source: artifact-one-clestra-project | as-of: 2026-07-31]

## 문서 안의 Job ID 표기 (Sales Order 세션)
- 설계팀 선제작 엑셀 머리글의 Job ID는 정규식 `\d[A-Z]\d-\d{5}-\d{3}-\d{3}` 형식이다(예: 1K0-02373-000-001)([[preproduction-request]]) [source: session-sales-order | as-of: 2026-12-14]
- FB-00362(2026-12-14): 해외 사용자가 Project Group Job ID를 자동 대신 직접 입력하고 싶다고 요청했다(현지 ID 1J0-00556-00 → eClestra ID 1J0-30556-00 예, Shirleyley Tokyo Factory Set-up Project). Job ID는 Project & Project Group 세션 영역이라 그쪽으로 넘어갔다 [source: session-sales-order | as-of: 2026-12-14]

## 변경 이력
- 2026-09-23 job_id 캐스케이드 도입: Project·Design Request·CSO 이름에 job_id 세그먼트가 박혀 있어, Project가 다른 Project Group으로 옮겨지면 `propagate_job_id_change`가 세 문서 이름을 재키잉한다(제출 CSO가 있으면 이동 금지) [source: repo-git-log-part2 | as-of: 2026-09-23]
- Job ID는 5자리 숫자이고 첫 자리가 국가 코드다(Korea "0", China "1"); 2026-09-28부터 `^[0-9]{5}$` 모양 검사를 먼저 한다(a4702300) [source: repo-git-log-part2 | as-of: 2026-09-28]
- `next_job_id`는 Korea 번호를 정규식 `^0[0-9]{4}$`로 스캔해 다음 번호를 정하므로 4자리로 저장된 0669는 채번 순열 바깥에 떠 있었다 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 2026-09-28 기준 Project Group 2,473건 중 job_id가 5자리가 아닌 건은 KR-지오다노-0669, CN-VTB Bank Ph3-1V1 두 건뿐이었다 [source: repo-git-log-part2 | as-of: 2026-09-28]
- Job ID를 아직 못 받은 Project는 폴백 번호 99999(KR-CLESTRA OFFICE-99999 그룹, Project 450개)를 함께 쓰고, Clestra Korea 사무실은 Job ID가 없을 때 job 99999 / contract 000을 고정으로 쓴다 [source: repo-git-log-part2 | as-of: 2026-09-29]

## 자동 부여 훅 (hooks.py, 2026-12-14)
- Project Group `before_insert` 훅 `codification.assign_job_id_to_project_group`이 국가 코드 규칙대로 다음 Job ID를 자동 부여한다([[doctype-project-group]]) [source: repo-hooks | as-of: 2026-12-14]
- Job ID는 2026-07-20 수기 입력으로 한 번 바뀌었다가 2026-07-21 자동 생성으로 원복됐고, 2026-12-14 hooks.py에도 자동 부여가 켜져 있다 [source: repo-hooks | as-of: 2026-12-14]
- Project의 job_id가 바뀌면 `propagate_job_id_change`(on_update, 마지막 훅)가 Project·DR·CSO 이름을 따라 바꾸고, 제출된 CSO가 달린 Project는 `guard_job_id_change`가 그룹 이동을 막는다 [source: repo-hooks | as-of: 2026-12-14]
