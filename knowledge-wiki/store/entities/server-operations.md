---
name: server-operations
description: eClestra 서버 배포·재시작·백업 운영
aliases: ["서버 운영", "배포", "server ops"]
metadata:
  type: process
---
## 공용 bench 운영 규칙 (여러 세션 동시 작업)
- 한 운영 bench에서 여러 Claude 세션이 동시에 작업하며 세션 간 메시지로 조율한다; migrate·재시작 전에는 모든 로컬 세션에 알린다 [source: session-photo-part2 | as-of: 2026-12-07]
- 전체 `bench migrate`는 다른 세션의 미커밋 doctype JSON 때문에 위험하다; 새 doctype은 `bench --site eclestra reload-doc clestra_app doctype <name>`으로 등록한다(자식 표 먼저) [source: session-photo-part2 | as-of: 2026-12-07]
- reload나 migrate 전에 `git status`와 DB↔JSON 차이를 확인한다 [source: session-photo-part2 | as-of: 2026-12-07]
- `bench setup supervisor`는 실행하지 않는다 [source: session-photo-part2 | as-of: 2026-12-07]
- 웹 반영은 gunicorn에 HUP(무중단 graceful reload)를 보내 한다; `--preload`라도 doctype 컨트롤러는 워커에서 지연 import되므로 HUP로 바뀐 컨트롤러가 반영되고, 새 doctype 폴더는 재시작 없이 import된다 [source: session-photo-part2 | as-of: 2026-12-07]
- `long` 큐 워커가 있다(`config/supervisor.conf` 48행) [source: session-photo-part2 | as-of: 2026-12-07]
- 업로드 한도 50MB: System Settings `max_file_size` 50, nginx `client_max_body_size 50m`; nginx 변경은 sudo 필요 [source: session-photo-part2 | as-of: 2026-12-07]
- HUP 절차(Photo 세션 기준): 로컬 대화형 세션 14개(#2 One Clestra, Drawings management, Formula Library, Sales Order, eCount, Project & Project Group, PBM, frappe-bench-f6(Wiki), eClestra Main, Design Request, Quotation, QR, Account, Clea)에 알리고 약 2분 기다린 뒤 gunicorn master pid에 직접 `kill -HUP`을 보낸다; 새 워커와 ping 200으로 확인 [source: session-photo-part2 | as-of: 2026-12-11]
- ps 인자를 grep해 master를 찾으면 자기 bash 명령줄까지 맞아 bash에도 HUP가 간 사고가 있었다(2026-12-11); pid를 확인한 뒤 직접 보낸다 [source: session-photo-part2 | as-of: 2026-12-11]
- 다른 세션의 HUP 통보를 받으면 각 세션은 `hooks.py` 컴파일·자기 훅 존재·자기 미커밋 파일을 확인하고 막을 일이 있을 때만 답한다(Photo는 Project Photo 훅 3곳 확인) [source: session-photo-part2 | as-of: 2026-12-08]
- developer_mode=1에서 page JS는 localStorage에 캐시되지 않는다; doctype JS는 `frappe.clear_cache(doctype=...)`가 필요하다(metadata_version 초기화) [source: session-photo-part2 | as-of: 2026-12-11]
- 2026-12-10 01:36 UTC부터 worker.log, .1, .2, .3이 동시에 쓰인다(root 소유, 병렬 로그 회전) [source: session-photo-part2 | as-of: 2026-12-11]
## Git 브랜치
- 저장소 작업 브랜치는 2026-12-07부터 `main`(origin/main 추적)이다; 그 전에는 `zone-child-table-migration`을 썼고 이제 그 브랜치에는 커밋·푸시하지 않는다 [source: session-photo-part2 | as-of: 2026-12-07]
- 2026-12-07 [[seyong]]이 Main 세션에서 "모든 세션에 커밋하라고 알려주세요. 그리고 지금 작업 브랜치까지 main에 올려주세요. 현재 브랜치를 main으로 바꿔줄래요?"라고 지시했다 [source: session-photo-part2 | as-of: 2026-12-07]
- 커밋은 명시한 경로만 한다(`git add -- <paths>`, `git commit -m ... -- <paths>`), 먼저 `git diff --cached`로 다른 세션이 stage한 파일을 확인한다 [source: session-photo-part2 | as-of: 2026-12-07]
## Frappe 동작 주의
- developer mode에서 `frappe.get_hooks`는 redis `app_hooks` 캐시가 아니라 각 프로세스가 import한 `clestra_app.hooks` 모듈을 쓴다; `hooks.py`가 깨진 상태에서 import한 프로세스는 재시작 전까지 그 상태를 유지한다 [source: session-photo-part2 | as-of: 2026-12-07]
- `format:` autoname에 `#`를 쓰면 모든 doctype이 `tabSeries`의 카운터 하나(키 `''`)를 함께 쓴다(Door Hardware Spec, Packing QR 등); 자기 카운터가 필요하면 `PREFIX-.YYYY.-.#####` 방식을 쓴다 [source: session-photo-part2 | as-of: 2026-12-07]
- 기본값 없는 Select 필드는 새 문서에서 첫 옵션을 기본값으로 갖는다; 서버 쪽 기본값을 쓰려면 빈 첫 옵션을 둔다 [source: session-photo-part2 | as-of: 2026-12-07]
- 권한은 Custom DocPerm 행이 있는 doctype에서는 Custom DocPerm / Role Permission Manager에 있다 [source: session-photo-part2 | as-of: 2026-12-07]
## 사고 기록
- 2026-12-03 hooks.py 빈 파일 사고(eClestra Main 세션): 14:40:02–14:40:35 KST(33초) 동안 웹 워커가 clestra 훅 없이 돌았다; nginx 기록 13건(프린터 폴링 6, Administrator 브라우저 7), Project Photo·SO Scan 요청 0, 저장 0으로 노출 없음 [source: session-photo-part2 | as-of: 2026-12-03]
## 재시작과 코드 반영 (session-project 관찰)
- 오래 도는 웹 워커(gunicorn)는 모듈과 hooks 모듈(sys.modules)을 캐시하므로 재시작 전까지 옛 hooks·옛 코드를 일관되게 쓴다. RQ job은 fork해서 새로 import한다 [source: session-project | as-of: 2026-11-27]
- 재시작이 다른 세션의 미커밋 코드를 배포하는지는 gunicorn 시작 시각과 파일 mtime을 비교해 판단한다 [source: session-project | as-of: 2026-11-27]
- 공유 bench에서는 재시작·reload-doc·migrate 전에 다른 세션에 약 3~5분 전 통보하고, Project 담당 세션 등이 "새로 올라가는 남의 미커밋 코드"와 reload-doc로 지워지는 필드(DB↔JSON 필드 목록 비교)를 확인해 OK를 보낸다 [source: session-project | as-of: 2026-11-27]
- 2026-11-27 06:12:38 UTC(15:12 KST) web 재시작으로 Project 공백 정리와 Packing QR whitelist 수정이 배포됐다. 재시작 뒤 ping 200, Error Log 0건 [source: session-project | as-of: 2026-11-27]

## 반영 규칙과 관찰 (QR 세션)
- Python·JSON 변경 뒤에는 `bench restart`(필요하면 migrate), 번역 행 추가·DocType JS 변경 뒤에는 `bench --site eclestra clear-cache`, /pack 템플릿만 바뀌면 clear-cache만 한다. [source: session-qr | as-of: 2026-12-10]
- hooks.py의 `app_include_js` 변경은 자산 캐시(max-age 1년) 때문에 파일 이름을 바꾸고(예: grid_touch_check_v3 → v4) `app_hooks` 키를 지운 뒤 HUP해야 반영된다. [source: session-qr | as-of: 2026-12-10]
- QR 세션은 migrate·restart·HUP 약 1분 전에 eClestra Main, PBM, Project & Project Group, Sales Order, Clea 세션에 알리고 반대가 없으면 진행한다. [source: session-qr | as-of: 2026-12-10]
- gunicorn HUP 뒤에도 master 프로세스는 옛 시작 시각을 유지하고 워커만 새 시각을 가진다. 그래서 "마지막 웹 시작"은 워커 시작 시각을 epoch로 정렬해 구한다(시각 문자열 정렬은 날짜가 다르면 틀린다). [source: session-qr | as-of: 2026-12-09]
- RQ 워커는 4개다(12-02·12-03 확인). [source: session-qr | as-of: 2026-12-03]
- 사이트 시간대는 Asia/Seoul이라 예약 작업 시각은 KST 기준이다(예: 운영회의 보고서 독촉 메일 `send_reminders` 매일 9시). [source: session-qr | as-of: 2026-12-03]
- 12-03 hooks.py 빈 파일 사고 시간대(14:39~14:41 KST)에 새로 만들어지거나 수정된 Packing QR, Packing Package, QR Label, PBM, Item QR은 0건이었고, QR·PBM 쪽은 doc_events를 쓰지 않는다. 복구 뒤 읽히는 doc_events는 33개였다. [source: session-qr | as-of: 2026-12-03]
- 12-09 eClestra Main이 세용님 요청으로 `erpnext/hooks.py`의 /apps 화면 로고 경로를 `/files/eClestra%20Logo%20150px.png`에서 `/files/eClestra_logo_A_FreshMint.svg`로 바꾸고 `app_hooks` 키 삭제 + 웹 HUP로 반영했다(ERPNext 코어 수정). [source: session-qr | as-of: 2026-12-09]

## 백업 보존(QR 세션 조사, 2026-12-02)
- 정기 백업은 최신 8개, 약 2일 치만 남는다. 그래서 12-02 시점 11-11~11-27 정기 백업은 이미 지워져 있었다. [source: session-qr | as-of: 2026-12-02]
- 11-19 13:38 UTC 수동 백업 하나가 `backup-before-clestra-bot` 디렉터리에 남아 있었다(Clea 도입 전 백업). [source: session-qr | as-of: 2026-12-02]
- RDS 시점 복구(point-in-time)는 12-02 기준 11-26 무렵까지만 거슬러 갈 수 있고, 볼 수 있는 기간이 매일 하루씩 줄어든다. [source: session-qr | as-of: 2026-12-02]
- `bench restart --web`은 웹과 socketio만 잠깐 끊고 워커·스케줄러는 재시작하지 않는다 [source: session-project | as-of: 2026-11-30]
- `bench` 실행 파일은 env/bin이 아니라 frappe 사용자 홈의 `.local/bin/bench`에 있다 [source: session-project | as-of: 2026-11-27]

## 백업
- `bench backup`은 goofys S3 경로에서 `gzip: stdout: Operation not supported`로 실패한다. `--backup-path /home/frappe/backup-local/<task>`로 로컬 디렉터리에 받는다 [source: session-project | as-of: 2026-11-27]
- Project 병합 전 DB 백업은 `backup-local/project-merge-20261127/`에 두었고, old→new 매핑 JSON과 apply 로그도 같이 보관했다 [source: session-project | as-of: 2026-11-27]

- 대형 데이터 마이그레이션 백업 절차(Item 역전 계획, 2026-08-13): `bench --site eclestra backup --with-files` → 최신 sql.gz를 `gzip -t`로 무결성 확인("BACKUP OK") → 파일 이름을 롤백 절차에 적어 둔다; 크기가 이전과 비슷하고 0바이트가 아닐 것 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 롤백 정본은 전체 복원: 코드 revert + `bench --site eclestra --force restore <백업>` + migrate + restart; migrate 후 restart 순서가 필수 [source: artifact-item-reversal-plan | as-of: 2026-08-13]
- 대형 변경은 사람 GO 게이트 3개(백업 확인, diff·VERIFY 결정, 검증 쿼리)를 거친다 [source: artifact-item-reversal-plan | as-of: 2026-08-13]

## 장시간 스크립트 주의
- 오래 도는 스크립트는 읽기 뒤에 `frappe.db.commit()`을 해야 한다. 열린 읽기 트랜잭션이 metadata lock을 잡아 다른 세션의 ALTER를 막는다(2026-11-27 SO Scan ALTER가 막힌 사건) [source: session-project | as-of: 2026-11-27]
- 스크래치 디렉터리의 오래된 `inspect.py`가 표준 라이브러리를 가려 circular import가 났다. 스크립트는 하위 디렉터리에 둔다 [source: session-project | as-of: 2026-11-27]
- 일회성 스크립트는 bench의 `sites/` 디렉터리에서 `frappe.init('eclestra')`로 실행하고 절대 경로를 쓴다(bench 루트에서 실행하면 "eclestra does not exist") [source: session-project | as-of: 2026-12-02]

## 재시작 검증 방법 (Project 세션의 gatekeeping)
- 웹·워커 시작 시각(`ps -eo lstart,args`)과 그 뒤 바뀐 파일(`find apps/... -newermt "<ISO Z 시각>"`)을 비교하고, `git status`/`git log`를 보고, hooks.py를 `ast.parse`로 파싱해 본다 [source: session-project | as-of: 2026-12-02]
- reload-doc 대상은 DB와 JSON의 DocField fieldname 목록을 비교해 지워지는 필드가 0개인지 확인한다 [source: session-project | as-of: 2026-12-02]
- 사이트 ping은 `Host: eclestra` 헤더로 한다(`Host: eclestra.com`은 404) [source: session-project | as-of: 2026-12-02]
- hooks.py의 scheduler 항목은 migrate/sync로 Scheduled Job Type이 생겨야 실제로 돈다; SO Scan 04:00 동기화와 `session_topic.daily_request`는 등록되어 있다 [source: session-project | as-of: 2026-12-02]
- gunicorn이 `--preload`로 떠 있어 HUP만으로는 이미 불러온 모듈이 옛 코드로 남을 수 있다는 주의를 Project 세션이 다른 세션에 알렸고, 2026-12-02 eClestra Main은 첫 HUP 뒤 새 워커가 새 코드를 읽는 것을 확인했다고 답했다 [source: session-project | as-of: 2026-12-02]
- 새 앱 설치 순서 메모리 규칙: "재시작 먼저, 앱 설치는 그다음" [source: session-project | as-of: 2026-12-02]
- 2026-12-02 11:00 KST Account 세션이 새 앱 [[accounting-kr]] 생성 명령으로 웹·워커를 예고 없이 재시작했다; 의도치 않게 배포된 코드는 없었고 ping 200이었다 [source: session-project | as-of: 2026-12-02]
- 2026-12-02 11:24 KST 무렵 워크스페이스 JSON 약 30개(erpnext, hrms, frappe, clestra_app)가 다른 세션에 의해 수정되어 미커밋으로 남았다(Account 세션의 앱 설치 무렵, 원인 미확인) [source: session-project | as-of: 2026-12-02]
- 문법 오류가 있는 hooks.py 커밋 5280f33c·d6e16935로 되돌리거나 checkout하지 않는다 [source: session-project | as-of: 2026-11-30]

## 재시작 통보 기록 (session-project가 검증·승인한 것)
- 2026-11-27 10:4x PBM 세션 bench restart(단계 버튼 업로드 gzip 압축), 2026-11-30 01:29 PBM 단계 버튼 속도 수정, 2026-12-01 06:46 UTC PBM FB-00352(Taicang P95·C45 도어 Hinge Type 자동 입력) 배포 [source: session-project | as-of: 2026-12-01]
- 2026-11-30 Formula Library 세션 전체 재시작 2회(Formula Library reload-doc, `api/formula_helper.py`) [source: session-project | as-of: 2026-11-30]
- 2026-11-30 Quotation 세션이 새 DocType [[doctype-pcs]](예산서, commit 7e23f50a)와 견적·SO on_change 훅, PCS 역할 권한을 배포했다 [source: session-project | as-of: 2026-11-30]
- 2026-11-30 eClestra Main이 블루그레이 테마 v2를 시험(Administrator와 일부 계정만) 뒤 09:00 UTC(18:00 KST, 사용자 지정 시각)에 전체 사용자에게 적용했다(commit b2c0c2cf) [source: session-project | as-of: 2026-11-30]
- 2026-12-01 Sales Order 세션이 SO Scan 열람을 Clestra Korea 직원으로 제한하는 변경과, 사용자의 회사·다중 회사 값을 System Manager만 바꾸게 하는 `user_permissions.py` 변경을 배포했다 [source: session-project | as-of: 2026-12-01]
- 2026-12-02 eClestra Main이 운영회의(operation meeting) 새 doctype 파일을 HUP로 반영했다 [source: session-project | as-of: 2026-12-02]

## 변경 이력 (repo 커밋 기록)
- 2026-02-11 nginx 설정에 ALB health check용 default server block을 추가했다 [source: repo-git-log-part1 | as-of: 2026-02-11]
- 2026-04-20 nginx에 Drawing Profile Matcher 리버스 프록시를 추가했다(이전 설정은 nginx.conf.backup_20260416으로 보관) [source: repo-git-log-part1 | as-of: 2026-04-20]
- 2026-07-05 `1009a090` bench 인프라 정리: nginx keepalive 75s(ALB idle 60s 대응), socket.io retry, worker 수 상향을 반영했다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-05 common_site_config의 host_name에서 스킴을 제거했다(eclestra.com) [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-05 site_config.json을 untrack + .gitignore 처리했다(새 API 키가 원격 저장소에 노출되지 않게, 파일은 로컬 유지) [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-07-05 locks/indexes/pids/touched_tables 등 런타임 산출물을 untrack + .gitignore 처리했다 [source: repo-git-log-part1 | as-of: 2026-07-05]
- 2026-08-09 config/nginx.conf, supervisor.conf, common_site_config.json에 gunicorn max_requests 도입 등 운영 설정을 커밋했다 [source: repo-git-log-part1 | as-of: 2026-08-09]

## 업로드 한도와 디스크 (Drawings management 관찰)
- nginx `client_max_body_size`는 50m이었다(~2026-12-07까지). 2026-12-07 [[clea]] 세션이 세용님 요청으로 `config/nginx.conf`의 두 줄을 모두 150m으로 바꿨다(커밋 `f22c9320`); 한 줄은 `/drawing-matcher/` location 안이라 도면 매칭 요청도 150MB까지 허용된다. 적용은 세용님이 nginx를 reload한 뒤부터다. [source: session-drawings-management | as-of: 2026-12-07]
- AWS eClestra 서버 디스크 여유는 2026-11-28 15GB, 2026-12-07 8.3GB로 하루 약 1GB씩 줄었다. [source: session-drawings-management | as-of: 2026-12-07]
- 디스크 여유는 2026-12-11 7.6GB, 2026-12-12 6.6GB(사용률 91%), 2026-12-13 7.3GB, 2026-12-14 6.9GB였다. [source: session-drawings-management | as-of: 2026-12-14]
- 백업 가드는 디스크 여유가 3.5GB 아래면 백업을 멈춘다. [source: session-drawings-management | as-of: 2026-12-12]
- 업로드 첨부 파일이 15GB를 차지한다. npm cache(`~/.npm/_cacache`)는 2026-12-07 3.5GB에서 2026-12-12 4.1GB로 늘었다(Claude Code 재설치 영향). [source: session-drawings-management | as-of: 2026-12-12]
- 정리 선택지: `npm cache clean --force`로 약 4GB 확보(안전), journal 정리는 sudo가 필요해 세용님이 tmux hub 창에서 `sudo journalctl --vacuum-size=200M`, 장기 해결은 EBS 볼륨 확장. `/var/lib/mysql`과 syslog·journal 크기는 sudo가 없어 측정하지 못했다. [source: session-drawings-management | as-of: 2026-12-12]
- 결정 대기: 디스크 정리(npm cache) 대 EBS 확장은 2026-12-13까지 결정되지 않았고 아무것도 지우지 않았다. [source: session-drawings-management | as-of: 2026-12-13]
- DB 접근은 `bench --site eclestra mariadb`를 쓴다(예전 비밀번호는 교체됨). 1000행 safe-updates 제한은 `set sql_select_limit=100000;`으로 푼다. [source: session-drawings-management | as-of: 2026-12-14]
- 세션 간 규칙(2026-12-07 기준): 저장소는 `main`, 자기 파일만 명시 경로로 커밋, `git add -A` 금지, `git push origin main`; DB 덤프 `oc_migration/project_before_exxon_01800.sql.gz`와 비밀 파일은 커밋하지 않는다; 커밋 5280f33c / d6e16935로 되돌리거나 체크아웃하지 않는다; 테마 변경 전 eClestra Main에 알린다; 27개 지정 doctype 권한 변경은 Role Permission Manager로만 한다. [source: session-drawings-management | as-of: 2026-12-07]
## restart·reload-doc·migrate 사전 점검 (Formula Library 세션 관찰)
- `bench restart`는 doctype·Page JSON 변경을 DB에 반영하지 않는다; 새 필드가 있는 doctype JSON은 `bench --site eclestra reload-doc <app> <module> doctype <name>`이 필요하다(안 하면 컬럼·인덱스가 안 생기고 그 필드 쓰기가 조용히 버려진다) [source: session-formula-library-part1 | as-of: 2026-11-23]
- `.js`/`.py`만 바뀌고 Page가 이미 `tabPage`에 등록돼 있으면 restart만으로 충분하다 [source: session-formula-library-part1 | as-of: 2026-11-23]
- Frappe v15의 Page 역할은 `tabPage Role`이 아니라 `tabHas Role`(parenttype='Page')에 있어 restart로는 바뀌지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-24]
- restart 전 점검 관행: 대기 중인 `.py`를 `ast.parse`로 검사(import 에러로 전사 500 방지), `git status`/HEAD가 통보한 커밋과 일치하는지, 남의 미커밋 편집분이 함께 올라가지 않는지 확인한다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- `clestra_app/` 패키지 안의 `.py`는 restart 때 로드되므로 임시 스크립트는 scratchpad에 둔다 [source: session-formula-library-part1 | as-of: 2026-11-24]
- erpnext 코어 파일 수정(예: `erpnext/hooks.py`의 /apps 타일 eClestra 로고, 커밋 8f277706)은 erpnext 업데이트 시 되돌아가므로 재적용이 필요하다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- 같은 doctype 폴더가 두 모듈에 있으면 위험하다: `site_check`가 `site_operations/doctype/site_check/`(89필드, DB 정본)와 `clestra_app/doctype/site_check/`(76필드, stale)에 둘 다 있어, 잘못된 모듈로 reload하면 13개 필드가 DB에서 삭제된다; stale JSON의 `modified`가 옛날이라 `import_file`이 건너뛰어 사고가 안 났을 뿐이다(2026-11-26 발견, `git rm` 권고) [source: session-formula-library-part1 | as-of: 2026-11-26]
- `page_js` 훅은 `page.py`의 `get_code_files_via_hooks`→`get_js(path)`로 디스크에서 읽어 `Page.script`에 인라인되므로 `bench build`는 필요 없고 Page 캐시 때문에 `clear-cache`가 핵심이다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- `patches.txt`에 등록됐지만 Patch Log에 기록이 없는 패치는 다음 migrate에서 다시 실행된다; 이미 적용된 패치를 나중에 고쳐도 Patch Log에 있으면 다시 돌지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-26]
- `feedback_channel/server.py`는 bench 프로세스가 아니라 각 Claude 세션의 자식 MCP 프로세스라, `bench restart`·`clear-cache`로 반영되지 않고 각 세션이 MCP 연결을 다시 맺어야 적용된다(2026-11-27 기준 11개 가동) [source: session-formula-library-part1 | as-of: 2026-11-27]
- DocType `allow_copy: 1`은 실제 라벨이 "Hide Copy"라 1이면 Duplicate 메뉴를 숨긴다; `in_create: 1`은 UI 전용이라 서버 insert는 막지 않는다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- DocType JSON의 `roles: []`(Page)는 "제한 없음"이라 Desk 접근자 전원이 볼 수 있다 [source: session-formula-library-part1 | as-of: 2026-11-26]
## Formula Library 세션 재시작 절차 (part2, 2026-11-30~12-04)
- 절차: gunicorn 시작 시각보다 새 `.py` 목록 확인·컴파일 → RQ 워커(4개) idle 확인 → 동료 세션(PBM, Sales Order, Quotation, eClestra Main, Project & Project Group, QR; 12-04에는 Account 포함) 사전 통보 → 3분 대기 → `bench restart` → ping과 Error Log 확인 [source: session-formula-library-part2 | as-of: 2026-12-04]
- ping 확인은 8000번 포트에 `Host: eclestra` 헤더로 `/api/method/ping`을 부른다; FL 세션 기록으로는 :8000에 `Host: eclestra.com`을 주면 404가 난다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-11-30 02:52 UTC FL 세션이 6개 세션 동의 뒤 `bench restart`로 `api/formula_helper.py` 하나를 반영했다(직전 gunicorn 시작 02:11:34 UTC, restart 뒤 Error Log 0) [source: session-formula-library-part2 | as-of: 2026-11-30]
- 동료 세션들의 확인 방식 예: Project 세션은 gunicorn 시작 뒤 바뀐 미커밋 파일과 그 뒤 커밋을, eClestra Main은 RQ 워커 4개 idle·migrate/build/backup 프로세스 없음을, Quotation 세션은 HEAD와 작업트리 버전으로 수식 270건의 변수 카탈로그를 비교해 차이 0을 확인했다 [source: session-formula-library-part2 | as-of: 2026-11-30]
- 2026-12-04 FL 세션 restart 두 번: 11:24 KST(`has_any`), 약 12:05 KST(검토 기능); 둘 다 3분 대기 중 이의 없음, ping 200, Error Log 0 [source: session-formula-library-part2 | as-of: 2026-12-04]
- 재시작 통보 형태는 2026-11-30~12-01에는 `bench restart`(웹+워커)·`bench restart --web`(웹·socketio만)이 많았고, 2026-12-02부터는 gunicorn HUP(웹 워커만 무중단 재적재) 통보가 대부분이다 [source: session-formula-library-part2 | as-of: 2026-12-15]
- 통보 쪽이 "막을 일이 없으면 답하지 않아도 된다"고 하면 FL 세션은 미커밋 파일·돌리는 작업이 없을 때 회신하지 않는다 [source: session-formula-library-part2 | as-of: 2026-12-01]
- PBM 메모리 시험(dry run) 방식: `frappe.get_doc("Project Billing Master", name)` 후 `_mark_sales_order_billing_started`, `frappe.db.commit`, `frappe.log_error`, `frappe.enqueue`를 no-op으로 막고 `get_sub_assembly_items(selected_po_items=json)` 실행, `detail_bom_items`를 읽은 뒤 `frappe.db.rollback()` [source: session-formula-library-part2 | as-of: 2026-12-04]
- 2026-12-03 hooks.py 빈 파일 사고 때 FL 세션은 Formula Library 영향이 없음을 확인하고, 인쇄 오류 11건(`'get_print_image' is undefined`)을 Main 세션에 알렸다 [source: session-formula-library-part2 | as-of: 2026-12-04]

## Account 세션 관찰 (2026-12-02 ~ 12-15)
- `bench new-app`은 라이브 웹·워커를 재시작하고 `sites/apps.txt` 순서를 바꾼다; 2026-12-02 02:00 UTC 실제로 예고 없는 재시작이 났고 다른 세션의 미커밋 파이썬(`zebra_print.py` 등)이 함께 반영됐다. 이후 규칙: 앱 생성·설치 명령도 재시작처럼 사전 통보한다. [source: session-account | as-of: 2026-12-02]
- 웹 무중단 반영 절차(Account 세션): 8000번 포트 gunicorn master에 `kill -HUP`을 보내고 약 25~28초 뒤 `Host: eclestra.com` 헤더로 /login 200을 확인한다; 다른 세션에 사전 통보한다. [source: session-account | as-of: 2026-12-03]
- 새 앱의 doctype·report·page는 `reload-doc`으로 개별 반영해 migrate를 피했다; 앱 설치 때는 새 앱 doctype만 동기화했다(설치 전 14개 세션 통보, 캐시 비우기). [source: session-account | as-of: 2026-12-02]
- Error Log 테이블은 MyISAM이라 rollback되지 않으므로 rollback식 자체 점검에서는 `frappe.log_error`를 무력화한다; mariadb에서 삭제할 때는 `SET SQL_SAFE_UPDATES=0`이 필요하다. [source: session-account | as-of: 2026-12-02]
- 앱 번역 파일(ko.csv)은 사이트 전체에 적용되고 마지막 앱이 덮어쓰므로, 다른 앱에 있는 키나 일반 단어는 문맥 번역으로만 넣는다. [source: session-account | as-of: 2026-12-02]
- 2026-12-03 git 규칙(eClestra Main이 세용님 요청으로 전달): 자기 파일만 경로를 지정해 커밋(`git commit -- <paths>`, `git add -A` 금지), 데이터 덤프·비밀값 파일 제외, `index.lock`이 있으면 잠시 뒤 재시도, 푸시가 거절되면 rebase하지 말고 세용님께 알린다. 당시 원격 브랜치는 `zone-child-table-migration`, Photo 세션이 05:1x UTC에 `ea6f416f`까지 올렸다. [source: session-account | as-of: 2026-12-03]
- 2026-12-07 bench 저장소가 같은 커밋(`7e10f1d7`)에서 브랜치만 `main`으로 바뀌었고 GitHub main도 그 커밋까지 푸시되어 origin/main을 추적한다. [source: session-account | as-of: 2026-12-07]
- 2026-12-03 주인 불명 미커밋 파일: 12-02 02:24 UTC에 한꺼번에 export된 워크스페이스 JSON 36개(erpnext·frappe·hrms·clestra; 세용님이 사이드바에서 Accounting KR 위치를 옮긴 결과로 보임), `site_check.json`, `po` 인쇄 서식 폴더, `project_before_exxon_01800.sql.gz`. [source: session-account | as-of: 2026-12-03]
- 2026-12-03 hooks.py 빈 파일 사고(eClestra Main 보고): 파일을 다시 쓰는 스크립트가 읽기 전에 먼저 비워 14:39:33~14:40:35 KST 동안 clestra `hooks.py`가 빈 파일이었다; 백업(커밋본 + 6줄)으로 되살리고 14:40:39 캐시 재생성(doc_events 33개 정상); 빈 hooks가 공유 캐시에 있던 시간 약 30초(14:40:05~39), 그동안 CSO·PBM·Project·Item 저장 없음; 이후 `supervisorctl restart frappe-bench-workers:*`(long·short·schedule). accounting_kr 앱 hooks는 영향 없음. [source: session-account | as-of: 2026-12-03]
- 다른 세션의 재시작·HUP 통보에 대해 Account 세션은 자기 미커밋·고치다 만 .py가 있는지만 확인하고, 막을 일이 없으면 회신하지 않는다. [source: session-account | as-of: 2026-12-03]
- `bench console`은 heredoc를 stdin으로 주면 출력이 깨지고 첫 출력 줄을 삼킨다; `echo "exec(open('<file>').read(), globals())" | bench --site eclestra console` 방식을 쓴다 [source: session-formula-library-part1 | as-of: 2026-11-24]
- MariaDB에서 `condition`은 예약어라 `Condition Formula Detail` 조회 때 백틱으로 감싼다 [source: session-formula-library-part1 | as-of: 2026-11-24]
- `bench reload-doc` 인자는 `MODULE DOCTYPE DOCNAME` 3개다(예: `bench --site eclestra reload-doc clestra_app doctype formula_library`); `bench console`의 cwd는 `sites/`라 스크립트 경로는 절대경로로 쓴다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- 권한 정본: 2026-11-27 기준 47개 doctype이 Custom DocPerm을 정본으로 쓰며 표준 Permissions 탭(JSON)은 효과가 없고 자동 병합도 없다; 권한 수정은 `/app/permission-manager`로만 한다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- reload-doc/migrate 전에는 `git status`와 DB↔JSON 필드 diff를 본다: JSON에 없는 필드는 DB에서 삭제된다 [source: session-formula-library-part1 | as-of: 2026-11-27]
- `frappe.flags.mute_messages`를 켜면 `msgprint`가 억제된다(일괄 재저장 시 메시지 숨김에 사용) [source: session-formula-library-part1 | as-of: 2026-11-27]
- 미커밋 상태로 배포된 코드는 다른 세션의 restart에 함께 실리고 누가 `git checkout`/`stash`하면 사라지므로, restart 승인 회신에 checkout/stash 제외를 요청하거나 빨리 커밋한다 [source: session-formula-library-part1 | as-of: 2026-11-30]
- [[doctype-clestra-sales-order]]는 2026-07-03에 18필드가 사라졌다 복원된 전례가 있어 "JSON이 정본"으로 관리하며, 2026-11-24 JSON 206 = HEAD 206 = DB 206으로 확인됐다 [source: session-formula-library-part1 | as-of: 2026-11-24]
- 2026-11 DB 비밀번호 교체 뒤 `bench --site eclestra execute frappe.db.get_single_value --args '["System Settings","country"]'`로 DB 접근을 재확인했다(결과 "Korea, Republic of") [source: session-formula-library-part1 | as-of: 2026-11-24]

## eClestra Main 세션 운영 지식 (2026-12)
- 사이트는 Frappe v15, developer_mode=1이고 폼 JS는 바로 반영된다; gunicorn은 `--preload`이며 master(`pgrep -o -f "gunicorn.*frappe.app"`)에 HUP하면 지연 import되는 doctype 컨트롤러 변경이 반영된다 [source: session-eclestra-main | as-of: 2026-12-03]
- `extend_bootinfo` 훅은 bootinfo 캐시 뒤 매 페이지 로딩마다 돌고, `boot_session`은 `bootinfo.changelog_feed`가 정해지기 전에 돌아 거기서 바꾼 값은 덮어써진다 [source: session-eclestra-main | as-of: 2026-12-03]
- developer mode의 DocType 이름 변경(`rename_doc`)은 폴더 이동·테이블 이름·Link options·Comment·File·Print Format doc_type은 고치지만, 다른 파일의 import 경로·JS frappe.call 경로·hooks 경로·Scheduled Job Type.method·Property Setter 값·워크스페이스 JSON은 고치지 않는다 [source: session-eclestra-main | as-of: 2026-12-03]
- `rename_doc`은 옮긴 .py에서 scrub(옛 이름)을 무조건 바꿔 fieldname까지 건드리고, `before_rename`은 Administrator가 필요하다 [source: session-eclestra-main | as-of: 2026-12-03]
- 예약 작업은 migrate 없이 Scheduled Job Type 레코드를 손으로 넣어 등록한다 [source: session-eclestra-main | as-of: 2026-12-03]
- Email Queue에서 retry < 3인 Not Sent 항목은 queue.flush("All", 약 4분마다)가 다시 보낸다 [source: session-eclestra-main | as-of: 2026-12-03]
- 워크스페이스 `hide_custom=1`이면 자동 "Custom Documents" 카드가 사라지고, 바로가기의 stats_filter는 누를 때 route_options가 된다 [source: session-eclestra-main | as-of: 2026-12-03]

## 2026-12-03 hooks.py 빈 파일 사고 (eClestra Main 원인 보고)
- 원인: Operation Meeting → Monthly Business Review 이름 변경 중 파일 속 경로를 바꾸는 스크립트가 `open(p,"w").write(open(p).read()...)` 형태라 읽기 전에 파일을 비워, hooks.py와 team_monthly_report.py가 14:39:33 KST에 0바이트가 됐다 [source: session-eclestra-main | as-of: 2026-12-03]
- 영향: 14:40:02~14:40:35 KST(33초) 사이트가 clestra 기능(자동 처리, 권한 규칙, 화면 추가 기능) 없이 돌았고, 요청 13건, 저장 0건, getdoc 500 오류 1건(Administrator 화면), BMP 메일 11통 실패(jinja get_print_image undefined) [source: session-eclestra-main | as-of: 2026-12-03]
- 복구: 몇 분 전 떠 둔 백업으로 두 파일을 경로 치환해 되살리고 HUP, `frappe.clear_cache()`, `supervisorctl restart 'frappe-bench-workers:*'`; 실패 메일은 자동 재시도로 모두 발송됐다(마지막 1통은 같은 날 저녁) [source: session-eclestra-main | as-of: 2026-12-03]
- 재발 방지: 이 실수 유형과 안전한 방법(백업, 크기 확인, 그 뒤에 재시작)을 공용 메모리 `feedback_truncate_on_rewrite.md`에 적었다 [source: session-eclestra-main | as-of: 2026-12-03]
- 복구 뒤 hooks.py는 27,103바이트(커밋 대비 +6줄: 09:00 send_reminders cron과 extend_bootinfo)였고, team_monthly_report.py는 10,767바이트였다 [source: session-eclestra-main | as-of: 2026-12-03]
- 다른 세션의 재시작 통보를 받으면 재시작이 디스크의 미커밋 파일도 함께 반영하므로, 자기 파일이 온전한지(크기·문법 검사) 먼저 확인하고 막을 이유가 없으면 답하지 않는다 [source: session-eclestra-main | as-of: 2026-12-03]

## One Clestra 세션 관찰 (2026-12-01 ~ 12-15)
- metadata lock 함정: ALTER는 열린 트랜잭션을 기다리고 뒤 쿼리가 그 뒤에 줄을 선다; 안전 순서는 `set session lock_wait_timeout = 5` → `frappe.db.updatedb(dt, Meta(frappe.get_doc(json)))` → `frappe.reload_doc(..., force=True)` → `clear_cache` → commit(`deploy_schema.py`). [source: session-one-clestra | as-of: 2026-12-01]
- 스키마 되돌리기는 `frappe.modules.import_file.import_file_by_path(path, force=True)`; 긴 루프는 쿼리마다 commit하고 다운로드 중에 트랜잭션을 잡고 있지 않는다. [source: session-one-clestra | as-of: 2026-12-01]
- 컨트롤러 변경은 웹 재시작이 필요하고 RQ 워커는 job마다 fork한다; `bench restart --web`은 socketio(Node 22)도 재시작한다; nvm 기본값(Node 18)은 바꾸지 않는다; 새 cron은 Scheduled Job Type 행이 있어야 돈다. [source: session-one-clestra | as-of: 2026-12-01]
- 로그 시간대: `logs/worker.log`·worker.error.log는 UTC(04:00 KST = 전날 19:00 UTC), Scheduled Job Log의 creation은 KST, nginx access log(`/var/log/nginx/access.log`, referer 포함)는 UTC, gunicorn 이벤트는 `logs/web.error.log`. [source: session-one-clestra | as-of: 2026-12-05]
- worker.log 회전이 고르지 않아 요약 줄이 `worker.log`, `.1`~`.3`에 흩어지고 `.4`는 옛 52MB 파일이다; grep은 모든 파일과 UTC 날짜로 한다. [source: session-one-clestra | as-of: 2026-12-14]
- 재시작 통보 점검(One Clestra 세션): hooks.py 줄 수·수정 시각, SO Scan 권한 훅 2개·함수 2개 grep, hooks.py·so_scan.py `ast.parse`, 담당 경로 `git status`, 최근 30분 바뀐 .py와 미커밋 .py 문법 검사; hooks.py 내용이 바뀌었으면 diff가 가리키는 함수가 실제로 있는지 확인한다. [source: session-one-clestra | as-of: 2026-12-14]
- hooks.py의 mode만 바뀐 diff(100644→100755)는 정상으로 본다. [source: session-one-clestra | as-of: 2026-12-14]
- `config/nginx.conf`는 git으로 관리되며 `/etc/nginx/conf.d/frappe-bench.conf`가 이 파일을 가리키는 심볼릭 링크다; 세션이 편집할 수 있지만 적용은 `sudo nginx -t && sudo systemctl reload nginx`가 필요하다. [source: session-one-clestra | as-of: 2026-12-14]
- `! sudo ...`(Claude 프롬프트)는 TTY가 없어 실패하므로 sudo 명령은 사용자가 tmux `hub` 창·새 tmux 창(`Ctrl-b`, `c`)·SSH 터미널에서 실행한다. [source: session-one-clestra | as-of: 2026-12-01]
- 작업 트리가 공유되므로 내 커밋을 푸시하면 다른 세션의 로컬 커밋도 함께 올라간다; 푸시는 `git push origin main`. [source: session-one-clestra | as-of: 2026-12-14]
- 2026-12-02 11:24 KST Administrator 이름으로 워크스페이스가 한꺼번에 다시 저장되며 JSON 파일이 생겼다; One Clestra 세션은 12-03에 36개, 12-07에 40개(ERPNext·HR 메뉴 포함)로 보고했고, Main 세션은 세용님의 사이드바 순서 변경으로 보고 커밋 여부를 세용님께 남겼다. [source: session-one-clestra | as-of: 2026-12-07]
- One Clestra 세션 권고: 그 일괄 저장이 세용님의 사이드바 정리 결과라면 워크스페이스 JSON을 세션별로 나누지 말고 한 번에 커밋하는 것이 맞다; 12-02 같은 저장으로 'eClestra Wiki' 워크스페이스도 11:24:06에 바뀌었다. [source: session-one-clestra | as-of: 2026-12-03]
- 그중 'One Clestra' 워크스페이스(모듈 One Clestra, public, 바로가기 1개 "One Clestra SO")는 12-07 Sales Order 세션의 바로가기 커밋 daf37198로 함께 커밋됐다. [source: session-one-clestra | as-of: 2026-12-07]
- `oc_migration` 폴더의 DB 덤프(09-21)는 덤프라서 커밋하지 않으며 주인은 확인되지 않았다. [source: session-one-clestra | as-of: 2026-12-03]
- 공용 `utils/clea.py`는 12-03 Main 세션이 만들고 미커밋이었다가, One Clestra 세션의 지적 뒤 12-07 커밋 fc2dda54로 main에 푸시됐다. [source: session-one-clestra | as-of: 2026-12-07]
- hooks.py는 2026-12-03 555줄(미커밋 +6줄: MBR 09:00 cron, What's New `extend_bootinfo`), 2026-12-14 점검 때 565줄(수정 시각 2026-12-10 15:14:31 KST)이었다. [source: session-one-clestra | as-of: 2026-12-14]
- 2026-12-15 Wiki 세션이 비공개 지식 베이스(wiki-kb)를 System Manager에게만 보이게 하며 hooks.py에 한 줄과 새 파일 하나를 더했다. [source: session-one-clestra | as-of: 2026-12-15]
- 규칙(2026-12-04부터 상시): `open(p,"w").write(open(p).read()...)`로 파일을 다시 쓰지 않는다; 먼저 읽고 백업한 뒤 재시작 전에 `wc -c`와 py_compile로 확인한다 [source: session-eclestra-main | as-of: 2026-12-04]
- .py 변경 반영은 `kill -HUP $(pgrep -o -f "gunicorn.*frappe.app")`(먼저 다른 세션에 통보), 확인은 `/api/method/ping`; Query Report JS는 디스크에서 읽어 강력 새로고침이면 된다 [source: session-eclestra-main | as-of: 2026-12-09]
- Query Report 칸 바로 편집 방식: 열에 `"editable": 1`, `get_datatable_options`가 `getEditor`를 돌려주고 editor는 `{initValue,getValue,setValue}`이며 setValue가 서버 메서드를 `frappe.xcall`한 뒤 `frappe.query_report.refresh()`; `false`를 돌려주면 편집 불가 칸 [source: session-eclestra-main | as-of: 2026-12-09]
- 새 doctype은 JSON을 직접 쓰고 `bench execute`로 `frappe.reload_doc('clestra_app','doctype',name)`해 만든다; 스키마 작업은 Administrator, 데이터 쓰기는 Clea로 한다 [source: session-eclestra-main | as-of: 2026-12-04]
- `bench console`에 여러 줄 스크립트는 `echo "exec(open(p).read(), {'__name__':'x'})" | bench --site eclestra console`처럼 공유 namespace로 실행해야 list comprehension NameError가 안 난다 [source: session-eclestra-main | as-of: 2026-12-04]
- 워크스페이스는 developer mode에서 Workspace 문서를 (Clea로) 저장하면 JSON 파일로 내보내진다 [source: session-eclestra-main | as-of: 2026-12-04]
- 부분 파일 커밋은 임시 인덱스(GIT_INDEX_FILE) → commit-tree → update-ref CAS → 실제 인덱스 reset 방식으로 했다 [source: session-eclestra-main | as-of: 2026-12-09]

## Git 브랜치 정리 (eClestra Main, 2026-12-07)
- 2026-12-07 기준 GitHub `origin/main`은 04-23 상태로 멈춰 있었고, 서버 `main`은 05-15 커밋에서 멈춰 GitHub보다 16개 앞서 있었으며, 모든 세션은 작업 브랜치 `zone-child-table-migration`에 커밋해 main보다 674개 앞서 있었다(작업 브랜치는 GitHub에 push됨) [source: session-eclestra-main | as-of: 2026-12-07]
- 2026-12-07 [[seyong]] 지시로 서버 작업 브랜치를 `main`으로 바꾸고(같은 커밋이라 파일 변화 없음) GitHub main을 a5943113까지 올렸다; `zone-child-table-migration`은 남겨 두되 더 커밋하지 않는다 [source: session-eclestra-main | as-of: 2026-12-07]
- 같은 날 서버의 세션 14개에 "자기 파일만 경로를 지정해 커밋하고 `git push origin main`으로 올리라"고 알렸고, 클라우드 세션 3개와 메시지를 받지 않는 원격 세션 1개에는 보내지 않았다 [source: session-eclestra-main | as-of: 2026-12-07]
- 여러 세션이 같이 고친 파일(hooks.py, 워크스페이스 파일)은 자기 부분만 커밋하고 다른 세션 부분은 남겨 둔다 [source: session-eclestra-main | as-of: 2026-12-07]
- 2026-12-02 11:24에 워크스페이스 40개가 Administrator로 한꺼번에 저장된 변경(사이드바 순서 sequence_id, 세용님이 화면에서 바꾼 것으로 추정)은 2026-12-07 세용님 지시로 커밋 `5f810791`에 들어갔다(35개, Selling·Manufacturing·Site Operation 3개는 순서 값만) [source: session-eclestra-main | as-of: 2026-12-07]
- 그 커밋으로 운영 화면 상태가 파일에 반영됐다: Home에 Feedback 바로가기와 SO Update Notice 블록, Projects에 Project Photos 바로가기, Accounting 워크스페이스 사이드바 재표시, Shift & Attendance에서 Roster 바로가기·Shift Schedule 링크 2개 제외, One Clestra·CRM 워크스페이스 첫 파일화 [source: session-eclestra-main | as-of: 2026-12-07]
## 재시작 방법·사고 확인 (session-project, 2026-12-03)
- 수정된 모듈 반영용 전체 재시작은 `supervisorctl restart frappe-bench-web:frappe-bench-frappe-web frappe-bench-workers:`로 sudo 없이 할 수 있다(sudo는 비밀번호 필요). 그 전에 모든 로컬 세션에 약 3분 전 통보하고, 재시작 뒤 `/api/method/ping`으로 확인한다 [source: session-project | as-of: 2026-12-03]
- `--preload` gunicorn에서 HUP는 이미 import된 수정 모듈을 다시 읽지 않을 수 있고(새 파일은 읽힘) 백그라운드 워커는 다시 띄우지 않는다 [source: session-project | as-of: 2026-12-03]
- 사이트는 developer_mode=1이라 폼·페이지 JS는 바로 반영되고 Python은 재시작이 필요하다 [source: session-project | as-of: 2026-12-03]
- 2026-12-03 hooks.py 빈 파일 사고(Main 스크립트가 다시 쓰기 전에 비움, 14:39:33~14:40:35 KST): Project 세션 확인 결과 14:39~14:41에 Project·Project Group·Sales Order·Design Request·PBM·Item 수정 0건, 복구 뒤 doc_events 33개와 Project 규칙(계약번호 잠금·MPR 변경 차단·이름 자동 변경) 정상, 워커 재시작은 14:42:03에 실제로 이뤄졌다; 복구된 clestra hooks.py는 555줄 [source: session-project | as-of: 2026-12-03]
- 2026-12-03 Operation Meeting→Monthly Business Review 이름 변경 때 Project 세션이 hooks.py 388행 매일 09시 알림의 옛 폴더 경로(`operation_meeting`)와 옛 문자열이 남은 파일들을 Main에 알렸고, Main이 고쳤다(새 폴더 `monthly_business_review`) [source: session-project | as-of: 2026-12-03]
- 미커밋으로 남은 남의 파일(2026-12-03): 워크스페이스 JSON 36개, `site_check.json`, `erpnext/buying/print_format/po/`, `oc_migration/project_before_exxon_01800.sql.gz`(9월 21일자 Project 테이블 덤프, DB 덤프라 커밋 대상 아님) [source: session-project | as-of: 2026-12-03]

## Quotation 세션 관찰 (2026-11-30 ~ 12-15)
- 공유 파일(hooks.py 등)의 일부만 커밋하는 안전한 방법: `git show HEAD:<file>`에 자기 줄만 정확 일치 치환으로 넣고(각 앵커가 한 번만 나오는지 확인) → `git hash-object -w --stdin` → `git update-index --cacheinfo mode,blob,path` → `git show :<file>`을 파싱하고 `git diff --cached`로 남의 줄이 없는지 확인 → 경로 없이 `git commit`. 작업 트리는 건드리지 않는다. [source: session-quotation | as-of: 2026-11-30]
- 사고(2026-11-30): eClestra Main이 hooks.py 일부만 커밋하다가 중간 커밋 5280f33c, d6e16935에 195행 SyntaxError가 있는 hooks.py가 들어갔고 5d2e48fa에서 고쳐졌다. 재발 방지로 부분 커밋 때 커밋될 내용의 문법도 확인한다. [source: session-quotation | as-of: 2026-11-30]
- 규칙: hooks.py를 checkout·stash·restore·revert하지 않고 SO Scan 훅을 지우지 않는다. SO Scan은 `company.ignore_user_permissions=1`이라 훅이 없으면 SO Scan 읽기 권한자 모두가 모든 파일을 본다. [source: session-quotation | as-of: 2026-11-30]
- developer_mode=1에서 RQ 워커는 작업마다 fork해 새 코드와 hooks를 재시작 없이 읽는다(PCS 훅 probe 작업으로 확인). [source: session-quotation | as-of: 2026-11-30]
- DB 시계는 UTC이고 `creation`은 KST라, Error Log는 SQL `now()`가 아니라 `now_datetime()`으로 거른다. 이 혼동으로 오류 오경보가 난 적이 있다. [source: session-quotation | as-of: 2026-11-30]
- Custom DocPerm이 한 줄이라도 있으면 그 doctype의 표준 DocPerm은 무시된다. Role Permission Manager의 `permission_manager.add/update`는 먼저 `setup_custom_perms`로 표준 행을 복사하지만, Custom DocPerm을 직접 insert하면 System Manager 줄이 빠진다. [source: session-quotation | as-of: 2026-11-30]
- 정기 DB 백업은 cron이 06:00 UTC(15:00 KST)에 `clestra_backup.sh`(mariadb-dump)로 돈다. 웹·socketio와 별개 프로세스라 `restart --web`으로 끊기지 않지만, 백업 중에는 reload-doc·migrate 같은 테이블 구조 변경을 하지 않는다. [source: session-quotation | as-of: 2026-11-30]
- 2026-11-23 Raven 설치 때 사이트가 500 오류를 냈다. 새 앱 설치 전에는 `clear-cache`를 권한다(캐시가 남으면 새 doctype 저장 때 오류 가능). [source: session-quotation | as-of: 2026-12-02]
- 사고(2026-12-02 11:00 KST): Account 세션이 새 앱 `accounting_kr`을 만들다 예고 없이 웹과 워커를 재시작했다. 견적·PCS에는 미커밋 Python이 없어 영향이 없었다. [source: session-quotation | as-of: 2026-12-02]
- 2026-12-02 11:24 KST 회계 메뉴가 사이드바 14번째에 추가되면서 공개 워크스페이스 약 40개 순서가 다시 매겨졌고, 개발자 모드라 frappe·erpnext·hrms 워크스페이스 파일 30여 개와 clestra 워크스페이스 파일이 미커밋으로 바뀌었다. 그대로 두면 다음 `bench update` 때 충돌·덮어쓰기 위험이 있고, 되돌린 뒤 `bench migrate`하면 사이드바 순서도 돌아간다. [source: session-quotation | as-of: 2026-12-02]
- 2026-12-02 accounting_kr 앱 반영 때 11:00 KST 웹 시작 뒤 바뀐 `.py`는 123개였다. [source: session-quotation | as-of: 2026-12-02]
- headless UI 시험: `bench browse` + playwright, 스크립트는 scratchpad 하위 폴더에 둔다. 재시작 전에는 `page.route`로 PCS 요청만 가로채 새 `pcs.py`로 답하고(`contextvars.copy_context().run`), `savedocs`를 막고 모두 롤백한다. [source: session-quotation | as-of: 2026-11-30]
- `flt(x, 0)`은 사이트 반올림 설정을 읽어 DB 연결이 없으면 0을 돌려준다(단위 테스트는 사이트에 연결). [source: session-quotation | as-of: 2026-11-30]
- gunicorn HUP 뒤에는 master의 lstart가 바뀌지 않으므로, Quotation 세션은 "마지막 웹 시작" 대신 마지막 재시작 통보 시각을 기준으로 바뀐 `.py`를 본다. [source: session-quotation | as-of: 2026-12-02]
- 새 앱 설치 순서: editable pip `.pth`가 프로세스 시작 전에 있어야 하고, install-app 전에 clear-cache를 한다(오래된 `app_modules` 캐시). [source: session-quotation | as-of: 2026-12-02]
- 개발자 모드에서 공개 워크스페이스를 저장하거나 순서를 바꾸면 코어 앱을 포함한 앱 폴더로 JSON이 내보내진다. [source: session-quotation | as-of: 2026-12-02]
- 다른 세션의 재시작·HUP 통보마다 Quotation 세션이 보는 것: 마지막 웹 시작(또는 마지막 통보) 뒤 바뀐 `.py`와 문법, hooks.py diff·문법·중복 키, 반드시 있어야 할 훅(PCS on_source_change, SO Scan 권한 훅, 테마 v2 CSS, User block_company_change, extend_bootinfo, additional_timeline_content; grep 9개), 견적 폴더 git status, `X-Frappe-Site-Name: eclestra` 헤더 ping, boot·timeline 훅은 읽기 전용 dry-run. [source: session-quotation | as-of: 2026-12-09]
- 매 페이지 로딩마다 도는 훅(extend_bootinfo: desk 로딩마다, additional_timeline_content: Project 폼마다)은 예외가 나면 화면이 깨지므로 HUP 전에 읽기 전용으로 dry-run한다(12-09 `whats_new.boot_feed` 4개 언어, `project_dashboard.get_timeline` 최근 프로젝트 5건 OK). [source: session-quotation | as-of: 2026-12-09]
- 2026-12-15 Wiki 세션이 웹 페이지 요청마다 도는 `page_renderer` 훅 한 줄(비공개 지식 베이스 `wiki-kb/sources`, 관리자 전용)을 더하기 전, Quotation 세션이 홈·로그인·포장 화면·공개 위키·`app/pcs` 등 6곳을 손님과 관리자로 dry-run해 오류 없음을 확인했다(ping 200, 필수 훅 9개 유지). [source: session-quotation | as-of: 2026-12-15]
- 재시작 통보는 사용자 규칙이라 동료 세션끼리 합의로 완화하지 않는다. [source: session-quotation | as-of: 2026-12-09]
- hooks.py가 빈 동안 뜬 워커는 빈 모듈을 캐시하므로, 빈 파일 사고 뒤에는 프로세스 시작 시각을 사고 시간대와 대조하고 새 프로세스에서 `get_hooks`로 실제 설정을 확인한다(2026-12-03 사고: 워커는 복구 뒤 시작, 새 프로세스 캐시 정상). [source: session-quotation | as-of: 2026-12-09]
- 점검 명령 주의: ping은 `X-Frappe-Site-Name: eclestra` 헤더가 없으면 404가 난다; `find -newermt "... UTC"`는 UTC 접미사를 잘못 읽어 아무것도 안 나오므로 `-mmin`이나 접미사 없는 시각을 쓴다(서버는 UTC); User Permission 조회는 `parent`가 아니라 `user` 열을 쓴다. [source: session-quotation | as-of: 2026-12-09]

## 변경 이력 (repo-git-log-part2)
- 8df10673: supervisor의 socketio만 Node 22.23.4로 바꿨다 — CVE-2026-111497(Brotli) 보완, Node 18은 지원이 끝나 수정판이 없다; nvm 기본(18)은 그대로(bench build·yarn·claude용), v14.21.3 삭제로 끊긴 Procfile·systemd의 socketio 경로도 맞췄다 [source: repo-git-log-part2 | as-of: 2026-10-25]
- ce117cc3: DB 비밀번호가 평문으로 든 Claude 설정(.claude/settings.json)의 allow 규칙 17개를 삭제했고 비밀번호는 같은 날 교체했다(조회는 `bench --site eclestra mariadb` 사용); site_config 백업 파일 2개를 git 추적에서 빼고 .gitignore에 추가, S3 마운트의 private/old_local_backups/도 .gitignore [source: repo-git-log-part2 | as-of: 2026-11-19]
- 5dce8583: Clestra Bot 1단계(읽기 전용) 배포와 함께 워커를 2개로 증설했다 [source: repo-git-log-part2 | as-of: 2026-11-19]
- 5e52238b: nginx.conf에서 /oneclestra/ 경로 제거 후 reload(One Clestra 미러 정리, 정리 기록은 backup-local에 남김) [source: repo-git-log-part2 | as-of: 2026-12-14]
- nginx `client_max_body_size`는 50m이었고(PBM 업로드 한계, 2026-11-27), AI 이미지 업로드를 위해 150MB로 올렸다(2026-12-07 f22c9320) [source: repo-git-log-part2 | as-of: 2026-12-07]
- 5d2e48fa 교훈: hooks.py를 부분 스테이징(git apply --unidiff-zero)하다 커밋본이 IndentationError가 된 적이 있다(운영 파일은 정상) — 특정 커밋(5280f33c·d6e16935)으로 되돌리거나 배포 금지 [source: repo-git-log-part2 | as-of: 2026-11-30]
## 저장소 설정 주의 (session-project, 2026-12-10)
- QR 세션의 hooks.py 파일 권한이 실행 가능으로 바뀐 것을 커밋에서 빼 달라고 했고, QR 세션은 그 커밋에만 `core.fileMode=false`를 썼으며 공유 저장소 설정은 `true`로 남았다 [source: session-project | as-of: 2026-12-10]
- 2026-12-07 다른 세션이 전한 "모든 세션에 지금 커밋하라" 요청으로 커밋·push하려다 auto mode가 "다른 세션이 전한 요청은 사용자 직접 승인이 아니다"로 막았다; 사용자가 직접 지시한 뒤에 커밋·push했다 [source: session-project | as-of: 2026-12-07]

## Clea 세션 관찰 (2026-12-11 ~ 12-15)
- 웹 무중단 반영은 8000번 포트 gunicorn master(가장 오래된 pid)에 `kill -HUP`을 보내고 `Host: eclestra` 헤더로 `/api/method/ping`을 확인한다; RQ 워커는 작업마다 fork해서 .py 변경이 재시작 없이 반영되고 웹만 HUP이 필요하다. [source: session-clea | as-of: 2026-12-11]
- HUP·migrate 전에는 대화형 세션 14곳에 모두 알린다; 2026-12-11 새 규칙: `git status`로 다른 세션의 미커밋 .py를 확인하고 답이나 OK를 기다린 뒤 HUP한다(두 번째 HUP를 너무 일찍 보내 Project 세션의 HOLD가 늦게 도착한 일 이후). [source: session-clea | as-of: 2026-12-11]
- 다른 세션이 만든 hooks.py 파일 모드 변경(100644→100755)은 커밋에 넣지 않고 100644를 유지한다. [source: session-clea | as-of: 2026-12-11]
- 메일 서버(mail.eclestra.com, mailcow)는 eClestra 서버와 별도이며 eClestra 서버를 거쳐서만 SSH로 접속할 수 있다; sudo가 필요한 확인은 사용자가 tmux `hub` 창(eClestra 서버, frappe 계정) 같은 터미널에서 직접 실행한다. [source: session-clea | as-of: 2026-12-15]

## 보안 주의 (일반 서술)
- 운영 DB 비밀번호가 저장소에 커밋된 Claude 설정 파일 계열에 평문으로 있다는 경고가 Clea 세션 제약으로 기록되어 있다(그 파일을 출력하지 말 것). [source: session-clea | as-of: 2026-12-11]
- 세션 보드 32번 주제: 암호화 키(encryption_key)가 GitHub 이력에 남아 있고 교체되지 않았다(On Hold). [source: session-clea | as-of: 2026-12-11]
- 메일함 관리자 비밀번호는 메일 서버의 root 전용 파일에 보관되어 있으며, 비밀번호는 채팅에 붙이지 말고 로그인 화면에 직접 넣도록 안내한다. [source: session-clea | as-of: 2026-12-15]
## HUP 전 미커밋 코드 확인 사건 (2026-12-11)
- 2026-12-11 Clea 세션의 HUP에 Sales Order 세션의 승인 전 미커밋 수정(FB-00359, 같은 프로젝트 안 SO 복제 시 DHS를 새로 복사하지 않고 원래 것을 씀)이 함께 올라갈 뻔해 Project 세션이 보류를 요청했으나 이미 HUP가 끝나 있었다; 직후 사용자가 FB-00359·FB-00360을 승인했고 commit 3a4f7c86과 운영 파일이 같음을 확인했다 [source: session-project | as-of: 2026-12-11]
- 이 일 뒤 Clea 세션은 HUP 전에 다른 세션의 미커밋 .py가 있는지 보고 그 세션의 OK를 받겠다는 규칙을 공유 메모리에 적었다 [source: session-project | as-of: 2026-12-11]
- Integrations는 Frappe 기본 워크스페이스라 DB에서 링크를 더하면 Frappe 업데이트 때 덮어써질 수 있다(2026-12-10 Clea 세션에 알림) [source: session-project | as-of: 2026-12-10]
## HUP gatekeeping 절차 (session-project, 2026-12-14 정리)
- 가장 최근 gunicorn 워커 시작 시각을 구해 그 뒤 바뀐 .py를 찾고, 그 파일들과 모든 앱의 hooks.py를 `ast.parse`로 검사하며, `git status --short -- '*.py'`로 다른 세션의 미커밋 코드를 본다; 그것이 Waiting for Approval 상태 Feedback 수정이면 HOLD를 보낸다 [source: session-project | as-of: 2026-12-14]
- reload-doc 없이 JSON doctype이 바뀐 경우 DB DocField(fieldtype·options)와 JSON을 비교하고 빠진 테이블 컬럼을 확인한다; 번역 CSV는 csv.reader로 형식을 검사한다 [source: session-project | as-of: 2026-12-14]
- 앱 .py 변경은 RQ 워커에 워커 재시작 없이 닿고(작업마다 fork), DB에 있는 Scheduled Job Type은 HUP와 상관없이 돈다 [source: session-project | as-of: 2026-12-14]
- 2026-12-14 PBM 세션 HUP(FB-00363: BOM Item의 Equal Leaf W·Disassembled 체크값이 0이면 조건 없음으로 봄, 5줄)는 Feedback이 아직 Waiting for Approval이었지만 PBM 세션이 승인을 받았다고 보고 OK했다 [source: session-project | as-of: 2026-12-14]
- 2026-12-15 Wiki 세션 HUP: 비공개 지식 베이스(wiki-kb) 페이지를 System Manager에게만 보이게 하는 hooks.py 2줄과 `utils/kb_wiki.py`; 모든 웹 요청에서 먼저 돌지만 경로가 `wiki-kb/`로 시작하지 않으면 바로 넘어가고, 개발자 모드를 끄면 캐시되더라도 System Manager가 아닌 사람은 캐시 전에 걸러진다 [source: session-project | as-of: 2026-12-15]

## Frappe 코어 수정 (eClestra Main, 2026-12-14)
- `/app` 화면은 Website Settings의 head 설정을 읽지 않아서, iOS 아이콘(`apple-touch-icon`) 태그 한 줄을 Frappe 코어 템플릿 `www/app.html`에 넣었다; Frappe를 업데이트하면 다시 넣어야 해서 코어 수정 목록에 적었고 커밋하지 않았다 [source: session-eclestra-main | as-of: 2026-12-14]

## 보안 조치 준비 (eClestra Main, 2026-12-15)
- 사용자 지시: 세용님이 비밀번호와 키를 바꾸기 전까지는 확인과 준비만 하고, 비밀번호 변경·키 교체·커밋·재시작은 세용님 확인 뒤에 한다; 비밀값은 값이 아니라 이름과 위치로만 적는다 [source: session-eclestra-main | as-of: 2026-12-15]
- 운영 DB 비밀번호는 2026-12-15 확인 시 저장소의 Claude 설정 파일에 더 이상 없다; 2026-11-19 비밀번호 교체 때 그 파일에서 빠졌고, 지금 쓰는 DB 비밀번호는 git 전체 이력(모든 브랜치)에 들어간 적이 없으며 이력에 남은 것은 11-19에 바꾼 옛 비밀번호뿐이다 [source: session-eclestra-main | as-of: 2026-12-15]
- 옛 DB 비밀번호가 무효인지 실제 로그인으로 확인하려 했으나 권한 검사에 막혔고 우회하지 않았다; 무효라는 판단은 11-19 교체 기록에 근거한다 [source: session-eclestra-main | as-of: 2026-12-15]
- 새로 찾은 문제: 11-19 정리 때 site_config 백업 파일 4개 중 2개만 git 추적이 해제되어, 나머지 2개가 HEAD와 GitHub main에 남아 있고 옛 DB 비밀번호와 현재 쓰는 encryption_key를 평문으로 담고 있다; 준비한 변경은 두 파일의 추적만 해제(`git rm --cached`)하는 것이고 `.gitignore` 규칙은 이미 있다 [source: session-eclestra-main | as-of: 2026-12-15]
- 로컬 사이트(bench-manager)용 site_config도 git에 추적되고 있으며 별도 로컬 DB 비밀번호가 들어 있다 [source: session-eclestra-main | as-of: 2026-12-15]
- DB 비밀번호 교체 절차: 세용님이 tmux hub 창에서 DB 비밀번호를 바꾸고 사이트 site_config의 `db_password`를 편집기로 고친다(명령줄에 쓰면 셸 기록에 남음); 새 값은 site_config에만 두고, 그 뒤 세션이 사전 통보 후 웹과 워커를 재시작한다 [source: session-eclestra-main | as-of: 2026-12-15]
- 외부 API 키: 한국은행 ECOS 키는 환율 모듈 코드에 지금도 평문으로 있고, APILayer 키는 2026-07 코드에서 빠졌지만 git 이력에 남아 폐기만 하면 된다; 두 키 모두 로그와 Error Log에는 남아 있지 않다 [source: session-eclestra-main | as-of: 2026-12-15]
- encryption_key로 암호화된 저장값은 모두 10건이고 현재 키로 전부 풀리는 것을 읽기 전용으로 확인했다; 2FA 비밀은 0건이다 [source: session-eclestra-main | as-of: 2026-12-15]
- encryption_key 교체 절차(1~2와 PCS 권한 정리 뒤): ① 사전 통보·RDS 수동 스냅샷(세용님)·`bench --site eclestra backup --with-files`·현재 site_config 별도 보관(옛 백업 속 비밀번호를 풀려면 옛 키가 필요) ② 유지보수 모드 켜고 스케줄러 일시정지 ③ `rotate_encryption_key.py`를 `check` 후 `rotate`로 실행(한 트랜잭션에서 10건 재암호화, 새 키로 풀어 원래 값과 같은지 검증한 뒤에만 커밋하고 그다음 site_config 변경; 실패 시 DB 롤백·site_config 그대로) ④ 캐시 비우고 웹·워커 재시작, 유지보수 모드 끄고 스케줄러 재개 ⑤ `check` 재실행과 기능 확인 ⑥ 새 키 임시 파일과 추적 해제한 백업 파일 삭제 ⑦ DB에 저장된 외부 키 재발급 [source: session-eclestra-main | as-of: 2026-12-15]
- 교체 뒤 확인할 기능: Clea 메일 발송, Clea 봇(Anthropic), Gemini 이미지 생성, 읽기 전용 API, Taicang 프린터 API [source: session-eclestra-main | as-of: 2026-12-15]
- 교체 뒤 재발급할 DB 저장 비밀의 종류와 위치: Anthropic 키(Clestra Bot Settings), Gemini 키(AI Image Settings), SES SMTP 자격 증명(Clea), mailcow 메일함 비밀번호(Clea Inbox), Gmail 앱 비밀번호(eClestra), Google client secret, Instagram 토큰, API secret 3개(Administrator, 읽기 전용 API 계정 — 서버와 Mac의 접속 파일도 갱신, Taicang 프린터 계정 — 프린터 설정도 갱신) [source: session-eclestra-main | as-of: 2026-12-15]
- encryption_key는 메일 속 서명 링크(수신 거부, 예약 확인)에도 쓰여 교체 뒤 이미 보낸 메일의 그런 링크는 열리지 않는다; git 이력 삭제(filter-repo 후 force push)는 키를 교체하면 꼭 필요하지 않고 하면 모든 세션과 사본에 영향이 있다 [source: session-eclestra-main | as-of: 2026-12-15]
- 준비물은 세션 scratchpad에만 두었고 운영 파일·DB·git은 건드리지 않았다(2026-12-15 01:05 Wiki 세션 HUP에도 함께 적용된 것 없음) [source: session-eclestra-main | as-of: 2026-12-15]

## PBM 세션이 기록한 운영 사실 (2026-11-30 ~ 12-14)
- 운영 사이트는 developer_mode=1이라 `frappe.desk.form.meta.get_meta`가 서버 캐시를 건너뛰고 폼 JS를 getdoctype마다 디스크에서 읽는다; JS 파일을 저장하면 새로 여는 브라우저에 바로 반영되고, `clear_cache(doctype)`은 메타데이터가 캐시된 브라우저만 다시 받게 한다(metadata_version 증가) [source: session-pbm | as-of: 2026-11-30]
- gunicorn은 워커 5개, max-requests 50000(jitter 5000)으로 떠 있고 Python 변경은 재시작이 필요하다; 라이브 폴더의 수정은 다른 세션의 재시작 때도 함께 올라간다 [source: session-pbm | as-of: 2026-11-30]
- MyISAM 테이블: `tabError Log`, `tabData Import Log`, `__global_search` — `frappe.db.rollback()`이 `frappe.log_error`를 되돌리지 못해 rollback식 프로세스 내 시험은 `frappe.log_error`, `MariaDBDatabase.commit`, `frappe.enqueue`, `publish_realtime`을 패치한다 [source: session-pbm | as-of: 2026-11-30]
- `bench mariadb`는 safe-update 모드라 첫 SQL DELETE가 error 1175로 막혔고, 삭제는 콘솔에서 `frappe.db.delete("Error Log", {"name": ["in", names]})` 후 commit으로 했다 [source: session-pbm | as-of: 2026-11-30]
- 정기 DB 백업: cron `0 */6 * * *`, `clestra_backup.sh`; 도는 동안 테이블 구조 변경을 피한다 [source: session-pbm | as-of: 2026-12-01]
- DB `NOW()`는 UTC를 돌려주지만 저장된 datetime 값은 KST다 [source: session-pbm | as-of: 2026-12-03]
- PBM 세션의 재시작 순서(2026-12-03 정리): 로컬 세션 14곳에 통보 → 실행 중 RQ 작업이 없는지 확인 → `bench restart` → Host 헤더를 붙여 `/api/method/ping` 확인 [source: session-pbm | as-of: 2026-12-03]
- 2026-12-09부터 PBM 세션은 웹 반영을 gunicorn master(워커 5개의 부모)에 graceful HUP을 보내 했다; ping은 `Host: eclestra` 헤더로 8000번 포트에 보내면 pong이고 `eclestra.com` 헤더로는 404였다(2026-12-09 기록) [source: session-pbm | as-of: 2026-12-09]
- 2026-11-30 d74c329e 배포 때 다른 13개 세션에 알려 12곳이 OK했고 frappe-bench-f6(Wiki)는 답이 없어 그대로 진행했다 [source: session-pbm | as-of: 2026-11-30]
- PBM 롤백 태그: `backup/pbm-before-gz-20261127`(같은 때 DB 백업 pbm_gz_20261127도 있음), `backup/pbm-before-speed-20261130`(a8218703), `backup/pbm-before-fb352-20261201`(5bcb09e9); 속도 작업과 FB-00352 때는 데이터를 새로 쓰지 않아 DB 백업을 하지 않았다 [source: session-pbm | as-of: 2026-12-01]
- PBM 세션 git 규칙: `git add -A` 금지, 자기 경로만 `git commit -- <paths>`로 커밋; 12-09 기준 브랜치는 `main`이고 zone-child-table-migration에 커밋하지 않는다; 5280f33c·d6e16935(hooks.py 195행 문법 오류)로 되돌리거나 checkout하지 않는다 [source: session-pbm | as-of: 2026-12-09]
- 다른 세션의 재시작 중계나 재시작은 PBM 세션의 사용자 승인이 아니다 [source: session-pbm | as-of: 2026-12-09]
- 2026-12-03 eClestra Main이 hooks.py를 약 30초간 비운 사이 BMP 메일 11통이 PDF 렌더에 실패했다([[print-attachments]]) [source: session-pbm | as-of: 2026-12-03]
- 2026-12-09 eClestra Main은 `erpnext/hooks.py` add_to_apps_screen 로고 변경을 위해 캐시 키 "app_hooks"를 지우고 웹만 graceful HUP했다(migrate·reload-doc 없음) [source: session-pbm | as-of: 2026-12-09]
- 2026-12-15 Wiki 세션이 hooks.py 한 줄과 새 파일 하나로 비공개 지식 베이스를 System Manager에게만 보이게 하는 웹 무중단 재적재를 통보했다 [source: session-pbm | as-of: 2026-12-15]
- 스크래치 스크립트 이름을 앱·패키지 이름(예: `wiki.py`)으로 짓지 않는다 — 2026-12-01 `wiki.py`가 Wiki 앱을 가려 "No module named 'wiki.hooks'"로 실패했다(이름을 바꿔 해결, Redis `app_modules`·`installed_app_modules`에는 `wiki`가 그대로 있었음) [source: session-pbm | as-of: 2026-12-01]
- PBM 세션의 임시 스크립트 방식(2026-12-14 기록): `apps/clestra_app/clestra_app/_tmp_*.py`에 두고 `bench --site eclestra execute clestra_app._tmp_x.run`으로 돌린 뒤 지운다 [source: session-pbm | as-of: 2026-12-14]

## hooks.py 기준 반영 경로 (2026-12-14 main 5e52238b)
- `after_migrate`에 `custom_permissions.ensure_custom_permissions`, `workspace_overrides.apply_workspace_overrides`, `custom_property_setters.ensure_property_setters` 3개가 있다; DocType 재적재가 DocPerm 행을 지우고 JSON에 선언된 것만 다시 넣기 때문에 migrate 뒤마다 커스텀 DocPerm 규칙을 다시 적용한다 [source: repo-hooks | as-of: 2026-12-14]
- scheduler_events 항목은 원래 erpnext/hooks.py에 직접 넣었던 것을 upstream 병합을 쉽게 하려고 clestra_app/hooks.py로 옮긴 것이다 [source: repo-hooks | as-of: 2026-12-14]
