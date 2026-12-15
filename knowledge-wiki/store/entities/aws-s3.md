---
name: aws-s3
description: eClestra가 쓰는 AWS S3(서울 리전). goofys로 마운트한 파일 저장 버킷과, 승인됐지만 2026-12-15 기준 아직 만들어지지 않은 One Clestra 원본 보관(아카이브) 버킷
aliases: ["S3", "AWS S3", "clestrabucket", "clestra-oneclestra-archive", "S3 보관"]
metadata:
  type: system
---
## eClestra 파일 버킷
- `clestrabucket`이 goofys로 eclestra/public과 eclestra/private 모두에 마운트되어 있다. [source: session-one-clestra | as-of: 2026-12-01]
- 서버의 AWS 사용자는 퍼블릭 액세스·정책·ACL·암호화·버전 관리·수명 주기 설정 조회에서 AccessDenied를 받아, 이 설정들은 확인하지 못했다. [source: session-one-clestra | as-of: 2026-12-01]

## 서울(ap-northeast-2) 저장 가격 (USD/GB-월, 2026-11-29 가격표; Deep Archive는 11-20)
- Standard 0.025, Standard-IA 0.0138, Glacier Instant Retrieval 0.005, Glacier Flexible 0.0045, Deep Archive 0.002. [source: session-one-clestra | as-of: 2026-11-29]
- 조회 비용(GB당): Instant Retrieval 0.03, Deep Archive standard 0.022. [source: session-one-clestra | as-of: 2026-11-29]

## One Clestra 원본 보관 계획
- 2026-12-01까지 S3 업로드는 승인되지 않았다(사용자의 비용 질문은 업로드 승인이 아니었다). [source: session-one-clestra | as-of: 2026-12-01]
- 2026-12-02 사용자([[seyong]])가 "S3 보관 진행해주세요"로 보관을 승인했다([[one-clestra-migration]]). [source: session-one-clestra | as-of: 2026-12-02]
- 올릴 것: Oracle 백업 27개 파일(10.4GB), 첨부 6,975개(14.7GB), 서버의 JSONL 사본(122MB), 합계 약 25GB. [source: session-one-clestra | as-of: 2026-12-02]
- 비용 추정: Glacier Instant Retrieval로 월 약 0.13달러, 업로드 1회 약 0.15달러, 꺼낼 때 GB당 0.03달러. [source: session-one-clestra | as-of: 2026-12-02]
- 권장: 새 비공개 전용 버킷 + Glacier Instant Retrieval; 백업과 JSON 사본에는 비밀번호 데이터가 들어 있다. [source: session-one-clestra | as-of: 2026-12-01]
- 사용자 AWS 콘솔 작업 안내: 서울 리전에 버킷 `clestra-oneclestra-archive` 생성, "모든 퍼블릭 액세스 차단" 유지, 버전 관리 활성화. [source: session-one-clestra | as-of: 2026-12-02]
- eClestra 서버 액세스 키 사용자(RDS 이관 때 만든 사용자)에 인라인 정책 `oneclestra-archive` 추가: 버킷 조회 계열 권한 + 객체 `s3:PutObject`·`s3:GetObject`만 허용, 삭제는 불허. [source: session-one-clestra | as-of: 2026-12-02]
- gumi([[gumi-server]])에는 AWS 키를 두지 않고, 파일마다 해시가 들어간 서명 업로드 주소(presigned URL)를 써서 내용이 다르면 S3가 받지 않게 한다. [source: session-one-clestra | as-of: 2026-12-02]
- 진행 순서 계획: 버킷 비공개 확인 → 서버 JSON 사본 업로드 → gumi용 업로드 스크립트를 보드 38번에 첨부 → 25GB 전체 해시 확인 보고. [source: session-one-clestra | as-of: 2026-12-02]
- 서버의 IAM 사용자(기본 자격 파일)는 CreateBucket이 거부되고 `clestrabucket`의 ListBucket·PutObject도 거부된다(서버 AWS 키로는 새 버킷도, 기존 버킷 업로드도 안 됨); goofys는 다른 자격 증명으로 마운트하며 그 자격 증명은 찾거나 쓰지 않는다. [source: session-one-clestra | as-of: 2026-12-02]
- 버킷·정책이 생기지 않아 12-02~12-05 동안 업로드는 사용자의 AWS 콘솔 작업을 기다렸다. [source: session-one-clestra | as-of: 2026-12-05]
- 2026-12-15 00:00 KST 점검까지도 `archive_s3.py check`가 404(버킷 없음)를 반환해 S3 보관은 시작되지 않았다. [source: session-one-clestra | as-of: 2026-12-15]

## 보관 도구 archive_s3 (eClestra 서버 `oc_audit/archive_s3/`, 폴더 700)
- 실행: `env/bin/python -I archive_s3.py check|server|gumi-script <out.ps1>|verify|log`; 버킷은 env `ARCHIVE_BUCKET`(기본 `clestra-oneclestra-archive`), 리전 ap-northeast-2, 저장 등급 `GLACIER_IR`. [source: session-one-clestra | as-of: 2026-12-02]
- 키 배치: Oracle 콜드 백업 → `gumi_20261201/oracle_cold_backup/<상대경로>`, 첨부 → `gumi_20261201/CRM_File/<상대경로>`, 서버 사본 → `server_copy/oracle_backup/<상대경로>`, gumi 업로드 로그 → `_upload_logs/gumi_s3_upload_log.txt`. [source: session-one-clestra | as-of: 2026-12-02]
- `check`는 퍼블릭 액세스 차단·정책 상태·소유권·암호화·버전 관리·수명 주기·리전을 출력한다; `server`는 파일마다 ChecksumSHA256과 GLACIER_IR로 올리고 체크섬이 이미 맞는 파일은 건너뛰며 마지막에 한국어 README.txt(버킷 구성, SHA-256, 민감 자료라 공개 금지)를 올린다. [source: session-one-clestra | as-of: 2026-12-02]
- `gumi-script`는 7일 유효 presigned PUT 주소와 로그 주소를 넣은 PowerShell 스크립트를 만든다(UTF-8 BOM, CRLF); 누락 첨부 192개 이름 검색 목록도 넣는다. [source: session-one-clestra | as-of: 2026-12-02]
- `verify`는 16스레드로 HEAD(ChecksumMode=ENABLED)를 보내 누락·체크섬·크기·저장 등급을 확인하고, `log`는 S3의 gumi 로그에서 OK가 아닌 줄을 출력한다. [source: session-one-clestra | as-of: 2026-12-02]
- presigned PUT은 boto3 1.34가 `x-amz-checksum-sha256`·`x-amz-storage-class`를 서명 헤더로 넣어 내용이 다르면 S3가 거부한다; 지역 엔드포인트 `s3.ap-northeast-2.amazonaws.com` 사용; 단일 PUT 한도 5GB이며 가장 큰 파일은 TEMP01.DBF 2.5GB. [source: session-one-clestra | as-of: 2026-12-02]
- 버킷 생성 후 계획된 검증: check로 비공개·버전 관리·암호화·수명 주기 규칙 없음 확인 → curl 시험(틀린 내용 400 BadDigest, 맞는 내용 200, HEAD에 GLACIER_IR·체크섬 일치, 익명 GET 403) → server 업로드 → gumi 스크립트 → log·verify. [source: session-one-clestra | as-of: 2026-12-02]
- 업로드가 끝나면 정책에서 PutObject를 빼는 것을 선택 사항으로 권하기로 했다. [source: session-one-clestra | as-of: 2026-12-02]
- gumi용 PowerShell 스크립트는 pwsh 내려받기가 자동 승인(분류기)에서 거부되어 실제 실행 시험 없이 읽기 검토만 했고, 업로드 주소는 버킷이 생기면 서버에서 먼저 실제로 시험하기로 했다. [source: session-one-clestra | as-of: 2026-12-02]
- 버킷 이름 `clestra-oneclestra-archive`가 이미 쓰이고 있으면 다른 이름으로 만들고 인라인 정책 JSON의 버킷 이름 두 곳도 같이 바꾸도록 안내했다. [source: session-one-clestra | as-of: 2026-12-02]
- `archive_s3.py check`는 head_bucket을 먼저 불러 버킷이 없으면 404 ClientError를 내며, 매일 점검에서는 `timeout 60`을 붙여 실행한다. [source: session-one-clestra | as-of: 2026-12-05]
