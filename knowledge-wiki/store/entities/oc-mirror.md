---
name: oc-mirror
description: eclestra.com/oneclestra/ 에서 One Clestra 화면을 읽기 전용으로 보여 주던 웹 미러(FastAPI). 2026-12-01 정지, 2026-12-14 정리(폴더 삭제·nginx 경로 제거)
aliases: ["oc-mirror", "oc_mirror", "미러", "One Clestra 미러", "One Clestra 읽기 전용 웹 화면", "읽기 전용 웹 미러", "mirror", "/oneclestra/"]
metadata:
  type: system
---
## 정체와 구성
- oc-mirror는 `eclestra.com/oneclestra/`에서 열리던 One Clestra 읽기 전용 웹 화면으로, 2026-07-31에 만들었다. [source: session-one-clestra | as-of: 2026-12-02]
- 용도: 옛 [[one-clestra]] 프로그램을 설치하지 않고 브라우저에서 One Clestra 계정으로 로그인해 같은 메뉴·화면을 보게 한다; [[gumi-server]]의 Oracle에서 직접 읽고 저장·수정은 막았다. [source: session-one-clestra | as-of: 2026-12-02]
- [[eclestra]] 서버의 `/home/frappe/oc_mirror`에 있는 FastAPI 앱이며 uvicorn `--workers 2`로 systemd 서비스 `oc-mirror`로 돌고 8099 포트를 썼다(서비스 실행은 ~2026-12-01 정지까지, 폴더는 ~2026-12-14까지 — 12-14 폴더 삭제, 커밋 5e52238b로 nginx `/oneclestra/` 경로 제거) [source: session-one-clestra | as-of: 2026-12-01]
- `GET /login`은 `PKGSM_COND.GET_DIVISION`을 호출하고, Oracle 연결 풀은 min=1이다. [source: session-one-clestra | as-of: 2026-12-01]
- 원칙: 미러는 읽기 전용을 유지하고, P0 패치는 사용자 승인이 필요하다. [source: session-one-clestra | as-of: 2026-12-01]

## P0 (쓰기 차단 보완)
- 이름은 조회(read)인데 실제로 데이터를 바꾸는 Oracle 프로시저가 10개 있다: 8개 DML+COMMIT, 1개 AQ dequeue+COMMIT, 1개 dynamic SQL. [source: session-one-clestra | as-of: 2026-12-01]
- P0 패치(`oc_audit/work/fix_p0/p0.patch`)는 적용되지 않았다; 미러를 다시 켜려면 먼저 P0를 정해야 했다(~2026-12-14 정리까지). [source: session-one-clestra | as-of: 2026-12-01]

## 정지 경과
- 11-19 09:00 KST부터 정지 때까지 POST 요청(로그인 시도)이 한 번도 없었고, 12-01 09:35 KST에 로그인 페이지가 한 번 열렸다. [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-01 13:54:31 KST 사용자가 터미널에서 서비스를 정지했고, 15:16에 `inactive`·`disabled`(자동 시작 해제), gumi 연결 없음을 확인했다. [source: session-one-clestra | as-of: 2026-12-01]
- 정지 후 `/oneclestra/`는 502를 반환하며 이는 예상된 상태다. [source: session-one-clestra | as-of: 2026-12-01]
- 다시 켜려면 P0 결정 후 터미널에서 `sudo systemctl start oc-mirror`. [source: session-one-clestra | as-of: 2026-12-01]
- 권장: 꺼 둔 채로 정리(retire); 정리하면 P0는 필요 없다; 옛 데이터는 [[doctype-so-scan]], CSO 이관, JSON 사본으로 볼 수 있다. [source: session-one-clestra | as-of: 2026-12-02]
- 12-02~12-13 매일 00:00 KST 점검에서 미러는 계속 꺼져 있고(자동 시작 해제) gumi 연결은 0이었다. [source: session-one-clestra | as-of: 2026-12-14]

## 정리(retire) (2026-12-14)
- 2026-12-14 사용자 지시: "미러 정리해주세요". [source: session-one-clestra | as-of: 2026-12-14]
- 미러 프로그램 폴더 `/home/frappe/oc_mirror`(238MB)를 지웠다; 코드와 작업 기록은 `/home/frappe/backup-local/oc-mirror-retired-20261214/oc_mirror_20261214.tar.gz`(10,687,268바이트, 2,062항목, .git main 4커밋·spec·layout_dump 포함)로 남겼다. [source: session-one-clestra | as-of: 2026-12-14]
- 압축본에서 venv, `__pycache__`, Oracle 접속 정보가 든 env 파일, gumi용 OpenSSH 설치 파일은 뺐다. [source: session-one-clestra | as-of: 2026-12-14]
- `config/nginx.conf`에서 `/oneclestra/` 프록시 블록(13줄, 앱은 `OC_BASE_PATH=/oneclestra`로 링크 생성)을 지우고 커밋 5e52238b로 푸시했다. [source: session-one-clestra | as-of: 2026-12-14]
- P0 패치는 이제 필요 없다(보드 38번 ④ 갱신). [source: session-one-clestra | as-of: 2026-12-14]
- 남겨 둔 것: `oc_forms`(One Clestra 화면 자료)와 `oc_audit`(Oracle 백업 검사·S3 도구)은 CSO 이관·S3 보관에 쓰여 지우지 않았다. [source: session-one-clestra | as-of: 2026-12-14]
- `oc_audit`의 oca.py, crawl.py, replay.py와 `oracle_backup/backup.py`는 oc_mirror의 venv를 썼으므로 지금은 그대로 실행할 수 없고(oracledb 포함 venv를 새로 만들어야 함), `verify.py`는 venv가 필요 없다. [source: session-one-clestra | as-of: 2026-12-14]
- 남은 일(사용자 sudo 필요, tmux `hub` 창): `sudo rm /etc/systemd/system/oc-mirror.service && sudo systemctl daemon-reload`, `sudo nginx -t && sudo systemctl reload nginx`. [source: session-one-clestra | as-of: 2026-12-14]
- 확인 기준: `systemctl cat oc-mirror`에 unit이 없고 `/oneclestra/`가 502 대신 404(eClestra '페이지 없음')를 반환하면 완료. [source: session-one-clestra | as-of: 2026-12-14]
- 2026-12-15 00:00 점검 때까지 sudo 두 줄이 실행되지 않아 서비스 파일이 남아 있고 `eclestra.com/oneclestra/`는 계속 502를 냈다. [source: session-one-clestra | as-of: 2026-12-15]

## 로그 확인
- `journalctl -u oc-mirror`는 "다른 사용자 메시지를 볼 수 없음" 안내가 떠도 미러 요청 줄을 보여 주며, nginx access log의 `/oneclestra` 일별 건수와 일치했다; 두 로그 모두 UTC. [source: session-one-clestra | as-of: 2026-12-01]
- `ss -tnp`는 worker의 자식 PID를 보여 주므로 연결 주체는 부모 PID로 확인한다. [source: session-one-clestra | as-of: 2026-12-01]

## 변경 이력 (repo-git-log-part2)
- 5e52238b: nginx에서 One Clestra 읽기 전용 미러의 /oneclestra/ 경로를 제거(12-14 세용님 지시로 미러 정리) — 미러는 12-01부터 꺼져 있었고(11-19 이후 로그인 0건), 프로그램 폴더는 삭제; nginx reload 뒤 /oneclestra/는 502 대신 eClestra 404 [source: repo-git-log-part2 | as-of: 2026-12-14]
