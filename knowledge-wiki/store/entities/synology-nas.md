---
name: synology-nas
description: 서울 사무실의 Synology NAS(DS918+, clestra-nas). 프로젝트 사진·SO 스캔·디자인팀 DWG 같은 원본 자료를 담고, eClestra가 매일 읽어 Project Photo·SO Scan을 채우는 원천
aliases: ["NAS", "Synology", "Synology NAS", "clestra-nas", "DS918+", "서울 NAS", "DSM"]
metadata:
  type: system
---
## Current picture
- 서울 사무실의 Synology DS918+이며 eClestra 서버는 Tailscale로 붙는다; NAS 이름은 clestra-nas다. [source: session-marketing | as-of: 2026-12-15] [source: session-drawings-management | as-of: 2026-12-14]
- DSM 버전은 7.3.2-86009 Update 6이며(2026-11-30 확인, 12-03 재확인) 2026-11 DSM 본체 취약점은 모두 패치돼 있었다; 보드 54번은 2026-12-03 Done. [source: session-photo-part1 | as-of: 2026-12-03]
- eClestra 서버는 읽기 전용 NAS 계정으로 DSM FileStation API(HTTPS)를 쓰고 SMB 드라이브 연결은 하지 않는다; [[clestra-server]]는 tailnet SMB로 읽어 24MB/s로 훨씬 빠르다. [source: session-eclestra-main | as-of: 2026-12-14] [source: session-drawings-management | as-of: 2026-12-14]
- 읽기 전용 계정에 보이는 공유 폴더: photo, pictures, Clestra Korea(SO Scan·설계 자료), dwg, docker, home. [source: session-eclestra-main | as-of: 2026-12-14]
- 야간 동기화: 03:00 사진 → [[doctype-project-photo]]([[nas-photo-sync]]), 04:00 SO 스캔 → [[doctype-so-scan]]. [source: repo-hooks | as-of: 2026-12-14]
- eClestra 쪽 코드는 [[session-photo]] 소유 `project_photo/nas.py`이며, Marketing Post는 썸네일 함수만 쓴다. [source: session-marketing | as-of: 2026-12-15]
- 위험: dwg·docker 폴더도 읽기 전용 계정에 열려 있어 의도한 것이 아니면 권한을 빼라고 권했다; 로그인 실패를 반복하면 DSM이 접속 IP를 자동 차단한다. [source: session-eclestra-main | as-of: 2026-12-14] [source: session-netflix-seoul-check | as-of: 2026-12-14]
- CONFLICT: 2026-11 말 중단 구간 끝이 11-28 00:00 KST와 11-30 00:00 KST로 다르게 기록됐다; 가동 시간 계산으로는 NAS가 11-30 00:00 KST에 재시작됐다. [source: session-one-clestra | as-of: 2026-12-01] [source: session-photo-part1 | as-of: 2026-11-30]
- NAS 썸네일 기능은 PDF·DWG·엑셀에 404를 돌려 SO Scan 미리보기를 NAS에 맡길 수 없다. [source: session-sales-order | as-of: 2026-12-07]
- 다른 절: 위치·연결, 공유 폴더와 자료 구조, 접근 방식·코드, 동기화·점검, 썸네일 특성, DSM 보안 패치 점검, 정전·중단 기록. [source: session-drawings-management | as-of: 2026-12-14]

## 위치·연결
- 서울 사무실의 Synology DS918+이며 eClestra 서버는 Tailscale로 붙는다. [source: session-marketing | as-of: 2026-12-15]
- NAS 이름은 clestra-nas이고 SMB 공유 `Clestra Korea`가 있다. eClestra용 읽기 전용 NAS 계정으로 읽는다. [source: session-drawings-management | as-of: 2026-12-14]
- NAS 모델은 DS918+, DSM 버전은 7.3.2-86009 Update 6이다(2026-11-30 12:57 KST에 NAS에서 직접 읽음, 12-03 재확인) [source: session-photo-part1 | as-of: 2026-12-03]

## 공유 폴더와 자료 구조
- 2026-12-14 eClestra Main이 서버에서 읽기 전용 NAS 계정으로 로그인해 확인한 공유 폴더: photo(폴더 618개, Project Photo가 씀), pictures(23), Clestra Korea(4, 안의 SO Scan 폴더 31), dwg(3), docker(3), home(이 계정 전용, 비어 있음) [source: session-eclestra-main | as-of: 2026-12-14]
- 프로젝트 사진 원본은 NAS photo 공유 폴더에 있고 [[doctype-project-photo]]가 매일 [[nas-photo-sync]]로 가져온다; 30,312 파일 [source: session-photo-part2 | as-of: 2026-12-07]
- 견적 폴더: `Clestra Korea/Quotation/# Project (영업_견적)/<가나다 초성>/<고객>/<프로젝트>` (예: 나/넷플릭스 코리아/2025 6-9F) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 영업 견적 폴더는 `/Clestra Korea/Quotation/# Project (영업_견적)/`이고 DWG가 6,728개 있다([[quotation-drawing-rules]]). [source: session-drawings-management | as-of: 2026-12-14]
- SO 스캔: `Clestra Korea/SO Scan/디자인팀 자료/01. SO Scan/★01-국내SO(from 2014)★/<초성>/<프로젝트> (<job 번호>)` (예: Netflix Seoul (2360), Netflix Seoul-M_up (2360), Netflix Seoul-본물량) [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 디자인팀 자료는 `/Clestra Korea/SO Scan/디자인팀 자료/` 아래에 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 설계(디자인팀 DWG) 폴더: `Clestra Korea/SO Scan/디자인팀 자료/03. dwg(backup CD)-편집하지마세요(to 2019)/2021-2030/<연도>/<초성>/<프로젝트>`이며 하위에 `작업`, `접수`, `현장사진(목업)`을 둔다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- `03. dwg(backup CD)-편집하지마세요(to 2019)`: 프로젝트 설계 원본(2011–2030 연도 폴더), 111,957개 파일(354GB), DWG 78,675개. [source: session-drawings-management | as-of: 2026-12-14]
- `공용 통신방`: 주고받은 자료, 27,681개(46GB), DWG 2,816개. `01. SO Scan`: 19,623개(대부분 PDF), DWG 979개. [source: session-drawings-management | as-of: 2026-12-14]
- `13. 디자인팀 dwg`: 제품 단면·도어·부속 블록, 2,792개 파일 중 DWG 2,396개. `19. Revit family`: Revit 패밀리 1,909개. `TOOL Palettes`: 블록 이름의 원본 팔레트 54개(DWG 26개). [source: session-drawings-management | as-of: 2026-12-14]
- 그 밖에 `02 R&D`, `06 시공매뉴얼`, `12 제품`, `23 Operable wall`에 제품 도면이 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 설계 폴더 전체 목록은 179,565개 파일, 481GB다. [source: session-drawings-management | as-of: 2026-12-14]
- 설계 폴더 2021~2026 현재 도면 DWG는 3,873개(18.2GB; 이전·지난·접수 폴더 제외)로 PL 평면도 1,541, EL 입면도 183, DE 상세도 193, S- 유리 도면 372, 기타 1,584개다. 선제작요청서 엑셀 631개, 유리발주서 엑셀 386개가 있다. [source: session-drawings-management | as-of: 2026-12-14]
- 2011–2020 현재 도면은 7,081개(44GB)다. [source: session-drawings-management | as-of: 2026-12-14]
- 설계팀 선제작 요청 엑셀은 설계 폴더의 `<연도>/<가나다>/<폴더>/작업/문서/*선제작*.xlsx`에 있고, 2026년 14개 폴더 중 3개에서 약 50개가 나왔다([[preproduction-request]]) [source: session-sales-order | as-of: 2026-12-14]
- 가나다 폴더 이름은 자모("ㅎ")가 아니라 음절("하", "나")이다 [source: session-sales-order | as-of: 2026-12-14]
- 설계 폴더는 아직 eClestra 동기화 대상이 아니다 [source: session-netflix-seoul-check | as-of: 2026-12-14]

## 접근 방식·코드
- eClestra 쪽 연결 코드는 `nas.py`(`open_original`, `_login`, `call`)이며 One Clestra 세션도 이 함수를 쓴다 [source: session-photo-part2 | as-of: 2026-12-07]
- 코드는 `project_photo/nas.py`(`open_original`, `list_dir`, `call`, `_post`, `_login`)이고, 스레드에서 쓰려면 `contextvars.copy_context().run`이 필요하다. [source: session-one-clestra | as-of: 2026-12-01]
- [[doctype-marketing-post]]는 NAS에 직접 붙지 않고 [[session-photo]] 소유 `project_photo/nas.py`의 `nas.cached_thumb(photo.name, nas_path)`(480px 캐시 썸네일, Claude에게 후보 20장 보여 줄 때)와 `nas.get_thumb(nas_path, "large")`(1920px, 고른 사진·캐러셀용)만 쓴다; `nas.open_original`(원본 전송)은 쓰지 않는다. [source: session-marketing | as-of: 2026-12-15]
- 실제 접속 주소는 `https://clestra-nas:5591`이며 `frappe.conf.nas_photo_url`로 덮어쓸 수 있다; 5000/5001 포트가 닫혀 있는 것은 정상이다. [source: session-one-clestra | as-of: 2026-12-01]
- eClestra 서버에서 읽기 전용 NAS 계정으로 Tailscale 호스트를 거쳐 Synology DSM FileStation API(HTTPS, 비표준 포트)에 접근하며, 비밀번호는 메시지로 주고받지 않고 사용자가 권한 600 로컬 파일로 직접 둔다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- 서버는 Tailscale로 NAS에 붙어 DSM HTTPS API를 쓰며, 공유 폴더를 SMB 네트워크 드라이브로 연결하는 방식은 아니다; 비밀번호는 서버에만 저장돼 있고 바꿀 때는 미리 알려야 한다(여러 번 틀리면 서버 IP가 자동 차단될 수 있음) [source: session-eclestra-main | as-of: 2026-12-14]
- 로그인은 `SYNO.API.Auth` v6(session=FileStation, format=sid) 후 `_sid`를 붙여 `SYNO.FileStation.List` v2와 `SYNO.FileStation.Download` v2(mode=download)를 쓴다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- DSM 인증서가 IP 주소와 맞지 않아 그 호스트에 한해 인증서 검증을 끈다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- DSM 로그인이 실패하면 반복하지 말고 최소 5분 기다려야 하며, 반복 실패 시 DSM이 접속 IP를 자동 차단한다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- tailnet에서 SMB는 열려 있고 표준 SSH·DSM 웹 포트는 닫혀 있으며, 비표준 포트의 SSH는 호스트 키가 LAN 주소로만 등록돼 tailnet 주소로는 검증 실패한다 [source: session-netflix-seoul-check | as-of: 2026-12-14]
- eClestra의 `project_photo/nas.py`와 SO Scan이 DSM FileStation API와 읽기 전용 계정으로 NAS를 읽고, 도면 분석은 [[clestra-server]]에서 SMB 읽기 전용으로 열었다(원본 불변, 내려받은 사본은 분석 후 삭제). [source: artifact-drawing-automation-analysis | as-of: 2026-12-14]
- [[clestra-server]]에서 tailnet(사무실 LAN 직결)으로 SMB 445 접근 시 읽기 속도는 24MB/s로, AWS에서 DSM API로 받는 것보다 훨씬 빠르다. [source: session-drawings-management | as-of: 2026-12-14]
- dwg와 docker 폴더도 이 읽기 전용 계정에 열려 있어, 의도한 것이 아니면 NAS에서 권한을 빼라고 권했다 [source: session-eclestra-main | as-of: 2026-12-14]
- 2026-12-14 사용자 승인으로 이 계정의 자격 파일을 사용자 MacBook으로 복사해 Mac 세션(Netflix 검증)이 NAS를 직접 읽을 수 있게 했다([[session-netflix-seoul-check]]) [source: session-eclestra-main | as-of: 2026-12-14]
- 사진용 NAS 계정은 관리자가 아니다: `SYNO.DSM.Info` v2 `getinfo`(버전·가동 시간·모델)는 되지만, 업그레이드·웹 설정 API는 105, 시스템 API는 1006 오류를 주고 패키지 목록은 일부만 보인다 [source: session-photo-part1 | as-of: 2026-12-03]

## 동기화·점검
- NAS 야간 동기화는 03:00 사진, 04:00 SO 스캔이다. [source: session-drawings-management | as-of: 2026-12-14]
- cron `"0 3 * * *"`(매일 03:00): `project_photo.nas.enqueue_sync`가 서울 NAS 사진 폴더 → [[doctype-project-photo]] 동기화를 long 큐에 넣기만 한다([[nas-photo-sync]]) [source: repo-hooks | as-of: 2026-12-14]
- cron `"0 4 * * *"`(매일 04:00 KST): `so_scan.enqueue_sync`가 NAS SO 폴더 → [[doctype-so-scan]] 동기화와 새 PDF 발행 시각 읽기를 한다; 03:00 사진 동기화와 겹치지 않게 04:00에 둔다 [source: repo-hooks | as-of: 2026-12-14]
- 읽기 전용 생존 점검 스크립트 `nas_alive.py`를 `sites/`에서 `../env/bin/python`으로 실행한다(One Clestra 세션 스크래치). [source: session-one-clestra | as-of: 2026-12-01]
- One Clestra 세션은 매일 00:00 KST 점검에서 NAS 응답, SO 스캔 폴더 목록, PDF 한 개 열기를 확인한다. [source: session-one-clestra | as-of: 2026-12-03]
- 3개 폴더 전체를 훑는 NAS 탐색은 120초를 넘겨 백그라운드로 끝났다 [source: session-sales-order | as-of: 2026-12-14]

## 썸네일 특성
- NAS 썸네일 기능은 PDF·DWG·엑셀에 대해 404를 돌려 썸네일을 만들지 않고, 사진은 원본을 그대로 돌려준다. 그래서 [[doctype-so-scan]] 미리보기(파일의 98%가 PDF) 생성을 NAS에 맡길 수 없었다 [source: session-sales-order | as-of: 2026-12-07]
- SO Scan 파일은 평균 1.2MB이고, 문서를 열 때마다 NAS에서 원본을 받아 약 2초 걸린다 [source: session-sales-order | as-of: 2026-12-07]
- NAS(Synology)가 아직 처리하지 않은 새 사진은 일반 썸네일 대신 매우 큰 원본급 이미지(목록 썸네일 약 2MB, 미리보기 약 8MB)를 돌려주므로, eClestra가 받은 썸네일을 일반 JPEG로 변환해 저장한다(2026-11-27 재시작부터 자동) [source: session-photo-part1 | as-of: 2026-11-27]

## DSM 보안 패치 점검 (2026-11-27 ~ 12-03)
- DSM 웹 서버 nginx의 HTTP/2 원격 취약점(CVE-2026-123007 "NGINX2Root", Synology SA-26:20)과 11월 동반 취약점(OAuth CVE-2026-120382, SA-26:19 로그인 API)에 대해 필요한 DSM 버전은 7.4 → 7.4.1-90080-2 이상, 7.3 → 7.3.2-86009-6 이상, 7.2.x는 수정본이 없어 7.3.2-86009-6 이상으로 올리는 것이다 [source: session-photo-part1 | as-of: 2026-11-27]
- 즉시 업데이트가 어려우면 HTTP/2 끄기(제어판 > 네트워크 > 연결)와 OAuth 서비스 끄기가 임시 조치이며, 9월 공지 SA-26:13 적용 여부도 확인이 필요하다 [source: session-photo-part1 | as-of: 2026-11-27]
- NAS가 오프라인이라 DSM 버전을 확인하지 못해 보드에 "Waiting on Seyong"으로 올렸다 [source: session-photo-part1 | as-of: 2026-11-27]
- eClestra 서버의 nginx 1.18.0(Ubuntu)은 HTTP/2가 켜져 있지 않아 이 취약점의 영향을 받지 않는다 [source: session-photo-part1 | as-of: 2026-11-27]
- SA-26:20(CVE-2026-123007)은 Critical·Ongoing 상태였고, 공개 PoC는 있으나 실제 악용 보고는 없었다; SA-26:21(OAuth CVE-2026-120382, 9.8)도 Ongoing이었다 [source: session-photo-part1 | as-of: 2026-11-28]
- SA-26:19(Auth API SQL 주입 9.8, rsync 인증 우회)의 수정 버전은 7.4.1-90080-1 / 7.3.2-86009-5 / 7.2.2-72806-10 / 7.2.1-69057-13이며, SA-26:18은 낮은 등급 25건, SA-26:13(9월)은 로그인 없이 가능한 9.8 취약점(CVE-2026-13684/13639)이다 [source: session-photo-part1 | as-of: 2026-11-28]
- NAS의 DSM 버전은 어디에도 기록돼 있지 않아 미상이었다(~2026-11-30까지); 보드 54번 주제의 당시 다음 단계는 NAS를 다시 연결하거나 DSM 제어판 > 정보 센터의 버전을 알려 달라는 것이었다 [source: session-photo-part1 | as-of: 2026-11-28]
- 이 버전은 SA-26:20(CVE-2026-123007, -6 필요), SA-26:21(CVE-2026-120382, -6), SA-26:19(-5), SA-26:18(11-30 표 기준 그 밖의 24건, -5), SA-26:13(9월 8건, -4)의 DSM 7.3 수정 버전을 모두 충족해 DSM 본체 취약점은 패치돼 있었다; SA-26:20 공지가 Ongoing인 것은 DSM Enterprise 등 다른 제품 수정이 남아서다 [source: session-photo-part1 | as-of: 2026-11-30]
- 패치가 적용돼 있으므로 HTTP/2를 끌 필요는 없다고 안내됐다 [source: session-photo-part1 | as-of: 2026-11-30]
- 패키지 공지 SA-26:22(PHP 8.2~8.4, 11-24), SA-26:15(Node.js), SA-26:17(Plex)는 사진용 계정에 패키지 목록이 일부만 보여 확인하지 못했다 [source: session-photo-part1 | as-of: 2026-11-30]
- 2026-12-03 사용자(보드 54번 댓글): "PHP 8.2, Node.js 모두 삭제했습니다." → 두 패키지 공지는 해당 없음이 됐고, Plex는 말이 없어 설치되지 않은 것으로 보았으며 보드 54번은 Done으로 닫혔다 [source: session-photo-part1 | as-of: 2026-12-03]
- 삭제 뒤 사진용 계정에 보이는 앱이 17개에서 10개로 줄었다: Synology Photos, Synology Drive, Calendar, Contacts, MailPlus 웹메일(MailClient), Spreadsheet, Synology Application Service가 목록에서 사라졌다(Node.js 의존으로 중지 또는 삭제된 것으로 보이나 어느 쪽인지 구분 불가) [source: session-photo-part1 | as-of: 2026-12-03]
- eClestra 사진 기능(폴더 목록·썸네일)은 삭제 뒤에도 정상이었다; Synology Photos가 빠지면 `/photo`에 새로 올린 사진은 NAS가 썸네일을 미리 만들지 않을 수 있지만 eClestra가 직접 줄여 보여 준다 [source: session-photo-part1 | as-of: 2026-12-03]

## 정전·중단 기록
- Photo 세션 첫 기록(~2026-12-03 정정까지; 실제 시작은 11-27 19:50~24:00 KST 사이): NAS는 2026-11-27 오후 4시(KST)쯤부터 Tailscale에서 응답이 없어 연결 시도가 모두 시간 초과였고, NAS 자체가 꺼졌는지 Tailscale만 멈췄는지는 구분할 수 없었다(DSM 업데이트 재시작 뒤 Tailscale 패키지가 안 켜지는 경우가 흔함) [source: session-photo-part1 | as-of: 2026-11-27]
- CONFLICT: NAS 중단 구간은 11-27 19:50 ~ 11-28 00:00 KST로 기록됐다("Job OK" 줄에 속았다가 Photo 세션이 바로잡음). [source: session-one-clestra | as-of: 2026-12-01]
- CONFLICT: 보드 55번(Done) 기준 중단 구간은 11-27 ~ 11-30 00:00이며, 사용자에게 DSM 전원 스케줄 확인을 요청했다. [source: session-one-clestra | as-of: 2026-12-01]
- NAS가 2026-11-30 00:00 KST에 다시 켜졌는데, 가동 시간으로 계산한 값이라 Tailscale만 멈춘 것이 아니라 NAS 자체가 재시작된 것이다; 11-27 저녁부터 꺼져 있던 원인과 Update 6 설치 시점은 이 자료에는 없음 [source: session-photo-part1 | as-of: 2026-11-30]
- 11월 말에는 금요일 저녁부터 월요일 0시까지 꺼져 있어 주말 자동 꺼짐 설정을 의심했으나, 12-05(토) 새벽 동기화와 12-06(일) 0시 응답이 정상이라 의심이 약해졌다; 11월 말 꺼진 원인은 모른다. [source: session-one-clestra | as-of: 2026-12-06]
- NAS가 끊기면 Project Photo 목록 썸네일(서버 저장)은 보이지만 큰 미리보기와 원본 다운로드는 안 되고 03:00 동기화는 실패한다 [source: session-photo-part1 | as-of: 2026-11-27]
