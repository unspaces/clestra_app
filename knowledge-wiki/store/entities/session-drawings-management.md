---
name: session-drawings-management
description: Claude Code 작업 세션 "Drawings management". Item DXF 도면 관리, 상세도면 검색 목록 검토, NAS DWG 15,168개 전수 분석으로 작도·설계 규칙을 뽑는 도면 관리 세션
aliases: ["Drawings management 세션", "Drawings management", "도면 관리 세션"]
metadata:
  type: workstream
---
## 범위·기간
- Drawings management 세션은 도면 관리 작업 흐름이다: Item DXF 도면 파일 관리, 상세도면 검색 목록([[doctype-detail-drawing]], [[vladimir-popovic]] 요청) 검토, NAS DWG 도면에서 작도·설계 규칙 추출을 맡는다. [source: session-drawings-management | as-of: 2026-12-14]
- 이 자료는 2026-11-12(상세도면 목록 검토)부터 2026-12-15까지를 다룬다. [source: session-drawings-management | as-of: 2026-12-15]
- 요청자는 [[seyong]]이며, 보고는 세용님께 한국어로 한다. [source: session-drawings-management | as-of: 2026-12-14]

## 주요 산출물
- 2026-11-12: Vladimir가 요청한 SharePoint 상세도면 목록(PDF 3,000–5,000개, 자동 업로드) 대신 eClestra 신규 doctype을 만드는 설계 검토(한국어)와 회신 영문 이메일 초안을 만들었다. [source: session-drawings-management | as-of: 2026-11-12]
- 2026-12-07: Item에 첨부된 DXF 46개를 모두 private으로 바꾸고, Item에 `drawing_dxf`("Drawing (DXF)") Attach 필드를 추가해 46개 아이템에 각 도면을 연결했다([[doctype-item]]). [source: session-drawings-management | as-of: 2026-12-07]
- 2026-12-14: Netflix Seoul에서 찾은 영업 견적 표시 도면 규칙([[quotation-drawing-rules]])을 2023–2026 프로젝트 샘플로 검증하고, 분석 문서에 1-4절 "다른 프로젝트 샘플 검증"을 넣었다([[artifact-drawing-automation-analysis]]). [source: session-drawings-management | as-of: 2026-12-14]
- 2026-12-14: [[clestra-server]]에 [[libredwg]] 0.15와 수량 산출 도구(`~/opt/takeoff`)를 사용자 공간에 설치했다. [source: session-drawings-management | as-of: 2026-12-14]
- 2026-12-14 야간 작업으로 제안·수행한 분석 6가지: ① 설계 레이어·블록 표준 ② Netflix 설계 규칙 검증(SCOPE 길이, PC 1,085/1,385mm, 도어 태그) ③ 입면 판넬 분할 규칙 ④ 유리 치수 공제 ⑤ 견적 대비 최종 LM ⑥ 도곽→Project 연결; 여기에 사용자가 가리킨 `13. 디자인팀 dwg` 블록 라이브러리 분석을 더했고, 사용자는 `디자인팀 자료` 폴더 전체를 봐도 된다고 했다. [source: session-drawings-management | as-of: 2026-12-14]
- 야간 작업은 약 3시간·동시 8개로 계획됐고, 중간에 멈춰도 이어 돌 수 있게 했으며, 세션이 완료 알림을 받아 이어 정리하도록 새벽까지 세션을 열어 두게 했다. [source: session-drawings-management | as-of: 2026-12-14]
- 2026-12-14: clestra-server 야간 작업으로 2011–2026 DWG 15,168개를 전수 분석해 레이어 표준·블록 계보·도어 태그·PC 위치·유리 공제·견적 LM 대비·도곽 결과를 채팅으로 보고했다([[design-drawing-standard]], [[code-cad-block-name]], [[code-door-tag]]). [source: session-drawings-management | as-of: 2026-12-14]

## 결정·작업 원칙 (이 세션에 적용된 규칙)
- 사용자 지시에 따라 야간 전수 분석 결과는 분석 문서가 아니라 채팅에 남겼다("규칙 대로 진행하고 분석은 이 곳에 남겨주세요. duet 으로 전달하지 않아도 돼요."). [source: session-drawings-management | as-of: 2026-12-14]
- 데이터 수정은 [[clea]] 사용자 이름으로 한다(스크립트는 `as_clea()`, bench execute는 `clestra_app.utils.clea.run`). [source: session-drawings-management | as-of: 2026-12-07]
- NAS 원본과 운영 데이터는 바꾸지 않고 읽기만 한다("NAS 원본과 운영 데이터는 바꾸지 말고 읽기만 해 주세요."). [source: session-drawings-management | as-of: 2026-12-14]
- 비밀번호는 명령줄이나 채팅에 넣지 않는다. [source: session-drawings-management | as-of: 2026-12-14]
- 초안 메시지는 기본 Teams 형식이고 "이메일"이라고 할 때만 이메일 형식이며, 주어는 "I"(한국어는 "제가", "저희" 금지)로 쓴다. [source: session-drawings-management | as-of: 2026-12-07]
- 세션 간 통보는 확인만 하고, 요청받거나 이의가 있을 때만 회신한다. [source: session-drawings-management | as-of: 2026-12-07]
- 2026-12-07 eClestra Main이 세용님 요청이라며 모든 세션에 미커밋 변경을 커밋하고 `main`에 푸시하라고 전했다(저장소 브랜치가 `main`이 됨, 커밋 위치 `7e10f1d7`, 옛 `zone-child-table-migration`에는 더 커밋하지 않음). 이 세션은 그때 저장소 코드를 건드리지 않아 커밋하지 않았다. [source: session-drawings-management | as-of: 2026-12-07]

## 상태 (이 자료 끝 시점)
- Session Board topic 106 "Item 도면(DXF) 필드 + private 전환"은 2026-12-07 Done이었다가, 커밋이 남아 Waiting on Seyong으로 다시 열렸다. [source: session-drawings-management | as-of: 2026-12-14]
- 2026-12-14 topic 124 "DWG 전수 도면 규칙 분석"을 Waiting on Seyong으로 새로 등록했다. [source: session-drawings-management | as-of: 2026-12-14]

## 미결
- topic 106의 변경 파일 3개(`patches/add_item_drawing_dxf.py`, `public/js/item.js` 3줄, `patches.txt` 1줄)는 2026-12-15까지 미커밋이며 커밋·`main` 푸시 승인을 기다린다. [source: session-drawings-management | as-of: 2026-12-15]
- topic 33 "상세도면 검색 목록(Detail Drawing doctype) — Vladimir 요청"은 Waiting on Seyong이다: 진행 여부 미결정, Vladimir의 엑셀 목록·PDF 샘플 수신 여부 미확인. [source: session-drawings-management | as-of: 2026-12-14]
- 디스크 정리(npm cache 삭제) 대 EBS 확장 결정은 사용자 답을 기다린다. 이 세션은 아무것도 지우지 않았다. [source: session-drawings-management | as-of: 2026-12-13]
