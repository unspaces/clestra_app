# 서버·배포 운영

> **요약** eClestra는 AWS에 있는 Frappe bench 한 벌(사이트 `eclestra`, `developer_mode=1`)에서 돌아가고, Claude Code 세션 14개 안팎이 같은 bench를 동시에 고친다.
> 코드 반영의 표준은 **사전 통보 → 웹 gunicorn HUP(무중단)** 이고, 통짜 `bench migrate`는 쓰지 않는다. 대상만 `reload-doc`·캐시 삭제·`clear-cache`로 반영한다.
> 파일을 다시 쓸 때는 "백업 → `wc -c` → `py_compile`" 뒤에만 재시작한다(2026-12-03 hooks.py 0바이트 사고).
> 세션 간 통보·커밋 규칙은 [멀티 세션 운영 규칙](#session-protocol), 비밀값 처리는 [보안 원칙](#security)에 있다.

## 운영 환경은 AWS의 bench 한 벌이다

| 항목 | 값 (2026-12-14 기준) |
|---|---|
| 프레임워크 | Frappe 15.33 / ERPNext 15.29 + HRMS (12-11 기준; 다른 기록에는 "v15.110" 표기 — 확인 필요) |
| 커스텀 앱 | `clestra_app`(주 앱), `accounting_kr`(국가별 회계, [회계](#accounting)) |
| apps.txt 순서 | frappe → clestra_app → erpnext (그래서 clestra_app JS로 erpnext 번들 클래스를 덮어쓸 수 없다) |
| 호스팅 | AWS, 로드밸런서(ALB) 뒤 nginx 1.18.0(HTTP/2 꺼짐). 서울 리전으로 추정(확인 필요) |
| DB | MariaDB(AWS RDS). 접속은 `bench --site eclestra mariadb`로만 |
| 사이트 | `eclestra`, `developer_mode=1`, 주소 eclestra.com |
| gunicorn | 워커 5개, `--preload`, max-requests 50000(jitter 5000) |
| 시간대 | 서버 시계 UTC, 사이트 시간대 Asia/Seoul. 저장된 `creation`/`modified`는 KST, DB `NOW()`와 `worker.log`는 UTC |
| 업로드 한도 | System Settings `max_file_size` 50MB. nginx `client_max_body_size`는 50m → 150m로 상향(Clea 세션, `f22c9320`, `/drawing-matcher/` location 포함) |
| OS 사용자 | bench는 `frappe` 사용자로 돈다. sudo가 필요한 일은 세용님이 서버 tmux hub 창에서 직접 실행한다 |

- `developer_mode=1`이므로 DocType·Report·module이 있는 Workspace를 저장하면 JSON이 앱 폴더로 export된다. 코어 앱(frappe·erpnext·hrms) 파일도 바뀔 수 있다.
- 서버 SSH는 공개 로드밸런서가 아니라 사설 VPN(Tailscale) 경유로만 된다. 등록된 키는 서버 키페어와 iPad 키 2개뿐이다. 키 파일 위치·내용은 기록하지 않는다([보안 원칙](#security)).

## bench·사이트 구성

| 위치 | 내용 |
|---|---|
| `/home/frappe/frappe-bench` | bench 루트. `apps/`(frappe, erpnext, hrms, clestra_app, accounting_kr …), `sites/eclestra/`, `logs/`, `env/` |
| `apps/clestra_app/clestra_app/` | 모듈: Clestra App, Site Operations, Clestra Manufacturing, Items, Clestra Project, Clestra Selling, Clestra Buying, Clestra CRM (+ live 전용 `one_clestra`, `clestra_bot/`) — 상세는 [데이터 모델](#data-model) |
| `sites/eclestra/public/files/` | 공개 파일(로고·위키 이미지 등) |
| `logs/worker.log*` | RQ 작업 결과. 12-10 이후 `.1`~`.3`에도 동시에 기록되므로 `worker.log*` 전체를 grep한다 |
| `/home/frappe/.claude/projects/-home-frappe-frappe-bench/memory/` | 세션 공용 메모리(색인 `MEMORY.md`) — 목록은 [멀티 세션 운영 규칙](#session-protocol) |
| `/home/frappe/backup-local/<작업>-<YYYYMMDD>/` | 작업별 로컬 백업·스크래치(예 `additional-features-rename-20261203/`) |
| `/home/frappe/chrome-libs/root/usr/lib/x86_64-linux-gnu` | headless Chromium용 라이브러리 |
| `~/photo-cache/thumbs/` | Project Photo 썸네일 캐시(480×320) — [프로젝트 사진](#project-photo) |
| `/usr/local` (libredwg 0.13.4) | 도면 미리보기 변환용, PATH 기본 |
| `/home/frappe/opt/libredwg-0.15` | 물량 산출 코드에서만 전체 경로로 호출 — [도면 자동화](#drawing-automation) |
| `apps/clestra_app/clestra_app/drawing_converter/` | `dwg_to_dxf.py`, `dwg_to_svg.py`, `pipeline.py`(DWG 8MB 상한, CSO `on_update`), `svg_to_png.py`(SVG 25MB 상한) |

## 코드 변경은 사전 통보 후 웹 HUP로 반영한다

1. 파일을 고친다. 다른 세션 소유 파일이면 먼저 그 세션과 조율한다([영역 소유권](#session-protocol)).
2. 검증한다: `.py`는 `py_compile`(또는 `ast.parse`), 다시 쓴 파일은 `wc -c`로 0바이트가 아닌지 확인, 필요하면 headless 브라우저로 화면 확인.
3. HUP 게이트를 점검한다.
   - `ps -o lstart`로 gunicorn master 시작 시각 → `find -newermt <시각>`으로 그 뒤 바뀐 파일 확인 → 문법 확인.
   - `git status`로 **다른 세션의 미커밋 .py**를 확인한다. HUP하면 디스크에 저장된 남의 미완성 코드도 함께 로드된다.
   - 관련 Feedback이 Waiting for Approval이면 배포하지 않는다(HOLD).
4. 모든 로컬 세션에 사전 통보하고 회신(hold/OK)을 기다린다. 형식·규칙은 [사전 통보](#session-protocol).
5. HUP를 보낸다(아래 명령). 약 28초 뒤 ping 또는 로그인 페이지 200을 확인한다.
6. Feedback 건이면 Resolved로 바꾸고 What's New를 쓴다([Feedback 흐름](#session-protocol)).

- 대부분 세션은 웹 HUP만 한다. PBM·Sales Order·Formula Library 세션은 통보 뒤 `bench restart`(웹+워커)를 쓰기도 했다.
- master PID는 `ps | grep`으로 찾지 않는다(자기 bash까지 신호를 받을 수 있다). `pgrep -o`로 가장 오래된 gunicorn 프로세스를 잡는다.

## 변경 종류별 반영 방법

| 바뀐 것 | 반영 방법 | 메모 |
|---|---|---|
| `.py`(controller, API, utils) | 웹 HUP | `--preload`라 HUP 필요. DocType controller는 lazy import라 HUP로 충분 |
| Report `.py` | 웹 HUP(이미 import된 워커는 한 번 더 필요할 수 있음) | Report 모듈은 워커별 캐시 |
| Form·Report JS | 브라우저 hard reload | developer_mode에서 디스크에서 읽음. 메타 캐시는 `frappe.clear_cache(doctype=X)`(metadata_version 상승) |
| Page JS | 새로고침 | developer_mode에서 캐시 안 됨 |
| 새 DocType·JSON 필드 | `reload-doc`(자식 표 먼저) + bootinfo 캐시 키 삭제 + HUP | migrate 대신 |
| Report JSON(roles 등) | `frappe.reload_doc` + JSON `modified` 올리기 | `modified`가 같으면 roles를 다시 읽지 않음 |
| `hooks.py` | app_hooks 캐시 키 삭제 + HUP | 각 프로세스는 자기가 import한 hooks 모듈을 쓴다 |
| `app_include_js/css` 파일 | 파일명 버전 올리기(`_v3` 등) + app_hooks 캐시 키 삭제 + HUP | 데스크에만 로드되고 `/pack` 같은 포털 페이지에는 안 들어간다 |
| `www/*.html` 템플릿 / `www/*.py` | 템플릿은 즉시 / `.py`는 HUP | 예 `pack.html` 즉시, `pack.py`(UI_STRINGS) HUP |
| `translations/*.csv`, `www/` | `bench --site eclestra clear-cache` | |
| Scheduled job(hooks `scheduler_events`) | Scheduled Job Type 레코드를 직접 insert | migrate가 없으면 hooks의 새 job은 등록되지 않는다 |
| Workspace | Clea 이름으로 Workspace doc save → JSON export | `reload-doc` 금지. 아래 참고 |
| Standard Print Format | DB는 `frappe.db.set_value` + `frappe.clear_document_cache`, 파일은 escape된 조각만 삽입 | `doc.save`하면 파일 전체가 재export됨 |
| RQ 작업 코드 | 보통 재시작 불필요 | 워커가 job마다 fork |

## migrate는 쓰지 않고 대상만 반영한다

**통짜 `bench migrate`를 피하는 이유**

- 다른 세션의 미커밋 DocType JSON까지 DB에 동기화된다.
- `after_migrate`가 `ensure_custom_permissions`(코드 목록 기준 DocPerm 재적용)와 `apply_workspace_overrides`(`fixtures/workspaces/*.json` 20개로 ERPNext·Frappe Workspace 덮어쓰기)를 실행한다. DB에서만 바꾼 Workspace는 `export_workspace`를 하지 않았으면 사라진다.
- `reload-doc`·migrate는 JSON에 없는 DB 필드를 지운다. 그래서 대상 하나만 반영할 때도 먼저 `git status`와 DB↔JSON 비교를 한다.
- 오래 걸리고 락을 잡는다.

**대체 수단**

1. DocType: `bench --site eclestra reload-doc <app> doctype <scrubbed_name>`.
   - 순서: DB↔JSON DocField 차이 확인 → `set session lock_wait_timeout=5` → `frappe.db.updatedb` → `reload_doc(force=True)` → `clear_cache` → commit.
   - reload 뒤에는 `clestra_app.utils.custom_permissions.ensure_custom_permissions`를 다시 실행한다.
2. Report: `bench --site eclestra execute frappe.reload_doc --args '["clestra_app","report","<folder>"]'`.
3. Scheduled Job Type: 레코드를 직접 insert한다(예: Project Photo NAS 동기화, 11-23 이후 migrate가 없어 한 번도 돌지 않았던 것을 11-26에 수동 등록).
4. 새 필드·DocType: bootinfo 캐시 키 삭제. hooks.py: app_hooks 캐시 키 삭제.
5. 번역·www: `clear-cache`.

**Workspace 규칙**

- `reload-doc` 금지. `accounting_kr`은 `accounting_kr.setup.sync_menu`를 쓴다.
- Clea 이름으로 Workspace doc을 save해서 JSON을 export한다. 저장 전에 DB 내용과 파일이 같은지 assert해서 다른 세션의 편집을 지킨다.
- module이 있는 코어 Workspace(예 HR)를 저장하면 코어 앱 파일이 바뀐다.
- Desk는 workspace 페이지 데이터를 브라우저 메모리(`this.pages`)에 캐시한다. 바뀐 Workspace가 안 보이면 전체 새로고침.

**migrate가 허용되는 경우**

- 세용님이 **그 배포에 대해** 승인한 경우만. supervisor 재시작도 같다. 그 밖의 운영 변경은 먼저 묻는다.
- 배포 순서는 `bench migrate` → `bench restart`. 롤백은 코드 revert + `bench --site eclestra --force restore <백업>` + migrate + restart 뒤 `ensure_custom_permissions` 재실행(Item 이름 역전 계획 기준, [Item](#item)).
- `bench setup supervisor` / `bench setup production`은 쓰지 않는다.

## RQ 워커

- 워커는 job마다 fork하므로 `.py` 변경이 보통 재시작 없이 반영된다(예: BMP 생성도 HUP만으로 새 코드 사용).
- 재시작이 꼭 필요하면 `supervisorctl restart 'frappe-bench-workers:*'`(sudo 불필요). 통보 대상이다.
- 재시작 전 RQ 작업이 실행 중인지(워커 idle) 확인한다.
- `bench restart --web`은 RQ 워커의 옛 모듈을 그대로 남긴다. 워커 코드까지 확실히 바꾸려면 워커 재시작 또는 `bench restart`.
- `frappe.enqueue(deduplicate=True, enqueue_after_commit=True)`는 한 요청 안의 여러 호출을 막지 못한다. 같은 job id를 여러 번 넣으면 여러 번 돈다. 확실한 1회 실행이 필요하면 `doc.flags`(예 BMP `bmp_preview_queued`)나 Redis SET NX(PCS 자동 갱신)를 쓴다.

## 번역과 www

- 번역은 `translations/ko.csv`에 쓰고 `en.csv`는 심볼릭 링크다. 겹치는 키는 context로 구분한다.
- 앱 사이 충돌이 있다: `accounting_kr`의 ko.csv 때문에 "Add Line"이 "분개라인 추가"로 번역돼, SO 쪽 라벨을 "Add Order Line"으로 바꿨다.
- 반영은 `bench --site eclestra clear-cache`. CSV는 `csv.reader`로 깨진 줄이 없는지 확인한다.
- `www/` 라우트(`/qr_item`, `/packing_item`, `/pallet`, `/scan`, `/pack`)는 모두 `no_cache`다. 목록은 [데이터 모델](#data-model).

## 예약 작업

| 작업 | 시각 | 비고 |
|---|---|---|
| 환율 갱신 `update_exchange_rates`, `update_cny_based_rates` | 매일 10:01 (cron `1 10 * * *`) | hooks `scheduler_events` |
| ERPNext asset_maintenance_log 경로 오타 우회 | daily | upstream 경로는 매일 ImportError 로그를 남기고, clestra_app 쪽이 올바른 경로로 실행 |
| Project Photo NAS 동기화 `enqueue_sync` | 매일 03:00 KST (cron `0 3 * * *`) | long 큐, job_id `project_photo_nas_sync`, 수동 등록 |
| SO Scan 동기화 `sync()` + `read_issued_dates()` | 매일 새벽 | long 큐, timeout 4500, job_id `so_scan_sync`, deduplicate — [One Clestra](#one-clestra) |
| Session Board daily update | 매일 00:00 KST (15:00 UTC) | 각 세션에 feedback 채널 이벤트 |
| Marketing: 캠페인 자동 생성 09:00, 게시 18:00 KST, 주간·월간 리포트 | — | Scheduled Job Type 3개 — [마케팅](#marketing) |
| Monthly Business Review 알림 | Meeting Date 3일 전 09:00 | |
| Email Queue flush | 약 4분마다 | Not Sent·retry 3 미만이면 다시 보냄 |
| DB 백업 `clestra_backup.sh` | 6시간마다 (cron `0 */6 * * *`) | 실행 중에는 테이블 구조 변경을 피한다 |
| Frappe `check_for_update` | weekly | 05-14 복원(알림만) |

## 파일을 다시 쓸 때는 백업 → 크기 → 컴파일

- `open(p,"w").write(open(p).read()...)` 식 재작성 금지. `"w"`로 여는 순간 파일이 비워진다(12-03 사고).
- 순서: 백업 → `wc -c` → `py_compile` → 재시작(메모리 `feedback_truncate_on_rewrite.md`).
- 임시 파일은 `/tmp`가 아니라 세션 scratchpad에 둔다(`/tmp` 삭제가 safety check에 막힌 적 있음).
- 콘솔 여러 줄 실행은 절대경로 스크립트 파일을 만들어 `echo "exec(open(p).read(), {'__name__':'x'})" | bench --site eclestra console`로 돌린다.
- 임시 검증 함수는 `apps/clestra_app/clestra_app/_tmp_*.py`로 만들어 `bench --site eclestra execute clestra_app._tmp_x.run`으로 돌린 뒤 지운다.
- 스크래치 스크립트 이름을 앱·표준 모듈 이름(`wiki.py`, `inspect.py`)으로 짓지 않는다(import shadowing).
- 파일 모드만 바뀐 변경(예 hooks.py 100644→100755)은 건드리지 않고, 커밋할 때 100644를 유지한다.

## 자주 쓰는 명령

```bash
# 웹 graceful reload — 사전 통보 후
kill -HUP $(pgrep -o -f "gunicorn.*frappe.app")

# 확인 (약 28초 뒤)
curl https://eclestra.com/api/method/ping
curl -H "Host: eclestra" http://localhost:8000/api/method/ping   # Host를 eclestra.com으로 주면 404일 수 있다

# RQ 워커 재시작 (필요할 때만, 통보 후)
supervisorctl restart 'frappe-bench-workers:*'

# DocType / Report 반영 (migrate 없이)
bench --site eclestra reload-doc <app> doctype <scrubbed_name>
bench --site eclestra execute frappe.reload_doc --args '["clestra_app","report","<folder>"]'

# 번역·www 변경 후
bench --site eclestra clear-cache

# DB 접속 — 비밀번호를 명령줄에 넣지 않는다. safe-update 모드라 DELETE는 콘솔의 frappe.db.delete
bench --site eclestra mariadb

# 커스텀 권한 재적용 (reload·migrate 뒤)
bench --site eclestra execute clestra_app.utils.custom_permissions.ensure_custom_permissions

# Clea 이름으로 함수 실행 (데이터 수정)
bench --site eclestra execute clestra_app.utils.clea.run --kwargs '{"method": "<dotted.path>", "kwargs": {}}'
```

## NAS 접근은 읽기 전용 API로 한다

- 서버는 사설 VPN으로 사내 Synology NAS(DS918+, DSM 7.3.2-86009 Update 6)에 붙는다. **SMB 마운트가 아니라** DSM HTTPS FileStation API(`SYNO.API.Auth` v6, `FileStation.List/Search/Download`)를 쓴다. 주소는 site config 키 `nas_photo_url`에 있다.
- 계정은 관리자가 아닌 읽기 전용 계정이다. 보이는 share: `photo`, `pictures`(Project Photo), `Clestra Korea`(SO Scan 등), 그 밖에 업무 외 share 2개(권한 축소 권고, 미적용).
- 코드: `clestra_app.clestra_app.doctype.project_photo.nas`(`call`, `list_dir`, `open_original`). SID는 캐시 키 `nas_photo:sid`, 로그인 실패는 5분간 캐시, 세션 오류(105·106·107·119)에서 1회 재시도. SO Scan(One Clestra)과 Marketing Post(Clea)가 이 함수를 같이 쓰므로 시그니처 변경 전 두 세션에 알린다.
- **DSM 로그인 실패를 루프로 재시도하지 않는다.** 여러 번 틀리면 DSM이 서버를 자동 차단한다. 실패하면 최소 5분 기다린다. NAS 비밀번호를 바꿀 때는 미리 알린다.
- 자격 증명은 서버의 권한 600 파일에서만 읽고 명령줄·채팅에 쓰지 않는다.
- 대량 읽기(도면 전수 분석)는 별도 분석 서버에서 SMB 읽기 전용(약 24MB/s)으로 했다. AWS에서 DSM API로 받는 것보다 빠르다.
- 장애 기록: 2026-11-27 19:50 KST ~ 11-30 약 00:00 KST(NAS 재부팅) 연결 불가, 원인 미상. 그동안 동기화는 files 0·complete False였고, 썸네일(로컬 캐시)만 보였다.
- "Job OK"는 성공 뜻이 아니다. `worker.log*`에 찍힌 결과 줄(`'share': 'photo'`, files, complete 또는 SO Scan `{'files':...}`)을 확인한다.

## 디스크 여유 공간이 줄고 있다

| 시점 | 여유 |
|---|---|
| 2026-11-12 | 사용률 95% |
| 2026-11-27 | 15GB |
| 2026-12-04 / 12-05 / 12-08 | 9.2GB / 8.2GB / 7.6GB |
| 2026-12-12 / 12-13 | 6.6GB / 7.3GB |

- 하루 약 1GB씩 준다. 백업 가드는 여유가 3.5GB 아래면 백업을 멈춘다.
- 즉시 확보: npm 캐시(`~/.npm/_cacache`, 3.5~4.1GB) `npm cache clean --force` — 안전, 약 4GB.
- 근본 대책은 EBS 확장(미결정). Detail Drawing PDF(예상 3~5GB) 도입 전에 함께 검토한다([도면 자동화](#drawing-automation)).
- `bench backup`이 goofys 마운트 오류로 실패하면 `--backup-path`를 지정한다.

## Headless 화면 검증

1. 임시 로그인 sid를 만든다: `bench browse eclestra --user Administrator` 또는 `login_as` 스크립트. sid는 출력하지 않는다.
2. Playwright(`env/bin/python -I`)로 연다.
   - `LD_LIBRARY_PATH=/home/frappe/chrome-libs/root/usr/lib/x86_64-linux-gnu`
   - Chromium 옵션 `--no-sandbox`, `--host-resolver-rules="MAP eclestra.com <루프백 주소>"`, service worker 차단
   - 쓰기 요청(savedocs·submit·cancel·delete·run_doc_method 등)은 route abort로 막는다.
3. 폼 스크립트는 함수 스코프에서 eval되므로 전역 함수가 필요하면 `(0,eval)(cur_frm.meta.__js)`.
4. 저장하지 않은 새 문서는 자동 저장되지 않으므로(`auto_save_now`가 `frm.is_new()`면 건너뜀) 안전하게 시험할 수 있다.
5. 끝나면 `frappe.sessions.delete_session`으로 세션을 지우고 sid 파일을 삭제한다.

- 위키 스크린샷 규격(viewport·DSR·크롭·마스킹)은 [기존 eClestra 위키](#wiki-existing).
- 목록 화면 폭이 1366px 이하이면 Frappe가 목록 열을 4개로 줄인다.

## 백업과 롤백

- 위험한 변경 전에는 git 태그를 남긴다(예 `backup/pbm-before-speed-20261130`, `backup/pbm-before-fb352-20261201`). 필요하면 `backup-local/`에 DB 덤프나 before/after JSON을 둔다.
- 정기 백업은 최근 8개(약 2일)를 보관한다. 11-19 수동 백업(Clea 봇 도입 전)은 따로 보관한다. RDS point-in-time 복구 범위는 짧다(확인 필요).
- 롤백: `git revert <commit>` + 재시작. 데이터는 백업 JSON·덤프에서 되돌린다.
- DB 덤프·비밀값은 커밋하지 않는다.

## Frappe 동작 메모

### 파일·이미지

- Private file 응답 헤더는 `Cache-Control: private,max-age=3600,stale-while-revalidate=86400`다. 폼 미리보기만 `?v=modified`를 붙이므로, 이미지를 다시 만들 때는 고유 파일명(`<stem>-<hash6>.<ext>`)을 쓴다.
- File insert는 `.jpg`를 quality 75로 재인코딩한다(`strip_exif_metadata_from_uploaded_images=1`). 우회: 디스크에 직접 쓰고 File을 `flags.copy_from_existing_file=True`, `file_url`, `content_hash` 지정으로 insert.
- 내용이 같은 파일은 물리 파일 하나를 공유한다. 하나를 지우거나 덮으면 다른 링크가 깨질 수 있다. `_delete_file_on_disk`는 같은 hash의 다른 File이 없을 때만 지운다.
- 파일 쓰기가 포함된 저장은 `frappe.db.rollback()`으로 테스트하지 않는다(디스크 파일이 남는다).
- "private 기본값"은 클라이언트 설정일 뿐 서버가 강제하지 않는다.

### DocType 이름 변경(developer mode)

- `rename_doc`이 갱신하는 것: 폴더 이동, 테이블명, Link options, Comment, File, Print Format `doc_type`.
- 갱신하지 않는 것: 다른 파일의 import 경로, JS `frappe.call` 경로, hooks 경로, `Scheduled Job Type.method`, Property Setter, workspace JSON.
- 옮겨진 `.py` 안에서 `scrub(old)`를 일괄 치환해 필드명까지 바뀔 수 있다. `before_rename`은 Administrator가 필요하다.

### 로고·파비콘 (2026-12-09 FreshMint 교체)

| Website Settings 필드 | 값 |
|---|---|
| `app_logo` | `/files/eClestra_logo_A_FreshMint.svg` |
| `favicon` | `/files/eClestra_logo_A_FreshMint_192px.png` |
| `banner_image` | `/files/eClestra_lockup_1_horizontal.svg` |
| `splash_image` | `/files/eClestra_logo_A_FreshMint_150px.png` |

- 로그인 전에도 보여야 하므로 공개 `/files/` 사본을 쓰고 원본은 `/private/files`에 둔다. 이전 값은 `logo_settings.before.json`에 백업했다.
- 공개 SVG에는 width/height(1080×1080)를 넣는다. viewBox만 있으면 navbar CSS(`max-height:28px;width:auto`)에서 0×0으로 그려진다.
- `Website Settings.app_logo`가 Navbar Settings보다 우선한다(`get_app_logo`). `favicon`은 desk `app.html`과 웹 `base.html` 둘 다에서 쓴다.
- `route_redirects`(정규식)로 `favicon.ico`, `apple-touch-icon(-precomposed)?(-\d+x\d+)?.png`를 새 아이콘(`/files/eClestra_apple_touch_180.png`)으로 302 보낸다.
- 코어 수정 2곳(업그레이드 시 재적용): frappe `www/app.html`에 apple-touch-icon 태그 1줄, erpnext `hooks.py`의 `add_to_apps_screen` 로고(`cca48c0c`).
- 레터헤드·인쇄 서식·메일 서명의 "CLESTRA" 회사 로고는 별개라 바꾸지 않았다.

### 기타 함정

| 동작 | 대응 |
|---|---|
| `fetch_from` + `fetch_if_empty`는 값이 0·빈 값이면 저장마다 다시 fetch | 기본값 설계 시 주의 |
| `tabError Log`, `tabData Import Log`, `__global_search`는 MyISAM이라 rollback 안 됨 | 메모리 테스트 때 `frappe.log_error`·commit·enqueue·publish_realtime을 패치 |
| `frappe.log_error` 위치 인자 한 줄 메시지는 140자 제목이 돼 "Value too big" | `title=`, `message=` 키워드로만 |
| `frappe.get_print`는 내부에서 commit | 라이브 문서에 임시 데이터를 넣고 인쇄 테스트 금지 |
| `extend_bootinfo`는 bootinfo 캐시 뒤 매 페이지 로드마다, `boot_session`은 `changelog_feed` 설정 전에 실행 | What's New 탭은 `extend_bootinfo`로 구현([기존 위키](#wiki-existing)) |
| `format:` autoname에 `#`을 쓰면 모든 doctype이 `tabSeries` 키 `''` 하나를 공유 | `PREFIX-.YYYY.-.#####` 형식 |
| 기본값 없는 Select는 첫 옵션이 기본값 | 서버 기본값을 쓰려면 빈 첫 옵션 |
| `on_insert`는 호출되지 않음 | `after_insert` 사용(BOM Creator FB-00358) |
| `run_doc_method`에 doc 전체를 보내면 `check_if_latest` → 취소 문서는 "Cannot edit cancelled document" | `dt`/`dn`으로 호출 |
| `doc.db_set`은 같은 객체의 `on_change`를 실행 | 재귀 주의 |
| `revert_series_if_last` 때문에 삭제 후 이름이 재사용됨 | BMP 등 |
| DB collation `utf8mb4_unicode_ci`는 전각·반각 공백, 대소문자를 같게 봄 | 이름 병합·이관 충돌 원인 |
| Email Queue 삭제는 Administrator만 가능 | Clea 이름으로 불가 |
| 인쇄 서식 렌더 원본은 `format_data`(custom_format=0), `html` 필드는 낡은 값 | 표준 PF 수정은 위 "변경 종류별 반영" 참고 |
| `bench execute --kwargs`는 Python으로 eval된다 | 불리언은 `True`/`False` |
| 콘솔 스크립트의 cwd는 `sites`, 첫 출력 줄이 사라지는 버릇 | 절대경로 사용, 로직은 `def run():` 안에 |
| 서버 셸의 `grep`은 함수로 감싸져 있다 | `command grep` 사용 |

## 2026-12-03 사고: hooks.py가 0바이트가 됐다

- **시각**: 14:40:02~14:40:35 KST, 33초(다른 기록은 14:39:33부터).
- **원인**: eClestra Main 세션이 `open(p,"w").write(open(p).read()...)` 식으로 파일을 다시 써서 `hooks.py`와 `team_monthly_report.py`가 비었다. 그 사이 뜬 프로세스는 clestra hooks 없이 서비스했다.
- **영향**: 요청 13건, 저장 0건, getdoc 500 1건, BMP 메일 11통 실패(jinja `get_print_image` undefined) → 자동 재시도됨. Project Photo 요청은 0건이라 숨김 사진 노출은 없었다(숨김은 hooks의 권한 훅에 의존).
- **복구**: 백업에서 복원 → HUP → `frappe.clear_cache()` → 워커 재시작. Photo 세션이 접근 로그를 분석했다.
- **재발 방지**: "백업 → `wc -c` → `py_compile` → 재시작" 규칙.
- hooks.py를 `5280f33c`·`d6e16935` 버전으로 되돌리거나 checkout하지 않는다(문법 오류 포함, `5d2e48fa`가 수정본). hooks.py 테마 줄과 `clestra_theme_*` 파일은 건드리지 않는다.

## 메일 발송 실패 진단 (2026-12-03)

- 최근 30일 실패 109건 중 104건은 BMP(Billing Master Preview) 중복 생성 때문이었다. CSO 승인 1번에 BMP 6개가 생기고 4개가 즉시 삭제돼 PDF 첨부가 실패했다. PBM 세션이 1회 등록으로 고쳤다(`03e77778`, [PBM](#pbm)).
- 5건은 승인 메일 전에 CSO가 취소된 정상 건이다.

## Git 이력

**서버 저장소 브랜치**

- 12-07 이전: GitHub `main`은 04-23, 서버 `main`은 05-15에서 멈춰 있었다. 실제 작업은 `zone-child-table-migration` 브랜치(push됨)에 쌓였고 main보다 674커밋 앞섰다.
- 2026-12-07(세용님 요청): 모든 세션이 자기 경로를 커밋한 뒤 서버 브랜치를 `main`(같은 커밋 `7e10f1d7`, 파일 변경 없음)으로 바꾸고 GitHub main에 push했다. 이후 모든 커밋은 `main`. 규칙은 [멀티 세션 운영 규칙](#session-protocol).

**이 위키의 근거로 쓴 저장소 스냅샷**(GitHub `unspaces/clestra_app`의 `main`, 최신 커밋 `9d1ae84`)

- 2026-02-06 `133d50a` "Complete Snapshot: Core modifications included" → 2026-05-15 `9d1ae84`(Wave 14). 운영 서버가 push하는 저장소는 `unspaces/eClestra`(`main`)이다(2026-12-15 Wiki 세션 정보로 확인). `unspaces/clestra_app`은 옛 스냅샷이라 12-07 이후 커밋이 없다.
- live bench보다 오래돼 Feedback, Session Topic, SO Scan, Billing Master Preview, `clestra_bot` 등이 없다.

**운영상 중요한 커밋**

| 커밋 | 날짜 | 내용 |
|---|---|---|
| `7e10f1d7` | 12-07 | `main` 전환 기준 커밋 |
| `5d2e48fa` | — | hooks.py 문법 오류 수정본(`5280f33c`·`d6e16935`는 금지) |
| `b2c0c2cf` | 11-30 | 블루그레이 테마 v2 전 사용자 적용(상단바 `#33414e`, 표 머리글 `#465767`) |
| `fc2dda54` | 12-03 | 알림 What's New 탭, 세션 데이터 수정 기록을 Clea 이름으로 |
| `5f810791` | 12-03 | 12-02 Administrator로 저장된 Workspace 35개의 사이드바 순서 커밋 |
| `cca48c0c` | 12-09 | erpnext 코어 `hooks.py` `/apps` 타일 로고 |
| `f22c9320` | — | nginx 업로드 한도 150m (Clea) |
| `03e77778` | — | BMP 생성 1회 등록(메일 실패 104건 원인 제거) |

## Upstream drift 복원 (2026-05-13 ~ 05-15)

코어(frappe·erpnext)를 직접 고친 부분을 clestra_app(Custom Field 패치, Property Setter 패치, `app_include_css/js`, `override_doctype_class`, `override_whitelisted_methods`)로 옮기고 코어 파일을 upstream 원본(Frappe v15.33.0, ERPNext v15.29.0)으로 되돌린 작업이다. 기록은 `clestra_app/UPSTREAM_DRIFT.md`.

| 커밋 | 날짜 | Wave |
|---|---|---|
| `073cf77` | 05-13 | Frappe 코어 DocType 10개 복원(Custom Field + Property Setter) |
| `a50966c` | 05-13 | ERPNext Workspace 15개 복원 + `workspace_overrides` 기반 |
| `a99df91` | 05-13 | ground-state 커밋(hooks, utils, patches, public, templates) |
| `62e1811` / `8ea467c` | 05-13 | ERPNext Group A 7개 / Group B 4개 DocType 복원 |
| `dd740ec` | 05-13 | BOM Creator Wave Phase A+B+C(Custom Field 158개 + `.py`/`.js` override) |
| `4418c7c` | 05-14 | ERPNext Wave 8 — DocType JS 복원 |
| `0c42b8a` | 05-14 | ERPNext Wave 9 — `utils.js` Item link_formatter(들여쓰기 접두어를 DocType별 핸들러로) |
| `a4a8558` | 05-14 | ERPNext Wave 10 — hooks.py / footer / dashboard chart |
| `7afad49` | 05-14 | Frappe Wave 11 — JSON drift(4개 중 3개) |
| `50476c1` | 05-14 | Frappe Wave 12 — 폼 코어 JS → `copy_doc_autoname_v1`, `remove_grid_filter_row_v3`, `formatters_qty_uom_v1` |
| `18dcbbf` | 05-14 | Frappe Wave 13 — SCSS/CSS → `frappe_overrides_v3.css`, `grid_overrides_v15.css` |
| `9d1ae84` | 05-15 | ERPNext Wave 14 — `.gitignore`(마지막 Wave) |

**남아 있는 코어 수정(Frappe/ERPNext 업데이트 때마다 재적용)**

- erpnext `bom_configurator.bundle.js`(+1117줄): apps.txt 순서 때문에 앱에서 덮어쓸 수 없다.
- frappe `tree.js`, `treeview.js`, `treeview.py`, `tree.scss`: BOM Creator의 `idx`·`parent_row_no` 기반 트리.
- frappe `FetchFromControl.vue`: 빌드 시 컴파일되는 upstream 버그 수정(upstream PR 후보).
- frappe `standard.json`(Website Theme): 되돌리면 `theme_url`이 깨져 웹 CSS가 사라진다.
- 2026-12-09 로고: frappe `www/app.html` 1줄, erpnext `hooks.py` 로고.
- hrms `hr/workspace/hr/hr.json`: 12-14 HR Workspace 정리로 바뀐 미커밋 코어 파일(처리 미정).
- 의도적으로 버린 동작: `.ellipsis` 두 줄 말줄임, CJK `word-break: keep-all`(Wave 1 trade-off).

**다음 override Wave 체크리스트(BOM Creator Wave 교훈)**

1. drift로 남긴 번들의 RPC ↔ 트리 상태 콜백 그래프를 먼저 그린다.
2. `mutate → save → repair → save` 같은 순서는 하중을 받는 순서로 보고 바꾸지 않는다(`set_new_name`은 첫 save에서 자식 행 이름을 정한다).
3. `frappe.call` monkey patch는 전역 상태다. 객체형·축약형 인자를 그대로 넘긴다.
4. 테스트 전에 운영 데이터의 깨끗한 상태를 스냅샷한다.
5. 실제 문서로 UI 스모크 매트릭스(펼치기·편집·추가·삭제·복제·저장)를 돈다.
6. 조용하던 방어 분기(고아 행, 재귀 종료, 빈 데이터)를 일부러 시험한다.
7. Customize Form으로 만든 DB 전용 Property Setter를 SQL로 뽑아 `add_<doctype>_property_setters.py` 패치로 옮긴다.

## 결정 이력

- 2026-04-24 — Currency Exchange 자동화·Customer 대시보드를 erpnext 직접 수정에서 clestra_app(scheduler, `override_doctype_dashboards`)으로 이관 — upstream 복원
- 2026-05-13~05-15 — 코어 drift를 Wave 단위로 clestra_app에 옮기고 코어를 원본으로 복원 — 업그레이드 안전성
- 2026-11-26 — Project Photo NAS 동기화 Scheduled Job Type을 수동 등록 — migrate가 없어 hooks의 job이 한 번도 돌지 않음
- 2026-11-30 — 블루그레이 테마 v2를 전 사용자에게 적용(`b2c0c2cf`) — 디자인 통일
- 2026-12-03 — 파일 재작성은 "백업 → `wc -c` → `py_compile` → 재시작" — hooks.py 0바이트 33초 장애
- 2026-12-07 — 서버 작업 브랜치를 `main`으로 전환, `zone-child-table-migration` 동결 — GitHub main이 실제 상태와 어긋남(세용님 요청)
- 2026-12-09 — 로고·파비콘을 FreshMint로 교체, 코어 2곳 수정을 "코어 수정 목록"에 기록 — 브랜드 교체
- 2026-12-14 — libredwg 0.15는 물량 산출 전용(전체 경로), 미리보기는 0.13.4 유지 — 0.15 SVG가 25MB 상한을 넘김([도면 자동화](#drawing-automation))

## 미결 사항

- [ ] 2026-12-13 — 디스크 여유가 하루 약 1GB씩 감소(7.3GB) — EBS 확장 미결정, 세용님 결정
- [ ] 2026-12-14 — hrms `hr.json` 코어 파일 미커밋 변경 처리 방식 — 미정
- [ ] 상시 — 코어 수정 재적용 목록(위 "남아 있는 코어 수정") — Frappe/ERPNext 업데이트 때 담당 세션 확인
- [ ] 상시 — 파일 모드만 바뀐 hooks.py와 주인 불명 미커밋 파일(workspace JSON, `site_check.json`, 인쇄 서식, `patches.txt` 등) — 정리 주체 미정
- [ ] 2026-12-10 — `worker.log`와 `.1`~`.3`에 동시에 기록되는 이상 — 미조사
- [ ] 2026-12-14 — iOS Safari 파비콘이 바뀌지 않음(아이콘 캐시 추정) — 미결 (보드 #112)
- [ ] 2026-11-28 — NAS에 닿지 못한 동기화를 오류로 기록하는 개선 — 제안만, 요청 없음
- [ ] 2026-12-14 — 저장소 정리: `workspace_overrides.FIXTURE_DIR` 절대경로 하드코딩, hooks.py `fixtures` 미선언(새 Custom Field는 패치 필요), 중복 DocType 폴더·백업 파일·미등록 패치 — 미결([데이터 모델](#data-model))
- [ ] 2026-12-14 — Frappe 버전 표기 불일치(15.33 vs v15.110) — 확인 필요

## 관련 페이지

- [멀티 세션 운영 규칙](#session-protocol) — 사전 통보·hold·Git·Feedback
- [보안 원칙](#security) — 비밀값, 미결 보안 항목
- [Clea·AI](#clea-ai) — `as_clea()`, 기본 발신 메일
- [데이터 모델](#data-model) — hooks.py·after_migrate·www 라우트·패치
- [프로젝트 사진](#project-photo) — NAS 동기화 상세
- [도면 자동화](#drawing-automation) — libredwg·drawing_converter
- [기존 eClestra 위키](#wiki-existing) — 스크린샷 규격, What's New
- [미결 사항](#open-issues) · [결정 로그](#decisions)

## 출처

- eClestra Main 세션 — 2026-12-03 ~ 12-14
- Account 세션 — 2026-12-03 ~ 12-14
- Clea 세션 — 2026-12-11 ~ 12-14
- Photo 세션 — 2026-11-26 ~ 12-14
- Wiki 세션 — 2026-07-30 ~ 08-07, 2026-11-27 ~ 12-14
- PBM (Project Billing Master) 세션 — 2026-11-30 ~ 12-14
- Project & Project Group 세션 — 2026-11-27 ~ 12-14
- Sales Order / Quotation / One Clestra 세션 — 2026-11-30 ~ 12-14
- QR 세션 — 2026-11-30 ~ 12-14
- Formula Library 세션 — 2026-10-16 ~ 12-14
- Drawings management 세션 — 2026-11-23 ~ 12-14
- 저장소 `clestra_app` git log 및 `clestra_app/UPSTREAM_DRIFT.md` — 2026-02-06 ~ 2026-12-14
