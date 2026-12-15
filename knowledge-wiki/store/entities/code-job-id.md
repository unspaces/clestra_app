---
name: code-job-id
description: Job ID 번호 체계(5자리, 첫 자리 = 국가 코드). Project Group·Project·DR·CSO 이름과 SO 번호에 들어가는 프로젝트 식별자이며 One Clestra 번호와 충돌을 피하는 채번 규칙이 있다
aliases: ["Job ID", "잡 아이디", "job_id", "job ID", "COUNTRY_CODE", "next_job_id", "국가 코드(Job ID)"]
metadata:
  type: code_scheme
---
## Current picture
- Job ID는 5자리 숫자이고 첫 자리가 국가 코드다; 2026-09-28부터 `^[0-9]{5}$` 모양 검사를 먼저 한다 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 코드 정본 `COUNTRY_CODE`: 0 Korea, 1 China, 2 Hong Kong, 3 Japan, 5 India, 6 Singapore, 7 France, 8 USA; 위키·description에는 France·USA를 지우고 6개 국가만 적는다 [source: session-wiki-old | as-of: 2026-11-26]
- 옛 매핑(1=Japan, 4=China, 6=India)은 2026-11-26까지의 위키 표 기준이었다 [source: session-wiki-old | as-of: 2026-11-26]
- `next_job_id(country)` = 국가 자리별 기존 최댓값 + 1(Project Group·Project 전체, One Clestra 레거시 번호 포함) [source: session-wiki-old | as-of: 2026-11-26]
- job_id는 [[doctype-project-group]]에 있고 [[doctype-project]]는 fetch로 가져온다 [source: session-project | as-of: 2026-11-27]
- Project Group `before_insert` 훅 `codification.assign_job_id_to_project_group`이 자동 부여한다 [source: repo-hooks | as-of: 2026-12-14]
- 첫 저장 전에는 뒤 4자리만 고칠 수 있고(국가 자리 고정), 저장 뒤에는 잠긴다 [source: session-project | as-of: 2026-12-14]
- 수기 입력(2026-07-20)은 다음 날 자동 생성으로 원복됐다 [source: repo-hooks | as-of: 2026-12-14]
- One Clestra에서 들어온 job_id가 정본이고, eClestra 생성 번호가 겹치면 eClestra 쪽이 새 번호를 받고 알림이 간다 [source: session-wiki-old | as-of: 2026-11-26]
- Job ID 첫 자리는 Serial No 첫 자리(`COMPANY_SERIAL_PREFIX`)와 별개다 [source: session-wiki-old | as-of: 2026-11-26]
- 회사별 폴백 번호(KR 99999 등)와 발급 보류(`job_id_pending`, 이름의 job 자리 "X")가 있다 [source: repo-git-log-part1 | as-of: 2026-09-07]
- Project가 다른 그룹으로 옮겨지면 `propagate_job_id_change`가 Project·DR·CSO 이름을 바꾸고, 제출된 CSO가 있으면 막는다 [source: repo-hooks | as-of: 2026-12-14]
- Clestra Crissier·Clestra UK는 `COMPANY_COUNTRY`에 넣지 않기로 했다(그 회사 그룹은 job_id 빈칸) [source: session-wiki | as-of: 2026-11-27]
- FB-00362(Japan Job ID를 현지 ID에 맞추기)는 공장 PBM과 먼저 협의한 뒤 재요청하라는 답으로 닫혔다(보드 121, Waiting on Others) [source: session-project | as-of: 2026-12-14]
- 설계 DWG 도곽에는 Job ID가 없고, 도곽에 Job ID 속성을 넣자는 제안이 디자인팀 결정 대기다 [source: session-drawings-management | as-of: 2026-12-14]
- 다른 절: 형식과 저장 위치 · 국가 첫 자리 매핑 · 채번 규칙 · 회사→국가 매핑 · 편집 규칙 · 폴백·보류 번호 · One Clestra 정본 우선 규칙 · 이름 캐스케이드와 훅 · 운용 원칙 · 표기(One Clestra·문서) · 설계 도면과 Job ID · 변경 이력 · stale preview 충돌 · FB-00362 [source: session-project | as-of: 2026-12-14]

## 형식과 저장 위치
- job ID는 5자리 숫자다(예: 01693, 02337, 01745, 02152, 10839, 20596, 30557, 30560) [source: session-project | as-of: 2026-11-27]
- Job ID는 5자리 숫자이고 첫 자리가 국가 코드다(Korea "0", China "1"); 2026-09-28부터 `^[0-9]{5}$` 모양 검사를 먼저 한다(a4702300) [source: repo-git-log-part2 | as-of: 2026-09-28]
- job_id는 [[doctype-project-group]]에 있고 [[doctype-project]]는 `fetch_from project_group_id.job_id`로 가져온다 [source: session-project | as-of: 2026-11-27]
- job_id 복사본: CSO, PBM, DR, Billing Master Preview, Work Schedule, Service Request, Glass Blind PO는 `project.job_id`를 fetch하고, SO Archive Index와 Packing List PBM Item은 job_id를 Data로 가진다 [source: session-project | as-of: 2026-12-14]
- 값 하나만 담는 [[doctype-job-id]] DocType이 따로 있다(다른 문서는 job_id를 Link가 아닌 Data로 둔다) [source: repo-doctypes | as-of: 2026-12-14]
- job ID가 아직 없는 그룹은 이름 끝을 `-X`로 둔다(예: `KR-TOSS BANK-X`) [source: session-project | as-of: 2026-11-27]
- job ID 없는 `-X` 그룹은 2026-12-07 KR-HERMES-X가 생겨 6건이 됐다(2026-12-14 점검) [source: session-project | as-of: 2026-12-14]
- 프로젝트 식별 전체(MPR + Job ID + Contract No)는 [[code-project-number]], 앞 조각 MPR은 [[code-mpr]] [source: session-project | as-of: 2026-12-02]

## 국가(Division) 첫 자리 매핑
- 코드 정본 `COUNTRY_CODE`(codification.py) = {"Korea":"0","China":"1","Hong Kong":"2","Japan":"3","India":"5","Singapore":"6","France":"7","USA":"8"}; Job ID 생성에만 쓰인다. [source: session-wiki-old | as-of: 2026-11-26]
- 옛 매핑은 1=Japan, 4=China, 6=India였다(~2026-11-26까지, project-codification 위키 표 기준). [source: session-wiki-old | as-of: 2026-11-26]
- 사용자 확정 표기(위키·description): 0 Korea · 1 China · 2 Hong Kong · 3 Japan · 5 India · 6 Singapore; France(7)·USA(8)는 문서에서 지웠고 코드에는 남아 있다. [source: session-wiki-old | as-of: 2026-11-26]
- 국가 첫 자리: 0 KR, 1 CN, 2 HK, 3 JP, 5 IN, 6 SG, 7 FR, 8 US; `next_job_id` = 국가 자리별 최댓값+1 [source: session-project | as-of: 2026-12-14]
- 1번은 사용자 요청으로 잠시 "Shanghai"로 표기했다가(2026-11-26) 같은 날 "China"로 되돌려 통일했다; 동작은 같다. [source: session-wiki-old | as-of: 2026-11-26]
- Serial No 첫 자리는 별개인 `COMPANY_SERIAL_PREFIX`에서 오며 바뀌지 않았으므로, 이제 Job ID 첫 자리 ≠ Serial No 첫 자리다. [source: session-wiki-old | as-of: 2026-11-26]
- 전수조사(2026-11-26): 8개 국가 코드 모두 매핑 일치, 전 회사의 다음 job_id 첫 자리 OK. [source: session-wiki-old | as-of: 2026-11-26]

## 채번 규칙 (next_job_id)
- Job ID = 5자리 `[국가 자리][4자리 순번]`; `next_job_id(country)` = Project Group과 Project 전체에서 `^{d}[0-9]{4}$`에 맞는 기존 최댓값 + 1이다. [source: session-wiki-old | as-of: 2026-11-26]
- 그래서 새 eClestra Job ID는 DB에 이미 있는 [[one-clestra]] 레거시 번호를 항상 건너뛰며, 매핑 변경 뒤 China 신규분은 레거시 1xxxx 다음 번호(17787)부터 이어진다. [source: session-wiki-old | as-of: 2026-11-26]
- 2026-11-27 (Wiki 세션 보고) `COUNTRY_CODE` 변경은 신규 Job ID에만 적용되고 기존 데이터는 그대로이며, 계산상 다음 번호는 Korea 02376, China 17787, Hong Kong 21058, Japan 30001, India 50001(5xxxx 없음), Singapore 62002, France 70001, USA 88889였다. [source: session-wiki | as-of: 2026-11-27]
- `next_job_id`는 Korea 번호를 정규식 `^0[0-9]{4}$`로 스캔해 다음 번호를 정하므로 4자리로 저장된 0669는 채번 순열 바깥에 떠 있었다 [source: repo-git-log-part2 | as-of: 2026-09-28]
- 2026-09-28 기준 Project Group 2,473건 중 job_id가 5자리가 아닌 건은 KR-지오다노-0669, CN-VTB Bank Ph3-1V1 두 건뿐이었다 [source: repo-git-log-part2 | as-of: 2026-09-28]

## 회사→국가 매핑 (COMPANY_COUNTRY)
- `COMPANY_COUNTRY`가 회사 → 국가를 매핑한다; Clestra Crissier와 Clestra UK는 매핑이 없어 이 회사로 Project Group을 만들면 job_id가 빈칸이다(2026-11-26 추가 여부 사용자 미답). [source: session-wiki-old | as-of: 2026-11-26]
- 결정(2026-11-27, 세션 보드 주제 2 댓글 "목록에서 제외해 주세요. done 처리 해주세요"): Clestra Crissier·Clestra UK는 `COMPANY_COUNTRY`에 넣지 않는다(코드 변경 없음). [source: session-wiki | as-of: 2026-11-27]
- `COMPANY_COUNTRY`에 있는 회사: Korea, Japan, HK, Singapore, India, China, Gumi, Taicang, Pune 계열(2026-11-27 확인). [source: session-wiki | as-of: 2026-11-27]

## 편집 규칙
- 새 Project Group에서 job_id는 자동 부여(회사 선택 시 preview + before_insert 채번)되지만, 첫 자리(국가)는 고정이고 뒤 4자리만 편집할 수 있다; 저장 뒤에는 잠긴다(2026-11-26부터). [source: session-wiki-old | as-of: 2026-11-26]
- 저장 뒤 job_id 편집은 이름(job_id 임베드)과 자식 링크가 어긋나므로 막고, 기존 그룹 변경은 merge/rename 도구를 쓴다. [source: session-wiki-old | as-of: 2026-11-26]
- Project Group.job_id는 Property Setter(read_only 0, read_only_depends_on `eval:!doc.__islocal`)로 첫 저장 전에만 편집되고, validate가 native 그룹의 국가 자리·유일성(`_enforce_unique_job_id`)을 검사한다; `assign_job_id_to_project_group`은 입력한 job_id가 아직 쓰이지 않은 번호면 그대로 둔다 [source: session-project | as-of: 2026-12-14]
- `_rekey_group_to_job_id`는 그룹과 자식 Project 이름만 바꾸고 SO 이름·serial은 다시 쓰지 않는다 [source: session-project | as-of: 2026-12-14]

## 폴백·보류 번호
- 2026-08-21 회사별 폴백 Job ID를 정했다: KR 99999, CN 19999, HK 29999, KK 39999, SG 69999, PARIS 79999(각 "{국가}-CLESTRA OFFICE-{번호}" 그룹); 같은 날 이 예약번호가 max+1 채번을 막아 "Job ID range exhausted" 회귀가 났고 고쳤다([[doctype-project-group]]) [source: repo-git-log-part1 | as-of: 2026-08-21]
- Job ID를 아직 못 받은 Project는 폴백 번호 99999(KR-CLESTRA OFFICE-99999 그룹, Project 450개)를 함께 쓰고, [[clestra-korea]] 사무실은 Job ID가 없을 때 job 99999 / contract 000을 고정으로 쓴다 [source: repo-git-log-part2 | as-of: 2026-09-29]
- 2026-09-07 계약 미확정 건은 Project Group의 job_id_pending으로 Job ID 발급을 미룰 수 있다(번호는 max+1이라 미리 발급하면 버려짐); 발급 전 그룹·Project·DR 이름의 job 자리는 "X"로 채우고, 나중에 Issue Job ID 버튼이 번호를 넣으며 이름을 바꾼다([[doctype-project-group]]) [source: repo-git-log-part1 | as-of: 2026-09-07]

## One Clestra 정본 우선 규칙 (2026-11-26 사용자 결정)
- 사용자 결정 문구: "one clestra 에서 유입되는 job id 및 관련 프로젝트는 정본으로 유지하고 eclestra에서 생성된 job_id 가 one clestra의 것과 중복된 경우 eclestra에서 생성된 문서의 job_id를 부여하고 이를 사용자에게 알려줘". [source: session-wiki-old | as-of: 2026-11-26]
- 구현: `from_oracle_migration=True` 그룹은 자기 job_id를 유지하고, 같은 번호를 가진 eClestra 생성 그룹은 `reassign_native_group_job_id`로 다음 번호를 받고 Notification Log 알림이 간다. [source: session-wiki-old | as-of: 2026-11-26]
- 다운스트림 SO serial 안의 옛 job_id는 다시 쓰지 않는다(`merge()`와 같은 깊이: 그룹 + 자식 Project까지만). [source: session-wiki-old | as-of: 2026-11-26]
- 기존 레거시 중복(`99999`×6, `11227`×3 등)은 초기 일괄 이관이 `db_insert`로 validate를 우회해 넣은 것이다. [source: session-wiki-old | as-of: 2026-11-26]
- 2026-08-24 국가 접두 규칙(앞 국가 자리 고정, 뒤 4자리만 편집)은 eClestra 신규 생성분에만 적용한다; One Clestra 시절 홍콩은 1xxxx로 채번했는데 새 규칙은 홍콩을 2로 고정한다 [source: repo-git-log-part1 | as-of: 2026-08-24]

## 이름 캐스케이드와 훅
- 2026-09-23 job_id 캐스케이드 도입: Project·Design Request·CSO 이름에 job_id 세그먼트가 박혀 있어, Project가 다른 Project Group으로 옮겨지면 `propagate_job_id_change`가 세 문서 이름을 재키잉한다(제출 CSO가 있으면 이동 금지) [source: repo-git-log-part2 | as-of: 2026-09-23]
- Project Group `before_insert` 훅 `codification.assign_job_id_to_project_group`이 국가 코드 규칙대로 다음 Job ID를 자동 부여한다([[doctype-project-group]]) [source: repo-hooks | as-of: 2026-12-14]
- Project의 job_id가 바뀌면 `propagate_job_id_change`(on_update, 마지막 훅)가 Project·DR·CSO 이름을 따라 바꾸고, 제출된 CSO가 달린 Project는 `guard_job_id_change`가 그룹 이동을 막는다 [source: repo-hooks | as-of: 2026-12-14]

## 운용 원칙 (위키)
- 위키 `job-id` 페이지의 운용 원칙: Job ID는 연속성과 같은 잡(같은 사양)을 식별하며, "같은 건물 = 같은 사양"이 기준이고, 공장·관련자에게 미리 공유하면 여러 건물을 Job ID 하나로 관리할 수 있다; One Clestra 번호는 계속 쓰고 신규는 반드시 자동 Job ID를 쓴다([[eclestra-wiki]]). [source: session-wiki | as-of: 2026-11-27]

## One Clestra 화면의 Job ID 표기
- One Clestra Project 목록의 Job ID 열은 MPR 3자리 + job 5자리 + 계약번호 3자리를 구분자 없이 붙인 11자리다(예: 3K001985003, 1P060018000, 7K001582045)([[artifact-one-clestra-project]]) [source: artifact-one-clestra-project | as-of: 2026-07-31]
- One Clestra Order 표기는 점으로 나눈 `3K0.01985.003.001.01184-00`에 공장 코드 `(CHKORGUMI)`를 붙인다 [source: artifact-one-clestra-project | as-of: 2026-07-31]
- One Clestra의 인도 프로젝트 Job ID 예는 60016~60018(MPR 1P0)이다 [source: artifact-one-clestra-project | as-of: 2026-07-31]

## 문서 안의 Job ID 표기 (Sales Order 세션)
- 설계팀 선제작 엑셀 머리글의 Job ID는 정규식 `\d[A-Z]\d-\d{5}-\d{3}-\d{3}` 형식이다(예: 1K0-02373-000-001)([[preproduction-request]]) [source: session-sales-order | as-of: 2026-12-14]

## 설계 도면과 Job ID
- 2011–2026 설계 DWG 도곽(CLESTRA FORM 등)에는 Job ID가 없다. 도곽 현장명이 있는 파일은 58%, 그중 eClestra Project 이름과 맞는 것은 34%다([[design-drawing-standard]]). [source: session-drawings-management | as-of: 2026-12-14]
- 도면을 프로젝트에 확실히 연결하려면 `CLESTRA FORM` 도곽에 Job ID 속성을 추가하자는 제안이 나왔고 디자인팀([[role-kr-design-team]]) 결정을 기다린다. [source: session-drawings-management | as-of: 2026-12-14]

## 변경 이력
- 2026-07-20 커밋 `e9c07e15`에서 Job ID를 수기 입력할 수 있게 했었다(~2026-07-21까지; 다음 날 자동 생성으로 원복된 것은 repo-hooks 기록) [source: repo-git-log-part1 | as-of: 2026-07-20]
- Job ID는 2026-07-20 수기 입력으로 한 번 바뀌었다가 2026-07-21 자동 생성으로 원복됐고, 2026-12-14 hooks.py에도 자동 부여가 켜져 있다 [source: repo-hooks | as-of: 2026-12-14]

## stale preview 충돌 (2026-11-27 수정)
- 원인: job_id는 read_only + 자동 부여였고, 회사를 고르면 JS `refill_job_id_if_auto`가 미리보기 번호를 채웠는데 before_insert가 `if doc.get("job_id"): return`으로 재예약을 건너뛰어, 폼을 열어 둔 사이 그 번호가 소진되면 저장 때 `_enforce_unique_job_id`가 "Job ID already used"로 막았다. [source: session-wiki | as-of: 2026-11-27]
- 수정: job_id가 비었거나 이미 있으면 `next_job_id`로 새 번호를 재예약하고, 유일하면 유지한다; 검증 stale 02376 → 02377 자동 재예약, 자유 값 09998 유지. [source: session-wiki | as-of: 2026-11-27]
- 사용자가 의도적으로 기존 번호(예: One Clestra 번호)를 새 그룹에 넣으려 한 경우의 차단은 정상이며, 이미 있는 그룹을 찾아야 한다는 안내를 description에 넣었다. [source: session-wiki | as-of: 2026-11-27]
- description은 Property Setter로 즉시 반영하고(JSON과 DB 10개 필드 일치 확인 후, reload-doctype 회피) `project_group.json` 원문도 함께 고쳤다; 이때는 0~8(France·USA 포함) 매핑이었다가 이후 6개 국가로 줄었다(2026-11-26~27 [[session-wiki-old]] 기록). [source: session-wiki | as-of: 2026-11-27]

## FB-00362: Japan Job ID를 현지 ID에 맞추기 (2026-12-14)
- FB-00362(2026-12-14): 해외 사용자가 Project Group Job ID를 자동 대신 직접 입력하고 싶다고 요청했다(현지 ID 1J0-00556-00 → eClestra ID 1J0-30556-00 예, Shirleyley Tokyo Factory Set-up Project). Job ID는 Project & Project Group 세션 영역이라 그쪽으로 넘어갔다 [source: session-sales-order | as-of: 2026-12-14]
- [[nam-nguyen-trinh]]([[clestra-kk]])가 Job ID를 자동 번호 대신 현지 번호에 맞춰 넣고 싶다고 요청했다(예: 현지 ID `1J0-00556-00` → eClestra `1J0-30556-00`); 티켓은 Sales Order에서 Project & Project Group([[session-project]])으로 재배정됐다 [source: session-project | as-of: 2026-12-14]
- 이미 되는 것: 새 Project Group은 처음 저장하기 전에 Job ID를 고칠 수 있다(Japan은 맨 앞 3 고정, 뒤 4자리만 변경); 저장 뒤에는 화면에서 바꿀 수 없다 [source: session-project | as-of: 2026-12-14]
- 충돌 예: Shirleyley 그룹(현재 30564)에 30556을 주려면 이미 30556을 쓰는 "Mckinsey Azabudai" 그룹(09-29 생성, 제출된 SO 2건)을 먼저 비워야 한다; 제출된 SO가 있는 그룹의 번호를 바꾸면 이미 발행된 SO 시리얼에 옛 Job ID가 남는다 [source: session-project | as-of: 2026-12-14]
- 결론(2026-12-14, 사용자 지시에 따른 회신): 12개 그룹의 Job ID를 현지 ID에 맞춰 바꿀 수는 있지만 공장의 [[doctype-project-billing-master]]도 같이 바꿔야 하므로 공장과 먼저 협의한 뒤 다시 요청하라고 답하고 Resolved로 닫았다; 요청된 12건 매핑과 순서가 필요한 4쌍(서로 번호를 비워 줘야 하는 쌍)을 기록해 두었다(보드 121, Waiting on Others) [source: session-project | as-of: 2026-12-14]
- 사용자 결정 문구(2026-12-14): "변경은 가능하지만 공장의 Project Billing Master 의 job id도 변경해야 하므로 미리 협조를 요청한 후 다시 변경을 요청하라고 전해주세요." [source: session-project | as-of: 2026-12-14]
- 요청된 12건 매핑: 30564→30556, 30563→30553, 30562→30008, 30561→30555, 30560→30554, 30559→30506, 30558→30360, 30557→30011, 30556→30531, 30555→30155, 30554→30324, 30553→30551; 30556→30531, 30553→30551, 30555→30155, 30554→30324를 먼저 옮겨야 옛 번호를 다시 쓸 수 있다 [source: session-project | as-of: 2026-12-14]
- 12개 그룹 영향 범위: 8개 그룹에 승인 CSO 15건, Cathay(30560)는 Packing QR 2·Packing Package 90·QR Label 163, Barclays(30562)는 SO가 구미 Production Schedule에 있음, SOMPO(30553)는 Draft CSO 1건, Shirleyley(30564)·Osaka Dental(30555)은 Project만 있고 CSO 없음, Accenture(30558)·French Embassy(30557)는 Project 없음; Uber Japan 그룹 docname은 "KK-1J0-30563" [source: session-project | as-of: 2026-12-14]
- 재요청이 오면 승인된 SO 15건 이름까지 바꿀지 사용자에게 다시 묻고 Sales Order 세션과 조율하기로 했다 [source: session-project | as-of: 2026-12-14]
