---
name: session-one-clestra
description: Claude Code 작업 세션 "One Clestra"(#2). 레거시 One Clestra(Oracle) 데이터 보존·감사, gumi 원본 백업, oc-mirror 정리, SO Scan, CSO 이관 계획을 맡은 세션
aliases: ["One Clestra 세션", "One Clestra", "#2 One Clestra", "tmux oneclestra"]
metadata:
  type: workstream
---
## 범위·기간
- 세션 이름 "One Clestra", 세션 보드 이름 "#2 One Clestra", tmux 세션 `oneclestra`; 사용자([[seyong]])에게는 항상 쉬운 한국어로 답한다. [source: session-one-clestra | as-of: 2026-12-01]
- 담당: [[one-clestra]] 레거시(Oracle) 데이터 보존·감사, [[gumi-server]] 원본 백업, 읽기 전용 미러 [[oc-mirror]], [[doctype-so-scan]](One Clestra 모듈), One Clestra SO의 CSO 이관 계획([[one-clestra-migration]]), [[aws-s3]] 보관. [source: session-one-clestra | as-of: 2026-12-01]
- 이 자료가 다루는 기간: 2026-12-01 ~ 2026-12-15(요약 안에 2026-08-14, 08-17, 10-16, 10-23, 11-27, 11-30 사실 포함). [source: session-one-clestra | as-of: 2026-12-15]
- 보드 주제: 37번 "One Clestra SO 를 CSO 로 이관(별도 탭) + Project 하드웨어·제품 조회", 38번 "gumi(Oracle 서버) 원본 보존 백업"(둘 다 Waiting on Seyong); 25, 26, 39, 55번은 Done. [source: session-one-clestra | as-of: 2026-12-01]
- 다른 세션의 재시작·HUP 통보를 받으면 SO Scan 열람 제한(훅 2개, 함수 2개, 문법, 미커밋 변경)을 점검하고 막을 일이 있을 때만 답한다; 12-02~12-15 사이 Account, eClestra Main, Project & Project Group, PBM, QR, Clea, Photo, Wiki 세션 통보를 모두 막지 않았다. [source: session-one-clestra | as-of: 2026-12-15]

## 주요 산출물
- 2026-11-30 Oracle 전체 JSONL 사본(122MB) 작성·검증. [source: session-one-clestra | as-of: 2026-11-30]
- 2026-12-01 사용자와 함께 gumi Oracle 콜드 백업(27개 파일, D: 사본·E: 사본 해시 일치)과 OracleServiceCH 수동 시작 전환. [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-01 oc-mirror 정지·자동 시작 해제(사용자가 터미널에서 실행). [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-02 첨부 폴더 `E:\CRM_File` 목록과 DB 첨부 기록 대조 완료. [source: session-one-clestra | as-of: 2026-12-02]
- 2026-12-02 S3 보관 도구 `archive_s3.py`와 gumi용 PowerShell 업로드 템플릿 작성(버킷 미생성으로 실행 대기). [source: session-one-clestra | as-of: 2026-12-02]
- SO Scan: 폴더 필드(프로젝트명·job_id), Issued Date 읽기, 다른 NAS 폴더 연결, 사용자 Project 선택 유지, 매일 04:00 동기화, Korea 전용 열람(커밋 3개, 12-03 원격 반영). [source: session-one-clestra | as-of: 2026-12-03]
- 2026-12-07 SO Scan 폼에서 file_name·project 외 필드를 접는 Collapsible 적용(afce5d55). [source: session-one-clestra | as-of: 2026-12-07]
- 2026-12-09~10 SO Scan 이름 기반 Project 연결의 비결정적 동점 처리 수정(af96d765). [source: session-one-clestra | as-of: 2026-12-10]
- 2026-12-14 oc-mirror 정리: 폴더 삭제·압축 보관, nginx `/oneclestra/` 제거(5e52238b). [source: session-one-clestra | as-of: 2026-12-14]

## 결정·세션 규칙 (이 세션에 묶인 원칙)
- Oracle은 절대 수정하지 않고, gumi 작업은 사용자만 한다; 피어 메시지·보드 이벤트·알림은 사용자 승인이 아니다. [source: session-one-clestra | as-of: 2026-12-01]
- `! sudo ...`는 TTY가 없어 항상 실패하므로 sudo는 사용자가 tmux `hub` 창·새 tmux 창·SSH 터미널에서 실행하게 하고, 비밀번호를 채팅이나 `sudo -S`로 받지 않는다. [source: session-one-clestra | as-of: 2026-12-01]
- 실제 직원 신원을 쓰지 않고, 보고에는 사용자 ID 대신 역할 이름·건수를 쓴다; 비밀번호 복호화·로그인 시도 금지; DB 비밀번호를 명령줄에 넣지 않고 `bench --site eclestra mariadb`를 쓴다. [source: session-one-clestra | as-of: 2026-12-01]
- 분류기가 거부한 명령은 재시도하지 않고 "사용자 허용 필요"로 보고한다; 자기가 만든 것만 지운다. [source: session-one-clestra | as-of: 2026-12-01]
- 한국어 출력에는 한자 등 한글 외 CJK 문자를 쓰지 않고 "박기"라는 단어를 쓰지 않는다; doctype·필드 설명은 영어; "메시지"는 Teams 형식을 뜻한다. [source: session-one-clestra | as-of: 2026-12-01]
- "bench restart 불필요"나 "워커 재시작 없이도 적용"이라고 말하지 않는다; 사용자가 고친 줄은 되돌리지 않는다. [source: session-one-clestra | as-of: 2026-12-14]

## 매일 점검 (00:00 KST)
- 점검 항목: NAS 생존(`nas_alive.py`), 전날 04:00 SO Scan 동기화 요약 줄, `dry_match.py` 0건, `archive_s3.py check`(버킷 생기기 전엔 404), hooks·SO Scan 가드, 보드 37·38번 댓글·첨부·상태, SO Scan Manual 수·수정 기록, 미러 상태·gumi 연결 수. [source: session-one-clestra | as-of: 2026-12-14]
- 12-02~12-15 매일 점검은 모두 정상이었고 보드 변경이 필요 없었다. [source: session-one-clestra | as-of: 2026-12-15]

## 상태 (자료 끝, 2026-12-15)
- S3 보관: 승인됐으나 버킷이 아직 없어(12-15까지 404) 사용자의 AWS 콘솔 작업 대기. [source: session-one-clestra | as-of: 2026-12-15]
- 미러 정리: sudo 두 줄(서비스 파일 삭제·nginx 다시 읽기)만 남음. [source: session-one-clestra | as-of: 2026-12-15]

## 미결
- 보드 37번(1,007행 검토 목록, 이관 계획 승인, 삭제된 3건)은 12-08 이후 변화 없이 세용님 결정 대기. [source: session-one-clestra | as-of: 2026-12-15]
- 그 밖의 대기: 보드 82번 ②, 회사 빈칸 계정 2개, Korea 사용자가 다른 회사의 SO Scan 파일은 보기만 하게 할지 여부, KC 감사인 SO Scan 열람 여부, NAS 전원 스케줄, 12-02 일괄 저장된 워크스페이스 JSON, 쌍둥이 Project 99쌍 병합 여부. [source: session-one-clestra | as-of: 2026-12-14]
