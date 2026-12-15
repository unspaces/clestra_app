---
name: gumi-server
description: One Clestra의 Oracle DB(CH)와 첨부파일 폴더가 있는 Windows 서버 "gumi". 원본 보존 백업 대상이며 사용자가 다른 용도로 재활용할 계획
aliases: ["gumi", "gumi 서버", "gumi windows server", "gumi(Oracle 서버)", "gumi Oracle 서버"]
metadata:
  type: system
---
## Current picture
- gumi는 [[one-clestra]]의 Oracle DB(CH)와 첨부 원본 폴더 `E:\CRM_File`이 있는 Windows 서버이며 Tailscale로 접근하고, 작업은 [[seyong]]이 직접 한다 [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-01 Oracle을 `shutdown immediate`로 내리고 콜드 백업 27개 파일을 원본과 해시로 대조했으며, OracleServiceCH는 수동 시작(DEMAND_START)으로 바꿨다; 권장은 Oracle을 꺼 두는 것이다 [source: session-one-clestra | as-of: 2026-12-01]
- E: 사본은 gumi 자체 디스크일 가능성이 커 gumi 밖 사본으로 치지 않는다 [source: session-one-clestra | as-of: 2026-12-01]
- 보존 조건: gumi 밖 사본(2026-12-02부터는 외장 디스크 대신 [[aws-s3]] 보관본)을 해시로 확인하기 전까지 디스크 포맷·Windows 재설치·Oracle 제거·원본 폴더 이동을 하지 않는다 [source: session-one-clestra | as-of: 2026-12-02]
- 2026-12-15 00:00 KST 점검까지 S3 보관 버킷이 없어 보관이 시작되지 않았으므로 위 조건은 아직 충족되지 않았다 [source: session-one-clestra | as-of: 2026-12-15]
- 사용자는 gumi를 다른 용도로 재활용할 계획이지만 시기는 정하지 않았고, 2026-12-02 보드 38번 항목을 close했다 [source: session-one-clestra | as-of: 2026-12-02]
- 첨부 목록: `E:\CRM_File` 6,975개, 14.74GB, 0바이트 파일 31개 [source: session-one-clestra | as-of: 2026-12-02]
- 다른 절: 개요, Oracle 콜드 백업, 첨부 목록과 S3 업로드 스크립트, 보존 조건, 이력, Windows 작업 규칙, AI 호스팅 검토, 미결 [source: session-one-clestra | as-of: 2026-12-02]

## 개요
- gumi는 [[one-clestra]]의 Oracle DB(DB·서비스 이름 CH, 포트 1529, Windows x64, 문자셋 AL32UTF8)를 돌리는 Windows 서버이며 Tailscale 주소로 접근한다. [source: session-one-clestra | as-of: 2026-12-01]
- gumi 작업은 사용자([[seyong]])만 직접 하며, 세션은 명령을 안내하고 결과 붙여넣기를 받아 검증한다. [source: session-one-clestra | as-of: 2026-12-01]
- One Clestra 첨부파일 원본 폴더는 gumi의 `E:\CRM_File`이다(사용자가 12-01 찾음, 파일 6,975개). [source: session-one-clestra | as-of: 2026-12-01]
- [[oc-mirror]]는 gumi의 Oracle에서 직접 읽으므로 gumi에서 Oracle이 없어지면 동작할 수 없다. [source: session-one-clestra | as-of: 2026-12-01]
- 서버 측 WCF 프로그램이 gumi에만 있을 수 있어, 포맷·Windows 재설치 전 전체 디스크 이미지를 권장했다. [source: session-one-clestra | as-of: 2026-12-01]

## Oracle 콜드 백업 (2026-12-01)
- 종료 전 DB에 붙어 있던 것은 sqlplus.exe와 job 프로세스 J000·J001뿐이었고, 그 job들이 무엇을 했는지는 알 수 없다. [source: session-one-clestra | as-of: 2026-12-01]
- DB는 14:28 KST 무렵 `shutdown immediate`로 내렸고 14:53:39에도 idle 상태였다. [source: session-one-clestra | as-of: 2026-12-01]
- D: 사본 `D:\oracle_backup_20261201`의 27개 파일이 원본과 해시 일치: data 8, control 2, redo 3, TEMP01, spfile, password file, network 파일 11. [source: session-one-clestra | as-of: 2026-12-01]
- E: 사본도 27/27 일치했으나 9.718GB를 6초(약 1.67GB/s)에 복사했고 첨부 폴더도 E:에 있어, E:는 gumi 자체 디스크일 가능성이 커 gumi 밖 사본으로 치지 않는다. [source: session-one-clestra | as-of: 2026-12-01]
- network_admin 폴더 복사가 처음에 빠졌다가 해시 대조에서 발견되어 사용자가 다시 복사했다. [source: session-one-clestra | as-of: 2026-12-01]
- CONTROL01과 CONTROL02가 72바이트 다르다: 16KB 블록 0~3은 같고 블록 4부터 같은 7개 오프셋(0x0, 0xF, 0x10, 0x11, 0xA6, 0xA7, 0x3FFD)이 반복된다; 미사용 블록의 형식 차이로 추정되나 미확인. [source: session-one-clestra | as-of: 2026-12-01]
- OracleServiceCH 서비스는 DEMAND_START(수동 시작)로 바꿨다; `sc config OracleServiceCH start= auto`로 되돌릴 수 있다. [source: session-one-clestra | as-of: 2026-12-01]
- 권장: Oracle은 꺼 둔다. 백업을 그대로 열려면 같은 Oracle 버전의 Windows x64 환경이 필요하다. [source: session-one-clestra | as-of: 2026-12-01]
- OracleServiceCH 시작 시 ORA_CH_AUTOSTART가 켜져 있으면 DB가 읽기·쓰기로 열릴 수 있다(설정 미확인); 필요하면 autostart를 먼저 정하고 `startup mount` → `alter database open read only;`로 연다. [source: session-one-clestra | as-of: 2026-12-01]
- 해시 목록 `gumi_full_20261201.sha256`(원본 27개, Oracle 꺼진 상태에서 계산)을 eClestra 서버([[eclestra]]) `oc_audit/oracle_backup/`에 두고 외부 사본 확인에 쓴다. [source: session-one-clestra | as-of: 2026-12-01]
- 이 해시 목록 형식은 `#` 줄 2개 뒤 `sha256<TAB>백업 폴더 기준 소문자 상대 경로` 27줄이다. [source: session-one-clestra | as-of: 2026-12-02]
- 해시 대조는 사용자가 붙여 넣은 certutil 출력을 세션 기록(JSONL)에서 직접 읽는 스크립트(`hash_compare.py`, `hash_compare2.py`)로 해 옮겨 적는 실수를 피했다. [source: session-one-clestra | as-of: 2026-12-01]

## 첨부 목록과 S3 업로드 스크립트 (2026-12-02)
- 사용자가 `E:\CRM_File` 전체의 `SHA256|크기|상대경로` 목록(`D:\crm_file_list.txt`)을 만들어 보드 38번에 비공개로 첨부했다. [source: session-one-clestra | as-of: 2026-12-02]
- 결과: 6,975개, 14.74GB, 해시 빈칸 0, 0바이트 파일 31개. [source: session-one-clestra | as-of: 2026-12-02]
- gumi용 S3 업로드 스크립트는 업로드 뒤 D:\와 E:\에서 누락 첨부 이름을 대소문자 무시로 찾아 `FOUND` 줄을 로그에 남기고, 재실행 시 이미 OK인 파일은 건너뛴다(로그 `D:\s3_upload_log.txt`). [source: session-one-clestra | as-of: 2026-12-02]
- 실행 안내: 스크립트를 `D:\`에 내려받아 7일 안에 `powershell -ExecutionPolicy Bypass -File D:\s3_upload_gumi.ps1`로 실행. [source: session-one-clestra | as-of: 2026-12-02]

## 보존 조건
- 원칙: gumi 밖 사본(외장 디스크 또는 S3; 외장 디스크 선택지는 ~2026-12-02까지였다)을 해시로 확인하기 전까지 D:·E: 포맷, Windows 재설치, Oracle 제거, `E:\CRM_File`·`D:\app`·백업 폴더 이동·삭제를 하지 않는다. 재부팅은 괜찮지만 Oracle은 시작하지 않는다. [source: session-one-clestra | as-of: 2026-12-01]
- 12-02부터는 외장 디스크 대신 [[aws-s3]] 보관 사본의 해시 확인이 gumi 밖 사본 조건이 됐다(외장 디스크 연결 요청 철회). [source: session-one-clestra | as-of: 2026-12-02]

## 이력
- 2026-08-14 사용자([[seyong]])는 8/16부터 One Clestra 사용자 접근을 막으려고 gumi 포트 설정 변경을 요청했다. [source: session-one-clestra | as-of: 2026-08-14]
- 2026-11-27 사용자는 gumi 서버 부팅을 다음 주에 요청하겠다고 했다("gumi 서버는 차주에 부팅 요청하겠습니다"). [source: session-one-clestra | as-of: 2026-11-27]
- 2026-11-27 One Clestra 세션 전달로는 gumi가 Tailscale에서 8일째 offline이었고, 그래서 Project의 Oracle 원래 이름은 8/16 추출본에만 남아 있었다(이 추출본으로 `oc_project_name` 3,955건을 채움) [source: session-photo-part1 | as-of: 2026-11-27]
- 2026-12-01 사용자: "gumi 서버는 다른 용도로 활용할 계획입니다." [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-02 사용자는 gumi 사용 계획은 추후 알리겠다며 보드 38번의 해당 항목을 close 처리하게 했다. [source: session-one-clestra | as-of: 2026-12-02]

## Windows 작업 규칙
- 대화형 cmd는 `%i`, 배치 파일은 `%%i`; robocopy `/L`은 목록만 보이고, `/MIR`·`/MOVE`는 쓰지 않는다. [source: session-one-clestra | as-of: 2026-12-01]
- 아주 빠른 복사는 메모리 캐시에서 끝날 수 있어 직후 해시가 디스크를 읽지 않을 수 있다; 외장 디스크는 안전 제거·재연결 후 다시 해시한다. [source: session-one-clestra | as-of: 2026-12-01]
- 복사 명령을 주기 전에 외장 디스크 드라이브 문자를 먼저 확인한다(예시 문자 E:를 사용자가 그대로 실행한 사고에서 얻은 규칙). [source: session-one-clestra | as-of: 2026-12-01]
- gumi에는 PowerShell 4.0 이상이 있다(Get-FileHash 동작), 따라서 .NET 4.5 이상과 TLS 1.2를 쓸 수 있다. [source: session-one-clestra | as-of: 2026-12-02]
- 한국어 Windows `dir` 출력은 날짜와 크기 사이에 "오후" 같은 글자가 끼어 있어, 크기는 숫자 뒤에 파일 이름이 오는 형태로 찾는다. [source: session-one-clestra | as-of: 2026-12-02]
- PowerShell 4/5.1 업로드 규칙: Invoke-WebRequest는 파일 전체를 버퍼링해 2GB 넘으면 실패하므로 HttpWebRequest(`AllowWriteStreamBuffering=$false`)를 쓰고, TLS 1.2를 명시하고, 스크립트는 UTF-8 BOM·CRLF로 저장해 `-ExecutionPolicy Bypass -File`로 실행한다. [source: session-one-clestra | as-of: 2026-12-02]

## AI 호스팅 검토 (2026-11)
- AI 도입 덱은 기존 Gumi 서버에 GPU가 없어 LLM을 쓸 만한 속도로 돌릴 수 없다고 보고 로컬 LLM 호스팅 후보에서 뺐다([[ai-adoption]]). [source: artifact-ai-adoption-plan | as-of: 2026-11-16]

## 미결
- 2026-10-23 사용자가 PHP 취약점 관련 자산에 gumi Windows 서버가 해당되는지 물었다(gumi PHP 점검은 미결 backlog). [source: session-one-clestra | as-of: 2026-10-23]
