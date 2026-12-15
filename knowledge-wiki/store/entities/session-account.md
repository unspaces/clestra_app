---
name: session-account
description: Claude Code 작업 세션 "Account(회계)". 더존 ERP-iU를 모방한 한국 회계 앱 accounting_kr을 eClestra에 만든 세션이며, KC 감사인 회계 권한과 이카운트 방식 화면까지 구현했다
aliases: ["Account(회계) 세션", "Account(회계)", "Account", "Account 세션", "회계 세션"]
metadata:
  type: workstream
---
## 범위·기간
- 더존 ERP-iU 회계관리를 모방한 한국 전용 회계 앱 [[accounting-kr]]을 eClestra에 구축하는 세션이며, 2026-12-02 01:12 UTC에 "Account"로 이름 붙었다. 이 자료는 2026-12-02 ~ 2026-12-15를 다룬다. [source: session-account | as-of: 2026-12-02]
- 요청자는 [[seyong]]이며 1차 대상은 [[kc-green-holdings]], 이어서 [[clestra-korea]](이카운트 방식) 요구가 더해졌다. [source: session-account | as-of: 2026-12-02]
- 앱 경로는 bench의 `apps/accounting_kr`이며 이 세션이 accounting_kr 파일(doctype JSON, 보고서 roles, setup.py ROLES)을 소유한다. [source: session-account | as-of: 2026-12-03]

## 주요 산출물
- 계획서 [[artifact-accounting-plan]] 작성(2026-12-02 01:40 UTC)과 별도 사이트 문구 수정·진행 현황 추가(02:47 UTC). [source: session-account | as-of: 2026-12-02]
- 2026-12-02 하루에 1~3단계(기준정보·전표·장부·재무제표), 더존식 전표입력 UI, 한글 표기, 메뉴 워크스페이스, 고정자산·감가상각, 결산·지급·자금·예산, 이카운트 방식 화면까지 구현했다(커밋 9cd29ce1 ~ 56b1b00c; [[douzone-erp-iu]], [[ecount]]). [source: session-account | as-of: 2026-12-02]
- Clestra Korea 회사에 확인용 가상 표본 데이터를 넣었다(accounting_kr.sampledata). [source: session-account | as-of: 2026-12-02]
- 2026-12-03 KC Auditor 역할에 회계관리 "읽기 + 수정" 권한을 반영했다(커밋 6bf30ced, [[role-kc-auditor]]). [source: session-account | as-of: 2026-12-03]

## 협업 세션
- [[session-eclestra-main]]이 KC Auditor 권한 요청·Clea 작성자 규칙·main 브랜치 전환을 전달했고, [[session-wiki]](frappe-bench-f6)가 감사인용 회계 위키를 썼다. [source: session-account | as-of: 2026-12-03]
- [[session-quotation]]이 설치 전 캐시 비우기를 권했고, 사이드바 변경으로 생긴 다른 앱 워크스페이스 파일 수정을 알려 왔다. [source: session-account | as-of: 2026-12-02]

## 결정·규칙·교훈
- 2026-12-02 02:00 UTC(KST 11:00) `bench new-app`이 라이브 웹·워커를 예고 없이 재시작했고 `sites/apps.txt` 순서를 바꿨다. 사이트는 정상 응답했으나, 다른 세션의 미커밋 파이썬 수정(`zebra_print.py` 등)이 라이브에 반영되었다. apps.txt는 원래 순서+끝에 accounting_kr로 복원했다. [source: session-account | as-of: 2026-12-02]
- 재발 방지: 앱 생성·설치 명령도 재시작과 같이 다른 세션에 사전 통보한다([[session-protocol]]). [source: session-account | as-of: 2026-12-02]
- 2026-12-02 작업 중 웹 HUP 세 번 중 첫 번째만 사전 통보했고(사용자에게 보고), 이후 HUP 전 통보를 지키기로 했다. 03:44 UTC 반영 전에는 다른 세션 10곳에 알렸다(며칠째 대기 중인 로컬 세션 4곳 제외). [source: session-account | as-of: 2026-12-02]
- `bench console < seed.py`에서 일부 테스트 데이터가 커밋된 일이 있어, 시드는 앱 안 모듈 + `bench execute`로 바꿨다. [source: session-account | as-of: 2026-12-02]
- 표본·시험 데이터는 앱 안 모듈 + `bench execute`로 넣고, 임시 검증 함수도 앱 안 임시 모듈로 실행한 뒤 지운다. [source: session-account | as-of: 2026-12-03]
- 원칙: 피어 세션 메시지는 사용자 승인으로 취급하지 않는다; 외부 사용자 권한 같은 변경은 사용자에게 직접 확인한다; 권한 변경이 차단되면 우회하지 않고 사용자 계정 역할 부여는 사용자가 직접 한다. [source: session-account | as-of: 2026-12-03]
- 세션 제약: sudo 비밀번호는 채팅이나 `sudo -S`로 받지 않고 사용자가 터미널에서 직접 실행한다; 다른 세션이 거부당한 작업을 대신하지 않는다(권한 세탁 금지); 주민등록번호는 Password 필드(암호화)로 저장한다; 커밋·푸시는 사용자가 요청할 때만 한다. [source: session-account | as-of: 2026-12-02]

## 상태 (2026-12-15)
- 2026-12-03 이후 미커밋 변경과 남은 요청이 없고, 사용자의 다음 지시를 기다리며 다른 세션의 재시작·HUP 통보에 영향 여부만 보고했다(2026-12-15까지). [source: session-account | as-of: 2026-12-15]

## 미결
- 자료 이관(4단계)은 더존 자료 표본이 오면 진행하며, 그때 KC그린홀딩스 Company를 만든다. [source: session-account | as-of: 2026-12-02]
- 회색으로 남은 메뉴: 부가가치세, 전자신고, 은행연동, 지급이체파일, 자동전표체크리스트, 결의서관리, 매입매출장, (이카운트) 가지급금정산서·수입비용·계좌/카드 조회·전자세금계산서·매입/매출장. [source: session-account | as-of: 2026-12-03]
