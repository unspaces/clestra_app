---
name: session-drawing-list-automation
description: Claude Code 작업 세션 "Drawing list automation"(2026-11-11). 상세도(Detail Drawing) 검색 목록과 PDF 일괄 첨부를 SharePoint 대신 eClestra DocType으로 구현한 작업 기록
aliases: ["Drawing list automation 세션", "Drawing list automation"]
metadata:
  type: workstream
---
## 범위와 기간
- 범위: 설계 쪽 동료가 요청한 상세도(Detail Drawing) 검색 목록과 PDF 일괄 첨부를 SharePoint 대신 [[eclestra]] 안에서 구현하는 일([[doctype-detail-drawing]]) [source: session-drawing-list-automation | as-of: 2026-11-11]
- 이 자료가 다루는 기간: 2026-11-11 08:43~08:50 UTC [source: session-drawing-list-automation | as-of: 2026-11-11]
- 요청 배경: 이미 만든 약 3,000장(향후 5,000장 이상) 상세도를 Sales가 스펙 필터로 찾게 하려 했는데, SharePoint 리스트에 PDF를 하나씩 붙이는 방식은 수백 장에 맞지 않고 ChatGPT가 낸 자동 업로드 방식은 IT의 Microsoft Entra 앱 승인이 필요했다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 요청자가 [[seyong]]에게 영문 메일로 물었고, Seyong이 "eClestra에서 구현할 더 나은 방법"을 세션에 요청했다 [source: session-drawing-list-automation | as-of: 2026-11-11]

## 산출물
- 3단계 제안: 1) Detail Drawing DocType(DETAIL CODE 고유 키, 스펙은 기존 마스터 링크), 2) PDF·ZIP 끌어다 놓기 일괄 업로드(파일명 = DETAIL CODE 매칭, 재업로드는 새 리비전), 3) Sales용 필터 검색 화면(PDF 미리보기, 썸네일은 선택) [source: session-drawing-list-automation | as-of: 2026-11-11]
- 사용자가 실제 리스트를 공유한 뒤 Detail Drawing 기능을 구현해 브랜치 `claude/bold-lamport-linfxg`에 푸시했다 [source: session-drawing-list-automation | as-of: 2026-11-11]

## 끝 상태(2026-11-11)
- 실제 사이트에서 실행하지 않았고, 문법 검사만 통과했으며 자동 테스트는 실행하지 못했다; 배포에는 `bench migrate`가 필요하다 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 확인 요청 사항: Column12를 "Handing"으로 명명, 빈 Column13·16·17 제외, KLPKLS 의미, Sales 전원 eClestra 계정 보유 여부, PDF 파일명 = DETAIL CODE 여부 [source: session-drawing-list-automation | as-of: 2026-11-11]
- 다음 단계로 테스트 사이트에서 PDF 12장 시험과 PR 생성 또는 동료용 영문 답장 초안을 제안했다 [source: session-drawing-list-automation | as-of: 2026-11-11]
