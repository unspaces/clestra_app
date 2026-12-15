---
name: doctype-additional-features
description: Additional Features. 프로젝트 레퍼런스(앨범)·Project·Design Request에서 고르는 추가 기능(옵션) 값 마스터. 값 이름이 AI 사진 태그와 앨범 필터 이름을 맞추는 기준
aliases: ["Additional Features", "추가 기능", "Delivered Additional Features"]
metadata:
  type: doctype
---
## DocType 정의
- `Additional Features`는 Clestra App 모듈(폴더 `clestra_app`)의 커스텀 DocType이다 [source: repo-doctypes | as-of: 2026-12-14]
- 이름 규칙(autoname): `field:option` [source: repo-doctypes | as-of: 2026-12-14]
- 권한 역할: Projects Manager, Projects User, System Manager [source: repo-doctypes | as-of: 2026-12-14]
- 2026-12-03부터 권한은 Custom DocPerm이라 Role Permission Manager에서만 바꿀 수 있다 [source: session-photo-part1 | as-of: 2026-12-03]

## 필드
- 필드 1개; 필수(*): `option` [source: repo-doctypes | as-of: 2026-12-14]
- 기타 필드: option:Data [source: repo-doctypes | as-of: 2026-12-14]

## 구조와 쓰임
- 이 DocType을 Link로 참조하는 커스텀 DocType(1곳): [[doctype-additional-features-multiselect]](`add_feat`) [source: repo-doctypes | as-of: 2026-12-14]
- 이 목록은 앨범([[doctype-project-references]]), Project([[doctype-project]])의 Delivered Additional Features, [[doctype-design-request]]가 함께 쓴다 [source: session-photo-part1 | as-of: 2026-12-03]

## Auto Blind → Blind 값 변경 (session-photo-part1)
- 값 "Blind"의 이름은 "Auto Blind"였다(~2026-12-03까지): 2026-12-03 사용자 결정("Additional Features 의 Auto Blind 값도 Blind 로 바꿀게요")으로 10:32 KST에 이름을 바꿨고, 이 값을 쓰던 앨범 2개(DLA PIPER 2023, Mitsubishi, Korea 2023 (M1))와 사진 16장의 필터 값도 바뀌어 옛 이름은 0건이 됐다(Project·Design Request 사용 0건) [source: session-photo-part1 | as-of: 2026-12-03]
- 목적은 AI 태그 이름([[photo-ai-labeling]])과 앨범 필터 이름을 같게 하는 것이며, 바꾸기 전 상태와 이름 대응표를 백업했고 재시작·코드 변경은 없었다; 실행 전 Design Request([[session-design-request]]), Project & Project Group([[session-project]]), Sales Order([[session-sales-order]]) 세션에 알렸고 이의는 없었다 [source: session-photo-part1 | as-of: 2026-12-03]
- Site Check의 "Auto Blind (자동 블라인드)" 체크 칸은 별개 항목이라 그대로 두었다([[doctype-site-check]]) [source: session-photo-part1 | as-of: 2026-12-03]
