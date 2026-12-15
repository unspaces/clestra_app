---
name: label-print-agent
description: 로컬 라벨 인쇄 에이전트(print_agent). 프린터와 같은 LAN의 상시 기기가 eClestra 인쇄 큐를 바깥으로 폴링해 Zebra 프린터(9100)로 출력하는 파이썬 스크립트와 Taicang 설치 런북; 국경 너머 공장 라벨 인쇄의 주력 경로
aliases: ["Label Print Agent", "print_agent", "label_print_agent.py", "인쇄 에이전트", "로컬 인쇄 에이전트", "Taicang print agent", "RUNBOOK_taicang.md", "taicang_visit_checklist.md"]
metadata:
  type: module
---

## 구조 (RUNBOOK_taicang.md, 최종 커밋 2026-08-09)
- 위치는 `clestra_app/clestra_manufacturing/print_agent/`([[clestra-app]])이며 `label_print_agent.py`, `config.json`(예시 `config.example.json`), 폰트 업로드 스크립트 `zebra_font_upload.py`, 런북, 방문 체크리스트가 들어 있다. [source: repo-docs | as-of: 2026-08-09]
- 흐름: 태블릿 브라우저가 HTTPS로 eClestra(AWS)에 전체/선택 인쇄를 요청하면 [[doctype-label-print-job]]이 Queued로 생기고, 프린터와 같은 LAN의 에이전트가 바깥으로 나가는 HTTPS로 작업을 폴링해 받아 프린터 9100 포트로 출력한 뒤 완료를 보고한다(Queued → Printing → Printed). [source: repo-docs | as-of: 2026-08-09]
- 핵심 원칙: 에이전트가 바깥으로 나가는 HTTPS만 쓰므로 Tailscale이나 국경을 넘는 push가 필요 없다. [source: repo-docs | as-of: 2026-08-09]
- 의존성이 없어 python3만 있으면 되고 `pip install`이 필요 없다. 무한 루프와 예외 처리로 일시 오류에 죽지 않는다. [source: repo-docs | as-of: 2026-08-09]
- config 항목: server_url, api_key/api_secret(에이전트 인증용 사용자 키), company(Taicang Factory), printer_ip, printer_port(9100), agent_token(선택), agent_id(임의 식별자, 예 taicang-station-1), poll_seconds(2). 키 값은 위키에 적지 않는다. [source: repo-docs | as-of: 2026-08-09]
- 에이전트 인증 사용자는 Taicang Factory 회사 권한과 Manufacturing User 이상 역할이 있어야 하며, 사용자 문서의 API Access에서 키를 발급한다(Secret은 발급 때 한 번만 보임). [source: repo-docs | as-of: 2026-08-09]
- [[doctype-label-printer]]에 Agent Token을 넣으면 에이전트 config의 `agent_token`과 같아야 한다(추가 보안). Printer IP는 각 작업에 실려 가며, 에이전트 config에도 넣으면 config 값이 우선한다. [source: repo-docs | as-of: 2026-08-09]
- 실행 기기는 프린터와 같은 LAN의 상시 켜진 기기여야 하며 Synology NAS([[synology-nas]])를 권장한다(항상 켜짐·절전 문제 없음). NAS에서는 Container Manager로 `python:3-slim` 컨테이너(폴더를 `/app`에 마운트, restart always) 또는 패키지 센터 Python 3 + 작업 스케줄러(부팅 트리거, root)로 돌린다. 그 밖에 Windows·미니PC(작업 스케줄러나 NSSM 서비스), 임시로 태블릿 Termux(절전에 죽을 수 있어 wake-lock·배터리 최적화 제외·전원 연결 필요)도 된다. [source: repo-docs | as-of: 2026-08-09]
- 정상 기동하면 로그에 `[agent] company=Taicang Factory …`가 뜬다. [source: repo-docs | as-of: 2026-08-09]
- 보조 경로 Web Bluetooth(BLE): Item QR([[doctype-item-qr]])의 Print (PBM Style) 화면에서 📶 BLE 전체/선택을 누르면 브라우저가 ZPL을 만들어 블루투스로 프린터에 직접 출력한다. Android Chrome·프린터 BLE·태블릿 Bluetooth가 켜져 있어야 하고, 네트워크·에이전트가 필요 없지만 세션마다 장치를 골라야 하며 실물 테스트가 필요하다(되면 정전·네트워크 문제 때 백업). [source: repo-docs | as-of: 2026-08-09]
- 회사별 프린터는 서버가 강제한다: 사용자는 권한 있는 회사의 프린터만 쓸 수 있고(Taicang 사용자는 Taicang 프린터만 보이며 Korea 프린터 인쇄는 서버가 거부), 태블릿은 🖨 프린터에서 한 번 고르면 기기(localStorage)에 유지된다. 여러 회사 권한 사용자는 회사를 명시해 골라야 한다. [source: repo-docs | as-of: 2026-08-09]

## 문제 해결 (RUNBOOK_taicang.md, taicang_visit_checklist.md)
- 라벨 확대·QR 잘림은 DPI 불일치이므로 Label Printer DPI를 실제 300에 맞추고 라벨 크기(mm)도 실물과 맞춘다. [source: repo-docs | as-of: 2026-08-09]
- 중국어·한글 깨짐은 Font 이름이 프린터에 올라간 CJK TTF와 같은지(예 `E:WQYMH.TTF`) 확인하고, 없으면 해당 글리프가 든 폰트를 올린다. [source: repo-docs | as-of: 2026-08-09]
- 에이전트가 작업을 못 가져가면 config의 server_url·키·company와 콘솔 `[poll-error]`, 사용자의 Taicang Factory 권한을 확인한다. [source: repo-docs | as-of: 2026-08-09]
- Printing에서 멈추면 에이전트가 프린터에 닿지 못하는 것(IP·포트·방화벽)이므로 에이전트 기기에서 9100 포트 연결을 시험한다. Printed인데 안 나오면 용지·리본·오류 LED를 본다. BLE 장치가 안 뜨면 Android Chrome·Bluetooth를 확인하고 안 되면 에이전트 경로를 쓴다. [source: repo-docs | as-of: 2026-08-09]

## Taicang 방문 설치 (taicang_visit_checklist.md, 최종 커밋 2026-08-09)
- 장비는 Zebra ZT231(300dpi)과 Android 태블릿이며 인쇄 경로는 로컬 에이전트(주력)와 Web Bluetooth(보조)다. [source: repo-docs | as-of: 2026-08-09]
- 중국 본토에서는 claude.ai에 직접 접속할 수 없어 문서·파일·API 키를 출발 전에 확보하도록 했다. 에이전트 묶음 zip, 중국어 폰트(WenQuanYi Micro Hei, 간체+영문+한글, 4.6MB), 체크리스트 HTML을 eClestra 파일로 내려받게 했다. [source: repo-docs | as-of: 2026-08-09]
- 현장 단계: Phase 1 프린터 LAN 연결·고정 IP·설정 라벨로 300dpi 확인·중국어 폰트 업로드(`E:WQYMH.TTF`) → Phase 2 Label Printer에 Printer IP·Font 입력 → Phase 3 에이전트 실행·상시화 → Phase 4 태블릿에서 Item QR → Print (PBM Style) → 🖨 프린터 Taicang Factory 선택 → Phase 5 선택 인쇄로 상태 변화·라벨(중국어·QR·크기) 확인. [source: repo-docs | as-of: 2026-08-09]
- Tailscale은 인쇄 시스템에는 필요 없고, 현장에서 막혔을 때 폰으로 AWS의 Claude Code에 접속하는 백업 용도로만 쓴다(터미널에선 영어 대화 권장). [source: repo-docs | as-of: 2026-08-09]
- 체크리스트 작성 시점에 서버 쪽(Label Printer Taicang=Agent/300, 인쇄 큐, 에이전트 API, 회사별 권한 강제)은 구축·테스트 완료 상태였고, API 키 발급·검증과 파일 3종(zip·폰트·체크리스트) 배포도 끝나 있었다. [source: repo-docs | as-of: 2026-08-09]
- 실제 설치 완료 여부와 현장 기록(프린터 IP·실측 라벨 크기 등)은 이 자료에는 없음. [source: repo-docs | as-of: 2026-08-09]

## 운영 현황
- 2026-12-10 기준 [[doctype-label-printer]] "Taicang Factory"는 Agent 방식으로 등록돼 있고, 팔레트 라벨 인쇄는 실제 Taicang 프린터로 나온다(그래서 QR 세션은 시험 인쇄를 보내지 않는다). [source: session-qr | as-of: 2026-12-10]
