---
name: project-match
description: Project Match 페이지(/app/project-match). NAS 사진 앨범(폴더)을 eClestra Project에 연결하는 화면으로, 사진을 프로젝트별로 찾고 마케팅에 쓰기 위한 선행 작업(2026-12-15 기준 대기 922개)
aliases: ["Project Match", "project_match", "/app/project-match", "프로젝트 매치"]
metadata:
  type: module
---
## 기능
- NAS 사진 폴더(앨범, [[nas-photo-sync]]) 중 eClestra [[doctype-project]]에 아직 연결되지 않은 것을 보여 주고, 제안된 Project 클릭, Project 칸에서 선택, 또는 "No project"(eClestra에 없는 프로젝트)로 처리한다 [source: session-photo-part2 | as-of: 2026-12-07]
- `?division=HK`처럼 division으로 거를 수 있다; HK에는 연결 안 된 사진 폴더가 150개 있었다(~2026-12-14까지) [source: session-photo-part2 | as-of: 2026-12-07]
- 코드: `apps/clestra_app/clestra_app/clestra_app/page/project_match/project_match.js`; `save()`에 `r.saving` 중복 저장 방지 가드가 있다(커밋 `ea6f416f`) [source: session-photo-part2 | as-of: 2026-12-07]
- 새 페이지 `/app/project-match`와 `project_references.py`의 후보 순위 함수는 2026-11-23 restart로 처음 반영됐다(Page `project-match`는 이미 `tabPage`에 등록돼 있어 reload-doc 불필요) [source: session-formula-library-part1 | as-of: 2026-11-23]
- [[taicang-factory]] 쪽 QR 세션의 `fabrication_project_match` 페이지([[fabrication-project-match]])는 Photo의 `project_match`와 다른 페이지이며 Project Photo를 쓰지 않는다 [source: session-photo-part2 | as-of: 2026-12-09]

## 국가별 후보 (MPR 기준)
- 2026-12-11 사용자 요청("HK을 선택했다면 MPR 에서 2번째 자리 V 또는 W, Korea를 선택했다면 K")으로, 국가(division)를 고르면 Project 후보가 [[code-mpr]] 2번째 글자에 맞는 것만 나오게 바꿨다 [source: session-photo-part2 | as-of: 2026-12-11]
- 규칙(`_fits`): MPR 2번째 자리가 글자면 그 글자로, MPR이 없거나 숫자(000·110 등)면 회사로 거른다; 회사와 MPR 글자가 다르면 MPR을 따른다(예: Clestra Hong Kong([[clestra-hong-kong]]) 소속 G Project 34건은 SG 앨범 후보) [source: session-photo-part2 | as-of: 2026-12-11]
- 숫자 MPR Project가 후보에 영원히 안 나오는 문제는 Project 세션([[session-project]])이 짚어 `c.isalpha()`로 고쳤다 [source: session-photo-part2 | as-of: 2026-12-11]
- 후보 버튼에 MPR, job_id, contract_no, project_year를 함께 보여 준다 [source: session-photo-part2 | as-of: 2026-12-11]
- 앨범 화면([[doctype-project-references]])의 Find Project(`project_candidates` → `rank_candidates`)도 같은 기준을 따른다 [source: session-photo-part2 | as-of: 2026-12-11]
- 밤마다 도는 자동 연결(`fill_projects_from_oc`, strict 모드)은 여전히 회사 기준이고, 페이지의 Project 직접 입력 칸은 거르지 않는다 [source: session-photo-part2 | as-of: 2026-12-11]
- 실제 데이터 확인: HK 앨범 20개 중 14개에 후보(W 36·V 10), KR은 K 54 + MPR 없음 16 [source: session-photo-part2 | as-of: 2026-12-11]

## 연도 필터
- 2026-12-11 Division 옆에 Year 선택을 넣었다: 고른 Division에 남은 앨범의 연도만 나오고, 연도 없는 앨범은 "No year"; Division을 바꿔 그 연도가 없으면 선택이 풀린다(`get_queue(division, start, year)`) [source: session-photo-part2 | as-of: 2026-12-11]
- HK는 2026년부터 0년까지 150개 앨범이 있었고 HK 2024는 5개였다(~2026-12-14까지) [source: session-photo-part2 | as-of: 2026-12-11]

## 후보에 contract_no·연도 표시 (session-photo-part1)
- 커밋 e813390d부터 Project Match 후보에 `contract_no`와 `project_year`가 함께 나온다(이전의 `year` 대신); 화면 표시는 `job_id · contract_no · project_year`이며 반영돼 운영 중이다 [source: session-photo-part1 | as-of: 2026-11-28]
- `rank_candidates`는 점수가 같을 때(같은 job의 여러 계약) 계약 연도(`project_year`)가 앨범 연도에 가까운 Project를 앞에 둔다 [source: session-photo-part1 | as-of: 2026-11-28]
- `test_project_photo.py`에 같은 job·두 계약 시험(앨범 연도 2023이면 project_year 2023 쪽을 골라야 함)을 더해 6개 시험이 모두 통과했다 [source: session-photo-part1 | as-of: 2026-11-28]
- 2026-11-30 블루그레이 테마 적용 뒤에도 후보 버튼에 계약번호·연도가 정상 표시됐고, KR 기준 아직 연결하지 않은 앨범은 221개였다 [source: session-photo-part1 | as-of: 2026-11-30]

## 이중 저장 오류 수정 (session-project, 2026-12-03)
- 사용자 보고: `/app/project-match`에서 프로젝트를 지정할 때마다 "Document has been modified after you have opened it … Please refresh to get the latest document." 오류가 떴다 [source: session-project | as-of: 2026-12-03]
- 원인: 입력 칸(Link control)에서 Project를 고르면 `change`가 두 번 와 같은 앨범에 `set_project` 저장 요청이 두 번 나갔다; nginx 기록에 같은 초에 200과 417이 짝으로 남았다. 첫 요청은 성공했으므로 오류가 떠도 연결은 저장돼 있었다 [source: session-project | as-of: 2026-12-03]
- 예: 11:09에 지정한 "ILJIN Constuction, Korea 2023 (Mplus)" 앨범은 `PROJ-3K0-02135-001-001`로 저장돼 있었고, 화면에서 그 줄만 사라지지 않았다 [source: session-project | as-of: 2026-12-03]
- 수정: `save()`에 행별 `r.saving` 가드를 넣어 저장 중인 줄은 다시 요청하지 않고 버튼·입력을 비활성화한다(오류 시 해제); 브라우저 시험에서 요청이 2번→1번으로 줄었다. JS만 바뀌어 재시작 없이 반영됐고, 파일 주인 Photo 세션([[session-photo]])이 이후 커밋했다 [source: session-project | as-of: 2026-12-03]
- 2026-12-03 Project 세션이 고친 중복 저장 수정(`save()`의 `r.saving` 가드, 3줄)을 페이지 주인인 Photo 세션이 검토해 맞다고 확인했으며, 12-03 기준 미커밋이었다; 그날 사용자가 연결한 앨범 2개(ILJIN Constuction, Korea 2023 (Mplus) / 20200515 남산스테이트타워스타벅스)는 정상 저장돼 있었고 새 앨범 42개는 여전히 0개 연결이었다 [source: session-photo-part1 | as-of: 2026-12-03]
- 그 수정은 사용자 지시로 `ea6f416f`로 커밋·푸시됐다(2026-12-03) [source: session-photo-part1 | as-of: 2026-12-03]

## 변경 이력 (repo-git-log-part2)
- eb274c01: /app/project-match 페이지 — 사용자 회사의 division 기본, 사진 많은 순 20건씩, 대표 썸네일; 후보 = 앞부분 일치 + 현지어 이름·고객명 + difflib 유사 이름, 연도 ±1 가산, 5개; 후보가 없으면 Project 직접 선택 또는 No project(no_project 체크 → 목록에서 빠짐); Find Project 대화상자도 같은 순위 함수(15개) [source: repo-git-log-part2 | as-of: 2026-11-23]
- 841c0005: Project Link 칸의 fieldname을 지정해 툴팁이 "undefined"로 나오던 것을 고치고, 페이지에 Projects 브레드크럼을 달았다(`project_match.js`) [source: repo-git-log-part2 | as-of: 2026-11-23]
- e813390d: 후보에 계약번호·연도 표시, 같은 job의 계약이 여럿이면 앨범 연도에 가까운 쪽 우선 [source: repo-git-log-part2 | as-of: 2026-11-27]

## 진행 현황 (시간순)
- 11-26 동기화로 새로 생긴 앨범 42개는 2026-11-28 기준 아직 하나도 연결되지 않았고, 사용자가 `/app/project-match`에서 연결할 차례였다 [source: session-photo-part1 | as-of: 2026-11-28]
- 오류 수정 뒤 [[seyong]]이 2026-12-03 11:14 KST에 앨범 4개를 오류 없이 연결했고 사진 1,144장이 따라 연결되었다 [source: session-photo-part2 | as-of: 2026-12-03]
- 앨범 연결 진척: 12-03 전체 967개 중 16개 → 12-05·12-06 새 앨범 42개 중 2개, 전체 967개 중 20개 [source: session-photo-part1 | as-of: 2026-12-06]
- 앨범 967개 중 20개 연결, 새 앨범 42개 중 2개 연결, 대기 945개(12-03 이후 변동 없음)였다(~2026-12-14까지) [source: session-photo-part2 | as-of: 2026-12-07]
- 새 앨범 42개 연결은 보드 6번 주제로 세용님 대기다 [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-07 기준 HK의 미연결 사진 폴더는 150개였고, 답장 초안에서 `/app/project-match?division=HK`로 Chris LAI([[chris-lai]])에게 연결(후보 클릭, Project 칸 선택, 없으면 "No project")을 부탁했다 [source: session-photo-part1 | as-of: 2026-12-07]
- 연결 대기 앨범(project 비어 있고 no_project=0): KR 213, HK 150, CN 127, JP 169, SG 86, division 없음 200; 연도 0인 미연결 앨범 410이었다(HK 150은 ~2026-12-14까지) [source: session-photo-part2 | as-of: 2026-12-11]
- 2026-12-11 Seyong 명의 영문 메일 초안으로 각 division 담당자에게 `/app/project-match?division=KR|HK|CN|JP|SG`에서 앨범의 Project를 지정해 달라고 요청하기로 했다(폴더명과 등록된 Project가 확실히 구분되지 않기 때문) [source: session-photo-part2 | as-of: 2026-12-11]
- 2026-12-14 15:33~15:58에 HK의 [[chris-lai]]가 앨범 11개를 Project에 연결하고 12개를 "No project"로 표시했다(저장 오류 없음) [source: session-photo-part2 | as-of: 2026-12-14]
- 2026-12-15 00:00 KST 기준: 연결 앨범 20 → 31, "No project" 2 → 14, 대기 945 → 922; 남은 앨범 KR 213, JP 169, CN 127, HK 127, SG 86, division 없음 200; Project가 연결된 사진 3,665장 [source: session-photo-part2 | as-of: 2026-12-14]

## 미결
- MPR 후보·연도 필터·Projects 경로 표시 변경은 웹에 반영되었으나 2026-12-15 시점까지 커밋되지 않았다(사용자 답 대기) [source: session-photo-part2 | as-of: 2026-12-15]
