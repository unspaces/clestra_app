---
name: clestra-server
description: 사무실 tailnet에 있는 사내 GPU 서버. 도면 매칭 서버와 DWG 수량 산출·규칙 분석 도구가 돈다
aliases: ["clestra-server", "클레스트라 서버", "원격 GPU 서버", "GPU 서버", "매칭 서버"]
metadata:
  type: system
---
## 사양과 접근
- clestra-server는 tailnet으로 접근하는 Ubuntu 24.04 서버로, 16코어, 메모리 31GB, /home 여유 1.7TB다. [source: session-drawings-management | as-of: 2026-12-14]
- ssh로 쓰는 사용자 계정은 sudo 권한이 없다. 설치는 사용자 홈 아래에만 한다. [source: session-drawings-management | as-of: 2026-12-14]
- gcc, make, build-essential은 이미 깔려 있다. smbclient와 cifs-utils는 없어 Python smbprotocol로 NAS를 읽는다. [source: session-drawings-management | as-of: 2026-12-14]
- 도면 매칭 서버([[session-drawing-matcher]])가 이 서버에서 돈다. GPU와 서버 부하는 2026-12-14 당시 거의 0이었다. [source: session-drawings-management | as-of: 2026-12-14]

## NAS 연결
- clestra-server에서 [[synology-nas]](clestra-nas)로 SMB 445 포트가 열려 있고, 읽기 전용 NAS 계정으로 `Clestra Korea` 공유를 읽을 수 있다. [source: session-drawings-management | as-of: 2026-12-14]
- tailnet이 사무실 LAN으로 바로 연결돼 NAS 읽기 속도가 24MB/s로, AWS([[eclestra]] 서버)에서 DSM API로 받는 것보다 훨씬 빠르다. [source: session-drawings-management | as-of: 2026-12-14]
- 2026-12-14 사용자 승인으로 NAS 읽기 전용 계정 자격 파일을 이 서버 사용자 홈에 권한 600으로 두어, 서버가 혼자 야간 작업을 돌릴 수 있게 했다. 그 서버에 접근하는 사람은 NAS 파일을 읽을 수 있게 된다는 점이 결정 조건으로 제시됐다. [source: session-drawings-management | as-of: 2026-12-14]

## 설치된 도구
- [[libredwg]]는 2026-12-14 전에는 설치돼 있지 않았다(`/usr/local`, `/home/*/opt`, apt, 라이브러리 경로 확인). [source: session-drawings-management | as-of: 2026-12-14]
- 2026-12-14 libredwg 0.15를 `~/opt/libredwg-0.15`에 소스 빌드로 설치했다(공식 tarball, checksum 확인, RUNPATH 내장이라 LD_LIBRARY_PATH 불필요, 257MB). tarball과 빌드 로그는 `~/opt/src`에 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 수량 산출·도면 분석 도구는 `~/opt/takeoff`에 있다(README 포함, 188MB). Python 가상환경(ezdxf 1.4.5, openpyxl, smbprotocol, xlrd)은 도면 매칭 서버 환경과 분리했다. [source: session-drawings-management | as-of: 2026-12-14]
- takeoff 스크립트: `nas.py`(읽기 전용 SMB 도우미), `walk_all.py`(NAS 파일 목록), `extract.py`(DWG→dwg2dxf→ezdxf로 레이어·블록·텍스트·치수·도곽 추출, plan/lib 모드), `dump_xlsx.py`(엑셀 셀·ROUNDUP/ROUND/SUM 수식), `run_batch.py`(병렬 실행, 이미 처리한 파일은 건너뜀, STOP 파일로 정지), `run_all.sh`, `census.py`, `analyze.py`, `analyze2.py`, `analyze3.py`, `form_export.py`. [source: session-drawings-management | as-of: 2026-12-14]
- 분석 결과 원자료는 `~/opt/takeoff/data`(334MB)에 있다. 다시 돌리는 법: `ssh clestra-server` → `cd ~/opt/takeoff` → `. venv/bin/activate` → `python analyze.py`. 새 도면만 추가하려면 `run_batch.py`를 다시 실행한다. [source: session-drawings-management | as-of: 2026-12-14]
- run_batch는 파일당 하위 프로세스를 메모리 한도 12GB, nice 10, 제한시간 1800초로 돌리고, NAS 야간 동기화와 겹쳐도 무리 없도록 동시 작업 수를 제한한다(소형 8개, 25–200MB 대형 3개). [source: session-drawings-management | as-of: 2026-12-14]
- eClestra 도면 미리보기는 clestra-server가 아니라 AWS의 libredwg 0.13.4를 그대로 쓴다. [source: session-drawings-management | as-of: 2026-12-14]

## 라벨 인쇄 릴레이 (커밋 기록)
- 2026-07-09 `f5832972` 커밋 제목 "Item QR → Zebra ZT230 실인쇄 연결 (clestra-server 릴레이 경유)": eClestra `zebra_print.py`가 90x60mm ZPL을 만들어 이 릴레이에 토큰 인증으로 POST하고 릴레이가 프린터로 보낸다([[doctype-item-qr]], [[packing-and-qr-labels]]) [source: repo-git-log-part1 | as-of: 2026-07-09]
- 릴레이 URL·프린터 주소·인쇄 토큰은 처음 site_config에 두었고 같은 날 [[doctype-label-print-settings]]로 옮겨 UI에서 바꾸게 했다(구미 이전 시 프린터 주소만 변경) [source: repo-git-log-part1 | as-of: 2026-07-09]

## AWS 대비
- 수량 산출 비교(2026-12-14): clestra-server는 SMB 24MB/s·16코어·31GB·/home 1.7TB, AWS는 DSM API(훨씬 느림)·4코어·15GB·여유 디스크 6.9GB다. [source: session-drawings-management | as-of: 2026-12-14]
- BIFC 22F 도면 변환·읽기는 clestra-server 12초, AWS 18초였고 수량(LM 47.235, DOOR 14, PC300 12, KAB 21)은 같았다. [source: session-drawings-management | as-of: 2026-12-14]
- 2026-12-14 야간 전수 분석(DWG 15,168개)은 11:12 UTC에 끝났다. [source: session-drawings-management | as-of: 2026-12-14]
